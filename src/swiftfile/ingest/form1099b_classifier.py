"""Offline ONNX BiGRU row classifier for Form 1099-B / 1099-DA tables.

Zero training/PyTorch dependencies at runtime: loads the approved compact ONNX
artifact (`row_classifier.onnx` + `vocab.json` + `release_record.json`), verifies
SHA-256 checksums, masks rows to domain-invariant structural/geometric features,
and runs pure offline CPU inference via `onnxruntime`.

If `onnxruntime` is unavailable, the artifact is absent, or checksum verification
fails, transparently falls back to `DeterministicGroupedRuleClassifier` with
`used_fallback = True`.
"""

from __future__ import annotations

import hashlib
import json
import math
import re
import sys
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from swiftfile.ingest.form1099b_sections import HEADS, Section, SectionState, section_words

ROW_LABELS: tuple[str, ...] = (
    "ordinary_sale",
    "option_close",
    "expiration",
    "batch_heading",
    "batch_total",
    "security_subtotal",
    "category_total",
    "continuation",
    "other",
    "uncertain",
)
TRANSACTION_LABELS: frozenset[str] = frozenset({"ordinary_sale", "option_close", "expiration"})

_TOKEN_TYPE_LIST: tuple[str, ...] = (
    "DATE",
    "AMT",
    "NEG_AMT",
    "ZERO_AMT",
    "QTY",
    "UNKNOWN_MARKER",
    "EMPTY_CELL",
    "CUSIP",
    "SYM",
    "ENT",
    "BATCH_NUM",
    "FLAG",
    "CONTD",
    "FORM_CODE",
    "BOX_REF",
    "YEAR",
    "SMALL_INT",
    "KEYWORD",
    "SEP",
)

_STRUCTURAL_VOCAB: frozenset[str] = frozenset(
    {
        "form", "schedule", "part", "box", "boxes", "line", "lines", "section",
        "irs", "omb", "copy", "recipient", "payer", "filer", "broker", "barter",
        "exchange", "proceeds", "from", "and", "transactions", "transaction",
        "digital", "asset", "assets", "crypto", "stablecoins", "qualified",
        "short", "long", "term", "short-term", "long-term", "undetermined",
        "unknown", "covered", "noncovered", "non-covered", "tax", "lot", "lots",
        "security", "securities", "property", "description", "cusip", "symbol",
        "code", "name", "number", "no", "id", "identifier", "units", "unit",
        "quantity", "qty", "shares", "sh", "shs", "sold", "disposed", "acquired",
        "date", "dates", "cost", "other", "basis", "unadjusted", "adjusted",
        "gain", "loss", "gains", "losses", "realized", "net", "gross", "accrued",
        "market", "mkt", "discount", "disc", "wash", "sale", "sales", "disallowed",
        "federal", "state", "income", "withheld", "withholding", "backup",
        "additional", "information", "info", "notes", "note", "remarks",
        "reported", "not", "provided", "checked", "unchecked", "applicable",
        "checkbox", "report", "on", "with", "for", "of", "to", "in", "by", "as",
        "is", "are", "was", "were", "be", "the", "a", "an", "or", "if", "at",
        "that", "this", "these", "which", "where", "when", "per", "into",
        "ordinary", "collectible", "collectibles", "qof", "fatca", "filing",
        "requirement", "summary", "detail", "details", "statement", "consolidated",
        "composite", "reporting", "original", "corrected", "void", "final",
        "page", "pages", "continued", "cont", "cont'd", "contd",
        "option", "options", "call", "put", "close", "closing", "closed",
        "open", "opening", "written", "write", "expire", "expired", "expiration",
        "expiring", "exercise", "exercised", "assignment", "assigned", "contract",
        "contracts", "sell", "buy", "bought", "purchase", "purchased", "redemption",
        "redeemed", "maturity", "matured", "liquidation", "merger", "tender",
        "disposition", "dispositions", "activity", "type", "action", "transfer",
        "transferred", "customer-provided", "cash", "only", "various", "mult",
        "multiple", "n/a", "na", "none", "available", "missing", "uncosted",
        "total", "totals", "subtotal", "subtotals", "sub-total", "sub-totals",
        "grand", "item", "items", "count", "st", "lt", "combined",
        "w", "d", "g", "n", "m", "x", "z", "a", "b", "c", "e", "f", "h", "i",
        "j", "k", "l", "s", "p", "r", "v", "u",
        "see", "instructions", "below", "above", "refer", "account", "important",
        "furnished", "internal", "revenue", "service", "required", "file",
        "return", "negligence", "penalty", "sanction", "imposed", "taxable",
        "determines", "has", "been", "remember", "taxpayers", "ultimately",
        "responsible", "accuracy", "their", "your", "our", "we", "you", "may",
        "should", "must", "can", "will", "all", "any", "each", "also",
        "except", "unless", "indicated", "shown", "column", "columns", "amount",
        "amounts", "value", "values", "price", "prices", "less", "commissions",
        "premium", "premiums", "method", "fifo", "average", "captured", "source",
        "trading", "footnotes", "footnote", "end", "endnotes", "label",
        "substitute", "stocks", "stock", "bonds", "bond", "etf", "fund", "funds",
        "common", "class", "par", "new", "com", "cl", "inc", "corp", "llc", "lp",
        "ltd", "co", "holdings", "group", "trust", "etn", "adr", "reit",
        "gain/loss", "gain/(loss)", "g/(l)", "date/time", "sub", "category",
        "box-a", "box-b", "box-d", "box-e", "box-h", "box-k",
        "1a", "1b", "1c", "1d", "1e", "1f", "1g", "1h", "1i", "2a", "3a", "3b",
        "12a", "12b",
    }
)

