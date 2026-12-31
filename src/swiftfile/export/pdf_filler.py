"""Deterministic AcroForm PDF filler and Filing Packet assembler using frozen widget maps."""

from __future__ import annotations

import re
from dataclasses import dataclass
from datetime import date
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path
from typing import Any

from swiftfile.engine.money import Money
from swiftfile.engine.runner import FormEvaluationResult, JurisdictionEvaluationResult
from swiftfile.pdf_backend import (
    EditableWidget,
    collect_page_widgets,
    create_writer_from_template,
    ensure_widget_printable,
    merge_pdfs,
    save_writer,
    set_button_widget_state,
    set_text_widget_value,
    strip_dynamic_acroform_actions,
)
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

_RECT_TOLERANCE_PT = 1.5
_NON_DIGITS_RE = re.compile(r"\D+")
_NON_ALNUM_RE = re.compile(r"[^A-Za-z0-9]+")


def is_checkbox_selected(raw_val: Any, meta: FieldMapEntry | None) -> bool:
    """Determine whether a PDF checkbox/radio widget should be checked."""
    if raw_val is None:
        return False
    if meta is not None and meta.binding == FieldBinding.CHOICE_OPTION and meta.option is not None:
        if isinstance(raw_val, bool):
            return raw_val
        return str(raw_val) == meta.option
    if isinstance(raw_val, str):
        return bool(raw_val) and raw_val.lower() not in {"off", "false", "no", "0"}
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


def _round_money_cents(value: Money) -> int:
    return int(value.cents.quantize(Decimal(1), rounding=ROUND_HALF_UP))


def _coerce_date(value: Any) -> date | None:
    if isinstance(value, date):
        return value
    if isinstance(value, str):
        s = value.strip()
        if len(s) == 10 and s[4] == "-" and s[7] == "-":
            return date.fromisoformat(s)
        if len(s) == 10 and s[2] == "/" and s[5] == "/":
            return date(int(s[6:10]), int(s[0:2]), int(s[3:5]))
        if len(s) == 8 and s.isdigit():
            return date(int(s[4:8]), int(s[0:2]), int(s[2:4]))
    return None


def _digits_only(value: Any) -> str:
    return _NON_DIGITS_RE.sub("", str(value))


def format_field_value(
    value: Any,
    *,
    value_type: ValueType,
    component: str | None = None,
    whole_dollars: bool = True,
) -> str | None:
    """Format an evaluated Python/Money value for printing in Portal Guides or default widgets."""
    del component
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


