"""Versioned SMP channel catalog, independent of the legacy pipeline."""

from __future__ import annotations

import json
from dataclasses import dataclass
from datetime import date
from decimal import Context, Decimal, DecimalException, Inexact, localcontext
from enum import Enum
from hashlib import sha256
from itertools import combinations, product
from pathlib import Path
from typing import Iterator, Literal

import pandas as pd

_CATALOG = Path(__file__).with_name("smp_channel_rules.json")


class Arrangement(str, Enum):
    FDD = "fdd"
    TDD = "tdd"
    SUPPLEMENT = "supplement"


class ChannelRulesError(ValueError):
    """Invalid or unreadable SMP channel catalog."""


@dataclass(frozen=True)
class FrequencyRange:
    start_khz: int
    end_khz: int

    def overlaps(self, other: FrequencyRange) -> bool:
        return max(self.start_khz, other.start_khz) < min(self.end_khz, other.end_khz)


@dataclass(frozen=True)
class ChannelBlock:
    number: int
    primary: FrequencyRange
    downlink: FrequencyRange | None


@dataclass(frozen=True)
class ChannelRule:
    id: str
    arrangement: Arrangement
    primary: FrequencyRange
    width_khz: int
    first_block: int
    source: str
    restrictions: tuple[str, ...]
    downlink: FrequencyRange | None = None
    alternative_to: str | None = None

    @property
    def offset_khz(self) -> int | None:
        if self.downlink is not None:
            return self.downlink.start_khz - self.primary.start_khz
        return None

    def blocks(self) -> Iterator[ChannelBlock]:
        """For FDD, primary is uplink; otherwise it is the single frequency."""
        offset = self.offset_khz
        for index, start in enumerate(
            range(self.primary.start_khz, self.primary.end_khz, self.width_khz)
        ):
            downlink = (
                FrequencyRange(start + offset, start + offset + self.width_khz)
                if offset is not None
                else None
            )
            yield ChannelBlock(
                self.first_block + index,
                FrequencyRange(start, start + self.width_khz),
                downlink,
            )


@dataclass(frozen=True)
class ChannelCatalog:
    """Service 010 rules; valid_from is the effective date of Resolution 773."""

    version: str
    sha256: str
    service: str
    valid_from: date
    reviewed_on: date
    sources: tuple[str, ...]
    rules: tuple[ChannelRule, ...]


class Coverage(str, Enum):
    COMPLETE = "completa"
    PARTIAL = "parcial"
    NONE = "nenhuma"
    CONFLICT = "conflito"
    INVALID_INPUT = "entrada_inválida"


@dataclass(frozen=True)
class ChannelMatch:
    rule: ChannelRule
    direction: Literal["uplink", "downlink", "single"]
    frequency_range: FrequencyRange


@dataclass(frozen=True)
class ChannelDiagnosis:
    coverage: Coverage
    matches: tuple[ChannelMatch, ...] = ()
    issues: tuple[str, ...] = ()


def _diagnostic_number(value: object, field: str) -> tuple[Decimal | None, str | None]:
    if isinstance(value, str):
        missing = not value.strip()
    elif isinstance(value, Decimal):
        missing = value.is_nan()
    else:
        missing = pd.api.types.is_scalar(value) and pd.isna(value)
    if missing:
        return None, f"{field}_missing"
    try:
        number = Decimal(str(value))
    except DecimalException:
        return None, f"{field}_inválido"
    if not number.is_finite() or number <= 0:
        return None, f"{field}_inválido"
    return number, None


def diagnose_channel(
    catalog: ChannelCatalog, frequency_mhz: object, bandwidth_khz: object
) -> ChannelDiagnosis:
    """Check coverage, not licensing. A block that only touches an edge is ignored.

    Exact fits count. Contiguous blocks combine only with the same arrangement,
    direction, and offset. Incompatible matches take precedence over gaps.
    """
    center, frequency_issue = _diagnostic_number(frequency_mhz, "frequency")
    width, bandwidth_issue = _diagnostic_number(bandwidth_khz, "bandwidth")
    if center is None or width is None:
        issues = tuple(issue for issue in (frequency_issue, bandwidth_issue) if issue)
        return ChannelDiagnosis(Coverage.INVALID_INPUT, issues=issues)

    with localcontext(Context(prec=28)) as context:
        context.traps[Inexact] = True
        try:
            center_khz = center * 1000
        except DecimalException:
            return ChannelDiagnosis(
                Coverage.INVALID_INPUT, issues=("frequência_inválida",)
            )
        try:
            half_width = width / 2
            start, end = center_khz - half_width, center_khz + half_width
        except DecimalException:
            return ChannelDiagnosis(
                Coverage.INVALID_INPUT, issues=("largura_de_banda_inválida",)
            )
    if not start < center_khz < end:
        return ChannelDiagnosis(Coverage.INVALID_INPUT, issues=("largura_de_banda_inválida",))

    matches = []
    for rule in catalog.rules:
        if rule.downlink is None:
            links = (ChannelMatch(rule, "single", rule.primary),)
        else:
            links = (
                ChannelMatch(rule, "uplink", rule.primary),
                ChannelMatch(rule, "downlink", rule.downlink),
            )
        matches.extend(
            link
            for link in links
            if link.frequency_range.start_khz < end
            and link.frequency_range.end_khz > start
        )
    if not matches:
        return ChannelDiagnosis(Coverage.NONE)

    matches.sort(key=lambda match: match.frequency_range.start_khz)
    matched = tuple(matches)
    signatures = {
        (match.rule.arrangement, match.direction, match.rule.offset_khz)
        for match in matched
    }
    if len(signatures) > 1:
        return ChannelDiagnosis(Coverage.CONFLICT, matched)

    covered = start
    for match in matched:
        if match.frequency_range.start_khz > covered:
            break
        covered = max(covered, match.frequency_range.end_khz)
    status = Coverage.COMPLETE if covered >= end else Coverage.PARTIAL
    return ChannelDiagnosis(status, matched)