_HEADER_PHRASES: tuple[str, ...] = (
    "important tax information",
    "internal revenue service",
    "negligence penalty",
    "description of property",
    "cost or other basis",
    "wash sale loss",
    "omb no",
    "fatca",
    "report on form 8949",
    "transactions for covered",
    "transactions for noncovered",
    "not reported to the irs",
    "proceeds from broker",
    "digital asset proceeds",
    "copy b for recipient",
    "closing of written options",
    "several columns include",
    "sales transactions are",
    "covered short",
    "covered long",
    "noncovered short",
    "noncovered long",
    "short term -",
    "long term -",
    "code and name of digital asset",
    "name and code of digital asset",
    "number of units",
    "additional information",
    "footnotes",
    "keep for your records",
    "box 6",
    "box 2",
    "box 5",
    "account number",
    "account no",
    "taxpayer",
)

_RE_DATE_SLASH = re.compile(r"^\d{1,2}/\d{1,2}/\d{2,4}$")
_RE_DATE_DASH = re.compile(r"^\d{4}-\d{2}-\d{2}$|^\d{2}-\d{2}-\d{4}$")
_RE_TIN = re.compile(
    r"^(?:\*{3}|X{3}|\d{3})[-−](?:\*{2}|X{2}|\d{2})[-−]\d{4}$|^\d{2}[-−]\d{7}$|^\*{4,}\d{3,4}$"
)
_RE_PHONE = re.compile(r"^\(?\d{3}\)?[-.\s]\d{3}[-.\s]\d{4}$")
_RE_CURRENCY = re.compile(r"^[+-]?\(?[+-]?\$?\d{1,3}(?:,\d{3})*\.\d{2}\)?$|^[+-]?\$?\d+\.\d{2}$")
_RE_ZERO_AMT = re.compile(r"^[+-]?\(?\$?0+(?:,0+)*\.00\)?$")
_RE_QUANTITY = re.compile(r"^-?\d{1,3}(?:,\d{3})*\.\d{3,}$|^-?\d+\.\d{3,}$")
_RE_PURE_INT = re.compile(r"^\d+$")
_RE_CUSIP_OR_DTI = re.compile(r"^(?=[A-Z0-9]{8,10}$)(?=.*\d)(?=.*[A-Z])[A-Z0-9]{8,10}$|^\d{9}$")
_RE_OPT_OCC = re.compile(r"^[A-Z]{1,6}\d{6}[CP]\d{8}$")
_RE_MONTH_WORD = re.compile(
    r"^(?:jan|feb|mar|apr|may|jun|jul|aug|sep|sept|oct|nov|dec)[a-z]*\.?$", re.I
)
_RE_SEP = re.compile(r"^[\.\-–—_/|:;,\(\)\[\]\$\*\+]+$")
_RE_BOX_REF = re.compile(r"^(?:1[a-i]|2[a-f]?|3[ab]?|4|5|6|7|8|9|10|11|12[ab]?|13|14|15|16)-?$", re.I)

_RE_M_BATCH_FOR = re.compile(r"\b\d{1,3}\s+transactions?\s+for\s+<DATE>", re.I)
_RE_M_TOTAL_OF = re.compile(r"\btotal\s+of\s+\d{1,3}\s+transactions?\b", re.I)
_RE_M_K_OF_N = re.compile(r"\b\d{1,3}\s+of\s+\d{1,3}\b", re.I)
_RE_M_TOTAL_ITEMS = re.compile(r"\btotal\s+\d{1,4}\s+items?\b|\btotal\s*\(\d{1,4}\s+items?\)", re.I)


