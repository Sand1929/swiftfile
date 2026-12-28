"""Deterministic digital PDF parser for W-2 and 1099 forms (no OCR in v1)."""

from __future__ import annotations

import re
import uuid
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Any

import pymupdf

from swiftfile.ingest.form1099b_parser import has_1099b_or_da_tables, parse_1099b_pdf_detailed
from swiftfile.ingest.models import IngestionResult, ParsedDocumentCandidate, SupportedDocType
from swiftfile.ingest.w2_parser import parse_w2

_MIN_TEXT_CHARS_FOR_DIGITAL_PDF = 25
_MONEY_RE = re.compile(r"\$?\s*([0-9]{1,3}(?:,[0-9]{3})*(?:\.[0-9]{2})?|[0-9]+(?:\.[0-9]{2})?)")


def _money_str_to_cents(raw: str) -> int:
    cleaned = raw.replace(",", "").replace("$", "").strip()
    try:
        dec = Decimal(cleaned)
    except InvalidOperation:
        return 0
    return int((dec * Decimal(100)).to_integral_value())


def _extract_after(text: str, patterns: tuple[str, ...]) -> int | None:
    for pat in patterns:
        match = re.search(pat, text, re.IGNORECASE | re.DOTALL)
        if match:
            m_money = _MONEY_RE.search(match.group(1))
            if m_money:
                return _money_str_to_cents(m_money.group(1))
    return None


def _classify_pdf_text(text: str) -> SupportedDocType:
    upper = text.upper()
    if re.search(r"\bFORM\s+W-2\b|\bWAGE\s+AND\s+TAX\s+STATEMENT\b", upper):
        return "w2"
    if (
        "1099-B" in upper
        or "1099-DA" in upper
        or "PROCEEDS FROM BROKER" in upper
        or "DIGITAL ASSET PROCEEDS" in upper
    ):
        return "1099_b"
    if "1099-INT" in upper or "INTEREST INCOME" in upper:
        return "1099_int"
    if "1099-DIV" in upper or "DIVIDENDS AND DISTRIBUTIONS" in upper:
        return "1099_div"
    if "1099-NEC" in upper or "NONEMPLOYEE COMPENSATION" in upper:
        return "1099_nec"
    if "1099-G" in upper or "CERTAIN GOVERNMENT PAYMENTS" in upper:
        return "1099_g"
    if "1099-R" in upper or "DISTRIBUTIONS FROM PENSIONS" in upper:
        return "1099_r"
    if re.search(r"\bW-2\b", upper) and "WAGES" in upper:
        return "w2"
    return "unknown"


def _extract_1099_int(text: str, filer_id: str) -> ParsedDocumentCandidate:
    extracted: list[str] = []
    payer_match = re.search(
        r"(?:PAYER['’]S\s+name[^\n]*)\s*[:\n]+\s*([A-Za-z0-9][^\n]{2,70})", text, re.IGNORECASE
    )
    payer = payer_match.group(1).strip() if payer_match else "Imported Payer"
    if payer_match:
        extracted.append("payer_name")

    payload: dict[str, Any] = {
        "id": f"1099int_{uuid.uuid4().hex[:8]}",
        "recipient_filer_id": filer_id,
        "payer_name": payer,
        "box1_interest_income": 0,
        "box3_us_savings_bonds_interest": 0,
        "box4_federal_income_tax_withheld": 0,
        "box8_tax_exempt_interest": 0,
    }
    specs = (
        ("box1_interest_income", (r"(?:1\s+Interest\s+income|Box\s*1\b[^\n]*)([^\n]{0,50})",)),
        (
            "box3_us_savings_bonds_interest",
            (r"(?:3\s+Interest\s+on\s+U\.?S\.?\s+Savings\s+Bonds[^\d\n]*|Box\s*3\b[^\d\n]*)([^\n]{0,50})",),
        ),
        (
            "box4_federal_income_tax_withheld",
            (r"(?:4\s+Federal\s+income\s+tax\s+withheld|Box\s*4\b[^\n]*)([^\n]{0,50})",),
        ),
        (
            "box8_tax_exempt_interest",
            (r"(?:8\s+Tax-exempt\s+interest|Box\s*8\b[^\n]*)([^\n]{0,50})",),
        ),
    )
    for field_name, pats in specs:
        cents = _extract_after(text, pats)
        if cents is not None:
            payload[field_name] = cents
            extracted.append(field_name)

    return ParsedDocumentCandidate(
        doc_type="1099_int",
        payload=payload,
        extracted_fields=tuple(extracted),
    )


def _extract_1099_div(text: str, filer_id: str) -> ParsedDocumentCandidate:
    extracted: list[str] = []
    payer_match = re.search(
        r"(?:PAYER['’]S\s+name[^\n]*)\s*[:\n]+\s*([A-Za-z0-9][^\n]{2,70})", text, re.IGNORECASE
    )
    payer = payer_match.group(1).strip() if payer_match else "Imported Payer"
    if payer_match:
        extracted.append("payer_name")

    payload: dict[str, Any] = {
        "id": f"1099div_{uuid.uuid4().hex[:8]}",
        "recipient_filer_id": filer_id,
        "payer_name": payer,
        "box1a_ordinary_dividends": 0,
        "box1b_qualified_dividends": 0,
        "box2a_capital_gain_distributions": 0,
        "box4_federal_income_tax_withheld": 0,
        "box12_exempt_interest_dividends": 0,
    }
    specs = (
        (
            "box1a_ordinary_dividends",
            (r"(?:1a\s+Total\s+ordinary\s+dividends|Box\s*1a\b[^\n]*)([^\n]{0,50})",),
        ),
        (
            "box1b_qualified_dividends",
            (r"(?:1b\s+Qualified\s+dividends|Box\s*1b\b[^\n]*)([^\n]{0,50})",),
        ),
        (
            "box2a_capital_gain_distributions",
            (r"(?:2a\s+Total\s+capital\s+gain\s+distr[^\d\n]*|Box\s*2a\b[^\d\n]*)([^\n]{0,50})",),
        ),
        (
            "box4_federal_income_tax_withheld",
            (r"(?:4\s+Federal\s+income\s+tax\s+withheld|Box\s*4\b[^\n]*)([^\n]{0,50})",),
        ),
        (
            "box12_exempt_interest_dividends",
            (r"(?:12\s+Exempt-interest\s+dividends|Box\s*12\b[^\n]*)([^\n]{0,50})",),
        ),
    )
    for field_name, pats in specs:
        cents = _extract_after(text, pats)
        if cents is not None:
            payload[field_name] = cents
            extracted.append(field_name)

    return ParsedDocumentCandidate(
        doc_type="1099_div",
        payload=payload,
        extracted_fields=tuple(extracted),
    )


