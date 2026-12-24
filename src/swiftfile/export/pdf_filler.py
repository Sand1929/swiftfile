"""Deterministic AcroForm PDF filler and Filing Packet assembler using frozen widget maps."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path
from typing import Any

import pymupdf

from swiftfile.engine.money import Money
from swiftfile.engine.runner import FormEvaluationResult, JurisdictionEvaluationResult
from swiftfile.taxpack.loader import TaxPackVerificationError, sha256_file
from swiftfile.taxpack.models import (
    FieldBinding,
    FieldMapEntry,
    FormKind,
    LoadedForm,
    LoadedTaxPack,
    ValueType,
    WidgetBinding,
)


def is_checkbox_selected(raw_val: Any, meta: FieldMapEntry | None) -> bool:
    """Determine whether a PDF checkbox/radio widget should be checked.

    For `choice_option` widgets (e.g. Form 1040 Filing Status or Digital Assets Yes/No),
    rules return the selected option string (`"single"`, `"no"`), so only the widget whose
    `meta.option` matches `raw_val` is checked (preventing all sibling checkboxes from firing).
    """
    if raw_val is None:
        return False
    if meta is not None and meta.binding == FieldBinding.CHOICE_OPTION and meta.option is not None:
        if isinstance(raw_val, bool):
            return raw_val
        return str(raw_val) == meta.option
    return bool(raw_val)


@dataclass(frozen=True)
class FilledFormArtifact:
    form_id: str
    title: str
    pdf_path: Path
    populated_widgets: int
    skipped_widgets: tuple[str, ...] = ()


@dataclass(frozen=True)
class FilingPacketExport:
    jurisdiction: str
    tax_year: int
    individual_forms: tuple[FilledFormArtifact, ...]
    combined_pdf_path: Path


def format_field_value(
    value: Any,
    *,
    value_type: ValueType,
    component: str | None = None,
    whole_dollars: bool = True,
) -> str | None:
    """Format an evaluated Python/Money value for printing in an IRS/state PDF widget."""
    if value is None:
        return None
    if value_type == ValueType.MONEY:
        money = value if isinstance(value, Money) else Money(Decimal(str(value)) * Decimal(100))
        dollars = money.to_dollars_decimal()
        if whole_dollars:
            rounded = int(dollars.quantize(Decimal(1), rounding=ROUND_HALF_UP))
            return f"{rounded:,}"
        return f"{dollars:,.2f}"
    if value_type == ValueType.WHOLE_NUMBER:
        return str(int(value))
    if value_type == ValueType.RATE:
        return str(value)
    if value_type == ValueType.DATE:
        if isinstance(value, date):
            return value.strftime("%m/%d/%Y")
        return str(value)
    if value_type == ValueType.BOOLEAN:
        return "Yes" if bool(value) else "Off"
    return str(value)


def _rects_close(
    a: tuple[float, float, float, float],
    b: tuple[float, float, float, float],
    *,
    tol: float = 1.5,
) -> bool:
    return all(abs(x - y) <= tol for x, y in zip(a, b, strict=True))


def _match_widget(
    page_widgets: tuple[Any, ...], binding: WidgetBinding
) -> Any | None:
    """Match a PDF widget deterministically by (pdf_field_name, rect), falling back to index+rect."""
    if binding.pdf_field_name:
        name_matches = [w for w in page_widgets if w.field_name == binding.pdf_field_name]
        if len(name_matches) == 1:
            return name_matches[0]
        for widget in name_matches:
            rect = tuple(float(v) for v in widget.rect)
            if _rects_close((rect[0], rect[1], rect[2], rect[3]), binding.rect):
                return widget

    idx = binding.widget_index - 1
    if 0 <= idx < len(page_widgets):
        candidate = page_widgets[idx]
        rect = tuple(float(v) for v in candidate.rect)
        if _rects_close((rect[0], rect[1], rect[2], rect[3]), binding.rect):
            return candidate
    return None


def fill_form_pdf(
    loaded_form: LoadedForm,
    form_result: FormEvaluationResult,
    output_path: Path,
    *,
    flatten: bool = False,
    whole_dollars: bool = True,
) -> FilledFormArtifact:
    """Fill a single form's pinned template.pdf using its frozen widget-map.json."""
    actual_sha = sha256_file(loaded_form.template_pdf_path)
    if actual_sha != loaded_form.widget_map.template_pdf_sha256:
        raise TaxPackVerificationError(
            f"Template PDF SHA-256 mismatch for {loaded_form.form_id}: "
            f"expected {loaded_form.widget_map.template_pdf_sha256}, got {actual_sha}"
        )

    output_path.parent.mkdir(parents=True, exist_ok=True)
    fields_by_id: dict[str, FieldMapEntry] = loaded_form.fields_by_id()
    widgets_by_page: dict[int, list[tuple[str, WidgetBinding]]] = {}
    for field_id, binding in loaded_form.widget_map.widgets.items():
        if field_id in form_result.field_values:
            widgets_by_page.setdefault(binding.page, []).append((field_id, binding))

    populated_count = 0
    skipped: list[str] = []

    with pymupdf.open(loaded_form.template_pdf_path) as doc:  # type: ignore[no-untyped-call]
        for page_num, bindings in sorted(widgets_by_page.items()):
            page_idx = page_num - 1
            if not (0 <= page_idx < len(doc)):
                skipped.extend(fid for fid, _ in bindings)
                continue
            page = doc[page_idx]
            page_widgets = tuple(page.widgets() or ())
            for field_id, binding in bindings:
                if binding.read_only:
                    continue
                raw_val = form_result.field_values.get(field_id)
                if raw_val is None:
                    continue
                widget = _match_widget(page_widgets, binding)
                if widget is None:
                    skipped.append(field_id)
                    continue

                meta = fields_by_id.get(field_id)
                vtype = meta.value_type if meta else ValueType.TEXT
                is_button = binding.pdf_field_type in {"CheckBox", "RadioButton"}

                if is_button:
                    truthy = is_checkbox_selected(raw_val, meta)
                    if truthy:
                        widget.field_value = binding.on_state or True
                    else:
                        widget.field_value = binding.off_state or "Off"
                    widget.update()
                    if truthy:
                        populated_count += 1
                else:
                    text = format_field_value(
                        raw_val,
                        value_type=vtype,
                        component=meta.component if meta else None,
                        whole_dollars=whole_dollars,
                    )
                    if text is None:
                        continue
                    if binding.max_len and len(text) > binding.max_len:
                        # Strip hyphens/commas if max_len expects bare digits (e.g., 9-char SSN)
                        compact = text.replace("-", "").replace(",", "")
                        text = compact[: binding.max_len]
                    widget.field_value = text
                    widget.update()
                    populated_count += 1

        if flatten:
            doc.bake()
        doc.save(str(output_path), deflate=True)

    return FilledFormArtifact(
        form_id=loaded_form.form_id,
        title=loaded_form.manifest.title,
        pdf_path=output_path,
        populated_widgets=populated_count,
        skipped_widgets=tuple(skipped),
    )


