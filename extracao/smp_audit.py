"""Private occurrence reconciliation for opt-in SMP runs."""

from __future__ import annotations

import json
from collections import Counter
from datetime import datetime
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import TYPE_CHECKING
from uuid import uuid4

import pandas as pd

from .constants import COL_GRUPO, COL_GRUPO_PRINCIPAL
from .smp_quality import QUALITY_POLICY_VERSION, QUALITY_TIMEZONE, diagnose_quality

if TYPE_CHECKING:
    from .datasources.smp import Smp

OCCURRENCE = "_smp_occurrence"
DESIGNATION = "_smp_designation"
TOKEN = "_smp_token"
CHANNEL = "_smp_channel"
RULE = "_smp_rule"
PRIVATE_COLUMNS = (OCCURRENCE, DESIGNATION, TOKEN, CHANNEL, RULE)
_EVIDENCE = (
    "_id",
    "Fistel",
    "Estação",
    "Num_Ato",
    "Serviço",
    "Classe",
    "Tipo_Estação",
    "Tecnologia",
    "Frequência",
    "Classe_Emissão",
    "Largura_Emissão(kHz)",
    "Status",
    "Validade_RF",
    DESIGNATION,
    TOKEN,
)


class SmpAudit:
    def __init__(
        self,
        rows: pd.DataFrame,
        reference: datetime,
        *,
        full: bool,
        version: str,
        fingerprint: str,
    ):
        self.reference_date = diagnose_quality(
            None, None, reference=reference
        ).reference_date
        self.reference = reference
        self.mode = "full" if full else "grouped"
        self.version = version
        self.fingerprint = fingerprint
        self.run_id = uuid4().hex
        self.occurrences = rows.set_index(OCCURRENCE).reindex(columns=_EVIDENCE)
        self._complete = False

    def record_groups(self, rows: pd.DataFrame, *, full: bool) -> None:
        evidence = self.occurrences
        evidence["group"] = rows.set_index(OCCURRENCE)[COL_GRUPO]
        if full:
            evidence["representative"] = evidence.index.astype("Int64")
        else:
            principal = rows.loc[rows[COL_GRUPO_PRINCIPAL].eq("True")]
            representatives = principal.set_index(COL_GRUPO)[OCCURRENCE]
            evidence["representative"] = (
                evidence["group"].map(representatives).astype("Int64")
            )

    def reconcile(
        self, checked: pd.DataFrame, discarded: pd.DataFrame, result: pd.DataFrame
    ) -> None:
        evidence = self.occurrences
        classified = checked
        if discarded.empty:
            discard_output = pd.Series(dtype="Int64")
        else:
            rejected = discarded[checked.columns].reset_index(drop=True)
            discard_output = rejected.reset_index().set_index(OCCURRENCE)["index"]
            classified = pd.concat([checked, rejected], ignore_index=True)
        classified = classified.set_index(OCCURRENCE)
        representative = evidence["representative"]
        observed = result.loc[result["Fonte"].eq("MOSAICO-LICENCIAMENTO")]
        synthetic = result.loc[result["Fonte"].eq("CANALIZACAO-SMP")]
        if len(result) != len(observed) + len(synthetic):
            raise ValueError("SMP audit: unexpected output source")
        output = observed.reset_index().set_index(OCCURRENCE)["index"]
        inferred_sources = pd.Index(synthetic[OCCURRENCE])
        all_representatives = pd.Index(representative.dropna().unique())
        if (
            not classified.index.is_unique
            or not output.index.is_unique
            or not inferred_sources.is_unique
            or not classified.index.difference(all_representatives).empty
            or not all_representatives.difference(classified.index).empty
            or not output.index.difference(checked[OCCURRENCE]).empty
            or not inferred_sources.difference(output.index).empty
        ):
            raise ValueError("SMP audit: occurrences do not reconcile with processing")
        evidence["output_row"] = representative.map(output).astype("Int64")
        evidence["discard_file_row"] = representative.map(discard_output).astype(
            "Int64"
        )
        evidence["disposition"] = "discarded"
        evidence["reason"] = "missing_group_keys"
        evidence.loc[representative.notna(), "reason"] = "location_filter"
        if not discarded.empty:
            rejected = representative.isin(discarded[OCCURRENCE])
            evidence.loc[rejected, "reason"] = "legacy_channel_filter"
        retained = evidence["output_row"].notna()
        evidence.loc[retained, "disposition"] = "retained"
        evidence.loc[retained, "reason"] = "output"
        evidence.loc[
            retained & representative.ne(evidence.index).fillna(False), "reason"
        ] = "group_represented"

        channel = CHANNEL if CHANNEL in classified else "Canalização"
        rule = RULE if RULE in classified else "Blocos_Downlink"
        evidence["diagnosis"] = representative.map(classified[channel]).fillna(
            "not_evaluated"
        )
        evidence["rule"] = representative.map(classified[rule])
        evidence["rule_version"] = self.version
        self._record_quality()
        self.inferences = (
            synthetic[[OCCURRENCE, "Frequência", "Log"]]
            .rename(columns={"Frequência": "inferred_mhz"})
            .rename_axis("output_row")
            .reset_index()
        )
        self._physical = {
            "observed_output_rows": len(observed),
            "inferred_output_rows": len(synthetic),
            "discard_file_rows": len(discarded),
        }
        self._complete = True

    def _record_quality(self) -> None:
        quality = {}
        statuses, validities = [], []
        for key in (
            self.occurrences[["Status", "Validade_RF"]]
            .astype("string")
            .itertuples(index=False, name=None)
        ):
            if key not in quality:
                quality[key] = diagnose_quality(*key, reference=self.reference)
            statuses.append(quality[key].status.value)
            validities.append(quality[key].validity.value)
        self.occurrences["status_diagnosis"] = statuses
        self.occurrences["validity_diagnosis"] = validities

    def summary(self) -> dict:
        breakdown = Counter(
            self.occurrences[
                [
                    "diagnosis",
                    "disposition",
                    "status_diagnosis",
                    "validity_diagnosis",
                    "rule_version",
                ]
            ].itertuples(index=False, name=None)
        )
        return {
            "mode": self.mode,
            "reference": self.reference.isoformat(),
            "reference_date": self.reference_date.isoformat(),
            "timezone": QUALITY_TIMEZONE,
            "rule_version": self.version,
            "rule_sha256": self.fingerprint,
            "quality_policy": QUALITY_POLICY_VERSION,
            "input_occurrences": len(self.occurrences),
            "dispositions": {
                value: int(self.occurrences["disposition"].eq(value).sum())
                for value in ("retained", "quarantined", "discarded")
            },
            **self._physical,
            "counts": [
                {
                    "diagnosis": diagnosis,
                    "disposition": disposition,
                    "status": status,
                    "validity": validity,
                    "version": version,
                    "occurrences": count,
                }
                for (
                    diagnosis,
                    disposition,
                    status,
                    validity,
                    version,
                ), count in sorted(breakdown.items())
            ],
        }

    def save(self, source: Smp, folder: str | Path | None) -> Path:
        if not self._complete:
            raise ValueError("SMP audit: no complete run to save")
        if folder is None:
            raise ValueError("SMP audit: explicitly provide a private local folder")
        root = Path(folder)
        root.mkdir(mode=0o700, parents=True, exist_ok=True)
        destination = root / f"{source.output_stem}-{self.run_id}"
        if destination.exists():
            raise FileExistsError(f"SMP audit: run already saved at {destination}")
        with TemporaryDirectory(prefix=".smp-audit-", dir=root) as staging:
            staging = Path(staging)
            self.occurrences.to_parquet(staging / "occurrences.parquet")
            self.inferences.to_parquet(staging / "inferences.parquet", index=False)
            source._save(source.df, staging, source.output_stem)
            source._save(source.discarded, staging, f"{source.output_stem}_discarded")
            (staging / "summary.json").write_text(
                json.dumps(
                    {"run_id": self.run_id, **self.summary()},
                    ensure_ascii=False,
                    indent=2,
                )
                + "\n",
                encoding="utf-8",
            )
            staging.rename(destination)
        return destination
