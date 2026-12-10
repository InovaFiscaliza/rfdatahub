import json
import tempfile
import unittest
from datetime import date
from pathlib import Path

import pandas as pd

from extracao.smp_channel_rules import load_channel_catalog
from scripts.smp_uplink_check import load_cases, review_cases, summary


class SmpUplinkCheckTests(unittest.TestCase):
    def test_review_preserves_occurrences_and_only_exports_aggregates(self):
        station = {
            "_id": "local-test-id",
            "FreqTxMHz": "829.5",
            "CodTipoClasseEstacao": "FB",
            "formId": "base",
            "Tecnologia": "LTE",
            "NumServico": "010",
            "NumAto": "local-test-act",
            "DesignacaoEmissao": "5M00G7W 1M00G7W",
        }
        row = {
            "_id": station["_id"],
            "Classe": "FB",
            "Canalização": "Uplink",
            "Status": "LIC-LIC-01",
            "Validade_RF": "2027-01-01",
            "Frequência": "829.5",
            "Largura_Emissão(kHz)": "5000",
        }
        with tempfile.TemporaryDirectory() as directory:
            snapshot = Path(directory)
            pd.DataFrame([station]).to_parquet(snapshot / "smp_raw.parquet")
            pd.DataFrame(
                [
                    row,
                    dict(row, **{"Largura_Emissão(kHz)": "1000"}),
                    dict(row, Classe="ML"),
                    dict(row, Validade_RF="2026-11-30"),
                ]
            ).to_parquet(snapshot / "smp_full_discarded.parquet")
            cases = load_cases(snapshot, "LIC-LIC-01", date(2026, 11, 30))
            empty = load_cases(snapshot, "unknown")

        catalog = load_channel_catalog()
        current = dict(station, FreqRxMHz=874.5)
        review = review_cases(cases, catalog, {station["_id"]: current})
        self.assertEqual(len(review), 2)
        self.assertEqual(review["FreqTxMHz"].tolist(), ["829.5", "829.5"])
        self.assertEqual(review["source_FreqRxMHz"].tolist(), [874.5, 874.5])
        report = summary(review, catalog)
        self.assertEqual(report["rx_comparison"], {"matches_catalog_pair": 2})
        self.assertIn("FreqRxMHz", report["snapshot_fields_unavailable"])
        for token in ("local-test-id", "local-test-act", "829.5", "874.5", "5M00G7W"):
            self.assertNotIn(token, json.dumps(report))
        self.assertEqual(
            summary(review_cases(empty, catalog), catalog)["occurrences"], 0
        )

        for evidence, quality, comparison in (
            (None, "source_not_checked", "not_comparable"),
            ({}, "source_record_not_found", "not_comparable"),
            ({station["_id"]: station}, "field_missing", "not_comparable"),
            (
                {station["_id"]: dict(station, FreqRxMHz=None)},
                "empty",
                "not_comparable",
            ),
            ({station["_id"]: dict(station, FreqRxMHz=0)}, "invalid", "not_comparable"),
            (
                {station["_id"]: dict(station, FreqRxMHz=830)},
                "positive_finite",
                "differs_from_catalog_pair",
            ),
            (
                {station["_id"]: dict(station, FreqRxMHz=829.5)},
                "positive_finite",
                "same_as_tx",
            ),
            (
                {station["_id"]: dict(current, FreqTxMHz=830)},
                "positive_finite",
                "context_not_confirmed",
            ),
        ):
            with self.subTest(quality=quality, comparison=comparison):
                result = review_cases(cases.iloc[:1], catalog, evidence)
                self.assertEqual(result["rx_quality"].item(), quality)
                self.assertEqual(result["rx_comparison"].item(), comparison)
