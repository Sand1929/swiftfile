"""Portal Filing Guide ("Copy-Paste Companion") for IRS Free File Fillable Forms & state portals."""

from __future__ import annotations

import html
from dataclasses import dataclass
from pathlib import Path

from swiftfile.engine.runner import JurisdictionEvaluationResult
from swiftfile.export.pdf_filler import (
    _assembly_sort_key,
    format_field_value,
    is_checkbox_selected,
)
from swiftfile.taxpack.models import FieldBinding, LoadedTaxPack, ValueType


@dataclass(frozen=True)
class PortalLineItem:
    field_id: str
    line_id: str | None
    label: str
    formatted_value: str
    mode: str


@dataclass(frozen=True)
class PortalFormGuide:
    form_id: str
    title: str
    attachment_sequence_no: str | None
    lines: tuple[PortalLineItem, ...]


@dataclass(frozen=True)
class PortalFilingGuide:
    jurisdiction: str
    tax_year: int
    portal_name: str
    filing_outcome: str | None
    forms: tuple[PortalFormGuide, ...]
    required_statements: tuple[str, ...]
    notes: tuple[str, ...]


_PORTAL_INFO: dict[str, tuple[str, tuple[str, ...]]] = {
    "federal": (
        "IRS Free File Fillable Forms",
        (
            "Enter W-2 forms in Free File Fillable Forms first; verify auto-calculated Line 1z matches SwiftFile.",
            "If printing and mailing instead of e-filing, attach Copy B of every Form W-2 and sign/date Page 2.",
        ),
    ),
    "ca": (
        "California FTB CalFile",
        (
            "Verify your California residency status and health care coverage confirmation (Line 92) match your Form 540.",
            "If mailing a paper return, attach your W-2 state copy and any required California schedules.",
        ),
    ),
}


def build_portal_filing_guide(
    taxpack: LoadedTaxPack,
    eval_result: JurisdictionEvaluationResult,
    *,
    whole_dollars: bool = True,
) -> PortalFilingGuide:
    """Build an ordered, non-blank line-by-line guide for transcribing into a filing portal."""
    portal_name, notes = _PORTAL_INFO.get(
        eval_result.jurisdiction,
        (f"{eval_result.jurisdiction.upper()} Filing Portal", ()),
    )
    active_loaded = [
        taxpack.forms[fid] for fid in eval_result.active_form_ids if fid in taxpack.forms
    ]
    active_loaded.sort(key=_assembly_sort_key)

    form_guides: list[PortalFormGuide] = []
    for loaded_form in active_loaded:
        form_res = eval_result.forms[loaded_form.form_id]
        items: list[PortalLineItem] = []
        for entry in loaded_form.field_map.fields:
            raw_val = form_res.field_values.get(entry.field_id)
            if raw_val is None:
                continue
            formatted: str | None
            if entry.binding == FieldBinding.CHOICE_OPTION:
                if not is_checkbox_selected(raw_val, entry):
                    continue
                formatted = "Checked"
            elif entry.value_type == ValueType.BOOLEAN:
                if not bool(raw_val):
                    continue
                formatted = "Checked"
            else:
                formatted = format_field_value(
                    raw_val,
                    value_type=entry.value_type,
                    component=entry.component,
                    whole_dollars=whole_dollars,
                )
            if formatted is None or formatted == "":
                continue
            items.append(
                PortalLineItem(
                    field_id=entry.field_id,
                    line_id=entry.line_id,
                    label=entry.label,
                    formatted_value=formatted,
                    mode=entry.mode.value,
                )
            )
        form_guides.append(
            PortalFormGuide(
                form_id=loaded_form.form_id,
                title=loaded_form.manifest.title,
                attachment_sequence_no=loaded_form.manifest.attachment_sequence_no,
                lines=tuple(items),
            )
        )

    return PortalFilingGuide(
        jurisdiction=eval_result.jurisdiction,
        tax_year=eval_result.tax_year,
        portal_name=portal_name,
        filing_outcome=eval_result.filing_decision.outcome if eval_result.filing_decision else None,
        forms=tuple(form_guides),
        required_statements=eval_result.required_statements,
        notes=notes,
    )


def render_portal_guide_html(guide: PortalFilingGuide) -> str:
    """Render a self-contained, zero-network offline HTML Copy-Paste Companion."""
    title = f"SwiftFile {guide.tax_year} — {guide.portal_name} Filing Guide"
    parts = [
        "<!doctype html>",
        "<html lang='en'><head><meta charset='utf-8'>",
        f"<title>{html.escape(title)}</title>",
        "<style>",
        "body{font-family:system-ui,-apple-system,sans-serif;max-width:920px;margin:2rem auto;padding:0 1rem;color:#111;line-height:1.45}",
        "h1,h2{margin-bottom:.4rem} table{width:100%;border-collapse:collapse;margin:1rem 0 2rem}",
        "th,td{border-bottom:1px solid #e2e8f0;padding:.5rem .6rem;text-align:left;vertical-align:top}",
        "th{background:#f8fafc;font-size:.85rem;text-transform:uppercase;letter-spacing:.03em}",
        ".val{font-family:ui-monospace,monospace;font-weight:600;white-space:nowrap}",
        "button{cursor:pointer;padding:.2rem .55rem;border:1px solid #cbd5e1;border-radius:4px;background:#fff}",
        ".note{background:#f8fafc;border-left:3px solid #2563eb;padding:.6rem .9rem;margin:.5rem 0}",
        "</style></head><body>",
        f"<h1>{html.escape(title)}</h1>",
        (
            f"<p><strong>Jurisdiction:</strong> {html.escape(guide.jurisdiction.upper())} | "
            f"<strong>Tax Year:</strong> {guide.tax_year} | "
            f"<strong>Filing Decision:</strong> {html.escape(guide.filing_outcome or 'unknown')}</p>"
        ),
    ]
    for note in guide.notes:
        parts.append(f"<div class='note'>{html.escape(note)}</div>")
    if guide.required_statements:
        parts.append("<h2>Required Statements / Attachments</h2><ul>")
        for stmt in guide.required_statements:
            parts.append(f"<li>{html.escape(stmt)}</li>")
        parts.append("</ul>")

    for form in guide.forms:
        seq = f" (Seq {form.attachment_sequence_no})" if form.attachment_sequence_no else ""
        parts.append(f"<h2>{html.escape(form.title)}{html.escape(seq)}</h2>")
        parts.append(
            "<table><thead><tr><th>Done</th><th>Line</th><th>Description</th>"
            "<th>Value</th><th>Copy</th></tr></thead><tbody>"
        )
        for item in form.lines:
            line_disp = html.escape(item.line_id or "—")
            label_disp = html.escape(item.label)
            val_disp = html.escape(item.formatted_value)
            parts.append(
                "<tr>"
                "<td><input type='checkbox'></td>"
                f"<td>{line_disp}</td>"
                f"<td>{label_disp}</td>"
                f"<td class='val'>{val_disp}</td>"
                f"<td><button type='button' data-val='{val_disp}' "
                "onclick=\"navigator.clipboard.writeText(this.dataset.val)\">Copy</button></td>"
                "</tr>"
            )
        parts.append("</tbody></table>")

    parts.append("</body></html>")
    return "\n".join(parts) + "\n"


def write_portal_guide_html(guide: PortalFilingGuide, output_path: Path) -> Path:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(render_portal_guide_html(guide), encoding="utf-8")
    return output_path
