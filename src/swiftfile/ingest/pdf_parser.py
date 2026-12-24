"""Deterministic digital PDF parser for W-2 and 1099 forms (no OCR in v1)."""

from __future__ import annotations

import re
import uuid
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Any

import pymupdf

from swiftfile.ingest.models import IngestionResult, ParsedDocumentCandidate, SupportedDocType

_MIN_TEXT_CHARS_FOR_DIGITAL_PDF = 25
_MONEY_RE = re.compile(r"\$?\s*([0-9]{1,3}(?:,[0-9]{3})*(?:\.[0-9]{2})?|[0-9]+(?:\.[0-9]{2})?)")
_EIN_RE = re.compile(r"\b(\d{2}-\d{7})\b")
_STATE_ROW_RE = re.compile(
    r"\b(CA|NY|MA|VA|MD|TX|WA|FL|IL|PA|NJ|OH|GA|NC|MI|CO|AZ|OR|MN|UT|NV)\b"
    r"[^\n]{0,40}?"
    r"\$?\s*([0-9]{1,3}(?:,[0-9]{3})*\.[0-9]{2})"
    r"[^\n]{0,25}?"
    r"\$?\s*([0-9]{1,3}(?:,[0-9]{3})*\.[0-9]{2})"
)
_BOX12_RE = re.compile(
    r"(?:box\s*12[a-d]?|12[a-d])\s*[:\-]?\s*\b([A-Z]{1,2})\b\s+\$?\s*([0-9,]+(?:\.[0-9]{2})?)",
    re.IGNORECASE,
)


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
    if "FORM W-2" in upper or "WAGE AND TAX STATEMENT" in upper:
        return "w2"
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
    return "unknown"


def _extract_w2(text: str, filer_id: str) -> ParsedDocumentCandidate:
    warnings: list[str] = []
    extracted: list[str] = []

    ein_match = _EIN_RE.search(text)
    employer_ein = ein_match.group(1) if ein_match else "00-0000000"
    if ein_match:
        extracted.append("employer_ein")
    else:
        warnings.append("Employer EIN (Box b) could not be detected; please enter it manually.")

    emp_match = re.search(
        r"(?:Employer['’]s\s+name(?:,\s*address[^\n]*)?)\s*[:\n]+\s*([A-Za-z0-9][^\n]{2,70})",
        text,
        re.IGNORECASE,
    )
    employer_name = emp_match.group(1).strip() if emp_match else "Imported Employer"
    if emp_match:
        extracted.append("employer_name")
    else:
        warnings.append("Employer name (Box c) could not be confidently extracted; verify Box c.")

    box_specs: list[tuple[str, tuple[str, ...]]] = [
        (
            "box1_wages",
            (
                r"(?:1\s+Wages,\s*tips,\s*other\s+comp(?:ensation)?\.?|Box\s*1\b[^\n]*)([^\n]{0,60})",
            ),
        ),
        (
            "box2_federal_income_tax_withheld",
            (
                r"(?:2\s+Federal\s+income\s+tax\s+withheld|Box\s*2\b[^\n]*)([^\n]{0,60})",
            ),
        ),
        (
            "box3_social_security_wages",
            (
                r"(?:3\s+Social\s+security\s+wages|Box\s*3\b[^\n]*)([^\n]{0,60})",
            ),
        ),
        (
            "box4_social_security_tax_withheld",
            (
                r"(?:4\s+Social\s+security\s+tax\s+withheld|Box\s*4\b[^\n]*)([^\n]{0,60})",
            ),
        ),
        (
            "box5_medicare_wages",
            (
                r"(?:5\s+Medicare\s+wages\s+and\s+tips|Box\s*5\b[^\n]*)([^\n]{0,60})",
            ),
        ),
        (
            "box6_medicare_tax_withheld",
            (
                r"(?:6\s+Medicare\s+tax\s+withheld|Box\s*6\b[^\n]*)([^\n]{0,60})",
            ),
        ),
        (
            "box10_dependent_care_benefits",
            (
                r"(?:10\s+Dependent\s+care\s+benefits|Box\s*10\b[^\n]*)([^\n]{0,60})",
            ),
        ),
    ]

    payload: dict[str, Any] = {
        "id": f"w2_{uuid.uuid4().hex[:8]}",
        "filer_id": filer_id,
        "employer_name": employer_name,
        "employer_ein": employer_ein,
        "box1_wages": 0,
        "box2_federal_income_tax_withheld": 0,
        "box3_social_security_wages": 0,
        "box4_social_security_tax_withheld": 0,
        "box5_medicare_wages": None,
        "box6_medicare_tax_withheld": 0,
        "box10_dependent_care_benefits": 0,
        "box12_items": [],
        "box14_items": [],
        "state_rows": [],
    }

    for field_name, patterns in box_specs:
        cents = _extract_after(text, patterns)
        if cents is not None:
            payload[field_name] = cents
            extracted.append(field_name)

    for m in _BOX12_RE.finditer(text):
        code = m.group(1).upper()
        cents = _money_str_to_cents(m.group(2))
        if cents > 0:
            payload["box12_items"].append({"code": code, "amount": cents})
    if payload["box12_items"]:
        extracted.append("box12_items")

    seen_states: set[str] = set()
    for m in _STATE_ROW_RE.finditer(text):
        st = m.group(1).upper()
        if st in seen_states:
            continue
        seen_states.add(st)
        payload["state_rows"].append(
            {
                "state": st,
                "box16_state_wages": _money_str_to_cents(m.group(2)),
                "box17_state_income_tax": _money_str_to_cents(m.group(3)),
            }
        )
    if payload["state_rows"]:
        extracted.append("state_rows")

    if payload["box2_federal_income_tax_withheld"] > payload["box1_wages"] > 0:
        warnings.append("Box 2 withholding exceeds Box 1 wages — double-check parsed boxes.")

    return ParsedDocumentCandidate(
        doc_type="w2",
        payload=payload,
        extracted_fields=tuple(extracted),
        warnings=tuple(warnings),
    )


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

    doc_type = doc_hint or _classify_pdf_text(full_text)
    if doc_type == "w2":
        cand = _extract_w2(full_text, filer_id)
        return IngestionResult(
            source_path=str(pdf_path),
            file_kind="pdf",
            is_scanned_pdf=False,
            candidates=(cand,),
            warnings=cand.warnings,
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
