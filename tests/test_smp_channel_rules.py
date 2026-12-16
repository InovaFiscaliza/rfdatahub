import json
import tempfile
import unittest
from dataclasses import replace
from decimal import localcontext
from pathlib import Path
from unittest.mock import patch

import pandas as pd

from extracao.constants import COL_GRUPO, COL_GRUPO_PRINCIPAL, COLS_STEL
from extracao.datasources.mosaico import full_columns
from extracao.datasources.smp import Smp
from extracao.smp_channel_rules import (
    Arrangement,
    ChannelRulesError,
    Coverage,
    FrequencyRange,
    diagnose_channel,
    load_channel_catalog,
)


class ChannelCatalogTests(unittest.TestCase):
    def test_catalog_is_default_and_legacy_can_be_selected_for_rollback(self):
        catalog = load_channel_catalog()
        default = Smp()
        legacy = Smp(use_legacy_channels=True)

        self.assertEqual(default.channel_catalog, catalog)
        self.assertEqual(default.output_stem, "smp_catalog")
        self.assertIsNone(legacy.channel_catalog)
        self.assertEqual(legacy.output_stem, "smp")
        with self.assertRaisesRegex(ValueError, "mutually exclusive"):
            Smp(channel_catalog=catalog, use_legacy_channels=True)

    def test_loads_approved_arrangements_without_inventing_pairs(self):
        catalog = load_channel_catalog()
        rules = {rule.id: rule for rule in catalog.rules}

        fdd = rules["850-fdd"]
        self.assertEqual(fdd.arrangement, Arrangement.FDD)
        first = next(fdd.blocks())
        self.assertEqual(first.primary, FrequencyRange(819000, 824000))
        self.assertEqual(first.downlink, FrequencyRange(864000, 869000))
        self.assertEqual(fdd.offset_khz, 45000)

        tdd = rules["26000-tdd"]
        blocks = list(tdd.blocks())
        self.assertEqual(tdd.arrangement, Arrangement.TDD)
        self.assertEqual(len(blocks), 73)
        self.assertEqual(blocks[-1].primary, FrequencyRange(27850000, 27900000))
        self.assertTrue(all(block.downlink is None for block in blocks))
        self.assertIsNone(tdd.offset_khz)

        supplement = rules["1500-supplement"]
        self.assertEqual(supplement.arrangement, Arrangement.SUPPLEMENT)
        self.assertEqual(supplement.alternative_to, "1500-tdd")
        self.assertEqual(list(supplement.blocks()), list(rules["1500-tdd"].blocks()))
        self.assertIsNone(supplement.offset_khz)

    def test_preserves_gaps_and_approved_editorial_normalization(self):
        catalog = load_channel_catalog()
        rules = {rule.id: rule for rule in catalog.rules}
        all_ranges = [
            frequency_range
            for rule in catalog.rules
            for frequency_range in (rule.primary, rule.downlink)
            if frequency_range is not None
        ]
        for gap in (
            FrequencyRange(901000, 905000),
            FrequencyRange(946000, 950000),
            FrequencyRange(1517000, 1518000),
            FrequencyRange(1980000, 2010000),
            FrequencyRange(2170000, 2200000),
        ):
            self.assertFalse(any(rule_range.overlaps(gap) for rule_range in all_ranges))
        rule = rules["4900-tdd"]
        block = next(block for block in rule.blocks() if block.number == 10)
        self.assertEqual(block.primary, FrequencyRange(4875000, 4880000))
        self.assertTrue(any("4.875 a 4.480" in note for note in rule.restrictions))

    def test_rejects_incomplete_invalid_and_conflicting_rules(self):
        path = (
            Path(__file__).resolve().parents[1] / "extracao" / "smp_channel_rules.json"
        )
        for rule_id, updates, message in (
            ("850-fdd", {"downlink_start_khz": None}, "downlink_start_khz"),
            ("850-fdd", {"downlink_start_khz": 820000}, "uplink and downlink overlap"),
            ("850-fdd", {"end_khz": 819000}, "frequency limits"),
            ("850-fdd", {"end_khz": 849001}, "aligned"),
            ("850-fdd", {"source": ""}, "source"),
            ("850-fdd", {"width_khz": True}, "width_khz"),
            ("26000-tdd", {"downlink_start_khz": 30000000}, "only FDD"),
            ("1500-supplement", {"alternative_to": "850-fdd"}, "match its TDD"),
            ("1500-supplement", {"end_khz": 1512000}, "match its TDD"),
            ("2500-tdd", {"end_khz": 2625000}, "overlapping rules"),
        ):
            with self.subTest(
                rule_id=rule_id, updates=updates
            ), tempfile.TemporaryDirectory() as directory:
                data = json.loads(path.read_bytes())
                rule = next(rule for rule in data["rules"] if rule["id"] == rule_id)
                rule.update(updates)
                invalid = Path(directory) / "invalid.json"
                invalid.write_text(json.dumps(data), encoding="utf-8")
                with self.assertRaisesRegex(ChannelRulesError, message):
                    load_channel_catalog(invalid)

    def test_catalog_updates_are_identifiable_without_legacy_fallback(self):
        path = (
            Path(__file__).resolve().parents[1] / "extracao" / "smp_channel_rules.json"
        )
        original = load_channel_catalog()
        with tempfile.TemporaryDirectory() as directory:
            updated = Path(directory) / "updated.json"
            with self.assertRaisesRegex(ChannelRulesError, "updated.json"):
                load_channel_catalog(updated)
            data = json.loads(path.read_bytes())
            data["rules"][0]["restrictions"].append("Updated metadata")
            updated.write_text(json.dumps(data), encoding="utf-8")
            revised = load_channel_catalog(updated)
        self.assertEqual(original.version, revised.version)
        self.assertNotEqual(original.sha256, revised.sha256)


class ChannelDiagnosisTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog = load_channel_catalog()

    def test_coverage_cases_from_prd(self):
        partial = diagnose_channel(self.catalog, "892.75", 5000)
        self.assertEqual(partial.coverage, Coverage.PARTIAL)
        self.assertEqual(
            [(match.rule.id, match.direction) for match in partial.matches],
            [("850-fdd", "downlink")],
        )

        mixed = diagnose_channel(self.catalog, 2625, 20000)
        self.assertEqual(mixed.coverage, Coverage.CONFLICT)
        self.assertEqual(
            {match.rule.arrangement for match in mixed.matches},
            {Arrangement.FDD, Arrangement.TDD},
        )

    def test_exact_boundaries_and_union_of_contiguous_blocks(self):
        downlink = diagnose_channel(self.catalog, 879, 10000)
        self.assertEqual(downlink.coverage, Coverage.COMPLETE)
        self.assertEqual(downlink.matches[0].direction, "downlink")
        self.assertEqual(
            diagnose_channel(self.catalog, 829.5, 5000).coverage, Coverage.COMPLETE
        )
        self.assertEqual(
            diagnose_channel(self.catalog, 2625, 10000).coverage, Coverage.COMPLETE
        )
        with localcontext() as context:
            context.prec = 5
            self.assertEqual(
                diagnose_channel(self.catalog, 2625, "10000.0001").coverage,
                Coverage.CONFLICT,
            )
        self.assertEqual(
            diagnose_channel(self.catalog, 903, 4000).coverage, Coverage.NONE
        )
        self.assertEqual(
            diagnose_channel(self.catalog, 903, 6000).coverage, Coverage.PARTIAL
        )

    def test_contiguous_rules_combine_only_if_offsets_match(self):
        first = next(rule for rule in self.catalog.rules if rule.id == "850-fdd")
        second = replace(
            first,
            id="adjacent-fdd",
            primary=FrequencyRange(849000, 854000),
            downlink=FrequencyRange(894000, 899000),
        )
        catalog = replace(self.catalog, rules=(second, first))
        self.assertEqual(
            diagnose_channel(catalog, 849, 10000).coverage, Coverage.COMPLETE
        )
        mixed = replace(second, downlink=FrequencyRange(895000, 900000))
        catalog = replace(catalog, rules=(mixed, first))
        self.assertEqual(
            diagnose_channel(catalog, 849, 10000).coverage, Coverage.CONFLICT
        )

    def test_frequency_alone_does_not_choose_between_tdd_and_supplement(self):
        result = diagnose_channel(self.catalog, 1432, 10000)
        self.assertEqual(result.coverage, Coverage.CONFLICT)
        self.assertEqual(
            {match.rule.arrangement for match in result.matches},
            {Arrangement.TDD, Arrangement.SUPPLEMENT},
        )

    def test_reports_missing_and_invalid_inputs_by_field(self):
        for frequency, width, issues in (
            (pd.NA, None, ("frequency_missing", "bandwidth_missing")),
            ("", 5000, ("frequency_missing",)),
            (879, float("nan"), ("bandwidth_missing",)),
            (float("inf"), "?", ("frequency_invalid", "bandwidth_invalid")),
            (False, -5000, ("frequency_invalid", "bandwidth_invalid")),
            (879, 0, ("bandwidth_invalid",)),
        ):
            with self.subTest(frequency=frequency, width=width):
                result = diagnose_channel(self.catalog, frequency, width)
                self.assertEqual(result.coverage, Coverage.INVALID_INPUT)
                self.assertEqual(result.issues, issues)
                self.assertEqual(result.matches, ())


