"""Static lint, reachability, and execution completeness audit for `interview.json` v2.

Can be imported by pytest suites or executed as a CLI:
    python3 -m swiftfile.flow.audit
"""

from __future__ import annotations

import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Literal

from swiftfile.engine.runner import JurisdictionEvaluationResult
from swiftfile.model.taxpayer import TaxReturnInput
from swiftfile.taxpack.loader import TaxPackRepository, load_taxpack
from swiftfile.taxpack.models import (
    AllCondition,
    AnyCondition,
    InputCondition,
    InterviewCondition,
    LoadedTaxPack,
    NotCondition,
    ScreenerStepItem,
    TaxInputStepItem,
)

AuditSeverity = Literal["error", "warning"]

_RAW_LINE_PREFIX_RE = re.compile(
    r"^(?:\d+[a-z]?\s*\([a-z0-9]+\)|\([a-z0-9]+\)|[A-Z]\s+[A-Z][a-z]|\d+\.\s)"
)
_ALL_CAPS_RUN_RE = re.compile(r"\b[A-Z]{4,}(?:\s+[A-Z]{4,}){2,}\b")


@dataclass(frozen=True)
class AuditFinding:
    code: str
    severity: AuditSeverity
    location: str
    message: str


@dataclass(frozen=True)
class InterviewAuditReport:
    jurisdiction: str
    tax_year: int
    findings: tuple[AuditFinding, ...]

    @property
    def errors(self) -> tuple[AuditFinding, ...]:
        return tuple(f for f in self.findings if f.severity == "error")

    @property
    def warnings(self) -> tuple[AuditFinding, ...]:
        return tuple(f for f in self.findings if f.severity == "warning")


def _walk_conditions(cond: InterviewCondition | None) -> list[InterviewCondition]:
    if cond is None:
        return []
    if isinstance(cond, (AllCondition, AnyCondition)):
        out: list[InterviewCondition] = [cond]
        for child in cond.conditions:
            out.extend(_walk_conditions(child))
        return out
    if isinstance(cond, NotCondition):
        return [cond, *_walk_conditions(cond.condition)]
    return [cond]


