"""Newline-delimited JSON-RPC 2.0 stdin/stdout sidecar server for Tauri."""

from __future__ import annotations

import base64
import json
import sys
import tempfile
from dataclasses import asdict
from datetime import date
from decimal import Decimal
from pathlib import Path
from typing import Any, TextIO

from swiftfile.comparison import comparison_lines, read_filed_amounts
from swiftfile.engine.money import Money
from swiftfile.engine.runner import JurisdictionEvaluationResult
from swiftfile.export import (
    build_portal_filing_guide,
    export_filing_packet,
    fill_form_pdf,
    format_field_value,
    is_checkbox_selected,
    write_portal_guide_html,
)
from swiftfile.flow.interview import enrich_prompts, jurisdiction_has_refund
from swiftfile.ingest import parse_document_file
from swiftfile.ingest.pdf_layout import preview_page
from swiftfile.model.taxpayer import TaxReturnInput
from swiftfile.pipeline import ReturnEvaluationResult, evaluate_return
from swiftfile.storage import open_encrypted_return, read_return_metadata, save_encrypted_return
from swiftfile.taxpack import FieldBinding, LoadedTaxPack, TaxPackRepository, ValueType


def _serialize_value(val: Any) -> Any:
    if isinstance(val, Money):
        return {"cents": val.to_int_cents(), "dollars": str(val.to_dollars_decimal())}
    if isinstance(val, Decimal):
        return str(val)
    if isinstance(val, date):
        return val.isoformat()
    return val


def _serialize_jurisdiction_summary(
    res: JurisdictionEvaluationResult,
    model: TaxReturnInput | None = None,
    taxpack: LoadedTaxPack | None = None,
) -> dict[str, Any]:
    if model is not None:
        enriched = enrich_prompts(model, res, taxpack=taxpack)
        serialized_prompts = [
            {
                "id": p.id,
                "kind": p.kind,
                "value_type": p.value_type,
                "label": p.label,
                "question": p.question,
                "description": p.description,
                "help_text": p.help_text,
                "where_to_find": p.where_to_find,
                "tier": p.tier,
                "topic_id": p.topic_id,
                "topic_title": p.topic_title,
                "control": p.control,
                "options": list(p.options),
                "option_labels": p.option_labels,
                "form_ids": list(p.form_ids),
                "line_id": p.line_id,
            }
            for p in enriched
        ]
    else:
        serialized_prompts = [
            {
                "id": p.id,
                "kind": p.kind,
                "value_type": p.value_type,
                "label": p.label,
                "question": p.label,
                "description": p.description,
                "help_text": p.description,
                "where_to_find": None,
                "tier": "rare",
                "topic_id": "rare",
                "topic_title": "Less Common Situations",
                "control": "text",
                "options": list(p.options),
                "option_labels": {},
                "form_ids": list(p.form_ids),
                "line_id": p.line_id,
            }
            for p in res.unanswered_prompts
        ]

    return {
        "jurisdiction": res.jurisdiction,
        "tax_year": res.tax_year,
        "pack_version": res.pack_version,
        "active_return_form_id": res.active_return_form_id,
        "has_refund": jurisdiction_has_refund(res),
        "filing_decision": (
            {"outcome": res.filing_decision.outcome, "reason": res.filing_decision.reason}
            if res.filing_decision
            else None
        ),
        "active_form_ids": list(res.active_form_ids),
        "forms_meta": [
            {
                "form_id": fid,
                "title": res.forms[fid].title,
                "kind": res.forms[fid].kind.value,
                "populated_count": len(res.forms[fid].field_values),
            }
            for fid in res.active_form_ids
            if fid in res.forms
        ],
        "schedules_meta": [
            {
                "form_id": s.form_id,
                "title": s.title,
                "outcome": s.outcome,
                "active": s.active,
                "reason": s.reason,
            }
            for s in res.available_schedules
        ],
        "semantic_values": {k: _serialize_value(v) for k, v in res.semantic_values.items()},
        "unanswered_prompts": serialized_prompts,
        "required_statements": list(res.required_statements),
    }


