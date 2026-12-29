"""Offline Form 1099-B and Form 1099-DA PDF parser backed by the BiGRU-ONNX row classifier.

Maintains SwiftFile's division of work:
- The bundled ONNX model predicts row structure and section evidence over masked
  visual rows. Financial amounts never come from the model.
- This local reader resolves predicted row IDs back to original unmasked PDF tokens
  and page bounding boxes (`FieldSource`), parses exact integer `Cents` via `Decimal`,
  reconciles batch counts/totals and subtotals, preserves missing cost basis as `None`,
  keeps recovered option rows (`option_close`, `expiration`) and unknown-basis/1099-DA
  rows strictly out of automatic filing (`review_only_lots`), and rejects incomplete,
  duplicate, or conflicting groups with review warnings.
"""

from __future__ import annotations

import re
import uuid
from dataclasses import dataclass, field, replace
from datetime import UTC, date, datetime
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Any, Literal

import pymupdf

from swiftfile.ingest.form1099b_classifier import (
    TRANSACTION_LABELS,
    Form1099BRowClassifier,
    TableRowInput,
    mask_row_tokens,
)
from swiftfile.ingest.models import FieldReview, FieldSource, ParsedDocumentCandidate

_RE_FORM_1099B = re.compile(r"1099[\-\s]*B|Proceeds\s+from\s+Broker", re.I)
_RE_FORM_1099DA = re.compile(r"1099[\-\s]*DA|Digital\s+Asset\s+Proceeds", re.I)
_RE_TABLE_HEADER_SIGNALS: tuple[re.Pattern[str], ...] = (
    re.compile(r"1a[\-\.\s]*description\s+of\s+property", re.I),
    re.compile(r"description\s+of\s+property.*(?:proceeds|cost|basis|sold|disposed)", re.I | re.S),
    re.compile(r"security\s+description.*cusip.*quantity\s+sold", re.I | re.S),
    re.compile(r"description\s*\(box\s*1a\).*acquired.*sold", re.I | re.S),
    re.compile(r"1b[\-\s]*name\s*/\s*1a[\-\s]*code\s+for\s+digital\s+asset", re.I),
    re.compile(r"code\s+and\s+name\s+of\s+digital\s+asset", re.I),
    re.compile(r"name\s+and\s+code\s+of\s+digital\s+asset", re.I),
    re.compile(r"8\s+description,\s*1d\s+stock", re.I),
    re.compile(r"quantity\s*&\s*security\s*\(1a\)", re.I),
    re.compile(r"description\s*\(box\s*1a\)\s*/\s*cusip", re.I),
    re.compile(r"\(box\s*1b\).*\(box\s*1c\).*\(box\s*1d\)", re.I | re.S),
    re.compile(r"form\s+1099-b\s+transaction\s+detail", re.I),
)

_RE_NON_B_SECTION = re.compile(
    r"^\s*(?:section\s+\d+\s+[—-]\s+)?(?:form\s+1099-(?:int|div|misc|oid|r)\b|"
    r"detail\s+for\s+(?:dividends|interest)|1099-(?:int|div)\s+detail\b|"
    r"section\s+5\s+[—-]\s+supplemental)",
    re.I,
)
_RE_B_SECTION_RESUME = re.compile(
    r"(?:form\s+1099-(?:b|da)\b|proceeds\s+from\s+broker|digital\s+asset\s+proceeds|"
    r"short[\s\-]+term\s+transactions|long[\s\-]+term\s+transactions|"
    r"covered\s+(?:short|long)|noncovered\s+(?:short|long)|part\s+[abc]:\s*(?:short|long)-term)",
    re.I,
)

_RE_BATCH_OF = re.compile(r"\b(\d{1,3})\s+of\s+(\d{1,3})\b", re.I)
_RE_BATCH_FOR = re.compile(r"\b(\d{1,3})\s+transactions?\s+for\s+(\d{1,2}/\d{1,2}/\d{2,4}|\d{4}-\d{2}-\d{2})", re.I)
_RE_TOTAL_OF = re.compile(r"\btotal\s+of\s+(\d{1,3})\s+transactions?\b", re.I)
_RE_TOTAL_ITEMS = re.compile(r"\btotal\s*\((\d{1,4})\s+items?\)", re.I)
_RE_CONTD = re.compile(r"\(cont(?:'d|d|inued)?\)", re.I)
_RE_OPT_SEC = re.compile(
    r"\b(?:call|put)\b.*(?:\$\d|\d+\.\d{2}|\d{2}/\d{2}/\d{2,4})|\b(?:call|put)\s+[A-Z]{1,6}\s+\d{2}/\d{2}/\d{2}",
    re.I,
)
_RE_UNKNOWN = re.compile(r"\b(?:unknown|n/a|not\s+available|uncosted)\b", re.I)
_RE_BOX_LETTER = re.compile(r"\bbox\s+([A-LX])\b", re.I)
_RE_DATE_TOKEN = re.compile(r"^(?:\d{1,2}/\d{1,2}/\d{2,4}|\d{4}-\d{2}-\d{2}|\d{2}-\d{2}-\d{4})$")
_RE_VARIOUS_TOKEN = re.compile(r"^(?:various|mult|multiple)$", re.I)


@dataclass(frozen=True)
class ParsedDispositionRow:
    """One locally resolved 1099-B or 1099-DA disposition with source highlighting."""

    row_id: str
    row_label: str  # ordinary_sale | option_close | expiration
    form_type: str  # 1099-B | 1099-DA
    description: str
    date_acquired: date | None
    date_sold: date | None
    proceeds_cents: int | None
    cost_basis_cents: int | None  # None preserves unknown/missing basis
    basis_is_unknown: bool
    wash_sale_cents: int
    term: Literal["short", "long", "undetermined"]
    basis_reported_to_irs: bool
    source: FieldSource
    eligible_for_auto_filing: bool
    review_reasons: tuple[str, ...] = ()
    form8949_box: str = ""
    proceeds_treatment: str = "unknown"
    section_row_ids: tuple[str, ...] = ()


@dataclass(frozen=True)
class RejectedBatchOrGroup:
    """Group rejected during local reconciliation with an actionable review explanation."""

    group_id: str
    pages: tuple[int, ...]
    reason_code: str
    explanation: str


@dataclass(frozen=True)
class ReconciliationSummary:
    check_type: str
    page: int
    passed: bool
    detail: str


