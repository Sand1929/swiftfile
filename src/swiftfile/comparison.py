"""Read-only comparison of printed return amounts, independent of taxpayer inputs."""

from __future__ import annotations

import re
from collections.abc import Iterator
from itertools import pairwise
from pathlib import Path
from typing import Any

import pymupdf

from swiftfile.engine.runner import FormEvaluationResult
from swiftfile.export.pdf_filler import format_widget_value
from swiftfile.taxpack import FieldMapEntry, LoadedForm, ValueType, WidgetBinding


def _amount_fields(form: LoadedForm) -> Iterator[tuple[FieldMapEntry, str | None]]:
    """Keep distinct columns on the same line, pairing adjacent dollar and cent boxes."""
    widgets = form.widget_map.widgets
    for page in form.field_map.pages:
        cents = [
            f
            for f in page.fields
            if f.field_id in widgets and widgets[f.field_id].format == "cents_2digit"
        ]
        for field in page.fields:
            box = widgets.get(field.field_id)
            if not box or box.read_only or box.format == "cents_2digit":
                continue
            if field.value_type != ValueType.MONEY and box.format not in (
                "whole_dollars",
                "rounded_dollars",
            ):
                continue
            partner = None
            if box.format == "whole_dollars":
                for candidate in cents:
                    rect = widgets[candidate.field_id].rect
                    if (
                        field.line_id == candidate.line_id
                        and 0 <= rect[0] - box.rect[2] < 15
                        and abs(rect[1] - box.rect[1]) < 3
                    ):
                        partner = candidate.field_id
                        break
            yield field, partner


def _combine(dollars: str | None, cents: str | None) -> str | None:
    if cents is None:
        return dollars
    if not re.fullmatch(r"[0-9]{1,2}", cents) or (dollars and "." in dollars):
        return None
    return f"{dollars or '0'}.{cents.zfill(2)}"


def comparison_lines(
    form: LoadedForm, result: FormEvaluationResult
) -> list[dict[str, str | int | None]]:
    """Use the same rounding, component formatting and source fields as the PDF exporter."""

    def printed(key: str | None) -> str | None:
        if key is None:
            return None
        box = form.widget_map.widgets[key]
        values = result.field_values
        value = values.get(box.source_field_id or key, values.get(key))
        return format_widget_value(value, box)

    lines: list[dict[str, str | int | None]] = []
    for field, cents_id in _amount_fields(form):
        component = field.component
        label = field.label
        if component and component != "dollars":
            label += f" ({component.replace('_', ' ')})"
        lines.append(
            {
                "field_id": field.field_id,
                "line_id": field.line_id,
                "page": form.widget_map.widgets[field.field_id].page,
                "label": label,
                "amount": _combine(printed(field.field_id), printed(cents_id)),
            }
        )
    return lines


# Printed text at fixed positions identifies the form, year and page even in a
# multi-form packet. Ignore preprinted numbers (line numbers, .00, etc.) when
# looking for added amounts in a flattened copy.
_Word = tuple[int, int, str]


def _key(word: tuple[Any, ...]) -> _Word:
    return round(word[0]), round(word[1]), word[4]


def _read_box(box: WidgetBinding, words: list[tuple[Any, ...]]) -> str | None:
    left, top, right, bottom = box.rect
    matches = [
        w for w in words if left <= (w[0] + w[2]) / 2 < right and top <= (w[1] + w[3]) / 2 < bottom
    ]
    if not matches:
        return None
    if len(matches) > 1:
        # Comb fields print one character in each evenly spaced cell.
        if not box.max_len or any(len(w[4]) != 1 for w in matches):
            return None
        matches.sort(key=lambda w: w[0])
        pitch = (right - left) / box.max_len
        if any(abs(b[0] - a[0] - pitch) > 2 for a, b in pairwise(matches)):
            return None
    text = "".join(w[4] for w in matches).strip().replace("−", "-")
    if text.startswith("(") and text.endswith(")"):
        text = "-" + text[1:-1].strip()
    # Some tax software (e.g. TurboTax/Intuit) prints whole dollars with a trailing period ("1,234.").
    if not re.fullmatch(r"-?\$?(?:[0-9]+|[0-9]{1,3}(?:,[0-9]{3})+)(?:\.[0-9]{0,2})?", text):
        return None
    return text.replace("$", "").rstrip(".")


def read_filed_amounts(form: LoadedForm, path: Path, year: int) -> dict[str, str]:
    """Read only amounts from a single matching official return. Never retain the PDF."""
    fields = list(_amount_fields(form))
    widgets = form.widget_map.widgets
    pages = {widgets[f.field_id].page for f, _ in fields}
    with pymupdf.open(form.template_pdf_path) as template:  # type: ignore[no-untyped-call]
        layouts = {n: {_key(w) for w in template[n - 1].get_text("words")} for n in pages}
    years = {n: {w for w in layout if str(year) in w[2]} for n, layout in layouts.items()}
    found: dict[int, list[tuple[Any, ...]]] = {}
    with pymupdf.open(path) as doc:  # type: ignore[no-untyped-call]
        if not doc.is_pdf or doc.needs_pass:
            raise ValueError("Choose an unlocked PDF or enter the amounts manually.")
        for page in doc:
            words = page.get_text("words")
            keys = {_key(w) for w in words}
            for n, layout in layouts.items():
                if len(layout) < 30 or not years[n].issubset(keys):
                    continue
                if len(layout & keys) < 0.98 * len(layout):
                    continue
                if n in found:
                    raise ValueError("Multiple copies found. Choose a PDF with just one return.")
                found[n] = [w for w in words if _key(w) not in layout]
    if found.keys() != pages or not any(years.values()):
        raise ValueError(
            f"Could not match the {year} {form.manifest.title} layout. "
            "Check the form and year, or enter the amounts manually."
        )
    amounts: dict[str, str] = {}
    for field, cents_id in fields:
        box = widgets[field.field_id]
        additions = found[box.page]
        dollars = _read_box(box, additions)
        cents = _read_box(widgets[cents_id], additions) if cents_id else None
        if dollars is not None and (amount := _combine(dollars, cents)) is not None:
            amounts[field.field_id] = amount
    if not amounts:
        raise ValueError("No readable amounts found. Enter the amounts manually.")
    return amounts