@dataclass
class TableRowInput:
    """Visual row extracted from a 1099-B / 1099-DA table page."""

    row_id: str
    page_num: int
    row_index_on_page: int
    raw_text: str
    masked_text: str
    x0: float
    y0: float
    x1: float
    y1: float
    is_page_start: bool
    is_page_end: bool
    section_caption: str
    form_type: str
    holding_period: str
    basis_reported: str
    form8949_box: str
    token_types: list[str] = field(default_factory=list)
    token_x_centers: list[float] = field(default_factory=list)
    batch_index: int | None = None
    batch_size: int | None = None
    has_contd_marker: bool = False
    has_unknown_basis_marker: bool = False
    is_option_context: bool = False
    open_group_from_prev_page: bool = False
    display_bbox: tuple[float, float, float, float] | None = None


def mask_row_tokens(raw_tokens: list[str]) -> tuple[list[str], str]:
    """Mask raw tokens into semantic token types + allowlist-masked text (preserving batch numbers)."""
    n = len(raw_tokens)
    lows = [t.strip("()[].,;:").lower() for t in raw_tokens]
    batch_num_indices: set[int] = set()
    for i in range(n):
        if i + 2 < n and _RE_PURE_INT.match(lows[i]) and lows[i + 1] == "of" and _RE_PURE_INT.match(lows[i + 2]):
            if int(lows[i]) <= 500 and int(lows[i + 2]) <= 500:
                batch_num_indices.add(i)
                batch_num_indices.add(i + 2)
        if i + 2 < n and _RE_PURE_INT.match(lows[i]) and lows[i + 1] in ("transaction", "transactions") and lows[i + 2] == "for":
            if int(lows[i]) <= 500:
                batch_num_indices.add(i)
        if i >= 2 and i + 1 < n and lows[i - 2] == "total" and lows[i - 1] == "of" and _RE_PURE_INT.match(lows[i]) and lows[i + 1] in ("transaction", "transactions"):
            if int(lows[i]) <= 500:
                batch_num_indices.add(i)
        if i >= 1 and i + 1 < n and lows[i - 1] == "total" and _RE_PURE_INT.match(lows[i]) and lows[i + 1] in ("item", "items"):
            if int(lows[i]) <= 5000:
                batch_num_indices.add(i)

    token_types: list[str] = []
    masked_tokens: list[str] = []
    for i, raw in enumerate(raw_tokens):
        tok = raw.strip()
        if not tok:
            continue
        prev_t = raw_tokens[i - 1] if i > 0 else ""
        if i in batch_num_indices and _RE_PURE_INT.match(tok):
            ttype, mtok = "BATCH_NUM", tok
        elif _RE_SEP.match(tok):
            ttype, mtok = ("EMPTY_CELL", tok) if tok in ("...", "--", "---", "-", "—") else ("SEP", tok)
        else:
            stripped = tok.strip("()[].,;:")
            low = stripped.lower()
            if low in ("n/a", "unknown", "various", "uncosted"):
                ttype, mtok = "UNKNOWN_MARKER", low.upper()
            elif _RE_TIN.match(stripped):
                ttype, mtok = "TIN", "<TIN>"
            elif _RE_PHONE.match(stripped):
                ttype, mtok = "PHONE", "<PHONE>"
            elif _RE_DATE_SLASH.match(stripped) or _RE_DATE_DASH.match(stripped):
                ttype, mtok = "DATE", "<DATE>"
            elif _RE_MONTH_WORD.match(stripped):
                ttype, mtok = "DATE", "<MONTH>"
            elif _RE_QUANTITY.match(stripped.lstrip("$")):
                ttype, mtok = "QTY", "<QTY>"
            elif _RE_CURRENCY.match(tok) or _RE_CURRENCY.match(stripped):
                if _RE_ZERO_AMT.match(tok) or _RE_ZERO_AMT.match(stripped):
                    ttype, mtok = "ZERO_AMT", "<ZERO_AMT>"
                elif tok.startswith("-") or tok.startswith("(") or stripped.startswith("-"):
                    ttype, mtok = "NEG_AMT", "<NEG_AMT>"
                else:
                    ttype, mtok = "AMT", "<AMT>"
            elif _RE_OPT_OCC.match(stripped):
                ttype, mtok = "CUSIP", "<OPT_SYM>"
            elif _RE_CUSIP_OR_DTI.match(stripped):
                ttype, mtok = "CUSIP", "<CUSIP>"
            elif low in ("1099-b", "1099-b*", "1099-da", "1099-div", "1099-int", "8949", "1040", "1256"):
                ttype, mtok = "FORM_CODE", stripped.upper().rstrip("*")
            elif _RE_BOX_REF.match(stripped) and (
                prev_t.lower().strip("(:") in ("box", "boxes", "line", "lines")
                or tok.endswith("-")
                or (tok.startswith("(") and tok.endswith(")"))
            ):
                ttype, mtok = "BOX_REF", tok.lower()
            elif _RE_PURE_INT.match(stripped):
                val = int(stripped)
                if 1990 <= val <= 2035 and len(stripped) == 4:
                    ttype, mtok = "YEAR", "<YEAR>"
                elif len(stripped) >= 5:
                    ttype, mtok = "ACCT", "<ACCT>"
                else:
                    ttype, mtok = "SMALL_INT", "<INT>"
            elif re.search(r"\d", stripped) and len(stripped) >= 5:
                ttype, mtok = ("KEYWORD", low) if low in _STRUCTURAL_VOCAB else ("ID", "<ID>")
            elif low in _STRUCTURAL_VOCAB:
                if low in ("w", "d", "g", "n", "x", "z", "m") and tok.isupper() and len(stripped) == 1:
                    ttype, mtok = "FLAG", stripped.upper()
                elif low in ("cont'd", "continued", "contd"):
                    ttype, mtok = "CONTD", "(cont'd)"
                else:
                    ttype, mtok = "KEYWORD", low
            elif "-" in low and all(p in _STRUCTURAL_VOCAB for p in low.split("-") if p):
                ttype, mtok = "KEYWORD", low
            elif stripped.isupper() and stripped.isalpha() and 2 <= len(stripped) <= 5:
                ttype, mtok = "SYM", "<SYM>"
            else:
                ttype, mtok = "ENT", "<ENT>"
        token_types.append(ttype)
        if mtok:
            masked_tokens.append(mtok)

    collapsed: list[str] = []
    for m in masked_tokens:
        if m == "<ENT>" and collapsed and collapsed[-1] == "<ENT>":
            continue
        collapsed.append(m)
    return token_types, " ".join(collapsed)


