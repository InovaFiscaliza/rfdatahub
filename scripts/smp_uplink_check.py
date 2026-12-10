"""Read-only investigation of SMP base stations classified as legacy uplink."""

import argparse
import json
import os
from datetime import date
from decimal import Context, Decimal, InvalidOperation, localcontext
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv
from pyarrow.parquet import ParquetFile
from pymongo import MongoClient
from pymongo.errors import PyMongoError

from extracao.smp_channel_rules import (
    Arrangement,
    Coverage,
    diagnose_channel,
    load_channel_catalog,
)

_CONTEXT = (
    "CodTipoClasseEstacao",
    "formId",
    "Tecnologia",
    "NumServico",
    "NumAto",
    "DesignacaoEmissao",
)
_RANGE_FIELDS = ("FreqInicialMHz", "FreqCentralMHz", "FreqFinalMHz")
_RAW_FIELDS = ("FreqTxMHz", *_CONTEXT)
_SNAPSHOT_FIELDS = (*_RAW_FIELDS, "FreqRxMHz")


def load_cases(snapshot, status=None, valid_after=None):
    """Return historical occurrences for local review, not public reporting."""
    discarded = pd.read_parquet(
        snapshot / "smp_full_discarded.parquet",
        columns=(
            "_id",
            "Classe",
            "Canalização",
            "Status",
            "Validade_RF",
            "Frequência",
            "Largura_Emissão(kHz)",
        ),
    )
    selected = discarded["Classe"].eq("FB") & discarded["Canalização"].eq("Uplink")
    if status is not None:
        selected &= discarded["Status"].eq(status)
    if valid_after is not None:
        validity = pd.to_datetime(
            discarded["Validade_RF"].astype("string"), errors="coerce"
        )
        selected &= validity.gt(pd.Timestamp(valid_after))
    cases = discarded[selected].copy()
    raw_path = snapshot / "smp_raw.parquet"
    fields = set(ParquetFile(raw_path).schema_arrow.names)
    if "_id" not in fields:
        raise ValueError("smp_raw.parquet has no document key (_id)")
    columns = ["_id", *(field for field in _SNAPSHOT_FIELDS if field in fields)]
    ids = cases["_id"].dropna().unique().tolist()
    if ids:
        raw = pd.read_parquet(raw_path, columns=columns, filters=[("_id", "in", ids)])
        result = cases.merge(
            raw,
            on="_id",
            how="left",
            validate="many_to_one",
            indicator="snapshot_match",
        )
    else:
        result = cases.assign(snapshot_match="left_only")
    for field in _SNAPSHOT_FIELDS:
        if field not in result:
            result[field] = pd.NA
    result.attrs["snapshot_fields_unavailable"] = sorted(
        {"consignacao"} | (set(_SNAPSHOT_FIELDS) - fields)
    )
    return result


def read_source(collection, cases):
    """Read only the selected IDs and fields, without changing the projection in production."""
    ids = cases["_id"].dropna().unique().tolist()
    projection = dict.fromkeys((*_RAW_FIELDS, "FreqRxMHz", *_RANGE_FIELDS), 1)
    return {
        row["_id"]: row
        for start in range(0, len(ids), 500)
        for row in collection.find(
            {"_id": {"$in": ids[start : start + 500]}}, projection
        ).max_time_ms(5000)
    }


def _positive(value):
    try:
        number = Decimal(str(value))
    except InvalidOperation:
        return None
    return number if number.is_finite() and number > 0 else None