@dataclass(frozen=True)
class Form1099BPdfParseResult:
    """Detailed local parse result separating editable drafts, read-only review rows, and rejections."""

    broker_name: str
    tax_year: int | None
    form_types: tuple[str, ...]
    editable_lots: tuple[ParsedDispositionRow, ...]
    review_only_lots: tuple[ParsedDispositionRow, ...]
    rejected_groups: tuple[RejectedBatchOrGroup, ...]
    reconciliation_checks: tuple[ReconciliationSummary, ...]
    used_fallback: bool
    model_version: str
    warnings: tuple[str, ...] = field(default_factory=tuple)

    def to_candidate(self, filer_id: str = "filer_1") -> ParsedDocumentCandidate:
        """Convert to SwiftFile's `ParsedDocumentCandidate` with strict `Form1099B` payload."""
        lots_payload: list[dict[str, Any]] = []
        review: dict[str, FieldReview] = {}

        for i, lot in enumerate(self.editable_lots):
            if lot.date_sold is None or lot.proceeds_cents is None or lot.cost_basis_cents is None:
                continue
            term_val: Literal["short", "long"] = "short" if lot.term == "short" else "long"
            lots_payload.append(
                {
                    "description": lot.description or "Security",
                    "date_acquired": lot.date_acquired.isoformat() if lot.date_acquired else None,
                    "date_sold": lot.date_sold.isoformat(),
                    "proceeds": lot.proceeds_cents,
                    "cost_basis": lot.cost_basis_cents,
                    "adjustment_code": "W" if lot.wash_sale_cents > 0 else None,
                    "adjustment_amount": lot.wash_sale_cents,
                    "term": term_val,
                    "basis_reported_to_irs": lot.basis_reported_to_irs,
                }
            )
            review[f"lots.{len(lots_payload) - 1}"] = FieldReview(
                status="verified",
                sources=(lot.source,),
            )

        review_items: list[dict[str, Any]] = []
        for j, rlot in enumerate(self.review_only_lots):
            review[f"review_lots.{j}"] = FieldReview(
                status="extracted",
                sources=(rlot.source,),
            )
            review_items.append(
                {
                    "row_id": rlot.row_id,
                    "row_label": rlot.row_label,
                    "form_type": rlot.form_type,
                    "description": rlot.description,
                    "date_acquired": rlot.date_acquired.isoformat() if rlot.date_acquired else None,
                    "date_sold": rlot.date_sold.isoformat() if rlot.date_sold else None,
                    "proceeds": rlot.proceeds_cents,
                    "cost_basis": rlot.cost_basis_cents,
                    "basis_is_unknown": rlot.basis_is_unknown,
                    "wash_sale": rlot.wash_sale_cents,
                    "term": rlot.term,
                    "basis_reported_to_irs": rlot.basis_reported_to_irs,
                    "form8949_box": rlot.form8949_box,
                    "review_reasons": list(rlot.review_reasons),
                    "source": {
                        "page": rlot.source.page,
                        "bbox": list(rlot.source.bbox) if rlot.source.bbox else None,
                    },
                }
            )

        payload: dict[str, Any] = {
            "id": f"1099b_{uuid.uuid4().hex[:8]}",
            "recipient_filer_id": filer_id,
            "broker_name": self.broker_name,
            "lots": lots_payload,
            "federal_income_tax_withheld": 0,
        }
        extracted: list[str] = ["broker_name"]
        if lots_payload:
            extracted.append("lots")

        return ParsedDocumentCandidate(
            doc_type="1099_b",
            payload=payload,
            extracted_fields=tuple(extracted),
            warnings=self.warnings,
            review=review,
            tax_year=self.tax_year,
            review_items=tuple(review_items),
        )


_DEFAULT_CLASSIFIER: Form1099BRowClassifier | None = None


def _get_default_classifier() -> Form1099BRowClassifier:
    global _DEFAULT_CLASSIFIER
    if _DEFAULT_CLASSIFIER is None:
        _DEFAULT_CLASSIFIER = Form1099BRowClassifier()
    return _DEFAULT_CLASSIFIER


def _parse_money_cents(tok: str) -> int | None:
    s = tok.strip()
    if not s:
        return None
    neg = False
    if s.startswith("(") and s.endswith(")"):
        neg = True
        s = s[1:-1].strip()
    if s.startswith("-"):
        neg = True
        s = s[1:].strip()
    elif s.startswith("+"):
        s = s[1:].strip()
    if s.startswith("$"):
        s = s[1:].strip()
    if s.startswith("-"):
        neg = True
        s = s[1:].strip()
    if not re.match(r"^\d{1,3}(?:,\d{3})*\.\d{2}$|^\d+\.\d{2}$", s):
        return None
    try:
        dec = Decimal(s.replace(",", ""))
    except InvalidOperation:
        return None
    cents = int((dec * Decimal(100)).to_integral_value())
    return -cents if neg else cents


def _parse_date(raw: str | None) -> date | None:
    if not raw:
        return None
    text = raw.strip()
    if not text or _RE_VARIOUS_TOKEN.match(text) or text.upper() in {"N/A", "UNKNOWN", "-"}:
        return None
    for fmt in ("%m/%d/%Y", "%m/%d/%y", "%Y-%m-%d", "%m-%d-%Y"):
        try:
            return datetime.strptime(text, fmt).replace(tzinfo=UTC).date()
        except ValueError:
            continue
    return None