def _tokenize_ngrams(masked_text: str) -> list[str]:
    toks = [t.strip(".,;:") for t in masked_text.lower().split() if t.strip(".,;:")]
    norm = ["<bn>" if re.match(r"^\d{1,3}$", t) else t for t in toks]
    out = list(norm)
    for i in range(len(norm) - 1):
        out.append(f"{norm[i]} {norm[i + 1]}")
    return out


def _extract_dense_features(rows: list[TableRowInput]) -> list[list[float]]:
    n = len(rows)
    feats: list[list[float]] = []
    for i, r in enumerate(rows):
        mtxt = r.masked_text
        low = mtxt.lower()
        toks = mtxt.split()
        ntoks = max(len(toks), 1)
        width = max(0.0, r.x1 - r.x0)
        height = max(0.0, r.y1 - r.y0)

        if i > 0 and rows[i - 1].page_num == r.page_num:
            dy_prev = max(-0.2, min(0.5, r.y0 - rows[i - 1].y1))
            dx0_prev = max(-0.5, min(0.5, r.x0 - rows[i - 1].x0))
        else:
            dy_prev, dx0_prev = 0.25, 0.0

        if i + 1 < n and rows[i + 1].page_num == r.page_num:
            dy_next = max(-0.2, min(0.5, rows[i + 1].y0 - r.y1))
            dx0_next = max(-0.5, min(0.5, rows[i + 1].x0 - r.x0))
        else:
            dy_next, dx0_next = 0.25, 0.0

        t_counts = Counter(r.token_types)
        n_dates = t_counts["DATE"]
        n_amt = t_counts["AMT"]
        n_neg = t_counts["NEG_AMT"]
        n_zero = t_counts["ZERO_AMT"]
        n_money = n_amt + n_neg + n_zero
        n_qty = t_counts["QTY"]
        n_cusip = t_counts["CUSIP"]
        n_ent = t_counts["ENT"]

        first_money_is_zero = 0.0
        for tt in r.token_types:
            if tt in ("AMT", "NEG_AMT", "ZERO_AMT"):
                first_money_is_zero = 1.0 if tt == "ZERO_AMT" else 0.0
                break

        first_date_x = first_qty_x = first_amt_x = 0.0
        for tt, xc in zip(r.token_types, r.token_x_centers):
            if tt == "DATE" and first_date_x == 0.0:
                first_date_x = float(xc)
            elif tt == "QTY" and first_qty_x == 0.0:
                first_qty_x = float(xc)
            elif tt in ("AMT", "NEG_AMT", "ZERO_AMT") and first_amt_x == 0.0:
                first_amt_x = float(xc)

        starts_total = float(bool(re.match(r"^(?:totals?\b|total\s*:|total\s+short|total\s+long)", low)))
        starts_subtotal = float(bool(re.match(r"^(?:security\s+totals?|security\s+subtotal|sub-?totals?\b)", low)))
        starts_cat_subtotal = float(bool(re.match(r"^subtotal\s+[—-]\s*(?:short|long)|^subtotal\s+(?:short|long)", low)))
        has_total_kw = float("total" in low)
        has_subtotal_kw = float("subtotal" in low or "sub-total" in low or "security total" in low)
        has_batch_for = float(bool(_RE_M_BATCH_FOR.search(mtxt)))
        has_total_of = float(bool(_RE_M_TOTAL_OF.search(low)))
        has_k_of_n = float(bool(_RE_M_K_OF_N.search(low)))
        has_total_items = float(bool(_RE_M_TOTAL_ITEMS.search(low)))
        has_option_kw = float("option" in low)
        has_call_put = float(bool(re.search(r"\b(?:call|put|close-call|close-put)\b", low)))
        has_close_kw = float(bool(re.search(r"\b(?:close|closing|close-call|close-put|written)\b", low)))
        has_expir_kw = float(bool(re.search(r"\b(?:expir|expired|expiration)\b", low)))
        has_sale_act = float(bool(re.search(r"\b(?:sale|exchange|redemption|disposition)\b", low)))
        has_cusip_lbl = float("cusip" in low)
        has_symbol_lbl = float("symbol" in low)
        has_various = float("various" in low)
        has_unk_basis = float(r.has_unknown_basis_marker or "unknown" in low or "n/a" in low)
        has_contd = float(r.has_contd_marker or "(cont'd)" in low)
        has_header_prose = float(any(p in low for p in _HEADER_PHRASES))
        has_withheld_total = float(
            bool(re.match(r"^total\s+(?:federal|state|ca|ny|sales\s+price|short-term\s+sales|long-term\s+sales)", low))
        )
        has_summary_box = float(
            bool(re.match(r"^(?:box\s+[a-f]\s+(?:short|long|wash)|total\s+(?:st|lt)\b|net\s+totals|grand\s+total)", low))
        )
        has_page_kw = float(low.startswith("page ") or "page <int> of" in low)
        is_opt_ctx = float(r.is_option_context)
        is_long_prose = float(len(mtxt) > 120 and n_money == 0)
        is_short_line = float(len(toks) <= 5 and n_money == 0)

        num_ratio = (n_dates + n_money + n_qty) / float(ntoks)
        money_ratio = n_money / float(ntoks)
        len_log = math.log1p(len(mtxt)) / 6.0
        ntoks_log = math.log1p(ntoks) / 4.0

        has_txn_shape = float(
            has_k_of_n > 0
            or (n_dates >= 1 and n_money >= 2)
            or (n_dates >= 1 and n_money >= 1 and (n_qty >= 1 or has_unk_basis > 0 or has_various > 0))
            or (n_qty >= 1 and n_money >= 2 and (has_various > 0 or has_unk_basis > 0))
        )
        is_sec_hdr_shape = float((has_cusip_lbl > 0 or (n_cusip >= 1 and n_ent >= 1)) and n_money == 0)

        feats.append(
            [
                r.x0, r.y0, r.x1, r.y1, width, height,
                dy_prev, dy_next, dx0_prev, dx0_next,
                float(r.x0 > 0.12), float(r.x0 > 0.25),
                float(r.is_page_start), float(r.is_page_end), float(r.open_group_from_prev_page),
                is_opt_ctx, float(r.form_type == "1099-DA"), float(r.row_index_on_page < 6),
                *[min(float(t_counts[tt]), 10.0) / 5.0 for tt in _TOKEN_TYPE_LIST],
                float(n_dates >= 1), float(n_dates >= 2),
                float(n_money >= 1), float(n_money >= 2), float(n_money >= 3),
                float(n_qty >= 1), first_money_is_zero,
                first_date_x, first_qty_x, first_amt_x,
                float(n_money == 0),
                num_ratio, money_ratio, len_log, ntoks_log,
                starts_total, starts_subtotal, starts_cat_subtotal,
                has_total_kw, has_subtotal_kw,
                has_batch_for, has_total_of, has_k_of_n, has_total_items,
                has_option_kw, has_call_put, has_close_kw, has_expir_kw,
                has_sale_act, has_cusip_lbl, has_symbol_lbl,
                has_various, has_unk_basis, has_contd,
                has_header_prose, has_withheld_total, has_summary_box,
                has_page_kw, is_long_prose,
                float(r.batch_index is not None),
                min(float(r.batch_index or 0), 20.0) / 10.0,
                float(r.batch_size is not None),
                min(float(r.batch_size or 0), 20.0) / 10.0,
                has_txn_shape,
                is_sec_hdr_shape,
                is_short_line,
                has_txn_shape * is_opt_ctx,
                has_total_of * is_opt_ctx,
            ]
        )
    return feats


