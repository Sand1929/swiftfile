"""Deterministic digital PDF parser for W-2 and 1099 forms (no OCR in v1)."""

from __future__ import annotations

import re
import uuid
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Any

import pymupdf

from swiftfile.ingest.form1099_summary_parser import (
    detect_unsupported_nonzero_forms,
    extract_1099_summary_candidates,
)
from swiftfile.ingest.form1099b_parser import has_1099b_or_da_tables, parse_1099b_pdf_detailed
from swiftfile.ingest.models import IngestionResult, ParsedDocumentCandidate, SupportedDocType
from swiftfile.ingest.w2_parser import parse_w2

_MIN_TEXT_CHARS_FOR_DIGITAL_PDF = 25
_IMAGE_PAGE_COVERAGE_THRESHOLD = 0.5
_MONEY_RE = re.compile(r"\$?\s*([0-9]{1,3}(?:,[0-9]{3})*(?:\.[0-9]{2})?|[0-9]+(?:\.[0-9]{2})?)")


def _find_image_only_pages(doc: Any, pages_text: list[str]) -> list[int]:
    """Return 1-based page numbers that contain raster images without a usable text layer."""
    scanned_pages: list[int] = []
    for idx, text in enumerate(pages_text):
        if len("".join(text.split())) >= _MIN_TEXT_CHARS_FOR_DIGITAL_PDF:
            continue
        page = doc[idx]
        page_area = float(page.rect.get_area())
        if page_area <= 0:
            continue
        img_area = 0.0
        for info in page.get_image_info():
            bbox = info.get("bbox")
            if bbox is not None:
                rect = pymupdf.Rect(bbox)  # type: ignore[no-untyped-call]
                img_area += float(rect.get_area())
        if img_area / page_area >= _IMAGE_PAGE_COVERAGE_THRESHOLD:
            scanned_pages.append(idx + 1)
    return scanned_pages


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
    if "WAGE AND TAX STATEMENT" in upper or (
        re.search(r"\bFORM\s+W-2\b", upper) and "1099-" not in upper
    ):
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
    if "1099-MISC" in upper or "MISCELLANEOUS INFORMATION" in upper or "MISCELLANEOUS INCOME" in upper:
        return "1099_misc"
    if "1099-OID" in upper or "ORIGINAL ISSUE DISCOUNT" in upper:
        return "1099_oid"
    if "1099-SA" in upper or "DISTRIBUTIONS FROM AN HSA" in upper:
        return "1099_sa"
    if "SSA-1099" in upper or "SOCIAL SECURITY BENEFIT STATEMENT" in upper:
        return "ssa_1099"
    if "1098-E" in upper or "STUDENT LOAN INTEREST STATEMENT" in upper:
        return "1098_e"
    if "1098-T" in upper or "TUITION STATEMENT" in upper:
        return "1098_t"
    if "1095-A" in upper or "HEALTH INSURANCE MARKETPLACE STATEMENT" in upper:
        return "1095_a"
    if (
        re.search(r"\bFORM\s+1098\b(?!\s*[\-\s]*(?:T|E|C|F|Q)\b)", upper)
        or "MORTGAGE INTEREST STATEMENT" in upper
    ):
        return "1098"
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
    candidates: list[ParsedDocumentCandidate] = []
    warnings: list[str] = []

    with pymupdf.open(pdf_path) as doc:  # type: ignore[no-untyped-call]
        for idx in range(len(doc)):
            page = doc[idx]
            pages_text.append(page.get_text("text"))
        full_text = "\n".join(pages_text)
        image_only_pages = _find_image_only_pages(doc, pages_text)
        non_ws_len = len("".join(full_text.split()))

        if non_ws_len < _MIN_TEXT_CHARS_FOR_DIGITAL_PDF and not doc.is_form_pdf:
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
        if doc_type == "w2" or (doc_type == "unknown" and doc.is_form_pdf):
            w2_candidates = parse_w2(doc, pages_text, filer_id)
            if w2_candidates:
                return IngestionResult(
                    str(pdf_path),
                    "pdf",
                    False,
                    w2_candidates,
                    tuple(dict.fromkeys(w for c in w2_candidates for w in c.warnings)),
                )

        has_1099b = doc_type == "1099_b" or (doc_hint is None and has_1099b_or_da_tables(doc))
        if has_1099b:
            b_res = parse_1099b_pdf_detailed(doc)
            if b_res.editable_lots or b_res.review_only_lots or b_res.rejected_groups:
                cand_b = b_res.to_candidate(filer_id=filer_id)
                candidates.append(cand_b)
                warnings.extend(cand_b.warnings)

        if doc_hint != "1099_b":
            summary_candidates = extract_1099_summary_candidates(
                doc,
                filer_id=filer_id,
                doc_hint=doc_hint,
                consolidated=bool(candidates) or len(doc) > 2,
            )
            candidates.extend(summary_candidates)
            for cand in summary_candidates:
                warnings.extend(cand.warnings)

        unsupported_forms = detect_unsupported_nonzero_forms(doc)
        if unsupported_forms:
            warnings.append(
                "Additional unsupported tax sections with non-zero amounts were detected ("
                + ", ".join(unsupported_forms)
                + "). Review the PDF and enter them manually."
            )

    if candidates:
        if image_only_pages:
            pages_str = ", ".join(str(p) for p in image_only_pages)
            warnings.append(
                f"Page(s) {pages_str} appear to be scanned images with no selectable text layer "
                "and were not parsed automatically."
            )
        return IngestionResult(
            source_path=str(pdf_path),
            file_kind="pdf",
            is_scanned_pdf=False,
            candidates=tuple(candidates),
            warnings=tuple(dict.fromkeys(warnings)),
        )

    if image_only_pages:
        pages_str = ", ".join(str(p) for p in image_only_pages)
        return IngestionResult(
            source_path=str(pdf_path),
            file_kind="pdf",
            is_scanned_pdf=True,
            candidates=(),
            warnings=(
                (
                    f"Page(s) {pages_str} of this PDF are scanned images with no selectable text layer, "
                    "and no tax form boxes could be extracted automatically. "
                    "View the PDF side-by-side and enter the boxes manually."
                ),
            ),
        )

    if doc_type == "w2":
        return IngestionResult(
            str(pdf_path),
            "pdf",
            bool(image_only_pages),
            warnings=("No reliable W-2 fields found. Enter the document manually.",),
        )

    if doc_type in (
        "1099_int",
        "1099_div",
        "1099_g",
        "1099_nec",
        "1099_r",
        "1099_misc",
        "1099_oid",
        "1099_sa",
        "ssa_1099",
        "1098",
        "1098_e",
        "1098_t",
        "1095_a",
    ):
        label = "Form 1098" if doc_type == "1098" else doc_type.upper().replace("_", "-")
        return IngestionResult(
            source_path=str(pdf_path),
            file_kind="pdf",
            is_scanned_pdf=False,
            candidates=(),
            warnings=(
                (
                    f"Detected {label} text, but no reliable box amounts could be extracted. "
                    "Please enter the boxes manually."
                ),
            ),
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
