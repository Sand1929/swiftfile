"""Sandboxed, demand-driven TaxPack DSL runtime with provenance tracing."""

from __future__ import annotations

from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass, field
from decimal import Decimal
from typing import Any

from swiftfile.engine.money import (
    Money,
    dsl_boolean,
    dsl_cents,
    dsl_date,
    dsl_digit,
    dsl_dollars,
    dsl_round_cents,
    dsl_round_dollars,
    dsl_round_down_dollars,
    dsl_round_rate,
    dsl_round_up_dollars,
    dsl_text,
    dsl_truncate_cents,
    dsl_whole_number,
)
from swiftfile.engine.sandbox import exec_sandboxed_module
from swiftfile.engine.tables import evaluate_lookup_table
from swiftfile.taxpack.models import (
    FieldMapEntry,
    FormKind,
    LoadedForm,
    LoadedTaxPack,
    LookupTable,
    forms_compatible,
)
from swiftfile.trace.models import (
    EvidenceCitation,
    FieldTraceNode,
    SourceContribution,
    TableLookupTrace,
    TraceRecorder,
    UnansweredPrompt,
)


@dataclass(frozen=True)
class _ValueResult:
    populated: bool
    value: Any = None
    evidence: tuple[EvidenceCitation, ...] = ()


@dataclass(frozen=True)
class DecisionResult:
    form_id: str
    kind: str  # "filing" | "schedule"
    outcome: str
    reason: str = ""
    evidence: tuple[EvidenceCitation, ...] = ()


@dataclass(frozen=True)
class _CompiledRule:
    form_id: str
    target: str
    value_type: str
    mode: str
    provides: str | None
    fn: Callable[[Any], Any]


@dataclass(frozen=True)
class _CompiledDecision:
    form_id: str
    target: str
    kind: str
    fn: Callable[[Any], Any]


@dataclass(frozen=True)
class _CompiledRowRule:
    form_id: str
    collection: str
    function_name: str
    fn: Callable[[Any], Any]


@dataclass(frozen=True)
class FormEvaluationResult:
    form_id: str
    title: str
    kind: FormKind
    decision: DecisionResult | None
    field_values: dict[str, Any]
    traces: dict[str, FieldTraceNode]
    semantic_values: dict[str, Any]


@dataclass(frozen=True)
class ScheduleOptionSummary:
    form_id: str
    title: str
    outcome: str  # "required" | "optional" | "not_applicable"
    active: bool
    reason: str = ""


@dataclass(frozen=True)
class JurisdictionEvaluationResult:
    jurisdiction: str
    tax_year: int
    pack_version: str
    active_return_form_id: str
    filing_decision: DecisionResult | None
    schedule_decisions: dict[str, DecisionResult]
    available_schedules: tuple[ScheduleOptionSummary, ...]
    active_form_ids: tuple[str, ...]
    forms: dict[str, FormEvaluationResult]
    semantic_values: dict[str, Any]
    unanswered_prompts: tuple[UnansweredPrompt, ...]
    required_statements: tuple[str, ...]
    cycles_detected: tuple[tuple[str, ...], ...] = ()

    def get_semantic(self, semantic_id: str) -> Any:
        return self.semantic_values.get(semantic_id)

    def get_field(self, field_id: str) -> Any:
        for form_res in self.forms.values():
            if field_id in form_res.field_values:
                return form_res.field_values[field_id]
        return None

    def explain_field(self, field_id: str) -> FieldTraceNode | None:
        for form_res in self.forms.values():
            if field_id in form_res.traces:
                return form_res.traces[field_id]
        return None


def _normalize_evidence(raw: Any) -> tuple[EvidenceCitation, ...]:
    if raw is None:
        return ()
    if isinstance(raw, EvidenceCitation):
        return (raw,)
    if isinstance(raw, (list, tuple)):
        return tuple(item for item in raw if isinstance(item, EvidenceCitation))
    return ()


def _blank_default(value_type: str, blank: str | None) -> Any:
    if blank != "zero":
        return None
    if value_type == "money":
        return dsl_dollars(0)
    if value_type == "whole_number":
        return 0
    if value_type == "rate":
        return Decimal(0)
    return None


@dataclass
class _PromptSpec:
    id: str
    kind: str
    value_type: str
    label: str
    description: str | None = None
    options: tuple[str, ...] = ()
    form_ids: set[str] = field(default_factory=set)


