"""Deterministic CSV and TXF importers for Form 1099-B / Form 8949 capital asset transactions."""

from __future__ import annotations

import csv
import uuid
from datetime import UTC, date, datetime
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Any

from swiftfile.ingest.models import IngestionResult, ParsedDocumentCandidate

# Standard TXF v042 record codes for Schedule D / Form 8949 capital gains
_TXF_SHORT_COVERED = {"321", "711"}
_TXF_SHORT_UNCOVERED = {"712"}
_TXF_LONG_COVERED = {"323", "713"}
_TXF_LONG_UNCOVERED = {"714"}
_TXF_ALL_1099B = _TXF_SHORT_COVERED | _TXF_SHORT_UNCOVERED | _TXF_LONG_COVERED | _TXF_LONG_UNCOVERED


def _parse_money_cents(raw: str) -> int:
    cleaned = raw.strip().replace("$", "").replace(",", "")
    if not cleaned:
        return 0
    if cleaned.startswith("(") and cleaned.endswith(")"):
        cleaned = "-" + cleaned[1:-1]
    try:
        return int((Decimal(cleaned) * Decimal(100)).to_integral_value())
    except InvalidOperation:
        return 0


def _parse_date(raw: str) -> date | None:
    text = raw.strip()
    if not text or text.upper() in {"VARIOUS", "N/A", "-"}:
        return None
    for fmt in ("%Y-%m-%d", "%m/%d/%Y", "%m/%d/%y", "%Y/%m/%d"):
        try:
            return datetime.strptime(text, fmt).replace(tzinfo=UTC).date()
        except ValueError:
            continue
    return None


def parse_txf_1099b(
    path: Path,
    *,
    filer_id: str = "filer_1",
    broker_name: str | None = None,
) -> IngestionResult:
    """Parse a Tax Exchange Format (.txf) brokerage file into a candidate Form1099B."""
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    lots: list[dict[str, Any]] = []
    warnings: list[str] = []

    current_code: str | None = None
    in_detail = False
    desc = ""
    acq_str = ""
    sold_str = ""
    basis_str = ""
    proceeds_str = ""
    wash_str = ""

    def _flush() -> None:
        nonlocal current_code, in_detail, desc, acq_str, sold_str, basis_str, proceeds_str, wash_str
        if current_code in _TXF_ALL_1099B and in_detail:
            sold_dt = _parse_date(sold_str)
            if sold_dt is None:
                warnings.append(f"Skipped TXF lot {desc!r} with unparseable sale date {sold_str!r}.")
            else:
                acq_dt = _parse_date(acq_str)
                term = (
                    "short"
                    if current_code in (_TXF_SHORT_COVERED | _TXF_SHORT_UNCOVERED)
                    else "long"
                )
                covered = current_code in (_TXF_SHORT_COVERED | _TXF_LONG_COVERED)
                wash_cents = abs(_parse_money_cents(wash_str))
                lots.append(
                    {
                        "description": desc or "Security",
                        "date_acquired": acq_dt.isoformat() if acq_dt else None,
                        "date_sold": sold_dt.isoformat(),
                        "proceeds": _parse_money_cents(proceeds_str),
                        "cost_basis": _parse_money_cents(basis_str),
                        "adjustment_code": "W" if wash_cents > 0 else None,
                        "adjustment_amount": wash_cents,
                        "term": term,
                        "basis_reported_to_irs": covered,
                    }
                )
        current_code = None
        in_detail = False
        desc = acq_str = sold_str = basis_str = proceeds_str = wash_str = ""

    for raw_line in lines:
        line = raw_line.strip()
        if not line:
            continue
        if line == "^":
            _flush()
            continue
        tag, body = line[0], line[1:].strip()
        if tag == "T" and body == "D":
            in_detail = True
        elif tag == "N":
            current_code = body
        elif tag == "P":
            desc = body
        elif tag == "D":
            if not acq_str:
                acq_str = body
            else:
                sold_str = body
        elif tag == "$":
            if not basis_str:
                basis_str = body
            elif not proceeds_str:
                proceeds_str = body
            else:
                wash_str = body
    _flush()

    candidate = ParsedDocumentCandidate(
        doc_type="1099_b",
        payload={
            "id": f"1099b_{uuid.uuid4().hex[:8]}",
            "recipient_filer_id": filer_id,
            "broker_name": broker_name or path.stem,
            "lots": lots,
            "federal_income_tax_withheld": 0,
        },
        extracted_fields=("lots",) if lots else (),
        warnings=tuple(warnings),
    )
    return IngestionResult(
        source_path=str(path),
        file_kind="txf",
        is_scanned_pdf=False,
        candidates=(candidate,),
        warnings=tuple(warnings),
    )


def _find_col(headers: dict[str, str], aliases: tuple[str, ...]) -> str | None:
    for alias in aliases:
        if alias in headers:
            return headers[alias]
    return None