def _extract_1099_g(text: str, filer_id: str) -> ParsedDocumentCandidate:
    extracted: list[str] = []
    payload: dict[str, Any] = {
        "id": f"1099g_{uuid.uuid4().hex[:8]}",
        "recipient_filer_id": filer_id,
        "payer_name": "Government Payer",
        "box1_unemployment_compensation": 0,
        "box2_state_local_income_tax_refunds": 0,
        "box4_federal_income_tax_withheld": 0,
    }
    specs = (
        (
            "box1_unemployment_compensation",
            (r"(?:1\s+Unemployment\s+compensation|Box\s*1\b[^\n]*)([^\n]{0,50})",),
        ),
        (
            "box2_state_local_income_tax_refunds",
            (r"(?:2\s+State\s+or\s+local\s+income\s+tax\s+refunds|Box\s*2\b[^\n]*)([^\n]{0,50})",),
        ),
        (
            "box4_federal_income_tax_withheld",
            (r"(?:4\s+Federal\s+income\s+tax\s+withheld|Box\s*4\b[^\n]*)([^\n]{0,50})",),
        ),
    )
    for field_name, pats in specs:
        cents = _extract_after(text, pats)
        if cents is not None:
            payload[field_name] = cents
            extracted.append(field_name)

    return ParsedDocumentCandidate(
        doc_type="1099_g",
        payload=payload,
        extracted_fields=tuple(extracted),
    )


def parse_digital_pdf(
    pdf_path: Path,
    *,
    filer_id: str = "filer_1",
    doc_hint: SupportedDocType | None = None,
) -> IngestionResult:
    """Extract candidate tax forms from a text-selectable digital PDF (detecting scanned PDFs)."""
    pages_text: list[str] = []
    with pymupdf.open(pdf_path) as doc:  # type: ignore[no-untyped-call]
        for idx in range(len(doc)):
            page = doc[idx]
            pages_text.append(page.get_text("text"))
        full_text = "\n".join(pages_text)
        doc_type = doc_hint or _classify_pdf_text(full_text)
        if doc_type == "w2" or (doc_type == "unknown" and doc.is_form_pdf):
            candidates = parse_w2(doc, pages_text, filer_id)
            if candidates:
                return IngestionResult(
                    str(pdf_path),
                    "pdf",
                    False,
                    candidates,
                    tuple(dict.fromkeys(w for c in candidates for w in c.warnings)),
                )
        if doc_type == "1099_b" or (doc_hint is None and has_1099b_or_da_tables(doc)):
            b_res = parse_1099b_pdf_detailed(doc)
            if b_res.editable_lots or b_res.review_only_lots or b_res.rejected_groups:
                cand_b = b_res.to_candidate(filer_id=filer_id)
                return IngestionResult(
                    source_path=str(pdf_path),
                    file_kind="pdf",
                    is_scanned_pdf=False,
                    candidates=(cand_b,),
                    warnings=cand_b.warnings,
                )

    non_ws_len = len("".join(full_text.split()))
    if non_ws_len < _MIN_TEXT_CHARS_FOR_DIGITAL_PDF:
        return IngestionResult(
            source_path=str(pdf_path),
            file_kind="pdf",
            is_scanned_pdf=True,
            candidates=(),
            warnings=(
                (
                    "This PDF appears to be a scanned image with no selectable text layer. "
                    "OCR is not enabled in v1 — view it side-by-side and enter the boxes manually."
                ),
            ),
        )

    if doc_type == "w2":
        return IngestionResult(
            str(pdf_path),
            "pdf",
            False,
            warnings=("No reliable W-2 fields found. Enter the document manually.",),
        )
    if doc_type == "1099_int":
        cand = _extract_1099_int(full_text, filer_id)
        return IngestionResult(
            source_path=str(pdf_path), file_kind="pdf", is_scanned_pdf=False, candidates=(cand,)
        )
    if doc_type == "1099_div":
        cand = _extract_1099_div(full_text, filer_id)
        return IngestionResult(
            source_path=str(pdf_path), file_kind="pdf", is_scanned_pdf=False, candidates=(cand,)
        )
    if doc_type == "1099_g":
        cand = _extract_1099_g(full_text, filer_id)
        return IngestionResult(
            source_path=str(pdf_path), file_kind="pdf", is_scanned_pdf=False, candidates=(cand,)
        )

    return IngestionResult(
        source_path=str(pdf_path),
        file_kind="pdf",
        is_scanned_pdf=False,
        candidates=(),
        warnings=(
            (
                "Could not automatically classify this PDF as a supported W-2 or 1099 form. "
                "Please choose the form type and enter the boxes manually."
            ),
        ),
    )