def format_widget_value(
    value: Any,
    binding: WidgetBinding,
    *,
    meta: FieldMapEntry | None = None,
    whole_dollars: bool = True,
) -> str | None:
    """Format an evaluated rule value according to its physical PDF `WidgetBinding`."""
    if value is None:
        return None

    if binding.pdf_field_type in {"CheckBox", "RadioButton"}:
        opt = binding.option or (
            meta.option
            if meta is not None and meta.binding == FieldBinding.CHOICE_OPTION
            else None
        )
        if opt is not None:
            truthy = value if isinstance(value, bool) else str(value) == opt
        elif isinstance(value, str):
            truthy = bool(value) and value.lower() not in {"off", "false", "no", "0"}
        else:
            truthy = bool(value)
        if truthy:
            return binding.on_state or "Yes"
        return binding.off_state or "Off"

    fmt = binding.format

    if fmt == "whole_dollars":
        if isinstance(value, Money):
            rounded_cents = _round_money_cents(value)
            is_neg = rounded_cents < 0
            whole = abs(rounded_cents) // 100
            return f"-{whole}" if is_neg else str(whole)
        if isinstance(value, int) and not isinstance(value, bool):
            return str(value)
        if isinstance(value, Decimal):
            rounded_cents = int(
                (value * Decimal(100)).quantize(Decimal(1), rounding=ROUND_HALF_UP)
            )
            is_neg = rounded_cents < 0
            whole = abs(rounded_cents) // 100
            return f"-{whole}" if is_neg else str(whole)
        return str(value)

    if fmt == "rounded_dollars":
        if isinstance(value, Money):
            rounded_dollars = int(
                (value.cents / Decimal(100)).quantize(Decimal(1), rounding=ROUND_HALF_UP)
            )
            return str(rounded_dollars)
        if isinstance(value, int) and not isinstance(value, bool):
            return str(value)
        if isinstance(value, Decimal):
            return str(int(value.quantize(Decimal(1), rounding=ROUND_HALF_UP)))
        return str(value)

    if fmt == "cents_2digit":
        if isinstance(value, Money):
            return f"{abs(_round_money_cents(value)) % 100:02d}"
        if isinstance(value, int) and not isinstance(value, bool):
            return f"{abs(value) % 100:02d}"
        if isinstance(value, Decimal):
            rounded_cents = int(
                (value * Decimal(100)).quantize(Decimal(1), rounding=ROUND_HALF_UP)
            )
            return f"{abs(rounded_cents) % 100:02d}"
        cleaned = str(value).strip()
        if cleaned.isdigit() and len(cleaned) <= 2:
            return cleaned.zfill(2)
        return cleaned

    if fmt == "digits_only":
        return _digits_only(value)

    if fmt == "alphanumeric_only":
        return _NON_ALNUM_RE.sub("", str(value))

    if fmt == "zip_5":
        digits = _digits_only(value)
        return digits[:5] if digits else str(value).strip()[:5]

    if fmt in {"ssn_part_1", "ssn_part_2", "ssn_part_3"}:
        digits = _digits_only(value)
        if len(digits) == 9:
            if fmt == "ssn_part_1":
                return digits[0:3]
            if fmt == "ssn_part_2":
                return digits[3:5]
            return digits[5:9]
        return digits

    if fmt in {"date_mm_dd_yyyy", "date_mmddyyyy", "date_mm", "date_dd", "date_yyyy", "date_yy"}:
        parsed = _coerce_date(value)
        if parsed is not None:
            if fmt == "date_mm_dd_yyyy":
                return f"{parsed.month:02d}/{parsed.day:02d}/{parsed.year:04d}"
            if fmt == "date_mmddyyyy":
                return f"{parsed.month:02d}{parsed.day:02d}{parsed.year:04d}"
            if fmt == "date_mm":
                return f"{parsed.month:02d}"
            if fmt == "date_dd":
                return f"{parsed.day:02d}"
            if fmt == "date_yy":
                return f"{parsed.year % 100:02d}"
            return f"{parsed.year:04d}"
        digits = _digits_only(value)
        if fmt in {"date_mm", "date_dd", "date_yy"} and digits:
            return digits.zfill(2)[-2:]
        if fmt == "date_yyyy" and digits:
            return digits[-4:]
        return str(value)

    if fmt == "rate_fixed_4":
        if isinstance(value, (Decimal, float, int)) and not isinstance(value, bool):
            dec = Decimal(str(value)).quantize(Decimal("0.0001"), rounding=ROUND_HALF_UP)
            return f"{dec:.4f}"
        return str(value)

    if fmt == "rate_decimal_no_dot":
        if isinstance(value, (Decimal, float, int)) and not isinstance(value, bool):
            dec = abs(Decimal(str(value))).quantize(Decimal("0.0001"), rounding=ROUND_HALF_UP)
            return f"{dec:.4f}".replace(".", "")
        return str(value)

    if fmt == "boolean_y_blank":
        if isinstance(value, str):
            truthy = bool(value.strip()) and value.strip().lower() not in {
                "off",
                "false",
                "no",
                "n",
                "0",
            }
        else:
            truthy = bool(value)
        return "Y" if truthy else None

    if fmt == "boolean_x_blank":
        if isinstance(value, str):
            truthy = bool(value.strip()) and value.strip().lower() not in {
                "off",
                "false",
                "no",
                "n",
                "0",
            }
        else:
            truthy = bool(value)
        return "X" if truthy else None

    if fmt == "rate_decimal_after_zero":
        if isinstance(value, (Decimal, float, int)) and not isinstance(value, bool):
            scaled = abs(Decimal(str(value))) * Decimal(10)
            places = binding.max_len if (binding.max_len is not None and binding.max_len > 0) else 3
            quantum = Decimal(1).scaleb(-places)
            quantized = scaled.quantize(quantum, rounding=ROUND_HALF_UP)
            return f"{quantized:.{places}f}".split(".", 1)[1]
        return str(value)

    if fmt == "rate_decimal":
        if isinstance(value, (Decimal, float, int)) and not isinstance(value, bool):
            dec = abs(Decimal(str(value)))
            places = binding.max_len if (binding.max_len is not None and binding.max_len > 0) else 4
            if dec < Decimal(1):
                quantum = Decimal(1).scaleb(-places)
                quantized = dec.quantize(quantum, rounding=ROUND_HALF_UP)
                if quantized < Decimal(1):
                    return f"{quantized:.{places}f}".split(".", 1)[1]
                dec = quantized
            if places >= 3:
                frac_places = max(0, places - len(str(int(dec))) - 1)
                if frac_places > 0:
                    return f"{dec:.{frac_places}f}"
            return str(int(dec.quantize(Decimal(1), rounding=ROUND_HALF_UP)))[:places]
        return str(value)

    if fmt in {"percent_int", "percent_dec"}:
        if isinstance(value, int) and not isinstance(value, bool):
            if fmt == "percent_int":
                return str(value)
            digits = str(abs(value))
            if binding.max_len is not None and binding.max_len > 0:
                return digits[: binding.max_len]
            return digits.zfill(2)
        if isinstance(value, (Decimal, float)):
            pct = Decimal(str(value))
            if abs(pct) <= Decimal(1):
                pct = pct * Decimal(100)
            whole_pct = int(pct)
            if fmt == "percent_int":
                return str(whole_pct)
            frac = abs(pct - Decimal(whole_pct))
            places = binding.max_len if (binding.max_len is not None and binding.max_len > 0) else 4
            quantum = Decimal(1).scaleb(-places)
            return f"{frac.quantize(quantum, rounding=ROUND_HALF_UP):.{places}f}".split(".", 1)[1]
        return str(value)

    # Default formatting
    if isinstance(value, Money):
        if whole_dollars:
            rounded = int(value.to_dollars_decimal().quantize(Decimal(1), rounding=ROUND_HALF_UP))
            formatted = f"{rounded:,}"
            if binding.max_len and len(formatted) > binding.max_len:
                return str(rounded)
            return formatted
        rounded_cents = _round_money_cents(value)
        is_neg = rounded_cents < 0
        whole = abs(rounded_cents) // 100
        rem = abs(rounded_cents) % 100
        sign = "-" if is_neg else ""
        return f"{sign}{whole}.{rem:02d}"
    if isinstance(value, Decimal):
        rendered_dec = str(value)
        if binding.max_len is not None and len(rendered_dec) > binding.max_len:
            int_str = f"-{abs(int(value))}" if value < 0 else str(int(value))
            frac_places = binding.max_len - len(int_str) - 1
            if frac_places > 0:
                quantum = Decimal(1).scaleb(-frac_places)
                return f"{value.quantize(quantum, rounding=ROUND_HALF_UP):.{frac_places}f}"
            return str(int(value.quantize(Decimal(1), rounding=ROUND_HALF_UP)))
        return rendered_dec
    if isinstance(value, date):
        if binding.max_len == 7:
            return f"{value.month:02d}/{value.year:04d}"
        return value.strftime("%m/%d/%Y")
    if isinstance(value, bool):
        if binding.max_len == 1:
            return "Y" if value else "N"
        return "Yes" if value else "No"
    return str(value)