def audit_taxpack_interview(pack: LoadedTaxPack) -> InterviewAuditReport:
    """Run Layer 1 static structural, control-alignment, reachability, and copy-quality audits."""
    findings: list[AuditFinding] = []
    iv = pack.interview
    if iv is None:
        findings.append(
            AuditFinding(
                code="missing_interview",
                severity="error",
                location=pack.pack_key,
                message="TaxPack is missing interview.json.",
            )
        )
        return InterviewAuditReport(pack.jurisdiction, pack.tax_year, tuple(findings))

    reg_by_id = pack.registry.by_id()
    aliases = pack.registry.aliases

    def _valid_options_for_input(input_id: str, screeners: dict[str, ScreenerStepItem]) -> tuple[str, ...] | None:
        if input_id in screeners:
            sc = screeners[input_id]
            return sc.options or (("no", "yes") if sc.control == "yes_no_pills" else ())
        if input_id == "filing_status":
            return (
                "single",
                "married_filing_jointly",
                "married_filing_separately",
                "head_of_household",
                "qualifying_surviving_spouse",
            )
        canon = aliases.get(input_id, input_id)
        entry = reg_by_id.get(input_id) or reg_by_id.get(canon)
        if entry is not None and entry.requirement.kind == "choice" and entry.requirement.options:
            return entry.requirement.options
        return None

    def _audit_condition(
        cond: InterviewCondition | None,
        *,
        location: str,
        available_screeners: dict[str, ScreenerStepItem],
    ) -> None:
        for node in _walk_conditions(cond):
            if not isinstance(node, InputCondition):
                continue
            if node.id.startswith("_") and node.id not in available_screeners:
                findings.append(
                    AuditFinding(
                        code="unreachable_screener_ref",
                        severity="error",
                        location=location,
                        message=f"Condition references screener {node.id!r} before it is defined.",
                    )
                )
                continue
            opts = _valid_options_for_input(node.id, available_screeners)
            if opts:
                opt_set = set(opts)
                if isinstance(node.equals, str) and node.equals not in opt_set:
                    findings.append(
                        AuditFinding(
                            code="invalid_option_value",
                            severity="error",
                            location=location,
                            message=f"Condition on {node.id!r} checks equals={node.equals!r}, not in {opts}.",
                        )
                    )
                for v in node.in_values:
                    if v not in opt_set:
                        findings.append(
                            AuditFinding(
                                code="invalid_option_value",
                                severity="error",
                                location=location,
                                message=f"Condition on {node.id!r} checks in_values item {v!r}, not in {opts}.",
                            )
                        )
                if node.contains is not None and node.contains not in opt_set:
                    findings.append(
                        AuditFinding(
                            code="invalid_option_value",
                            severity="error",
                            location=location,
                            message=f"Condition on {node.id!r} checks contains={node.contains!r}, not in {opts}.",
                        )
                    )

    def _audit_copy(question: str, *, location: str) -> None:
        if not question:
            return
        if question[0].islower():
            findings.append(
                AuditFinding(
                    code="copy_lowercase_start",
                    severity="warning",
                    location=location,
                    message=f"Curated question starts with lowercase: {question!r}",
                )
            )
        if _RAW_LINE_PREFIX_RE.search(question):
            findings.append(
                AuditFinding(
                    code="copy_raw_line_prefix",
                    severity="warning",
                    location=location,
                    message=f"Curated question contains raw IRS/state form line prefix: {question!r}",
                )
            )
        if "see instructions" in question.lower():
            findings.append(
                AuditFinding(
                    code="copy_see_instructions",
                    severity="warning",
                    location=location,
                    message=f"Curated question contains raw 'see instructions' text: {question!r}",
                )
            )
        if _ALL_CAPS_RUN_RE.search(question):
            findings.append(
                AuditFinding(
                    code="copy_all_caps",
                    severity="warning",
                    location=location,
                    message=f"Curated question contains ALL-CAPS phrase: {question!r}",
                )
            )
        if len(question) > 180:
            findings.append(
                AuditFinding(
                    code="copy_too_long",
                    severity="warning",
                    location=location,
                    message=f"Curated question is {len(question)} chars (>180): {question[:90]!r}...",
                )
            )

    def _audit_step(
        step,
        *,
        location_prefix: str,
        available_screeners: dict[str, ScreenerStepItem],
    ) -> None:
        step_loc = f"{location_prefix}.{step.id}"
        _audit_condition(step.show_when, location=step_loc, available_screeners=available_screeners)

        seen_questions: dict[str, str] = {}
        for idx, item in enumerate(step.items):
            item_loc = f"{step_loc}[{idx}]"
            _audit_condition(
                item.show_when, location=item_loc, available_screeners=available_screeners
            )

            if isinstance(item, ScreenerStepItem):
                available_screeners[item.id] = item
                item_loc = f"{step_loc}.{item.id}"
                _audit_copy(item.question, location=item_loc)
                opts = item.options or (("no", "yes") if item.control == "yes_no_pills" else ())
                if item.option_labels and opts:
                    extra_labels = sorted(set(item.option_labels) - set(opts))
                    if extra_labels:
                        findings.append(
                            AuditFinding(
                                code="unknown_option_label",
                                severity="error",
                                location=item_loc,
                                message=f"Screener option_labels has keys not in options: {extra_labels}",
                            )
                        )
                q_norm = item.question.strip().lower()
                if q_norm in seen_questions:
                    findings.append(
                        AuditFinding(
                            code="duplicate_step_question",
                            severity="error",
                            location=item_loc,
                            message=f"Duplicate question text in step {step.id!r} (same as {seen_questions[q_norm]!r}): {item.question!r}",
                        )
                    )
                seen_questions[q_norm] = item.id

            elif isinstance(item, TaxInputStepItem):
                item_loc = f"{step_loc}.{item.input_id}"
                canon = aliases.get(item.input_id, item.input_id)
                reg = reg_by_id.get(item.input_id) or reg_by_id.get(canon)
                meta = iv.fields[item.input_id]
                question = item.question_override or meta.question
                _audit_copy(question, location=item_loc)

                q_norm = question.strip().lower()
                if q_norm in seen_questions:
                    findings.append(
                        AuditFinding(
                            code="duplicate_step_question",
                            severity="error",
                            location=item_loc,
                            message=f"Duplicate question text in step {step.id!r} (same as {seen_questions[q_norm]!r}): {question!r}",
                        )
                    )
                seen_questions[q_norm] = item.input_id

                if meta.visibility != "normal":
                    findings.append(
                        AuditFinding(
                            code="curated_non_normal_visibility",
                            severity="error",
                            location=item_loc,
                            message=f"Curated input has visibility={meta.visibility!r}; expected 'normal'.",
                        )
                    )

                if reg is not None:
                    rk = reg.requirement.kind
                    rt = reg.requirement.type.value
                    ropts = reg.requirement.options
                    if rk == "choice" and meta.control not in {"yes_no_pills", "radio_pills", "select"}:
                        findings.append(
                            AuditFinding(
                                code="control_type_mismatch",
                                severity="error",
                                location=item_loc,
                                message=f"Choice input uses control={meta.control!r}.",
                            )
                        )
                    elif rt == "money" and meta.control != "money":
                        findings.append(
                            AuditFinding(
                                code="control_type_mismatch",
                                severity="error",
                                location=item_loc,
                                message=f"Money input uses control={meta.control!r}.",
                            )
                        )
                    elif rt == "whole_number" and meta.control != "whole_number":
                        findings.append(
                            AuditFinding(
                                code="control_type_mismatch",
                                severity="error",
                                location=item_loc,
                                message=f"Whole-number input uses control={meta.control!r}.",
                            )
                        )
                    elif rt == "date" and meta.control != "date":
                        findings.append(
                            AuditFinding(
                                code="control_type_mismatch",
                                severity="error",
                                location=item_loc,
                                message=f"Date input uses control={meta.control!r}.",
                            )
                        )
                    elif (rt == "boolean" or rk == "election") and meta.control not in {
                        "yes_no_pills",
                        "checkbox",
                    }:
                        findings.append(
                            AuditFinding(
                                code="control_type_mismatch",
                                severity="error",
                                location=item_loc,
                                message=f"Boolean/election input uses control={meta.control!r}.",
                            )
                        )
                    if meta.option_labels and ropts:
                        extra = sorted(set(meta.option_labels) - set(ropts))
                        if extra:
                            findings.append(
                                AuditFinding(
                                    code="unknown_option_label",
                                    severity="error",
                                    location=item_loc,
                                    message=f"option_labels keys not in registry options: {extra}",
                                )
                            )

    essential_screeners: dict[str, ScreenerStepItem] = {}
    for step in iv.essentials:
        _audit_step(step, location_prefix=f"{pack.jurisdiction}.essentials", available_screeners=essential_screeners)

    for topic in iv.topics:
        topic_loc = f"{pack.jurisdiction}.topics.{topic.id}"
        _audit_condition(
            topic.show_when, location=topic_loc, available_screeners=dict(essential_screeners)
        )
        for idx, rule in enumerate(topic.auto_suggested_when):
            _audit_condition(
                rule.when,
                location=f"{topic_loc}.auto_suggested_when[{idx}]",
                available_screeners=dict(essential_screeners),
            )
        if len(topic.keywords) < 2:
            findings.append(
                AuditFinding(
                    code="too_few_keywords",
                    severity="warning",
                    location=topic_loc,
                    message=f"Topic {topic.id!r} has fewer than 2 search keywords.",
                )
            )
        topic_screeners = dict(essential_screeners)
        for step in topic.steps:
            _audit_step(step, location_prefix=topic_loc, available_screeners=topic_screeners)

    return InterviewAuditReport(pack.jurisdiction, pack.tax_year, tuple(findings))


