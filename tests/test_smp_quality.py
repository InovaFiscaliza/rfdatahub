import unittest
from datetime import date, datetime, timezone

import pandas as pd

from extracao.smp_quality import StatusQuality, ValidityQuality, diagnose_quality


class SmpQualityTests(unittest.TestCase):
    reference = datetime(2026, 12, 10, 1, tzinfo=timezone.utc)

    def test_distinguishes_raw_status_without_overriding_validity(self):
        for status, validity, expected_status, expected_validity in (
            (
                " LIC-LIC-01 ",
                "2026-12-08",
                StatusQuality.LICENSED_CODE,
                ValidityQuality.BEFORE,
            ),
            (
                "LIC-EXC-01",
                "2026-12-10",
                StatusQuality.EXCLUDED_CODE,
                ValidityQuality.AFTER,
            ),
            (pd.NA, "2026-12-09", StatusQuality.MISSING, ValidityQuality.EQUAL),
            (" ", "2026-12-10", StatusQuality.MISSING, ValidityQuality.AFTER),
            ("unexpected", None, StatusQuality.UNKNOWN, ValidityQuality.MISSING),
        ):
            with self.subTest(status=status, validity=validity):
                result = diagnose_quality(status, validity, reference=self.reference)
                self.assertEqual(result.status, expected_status)
                self.assertEqual(result.validity, expected_validity)

    def test_compares_civil_dates_in_sao_paulo_at_midnight(self):
        for value, expected in (
            (date(2026, 12, 9), ValidityQuality.EQUAL),
            ("2026-12-10T02:59:59.999999Z", ValidityQuality.EQUAL),
            ("2026-12-10T03:00:00Z", ValidityQuality.AFTER),
            ("2026-12-09T23:00:00-03:00", ValidityQuality.EQUAL),
        ):
            with self.subTest(value=value):
                result = diagnose_quality("LIC-LIC-01", value, reference=self.reference)
                self.assertEqual(result.reference_date, date(2026, 12, 9))
                self.assertEqual(result.validity, expected)

    def test_distinguishes_missing_from_unreadable_validity(self):
        for value in ("", None, pd.NA, pd.NaT, float("nan")):
            with self.subTest(value=value):
                result = diagnose_quality(None, value, reference=self.reference)
                self.assertEqual(result.validity, ValidityQuality.MISSING)
        for value in (
            "2026-02-30",
            "09/12/2026",
            "2026-12-09T12:00",
            "2026-12-09T12:00+03:60",
            datetime(2026, 12, 9, 12),
            20261209,
        ):
            with self.subTest(value=value):
                result = diagnose_quality(None, value, reference=self.reference)
                self.assertEqual(result.validity, ValidityQuality.UNREADABLE)

    def test_rejects_implicit_or_naive_reference(self):
        for reference in (None, pd.NaT, date(2026, 12, 10), datetime(2026, 12, 10)):
            with self.subTest(reference=reference), self.assertRaisesRegex(
                ValueError, "timezone-aware"
            ):
                diagnose_quality(None, None, reference=reference)