def _rects_close(
    a: tuple[float, float, float, float],
    b: tuple[float, float, float, float],
    *,
    tol: float = _RECT_TOLERANCE_PT,
) -> bool:
    return all(abs(x - y) <= tol for x, y in zip(a, b, strict=True))


def _match_widget(
    page_widgets: tuple[EditableWidget, ...], binding: WidgetBinding
) -> EditableWidget | None:
    """Match a PDF widget deterministically by (pdf_field_name, rect), falling back to index+rect."""
    if binding.pdf_field_name:
        name_matches = [w for w in page_widgets if w.field_name == binding.pdf_field_name]
        if len(name_matches) == 1:
            return name_matches[0]
        for widget in name_matches:
            if _rects_close(widget.rect, binding.rect):
                return widget

    idx = binding.widget_index - 1
    if 0 <= idx < len(page_widgets):
        candidate = page_widgets[idx]
        if _rects_close(candidate.rect, binding.rect):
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
    """Fill a single form's pinned normalized template.pdf using its frozen widget-map.json."""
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
        if field_id in form_result.field_values or (
            binding.source_field_id is not None
            and binding.source_field_id in form_result.field_values
        ):
            widgets_by_page.setdefault(binding.page, []).append((field_id, binding))

    populated_count = 0
    skipped: list[str] = []

    writer = create_writer_from_template(loaded_form.template_pdf_path)
    for page_num, bindings in sorted(widgets_by_page.items()):
        page_idx = page_num - 1
        if not (0 <= page_idx < len(writer.pages)):
            skipped.extend(fid for fid, _ in bindings)
            continue
        page = writer.pages[page_idx]
        page_widgets = collect_page_widgets(page)
        for field_id, binding in bindings:
            if binding.read_only:
                continue
            if (
                binding.source_field_id is not None
                and binding.source_field_id in form_result.field_values
            ):
                raw_val = form_result.field_values[binding.source_field_id]
            else:
                raw_val = form_result.field_values.get(field_id)
            if raw_val is None:
                continue

            widget = _match_widget(page_widgets, binding)
            if widget is None:
                skipped.append(field_id)
                continue

            meta = fields_by_id.get(field_id)
            rendered = format_widget_value(
                raw_val,
                binding,
                meta=meta,
                whole_dollars=whole_dollars,
            )
            if rendered is None:
                continue

            if binding.pdf_field_type in {"CheckBox", "RadioButton"}:
                off_state = binding.off_state or "Off"
                set_button_widget_state(widget.annot, rendered, off_state)
                ensure_widget_printable(widget.annot)
                if rendered not in {"Off", off_state}:
                    populated_count += 1
            else:
                written = rendered
                if binding.max_len and len(written) > binding.max_len:
                    if binding.format == "default" and isinstance(raw_val, str):
                        written = written[: binding.max_len]
                    else:
                        compact = written.replace("-", "").replace(",", "")
                        written = compact[: binding.max_len]
                if (
                    binding.pdf_field_type == "Text"
                    and (widget.field_flags & (1 << 24))
                    and binding.max_len is not None
                    and len(written) < binding.max_len
                ):
                    if widget.align_q == 2:
                        written = written.rjust(binding.max_len)
                    elif widget.align_q == 1:
                        written = written.center(binding.max_len)
                set_text_widget_value(writer, widget, written)
                ensure_widget_printable(widget.annot)
                populated_count += 1

    strip_dynamic_acroform_actions(writer)
    save_writer(writer, output_path, flatten=flatten)

    return FilledFormArtifact(
        form_id=loaded_form.form_id,
        title=loaded_form.manifest.title,
        pdf_path=output_path,
        populated_widgets=populated_count,
        skipped_widgets=tuple(skipped),
    )


