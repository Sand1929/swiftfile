"""TaxPack-driven interview prompt enrichment, topic grouping, and visibility filtering.

Reads all question copy, tiers, topics, and suppression conditions (`visibility`, `hidden_when`,
`depends_on`, `requires_refund`, `requires_dependents`) directly from each TaxPack's
`interview.json`. Zero jurisdiction-specific question catalogs or tax-law suppression live here.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Literal

from swiftfile.engine.money import Money
from swiftfile.engine.runner import JurisdictionEvaluationResult
from swiftfile.model.taxpayer import TaxReturnInput
from swiftfile.taxpack.models import InterviewFieldEntry, LoadedTaxPack
from swiftfile.trace.models import UnansweredPrompt

PromptTier = Literal["core", "common", "rare"]
ControlKind = Literal["yes_no_pills", "radio_pills", "money", "text", "select", "checkbox"]


@dataclass(frozen=True)
class EnrichedPrompt:
    id: str
    kind: str
    value_type: str
    label: str
    question: str
    description: str | None
    help_text: str | None
    where_to_find: str | None
    tier: PromptTier
    topic_id: str
    topic_title: str
    control: ControlKind
    options: tuple[str, ...]
    option_labels: dict[str, str]
    form_ids: tuple[str, ...]
    line_id: str | None


def jurisdiction_has_refund(res: JurisdictionEvaluationResult) -> bool:
    for key in ("overpaid_amount", "refund_amount", "refund_or_no_amount_due", "overpaid_tax"):
        val = res.semantic_values.get(key)
        if isinstance(val, Money) and val.cents > 0:
            return True
    return False


def _manual_value(model: TaxReturnInput, jurisdiction: str, fact_id: str) -> Any:
    scoped = f"{jurisdiction}.{fact_id}"
    if scoped in model.manual_facts:
        return model.manual_facts[scoped]
    if fact_id in model.manual_facts:
        return model.manual_facts[fact_id]
    if scoped in model.manual_choices:
        return model.manual_choices[scoped]
    if fact_id in model.manual_choices:
        return model.manual_choices[fact_id]
    return None


def _infer_control(prompt: UnansweredPrompt) -> ControlKind:
    if prompt.kind == "choice":
        opts = set(prompt.options)
        if opts == {"yes", "no"}:
            return "yes_no_pills"
        if 1 <= len(prompt.options) <= 3:
            return "radio_pills"
        return "select"
    if prompt.value_type == "boolean" or prompt.kind == "election":
        return "checkbox"
    if prompt.value_type == "money":
        return "money"
    return "text"


def _classify_unlisted(
    prompt: UnansweredPrompt, active_return_form_id: str
) -> tuple[PromptTier, str, str]:
    if any(fid != active_return_form_id for fid in prompt.form_ids):
        other_form = next(fid for fid in prompt.form_ids if fid != active_return_form_id)
        return ("common", f"schedule:{other_form}", f"Questions for {other_form}")
    return ("rare", "rare", "Less Common Situations")


def _should_suppress_from_interview_entry(
    entry: InterviewFieldEntry,
    *,
    model: TaxReturnInput,
    jurisdiction: str,
    has_refund: bool,
) -> bool:
    if entry.visibility != "normal":
        return True
    if entry.requires_refund and not has_refund:
        return True
    if entry.requires_dependents and len(model.dependents) == 0:
        return True
    if entry.depends_on is not None:
        actual = _manual_value(model, jurisdiction, entry.depends_on.input_id)
        if isinstance(entry.depends_on.equals, bool):
            if bool(actual) is not entry.depends_on.equals:
                return True
        elif actual != entry.depends_on.equals:
            return True
    for cond in entry.hidden_when:
        if cond.context_flag == "has_us_address":
            flag_val = model.address is not None and bool(model.address.state)
            if cond.equals is not None and flag_val is bool(cond.equals):
                return True
        elif cond.context_flag == "has_spouse":
            flag_val = model.spouse is not None
            if cond.equals is not None and flag_val is bool(cond.equals):
                return True
        elif cond.input_id is not None:
            actual = (
                model.filing_status.value
                if cond.input_id == "filing_status" and model.filing_status is not None
                else _manual_value(model, jurisdiction, cond.input_id)
            )
            if cond.equals is not None and actual == cond.equals:
                return True
            if cond.in_values and actual in cond.in_values:
                return True
    return False


def enrich_prompts(
    model: TaxReturnInput,
    result: JurisdictionEvaluationResult,
    *,
    taxpack: LoadedTaxPack | None = None,
) -> tuple[EnrichedPrompt, ...]:
    """Filter irrelevant prompts and attach questions, help text, and tiers from `interview.json`."""
    jur = result.jurisdiction
    has_refund = jurisdiction_has_refund(result)
    pack_interview = taxpack.interview if taxpack is not None else None
    pack_topics = pack_interview.topics_by_id() if pack_interview is not None else {}

    enriched: list[EnrichedPrompt] = []
    for prompt in result.unanswered_prompts:
        pack_entry = pack_interview.fields.get(prompt.id) if pack_interview is not None else None
        if pack_entry is not None:
            if _should_suppress_from_interview_entry(
                pack_entry, model=model, jurisdiction=jur, has_refund=has_refund
            ):
                continue
            tier = pack_entry.tier
            topic_id = pack_entry.topic_id
            if topic_id.startswith("schedule:"):
                sched_form_id = topic_id.split(":", 1)[1]
                if sched_form_id not in result.active_form_ids:
                    tier = "rare"
                    topic_id = "rare"
            topic = pack_topics.get(topic_id)
            topic_title = topic.title if topic is not None else topic_id
            option_labels = dict(pack_entry.option_labels) or {
                opt: opt.replace("_", " ").capitalize() for opt in prompt.options
            }
            enriched.append(
                EnrichedPrompt(
                    id=prompt.id,
                    kind=prompt.kind,
                    value_type=prompt.value_type,
                    label=prompt.label,
                    question=pack_entry.question,
                    description=prompt.description,
                    help_text=pack_entry.help_text or prompt.description,
                    where_to_find=pack_entry.where_to_find,
                    tier=tier,
                    topic_id=topic_id,
                    topic_title=topic_title,
                    control=pack_entry.control,
                    options=prompt.options,
                    option_labels=option_labels,
                    form_ids=prompt.form_ids,
                    line_id=prompt.line_id,
                )
            )
            continue

        tier, topic_id, topic_title = _classify_unlisted(prompt, result.active_return_form_id)
        enriched.append(
            EnrichedPrompt(
                id=prompt.id,
                kind=prompt.kind,
                value_type=prompt.value_type,
                label=prompt.label,
                question=prompt.label,
                description=prompt.description,
                help_text=prompt.description,
                where_to_find=None,
                tier=tier,
                topic_id=topic_id,
                topic_title=topic_title,
                control=_infer_control(prompt),
                options=prompt.options,
                option_labels={
                    opt: opt.replace("_", " ").capitalize() for opt in prompt.options
                },
                form_ids=prompt.form_ids,
                line_id=prompt.line_id,
            )
        )

    tier_rank = {"core": 0, "common": 1, "rare": 2}
    enriched.sort(key=lambda p: (tier_rank[p.tier], p.topic_title, p.label))
    return tuple(enriched)