def _extract_page_visual_rows(page: Any, y_tolerance: float = 3.5) -> list[dict[str, Any]]:
    pdict = page.get_text("dict")
    dir_counts: dict[tuple[int, int], int] = {}
    for block in pdict.get("blocks", []):
        for line in block.get("lines", []):
            ldir = (round(float(line["dir"][0])), round(float(line["dir"][1])))
            dir_counts[ldir] = dir_counts.get(ldir, 0) + len(line.get("spans", []))

    dom_dir = max(dir_counts, key=lambda k: dir_counts[k]) if dir_counts else (1, 0)
    w_pg = float(page.rect.width)
    h_pg = float(page.rect.height)
    raw_words = page.get_text("words")
    if not raw_words:
        return []

    transformed: list[tuple[float, float, float, float, str, tuple[float, float, float, float]]] = []
    rw, rh = w_pg, h_pg
    for x0, y0, x1, y1, text, *_ in raw_words:
        orig_box = (float(x0), float(y0), float(x1), float(y1))
        if dom_dir == (1, 0):
            rx0, ry0, rx1, ry1 = orig_box
            rw, rh = w_pg, h_pg
        elif dom_dir == (0, -1):
            rx0, ry0, rx1, ry1 = h_pg - float(y1), float(x0), h_pg - float(y0), float(x1)
            rw, rh = h_pg, w_pg
        elif dom_dir == (0, 1):
            rx0, ry0, rx1, ry1 = float(y0), w_pg - float(x1), float(y1), w_pg - float(x0)
            rw, rh = h_pg, w_pg
        else:
            rx0, ry0, rx1, ry1 = w_pg - float(x1), h_pg - float(y1), w_pg - float(x0), h_pg - float(y0)
            rw, rh = w_pg, h_pg
        transformed.append((rx0, ry0, rx1, ry1, str(text), orig_box))

    min_x = min(w[0] for w in transformed)
    max_x = max(w[2] for w in transformed)
    min_y = min(w[1] for w in transformed)
    max_y = max(w[3] for w in transformed)
    x_shift = -min_x if min_x < 0 else 0.0
    y_shift = -min_y if min_y < 0 else 0.0
    eff_w = max(rw, max_x + x_shift, 1.0)
    eff_h = max(rh, max_y + y_shift, 1.0)

    shifted = [
        (a + x_shift, b + y_shift, c + x_shift, d + y_shift, t, ob)
        for a, b, c, d, t, ob in transformed
    ]
    shifted.sort(key=lambda w: ((w[1] + w[3]) / 2.0, w[0]))

    grouped: list[
        tuple[float, list[tuple[float, float, float, float, str, tuple[float, float, float, float]]]]
    ] = []
    for w in shifted:
        yc = (w[1] + w[3]) / 2.0
        if not grouped or abs(yc - grouped[-1][0]) > y_tolerance:
            grouped.append((yc, [w]))
        else:
            grouped[-1][1].append(w)

    rot_matrix = getattr(page, "rotation_matrix", None)
    page_rect = getattr(page, "rect", None)

    rows: list[dict[str, Any]] = []
    for _, ws_full in grouped:
        ws_full.sort(key=lambda z: z[0])
        ws = [(a, b, c, d, t) for a, b, c, d, t, _ in ws_full]
        x0 = min(z[0] for z in ws)
        y0 = min(z[1] for z in ws)
        x1 = max(z[2] for z in ws)
        y1 = max(z[3] for z in ws)
        bbox_norm = (
            max(0.0, min(1.0, x0 / eff_w)),
            max(0.0, min(1.0, y0 / eff_h)),
            max(0.0, min(1.0, x1 / eff_w)),
            max(0.0, min(1.0, y1 / eff_h)),
        )
        display_bbox_norm = bbox_norm
        if rot_matrix is not None and page_rect is not None and w_pg > 0 and h_pg > 0:
            disp_rect = pymupdf.Rect()  # type: ignore[no-untyped-call]
            for *_, ob in ws_full:
                disp_rect |= pymupdf.Rect(ob) * rot_matrix  # type: ignore[no-untyped-call]
            disp_rect &= page_rect
            if not disp_rect.is_empty:
                display_bbox_norm = (
                    max(0.0, min(1.0, float(disp_rect.x0) / w_pg)),
                    max(0.0, min(1.0, float(disp_rect.y0) / h_pg)),
                    max(0.0, min(1.0, float(disp_rect.x1) / w_pg)),
                    max(0.0, min(1.0, float(disp_rect.y1) / h_pg)),
                )
        rows.append(
            {
                "raw_text": " ".join(z[4] for z in ws),
                "words": ws,
                "bbox_norm": bbox_norm,
                "display_bbox_norm": display_bbox_norm,
                "eff_w": eff_w,
            }
        )
    return rows


def _is_detail_page(vis_rows: list[dict[str, Any]]) -> tuple[bool, str]:
    if not vis_rows:
        return False, ""
    full = "\n".join(str(r["raw_text"]) for r in vis_rows)
    low = full.lower()
    if "intentionally left blank" in low:
        return False, ""
    if "instructions for recipient" in low and not any(p.search(full) for p in _RE_TABLE_HEADER_SIGNALS):
        return False, ""
    if "detail for dividends and distributions" in low or "detail for interest income" in low:
        return False, ""
    if "original issue discount" in low and "1099-b" not in low and "1099-da" not in low:
        return False, ""

    has_da = bool(_RE_FORM_1099DA.search(full))
    has_b = bool(_RE_FORM_1099B.search(full))
    ftype = "1099-DA" if has_da and not ("1099-b" in low and "1099-da" not in low) else ("1099-B" if has_b else "")

    if any(p.search(full) for p in _RE_TABLE_HEADER_SIGNALS):
        return True, (ftype or "1099-B")
    if re.search(r"part\s+[abc]:\s*(?:short|long)-term\s+(?:covered|noncovered)\s+transactions", low):
        return True, (ftype or "1099-B")
    if "proceeds" in low and ("btc" in low or "bitcoin" in low) and re.search(r"\d{2}-\d{2}-\d{4}", full):
        return True, "1099-B"
    return False, ""


def _update_section(
    raw_text: str, cur_form: str, cur_term: str, cur_basis: str, cur_box: str
) -> tuple[str, str, str, str]:
    low = raw_text.lower()
    if len(re.findall(r"\d{1,2}/\d{1,2}/\d{2,4}", raw_text)) >= 2:
        return cur_form, cur_term, cur_basis, cur_box

    form_type = cur_form
    if "1099-da" in low or "digital asset" in low:
        form_type = "1099-DA"
    elif "1099-b" in low or "proceeds from broker" in low:
        form_type = "1099-B"

    term, basis, box = cur_term, cur_basis, cur_box
    is_banner = any(
        k in low
        for k in (
            "transactions for", "covered short", "covered long", "noncovered short", "noncovered long",
            "short term -", "long term -", "short-term transactions", "long-term transactions",
            "short term capital gains", "long term capital gains", "unknown term", "undetermined",
            "part a:", "part b:", "part c:", "report on form 8949", "with cost basis captured",
            "without cost basis", "noncovered digital assets",
        )
    )
    if is_banner:
        if "short-term" in low or "short term" in low:
            term = "short_term"
        elif "long-term" in low or "long term" in low:
            term = "long_term"
        elif "undetermined" in low or "unknown term" in low:
            term = "undetermined"

        if any(k in low for k in ("noncovered", "non-covered", "basis is not", "basis not reported", "not available", "without cost basis")):
            basis = "noncovered"
        elif any(k in low for k in ("covered", "basis is reported", "basis is provided", "basis reported to")):
            basis = "covered"

        m_box = _RE_BOX_LETTER.search(raw_text)
        if m_box:
            box = m_box.group(1).upper()
    return form_type, term, basis, box


def _join_dollar_tokens(raw_text: str) -> list[str]:
    parts = raw_text.split()
    out: list[str] = []
    i = 0
    while i < len(parts):
        if parts[i] in ("$", "-$", "+$") and i + 1 < len(parts):
            out.append(parts[i] + parts[i + 1])
            i += 2
        else:
            out.append(parts[i])
            i += 1
    return out


def _join_dollar_tokens_with_x(
    raw_text: str, token_x_centers: list[float]
) -> list[tuple[str, float | None]]:
    parts = raw_text.split()
    xs: list[float | None] = (
        [float(x) for x in token_x_centers] if len(parts) == len(token_x_centers) else [None] * len(parts)
    )
    out: list[tuple[str, float | None]] = []
    i = 0
    while i < len(parts):
        if parts[i] in ("$", "-$", "($") and i + 1 < len(parts) and re.match(r"^[0-9\-\(]", parts[i + 1]):
            out.append((parts[i] + parts[i + 1], xs[i + 1]))
            i += 2
        else:
            out.append((parts[i], xs[i]))
            i += 1
    return out


