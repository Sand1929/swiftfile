"""TurboTax-style plain-English interview metadata, topic grouping, and smart suppression."""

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
class InterviewFieldSpec:
    question: str
    help_text: str | None = None
    where_to_find: str | None = None
    tier: PromptTier = "common"
    topic_id: str = "other"
    topic_title: str = "Other Questions"
    control: ControlKind | None = None
    option_labels: dict[str, str] | None = None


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


FEDERAL_SPECS: dict[str, InterviewFieldSpec] = {
    "digital_assets_indicator": InterviewFieldSpec(
        question="Did you receive, sell, exchange, or dispose of any cryptocurrency, NFTs, or other digital assets in 2025?",
        help_text=(
            "The IRS requires every Form 1040 filer to answer Yes or No. "
            "Simply buying crypto with USD, holding it, or transferring between your own wallets counts as 'No'."
        ),
        tier="core",
        topic_id="crypto",
        topic_title="Crypto & Digital Assets",
        control="yes_no_pills",
        option_labels={"no": "No", "yes": "Yes"},
    ),
    "direct_deposit_routing_number": InterviewFieldSpec(
        question="Bank routing number (9 digits)",
        help_text="Found at the bottom left of a check or in your bank's account details for fastest IRS refund delivery.",
        tier="core",
        topic_id="refund_delivery",
        topic_title="Federal Direct Deposit",
        control="text",
    ),
    "direct_deposit_account_number": InterviewFieldSpec(
        question="Bank account number",
        help_text="Enter your checking or savings account number (up to 17 digits, no spaces).",
        tier="core",
        topic_id="refund_delivery",
        topic_title="Federal Direct Deposit",
        control="text",
    ),
    "direct_deposit_account_type": InterviewFieldSpec(
        question="Account type",
        help_text="Select whether your refund should be deposited into a checking or savings account.",
        tier="core",
        topic_id="refund_delivery",
        topic_title="Federal Direct Deposit",
        control="radio_pills",
        option_labels={"checking": "Checking", "savings": "Savings"},
    ),
    "estimated_tax_payments_and_amount_applied_from_prior_year": InterviewFieldSpec(
        question="Did you make any 2025 federal estimated tax payments (or apply part of your 2024 refund)?",
        help_text="Enter the total quarterly estimated payments (Form 1040-ES) paid for 2025 plus any 2024 refund you asked the IRS to apply to 2025.",
        tier="common",
        topic_id="payments",
        topic_title="Estimated & Extension Payments",
        control="money",
    ),
    "extension_payment": InterviewFieldSpec(
        question="Amount paid with a 2025 federal filing extension (Form 4868)",
        help_text="Leave blank if you did not file an extension payment.",
        tier="common",
        topic_id="payments",
        topic_title="Estimated & Extension Payments",
        control="money",
    ),
    "amount_applied_to_estimated_tax": InterviewFieldSpec(
        question="How much of your 2025 federal refund do you want applied toward 2026 estimated taxes?",
        help_text="Most filers leave this blank ($0) to receive their full refund now.",
        tier="common",
        topic_id="payments",
        topic_title="Estimated & Extension Payments",
        control="money",
    ),
    "taxpayer_identity_protection_pin": InterviewFieldSpec(
        question="Your IRS Identity Protection PIN (IP PIN), if issued",
        help_text="Only enter a 6-digit IP PIN if the IRS sent you CP01A or you opted into the IP PIN program.",
        tier="common",
        topic_id="identity_security",
        topic_title="IRS Identity Protection & Contact",
        control="text",
    ),
    "spouse_identity_protection_pin": InterviewFieldSpec(
        question="Spouse's IRS Identity Protection PIN (IP PIN), if issued",
        help_text="Only enter if the IRS issued your spouse a 6-digit IP PIN.",
        tier="common",
        topic_id="identity_security",
        topic_title="IRS Identity Protection & Contact",
        control="text",
    ),
    "taxpayer_phone_number": InterviewFieldSpec(
        question="Daytime phone number (optional)",
        help_text="Optional contact number printed near the Form 1040 signature block.",
        tier="common",
        topic_id="identity_security",
        topic_title="IRS Identity Protection & Contact",
        control="text",
    ),
    "taxpayer_email_address": InterviewFieldSpec(
        question="Email address (optional)",
        help_text="Optional email printed on Form 1040.",
        tier="common",
        topic_id="identity_security",
        topic_title="IRS Identity Protection & Contact",
        control="text",
    ),
    "federal_income_tax_withheld_other_forms_excluding_form_8959": InterviewFieldSpec(
        question="Federal income tax withheld from other forms (W-2G, Schedule K-1, 1042-S)",
        help_text="W-2 and 1099 withholding is already included automatically; only enter withholding from other statements here.",
        tier="common",
        topic_id="payments",
        topic_title="Estimated & Extension Payments",
        control="money",
    ),
    "hsa_contributions_made": InterviewFieldSpec(
        question="How much did you personally contribute to your HSA for 2025 (outside payroll)?",
        help_text="Do not include employer contributions or payroll deductions shown in W-2 Box 12 Code W.",
        tier="common",
        topic_id="hsa",
        topic_title="Health Savings Account (HSA)",
        control="money",
    ),
    "hsa_total_distributions_received": InterviewFieldSpec(
        question="Total HSA distributions received in 2025 (Form 1099-SA Box 1)",
        help_text="Enter the gross amount withdrawn from your HSA in 2025, even if all of it paid for medical expenses.",
        tier="common",
        topic_id="hsa",
        topic_title="Health Savings Account (HSA)",
        control="money",
    ),
    "presidential_election_campaign_taxpayer_indicator": InterviewFieldSpec(
        question="Contribute $3 to the Presidential Election Campaign Fund? (Does not change your tax or refund)",
        help_text="Optional checkbox on Form 1040. Checking Yes will not increase your tax or reduce your refund.",
        tier="rare",
        topic_id="rare",
        topic_title="Less Common Situations",
        control="checkbox",
    ),
}

