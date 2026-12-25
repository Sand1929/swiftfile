"""Prefer named widgets, then geometry, then explicitly labelled inline values."""

from __future__ import annotations

import re
from typing import Any

from swiftfile.ingest.models import FieldSource, ParsedDocumentCandidate
from swiftfile.ingest.pdf_layout import Word, source
from swiftfile.ingest.w2 import AMOUNTS, CHECKS, MONEY, Copy, cents, parse_scalar, reconcile
from swiftfile.ingest.w2_layout import grids

_LABELS = {
    1: r"Wages,?\s*tips,?\s*other comp(?:ensation)?\.?",
    2: "Federal income tax withheld",
    3: "Social security wages",
    4: "Social security tax withheld",
    5: "Medicare wages and tips",
    6: "Medicare tax withheld",
    10: "Dependent care benefits",
}


def _inline(page: Any, text: str) -> Copy:
    copy = Copy(page.number + 1)

    def locate(raw: str) -> FieldSource:
        hits = page.search_for(raw)
        return source(page, tuple(hits[0]) if len(hits) == 1 else None)

    def add(key: str, raw: str, line: str) -> None:
        value = parse_scalar(key, raw)
        if key in copy.values and copy.values[key] != value:
            copy.conflicts.add(key)
        else:
            copy.record(key, value, locate(line))

    lines = [line.strip() for line in text.splitlines() if line.strip()]
    for i, line in enumerate(lines):
        if re.search(r"\bW-2\b|Wage and Tax Statement", line, re.IGNORECASE) and (
            year := re.search(r"\b20\d\d\b", line)
        ):
            add("tax_year", year[0], line)
        if ein := re.fullmatch(
            r"(?:b\s+)?(?:Employer identification number(?: \(EIN\))?|EIN|Box b)"
            r"\s*:?\s*(\d{2}-?\d{7})",
            line,
            re.IGNORECASE,
        ):
            add("employer_ein", ein[1], line)
        if name := re.fullmatch(
            r"(?:c\s+)?(?:Employer[’']s name(?:, address, and ZIP code)?|Box c)\s*:?\s*(.*)",
            line,
            re.IGNORECASE,
        ):
            raw = name[1] or (lines[i + 1] if i + 1 < len(lines) else "")
            if raw and not re.match(r"(?:Box\s+)?\d+\s+", raw, re.IGNORECASE):
                add("employer_name", raw, raw)
        for number, label in _LABELS.items():
            if amount := re.fullmatch(
                rf"(?:{number}\s+{label}|Box\s*{number}\b(?:\s+{label})?)\s*:?\s+({MONEY})",
                line,
                re.IGNORECASE,
            ):
                add(AMOUNTS[number], amount[1], line)
        if item := re.fullmatch(
            rf"(?:Box\s*)?12[a-d]?\s*:?\s+([a-z]{{1,2}})\s+({MONEY})", line, re.IGNORECASE
        ):
            copy.values.setdefault("box12_items", []).append(
                {"code": item[1].upper(), "amount": cents(item[2])}
            )
            copy.sources["box12_items"] = locate(line)
        if other := re.fullmatch(rf"(?:Box\s*)?14\s*:?\s+(.+?)[: ]+({MONEY})", line, re.IGNORECASE):
            copy.values.setdefault("box14_items", []).append(
                {"label": other[1], "amount": cents(other[2])}
            )
            copy.sources["box14_items"] = locate(line)
        if state := re.fullmatch(
            rf"15\s+State\s+([A-Z]{{2}})\s+16\s+State wages\s+({MONEY})\s+"
            rf"17\s+State income tax\s+({MONEY})",
            line,
            re.IGNORECASE,
        ):
            copy.values.setdefault("state_rows", []).append(
                {
                    "state": state[1].upper(),
                    "box16_state_wages": cents(state[2]),
                    "box17_state_income_tax": cents(state[3]),
                }
            )
            copy.sources["state_rows"] = locate(line)
    return copy


def _widgets(page: Any, copy: Copy) -> None:
    names = {
        key.replace("_", ""): key
        for key in ("employer_name", "employer_ein", "tax_year", *AMOUNTS.values(), *CHECKS)
    }
    names.update({f"box{n}": key for n, key in AMOUNTS.items()})
    names.update({"ein": "employer_ein", "boxb": "employer_ein", "boxc": "employer_name"})
    for widget in page.widgets():
        name = re.sub("[^a-z0-9]", "", widget.field_name.lower()).removeprefix("w2")
        key = names.get(name)
        if not key:
            continue
        raw = str(widget.field_value or "").strip()
        value: str | int | None
        if key in CHECKS:
            value = raw.lower() not in ("", "off", "false", "0")
        else:
            value = parse_scalar(key, raw)
        if value is not None:
            if key in copy.values and value != copy.values[key]:
                copy.conflicts.add(key)
            copy.record(key, value, source(page, tuple(widget.rect)))


def parse_w2(doc: Any, texts: list[str], filer_id: str) -> tuple[ParsedDocumentCandidate, ...]:
    copies = []
    for i, text in enumerate(texts):
        page = doc[i]
        words = [Word(*word[:5]) for word in page.get_text("words")]
        forms = grids(page, words)
        if not forms:
            draft = _inline(page, text)
            _widgets(page, draft)
            if any(k in draft.values for k in AMOUNTS.values()) and (
                "employer_ein" in draft.values
                or re.search(r"W-2|Wage and Tax Statement", text, re.IGNORECASE)
            ):
                forms.append(draft)
        elif len(forms) == 1:
            _widgets(page, forms[0])
        copies.extend(forms)
    return reconcile(copies, filer_id)