def exposed_input_ids_for_topic(pack: LoadedTaxPack, topic_id: str) -> set[str]:
    """Return all canonical + raw input/screener IDs reachable through a topic (or essentials)."""
    assert pack.interview is not None
    aliases = pack.registry.aliases
    topic = pack.interview.topics_by_id()[topic_id]
    exposed: set[str] = set()
    for step in (*pack.interview.essentials, *topic.steps):
        for item in step.items:
            if isinstance(item, TaxInputStepItem):
                exposed.add(item.input_id)
                exposed.add(aliases.get(item.input_id, item.input_id))
            elif isinstance(item, ScreenerStepItem):
                exposed.add(item.id)
    return exposed


def find_unexposed_fixture_inputs(
    pack: LoadedTaxPack,
    topic_id: str,
    model: TaxReturnInput,
) -> list[str]:
    """Verify a topic scenario fixture only supplies inputs reachable via that topic (or essentials)."""
    jur = pack.jurisdiction
    prefix = f"{jur}."
    exposed = exposed_input_ids_for_topic(pack, topic_id)
    unexposed: list[str] = []

    def _strip(key: str) -> str | None:
        if key.startswith(prefix):
            return key[len(prefix) :]
        return None

    for mapping in (
        model.manual_facts,
        model.manual_choices,
        model.elections,
        model.interview_answers,
    ):
        for key in mapping:
            local = _strip(key)
            if local is not None and local not in exposed:
                unexposed.append(key)
    return sorted(unexposed)


def find_missing_inputs_for_semantic(
    result: JurisdictionEvaluationResult,
    semantic_id: str,
) -> tuple[str, ...]:
    """Walk provenance traces for `semantic_id` to find unanswered inputs read by its calculation."""
    unanswered_ids = {p.id for p in result.unanswered_prompts}
    target_field: str | None = None
    traces_by_field = {}
    for form_res in result.forms.values():
        for fid, trace in form_res.traces.items():
            traces_by_field[fid] = trace
            if trace.provides == semantic_id:
                target_field = fid

    if target_field is None:
        return ()

    missing: list[str] = []
    visited: set[str] = set()
    stack = [target_field]
    while stack:
        fid = stack.pop()
        if fid in visited:
            continue
        visited.add(fid)
        trace = traces_by_field.get(fid)
        if trace is None:
            continue
        for rid in (*trace.facts_read, *trace.choices_read, *trace.elections_read):
            if rid in unanswered_ids and rid not in missing:
                missing.append(rid)
        stack.extend(trace.upstream_fields)
    return tuple(missing)


def main(argv: list[str] | None = None) -> int:
    args = argv if argv is not None else sys.argv[1:]
    if args:
        packs = [load_taxpack(Path(p), verify_hashes=True) for p in args]
    else:
        repo = TaxPackRepository()
        packs = [repo.load(jur, year) for jur, year in repo.available_packs()]

    exit_code = 0
    for pack in packs:
        report = audit_taxpack_interview(pack)
        print(
            f"{pack.pack_key}: {len(report.errors)} error(s), {len(report.warnings)} warning(s)"
        )
        for finding in report.findings:
            print(f"  [{finding.severity.upper()}] {finding.code} @ {finding.location}: {finding.message}")
        if report.errors:
            exit_code = 1
    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