CA_SPECS: dict[str, InterviewFieldSpec] = {
    "had_full_year_health_care_coverage": InterviewFieldSpec(
        question="Did everyone in your household have qualifying health insurance for all of 2025?",
        help_text="California requires minimum essential health coverage (Form 540 Line 92). Answer Yes if you had employer, Medi-Cal, Medicare, or Covered CA coverage all 12 months.",
        tier="core",
        topic_id="ca_health",
        topic_title="California Health Coverage",
        control="yes_no_pills",
    ),
    "use_tax.has_reportable_unpaid_purchases": InterviewFieldSpec(
        question="Did you buy untaxed out-of-state items in 2025 that owe California Use Tax?",
        help_text="Most online retailers already collect California sales tax. Answer No unless you bought items from out-of-state sellers without paying CA sales tax (Form 540 Line 91).",
        tier="core",
        topic_id="ca_use_tax",
        topic_title="California Use Tax",
        control="yes_no_pills",
    ),
    "zero_use_tax_reason": InterviewFieldSpec(
        question="Confirm why your California Use Tax (Line 91) is $0",
        help_text="Required checkbox on Form 540 when Line 91 is zero.",
        tier="core",
        topic_id="ca_use_tax",
        topic_title="California Use Tax",
        control="radio_pills",
        option_labels={
            "no_use_tax_owed": "I do not owe any California use tax",
            "paid_use_tax_directly_to_cdtfa": "I already paid use tax directly to CDTFA",
        },
    ),
    "principal_residence.county": InterviewFieldSpec(
        question="Which California county did you live in at the time of filing?",
        help_text="Printed in the Principal Residence section on Form 540 Page 1 (e.g., San Francisco, Santa Clara, Los Angeles).",
        tier="core",
        topic_id="ca_profile",
        topic_title="California Residence Details",
        control="text",
    ),
    "direct_deposit.routing_number.account_1": InterviewFieldSpec(
        question="California refund bank routing number (9 digits)",
        help_text="Enter your bank routing number for direct deposit from the California Franchise Tax Board.",
        tier="core",
        topic_id="ca_refund_delivery",
        topic_title="California Direct Deposit",
        control="text",
    ),
    "direct_deposit.account_number.account_1": InterviewFieldSpec(
        question="California refund bank account number",
        help_text="Checking or savings account number for your California refund.",
        tier="core",
        topic_id="ca_refund_delivery",
        topic_title="California Direct Deposit",
        control="text",
    ),
    "direct_deposit.account_type.account_1": InterviewFieldSpec(
        question="California refund account type",
        help_text="Select checking or savings.",
        tier="core",
        topic_id="ca_refund_delivery",
        topic_title="California Direct Deposit",
        control="radio_pills",
        option_labels={"checking": "Checking", "savings": "Savings"},
    ),
    "ca_estimated_tax_payments_other": InterviewFieldSpec(
        question="2025 California estimated tax payments (Form 540-ES) or 2024 overpayment applied",
        help_text="Enter total quarterly estimated payments made to the California FTB for 2025.",
        tier="common",
        topic_id="ca_payments",
        topic_title="California Estimated Payments",
        control="money",
    ),
    "elected_overpayment_applied_to_2026_estimated_tax": InterviewFieldSpec(
        question="How much of your 2025 California refund should be applied to 2026 estimated taxes?",
        help_text="Leave blank ($0) to receive your entire California refund now.",
        tier="common",
        topic_id="ca_payments",
        topic_title="California Estimated Payments",
        control="money",
    ),
}