_HEADER_KEYWORDS: frozenset[str] = frozenset(
    {
        "proceeds",
        "basis",
        "cost",
        "wash",
        "disallowed",
        "withheld",
        "gain",
        "gain/loss",
        "gain/(loss)",
        "loss",
        "acquired",
        "sold",
        "disposed",
        "discount",
        "quantity",
    }
)
_HEADER_PROSE_EXCLUDES: tuple[str, ...] = (
    "report on form 8949",
    "transactions for which",
    "less commissions",
    "broker and barter",
    "this form",
    "basis is reported",
    "basis is not reported",
)


def _update_column_map(row: TableRowInput, col_map: dict[str, float]) -> None:
    """Record table column x-positions from compact header rows on the current page."""
    raw_tokens = row.raw_text.split()
    if not raw_tokens or len(raw_tokens) != len(row.token_x_centers) or len(raw_tokens) > 24:
        return
    low = row.raw_text.lower()
    if any(phrase in low for phrase in _HEADER_PROSE_EXCLUDES):
        return
    if any(_parse_money_cents(tok) is not None for tok in raw_tokens):
        return
    cleaned = [tok.strip("()[].,;:").lower() for tok in raw_tokens]
    hits = sum(1 for tok in cleaned if tok in _HEADER_KEYWORDS)
    if hits < 2 and not ("wash" in cleaned and ("sale" in cleaned or "disallowed" in cleaned)):
        return
    for i, (tok, x) in enumerate(zip(cleaned, row.token_x_centers, strict=True)):
        if tok == "proceeds":
            col_map["proceeds"] = x
        elif tok == "basis":
            col_map["basis"] = x
        elif tok == "discount":
            col_map["discount"] = x
        elif tok == "wash":
            end_x = x
            if i + 1 < len(cleaned) and cleaned[i + 1] == "sale":
                end_x = row.token_x_centers[i + 1]
                if i + 2 < len(cleaned) and cleaned[i + 2] == "loss":
                    end_x = row.token_x_centers[i + 2]
            col_map["wash"] = (x + end_x) / 2.0
        elif tok == "disallowed":
            col_map["wash"] = x
        elif tok.startswith("gain"):
            col_map["gain"] = x
        elif tok == "withheld":
            col_map["withheld"] = x


def _parse_row_values(
    row: TableRowInput,
    next_row: TableRowInput | None,
    batch_sale_date: str | None,
    col_map: dict[str, float] | None = None,
) -> tuple[date | None, date | None, int | None, int | None, bool, int]:
    """Resolve `(date_acquired, date_sold, proceeds_cents, cost_basis_cents, basis_is_unknown, wash_cents)`."""
    tokens_with_x = _join_dollar_tokens_with_x(row.raw_text, row.token_x_centers)
    tokens = [tok for tok, _ in tokens_with_x]
    token_xs = [x for _, x in tokens_with_x]
    dates: list[tuple[int, str]] = []
    amounts: list[tuple[int, int, str]] = []
    unknown_indices: list[int] = []
    various_indices: list[int] = []
    has_3dec_qty = False

    for i, tok in enumerate(tokens):
        clean = tok.strip(".,;:")
        if i > 0 and tokens[i - 1].upper() in ("CALL", "PUT", "PAR"):
            continue
        if _RE_DATE_TOKEN.match(clean):
            dates.append((i, clean))
            continue
        if _RE_VARIOUS_TOKEN.match(clean):
            various_indices.append(i)
            continue
        if clean.lower() in ("unknown", "n/a", "uncosted"):
            unknown_indices.append(i)
            continue
        if re.match(r"^\d{1,3}(?:,\d{3})*\.\d{3,}$|^\d+\.\d{3,}$", clean):
            has_3dec_qty = True
            continue
        cval = _parse_money_cents(tok)
        if cval is not None:
            amounts.append((i, cval, tok))

    wash_idx: int | None = None
    wash_cents = 0
    for idx, val, _ in amounts:
        if idx + 1 < len(tokens) and tokens[idx + 1].upper().strip("()") in ("W", "D"):
            if tokens[idx + 1].upper().strip("()") == "W" or len(amounts) >= 4:
                wash_idx = idx
                wash_cents = abs(val)

    core = [(idx, val, raw) for idx, val, raw in amounts if idx != wash_idx]

    # Drop 2-decimal integer share quantity sitting between date0 and date1/Various (e.g. DriveWealth)
    if not has_3dec_qty and len(core) >= 3 and dates:
        second_anchors = [idx for idx, _ in dates[1:]] + various_indices
        if second_anchors:
            sa = min(second_anchors)
            between = [(k, a_i, v, r) for k, (a_i, v, r) in enumerate(core) if dates[0][0] < a_i < sa]
            if len(between) == 2 and "$" not in between[0][3] and not between[0][3].startswith("-"):
                drop_k = between[0][0]
                core = [it for k, it in enumerate(core) if k != drop_k]

    d_acq_s: str | None = None
    d_sold_s: str | None = None
    if len(dates) >= 2:
        d0_i, d0 = dates[0]
        d1_i, d1 = dates[1]
        has_amt_between = any(d0_i < a_i < d1_i for a_i, _, _ in amounts)
        if has_amt_between:
            d_sold_s, d_acq_s = d0, d1
        else:
            p0, p1 = _parse_date(d0), _parse_date(d1)
            if p0 and p1 and p0 > p1:
                d_sold_s, d_acq_s = d0, d1
            else:
                d_acq_s, d_sold_s = d0, d1
    elif len(dates) == 1:
        d0_i, d0 = dates[0]
        if batch_sale_date is not None and row.batch_index is not None:
            d_sold_s, d_acq_s = batch_sale_date, d0
        elif various_indices:
            if various_indices[0] < d0_i:
                d_acq_s, d_sold_s = "Various", d0
            else:
                d_sold_s, d_acq_s = d0, "Various"
        elif next_row is not None and re.search(r"\b\d{1,2}/\d{1,2}/\d{2,4}\b", next_row.raw_text):
            m_nd = re.search(r"\b(\d{1,2}/\d{1,2}/\d{2,4})\b", next_row.raw_text)
            d_acq_s, d_sold_s = d0, (m_nd.group(1) if m_nd else None)
        else:
            d_sold_s = d0

    proceeds_c: int | None = None
    basis_c: int | None = None
    basis_unk = False
    if unknown_indices:
        basis_unk = True
        if core:
            proceeds_c = core[0][1]
    elif len(core) == 1:
        proceeds_c = core[0][1]
        if row.basis_reported == "noncovered" or row.has_unknown_basis_marker or "btc" in row.raw_text.lower():
            basis_unk = True
    elif len(core) >= 2:
        proceeds_c = core[0][1]
        second_x = token_xs[core[1][0]]
        # When cost basis is left blank on a noncovered row, the second printed
        # amount may belong to a distant column such as Federal Tax Withheld.
        basis_missing_by_col = False
        if len(core) == 2 and col_map is not None and second_x is not None and "basis" in col_map:
            basis_x = col_map["basis"]
            for other_col in ("withheld", "gain"):
                other_x = col_map.get(other_col)
                if (
                    other_x is not None
                    and abs(other_x - basis_x) > 0.12
                    and abs(second_x - other_x) <= 0.06
                    and abs(second_x - basis_x) > 0.12
                ):
                    basis_missing_by_col = True
                    break
        if basis_missing_by_col:
            basis_unk = True
            basis_c = None
        else:
            basis_c = core[1][1]

    return _parse_date(d_acq_s), _parse_date(d_sold_s), proceeds_c, basis_c, basis_unk, wash_cents