def review_cases(cases, catalog, documents=None):
    """Attach observed Rx and evidence labels for local use only."""
    evidence = []
    with localcontext(Context(prec=28)):
        columns = ["_id", "Frequência", "Largura_Emissão(kHz)", *_RAW_FIELDS]
        for key, tx, width, cached_tx, *context in cases[columns].itertuples(
            index=False, name=None
        ):
            current = documents.get(key) if documents is not None else None
            tx_number = _positive(tx)
            diagnosis = diagnose_channel(catalog, tx, width)
            match = (
                diagnosis.matches[0]
                if diagnosis.coverage is Coverage.COMPLETE
                else None
            )
            expected = None
            if (
                tx_number is not None
                and match is not None
                and match.direction == "uplink"
                and match.rule.arrangement is Arrangement.FDD
                and match.rule.offset_khz is not None
            ):
                expected = tx_number + Decimal(match.rule.offset_khz).scaleb(-3)

            current_tx = current.get("FreqTxMHz") if current is not None else None
            rx = current.get("FreqRxMHz") if current is not None else None
            rx_number = _positive(rx)
            comparison = "not_comparable"
            if documents is None:
                quality = "source_not_checked"
            elif current is None:
                quality = "source_record_not_found"
            elif "FreqRxMHz" not in current:
                quality = "field_missing"
            elif rx is None or isinstance(rx, str) and not rx.strip():
                quality = "empty"
            elif rx_number is None:
                quality = "invalid"
            else:
                quality = "positive_finite"
                if (
                    tx_number is None
                    or _positive(cached_tx) != tx_number
                    or _positive(current_tx) != tx_number
                    or any(
                        str(value) != str(current.get(field))
                        for field, value in zip(_CONTEXT, context)
                    )
                ):
                    comparison = "context_not_confirmed"
                elif rx_number == tx_number:
                    comparison = "same_as_tx"
                elif expected is not None:
                    comparison = (
                        "matches_catalog_pair"
                        if rx_number == expected
                        else "differs_from_catalog_pair"
                    )

            evidence.append(
                {
                    "source_FreqTxMHz": current_tx,
                    "source_FreqRxMHz": rx,
                    **{
                        field: current.get(field) if current is not None else None
                        for field in _RANGE_FIELDS
                    },
                    "rx_quality": quality,
                    "rx_comparison": comparison,
                }
            )
    observations = pd.DataFrame(
        evidence,
        index=cases.index,
        columns=[
            "source_FreqTxMHz",
            "source_FreqRxMHz",
            *_RANGE_FIELDS,
            "rx_quality",
            "rx_comparison",
        ],
    )
    return cases.assign(**dict(observations.items()))


def summary(review, catalog):
    """Allowlist aggregate fields; never include station IDs, acts or frequencies."""
    return {
        "occurrences": len(review),
        "snapshot_matches": int(review["snapshot_match"].eq("both").sum()),
        "snapshot_fields_unavailable": review.attrs["snapshot_fields_unavailable"],
        "snapshot_fields_present": {
            field: int(
                review[field].astype("string").str.strip().fillna("").ne("").sum()
            )
            for field in _SNAPSHOT_FIELDS
        },
        "catalog_version": catalog.version,
        "catalog_sha256": catalog.sha256,
        "rx_quality": review["rx_quality"].value_counts().to_dict(),
        "rx_comparison": review["rx_comparison"].value_counts().to_dict(),
        "source_range_fields_present": {
            field: int(review[field].notna().sum()) for field in _RANGE_FIELDS
        },
        "consignment": "not_verified",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path)
    parser.add_argument("--status")
    parser.add_argument("--valid-after", type=date.fromisoformat)
    parser.add_argument("--check-source", action="store_true")
    args = parser.parse_args()
    cases = load_cases(args.snapshot, args.status, args.valid_after)
    catalog = load_channel_catalog()
    documents = None
    if args.check_source:
        load_dotenv()
        uri = os.getenv("MONGO_URI")
        if not uri:
            parser.exit(1, "Fonte não consultada: MONGO_URI não configurada.\n")
        try:
            with MongoClient(
                uri,
                serverSelectionTimeoutMS=3000,
                connectTimeoutMS=3000,
                socketTimeoutMS=7000,
            ) as client:
                documents = read_source(client.sms.licenciamento, cases)
        except PyMongoError as error:
            parser.exit(1, f"Fonte não consultada: {type(error).__name__}.\n")
    print(
        json.dumps(summary(review_cases(cases, catalog, documents), catalog), indent=2)
    )


if __name__ == "__main__":
    main()