def parse_csv_1099b(
    path: Path,
    *,
    filer_id: str = "filer_1",
    broker_name: str | None = None,
) -> IngestionResult:
    """Parse a brokerage CSV export of 1099-B / Form 8949 transactions."""
    lots: list[dict[str, Any]] = []
    warnings: list[str] = []

    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        if not reader.fieldnames:
            return IngestionResult(
                source_path=str(path),
                file_kind="csv",
                is_scanned_pdf=False,
                warnings=("CSV file has no header row.",),
            )
        norm_headers = {h.strip().lower(): h for h in reader.fieldnames}
        col_desc = _find_col(
            norm_headers, ("description", "security", "symbol", "asset", "property")
        )
        col_acq = _find_col(
            norm_headers, ("date acquired", "date_acquired", "acquired", "purchase date")
        )
        col_sold = _find_col(
            norm_headers, ("date sold", "date_sold", "sold", "sale date", "date disposed")
        )
        col_proc = _find_col(norm_headers, ("proceeds", "sales price", "sale proceeds"))
        col_basis = _find_col(norm_headers, ("cost basis", "cost_basis", "basis", "cost"))
        col_wash = _find_col(
            norm_headers, ("wash sale", "wash_sale", "wash sale loss disallowed", "adjustment")
        )
        col_term = _find_col(norm_headers, ("term", "holding period", "short/long"))
        col_covered = _find_col(norm_headers, ("covered", "basis reported", "basis_reported_to_irs"))

        if not col_sold or not col_proc:
            return IngestionResult(
                source_path=str(path),
                file_kind="csv",
                is_scanned_pdf=False,
                warnings=(
                    "CSV is missing required columns (expected at least Date Sold and Proceeds).",
                ),
            )

        for row_num, row in enumerate(reader, start=2):
            sold_dt = _parse_date(row.get(col_sold, ""))
            if sold_dt is None:
                warnings.append(f"Row {row_num}: skipped due to invalid Date Sold.")
                continue
            acq_dt = _parse_date(row.get(col_acq, "")) if col_acq else None
            raw_term = (row.get(col_term, "") if col_term else "").strip().lower()
            if "short" in raw_term or raw_term == "st":
                term = "short"
            elif "long" in raw_term or raw_term == "lt":
                term = "long"
            elif acq_dt is not None:
                term = "long" if (sold_dt - acq_dt).days > 365 else "short"
            else:
                term = "long"

            covered_raw = (row.get(col_covered, "yes") if col_covered else "yes").strip().lower()
            covered = covered_raw not in {"no", "false", "0", "noncovered", "uncovered"}
            wash_cents = abs(_parse_money_cents(row.get(col_wash, ""))) if col_wash else 0

            lots.append(
                {
                    "description": (row.get(col_desc, "") if col_desc else "").strip() or "Security",
                    "date_acquired": acq_dt.isoformat() if acq_dt else None,
                    "date_sold": sold_dt.isoformat(),
                    "proceeds": _parse_money_cents(row.get(col_proc, "")),
                    "cost_basis": _parse_money_cents(row.get(col_basis, "")) if col_basis else 0,
                    "adjustment_code": "W" if wash_cents > 0 else None,
                    "adjustment_amount": wash_cents,
                    "term": term,
                    "basis_reported_to_irs": covered,
                }
            )

    candidate = ParsedDocumentCandidate(
        doc_type="1099_b",
        payload={
            "id": f"1099b_{uuid.uuid4().hex[:8]}",
            "recipient_filer_id": filer_id,
            "broker_name": broker_name or path.stem,
            "lots": lots,
            "federal_income_tax_withheld": 0,
        },
        extracted_fields=("lots",) if lots else (),
        warnings=tuple(warnings),
    )
    return IngestionResult(
        source_path=str(path),
        file_kind="csv",
        is_scanned_pdf=False,
        candidates=(candidate,),
        warnings=tuple(warnings),
    )


def parse_document_file(
    path: Path,
    *,
    filer_id: str = "filer_1",
) -> IngestionResult:
    """Dispatch digital PDF, CSV, or TXF source documents to the appropriate parser."""
    from swiftfile.ingest.pdf_parser import parse_digital_pdf

    suffix = path.suffix.lower()
    if suffix == ".pdf":
        return parse_digital_pdf(path, filer_id=filer_id)
    if suffix == ".txf":
        return parse_txf_1099b(path, filer_id=filer_id)
    if suffix == ".csv":
        return parse_csv_1099b(path, filer_id=filer_id)
    return IngestionResult(
        source_path=str(path),
        file_kind="unknown",
        is_scanned_pdf=False,
        warnings=(f"Unsupported file type {suffix!r}. Supported: .pdf, .csv, .txf.",),
    )