class TaxPackEvaluator:
    """Compiles a verified LoadedTaxPack once and evaluates taxpayer inputs deterministically."""

    def __init__(self, taxpack: LoadedTaxPack) -> None:
        self.taxpack = taxpack
        self.tables_by_id: dict[str, LookupTable] = taxpack.all_tables()
        self.rules_by_target: dict[str, _CompiledRule] = {}
        self.rules_by_form: dict[str, list[_CompiledRule]] = {}
        self.providers_by_semantic: dict[str, list[_CompiledRule]] = {}
        self.decisions_by_form: dict[str, _CompiledDecision] = {}
        self.row_rules_by_collection: dict[str, list[_CompiledRowRule]] = {}
        self.field_meta_by_id: dict[str, FieldMapEntry] = {}

        for form_id, form in sorted(taxpack.forms.items()):
            self.rules_by_form[form_id] = []
            for entry in form.field_map.fields:
                self.field_meta_by_id[entry.field_id] = entry
            self._compile_form(form)

    def _compile_form(self, form: LoadedForm) -> None:
        env = self._build_compile_env(form.form_id)
        exec_sandboxed_module(
            form.rules_source,
            filename=str(form.rules_path),
            env=env,
        )
        if form.decision_source is not None and form.decision_path is not None:
            exec_sandboxed_module(
                form.decision_source,
                filename=str(form.decision_path),
                env=env,
            )

    def _build_compile_env(self, form_id: str) -> dict[str, Any]:
        evaluator = self

        def _field_rule(
            *,
            target: str,
            type: str,
            mode: str,
            provides: str | None = None,
            **_: Any,
        ) -> Callable[[Callable[[Any], Any]], Callable[[Any], Any]]:
            def decorator(fn: Callable[[Any], Any]) -> Callable[[Any], Any]:
                compiled = _CompiledRule(
                    form_id=form_id,
                    target=target,
                    value_type=type,
                    mode=mode,
                    provides=provides,
                    fn=fn,
                )
                evaluator.rules_by_target[target] = compiled
                evaluator.rules_by_form.setdefault(form_id, []).append(compiled)
                if provides:
                    evaluator.providers_by_semantic.setdefault(provides, []).append(compiled)
                return fn

            return decorator

        def _decision_rule(
            *, target: str, kind: str, **_: Any
        ) -> Callable[[Callable[[Any], Any]], Callable[[Any], Any]]:
            def decorator(fn: Callable[[Any], Any]) -> Callable[[Any], Any]:
                evaluator.decisions_by_form[form_id] = _CompiledDecision(
                    form_id=form_id,
                    target=target,
                    kind=kind,
                    fn=fn,
                )
                return fn

            return decorator

        def _row_rule(
            *, collection: str = "", **_: Any
        ) -> Callable[[Callable[[Any], Any]], Callable[[Any], Any]]:
            def decorator(fn: Callable[[Any], Any]) -> Callable[[Any], Any]:
                if collection:
                    evaluator.row_rules_by_collection.setdefault(collection, []).append(
                        _CompiledRowRule(
                            form_id=form_id,
                            collection=collection,
                            function_name=fn.__name__,
                            fn=fn,
                        )
                    )
                return fn

            return decorator

        def _noop_decorator(**_: Any) -> Callable[[Callable[[Any], Any]], Callable[[Any], Any]]:
            return lambda fn: fn

        def _value(val: Any, evidence: Any = None) -> _ValueResult:
            return _ValueResult(
                populated=val is not None,
                value=val,
                evidence=_normalize_evidence(evidence),
            )

        def _no_value(evidence: Any = None) -> _ValueResult:
            return _ValueResult(
                populated=False,
                value=None,
                evidence=_normalize_evidence(evidence),
            )

        def _outcome(status: str, *, reason: str = "", evidence: Any = None) -> DecisionResult:
            return DecisionResult(
                form_id=form_id,
                kind="",
                outcome=status,
                reason=reason,
                evidence=_normalize_evidence(evidence),
            )

        def _embedded(quote: str) -> EvidenceCitation:
            return EvidenceCitation(kind="embedded", quote=str(quote))

        def _instruction(section_id: str, quote: str) -> EvidenceCitation:
            return EvidenceCitation(kind="instruction", source_id=str(section_id), quote=str(quote))

        def _table_evidence(table_id: str, quote: str) -> EvidenceCitation:
            return EvidenceCitation(kind="table", source_id=str(table_id), quote=str(quote))

        def _field(ctx: _EvaluationContext, field_id: str, type: str, blank: str | None = None, **_: Any) -> Any:
            return ctx.read_field(field_id, type, blank=blank)

        def _semantic_value(
            ctx: _EvaluationContext, semantic_id: str, type: str, blank: str | None = None, **_: Any
        ) -> Any:
            return ctx.read_semantic(semantic_id, type, blank=blank)

        def _fact(
            ctx: _EvaluationContext,
            fact_id: str,
            type: str,
            label: str = "",
            description: str | None = None,
            **_: Any,
        ) -> Any:
            return ctx.read_fact(fact_id, type, label=label, description=description)

        def _choice(
            ctx: _EvaluationContext,
            fact_id: str,
            options: Any = None,
            label: str = "",
            description: str | None = None,
            **_: Any,
        ) -> Any:
            return ctx.read_choice(fact_id, options=options, label=label, description=description)

        def _election(
            ctx: _EvaluationContext,
            fact_id: str,
            label: str = "",
            description: str | None = None,
            **_: Any,
        ) -> bool:
            return ctx.read_election(fact_id, label=label, description=description)

        def _lookup(
            ctx: _EvaluationContext,
            table_id: str,
            keys: Sequence[Any],
            type: str,
            column: str | None = None,
        ) -> Any:
            return ctx.read_lookup(table_id, keys, type, column=column)

        def _require(ctx: _EvaluationContext, statement_id: Any = None, **_: Any) -> None:
            ctx.record_requirement(str(statement_id))

        def _supporting(*_args: Any, **_kwargs: Any) -> None:
            return None

        def _emit_row(ctx: _EvaluationContext, row: Mapping[str, Any], **_: Any) -> None:
            ctx.emit_row(dict(row))

        def _semantic_rows(ctx: _EvaluationContext, semantic_id: str, **_: Any) -> list[dict[str, Any]]:
            return ctx.read_semantic_rows(semantic_id)

        def _semantic_row_count(ctx: _EvaluationContext, semantic_id: str, **_: Any) -> int:
            return len(ctx.read_semantic_rows(semantic_id))

        def _semantic_row_value(
            ctx: _EvaluationContext, semantic_id: str, column: str = "", type: str = "money", **_: Any
        ) -> list[Any]:
            return [row.get(column) for row in ctx.read_semantic_rows(semantic_id)]

        def _semantic_row_sum(
            ctx: _EvaluationContext, semantic_id: str, column: str = "", type: str = "money", **_: Any
        ) -> Any:
            vals = [
                row.get(column)
                for row in ctx.read_semantic_rows(semantic_id)
                if row.get(column) is not None
            ]
            if type == "money":
                total = dsl_dollars(0)
                for v in vals:
                    total = total + (v if isinstance(v, Money) else dsl_dollars(v))
                return total
            return sum(vals)

        return {
            "field_rule": _field_rule,
            "decision_rule": _decision_rule,
            "row_rule": _row_rule,
            "form_rule": _noop_decorator,
            "validation_rule": _noop_decorator,
            "value": _value,
            "no_value": _no_value,
            "outcome": _outcome,
            "field": _field,
            "semantic_value": _semantic_value,
            "fact": _fact,
            "record": _fact,
            "choice": _choice,
            "election": _election,
            "lookup": _lookup,
            "require": _require,
            "supporting": _supporting,
            "emit_row": _emit_row,
            "rows": lambda *_args, **_kwargs: [],
            "semantic_rows": _semantic_rows,
            "semantic_row_count": _semantic_row_count,
            "semantic_row_value": _semantic_row_value,
            "semantic_row_sum": _semantic_row_sum,
            "dollars": dsl_dollars,
            "cents": dsl_cents,
            "round_dollars": dsl_round_dollars,
            "round_up_dollars": dsl_round_up_dollars,
            "round_down_dollars": dsl_round_down_dollars,
            "round_cents": dsl_round_cents,
            "truncate_cents": dsl_truncate_cents,
            "round_rate": dsl_round_rate,
            "whole_number": dsl_whole_number,
            "boolean": dsl_boolean,
            "text": dsl_text,
            "date": dsl_date,
            "digit": dsl_digit,
            "embedded": _embedded,
            "instruction": _instruction,
            "table_evidence": _table_evidence,
            "Money": Money,
            "Decimal": Decimal,
        }

    def _probe_return_decisions(
        self,
        candidates: Sequence[LoadedForm],
        *,
        norm_facts: Mapping[str, Any],
        norm_choices: Mapping[str, Any],
        norm_elections: Mapping[str, bool],
    ) -> list[str]:
        """Evaluate each candidate return form's `filing-requirements.py` and return active IDs."""
        active_outcomes = frozenset(
            {"must_file", "required", "should_file", "should_file_for_refund"}
        )
        aliases = self.taxpack.registry.aliases
        matched: list[str] = []
        for form in candidates:
            dec = self.decisions_by_form.get(form.form_id)
            if dec is None:
                continue
            compat_ids = frozenset(
                fid
                for fid, other in self.taxpack.forms.items()
                if forms_compatible(other.manifest, form.manifest)
            )
            probe_ctx = _EvaluationContext(
                evaluator=self,
                compatible_form_ids=compat_ids,
                aliases=aliases,
                facts=norm_facts,
                choices=norm_choices,
                elections=norm_elections,
                row_inputs={},
                semantics_override={},
                contributions={},
                check_cycles=False,
            )
            res = probe_ctx.eval_decision(dec, record_prompts=False)
            if res.outcome in active_outcomes:
                matched.append(form.form_id)
        return matched

    def select_return_form(
        self,
        *,
        preferred_return_form_id: str | None = None,
        facts: Mapping[str, Any] | None = None,
        choices: Mapping[str, Any] | None = None,
        elections: Mapping[str, bool] | None = None,
    ) -> str:
        """Select the primary return form ID generically via each TaxPack's `filing-requirements.py`."""
        facts_map = facts or {}
        choices_map = choices or {}
        elections_map = elections or {}
        if preferred_return_form_id is not None:
            if preferred_return_form_id not in self.taxpack.forms:
                raise KeyError(
                    f"Preferred return form {preferred_return_form_id!r} not in "
                    f"{self.taxpack.pack_key}"
                )
            return preferred_return_form_id

        # Explicit user selection of California 540 2EZ
        if (
            choices_map.get("california_filing_form") == "form_540_2ez"
            and "ca.form5402ez" in self.taxpack.forms
        ):
            return "ca.form5402ez"

        return_forms = sorted(
            (
                form
                for form in self.taxpack.forms.values()
                if form.manifest.kind == FormKind.RETURN
            ),
            key=lambda f: f.form_id,
        )
        alt_forms = sorted(
            (
                form
                for form in self.taxpack.forms.values()
                if form.manifest.kind == FormKind.ALTERNATE_RETURN
            ),
            key=lambda f: f.form_id,
        )

        # Exclude amended return forms unless explicitly requested via preferred_return_form_id
        primary_candidates = [
            f
            for f in return_forms
            if not f.manifest.amends and not f.form_id.lower().endswith("x")
        ] or return_forms

        if len(primary_candidates) > 1:
            aliases = self.taxpack.registry.aliases
            norm_facts = {aliases.get(k, k): v for k, v in facts_map.items()}
            norm_choices = {aliases.get(k, k): v for k, v in choices_map.items()}
            norm_elections = {aliases.get(k, k): bool(v) for k, v in elections_map.items()}

            matched = self._probe_return_decisions(
                primary_candidates,
                norm_facts=norm_facts,
                norm_choices=norm_choices,
                norm_elections=norm_elections,
            )
            if matched:
                return min(matched)

            # Below filing threshold (e.g. low-income part-year/nonresident filing for refund):
            # probe with high income so each form's residency/eligibility rules select the right form.
            probe_money = Money(500_000_00)
            boosted_facts = {
                k: (probe_money if isinstance(v, Money) else v) for k, v in norm_facts.items()
            }
            matched_probe = self._probe_return_decisions(
                primary_candidates,
                norm_facts=boosted_facts,
                norm_choices=norm_choices,
                norm_elections=norm_elections,
            )
            if matched_probe:
                return min(matched_probe)

        if primary_candidates:
            return primary_candidates[0].form_id
        if alt_forms:
            return alt_forms[0].form_id
        return min(self.taxpack.forms)

    def evaluate(
        self,
        *,
        facts: Mapping[str, Any] | None = None,
        choices: Mapping[str, Any] | None = None,
        elections: Mapping[str, bool] | None = None,
        row_inputs: Mapping[str, Sequence[Mapping[str, Any]]] | None = None,
        semantics_override: Mapping[str, Any] | None = None,
        contributions: Mapping[str, Sequence[SourceContribution]] | None = None,
        handled_input_ids: Sequence[str] | set[str] | frozenset[str] = (),
        preferred_return_form_id: str | None = None,
        extra_active_schedules: Sequence[str] = (),
        check_cycles: bool = True,
    ) -> JurisdictionEvaluationResult:
        """Evaluate filing decision, active schedules, and all active form fields with provenance."""
        facts_in = facts or {}
        choices_in = choices or {}
        elections_in = elections or {}
        rows_in = row_inputs or {}
        semantics_in = semantics_override or {}
        contribs_in = contributions or {}

        active_return_id = self.select_return_form(
            preferred_return_form_id=preferred_return_form_id,
            facts=facts_in,
            choices=choices_in,
            elections=elections_in,
        )
        active_return = self.taxpack.forms[active_return_id]

        compatible_form_ids = frozenset(
            fid
            for fid, form in self.taxpack.forms.items()
            if forms_compatible(form.manifest, active_return.manifest)
        )

        # Normalize aliases if caller passed any retired alias key
        aliases = self.taxpack.registry.aliases
        norm_facts = {aliases.get(k, k): v for k, v in facts_in.items()}
        norm_choices = {aliases.get(k, k): v for k, v in choices_in.items()}
        norm_elections = {aliases.get(k, k): bool(v) for k, v in elections_in.items()}

        ctx = _EvaluationContext(
            evaluator=self,
            compatible_form_ids=compatible_form_ids,
            aliases=aliases,
            facts=norm_facts,
            choices=norm_choices,
            elections=norm_elections,
            row_inputs={k: [dict(r) for r in v] for k, v in rows_in.items()},
            semantics_override=dict(semantics_in),
            contributions={aliases.get(k, k): tuple(v) for k, v in contribs_in.items()},
            check_cycles=check_cycles,
        )

        # 1. Evaluate schedule applicability decisions for all compatible schedules
        #    Run up to 2 passes so chained schedules (e.g., Form 8889 -> Schedule 2)
        #    activate automatically when an upstream schedule becomes active.
        schedule_decisions: dict[str, DecisionResult] = {}
        active_set: set[str] = {active_return_id}
        for extra in extra_active_schedules:
            if extra in compatible_form_ids:
                active_set.add(extra)

        compatible_schedules = sorted(
            fid
            for fid in compatible_form_ids
            if self.taxpack.forms[fid].manifest.kind == FormKind.SCHEDULE
        )
        for _pass in range(2):
            before = len(active_set)
            for sched_id in compatible_schedules:
                dec = self.decisions_by_form.get(sched_id)
                if dec is None:
                    continue
                res = ctx.eval_decision(dec, record_prompts=False)
                schedule_decisions[sched_id] = res
                if res.outcome == "required":
                    active_set.add(sched_id)
            if len(active_set) == before:
                break

        # 2. Order active forms per package dependency_order & isolate inactive schedules
        #    BEFORE evaluating filing_decision so filing-requirements.py cannot walk into
        #    inactive schedules (e.g. Schedule 2) and leak their prompts.
        order_index = {
            fid: idx for idx, fid in enumerate(self.taxpack.package.dependency_order)
        }
        ordered_active = tuple(
            sorted(active_set, key=lambda fid: (order_index.get(fid, 10**6), fid))
        )
        ctx.active_form_ids = frozenset(ordered_active)
        ctx.skip_inactive_schedules = True

        # 3. Evaluate filing decision for the active return form (without recording prompts;
        #    Phase 4 records all prompts read by active form fields).
        filing_decision: DecisionResult | None = None
        return_dec = self.decisions_by_form.get(active_return_id)
        if return_dec is not None:
            filing_decision = ctx.eval_decision(return_dec, record_prompts=False)

        # 4. Evaluate all fields on every active form (recording prompts & full provenance)
        ctx.record_unprovided = True
        forms_out: dict[str, FormEvaluationResult] = {}
        package_semantics: dict[str, Any] = {}

        for form_id in ordered_active:
            form = self.taxpack.forms[form_id]
            form_field_values: dict[str, Any] = {}
            form_traces: dict[str, FieldTraceNode] = {}
            form_semantics: dict[str, Any] = {}

            for rule in self.rules_by_form.get(form_id, ()):
                val = ctx.eval_rule(rule)
                if val is not None:
                    form_field_values[rule.target] = val
                    if rule.provides:
                        form_semantics[rule.provides] = val
                        package_semantics[rule.provides] = val
                trace = ctx.traces.get(rule.target)
                if trace is not None:
                    form_traces[rule.target] = trace

            decision = filing_decision if form_id == active_return_id else schedule_decisions.get(form_id)
            forms_out[form_id] = FormEvaluationResult(
                form_id=form_id,
                title=form.manifest.title,
                kind=form.manifest.kind,
                decision=decision,
                field_values=form_field_values,
                traces=form_traces,
                semantic_values=form_semantics,
            )

        # 5. Build unanswered prompts enriched with registry.json metadata
        #    (excluding optional inputs already owned by curated UI screens)
        handled_set = frozenset(aliases.get(k, k) for k in handled_input_ids)
        registry_by_id = self.taxpack.registry.by_id()
        prompts: list[UnansweredPrompt] = []
        for prompt_id in sorted(ctx.unprovided_prompts):
            if prompt_id in handled_set:
                continue
            spec = ctx.unprovided_prompts[prompt_id]
            reg_entry = registry_by_id.get(prompt_id)
            prompts.append(
                UnansweredPrompt(
                    id=prompt_id,
                    kind=spec.kind,
                    value_type=spec.value_type,
                    label=spec.label or (reg_entry.label if reg_entry else prompt_id),
                    description=spec.description or (reg_entry.description if reg_entry else None),
                    options=spec.options or (reg_entry.requirement.options if reg_entry else ()),
                    form_ids=tuple(sorted(spec.form_ids)),
                    line_id=reg_entry.line_id if reg_entry else None,
                )
            )

        available_schedules = tuple(
            ScheduleOptionSummary(
                form_id=sched_id,
                title=self.taxpack.forms[sched_id].manifest.title,
                outcome=(
                    schedule_decisions[sched_id].outcome
                    if sched_id in schedule_decisions
                    else "not_applicable"
                ),
                active=sched_id in active_set,
                reason=(
                    schedule_decisions[sched_id].reason
                    if sched_id in schedule_decisions
                    else ""
                ),
            )
            for sched_id in compatible_schedules
        )

        return JurisdictionEvaluationResult(
            jurisdiction=self.taxpack.jurisdiction,
            tax_year=self.taxpack.tax_year,
            pack_version=self.taxpack.manifest.pack_version,
            active_return_form_id=active_return_id,
            filing_decision=filing_decision,
            schedule_decisions=schedule_decisions,
            available_schedules=available_schedules,
            active_form_ids=ordered_active,
            forms=forms_out,
            semantic_values=package_semantics,
            unanswered_prompts=tuple(prompts),
            required_statements=tuple(dict.fromkeys(ctx.requirements_triggered)),
            cycles_detected=tuple(ctx.cycles_detected),
        )


