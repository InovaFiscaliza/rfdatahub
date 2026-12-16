import json
import stat
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path
from unittest.mock import patch

import pandas as pd

from extracao.datasources.smp import Smp
from extracao.smp_audit import OCCURRENCE, TOKEN
from extracao.smp_channel_rules import load_channel_catalog


class SmpAuditTests(unittest.TestCase):
    reference = datetime(2026, 12, 10, 15, tzinfo=timezone.utc)

    @staticmethod
    def raw():
        base = {
            "_id": "private-doc",
            "NumEstacao": "1",
            "NumFistel": "private-fistel",
            "NumAto": "private-ato",
            "NumServico": "010",
            "NomeEntidade": "Test",
            "SiglaUf": "SP",
            "CodTipoClasseEstacao": "FB",
            "formId": "base",
            "NomeMunicipio": "São Paulo",
            "CodMunicipio": "3550308",
            "DataValidade": "2026-12-10",
            "FreqTxMHz": "879",
            "Tecnologia": "LTE",
            "Latitude": "-23.5",
            "Longitude": "-46.6",
            "DesignacaoEmissao": "5M00G7W 5M00G7W",
            "state": "LIC-LIC-01",
            "Log": "[]",
        }
        return pd.DataFrame(
            [
                base,
                base,
                dict(
                    base, NumEstacao="2", FreqTxMHz="829.5", DesignacaoEmissao="5M00G7W"
                ),
                dict(
                    base,
                    NumEstacao="3",
                    FreqTxMHz="26325",
                    DesignacaoEmissao="20M0G7W",
                    state="LIC-EXC-01",
                ),
                dict(
                    base,
                    NumEstacao="4",
                    FreqTxMHz="879",
                    DesignacaoEmissao="5M00G7W",
                    CodMunicipio=None,
                ),
                dict(
                    base,
                    NumEstacao="5",
                    FreqTxMHz="879",
                    DesignacaoEmissao="5M00G7W",
                    CodMunicipio="3550309",
                    Latitude=None,
                ),
            ],
            dtype="string",
        )

    @staticmethod
    def process(source, raw):
        def substitute(df):
            df = df.loc[df["Latitude"].notna()].copy()
            if OCCURRENCE in df:
                df[OCCURRENCE] = df[OCCURRENCE].astype("string")
            return df

        with patch.object(source, "extraction", return_value=raw), patch.object(
            source,
            "substitute_coordinates",
            side_effect=substitute,
        ):
            source.update()

    def test_reconciles_real_legacy_and_catalog_dispositions_in_both_modes(self):
        catalog = load_channel_catalog()
        for full in (False, True):
            for rules in (None, catalog):
                with self.subTest(
                    full=full, catalog=rules is not None
                ), tempfile.TemporaryDirectory() as directory:
                    source = Smp(
                        read_cache=True,
                        full=full,
                        channel_catalog=rules,
                        audit_reference=self.reference,
                        use_legacy_channels=rules is None,
                    )
                    baseline = Smp(
                        read_cache=True,
                        full=full,
                        channel_catalog=rules,
                        use_legacy_channels=rules is None,
                    )
                    self.process(source, self.raw())
                    self.process(baseline, self.raw())
                    pd.testing.assert_frame_equal(source.df, baseline.df)
                    pd.testing.assert_frame_equal(source.discarded, baseline.discarded)
                    run = source.save(Path(directory))
                    self.assertEqual(stat.S_IMODE(run.stat().st_mode), 0o700)
                    summary_text = (run / "summary.json").read_text(encoding="utf-8")
                    summary = json.loads(summary_text)
                    evidence = pd.read_parquet(run / "occurrences.parquet")
                    inferences = pd.read_parquet(run / "inferences.parquet")
                    output = pd.read_parquet(run / f"{source.output_stem}.parquet")
                    discard_file = pd.read_parquet(
                        run / f"{source.output_stem}_discarded.parquet"
                    )

                    self.assertEqual(summary["input_occurrences"], 8)
                    self.assertEqual(sum(summary["dispositions"].values()), 8)
                    self.assertEqual(
                        sum(row["occurrences"] for row in summary["counts"]), 8
                    )
                    self.assertEqual(summary["discard_file_rows"], len(discard_file))
                    self.assertEqual(summary["inferred_output_rows"], len(inferences))
                    self.assertEqual(
                        summary["observed_output_rows"] + len(inferences), len(output)
                    )
                    self.assertEqual(evidence.index.tolist(), list(range(8)))
                    self.assertEqual(evidence.loc[:3, "_id"].nunique(), 1)
                    self.assertEqual(evidence.loc[:3, TOKEN].tolist(), ["5M00G7W"] * 4)
                    self.assertEqual(
                        evidence.loc[:3, "output_row"].nunique(), 4 if full else 1
                    )
                    self.assertEqual(
                        evidence.loc[6, "reason"],
                        "output" if full else "missing_group_keys",
                    )
                    self.assertEqual(evidence.loc[7, "reason"], "location_filter")
                    self.assertEqual(
                        evidence.loc[4, "disposition"],
                        "retained" if rules else "discarded",
                    )
                    if rules is None:
                        self.assertEqual(
                            discard_file.iloc[evidence.loc[4, "discard_file_row"]][
                                "Canalização"
                            ],
                            "Uplink",
                        )
                    else:
                        self.assertTrue(evidence["discard_file_row"].isna().all())
                    self.assertEqual(
                        evidence.loc[5, "diagnosis"],
                        "complete" if rules else "Inválida",
                    )
                    self.assertEqual(evidence.loc[5, "status_diagnosis"], "LIC-EXC-01")
                    self.assertEqual(evidence.loc[5, "validity_diagnosis"], "equal")
                    self.assertTrue(inferences[OCCURRENCE].isin(evidence.index).all())
                    self.assertNotIn(OCCURRENCE, output.columns)
                    self.assertNotIn(OCCURRENCE, discard_file.columns)
                    for private in (
                        "private-doc",
                        "private-fistel",
                        "private-ato",
                        "829.5",
                    ):
                        self.assertNotIn(private, summary_text)

    def test_failed_persistence_leaves_completed_runs_unchanged(self):
        source = Smp(
            read_cache=True,
            audit_reference=self.reference,
            use_legacy_channels=True,
        )
        self.process(source, self.raw())
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            first = source.save(root)
            marker = (first / "summary.json").read_bytes()
            with self.assertRaises(FileExistsError):
                source.save(root)
            self.process(source, self.raw())
            error = patch.object(Path, "write_text", side_effect=OSError("disk full"))
            with error, self.assertRaisesRegex(OSError, "disk full"):
                source.save(root)
            self.assertEqual(list(root.iterdir()), [first])
            self.assertEqual((first / "summary.json").read_bytes(), marker)

    def test_zero_occurrences_are_a_complete_run(self):
        source = Smp(
            read_cache=True,
            full=True,
            audit_reference=self.reference,
            use_legacy_channels=True,
        )
        self.process(source, self.raw().iloc[:0])
        with tempfile.TemporaryDirectory() as directory:
            run = source.save(Path(directory))
            self.assertEqual(
                json.loads((run / "summary.json").read_text())["input_occurrences"], 0
            )