def _assembly_sort_key(form: LoadedForm) -> tuple[int, str, str]:
    kind_rank = 0 if form.manifest.kind in {FormKind.RETURN, FormKind.ALTERNATE_RETURN} else 1
    seq = (form.manifest.attachment_sequence_no or "ZZZ").zfill(4)
    return (kind_rank, seq, form.form_id)


def export_filing_packet(
    taxpack: LoadedTaxPack,
    eval_result: JurisdictionEvaluationResult,
    output_dir: Path,
    *,
    flatten: bool = True,
    whole_dollars: bool = True,
) -> FilingPacketExport:
    """Export individual filled form PDFs and a combined (flattened by default) Filing Packet PDF."""
    out = output_dir.resolve()
    forms_out_dir = out / f"{eval_result.jurisdiction}-{eval_result.tax_year}-forms"
    forms_out_dir.mkdir(parents=True, exist_ok=True)

    active_loaded = [
        taxpack.forms[fid] for fid in eval_result.active_form_ids if fid in taxpack.forms
    ]
    active_loaded.sort(key=_assembly_sort_key)

    individual: list[FilledFormArtifact] = []
    merge_sources: list[tuple[Path, tuple[int, ...] | None]] = []
    for loaded_form in active_loaded:
        form_res = eval_result.forms[loaded_form.form_id]
        slug = loaded_form.form_id.replace(".", "_")
        pdf_path = forms_out_dir / f"{slug}.pdf"
        filled = fill_form_pdf(
            loaded_form,
            form_res,
            pdf_path,
            flatten=False,
            whole_dollars=whole_dollars,
        )
        individual.append(filled)
        merge_sources.append((pdf_path, loaded_form.manifest.form_pages or None))

    combined_name = f"{eval_result.jurisdiction.upper()}-{eval_result.tax_year}-Return.pdf"
    combined_path = out / combined_name
    merge_pdfs(merge_sources, combined_path, flatten=flatten)

    return FilingPacketExport(
        jurisdiction=eval_result.jurisdiction,
        tax_year=eval_result.tax_year,
        individual_forms=tuple(individual),
        combined_pdf_path=combined_path,
    )