_DIRECT_DEPOSIT_IDS = frozenset(
    {
        "direct_deposit_routing_number",
        "direct_deposit_account_number",
        "direct_deposit_account_type",
        "form_8888_attached_indicator",
        "amount_applied_to_estimated_tax",
        "direct_deposit.routing_number.account_1",
        "direct_deposit.account_number.account_1",
        "direct_deposit.account_type.account_1",
        "direct_deposit.routing_number.account_2",
        "direct_deposit.account_number.account_2",
        "direct_deposit.account_type.account_2",
        "elected_overpayment_applied_to_2026_estimated_tax",
    }
)

_CHILD_DEPENDENT_ONLY_IDS = frozenset(
    {
        "child_dividends_included_in_line_3a_indicator",
        "child_dividends_included_in_line_3b_indicator",
        "child_capital_gain_or_loss_amount",
        "includes_child_capital_gain_or_loss_indicator",
        "elect_not_to_claim_actc_indicator",
    }
)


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


def _should_suppress_prompt(
    prompt: UnansweredPrompt,
    *,
    model: TaxReturnInput,
    jurisdiction: str,
    has_refund: bool,
) -> bool:
    pid = prompt.id

    # Refund-only fields hidden when taxpayer does not have a refund
    if pid in _DIRECT_DEPOSIT_IDS and not has_refund:
        return True

    # Second split direct-deposit account hidden unless user explicitly enables account 2
    if pid.endswith(".account_2"):
        return True

    # Dependent-only fields hidden when there are no dependents
    if pid in _CHILD_DEPENDENT_ONLY_IDS and len(model.dependents) == 0:
        return True

    # Dependent follow-up gating
    if pid == "combat_zone_name" and not bool(_manual_value(model, jurisdiction, "combat_zone_indicator")):
        return True
    if pid.startswith("taxpayer_deceased_date_") and not bool(
        _manual_value(model, jurisdiction, "taxpayer_deceased_indicator")
    ):
        return True
    if (pid.startswith("spouse_deceased_date_") or pid == "spouse.death_year") and model.spouse is None:
        return True
    if pid in {
        "third_party_designee_name",
        "third_party_designee_phone_number",
        "third_party_designee_pin",
        "third_party_designee.name",
        "third_party_designee.phone_number",
    } and _manual_value(model, jurisdiction, "third_party_designee_authorization") != "yes":
        return True

    # IRA/Pension detail flags hidden unless taxpayer actually entered 1099-R / IRA distributions
    if pid.startswith("ira_distributions_") and not model.form1099_rs and not _manual_value(
        model, jurisdiction, "ira_distributions"
    ):
        return True
    if pid.startswith("pensions_and_annuities_") and not model.form1099_rs:
        return True

    # CA zero-use-tax reason hidden if user said they DO owe use tax
    if pid == "zero_use_tax_reason" and bool(
        _manual_value(model, jurisdiction, "use_tax.has_reportable_unpaid_purchases")
    ):
        return True

    # Spouse-only fields when no spouse
    return model.spouse is None and pid in {
        "spouse_identity_protection_pin",
        "presidential_election_campaign_spouse_indicator",
        "spouse.organ_donor_election",
        "spouse.prior_name",
        "treat_nonresident_alien_spouse_as_us_resident_indicator",
        "treat_nonresident_alien_spouse_as_us_resident_spouse_name",
    }