class DeterministicGroupedRuleClassifier:
    """Offline deterministic fallback classifier (used when ONNX artifact/runtime is absent)."""

    _RE_DATE = re.compile(r"\b(?:\d{1,2}/\d{1,2}/\d{2,4}|\d{4}-\d{2}-\d{2}|\d{2}-\d{2}-\d{4})\b")
    _RE_MONEY = re.compile(
        r"(?:[+-]?\(?[+-]?\$?\s*\d{1,3}(?:,\d{3})*\.\d{2}\)?(?![\d%])|[+-]?\$?\s*\d+\.\d{2}(?![\d%]))"
    )
    _RE_QTY = re.compile(r"\b\d{1,3}(?:,\d{3})*\.\d{3,}(?!%)\b")
    _RE_BATCH_HDR = re.compile(r"\b\d{1,3}\s+transactions?\s+for\s+(?:\d{1,2}/\d{1,2}/\d{2,4}|\d{4}-\d{2}-\d{2})", re.I)
    _RE_TOTAL_OF_N = re.compile(r"\btotal\s+of\s+\d{1,3}\s+transactions?\b", re.I)
    _RE_NUMBERED = re.compile(r"\b\d{1,3}\s+of\s+\d{1,3}\s*-", re.I)
    _RE_EXPIR = re.compile(r"\b(?:option\s+expir|expir(?:ed|ation))\b", re.I)
    _RE_OPT_CLOSE = re.compile(r"\b(?:option\s+sale|written\s+option|closing\s+(?:transaction|contract)|close-(?:call|put))\b", re.I)
    _RE_OPT_SEC = re.compile(r"\b(?:CALL|PUT)\b.*(?:\$\d|\d{2}/\d{2}/\d{2})", re.I)

    def predict(self, rows: list[TableRowInput]) -> list[str]:
        preds: list[str] = []
        in_open_batch = False
        active_opt = False
        for row in rows:
            raw = row.raw_text.strip()
            low = raw.lower()
            cleaned_for_money = re.sub(r"\b(?:CALL|PUT|PAR)\s+\$\d+(?:\.\d{2})?\b", " ", raw, flags=re.I)
            n_money = len(self._RE_MONEY.findall(cleaned_for_money))

            if self._RE_BATCH_HDR.search(raw):
                in_open_batch = True
                preds.append("batch_heading")
                continue
            if row.has_contd_marker and ("cusip:" in low or "symbol:" in low or self._RE_OPT_SEC.search(raw)):
                preds.append("continuation")
                continue
            if self._RE_TOTAL_OF_N.search(raw):
                if in_open_batch:
                    in_open_batch = False
                    preds.append("batch_total")
                else:
                    preds.append("option_close" if (active_opt or row.is_option_context) else "ordinary_sale")
                continue
            if any(p in low for p in _HEADER_PHRASES) or (
                ("cusip:" in low or "cusip number" in low) and n_money == 0
            ):
                if self._RE_OPT_SEC.search(raw) and n_money == 0:
                    active_opt = True
                elif ("cusip:" in low or "cusip number" in low) and n_money == 0:
                    active_opt = False
                preds.append("other")
                continue
            if re.match(r"^(?:security\s+totals?|security\s+subtotal|sub-?totals?)\b", low):
                active_opt = False
                preds.append("security_subtotal")
                continue
            if re.match(r"^(?:totals?\s*:|totals?\b|total\s+short-?term|total\s+long-?term|total\s*\(\d+\s+items?\))", low) and n_money >= 1:
                if low.startswith("total:") and row.form_type == "1099-DA":
                    preds.append("security_subtotal")
                else:
                    active_opt = False
                    preds.append("category_total")
                continue
            if self._RE_NUMBERED.search(raw):
                if self._RE_EXPIR.search(raw):
                    preds.append("expiration")
                elif self._RE_OPT_CLOSE.search(raw) or active_opt or row.is_option_context:
                    preds.append("option_close")
                else:
                    preds.append("ordinary_sale")
                continue
            n_dates = len(self._RE_DATE.findall(raw))
            has_qty = bool(self._RE_QTY.search(raw))
            if (n_dates >= 1 and n_money >= 2) or (
                n_dates >= 1 and n_money >= 1 and (has_qty or row.has_unknown_basis_marker)
            ):
                if self._RE_EXPIR.search(raw):
                    preds.append("expiration")
                elif self._RE_OPT_CLOSE.search(raw) or active_opt or row.is_option_context:
                    preds.append("option_close")
                else:
                    preds.append("ordinary_sale")
                continue
            preds.append("other")
        return preds


