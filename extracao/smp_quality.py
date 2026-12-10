"""SMP status and RF validity diagnostics, without filtering station records."""

from __future__ import annotations

import re
from dataclasses import dataclass
from datetime import date, datetime
from enum import Enum

import pandas as pd

QUALITY_POLICY_VERSION = "2026-12-10.1"
QUALITY_TIMEZONE = "America/Sao_Paulo"
_ISO_DATE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
_ISO_TIMESTAMP = re.compile(
    r"[0-9]{4}-[0-9]{2}-[0-9]{2}[T ](?:[01][0-9]|2[0-3]):[0-5][0-9]"
    r"(?::[0-5][0-9](?:\.[0-9]{1,9})?)?(?:Z|[+-](?:[01][0-9]|2[0-3]):[0-5][0-9])"
)


class StatusQuality(str, Enum):
    LICENSED_CODE = "LIC-LIC-01"
    EXCLUDED_CODE = "LIC-EXC-01"
    MISSING = "missing"
    UNKNOWN = "unknown"


class ValidityQuality(str, Enum):
    BEFORE = "before"
    EQUAL = "equal"
    AFTER = "after"
    MISSING = "missing"
    UNREADABLE = "unreadable"


@dataclass(frozen=True)
class QualityDiagnosis:
    status: StatusQuality
    validity: ValidityQuality
    reference_date: date


def _missing(value: object) -> bool:
    if isinstance(value, str):
        return not value.strip()
    return pd.api.types.is_scalar(value) and bool(pd.isna(value))


def _civil_date(value: object) -> date:
    if isinstance(value, str):
        value = value.strip()
        if _ISO_DATE.fullmatch(value):
            return date.fromisoformat(value)
        if _ISO_TIMESTAMP.fullmatch(value):
            value = pd.Timestamp(value)
    if isinstance(value, datetime):
        if value.utcoffset() is None:
            raise ValueError("timestamp must have an explicit timezone")
        return pd.Timestamp(value).tz_convert(QUALITY_TIMEZONE).date()
    if isinstance(value, date):
        return value
    raise ValueError("expected an ISO date or a timezone-aware timestamp")


def diagnose_quality(
    status: object, validity: object, *, reference: datetime
) -> QualityDiagnosis:
    """Report source status and civil-date relation, not legal validity."""
    if (
        not isinstance(reference, datetime)
        or _missing(reference)
        or reference.utcoffset() is None
    ):
        raise ValueError("reference must be an explicit timezone-aware datetime")
    reference_date = _civil_date(reference)

    if _missing(status):
        status_quality = StatusQuality.MISSING
    elif isinstance(status, str) and status.strip() == StatusQuality.LICENSED_CODE:
        status_quality = StatusQuality.LICENSED_CODE
    elif isinstance(status, str) and status.strip() == StatusQuality.EXCLUDED_CODE:
        status_quality = StatusQuality.EXCLUDED_CODE
    else:
        status_quality = StatusQuality.UNKNOWN

    if _missing(validity):
        validity_quality = ValidityQuality.MISSING
    else:
        try:
            validity_date = _civil_date(validity)
        except (ValueError, OverflowError):
            validity_quality = ValidityQuality.UNREADABLE
        else:
            if validity_date < reference_date:
                validity_quality = ValidityQuality.BEFORE
            elif validity_date > reference_date:
                validity_quality = ValidityQuality.AFTER
            else:
                validity_quality = ValidityQuality.EQUAL
    return QualityDiagnosis(status_quality, validity_quality, reference_date)