def _assembly_sort_key(form: LoadedForm) -> tuple[int, str, str]:
    # Main return first, then schedules ordered by Attachment Sequence No., then form_id
    kind_rank = 0 if form.manifest.kind in {FormKind.RETURN, FormKind.ALTERNATE_RETURN} else 1
    seq = (form.manifest.attachment_sequence_no or "ZZZ").zfill(4)
    return (kind_rank, seq, form.form_id)


def export_filing_packet(
    taxpack: LoadedTaxPack,
    eval_result: JurisdictionEvaluationResult,
    output_dir: Path,
    *,
    flatten: bool = False,
    whole_dollars: bool = True,
) -> FilingPacketExport:
    """Export individual filled form PDFs and a combined Filing Packet PDF in assembly order."""
    out = output_dir.resolve()
    forms_out_dir = out / f"{eval_result.jurisdiction}-{eval_result.tax_year}-forms"
    forms_out_dir.mkdir(parents=True, exist_ok=True)

    active_loaded = [
        taxpack.forms[fid] for fid in eval_result.active_form_ids if fid in taxpack.forms
    ]
    active_loaded.sort(key=_assembly_sort_key)

    individual: list[FilledFormArtifact] = []
    combined_doc = pymupdf.open()  # type: ignore[no-untyped-call]
    try:
        for loaded_form in active_loaded:
            form_res = eval_result.forms[loaded_form.form_id]
            slug = loaded_form.form_id.replace(".", "_")
            pdf_path = forms_out_dir / f"{slug}.pdf"
            filled = fill_form_pdf(
                loaded_form,
                form_res,
                pdf_path,
                flatten=flatten,
                whole_dollars=whole_dollars,
            )
            individual.append(filled)

            with pymupdf.open(pdf_path) as src:  # type: ignore[no-untyped-call]
                form_pages = loaded_form.manifest.form_pages
                if form_pages:
                    for page_num in form_pages:
                        idx = page_num - 1
                        if 0 <= idx < len(src):
                            combined_doc.insert_pdf(src, from_page=idx, to_page=idx)  # type: ignore[no-untyped-call]
                else:
                    combined_doc.insert_pdf(src)  # type: ignore[no-untyped-call]

        combined_name = f"{eval_result.jurisdiction.upper()}-{eval_result.tax_year}-Return.pdf"
        combined_path = out / combined_name
        combined_doc.save(str(combined_path), deflate=True)  # type: ignore[no-untyped-call]
    finally:
        combined_doc.close()  # type: ignore[no-untyped-call]

    return FilingPacketExport(
        jurisdiction=eval_result.jurisdiction,
        tax_year=eval_result.tax_year,
        individual_forms=tuple(individual),
        combined_pdf_path=combined_path,
    )