class SwiftFileRpcServer:
    """In-memory session handler exposing JSON-RPC 2.0 methods over stdin/stdout."""

    def __init__(self, repository: TaxPackRepository | None = None) -> None:
        self.repository = repository or TaxPackRepository()
        self.current_input: TaxReturnInput | None = None
        self.current_eval: ReturnEvaluationResult | None = None

    def handle_request(self, request: dict[str, Any]) -> dict[str, Any]:
        req_id = request.get("id")
        method = request.get("method")
        params = request.get("params") or {}
        try:
            result = self._dispatch(str(method), params)
            return {"jsonrpc": "2.0", "id": req_id, "result": result}
        except KeyError as exc:
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "error": {"code": -32601, "message": str(exc)},
            }
        except Exception as exc:  # noqa: BLE001
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "error": {"code": -32000, "message": f"{type(exc).__name__}: {exc}"},
            }

    def _dispatch(self, method: str, params: dict[str, Any]) -> Any:
        if method == "system.info":
            return {
                "taxpack_root": str(self.repository.root_dir),
                "available_packs": [
                    {"jurisdiction": j, "tax_year": y}
                    for j, y in self.repository.available_packs()
                ],
            }

        if method == "return.metadata":
            meta = read_return_metadata(Path(str(params["path"])))
            return {
                "tax_year": meta.tax_year,
                "updated_at": meta.updated_at,
                "schema_version": meta.schema_version,
            }

        if method == "return.open":
            env = open_encrypted_return(Path(str(params["path"])), str(params["passphrase"]))
            self.current_input = env.return_input
            self.current_eval = evaluate_return(env.return_input, self.repository)
            return {
                "meta": {
                    "tax_year": env.meta.tax_year,
                    "updated_at": env.meta.updated_at,
                    "schema_version": env.meta.schema_version,
                },
                "return_input": env.return_input.model_dump(mode="json"),
                "evaluation": self._summary_payload(self.current_eval),
            }

        if method == "return.save":
            raw_input = params.get("return_input")
            model = (
                TaxReturnInput.model_validate(raw_input)
                if raw_input is not None
                else self.current_input
            )
            if model is None:
                raise RuntimeError("No return input available to save")
            self.current_input = model
            self.current_eval = evaluate_return(model, self.repository)
            pack_versions = {
                jur: pack.manifest.pack_version for jur, pack in self.current_eval.packs.items()
            }
            carryover = self._build_carryover(self.current_eval)
            meta = save_encrypted_return(
                Path(str(params["path"])),
                model,
                str(params["passphrase"]),
                taxpack_versions=pack_versions,
                carryover=carryover,
            )
            return {
                "tax_year": meta.tax_year,
                "updated_at": meta.updated_at,
                "schema_version": meta.schema_version,
            }

        if method == "return.evaluate":
            model = TaxReturnInput.model_validate(params["return_input"])
            self.current_input = model
            self.current_eval = evaluate_return(model, self.repository)
            return self._summary_payload(self.current_eval)

        if method == "ingest.preview_page":
            return preview_page(Path(str(params["path"])), int(params["page"]))

        if method == "ingest.parse_file":
            filer_id = str(params.get("filer_id") or "filer_1")
            ingest_res = parse_document_file(Path(str(params["path"])), filer_id=filer_id)
            return {
                "source_path": ingest_res.source_path,
                "file_kind": ingest_res.file_kind,
                "is_scanned_pdf": ingest_res.is_scanned_pdf,
                "warnings": list(ingest_res.warnings),
                "candidates": [
                    {
                        "doc_type": c.doc_type,
                        "payload": c.payload,
                        "extracted_fields": list(c.extracted_fields),
                        "warnings": list(c.warnings),
                        "review": {key: asdict(value) for key, value in c.review.items()},
                        "tax_year": c.tax_year,
                    }
                    for c in ingest_res.candidates
                ],
            }

        if method == "eval.summary":
            if self.current_eval is None:
                raise RuntimeError("No return has been evaluated yet")
            return self._summary_payload(self.current_eval)

        if method in {"eval.comparison_lines", "ingest.filed_return"}:
            if self.current_eval is None:
                raise RuntimeError("No return has been evaluated yet")
            jur = str(params["jurisdiction"]).lower()
            res = self._get_jurisdiction(jur)
            form_id = res.active_return_form_id
            if params["form_id"] != form_id or params["tax_year"] != res.tax_year:
                raise ValueError("The active return has changed. Refresh the comparison.")
            form = self.current_eval.packs[jur].forms[form_id]
            if method == "ingest.filed_return":
                return read_filed_amounts(form, Path(params["path"]), res.tax_year)
            return comparison_lines(form, res.forms[form_id])

        if method == "eval.get_form":
            if self.current_eval is None:
                raise RuntimeError("No return has been evaluated yet")
            jur = str(params["jurisdiction"]).lower()
            form_id = str(params["form_id"])
            res = self._get_jurisdiction(jur)
            pack = self.current_eval.packs[jur]
            loaded_form = pack.forms[form_id]
            form_res = res.forms[form_id]
            lines: list[dict[str, Any]] = []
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
                    )
                lines.append(
                    {
                        "field_id": entry.field_id,
                        "line_id": entry.line_id,
                        "label": entry.label,
                        "value_type": entry.value_type.value,
                        "mode": entry.mode.value,
                        "value": _serialize_value(raw_val),
                        "formatted_value": formatted,
                    }
                )
            return {
                "form_id": form_res.form_id,
                "title": form_res.title,
                "kind": form_res.kind.value,
                "field_values": {k: _serialize_value(v) for k, v in form_res.field_values.items()},
                "lines": lines,
            }

        if method == "eval.explain_field":
            if self.current_eval is None:
                raise RuntimeError("No return has been evaluated yet")
            jur = str(params["jurisdiction"]).lower()
            field_id = str(params["field_id"])
            res = self._get_jurisdiction(jur)
            trace = res.explain_field(field_id)
            if trace is None:
                return None
            return {
                "field_id": trace.field_id,
                "form_id": trace.form_id,
                "line_id": trace.line_id,
                "label": trace.label,
                "value_type": trace.value_type,
                "mode": trace.mode,
                "provides": trace.provides,
                "populated": trace.populated,
                "value": _serialize_value(trace.value),
                "upstream_fields": list(trace.upstream_fields),
                "upstream_semantics": list(trace.upstream_semantics),
                "facts_read": list(trace.facts_read),
                "source_contributions": [
                    {
                        "doc_type": c.doc_type,
                        "doc_id": c.doc_id,
                        "label": c.label,
                        "amount_cents": c.amount_cents,
                    }
                    for c in trace.source_contributions
                ],
                "table_lookups": [
                    {
                        "table_id": t.table_id,
                        "keys": [_serialize_value(k) for k in t.keys],
                        "column": t.column,
                        "result": _serialize_value(t.result),
                    }
                    for t in trace.table_lookups
                ],
                "evidence": [
                    {"kind": e.kind, "source_id": e.source_id, "quote": e.quote}
                    for e in trace.evidence
                ],
            }

        if method == "export.preview_pdf":
            if self.current_eval is None:
                raise RuntimeError("No return has been evaluated yet")
            jur = str(params["jurisdiction"]).lower()
            form_id = str(params["form_id"])
            res = self._get_jurisdiction(jur)
            pack = self.current_eval.packs[jur]
            loaded_form = pack.forms[form_id]
            form_res = res.forms[form_id]
            with tempfile.TemporaryDirectory(prefix="swiftfile-preview-") as tmp:
                out_pdf = Path(tmp) / "preview.pdf"
                fill_form_pdf(loaded_form, form_res, out_pdf, flatten=True)
                pdf_b64 = base64.b64encode(out_pdf.read_bytes()).decode("ascii")
            return {"form_id": form_id, "pdf_base64": pdf_b64}

        if method == "export.portal_guide":
            if self.current_eval is None:
                raise RuntimeError("No return has been evaluated yet")
            jur = str(params["jurisdiction"]).lower()
            res = self._get_jurisdiction(jur)
            pack = self.current_eval.packs[jur]
            guide = build_portal_filing_guide(pack, res)
            return {
                "jurisdiction": guide.jurisdiction,
                "tax_year": guide.tax_year,
                "portal_name": guide.portal_name,
                "filing_outcome": guide.filing_outcome,
                "notes": list(guide.notes),
                "required_statements": list(guide.required_statements),
                "forms": [
                    {
                        "form_id": f.form_id,
                        "title": f.title,
                        "attachment_sequence_no": f.attachment_sequence_no,
                        "lines": [
                            {
                                "field_id": item.field_id,
                                "line_id": item.line_id,
                                "label": item.label,
                                "formatted_value": item.formatted_value,
                                "mode": item.mode,
                            }
                            for item in f.lines
                        ],
                    }
                    for f in guide.forms
                ],
            }

        if method == "export.filing_packet":
            if self.current_eval is None:
                raise RuntimeError("No return has been evaluated yet")
            if self.current_eval.has_blocking_errors:
                raise ValueError("Resolve the pre-filing errors before exporting the filing packet.")
            output_dir = Path(str(params["output_dir"]))
            flatten = bool(params.get("flatten", False))
            exports: dict[str, Any] = {}
            for jur, res in [
                ("federal", self.current_eval.federal),
                *self.current_eval.states.items(),
            ]:
                pack = self.current_eval.packs[jur]
                packet = export_filing_packet(pack, res, output_dir, flatten=flatten)
                guide = build_portal_filing_guide(pack, res)
                guide_path = write_portal_guide_html(
                    guide, output_dir / f"{jur.upper()}-{res.tax_year}-Portal-Guide.html"
                )
                exports[jur] = {
                    "combined_pdf_path": str(packet.combined_pdf_path),
                    "portal_guide_html_path": str(guide_path),
                    "forms": [
                        {
                            "form_id": f.form_id,
                            "title": f.title,
                            "pdf_path": str(f.pdf_path),
                            "populated_widgets": f.populated_widgets,
                        }
                        for f in packet.individual_forms
                    ],
                }
            return exports

        raise KeyError(f"Unknown RPC method: {method}")

    def _build_carryover(self, ev: ReturnEvaluationResult) -> dict[str, Any]:
        fed_agi = ev.federal.get_semantic("adjusted_gross_income")
        return {
            "tax_year": ev.tax_year,
            "federal_agi_cents": fed_agi.to_int_cents() if isinstance(fed_agi, Money) else None,
        }

    def _get_jurisdiction(self, jurisdiction: str) -> JurisdictionEvaluationResult:
        assert self.current_eval is not None
        if jurisdiction == "federal":
            return self.current_eval.federal
        if jurisdiction in self.current_eval.states:
            return self.current_eval.states[jurisdiction]
        raise KeyError(f"Jurisdiction not evaluated: {jurisdiction}")

    def _summary_payload(self, ev: ReturnEvaluationResult) -> dict[str, Any]:
        return {
            "tax_year": ev.tax_year,
            "has_blocking_errors": ev.has_blocking_errors,
            "federal": _serialize_jurisdiction_summary(
                ev.federal, self.current_input, ev.packs.get("federal")
            ),
            "states": {
                k: _serialize_jurisdiction_summary(v, self.current_input, ev.packs.get(k))
                for k, v in ev.states.items()
            },
            "diagnostics": [
                {
                    "code": d.code,
                    "severity": d.severity.value,
                    "jurisdiction": d.jurisdiction,
                    "message": d.message,
                    "form_id": d.form_id,
                    "field_id": d.field_id,
                }
                for d in ev.diagnostics
            ],
        }

    def serve_forever(
        self,
        stdin: TextIO = sys.stdin,
        stdout: TextIO = sys.stdout,
    ) -> None:
        for line in stdin:
            stripped = line.strip()
            if not stripped:
                continue
            try:
                req = json.loads(stripped)
            except ValueError as exc:
                resp = {
                    "jsonrpc": "2.0",
                    "id": None,
                    "error": {"code": -32700, "message": f"Parse error: {exc}"},
                }
            else:
                resp = self.handle_request(req)
            stdout.write(json.dumps(resp, ensure_ascii=False) + "\n")
            stdout.flush()


def main() -> None:
    # The desktop client always sends UTF-8, including on Windows with legacy code pages.
    if sys.platform == "win32":
        sys.stdin.reconfigure(encoding="utf-8")
        sys.stdout.reconfigure(encoding="utf-8")
    SwiftFileRpcServer().serve_forever()


if __name__ == "__main__":
    main()