def _infer_control(prompt: UnansweredPrompt, spec: InterviewFieldSpec | None) -> ControlKind:
    if spec is not None and spec.control is not None:
        return spec.control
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


def _classify_unlisted(prompt: UnansweredPrompt, jurisdiction: str) -> tuple[PromptTier, str, str]:
    pid = prompt.id
    if jurisdiction == "ca" and pid.startswith("contributions."):
        return ("common", "ca_contributions", "California Voluntary Charity Donations")
    # Prompts coming from an explicitly opted-in or required non-primary schedule should be "common"
    primary_form = "federal.form1040" if jurisdiction == "federal" else "ca.form540"
    if any(fid != primary_form for fid in prompt.form_ids):
        other_form = next(fid for fid in prompt.form_ids if fid != primary_form)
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
    """Filter irrelevant prompts and attach TurboTax-style questions, help text, and tiers.

    Reads build-time `interview.json` metadata directly from `taxpack` when available,
    falling back to local curated specs for older packs without `interview.json`.
    """
    jur = result.jurisdiction
    has_refund = jurisdiction_has_refund(result)
    specs = FEDERAL_SPECS if jur == "federal" else (CA_SPECS if jur == "ca" else {})
    pack_interview = taxpack.interview if taxpack is not None else None
    pack_topics = pack_interview.topics_by_id() if pack_interview is not None else {}

    enriched: list[EnrichedPrompt] = []
    for prompt in result.unanswered_prompts:
        if _should_suppress_prompt(prompt, model=model, jurisdiction=jur, has_refund=has_refund):
            continue

        pack_entry = pack_interview.fields.get(prompt.id) if pack_interview is not None else None
        if pack_entry is not None:
            if _should_suppress_from_interview_entry(
                pack_entry, model=model, jurisdiction=jur, has_refund=has_refund
            ):
                continue
            tier = pack_entry.tier
            topic_id = pack_entry.topic_id
            # If interview.json bucketed a field under `schedule:<X>` (because registry.json
            # listed an earlier schedule in dependency_order), but that schedule is NOT active
            # and the field was only read on the base return, demote it to `rare`.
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

        spec = specs.get(prompt.id)
        if spec is not None:
            tier = spec.tier
            topic_id = spec.topic_id
            topic_title = spec.topic_title
            question = spec.question
            help_text = spec.help_text or prompt.description
            where_to_find = spec.where_to_find
            option_labels = dict(spec.option_labels or {})
        else:
            tier, topic_id, topic_title = _classify_unlisted(prompt, jur)
            question = prompt.label
            help_text = prompt.description
            where_to_find = None
            option_labels = {
                opt: opt.replace("_", " ").capitalize() for opt in prompt.options
            }

        control = _infer_control(prompt, spec)
        enriched.append(
            EnrichedPrompt(
                id=prompt.id,
                kind=prompt.kind,
                value_type=prompt.value_type,
                label=prompt.label,
                question=question,
                description=prompt.description,
                help_text=help_text,
                where_to_find=where_to_find,
                tier=tier,
                topic_id=topic_id,
                topic_title=topic_title,
                control=control,
                options=prompt.options,
                option_labels=option_labels,
                form_ids=prompt.form_ids,
                line_id=prompt.line_id,
            )
        )

    tier_order = {"core": 0, "common": 1, "rare": 2}
    enriched.sort(key=lambda p: (tier_order[p.tier], p.topic_id, p.id))
    return tuple(enriched)