def _column_wash_cents(
    row: TableRowInput,
    wash_x: float | None,
    proceeds: int,
    basis: int,
    *,
    discount_x: float | None = None,
) -> int | None:
    """Confirm an unflagged wash column against the adjacent printed gain, in cents."""
    if wash_x is None:
        return 0
    tokens_with_x = _join_dollar_tokens_with_x(row.raw_text, row.token_x_centers)
    if not tokens_with_x or any(x is None for _, x in tokens_with_x):
        return None
    amounts = [
        (float(x), cents)
        for token, x in tokens_with_x
        if x is not None and (cents := _parse_money_cents(token)) is not None
    ]
    # Require proceeds and basis to be the first two amounts. A two-decimal
    # share quantity, for example, makes these column positions ambiguous.
    if len(amounts) < 4 or amounts[0][1] != proceeds or amounts[1][1] != basis:
        return 0
    candidates = [
        (i, amount)
        for i, (x, amount) in enumerate(amounts[2:-1], start=2)
        if abs(x - wash_x) <= 0.045
        and (discount_x is None or abs(x - wash_x) < abs(x - discount_x))
    ]
    if not candidates:
        return 0
    if len(candidates) != 1:
        return None
    i, wash = candidates[0]
    if wash == 0:
        return 0
    printed_gain = amounts[i + 1][1]
    if wash < 0 or printed_gain not in (proceeds - basis + wash, proceeds - basis):
        return None
    return wash


def _parse_summary_cents(raw_text: str) -> tuple[int | None, int | None]:
    tokens = _join_dollar_tokens(raw_text)
    has_unk = bool(_RE_UNKNOWN.search(raw_text))
    amts: list[tuple[int, int]] = []
    wash_idx: int | None = None
    for i, tok in enumerate(tokens):
        cv = _parse_money_cents(tok)
        if cv is not None:
            if i + 1 < len(tokens) and tokens[i + 1].upper().strip("()") in ("W", "D"):
                wash_idx = i
            amts.append((i, cv))
    core = [v for i, v in amts if i != wash_idx]
    if not core:
        return None, None
    if has_unk or len(core) == 1:
        return core[0], None
    return core[0], core[1]


def _detect_broker_and_year(doc: Any) -> tuple[str, int | None]:
    head = "\n".join(doc[i].get_text("text") for i in range(min(3, len(doc))))
    broker = "Imported Broker"
    for label, pat in (
        ("Robinhood Securities LLC", r"Robinhood"),
        ("Morgan Stanley / E*TRADE", r"E\*TRADE"),
        ("Morgan Stanley Smith Barney", r"Morgan\s+Stanley\s+Smith\s+Barney|MSSB"),
        ("Charles Schwab & Co., Inc.", r"Charles\s+Schwab"),
        ("Vanguard Brokerage", r"Vanguard\s+Brokerage|The\s+Vanguard\s+Group"),
        ("Merrill Lynch", r"Merrill\s+Lynch|MLPF&S"),
        ("Edward Jones", r"edwardjones\.com|Edward\s+Jones"),
        ("Apex Clearing", r"APEX\s+CLEARING"),
        ("DriveWealth LLC", r"DRIVEWEALTH"),
        ("TD Ameritrade Clearing", r"TD\s+Ameritrade"),
        ("Coinbase Inc.", r"Coinbase"),
        ("PayPal, Inc.", r"PAYPAL,\s*INC\."),
        ("Foris DAX, Inc.", r"FORIS\s+DAX"),
        ("Cash App / Block, Inc.", r"Cash\s+App|Block,\s*Inc\."),
    ):
        if re.search(pat, head, re.I):
            broker = label
            break

    m_yr = re.search(r"(?:tax\s+year|your|form\s+1099[\w-]*|consolidated)\s*(201[5-9]|202[0-6])\b", head, re.I)
    if m_yr:
        return broker, int(m_yr.group(1))
    yrs = [int(y) for y in re.findall(r"\b(201[5-9]|202[0-6])\b", head)]
    return broker, (min(yrs) if yrs else None)


def has_1099b_or_da_tables(doc: Any) -> bool:
    """Quick check for whether a PyMuPDF document contains 1099-B or 1099-DA detail pages."""
    for idx in range(len(doc)):
        txt = str(doc[idx].get_text("text"))
        if _RE_FORM_1099B.search(txt) or _RE_FORM_1099DA.search(txt):
            vis = _extract_page_visual_rows(doc[idx])
            is_det, _ = _is_detail_page(vis)
            if is_det:
                return True
    return False