class _EvaluationContext:
    """Mutable per-evaluation state holding memoized values, stacks, and trace recorders."""

    def __init__(
        self,
        *,
        evaluator: TaxPackEvaluator,
        compatible_form_ids: frozenset[str],
        aliases: Mapping[str, str],
        facts: dict[str, Any],
        choices: dict[str, Any],
        elections: dict[str, bool],
        row_inputs: dict[str, list[dict[str, Any]]],
        semantics_override: dict[str, Any],
        contributions: dict[str, tuple[SourceContribution, ...]],
        check_cycles: bool,
    ) -> None:
        self.evaluator = evaluator
        self.compatible_form_ids = compatible_form_ids
        self.aliases = dict(aliases)
        self.active_form_ids: frozenset[str] = compatible_form_ids
        self.facts = facts
        self.choices = choices
        self.elections = elections
        self.row_inputs = row_inputs
        self.semantics_override = semantics_override
        self.contributions = contributions
        self.check_cycles = check_cycles

        self.field_values: dict[str, Any] = {}
        self.traces: dict[str, FieldTraceNode] = {}
        self.evaluating: set[str] = set()
        self.rule_stack: list[str] = []
        self.recorder_stack: list[TraceRecorder] = []
        self.form_stack: list[str] = []
        self.cycles_detected: list[tuple[str, ...]] = []
        self.requirements_triggered: list[str] = []
        self.unprovided_prompts: dict[str, _PromptSpec] = {}
        self.record_unprovided: bool = False
        self.skip_inactive_schedules: bool = False
        self._emit_sink: list[dict[str, Any]] | None = None
        self._evaluated_collections: dict[str, list[dict[str, Any]]] = {}

    def _current_recorder(self) -> TraceRecorder | None:
        return self.recorder_stack[-1] if self.recorder_stack else None

    def _current_form_id(self) -> str:
        return self.form_stack[-1] if self.form_stack else ""

    def _record_prompt(
        self,
        prompt_id: str,
        *,
        kind: str,
        value_type: str,
        label: str,
        description: str | None = None,
        options: tuple[str, ...] = (),
    ) -> None:
        if not self.record_unprovided:
            return
        form_id = self._current_form_id()
        spec = self.unprovided_prompts.get(prompt_id)
        if spec is None:
            spec = _PromptSpec(
                id=prompt_id,
                kind=kind,
                value_type=value_type,
                label=label,
                description=description,
                options=options,
            )
            self.unprovided_prompts[prompt_id] = spec
        else:
            if not spec.label and label:
                spec.label = label
            if not spec.description and description:
                spec.description = description
            if not spec.options and options:
                spec.options = options
        if form_id:
            spec.form_ids.add(form_id)

    def eval_decision(
        self, decision: _CompiledDecision, *, record_prompts: bool
    ) -> DecisionResult:
        prev = self.record_unprovided
        self.record_unprovided = record_prompts
        self.form_stack.append(decision.form_id)
        try:
            raw = decision.fn(self)
        finally:
            self.form_stack.pop()
            self.record_unprovided = prev
        if isinstance(raw, DecisionResult):
            return DecisionResult(
                form_id=decision.form_id,
                kind=decision.kind,
                outcome=raw.outcome,
                reason=raw.reason,
                evidence=raw.evidence,
            )
        return DecisionResult(
            form_id=decision.form_id,
            kind=decision.kind,
            outcome="not_applicable",
            reason="Decision rule returned no outcome.",
        )

    def eval_rule(self, rule: _CompiledRule) -> Any:
        if rule.target in self.field_values:
            return self.field_values[rule.target]
        qname = f"{rule.form_id}.{rule.fn.__name__}"
        if rule.target in self.evaluating:
            start = self.rule_stack.index(qname) if qname in self.rule_stack else 0
            chain = tuple(self.rule_stack[start:] + [qname])
            if chain not in self.cycles_detected:
                self.cycles_detected.append(chain)
            if self.check_cycles:
                raise RuntimeError(f"Circular rule dependency detected: {' -> '.join(chain)}")
            return None

        recorder = TraceRecorder()
        self.evaluating.add(rule.target)
        self.rule_stack.append(qname)
        self.recorder_stack.append(recorder)
        self.form_stack.append(rule.form_id)
        try:
            res = rule.fn(self)
            if isinstance(res, _ValueResult):
                populated = res.populated
                val = res.value if populated else None
                evidence = res.evidence
            else:
                populated = res is not None
                val = res
                evidence = ()
        finally:
            self.form_stack.pop()
            self.recorder_stack.pop()
            self.rule_stack.pop()
            self.evaluating.discard(rule.target)

        self.field_values[rule.target] = val
        meta = self.evaluator.field_meta_by_id.get(rule.target)
        contribs: list[SourceContribution] = []
        for fid in dict.fromkeys(recorder.facts_read):
            contribs.extend(self.contributions.get(fid, ()))

        self.traces[rule.target] = FieldTraceNode(
            field_id=rule.target,
            form_id=rule.form_id,
            line_id=meta.line_id if meta else None,
            label=meta.label if meta else None,
            value_type=rule.value_type,
            mode=rule.mode,
            provides=rule.provides,
            populated=populated,
            value=val,
            upstream_fields=tuple(dict.fromkeys(recorder.upstream_fields)),
            upstream_semantics=tuple(dict.fromkeys(recorder.upstream_semantics)),
            facts_read=tuple(dict.fromkeys(recorder.facts_read)),
            choices_read=tuple(dict.fromkeys(recorder.choices_read)),
            elections_read=tuple(dict.fromkeys(recorder.elections_read)),
            source_contributions=tuple(contribs),
            table_lookups=tuple(recorder.table_lookups),
            evidence=evidence,
            requirements=tuple(dict.fromkeys(recorder.requirements)),
        )
        return val

    def read_field(self, field_id: str, value_type: str, *, blank: str | None = None) -> Any:
        rec = self._current_recorder()
        if rec is not None:
            rec.upstream_fields.append(field_id)
        rule = self.evaluator.rules_by_target.get(field_id)
        val = self.eval_rule(rule) if rule is not None else None
        if val is None:
            return _blank_default(value_type, blank)
        return val

    def read_semantic(
        self, semantic_id: str, value_type: str, *, blank: str | None = None
    ) -> Any:
        rec = self._current_recorder()
        if rec is not None:
            rec.upstream_semantics.append(semantic_id)

        if semantic_id in self.semantics_override:
            val = self.semantics_override[semantic_id]
            if val is None:
                return _blank_default(value_type, blank)
            if value_type == "money" and not isinstance(val, Money):
                return dsl_dollars(val)
            return val

        providers = [
            rule
            for rule in self.evaluator.providers_by_semantic.get(semantic_id, ())
            if rule.form_id in self.compatible_form_ids
        ]
        if self.skip_inactive_schedules:
            providers = [rule for rule in providers if rule.form_id in self.active_form_ids]
        else:
            # Prefer providers on currently active forms
            providers.sort(key=lambda r: (0 if r.form_id in self.active_form_ids else 1, r.form_id))

        for provider in providers:
            prev_record = self.record_unprovided
            if provider.form_id not in self.active_form_ids:
                self.record_unprovided = False
            try:
                val = self.eval_rule(provider)
            finally:
                self.record_unprovided = prev_record
            if val is not None:
                if rec is not None:
                    rec.upstream_fields.append(provider.target)
                return val

        return _blank_default(value_type, blank)

    def read_fact(
        self,
        fact_id: str,
        value_type: str,
        *,
        label: str = "",
        description: str | None = None,
    ) -> Any:
        canonical_id = self.aliases.get(fact_id, fact_id)
        rec = self._current_recorder()
        if rec is not None:
            rec.facts_read.append(canonical_id)

        val = self.facts.get(fact_id)
        if val is None and canonical_id != fact_id:
            val = self.facts.get(canonical_id)
        if val is None:
            self._record_prompt(
                canonical_id,
                kind="fact",
                value_type=value_type,
                label=label,
                description=description,
            )
            return None

        if value_type == "money" and not isinstance(val, Money):
            return dsl_dollars(val)
        return val

    def read_choice(
        self,
        fact_id: str,
        *,
        options: Any = None,
        label: str = "",
        description: str | None = None,
    ) -> Any:
        canonical_id = self.aliases.get(fact_id, fact_id)
        rec = self._current_recorder()
        if rec is not None:
            rec.choices_read.append(canonical_id)

        val = self.choices.get(fact_id)
        if val is None and canonical_id != fact_id:
            val = self.choices.get(canonical_id)
        if val is None:
            opts: tuple[str, ...] = ()
            if isinstance(options, Mapping) or (
                isinstance(options, Sequence) and not isinstance(options, str)
            ):
                opts = tuple(str(k) for k in options)
            self._record_prompt(
                canonical_id,
                kind="choice",
                value_type="choice",
                label=label,
                description=description,
                options=opts,
            )
            return None
        return val

    def read_election(
        self,
        fact_id: str,
        *,
        label: str = "",
        description: str | None = None,
    ) -> bool:
        canonical_id = self.aliases.get(fact_id, fact_id)
        rec = self._current_recorder()
        if rec is not None:
            rec.elections_read.append(canonical_id)
        if fact_id not in self.elections and canonical_id not in self.elections:
            self._record_prompt(
                canonical_id,
                kind="election",
                value_type="boolean",
                label=label,
                description=description,
            )
            return False
        if fact_id in self.elections:
            return bool(self.elections[fact_id])
        return bool(self.elections[canonical_id])

    def read_lookup(
        self,
        table_id: str,
        keys: Sequence[Any],
        value_type: str,
        *,
        column: str | None = None,
    ) -> Any:
        table = self.evaluator.tables_by_id.get(table_id)
        if table is None:
            return None
        result = evaluate_lookup_table(table, keys, value_type, column=column)
        rec = self._current_recorder()
        if rec is not None:
            rec.table_lookups.append(
                TableLookupTrace(
                    table_id=table_id,
                    keys=tuple(keys),
                    column=column,
                    result=result,
                )
            )
        return result

    def record_requirement(self, statement_id: str) -> None:
        self.requirements_triggered.append(statement_id)
        rec = self._current_recorder()
        if rec is not None:
            rec.requirements.append(statement_id)

    def emit_row(self, row: dict[str, Any]) -> None:
        if self._emit_sink is not None:
            self._emit_sink.append(row)

    def read_semantic_rows(self, collection_id: str) -> list[dict[str, Any]]:
        if collection_id in self._evaluated_collections:
            return self._evaluated_collections[collection_id]
        rows = list(self.row_inputs.get(collection_id, ()))
        for row_rule in self.evaluator.row_rules_by_collection.get(collection_id, ()):
            if row_rule.form_id not in self.compatible_form_ids:
                continue
            sink: list[dict[str, Any]] = []
            prev_sink = self._emit_sink
            self._emit_sink = sink
            try:
                row_rule.fn(self)
            finally:
                self._emit_sink = prev_sink
            rows.extend(sink)
        self._evaluated_collections[collection_id] = rows
        return rows
