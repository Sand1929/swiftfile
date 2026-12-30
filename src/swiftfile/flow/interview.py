"""TaxPack v2 interview condition evaluator and stateful InterviewPlan builder.

Evaluates each TaxPack's declarative `interview.json` (schema_version == 2) against
`TaxReturnInput`, compiled intake inputs, and evaluated jurisdiction results to produce a
`JurisdictionInterviewPlan` for the UI. Zero jurisdiction-specific tax law lives here.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from decimal import Decimal
from typing import Any, Literal

from swiftfile.engine.intake import CompiledInputs
from swiftfile.engine.money import Money
from swiftfile.engine.runner import JurisdictionEvaluationResult
from swiftfile.model.taxpayer import TaxReturnInput
from swiftfile.taxpack.models import (
    AllCondition,
    AnyCondition,
    CalloutStepItem,
    ContextFlagCondition,
    DocEditorStepItem,
    DocExistsCondition,
    FormActiveCondition,
    InputCondition,
    InterviewCondition,
    InterviewControl,
    InterviewFieldMeta,
    InterviewStep,
    LoadedTaxPack,
    NotCondition,
    RegistryInputEntry,
    ScreenerStepItem,
    SemanticCondition,
    TaxInputStepItem,
)
from swiftfile.trace.models import UnansweredPrompt

ItemStatus = Literal["unanswered", "answered", "auto_filled"]
TopicPlanStatus = Literal["not_started", "recommended", "in_progress", "completed", "skipped"]
ItemStorage = Literal["manual_facts", "manual_choices", "elections", "interview_answers"]

_DOC_ATTR_MAP: dict[str, str] = {
    "w2": "w2s",
    "1099_int": "form1099_ints",
    "1099_div": "form1099_divs",
    "1099_b": "form1099_bs",
    "1099_nec": "form1099_necs",
    "1099_r": "form1099_rs",
    "1099_g": "form1099_gs",
    "1099_misc": "form1099_miscs",
    "1099_oid": "form1099_oids",
    "1099_sa": "form1099_sas",
    "ssa_1099": "ssa1099s",
    "1098": "form1098s",
    "1098_e": "form1098_es",
    "1098_t": "form1098_ts",
    "1095_a": "form1095_as",
}


@dataclass(frozen=True)
class ResolvedStepItem:
    kind: Literal["input", "screener", "doc_editor", "callout"]
    id: str | None = None
    storage: ItemStorage | None = None
    value_type: str | None = None
    question: str | None = None
    help_text: str | None = None
    where_to_find: str | None = None
    placeholder: str | None = None
    control: InterviewControl | None = None
    options: tuple[str, ...] = ()
    option_labels: dict[str, str] | None = None
    required: bool = False
    value: Any = None
    status: ItemStatus | None = None
    auto_filled_source: str | None = None
    confirm_auto_filled: bool = False
    doc: str | None = None
    doc_count: int | None = None
    allow_pdf_import: bool = True
    tone: Literal["info", "tip", "warning"] | None = None
    title: str | None = None
    body: str | None = None


@dataclass(frozen=True)
class ResolvedStep:
    id: str
    title: str
    subtitle: str | None
    items: tuple[ResolvedStepItem, ...]
    complete: bool


@dataclass(frozen=True)
class ResolvedSummaryMetric:
    label: str
    formatted_value: str


@dataclass(frozen=True)
class ResolvedTopic:
    id: str
    jurisdiction: str
    category_id: str
    title: str
    description: str
    keywords: tuple[str, ...]
    status: TopicPlanStatus
    recommended_reason: str | None
    steps: tuple[ResolvedStep, ...]
    summary_metrics: tuple[ResolvedSummaryMetric, ...]
    related_form_ids: tuple[str, ...]


@dataclass(frozen=True)
class ResolvedCategory:
    id: str
    title: str
    description: str
    order: int


@dataclass(frozen=True)
class RemainingFormGroup:
    form_id: str
    form_title: str
    items: tuple[ResolvedStepItem, ...]


@dataclass(frozen=True)
class JurisdictionInterviewPlan:
    jurisdiction: str
    essentials: tuple[ResolvedStep, ...]
    categories: tuple[ResolvedCategory, ...]
    topics: tuple[ResolvedTopic, ...]
    remaining_unanswered: tuple[RemainingFormGroup, ...]
    required_unanswered: tuple[RemainingFormGroup, ...] = ()


@dataclass(frozen=True)
class _ConditionContext:
    model: TaxReturnInput
    jurisdiction: str
    result: JurisdictionEvaluationResult
    federal_result: JurisdictionEvaluationResult
    compiled_inputs: CompiledInputs | None
    aliases: dict[str, str]
    has_refund: bool


def jurisdiction_has_refund(res: JurisdictionEvaluationResult) -> bool:
    for key in ("overpaid_amount", "refund_amount", "refund_or_no_amount_due", "overpaid_tax"):
        val = res.semantic_values.get(key)
        if isinstance(val, Money) and val.cents > 0:
            return True
    return False


def _is_age_65_plus(dob: date, tax_year: int) -> bool:
    """IRS age-65 rule: a taxpayer born on Jan 1 is treated as reaching 65 on Dec 31."""
    return dob <= date(tax_year - 64, 1, 1)


def _to_json_scalar(val: Any) -> Any:
    if isinstance(val, Money):
        cents = val.to_int_cents()
        if cents % 100 == 0:
            return cents // 100
        return float(val.to_dollars_decimal())
    if isinstance(val, Decimal):
        return float(val)
    if isinstance(val, date):
        return val.isoformat()
    return val


def _to_numeric_dollars(val: Any) -> Decimal | None:
    if isinstance(val, Money):
        return val.to_dollars_decimal()
    if isinstance(val, bool) or val is None:
        return None
    if isinstance(val, (int, float, Decimal)):
        return Decimal(str(val))
    if isinstance(val, str):
        try:
            return Decimal(val.strip())
        except Exception:  # noqa: BLE001
            return None
    return None


def _get_manual_entry(
    model: TaxReturnInput, jurisdiction: str, input_id: str, canonical_id: str
) -> tuple[bool, Any]:
    for candidate in (input_id, canonical_id):
        scoped = f"{jurisdiction}.{candidate}"
        if scoped in model.manual_facts and model.manual_facts[scoped] is not None:
            return True, model.manual_facts[scoped]
        if candidate in model.manual_facts and model.manual_facts[candidate] is not None:
            return True, model.manual_facts[candidate]
        if scoped in model.manual_choices and model.manual_choices[scoped] != "":
            return True, model.manual_choices[scoped]
        if candidate in model.manual_choices and model.manual_choices[candidate] != "":
            return True, model.manual_choices[candidate]
        if scoped in model.elections:
            return True, model.elections[scoped]
        if candidate in model.elections:
            return True, model.elections[candidate]
    return False, None


def _get_screener_value(model: TaxReturnInput, jurisdiction: str, screener_id: str) -> Any:
    scoped = f"{jurisdiction}.{screener_id}"
    if scoped in model.interview_answers:
        return model.interview_answers[scoped]
    return model.interview_answers.get(screener_id)


def _resolve_input_value(ctx: _ConditionContext, input_id: str) -> Any:
    if input_id.startswith("_"):
        return _get_screener_value(ctx.model, ctx.jurisdiction, input_id)
    if input_id == "filing_status":
        return ctx.model.filing_status.value if ctx.model.filing_status is not None else None

    canonical_id = ctx.aliases.get(input_id, input_id)
    found, val = _get_manual_entry(ctx.model, ctx.jurisdiction, input_id, canonical_id)
    if found:
        return val

    if ctx.compiled_inputs is not None:
        for candidate in (input_id, canonical_id):
            if candidate in ctx.compiled_inputs.facts and ctx.compiled_inputs.facts[candidate] is not None:
                return ctx.compiled_inputs.facts[candidate]
            if candidate in ctx.compiled_inputs.choices and ctx.compiled_inputs.choices[candidate] is not None:
                return ctx.compiled_inputs.choices[candidate]
            if candidate in ctx.compiled_inputs.elections:
                return ctx.compiled_inputs.elections[candidate]
    return None


def _eval_doc_exists(model: TaxReturnInput, cond: DocExistsCondition) -> bool:
    attr = _DOC_ATTR_MAP.get(cond.doc)
    if attr is None:
        return False
    docs = getattr(model, attr, ())
    if not docs:
        return False

    for doc in docs:
        if cond.box12_code is not None:
            target_code = cond.box12_code.upper()
            codes = {str(c).upper() for c in getattr(doc, "box12_codes", ())}
            items = getattr(doc, "box12_items", ())
            item_match = any(
                str(item.code).upper() == target_code and getattr(item, "amount", 0) != 0
                for item in items
            )
            if target_code not in codes and not item_match:
                continue

        if cond.box13_flag is not None and not bool(
            getattr(doc, f"box13_{cond.box13_flag}", False)
        ):
            continue

        if cond.field_gt_zero is not None:
            raw = getattr(doc, cond.field_gt_zero, None)
            num = _to_numeric_dollars(raw)
            if num is None or num <= 0:
                continue

        return True

    return False


def evaluate_condition(cond: InterviewCondition | None, ctx: _ConditionContext) -> bool:
    """Deterministically evaluate an `InterviewCondition` AST against return + eval state."""
    if cond is None:
        return True

    if isinstance(cond, AllCondition):
        return all(evaluate_condition(c, ctx) for c in cond.conditions)

    if isinstance(cond, AnyCondition):
        return any(evaluate_condition(c, ctx) for c in cond.conditions)

    if isinstance(cond, NotCondition):
        return not evaluate_condition(cond.condition, ctx)

    if isinstance(cond, InputCondition):
        val = _resolve_input_value(ctx, cond.id)
        if cond.is_set is not None:
            val_is_set = val is not None and val != "" and val != []
            if val_is_set is not cond.is_set:
                return False
        if cond.equals is not None:
            if isinstance(cond.equals, bool):
                if bool(val) is not cond.equals:
                    return False
            elif val != cond.equals:
                return False
        if cond.in_values and val not in cond.in_values:
            return False
        if cond.contains is not None and (
            not isinstance(val, (list, tuple, set)) or cond.contains not in val
        ):
            return False
        if cond.gt is not None:
            num = _to_numeric_dollars(val)
            if num is None or num <= Decimal(str(cond.gt)):
                return False
        return True

    if isinstance(cond, ContextFlagCondition):
        if cond.flag == "has_refund":
            actual = ctx.has_refund
        elif cond.flag == "has_spouse":
            actual = ctx.model.spouse is not None
        elif cond.flag == "has_dependents":
            actual = len(ctx.model.dependents) > 0
        elif cond.flag == "has_us_address":
            actual = ctx.model.address is not None and bool(ctx.model.address.state)
        elif cond.flag == "primary_age_65_plus":
            actual = _is_age_65_plus(ctx.model.primary_filer.date_of_birth, ctx.model.tax_year)
        elif cond.flag == "spouse_age_65_plus":
            actual = (
                ctx.model.spouse is not None
                and _is_age_65_plus(ctx.model.spouse.date_of_birth, ctx.model.tax_year)
            )
        else:
            actual = False
        return actual is cond.equals

    if isinstance(cond, DocExistsCondition):
        return _eval_doc_exists(ctx.model, cond)

    if isinstance(cond, SemanticCondition):
        target_res = ctx.federal_result if cond.jurisdiction == "federal" else ctx.result
        val = target_res.semantic_values.get(cond.id)
        if cond.equals is not None:
            if isinstance(cond.equals, bool):
                if bool(val) is not cond.equals:
                    return False
            elif val != cond.equals:
                return False
        if cond.gt is not None:
            num = _to_numeric_dollars(val)
            if num is None or num <= Decimal(str(cond.gt)):
                return False
        if cond.lt is not None:
            num = _to_numeric_dollars(val)
            if num is None or num >= Decimal(str(cond.lt)):
                return False
        return True

    if isinstance(cond, FormActiveCondition):
        target_res = ctx.federal_result if cond.jurisdiction == "federal" else ctx.result
        return (cond.form_id in target_res.active_form_ids) is cond.equals

    return False


def _infer_control(kind: str, value_type: str, options: tuple[str, ...]) -> InterviewControl:
    if kind == "choice":
        opts = set(options)
        if opts == {"yes", "no"}:
            return "yes_no_pills"
        if 1 <= len(options) <= 3:
            return "radio_pills"
        return "select"
    if value_type == "boolean" or kind == "election":
        return "checkbox"
    if value_type == "money":
        return "money"
    if value_type == "whole_number":
        return "whole_number"
    if value_type == "date":
        return "date"
    return "text"


def _storage_for_kind(kind: str) -> ItemStorage:
    if kind == "choice":
        return "manual_choices"
    if kind == "election":
        return "elections"
    return "manual_facts"


def _is_input_required(
    kind: str,
    meta: InterviewFieldMeta | None,
    reg_entry: RegistryInputEntry | None,
) -> bool:
    """Resolve active-form requiredness: InterviewFieldMeta -> RegistryInputEntry -> kind default."""
    if meta is not None and meta.required is not None:
        return meta.required
    if reg_entry is not None and reg_entry.required is not None:
        return reg_entry.required
    return kind == "choice"


def _resolve_tax_input_item(
    *,
    input_id: str,
    meta: InterviewFieldMeta | None,
    reg_entry: RegistryInputEntry | None,
    ctx: _ConditionContext,
    required: bool = False,
    question_override: str | None = None,
    help_text_override: str | None = None,
    confirm_auto_filled: bool = False,
    prompt_fallback: UnansweredPrompt | None = None,
) -> ResolvedStepItem:
    canonical_id = ctx.aliases.get(input_id, input_id)
    kind = (
        reg_entry.requirement.kind
        if reg_entry is not None
        else (prompt_fallback.kind if prompt_fallback is not None else "fact")
    )
    value_type = (
        reg_entry.requirement.type.value
        if reg_entry is not None
        else (prompt_fallback.value_type if prompt_fallback is not None else "text")
    )
    options = (
        reg_entry.requirement.options
        if reg_entry is not None and reg_entry.requirement.options
        else (prompt_fallback.options if prompt_fallback is not None else ())
    )
    storage = _storage_for_kind(kind)

    found_manual, manual_val = _get_manual_entry(ctx.model, ctx.jurisdiction, input_id, canonical_id)
    status: ItemStatus = "unanswered"
    value: Any = None
    auto_filled_source: str | None = None

    if found_manual:
        status = "answered"
        value = _to_json_scalar(manual_val)
    elif ctx.compiled_inputs is not None:
        comp_val: Any = None
        for candidate in (input_id, canonical_id):
            if storage == "manual_choices":
                comp_val = ctx.compiled_inputs.choices.get(candidate)
            elif storage == "elections":
                if candidate in ctx.compiled_inputs.elections:
                    comp_val = ctx.compiled_inputs.elections[candidate]
            else:
                comp_val = ctx.compiled_inputs.facts.get(candidate)
            if comp_val is not None:
                break
        if comp_val is not None:
            status = "auto_filled"
            value = _to_json_scalar(comp_val)
            contribs = (
                ctx.compiled_inputs.contributions.get(canonical_id)
                or ctx.compiled_inputs.contributions.get(input_id)
                or ()
            )
            labels = list(dict.fromkeys(c.label for c in contribs if c.label))
            auto_filled_source = ", ".join(labels) if labels else None

    question = (
        question_override
        or (meta.question if meta is not None else None)
        or (prompt_fallback.label if prompt_fallback is not None else None)
        or (reg_entry.label if reg_entry is not None else input_id)
    )
    help_text = (
        help_text_override
        or (meta.help_text if meta is not None else None)
        or (prompt_fallback.description if prompt_fallback is not None else None)
        or (reg_entry.description if reg_entry is not None else None)
    )
    control = meta.control if meta is not None else _infer_control(kind, value_type, options)
    option_labels = (
        dict(meta.option_labels)
        if meta is not None and meta.option_labels
        else {opt: opt.replace("_", " ").capitalize() for opt in options}
    )

    return ResolvedStepItem(
        kind="input",
        id=input_id,
        storage=storage,
        value_type=value_type,
        question=question,
        help_text=help_text,
        where_to_find=meta.where_to_find if meta is not None else None,
        placeholder=meta.placeholder if meta is not None else None,
        control=control,
        options=options,
        option_labels=option_labels,
        required=required,
        value=value,
        status=status,
        auto_filled_source=auto_filled_source,
        confirm_auto_filled=confirm_auto_filled,
    )


def _resolve_step(
    step: InterviewStep,
    *,
    fields_meta: dict[str, InterviewFieldMeta],
    registry_by_id: dict[str, RegistryInputEntry],
    ctx: _ConditionContext,
) -> ResolvedStep | None:
    if not evaluate_condition(step.show_when, ctx):
        return None

    resolved_items: list[ResolvedStepItem] = []
    for item in step.items:
        if not evaluate_condition(item.show_when, ctx):
            continue

        if isinstance(item, TaxInputStepItem):
            canonical_id = ctx.aliases.get(item.input_id, item.input_id)
            reg_entry = registry_by_id.get(item.input_id) or registry_by_id.get(canonical_id)
            meta = fields_meta.get(item.input_id) or fields_meta.get(canonical_id)
            resolved_items.append(
                _resolve_tax_input_item(
                    input_id=item.input_id,
                    meta=meta,
                    reg_entry=reg_entry,
                    ctx=ctx,
                    required=item.required,
                    question_override=item.question_override,
                    help_text_override=item.help_text_override,
                    confirm_auto_filled=item.confirm_auto_filled,
                )
            )
        elif isinstance(item, ScreenerStepItem):
            raw_val = _get_screener_value(ctx.model, ctx.jurisdiction, item.id)
            is_answered = raw_val is not None and raw_val != "" and raw_val != []
            options = item.options or (("no", "yes") if item.control == "yes_no_pills" else ())
            option_labels = dict(item.option_labels) or {
                opt: opt.replace("_", " ").capitalize() for opt in options
            }
            resolved_items.append(
                ResolvedStepItem(
                    kind="screener",
                    id=item.id,
                    storage="interview_answers",
                    value_type="choice" if options else "boolean",
                    question=item.question,
                    help_text=item.help_text,
                    where_to_find=item.where_to_find,
                    control=item.control,
                    options=options,
                    option_labels=option_labels,
                    required=item.required,
                    value=raw_val,
                    status="answered" if is_answered else "unanswered",
                )
            )
        elif isinstance(item, DocEditorStepItem):
            attr = _DOC_ATTR_MAP[item.doc]
            docs = getattr(ctx.model, attr, ())
            resolved_items.append(
                ResolvedStepItem(
                    kind="doc_editor",
                    doc=item.doc,
                    title=item.title,
                    help_text=item.help_text,
                    doc_count=len(docs),
                    allow_pdf_import=item.allow_pdf_import,
                )
            )
        elif isinstance(item, CalloutStepItem):
            resolved_items.append(
                ResolvedStepItem(
                    kind="callout",
                    tone=item.tone,
                    title=item.title,
                    body=item.body,
                )
            )

    if not resolved_items:
        return None

    required_items = [
        it for it in resolved_items if it.kind in {"input", "screener"} and it.required
    ]
    if required_items:
        complete = all(it.status in {"answered", "auto_filled"} for it in required_items)
    else:
        interactive = [it for it in resolved_items if it.kind in {"input", "screener"}]
        complete = (
            all(it.status in {"answered", "auto_filled"} for it in interactive)
            if interactive
            else True
        )

    return ResolvedStep(
        id=step.id,
        title=step.title,
        subtitle=step.subtitle,
        items=tuple(resolved_items),
        complete=complete,
    )


def _format_metric_value(val: Any, fmt: Literal["money", "boolean", "text"], hide_if_zero: bool) -> str | None:
    if val is None:
        return None
    if fmt == "money":
        if isinstance(val, Money):
            cents = val.to_int_cents()
        else:
            num = _to_numeric_dollars(val)
            if num is None:
                return None
            cents = int((num * Decimal(100)).to_integral_value())
        if hide_if_zero and cents == 0:
            return None
        sign = "-" if cents < 0 else ""
        abs_cents = abs(cents)
        if abs_cents % 100 == 0:
            return f"{sign}${abs_cents // 100:,}"
        return f"{sign}${abs_cents / 100:,.2f}"
    if fmt == "boolean":
        b = bool(val)
        if hide_if_zero and not b:
            return None
        return "Yes" if b else "No"
    text = str(val).strip()
    if hide_if_zero and not text:
        return None
    return text


def build_interview_plan(
    model: TaxReturnInput,
    result: JurisdictionEvaluationResult,
    *,
    taxpack: LoadedTaxPack,
    compiled_inputs: CompiledInputs | None = None,
    federal_result: JurisdictionEvaluationResult | None = None,
) -> JurisdictionInterviewPlan:
    """Evaluate `taxpack.interview` (v2) into a stateful `JurisdictionInterviewPlan`."""
    jur = result.jurisdiction
    aliases = taxpack.registry.aliases
    registry_by_id = taxpack.registry.by_id()
    ctx = _ConditionContext(
        model=model,
        jurisdiction=jur,
        result=result,
        federal_result=federal_result or result,
        compiled_inputs=compiled_inputs,
        aliases=aliases,
        has_refund=jurisdiction_has_refund(result),
    )

    interview = taxpack.interview
    fields_meta = interview.fields if interview is not None else {}

    curated_canonical_ids: set[str] = set()
    essentials: list[ResolvedStep] = []
    if interview is not None:
        for ess_step in interview.essentials:
            for item in ess_step.items:
                if isinstance(item, TaxInputStepItem):
                    curated_canonical_ids.add(aliases.get(item.input_id, item.input_id))
            resolved = _resolve_step(
                ess_step, fields_meta=fields_meta, registry_by_id=registry_by_id, ctx=ctx
            )
            if resolved is not None:
                essentials.append(resolved)

    categories: list[ResolvedCategory] = []
    topics: list[ResolvedTopic] = []
    if interview is not None:
        sorted_cats = sorted(interview.categories, key=lambda c: (c.order, c.title))
        categories = [
            ResolvedCategory(
                id=c.id, title=c.title, description=c.description, order=c.order
            )
            for c in sorted_cats
        ]
        cat_order = {c.id: idx for idx, c in enumerate(sorted_cats)}

        sorted_topics = sorted(
            interview.topics,
            key=lambda t: (cat_order.get(t.category_id, 10**6), t.order, t.title),
        )
        for topic in sorted_topics:
            if not evaluate_condition(topic.show_when, ctx):
                continue

            for step in topic.steps:
                for item in step.items:
                    if isinstance(item, TaxInputStepItem):
                        curated_canonical_ids.add(aliases.get(item.input_id, item.input_id))

            resolved_steps: list[ResolvedStep] = []
            for step in topic.steps:
                rstep = _resolve_step(
                    step, fields_meta=fields_meta, registry_by_id=registry_by_id, ctx=ctx
                )
                if rstep is not None:
                    resolved_steps.append(rstep)

            if not resolved_steps:
                continue

            recommended_reason: str | None = None
            for rule in topic.auto_suggested_when:
                if evaluate_condition(rule.when, ctx):
                    recommended_reason = rule.reason
                    break

            state_key = f"{jur}.{topic.id}"
            saved_state = model.topic_states.get(state_key)
            has_user_answers = any(
                it.kind in {"input", "screener"} and it.status == "answered"
                for st in resolved_steps
                for it in st.items
            )

            if saved_state == "completed":
                status: TopicPlanStatus = "completed"
            elif saved_state == "skipped":
                status = "skipped"
            elif saved_state == "in_progress" or has_user_answers:
                status = "in_progress"
            elif recommended_reason is not None:
                status = "recommended"
            else:
                status = "not_started"

            metrics: list[ResolvedSummaryMetric] = []
            for metric in topic.summary_metrics:
                raw = result.semantic_values.get(metric.semantic_id)
                formatted = _format_metric_value(raw, metric.format, metric.hide_if_zero)
                if formatted is not None:
                    metrics.append(
                        ResolvedSummaryMetric(label=metric.label, formatted_value=formatted)
                    )

            topics.append(
                ResolvedTopic(
                    id=topic.id,
                    jurisdiction=jur,
                    category_id=topic.category_id,
                    title=topic.title,
                    description=topic.description,
                    keywords=topic.keywords,
                    status=status,
                    recommended_reason=recommended_reason,
                    steps=tuple(resolved_steps),
                    summary_metrics=tuple(metrics),
                    related_form_ids=topic.related_form_ids,
                )
            )

    # Catch-all: unanswered prompts (plus manually answered non-curated active-form inputs
    # so fields stay mounted & editable after answering) grouped by form, split into
    # required active-form questions vs. optional form fields.
    required_grouped: dict[str, list[ResolvedStepItem]] = {}
    optional_grouped: dict[str, list[ResolvedStepItem]] = {}
    seen_remaining: set[str] = set()
    for prompt in result.unanswered_prompts:
        canonical_id = aliases.get(prompt.id, prompt.id)
        if canonical_id in curated_canonical_ids or canonical_id in seen_remaining:
            continue
        meta = fields_meta.get(prompt.id) or fields_meta.get(canonical_id)
        if meta is not None:
            if meta.visibility != "normal":
                continue
            if not evaluate_condition(meta.show_when, ctx):
                continue

        reg_entry = registry_by_id.get(prompt.id) or registry_by_id.get(canonical_id)
        is_req = _is_input_required(prompt.kind, meta, reg_entry)
        resolved_item = _resolve_tax_input_item(
            input_id=prompt.id,
            meta=meta,
            reg_entry=reg_entry,
            ctx=ctx,
            required=is_req,
            prompt_fallback=prompt,
        )
        form_id = prompt.form_ids[0] if prompt.form_ids else result.active_return_form_id
        target_group = required_grouped if is_req else optional_grouped
        target_group.setdefault(form_id, []).append(resolved_item)
        seen_remaining.add(canonical_id)

    # Keep manually answered non-curated active-form inputs mounted in their form group
    for form_id in result.active_form_ids:
        form_res = result.forms.get(form_id)
        if form_res is None:
            continue
        read_kinds: dict[str, str] = {}
        for trace in form_res.traces.values():
            for fid in trace.facts_read:
                read_kinds.setdefault(fid, "fact")
            for cid in trace.choices_read:
                read_kinds.setdefault(cid, "choice")
            for eid in trace.elections_read:
                read_kinds.setdefault(eid, "election")
        for raw_id, read_kind in read_kinds.items():
            canonical_id = aliases.get(raw_id, raw_id)
            if canonical_id in curated_canonical_ids or canonical_id in seen_remaining:
                continue
            found_manual, _ = _get_manual_entry(model, jur, raw_id, canonical_id)
            if not found_manual:
                continue
            meta = fields_meta.get(raw_id) or fields_meta.get(canonical_id)
            if meta is not None:
                if meta.visibility != "normal":
                    continue
                if not evaluate_condition(meta.show_when, ctx):
                    continue
            reg_entry = registry_by_id.get(raw_id) or registry_by_id.get(canonical_id)
            effective_kind = reg_entry.requirement.kind if reg_entry is not None else read_kind
            is_req = _is_input_required(effective_kind, meta, reg_entry)
            resolved_item = _resolve_tax_input_item(
                input_id=raw_id,
                meta=meta,
                reg_entry=reg_entry,
                ctx=ctx,
                required=is_req,
            )
            target_group = required_grouped if is_req else optional_grouped
            target_group.setdefault(form_id, []).append(resolved_item)
            seen_remaining.add(canonical_id)

    def _finalize_groups(bucket: dict[str, list[ResolvedStepItem]]) -> tuple[RemainingFormGroup, ...]:
        groups: list[RemainingFormGroup] = []
        for form_id in sorted(bucket):
            loaded_form = taxpack.forms.get(form_id)
            form_title = loaded_form.manifest.title if loaded_form is not None else form_id
            items_sorted = sorted(bucket[form_id], key=lambda i: (i.question or i.id or ""))
            groups.append(
                RemainingFormGroup(
                    form_id=form_id,
                    form_title=form_title,
                    items=tuple(items_sorted),
                )
            )
        return tuple(groups)

    return JurisdictionInterviewPlan(
        jurisdiction=jur,
        essentials=tuple(essentials),
        categories=tuple(categories),
        topics=tuple(topics),
        remaining_unanswered=_finalize_groups(optional_grouped),
        required_unanswered=_finalize_groups(required_grouped),
    )


def _serialize_item(item: ResolvedStepItem) -> dict[str, Any]:
    out: dict[str, Any] = {"kind": item.kind}
    if item.kind in {"input", "screener"}:
        out.update(
            {
                "id": item.id,
                "storage": item.storage,
                "value_type": item.value_type,
                "question": item.question,
                "help_text": item.help_text,
                "where_to_find": item.where_to_find,
                "placeholder": item.placeholder,
                "control": item.control,
                "options": list(item.options),
                "option_labels": item.option_labels or {},
                "required": item.required,
                "value": item.value,
                "status": item.status,
                "auto_filled_source": item.auto_filled_source,
                "confirm_auto_filled": item.confirm_auto_filled,
            }
        )
    elif item.kind == "doc_editor":
        out.update(
            {
                "doc": item.doc,
                "title": item.title,
                "help_text": item.help_text,
                "doc_count": item.doc_count or 0,
                "allow_pdf_import": item.allow_pdf_import,
            }
        )
    elif item.kind == "callout":
        out.update(
            {
                "tone": item.tone,
                "title": item.title,
                "body": item.body,
            }
        )
    return out


def _serialize_step(step: ResolvedStep) -> dict[str, Any]:
    return {
        "id": step.id,
        "title": step.title,
        "subtitle": step.subtitle,
        "items": [_serialize_item(it) for it in step.items],
        "complete": step.complete,
    }


def serialize_interview_plan(plan: JurisdictionInterviewPlan) -> dict[str, Any]:
    return {
        "jurisdiction": plan.jurisdiction,
        "essentials": [_serialize_step(s) for s in plan.essentials],
        "categories": [
            {
                "id": c.id,
                "title": c.title,
                "description": c.description,
                "order": c.order,
            }
            for c in plan.categories
        ],
        "topics": [
            {
                "id": t.id,
                "jurisdiction": t.jurisdiction,
                "category_id": t.category_id,
                "title": t.title,
                "description": t.description,
                "keywords": list(t.keywords),
                "status": t.status,
                "recommended_reason": t.recommended_reason,
                "steps": [_serialize_step(s) for s in t.steps],
                "summary_metrics": [
                    {"label": m.label, "formatted_value": m.formatted_value}
                    for m in t.summary_metrics
                ],
                "related_form_ids": list(t.related_form_ids),
            }
            for t in plan.topics
        ],
        "required_unanswered": [
            {
                "form_id": g.form_id,
                "form_title": g.form_title,
                "items": [_serialize_item(it) for it in g.items],
            }
            for g in plan.required_unanswered
        ],
        "remaining_unanswered": [
            {
                "form_id": g.form_id,
                "form_title": g.form_title,
                "items": [_serialize_item(it) for it in g.items],
            }
            for g in plan.remaining_unanswered
        ],
    }