def parse_1099b_pdf_detailed(
    doc: Any,
    *,
    classifier: Form1099BRowClassifier | None = None,
    artifact_dir: Path | None = None,
) -> Form1099BPdfParseResult:
    """Parse 1099-B / 1099-DA tables from an open PyMuPDF document with full validation."""
    clf = classifier if classifier is not None else (
        Form1099BRowClassifier(artifact_dir) if artifact_dir is not None else _get_default_classifier()
    )
    broker_name, tax_year = _detect_broker_and_year(doc)

    # Step 1: Extract visual rows with section-scoping guard against non-1099-B/DA sections
    rows: list[TableRowInput] = []
    cur_form = "1099-B"
    cur_term = "unknown"
    cur_basis = "unknown"
    cur_box = ""
    is_opt_ctx = False
    open_batch_sz: int | None = None
    open_batch_seen = 0

    for pno in range(len(doc)):
        page_num = pno + 1
        vis_rows = _extract_page_visual_rows(doc[pno])
        is_det, det_form = _is_detail_page(vis_rows)
        if not is_det:
            continue
        if det_form:
            cur_form = det_form

        prev_open = open_batch_sz is not None and open_batch_seen < open_batch_sz
        in_non_b_section = False
        n_pg = len(vis_rows)

        for r_idx, vr in enumerate(vis_rows):
            raw = str(vr["raw_text"])
            # Section-scoping guard: skip 1099-INT / 1099-DIV / supplemental sections on mixed pages
            if _RE_NON_B_SECTION.search(raw):
                in_non_b_section = True
                continue
            if in_non_b_section:
                if _RE_B_SECTION_RESUME.search(raw):
                    in_non_b_section = False
                else:
                    continue

            if not clf.has_sections:
                cur_form, cur_term, cur_basis, cur_box = _update_section(
                    raw, cur_form, cur_term, cur_basis, cur_box
                )
            low = raw.lower()
            if _RE_OPT_SEC.search(raw) and not re.search(r"\boption\s+(?:sale|expiration)\b", raw, re.I):
                is_opt_ctx = True
            elif ("/ cusip:" in low or "| cusip:" in low or "cusip number" in low) and not _RE_OPT_SEC.search(raw):
                is_opt_ctx = False

            b_idx: int | None = None
            b_sz: int | None = None
            m_of = _RE_BATCH_OF.search(raw)
            m_for = _RE_BATCH_FOR.search(raw)
            m_tot = _RE_TOTAL_OF.search(raw)
            if m_of:
                b_idx, b_sz = int(m_of.group(1)), int(m_of.group(2))
                open_batch_sz, open_batch_seen = b_sz, b_idx
            elif m_for:
                b_sz = int(m_for.group(1))
                open_batch_sz, open_batch_seen = b_sz, 0
            elif m_tot:
                b_sz = int(m_tot.group(1))
                open_batch_sz, open_batch_seen = None, 0

            words: list[tuple[float, float, float, float, str]] = vr["words"]
            eff_w = float(vr["eff_w"])
            raw_toks = [w[4] for w in words]
            ttypes, mtxt = mask_row_tokens(raw_toks)
            txs = [max(0.0, min(1.0, ((w[0] + w[2]) / 2.0) / eff_w)) for w in words]
            nx0, ny0, nx1, ny1 = vr["bbox_norm"]

            rows.append(
                TableRowInput(
                    row_id=f"p{page_num:03d}:r{r_idx:04d}",
                    page_num=page_num,
                    row_index_on_page=r_idx,
                    raw_text=raw,
                    masked_text=mtxt,
                    x0=nx0,
                    y0=ny0,
                    x1=nx1,
                    y1=ny1,
                    is_page_start=(r_idx == 0),
                    is_page_end=(r_idx == n_pg - 1),
                    section_caption=f"{cur_form}:{cur_term.upper()}:{cur_basis.upper()}"
                    + (f":BOX_{cur_box}" if cur_box else ""),
                    form_type=cur_form,
                    holding_period=cur_term,
                    basis_reported=cur_basis,
                    form8949_box=cur_box,
                    token_types=ttypes,
                    token_x_centers=txs,
                    batch_index=b_idx,
                    batch_size=b_sz,
                    has_contd_marker=bool(_RE_CONTD.search(raw)),
                    has_unknown_basis_marker=bool(_RE_UNKNOWN.search(raw)),
                    is_option_context=is_opt_ctx,
                    open_group_from_prev_page=(prev_open and r_idx < 16),
                    display_bbox=vr.get("display_bbox_norm"),
                )
            )

    if not rows:
        return Form1099BPdfParseResult(
            broker_name=broker_name,
            tax_year=tax_year,
            form_types=(),
            editable_lots=(),
            review_only_lots=(),
            rejected_groups=(),
            reconciliation_checks=(),
            used_fallback=clf.used_fallback,
            model_version=clf.model_version,
        )

    # Step 2: Classify row structure via offline ONNX BiGRU (or deterministic fallback)
    labels, sections = clf.predict_with_sections(rows)
    if sections:
        caption = ""
        for row, label, section in zip(rows, labels, sections, strict=True):
            # Never promote a page identified as digital assets to a stock sale.
            if row.form_type != "1099-DA":
                row.form_type = section.form
            row.holding_period = {"short": "short_term", "long": "long_term"}.get(
                section.term, "unknown"
            )
            row.basis_reported = {"reported": "covered", "unreported": "noncovered"}.get(
                section.basis, "unknown"
            )
            row.form8949_box = section.box
            # A repeated, wrapped heading may be incomplete until the next trade.
            # Totals reconcile the preceding ledger, even at a section boundary.
            if label in TRANSACTION_LABELS or label == "batch_heading":
                caption = f"{row.form_type}:{section.term}:{section.basis}:{section.box}"
            row.section_caption = caption

    # Step 3: Local unmasked token resolution, reconciliation, and safety enforcement
    editable: list[ParsedDispositionRow] = []
    review_only: list[ParsedDispositionRow] = []
    rejected: list[RejectedBatchOrGroup] = []
    checks: list[ReconciliationSummary] = []

    current_security = ""
    open_batch: dict[str, Any] | None = None
    sec_rows: list[ParsedDispositionRow] = []
    cat_rows: list[ParsedDispositionRow] = []
    last_section = ""
    batch_seq = 0
    failed_rows: set[str] = set()
    col_map: dict[str, float] = {}

    def _reject_batch(code: str, msg: str) -> None:
        nonlocal open_batch
        if open_batch is None:
            return
        b_items: list[ParsedDispositionRow] = open_batch["items"]
        b_ids = {item.row_id for item in b_items}
        editable[:] = [x for x in editable if x.row_id not in b_ids]
        review_only[:] = [x for x in review_only if x.row_id not in b_ids]
        sec_rows[:] = [x for x in sec_rows if x.row_id not in b_ids]
        # Retain the printed row values only in the category arithmetic. A
        # rejected batch cannot become editable if the wider ledger balances.
        rejected.append(
            RejectedBatchOrGroup(
                group_id=str(open_batch["id"]),
                pages=tuple(sorted(set(open_batch["pages"]))),
                reason_code=code,
                explanation=msg,
            )
        )
        open_batch = None

    for idx, (row, label) in enumerate(zip(rows, labels)):
        next_row = rows[idx + 1] if idx + 1 < len(rows) else None
        if idx == 0 or rows[idx - 1].page_num != row.page_num:
            col_map = {}

        if row.section_caption != last_section and last_section != "":
            if open_batch is not None:
                _reject_batch("incomplete_batch_across_section", f"Batch {open_batch['id']} remained open across section change.")
            sec_rows.clear()
            cat_rows.clear()
        last_section = row.section_caption

        if label == "uncertain":
            if open_batch is not None:
                open_batch["pages"].append(row.page_num)
                _reject_batch("uncertain_row_in_batch", f"Uncertain row at page {row.page_num} inside open batch.")
            else:
                rejected.append(
                    RejectedBatchOrGroup(
                        group_id=f"unc_{row.row_id}",
                        pages=(row.page_num,),
                        reason_code="uncertain_prediction",
                        explanation=f"Ambiguous row {row.row_id} routed to manual review.",
                    )
                )
            continue

        if label in ("other", "continuation"):
            low = row.raw_text.lower()
            _update_column_map(row, col_map)
            if sections:
                sec_ev = sections[idx].security
                if sec_ev == "start":
                    norm_sec = _RE_CONTD.sub("", row.raw_text).strip()
                    if open_batch is not None:
                        _reject_batch("incomplete_batch_new_security", f"New security appeared before batch {open_batch['id']} closed.")
                    current_security = norm_sec
                    sec_rows.clear()
                elif sec_ev == "continue":
                    if open_batch is not None:
                        open_batch["pages"].append(row.page_num)
            else:
                is_sec = (
                    "/ cusip:" in low or "| cusip:" in low or "cusip number" in low or "cusip:" in low
                    or bool(re.search(r"\b(?:call|put)\s+[A-Z]{1,6}\s+\d{2}/\d{2}/\d{2}", row.raw_text))
                )
                if is_sec:
                    norm_sec = _RE_CONTD.sub("", row.raw_text).strip()
                    if label == "other" and not row.has_contd_marker and norm_sec != current_security:
                        if open_batch is not None:
                            _reject_batch("incomplete_batch_new_security", f"New security appeared before batch {open_batch['id']} closed.")
                        current_security = norm_sec
                        sec_rows.clear()
                    elif open_batch is not None:
                        open_batch["pages"].append(row.page_num)
            continue

        if label == "batch_heading":
            if open_batch is not None:
                _reject_batch("nested_or_unclosed_batch", f"New batch heading appeared before {open_batch['id']} closed.")
            batch_seq += 1
            m_for = _RE_BATCH_FOR.search(row.raw_text)
            open_batch = {
                "id": f"batch_{batch_seq:04d}",
                "expected_size": int(m_for.group(1)) if m_for else row.batch_size,
                "sale_date": m_for.group(2) if m_for else None,
                "seen_indices": [],
                "items": [],
                "pages": [row.page_num],
            }
            continue

        if label == "batch_total":
            m_tot = _RE_TOTAL_OF.search(row.raw_text)
            tot_n = int(m_tot.group(1)) if m_tot else row.batch_size
            p_tot, b_tot = _parse_summary_cents(row.raw_text)
            if open_batch is None:
                rejected.append(
                    RejectedBatchOrGroup(
                        group_id=f"orphan_bt_{row.row_id}",
                        pages=(row.page_num,),
                        reason_code="orphan_batch_total",
                        explanation=f"Batch total at page {row.page_num} had no open batch heading.",
                    )
                )
                continue

            open_batch["pages"].append(row.page_num)
            items: list[ParsedDispositionRow] = open_batch["items"]
            exp_n: int | None = open_batch["expected_size"] or tot_n
            sum_p = sum(it.proceeds_cents or 0 for it in items)
            any_unk = any(it.basis_is_unknown for it in items)
            sum_b = None if any_unk else sum(it.cost_basis_cents or 0 for it in items)
            tol_c = max(5, 2 * max(len(items), 1))

            issues: list[str] = []
            if exp_n is not None and len(items) != exp_n:
                issues.append(f"expected {exp_n} trades, found {len(items)}")
            if tot_n is not None and exp_n is not None and tot_n != exp_n:
                issues.append(f"heading count {exp_n} != total count {tot_n}")
            seen_i: list[int] = open_batch["seen_indices"]
            if len(seen_i) != len(set(seen_i)):
                issues.append(f"duplicate batch indices {seen_i}")
            if exp_n is not None and seen_i and set(seen_i) != set(range(1, exp_n + 1)):
                issues.append(f"batch indices {seen_i} incomplete for 1..{exp_n}")
            if p_tot is not None and abs(sum_p - p_tot) > tol_c:
                issues.append(f"proceeds mismatch ({sum_p / 100:.2f} vs {p_tot / 100:.2f})")
            if b_tot is not None and sum_b is not None and abs(sum_b - b_tot) > tol_c:
                issues.append(f"basis mismatch ({sum_b / 100:.2f} vs {b_tot / 100:.2f})")

            passed = not issues
            checks.append(ReconciliationSummary("batch_total", row.page_num, passed, "ok" if passed else "; ".join(issues)))
            if not passed:
                _reject_batch("batch_reconciliation_failed", "; ".join(issues))
            else:
                open_batch = None
            continue

        if label == "security_subtotal":
            if open_batch is not None:
                _reject_batch("unclosed_batch_before_subtotal", f"Subtotal reached before batch {open_batch['id']} closed.")
            p_sub, b_sub = _parse_summary_cents(row.raw_text)
            if p_sub is None and b_sub is None:
                continue
            sum_p = sum(it.proceeds_cents or 0 for it in sec_rows)
            sum_b = None if any(it.basis_is_unknown for it in sec_rows) else sum(it.cost_basis_cents or 0 for it in sec_rows)
            tol_c = max(5, 2 * max(len(sec_rows), 1))
            ok = bool(sec_rows) and (p_sub is None or abs(sum_p - p_sub) <= tol_c) and (b_sub is None or sum_b is None or abs(sum_b - b_sub) <= tol_c)
            if not ok and len(cat_rows) > len(sec_rows) and p_sub is not None and b_sub is not None:
                cat_p = sum(it.proceeds_cents or 0 for it in cat_rows)
                cat_b = None if any(it.basis_is_unknown for it in cat_rows) else sum(it.cost_basis_cents or 0 for it in cat_rows)
                cat_tol = max(5, 2 * len(cat_rows))
                if cat_b is not None and abs(cat_p - p_sub) <= cat_tol and abs(cat_b - b_sub) <= cat_tol:
                    checks.append(ReconciliationSummary("category_total", row.page_num, True, "ok"))
                    cat_rows.clear()
                    sec_rows.clear()
                    continue
            checks.append(ReconciliationSummary("security_subtotal", row.page_num, ok, "ok" if ok else "subtotal mismatch"))
            if not ok:
                failed_rows.update(it.row_id for it in sec_rows)
            sec_rows.clear()
            continue

        if label == "category_total":
            if open_batch is not None:
                _reject_batch("unclosed_batch_before_category_total", f"Category total reached before batch {open_batch['id']} closed.")
            p_cat, b_cat = _parse_summary_cents(row.raw_text)
            sum_p = sum(it.proceeds_cents or 0 for it in cat_rows)
            sum_b = None if any(it.basis_is_unknown for it in cat_rows) else sum(it.cost_basis_cents or 0 for it in cat_rows)
            tol_c = max(5, 2 * max(len(cat_rows), 1))
            m_it = _RE_TOTAL_ITEMS.search(row.raw_text)
            ok_cnt = m_it is None or len(cat_rows) == int(m_it.group(1))
            ok = bool(cat_rows) and ok_cnt and (p_cat is None or abs(sum_p - p_cat) <= tol_c) and (b_cat is None or sum_b is None or abs(sum_b - b_cat) <= tol_c)
            checks.append(ReconciliationSummary("category_total", row.page_num, ok, "ok" if ok else "category total mismatch"))
            if not ok:
                failed_rows.update(it.row_id for it in cat_rows)
            cat_rows.clear()
            sec_rows.clear()
            continue

        if label in TRANSACTION_LABELS:
            eff_label = "option_close" if (label == "ordinary_sale" and row.is_option_context) else label
            next_is_cont = next_row is not None and idx + 1 < len(labels) and labels[idx + 1] == "continuation"
            sale_dt_hint: str | None = open_batch["sale_date"] if open_batch is not None else None
            d_acq, d_sold, p_c, b_c, b_unk, w_c = _parse_row_values(
                row, next_row if next_is_cont else None, sale_dt_hint, col_map
            )
            if p_c is None and b_c is None:
                rejected.append(
                    RejectedBatchOrGroup(
                        group_id=f"no_amt_{row.row_id}",
                        pages=(row.page_num,),
                        reason_code="unresolved_transaction_amounts",
                        explanation=f"Could not resolve printed amounts on page {row.page_num}.",
                    )
                )
                continue

            if open_batch is None and row.batch_index is not None:
                rejected.append(
                    RejectedBatchOrGroup(
                        group_id=f"orphan_mem_{row.row_id}",
                        pages=(row.page_num,),
                        reason_code="orphan_batch_member",
                        explanation=f"Numbered entry ({row.batch_index} of {row.batch_size}) on page {row.page_num} had no open batch heading.",
                    )
                )
                continue

            is_opt = eff_label in ("option_close", "expiration")
            term_lit: Literal["short", "long", "undetermined"] = (
                "short" if row.holding_period == "short_term" else ("long" if row.holding_period == "long_term" else "undetermined")
            )
            reasons: list[str] = []
            if not w_c and p_c is not None and b_c is not None and not b_unk:
                column_wash = _column_wash_cents(
                    row,
                    col_map.get("wash"),
                    p_c,
                    b_c,
                    discount_x=col_map.get("discount"),
                )
                if column_wash is None:
                    reasons.append("ambiguous_wash_adjustment")
                else:
                    w_c = column_wash
            if is_opt:
                reasons.append("option_row_never_auto_filing")
            if b_unk or b_c is None:
                reasons.append("cost_basis_unknown")
            if row.basis_reported != "covered":
                reasons.append(f"basis_status_{row.basis_reported}")
            if term_lit == "undetermined":
                reasons.append("holding_period_undetermined")
            if row.form_type == "1099-DA":
                reasons.append("digital_asset_review_required")
            elif row.form_type != "1099-B":
                reasons.append("form_unconfirmed")
            if sections and row.form8949_box not in ("A", "D"):
                reasons.append("covered_box_unconfirmed")
            if d_sold is None or p_c is None:
                reasons.append("incomplete_sale")
            if d_acq is None and not any(_RE_VARIOUS_TOKEN.fullmatch(t) for t in row.raw_text.split()):
                reasons.append("acquisition_date_unknown")

            can_auto = not reasons

            disp = ParsedDispositionRow(
                row_id=row.row_id,
                row_label=eff_label,
                form_type=row.form_type,
                description=current_security or row.raw_text[:60],
                date_acquired=d_acq,
                date_sold=d_sold,
                proceeds_cents=p_c,
                cost_basis_cents=None if b_unk else b_c,
                basis_is_unknown=b_unk,
                wash_sale_cents=w_c,
                term=term_lit,
                basis_reported_to_irs=(row.basis_reported == "covered"),
                source=FieldSource(
                    page=row.page_num,
                    bbox=row.display_bbox or (row.x0, row.y0, row.x1, row.y1),
                ),
                eligible_for_auto_filing=can_auto,
                review_reasons=tuple(reasons),
                form8949_box=row.form8949_box,
                proceeds_treatment=sections[idx].proceeds if sections else "unknown",
                section_row_ids=sections[idx].evidence if sections else (),
            )
            if can_auto:
                editable.append(disp)
            else:
                review_only.append(disp)
            sec_rows.append(disp)
            cat_rows.append(disp)
            if open_batch is not None:
                if row.batch_index is not None:
                    open_batch["seen_indices"].append(row.batch_index)
                open_batch["items"].append(disp)
                open_batch["pages"].append(row.page_num)

    if open_batch is not None:
        _reject_batch("unclosed_batch_eof", f"Batch {open_batch['id']} reached end of document without a batch total.")

    warnings: list[str] = []
    if failed_rows:
        review_only.extend(
            replace(lot, eligible_for_auto_filing=False, review_reasons=("total_mismatch",))
            for lot in editable if lot.row_id in failed_rows
        )
        editable = [lot for lot in editable if lot.row_id not in failed_rows]
    if any(not check.passed for check in checks):
        warnings.append("Some printed totals could not be reconciled. Review the statement.")
    pending = sum(lot.row_label == "ordinary_sale" for lot in review_only)
    if pending:
        warnings.append(f"{pending} sale(s) require manual review and were excluded from editable lots.")
    if clf.used_fallback:
        warnings.append("1099-B row classifier ONNX artifact unavailable; used offline deterministic fallback.")
    opt_count = sum(1 for r in review_only if r.row_label in ("option_close", "expiration"))
    if opt_count:
        warnings.append(
            f"Recovered {opt_count} option transaction row(s) as read-only for manual review (option rows are never auto-filed)."
        )
    unk_count = sum(1 for r in review_only if r.basis_is_unknown)
    if unk_count:
        warnings.append(
            f"Preserved {unk_count} transaction row(s) with unknown cost basis for review (basis not coerced to $0.00)."
        )
    da_count = sum(1 for r in review_only if r.form_type == "1099-DA")
    if da_count:
        warnings.append(f"Recovered {da_count} Form 1099-DA digital asset row(s) for manual review.")
    for rg in rejected:
        warnings.append(f"Rejected group {rg.group_id} ({rg.reason_code}): {rg.explanation}")

    return Form1099BPdfParseResult(
        broker_name=broker_name,
        tax_year=tax_year,
        form_types=tuple(sorted({r.form_type for r in rows if r.form_type in ("1099-B", "1099-DA")})),
        editable_lots=tuple(editable),
        review_only_lots=tuple(review_only),
        rejected_groups=tuple(rejected),
        reconciliation_checks=tuple(checks),
        used_fallback=clf.used_fallback,
        model_version=clf.model_version,
        warnings=tuple(warnings),
    )