def default_artifact_dir() -> Path:
    """Resolve bundled ONNX artifact directory (works in editable installs and PyInstaller bundles)."""
    base = getattr(sys, "_MEIPASS", None)
    if base is not None:
        bundled = Path(base) / "swiftfile" / "ingest" / "models_data" / "form1099b_row_classifier"
        if bundled.exists():
            return bundled
    return Path(__file__).resolve().parent / "models_data" / "form1099b_row_classifier"


class Form1099BRowClassifier:
    """Offline ONNX BiGRU classifier with SHA-256 verification and automatic deterministic fallback."""

    def __init__(
        self,
        artifact_dir: Path | None = None,
        *,
        verify_checksum: bool = True,
    ) -> None:
        self.artifact_dir = artifact_dir or default_artifact_dir()
        self.fallback = DeterministicGroupedRuleClassifier()
        self._session: Any = None
        self._np: Any = None
        self._vocab: dict[str, int] = {}
        self._idf: list[float] = []
        self._tokens: dict[str, int] = {}
        self._section_threshold = 0.65
        self.uncertain_threshold: float = 0.35
        self.used_fallback: bool = True
        self.model_version: str = "deterministic_grouped_rule@0.1.0"
        self._load(verify_checksum=verify_checksum)

    def _load(self, *, verify_checksum: bool) -> None:
        onnx_path = self.artifact_dir / "row_classifier.onnx"
        vocab_path = self.artifact_dir / "vocab.json"
        record_path = self.artifact_dir / "release_record.json"
        if not (onnx_path.is_file() and vocab_path.is_file() and record_path.is_file()):
            return

        try:
            import numpy as np
            import onnxruntime as ort  # type: ignore[import-untyped]
        except ImportError:
            return

        try:
            rec = json.loads(record_path.read_text(encoding="utf-8"))
            files_meta = rec.get("artifact", {}).get("files", {})
            if verify_checksum:
                for fname, fpath in (("row_classifier.onnx", onnx_path), ("vocab.json", vocab_path)):
                    expected_sha = files_meta.get(fname, {}).get("sha256")
                    if hashlib.sha256(fpath.read_bytes()).hexdigest() != expected_sha:
                        return

            vocab_data = json.loads(vocab_path.read_text(encoding="utf-8"))
            opts = ort.SessionOptions()
            opts.intra_op_num_threads = 2
            opts.inter_op_num_threads = 1
            self._session = ort.InferenceSession(
                str(onnx_path),
                sess_options=opts,
                providers=["CPUExecutionProvider"],
            )
            self._np = np
            self._vocab = {str(k): int(v) for k, v in vocab_data["vocab"].items()}
            self._idf = [float(x) for x in vocab_data["idf"]]
            inputs = {x.name: x.shape[-1] for x in self._session.get_inputs()}
            outputs = {x.name: x.shape[-1] for x in self._session.get_outputs()}
            expected_inputs = {"row_features": 85 + len(self._vocab)}
            expected_outputs = {"logits": len(ROW_LABELS)}
            if rec["schema_version"] == "2.0":
                if vocab_data["section_heads"] != HEADS:
                    raise ValueError("Incompatible section classes")
                self._tokens = vocab_data["section_tokens"]
                self._section_threshold = float(vocab_data["section_threshold"])
                if not 0.5 < self._section_threshold <= 1 or not self._tokens:
                    raise ValueError("Invalid section configuration")
                if sorted(self._tokens.values()) != list(range(len(self._tokens))):
                    raise ValueError("Invalid section vocabulary")
                expected_inputs["tokens"] = len(self._tokens)
                expected_outputs.update({key: len(values) for key, values in HEADS.items()})
            if (
                inputs != expected_inputs
                or outputs != expected_outputs
                or rec["io_contract"]["output"]["labels"] != list(ROW_LABELS)
            ):
                raise ValueError("Incompatible model contract")
            self.uncertain_threshold = float(
                rec.get("io_contract", {}).get("output", {}).get("uncertain_threshold", 0.35)
            )
            art_meta = rec.get("artifact", {})
            self.model_version = f"{art_meta.get('name', 'bigru_onnx')}@{art_meta.get('version', '0.1.0')}"
            self.used_fallback = False
        except Exception:
            self._session = None
            self._tokens = {}
            self.used_fallback = True

    @property
    def has_sections(self) -> bool:
        return bool(self._tokens) and not self.used_fallback

    def _build_matrix(self, rows: list[TableRowInput]) -> Any:
        np = self._np
        dense = np.asarray(_extract_dense_features(rows), dtype=np.float32)
        if self.has_sections:
            dense[:, 16] = 0  # Suppress the legacy form-type feature, as in training.
        n = len(rows)
        v = len(self._vocab)
        bow = np.zeros((n, v), dtype=np.float32)
        for i, r in enumerate(rows):
            counts = Counter(_tokenize_ngrams(r.masked_text))
            for ng, cnt in counts.items():
                idx = self._vocab.get(ng)
                if idx is not None:
                    bow[i, idx] = (1.0 + math.log(cnt)) * self._idf[idx]
            norm = float(np.linalg.norm(bow[i]))
            if norm > 1e-8:
                bow[i] /= norm
        return np.concatenate([dense, bow], axis=1).astype(np.float32)

    def predict_document(self, rows: list[TableRowInput]) -> list[str]:
        return self.predict_with_sections(rows)[0]

    def predict_with_sections(
        self, rows: list[TableRowInput]
    ) -> tuple[list[str], list[Section]]:
        """Return aligned labels and optional heading evidence, with no cross-document state."""
        if not rows:
            return [], []
        if self.used_fallback or self._session is None or self._np is None:
            return self.fallback.predict(rows), []

        np = self._np
        labels: list[str] = []
        sections: list[Section] = []
        state = SectionState()
        n = len(rows)
        start = 0
        max_block = 48
        carryover = 6

        while start < n:
            end = min(start + max_block, n)
            if end < n:
                for probe in range(end, max(start + 12, end - 12), -1):
                    if rows[probe].page_num != rows[probe - 1].page_num:
                        end = probe
                        break

            prefix_rows: list[TableRowInput] = []
            if start > 0:
                prev_tail = rows[max(0, start - carryover) : start]
                has_open = any(
                    r.batch_size is not None and (r.batch_index is None or r.batch_index < r.batch_size)
                    for r in prev_tail
                ) or rows[start].open_group_from_prev_page or rows[start].has_contd_marker
                if has_open:
                    prefix_rows = prev_tail

            combined = prefix_rows + rows[start:end]
            inputs = {"row_features": self._build_matrix(combined)[None, :, :]}
            names = ["logits"]
            if self.has_sections:
                tokens = np.zeros((1, len(combined), len(self._tokens)), dtype=np.float32)
                for i, r in enumerate(combined):
                    for word in section_words(r.masked_text):
                        if word in self._tokens:
                            tokens[0, i, self._tokens[word]] = 1
                inputs["tokens"] = tokens
                names.extend(HEADS)

            probabilities = {}
            for name, out in zip(names, self._session.run(names, inputs), strict=True):
                scores = np.exp(out[0] - out[0].max(axis=-1, keepdims=True))
                probabilities[name] = scores / scores.sum(axis=-1, keepdims=True)
            for i in range(len(prefix_rows), len(combined)):
                r = combined[i]
                p = probabilities["logits"][i]
                label = ROW_LABELS[p.argmax()] if p.max() >= self.uncertain_threshold else "uncertain"
                if self.has_sections:
                    event = {}
                    for key, choices in HEADS.items():
                        p = probabilities[key][i]
                        value = choices[p.argmax()]
                        if not p.max() >= self._section_threshold:
                            value = {
                                "boundary": "uncertain",
                                "form": "other",
                                "security": "keep",
                            }.get(key, "unknown")
                        event[key] = value
                    if label == "category_total" and event["boundary"] == "recap":
                        label = "other"
                    if label == "security_subtotal" and event["boundary"] == "end":
                        label = "category_total"
                    sections.append(state.advance(
                        r.page_num, r.row_id, r.masked_text, label, label in TRANSACTION_LABELS, event
                    ))
                labels.append(label)
            start = end

        return labels, sections