class CatalogInferenceTests(unittest.TestCase):
    @staticmethod
    def raw_stations():
        base = {
            "NumFistel": "10",
            "NumServico": "010",
            "NomeEntidade": "Test",
            "SiglaUf": "SP",
            "NomeMunicipio": "São Paulo",
            "CodMunicipio": "3550308",
            "DataValidade": "2030-01-01",
            "Tecnologia": "LTE",
            "Latitude": "-23.5",
            "Longitude": "-46.6",
            "state": "LIC-LIC-01",
            "Log": '[{"Log": "Registro de origem"}]',
        }
        cases = (
            ("879.05", "200KG7W", "FB"),
            ("26325", "20M0G7W", "FB"),
            ("3555", "5M00G7W", "FB"),
            ("1432", "5M00G7W", "FB"),
            ("892.75", "5M00G7W", "FB"),
            ("2625", "20M0G7W", "FB"),
            ("829.5", "5M00G7W", "FB"),
            ("879.5", "0H00G7W", "FB"),
            ("2180", "5M00G7W", "FB"),
            ("884.05", "200KG7W", "ML"),
        )
        return pd.DataFrame(
            [
                dict(
                    base,
                    NumEstacao=str(number),
                    FreqTxMHz=frequency,
                    DesignacaoEmissao=emission,
                    CodTipoClasseEstacao=station_class,
                )
                for number, (frequency, emission, station_class) in enumerate(cases, 1)
            ],
            dtype="string",
        )

    @patch.object(Smp, "read_channels", side_effect=AssertionError("legacy CSV"))
    @patch.object(Smp, "substitute_coordinates", staticmethod(lambda df: df))
    def test_opt_in_retains_observations_and_only_derives_coherent_fdd_uplink(
        self, _read_channels
    ):
        catalog = load_channel_catalog()
        for full, stem in ((False, "smp_catalog"), (True, "smp_catalog_full")):
            with self.subTest(full=full), tempfile.TemporaryDirectory() as directory:
                source = Smp(read_cache=True, full=full, channel_catalog=catalog)
                raw = self.raw_stations()
                source.df = result = source._format(raw.copy())
                observed = result[result["Fonte"] == "MOSAICO-LICENCIAMENTO"]
                inferred = result[result["Fonte"] == "CANALIZACAO-SMP"]
                self.assertEqual(
                    observed["Frequência"].tolist(),
                    raw["FreqTxMHz"].astype(float).tolist(),
                )
                expected_columns = (
                    full_columns(COLS_STEL, (COL_GRUPO, COL_GRUPO_PRINCIPAL))
                    if full
                    else COLS_STEL
                )
                self.assertEqual(result.columns.tolist(), expected_columns)
                self.assertTrue(source.discarded.empty)
                self.assertEqual(inferred["Estação"].tolist(), [1])
                self.assertEqual(inferred["Classe"].tolist(), ["ML"])
                self.assertEqual(inferred["Frequência"].tolist(), [834.05])

                derivation = json.loads(inferred["Log"].item())[-1]
                self.assertEqual(derivation["Original"], "879.05")
                for text in (
                    "origem=MOSAICO-LICENCIAMENTO",
                    "offset_khz=45000",
                    "850-fdd/fdd/downlink",
                    f"catalogo={catalog.version}",
                    f"sha256={catalog.sha256}",
                    "cobertura integral",
                ):
                    self.assertIn(text, derivation["Log"])
                for station, detail in (
                    (2, "26000-tdd/tdd/single"),
                    (3, "3500-tdd/tdd/single"),
                    (4, "1500-supplement/supplement/single"),
                    (5, "cobertura=partial"),
                    (6, "cobertura=conflict"),
                    (7, "850-fdd/fdd/uplink"),
                    (8, "bandwidth_invalid"),
                    (9, "cobertura=none"),
                    (10, "classe de origem ML nao e FB"),
                ):
                    history = json.loads(
                        observed.loc[observed["Estação"] == station, "Log"].item()
                    )
                    self.assertIn(detail, history[-1]["Log"])
                    self.assertEqual(history[0], {"Log": "Registro de origem"})

                folder = Path(directory)
                legacy_stem = Smp(full=full, use_legacy_channels=True).output_stem
                legacy = folder / f"{legacy_stem}.parquet"
                legacy.write_bytes(b"legacy")
                source.save(folder)
                self.assertTrue((folder / f"{stem}.parquet").is_file())
                self.assertEqual(legacy.read_bytes(), b"legacy")