def _fields(value, required, optional=()):
    if not isinstance(value, dict):
        raise TypeError("expected an object")
    missing = set(required) - value.keys()
    unknown = value.keys() - set(required) - set(optional)
    if missing or unknown:
        raise ValueError(
            f"missing fields: {sorted(missing)}; unknown fields: {sorted(unknown)}"
        )


def _text(value, field) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{field} must be nonempty text")
    return value


def _texts(value, field) -> tuple[str, ...]:
    if not isinstance(value, list) or not value:
        raise ValueError(f"{field} must be a nonempty list")
    return tuple(_text(item, field) for item in value)


def _integer(value, field) -> int:
    if type(value) is not int or value <= 0:
        raise ValueError(f"{field} must be a positive integer")
    return value


def _parse_rule(raw) -> ChannelRule:
    _fields(
        raw,
        (
            "id",
            "arrangement",
            "start_khz",
            "end_khz",
            "width_khz",
            "first_block",
            "source",
            "restrictions",
        ),
        ("downlink_start_khz", "alternative_to"),
    )
    arrangement = Arrangement(raw["arrangement"])
    start = _integer(raw["start_khz"], "start_khz")
    end = _integer(raw["end_khz"], "end_khz")
    width = _integer(raw["width_khz"], "width_khz")
    if end <= start or (end - start) % width:
        raise ValueError("frequency limits must be increasing and aligned to width_khz")
    primary = FrequencyRange(start, end)
    downlink = None
    if arrangement is Arrangement.FDD:
        base = _integer(raw.get("downlink_start_khz"), "downlink_start_khz")
        downlink = FrequencyRange(base, base + end - start)
        if primary.overlaps(downlink):
            raise ValueError("FDD uplink and downlink overlap")
    elif "downlink_start_khz" in raw:
        raise ValueError("only FDD can specify a paired downlink")
    alternative = None
    if arrangement is Arrangement.SUPPLEMENT:
        alternative = _text(raw.get("alternative_to"), "alternative_to")
    elif "alternative_to" in raw:
        raise ValueError("only a supplement can specify alternative_to")
    return ChannelRule(
        _text(raw["id"], "id"),
        arrangement,
        primary,
        width,
        _integer(raw["first_block"], "first_block"),
        _text(raw["source"], "source"),
        _texts(raw["restrictions"], "restrictions"),
        downlink,
        alternative,
    )


def _validate_relationships(rules: tuple[ChannelRule, ...]) -> None:
    by_id = {rule.id: rule for rule in rules}
    if len(by_id) != len(rules):
        raise ValueError("duplicate rule id")
    for rule in rules:
        if rule.alternative_to is not None:
            host = by_id.get(rule.alternative_to)
            if (
                host is None
                or host.arrangement is not Arrangement.TDD
                or (host.primary, host.width_khz, host.first_block)
                != (rule.primary, rule.width_khz, rule.first_block)
            ):
                raise ValueError(f"{rule.id}: supplement must match its TDD blocks")
    for left, right in combinations(rules, 2):
        if left.alternative_to == right.id or right.alternative_to == left.id:
            continue
        left_links = (left.primary, left.downlink)
        right_links = (right.primary, right.downlink)
        if any(
            a.overlaps(b)
            for a, b in product(left_links, right_links)
            if a is not None and b is not None
        ):
            raise ValueError(f"overlapping rules: {left.id} and {right.id}")


def _json_object(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("duplicate JSON field")
    return result


def load_channel_catalog(path: Path = _CATALOG) -> ChannelCatalog:
    """Load and validate an opt-in catalog; never fall back to legacy rules."""
    try:
        content = path.read_bytes()
        raw = json.loads(content, object_pairs_hook=_json_object)
        _fields(
            raw,
            (
                "version",
                "frequency_unit",
                "service",
                "valid_from",
                "reviewed_on",
                "sources",
                "rules",
            ),
        )
        if raw["frequency_unit"] != "kHz" or raw["service"] != "010":
            raise ValueError("expected kHz and SMP service 010")
        if not isinstance(raw["rules"], list) or not raw["rules"]:
            raise ValueError("rules must be a nonempty list")
        rules = []
        for index, entry in enumerate(raw["rules"], start=1):
            try:
                rules.append(_parse_rule(entry))
            except (TypeError, ValueError) as error:
                raise ValueError(f"rule {index}: {error}") from error
        catalog = ChannelCatalog(
            _text(raw["version"], "version"),
            sha256(content).hexdigest(),
            raw["service"],
            date.fromisoformat(_text(raw["valid_from"], "valid_from")),
            date.fromisoformat(_text(raw["reviewed_on"], "reviewed_on")),
            _texts(raw["sources"], "sources"),
            tuple(rules),
        )
        if catalog.reviewed_on < catalog.valid_from:
            raise ValueError("reviewed_on precedes valid_from")
        _validate_relationships(catalog.rules)
        return catalog
    except (OSError, TypeError, ValueError) as error:
        raise ChannelRulesError(f"{path}: {error}") from error
