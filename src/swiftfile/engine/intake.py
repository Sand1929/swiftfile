"""Tax-law-free declarative intake evaluator for TaxPack `intake-bindings.json` and `input-rules.py`.

Translates raw `TaxReturnInput` source documents into a normalized read-only dict,
evaluates the TaxPack's SHA-256-verified `intake-bindings.json` (pure document aggregation,
field extraction, counting, and choice mapping) and optional AST-sandboxed `@input_rule`
`input-rules.py` (statutory intake rules owned by the TaxPack), attaches automatic provenance
(`SourceContribution`), and overlays user manual answers/elections.

Zero jurisdiction- or tax-year-specific tax law lives in this module.
"""

from __future__ import annotations

from collections.abc import Callable, Mapping
from dataclasses import dataclass, field
from datetime import date as Date
from decimal import Decimal
from pathlib import Path
from typing import Any, Literal

from swiftfile.engine.money import Money, dsl_cents, dsl_dollars, dsl_round_dollars
from swiftfile.engine.runner import JurisdictionEvaluationResult
from swiftfile.engine.sandbox import exec_sandboxed_module
from swiftfile.model.taxpayer import Filer, TaxReturnInput
from swiftfile.taxpack.models import (
    ChoiceIfExistsIntakeBinding,
    ConstIntakeBinding,
    CountIntakeBinding,
    DocumentSumSource,
    ExistsIntakeBinding,
    FieldIntakeBinding,
    FilingStatusDiffersIntakeBinding,
    IndexedIntakeBinding,
    InputRuleIntakeBinding,
    IntakeBindingsArtifact,
    LoadedTaxPack,
    MapChoiceIntakeBinding,
    ScalarIntakeBinding,
    SumIntakeBinding,
    UserQuestionIntakeBinding,
)
from swiftfile.trace.models import SourceContribution

_DOC_COLLECTION_KEY: dict[str, tuple[str, str | None, str, str]] = {
    "w2": ("w2s", None, "w2", "employer_name"),
    "w2.state_rows": ("w2s", "state_rows", "w2", "employer_name"),
    "w2.box12_items": ("w2s", "box12_items", "w2", "employer_name"),
    "1099_int": ("form1099_ints", None, "1099_int", "payer_name"),
    "1099_int.state_rows": ("form1099_ints", "state_rows", "1099_int", "payer_name"),
    "1099_div": ("form1099_divs", None, "1099_div", "payer_name"),
    "1099_div.state_rows": ("form1099_divs", "state_rows", "1099_div", "payer_name"),
    "1099_g": ("form1099_gs", None, "1099_g", "payer_name"),
    "1099_g.state_rows": ("form1099_gs", "state_rows", "1099_g", "payer_name"),
    "1099_nec": ("form1099_necs", None, "1099_nec", "payer_name"),
    "1099_nec.state_rows": ("form1099_necs", "state_rows", "1099_nec", "payer_name"),
    "1099_r": ("form1099_rs", None, "1099_r", "payer_name"),
    "1099_r.state_rows": ("form1099_rs", "state_rows", "1099_r", "payer_name"),
    "1099_b": ("form1099_bs", None, "1099_b", "broker_name"),
    "1099_b.lots": ("form1099_bs", "lots", "1099_b", "broker_name"),
    "1099_misc": ("form1099_miscs", None, "1099_misc", "payer_name"),
    "1099_misc.state_rows": ("form1099_miscs", "state_rows", "1099_misc", "payer_name"),
    "1099_oid": ("form1099_oids", None, "1099_oid", "payer_name"),
    "1099_oid.state_rows": ("form1099_oids", "state_rows", "1099_oid", "payer_name"),
    "1099_sa": ("form1099_sas", None, "1099_sa", "trustee_name"),
    "ssa_1099": ("ssa1099s", None, "ssa_1099", "id"),
    "1098": ("form1098s", None, "1098", "lender_name"),
    "1098_e": ("form1098_es", None, "1098_e", "lender_name"),
    "1098_t": ("form1098_ts", None, "1098_t", "institution_name"),
    "1095_a": ("form1095_as", None, "1095_a", "marketplace_id"),
}

_DOC_DISPLAY_PREFIX: dict[str, str] = {
    "w2": "W-2",
    "1099_int": "1099-INT",
    "1099_div": "1099-DIV",
    "1099_g": "1099-G",
    "1099_nec": "1099-NEC",
    "1099_r": "1099-R",
    "1099_b": "1099-B",
    "1099_misc": "1099-MISC",
    "1099_oid": "1099-OID",
    "1099_sa": "1099-SA",
    "ssa_1099": "SSA-1099",
    "1098": "1098",
    "1098_e": "1098-E",
    "1098_t": "1098-T",
    "1095_a": "1095-A",
}


def _is_jurisdiction_prefix(prefix: str) -> bool:
    """True if `prefix` is `'federal'` or a 2-letter US state/territory code."""
    return prefix == "federal" or (len(prefix) == 2 and prefix.isascii() and prefix.isalpha())


@dataclass
class CompiledInputs:
    """Facts, choices, elections, rows, provenance, and handled IDs emitted by a TaxPack's intake."""

    jurisdiction: str
    facts: dict[str, Any] = field(default_factory=dict)
    choices: dict[str, Any] = field(default_factory=dict)
    elections: dict[str, bool] = field(default_factory=dict)
    row_inputs: dict[str, list[dict[str, Any]]] = field(default_factory=dict)
    contributions: dict[str, list[SourceContribution]] = field(default_factory=dict)
    handled_input_ids: set[str] = field(default_factory=set)

    def add_money(
        self,
        fact_id: str,
        amount: Money | int,
        contribution: SourceContribution | None = None,
    ) -> None:
        cents = amount.to_int_cents() if isinstance(amount, Money) else int(amount)
        if cents == 0:
            return
        existing = self.facts.get(fact_id)
        current_cents = existing.to_int_cents() if isinstance(existing, Money) else 0
        self.facts[fact_id] = Money(current_cents + cents)
        if contribution is not None:
            self.contributions.setdefault(fact_id, []).append(contribution)

    def set_fact(
        self,
        fact_id: str,
        value: Any,
        contribution: SourceContribution | None = None,
    ) -> None:
        self.facts[fact_id] = value
        if contribution is not None:
            self.contributions.setdefault(fact_id, []).append(contribution)

    def mark_handled(self, *input_ids: str) -> None:
        self.handled_input_ids.update(input_ids)


@dataclass(frozen=True)
class ResolvedInput:
    """Result of pulling a single input ID through `IntakeResolver`."""

    value: Any
    source_kind: Literal["binding", "input_rule", "unbound"]
    provenance: tuple[SourceContribution, ...] = ()


def _intake_date(*args: Any) -> Date:
    if len(args) == 1:
        val = args[0]
        if isinstance(val, Date):
            return val
        if isinstance(val, str):
            return Date.fromisoformat(val)
    if len(args) == 3:
        return Date(int(args[0]), int(args[1]), int(args[2]))
    raise TypeError("date() expects an ISO string, date, or (year, month, day)")


def _serialize_filer(filer: Filer) -> dict[str, Any]:
    return {
        "id": filer.id,
        "first_name": filer.first_name,
        "middle_initial": filer.middle_initial,
        "last_name": filer.last_name,
        "suffix": filer.suffix,
        "date_of_birth": filer.date_of_birth,
        "tin_formatted": filer.tin.formatted,
        "tin_normalized": filer.tin.normalized,
        "tin_type": filer.tin.type.value,
        "is_blind": filer.is_blind,
        "can_be_claimed_as_dependent": filer.can_be_claimed_as_dependent,
        "occupation": filer.occupation,
    }


def serialize_return_for_intake(model: TaxReturnInput) -> dict[str, Any]:
    """Build a pure-data, Money-typed dictionary view of `TaxReturnInput` for intake evaluation."""
    fed_routing = (
        model.manual_facts.get("federal.direct_deposit_routing_number")
        or model.manual_facts.get("direct_deposit_routing_number")
        or None
    )
    fed_account = (
        model.manual_facts.get("federal.direct_deposit_account_number")
        or model.manual_facts.get("direct_deposit_account_number")
        or None
    )
    fed_acct_type = (
        model.manual_choices.get("federal.direct_deposit_account_type")
        or model.manual_choices.get("direct_deposit_account_type")
        or None
    )
    return {
        "tax_year": model.tax_year,
        "filing_status": model.filing_status.value if model.filing_status is not None else None,
        "primary_filer": _serialize_filer(model.primary_filer),
        "spouse": _serialize_filer(model.spouse) if model.spouse is not None else None,
        "direct_deposit": (
            {
                "routing_number": str(fed_routing) if fed_routing else None,
                "account_number": str(fed_account) if fed_account else None,
                "account_type": str(fed_acct_type) if fed_acct_type else None,
            }
            if (fed_routing or fed_account or fed_acct_type)
            else None
        ),
        "manual_facts": dict(model.manual_facts),
        "manual_choices": dict(model.manual_choices),
        "address": (
            {
                "line1": model.address.line1,
                "line2": model.address.line2,
                "city": model.address.city,
                "state": model.address.state,
                "postal_code": model.address.postal_code,
            }
            if model.address is not None
            else None
        ),
        "dependents": [
            {
                "id": dep.id,
                "first_name": dep.first_name,
                "last_name": dep.last_name,
                "date_of_birth": dep.date_of_birth,
                "relationship": dep.relationship,
                "months_lived_with_taxpayer": dep.months_lived_with_taxpayer,
                "tin_formatted": dep.tin.formatted if dep.tin is not None else None,
                "tin_normalized": dep.tin.normalized if dep.tin is not None else None,
                "tin_type": dep.tin.type.value if dep.tin is not None else "unknown",
                "is_student": dep.is_student,
                "is_disabled": dep.is_disabled,
            }
            for dep in model.dependents
            # Keep invalid entries editable, but exclude them from all counts and
            # indexed PDF slots. validate_return blocks filing until corrected.
            if dep.date_of_birth.year <= model.tax_year
        ],
        "state_residencies": [
            {
                "state": r.state,
                "status": r.status.value,
                "start_date": r.start_date,
                "end_date": r.end_date,
            }
            for r in model.state_residencies
        ],
        "w2s": [
            {
                "id": w2.id,
                "filer_id": w2.filer_id,
                "employer_name": w2.employer_name,
                "employer_ein": w2.employer_ein,
                "box1_wages": Money(w2.box1_wages),
                "box2_federal_income_tax_withheld": Money(w2.box2_federal_income_tax_withheld),
                "box3_social_security_wages": Money(w2.box3_social_security_wages),
                "box4_social_security_tax_withheld": Money(w2.box4_social_security_tax_withheld),
                "box5_medicare_wages": (
                    Money(w2.box5_medicare_wages) if w2.box5_medicare_wages is not None else None
                ),
                "box6_medicare_tax_withheld": Money(w2.box6_medicare_tax_withheld),
                "box10_dependent_care_benefits": Money(w2.box10_dependent_care_benefits),
                "box12_codes": list(w2.box12_codes),
                "box12_items": [
                    {"code": item.code, "amount": Money(item.amount)} for item in w2.box12_items
                ],
                "box13_statutory_employee": w2.box13_statutory_employee,
                "box13_retirement_plan": w2.box13_retirement_plan,
                "box13_third_party_sick_pay": w2.box13_third_party_sick_pay,
                "box14_items": [
                    {"label": item.label, "amount": Money(item.amount)} for item in w2.box14_items
                ],
                "state_rows": [
                    {
                        "state": row.state,
                        "employer_state_id": row.employer_state_id,
                        "box16_state_wages": Money(row.box16_state_wages),
                        "box17_state_income_tax": Money(row.box17_state_income_tax),
                        "box18_local_wages": Money(row.box18_local_wages),
                        "box19_local_income_tax": Money(row.box19_local_income_tax),
                        "box20_locality_name": row.box20_locality_name,
                    }
                    for row in w2.state_rows
                ],
            }
            for w2 in model.w2s
        ],
        "form1099_ints": [
            {
                "id": f.id,
                "recipient_filer_id": f.recipient_filer_id,
                "payer_name": f.payer_name,
                "box1_interest_income": Money(f.box1_interest_income),
                "box2_early_withdrawal_penalty": Money(f.box2_early_withdrawal_penalty),
                "box3_us_savings_bonds_interest": Money(f.box3_us_savings_bonds_interest),
                "box4_federal_income_tax_withheld": Money(f.box4_federal_income_tax_withheld),
                "box6_foreign_tax_paid": Money(f.box6_foreign_tax_paid),
                "box8_tax_exempt_interest": Money(f.box8_tax_exempt_interest),
                "state_rows": [
                    {
                        "state": r.state,
                        "state_income": Money(r.state_income),
                        "state_tax_withheld": Money(r.state_tax_withheld),
                    }
                    for r in f.state_rows
                ],
            }
            for f in model.form1099_ints
        ],
        "form1099_divs": [
            {
                "id": f.id,
                "recipient_filer_id": f.recipient_filer_id,
                "payer_name": f.payer_name,
                "box1a_ordinary_dividends": Money(f.box1a_ordinary_dividends),
                "box1b_qualified_dividends": Money(f.box1b_qualified_dividends),
                "box2a_capital_gain_distributions": Money(f.box2a_capital_gain_distributions),
                "box3_nondividend_distributions": Money(f.box3_nondividend_distributions),
                "box4_federal_income_tax_withheld": Money(f.box4_federal_income_tax_withheld),
                "box5_section_199a_dividends": Money(f.box5_section_199a_dividends),
                "box7_foreign_tax_paid": Money(f.box7_foreign_tax_paid),
                "box12_exempt_interest_dividends": Money(f.box12_exempt_interest_dividends),
                "state_rows": [
                    {
                        "state": r.state,
                        "state_income": Money(r.state_income),
                        "state_tax_withheld": Money(r.state_tax_withheld),
                    }
                    for r in f.state_rows
                ],
            }
            for f in model.form1099_divs
        ],
        "form1099_bs": [
            {
                "id": f.id,
                "recipient_filer_id": f.recipient_filer_id,
                "broker_name": f.broker_name,
                "federal_income_tax_withheld": Money(f.federal_income_tax_withheld),
                "lots": [
                    {
                        "description": lot.description,
                        "date_acquired": lot.date_acquired,
                        "date_sold": lot.date_sold,
                        "proceeds": Money(lot.proceeds),
                        "cost_basis": Money(lot.cost_basis),
                        "adjustment_code": lot.adjustment_code,
                        "adjustment_amount": Money(lot.adjustment_amount),
                        "term": lot.term,
                        "basis_reported_to_irs": lot.basis_reported_to_irs,
                    }
                    for lot in f.lots
                ],
            }
            for f in model.form1099_bs
        ],
        "form1099_necs": [
            {
                "id": f.id,
                "recipient_filer_id": f.recipient_filer_id,
                "payer_name": f.payer_name,
                "payer_tin": f.payer_tin,
                "box1_nonemployee_compensation": Money(f.box1_nonemployee_compensation),
                "box4_federal_income_tax_withheld": Money(f.box4_federal_income_tax_withheld),
                "state_rows": [
                    {
                        "state": r.state,
                        "state_income": Money(r.state_income),
                        "state_tax_withheld": Money(r.state_tax_withheld),
                    }
                    for r in f.state_rows
                ],
            }
            for f in model.form1099_necs
        ],
        "form1099_rs": [
            {
                "id": f.id,
                "recipient_filer_id": f.recipient_filer_id,
                "payer_name": f.payer_name,
                "box1_gross_distribution": Money(f.box1_gross_distribution),
                "box2a_taxable_amount": (
                    Money(f.box2a_taxable_amount) if f.box2a_taxable_amount is not None else None
                ),
                "box4_federal_income_tax_withheld": Money(f.box4_federal_income_tax_withheld),
                "box7_distribution_code": f.box7_distribution_code,
                "ira_sep_simple": f.ira_sep_simple,
                "state_rows": [
                    {
                        "state": r.state,
                        "state_income": Money(r.state_income),
                        "state_tax_withheld": Money(r.state_tax_withheld),
                    }
                    for r in f.state_rows
                ],
            }
            for f in model.form1099_rs
        ],
        "form1099_gs": [
            {
                "id": f.id,
                "recipient_filer_id": f.recipient_filer_id,
                "payer_name": f.payer_name,
                "box1_unemployment_compensation": Money(f.box1_unemployment_compensation),
                "box2_state_local_income_tax_refunds": Money(f.box2_state_local_income_tax_refunds),
                "box4_federal_income_tax_withheld": Money(f.box4_federal_income_tax_withheld),
                "state_rows": [
                    {
                        "state": r.state,
                        "state_income": Money(r.state_income),
                        "state_tax_withheld": Money(r.state_tax_withheld),
                    }
                    for r in f.state_rows
                ],
            }
            for f in model.form1099_gs
        ],
        "form1098s": [
            {
                "id": f.id,
                "recipient_filer_id": f.recipient_filer_id,
                "lender_name": f.lender_name,
                "box1_mortgage_interest_received": Money(f.box1_mortgage_interest_received),
                "box5_mortgage_insurance_premiums": Money(f.box5_mortgage_insurance_premiums),
                "box6_points_paid": Money(f.box6_points_paid),
                "box10_property_taxes": Money(f.box10_property_taxes),
            }
            for f in model.form1098s
        ],
        "form1098_es": [
            {
                "id": f.id,
                "recipient_filer_id": f.recipient_filer_id,
                "lender_name": f.lender_name,
                "box1_student_loan_interest_received": Money(f.box1_student_loan_interest_received),
            }
            for f in model.form1098_es
        ],
        "form1098_ts": [
            {
                "id": f.id,
                "recipient_filer_id": f.recipient_filer_id,
                "institution_name": f.institution_name,
                "box1_payments_received": Money(f.box1_payments_received),
                "box5_scholarships_or_grants": Money(f.box5_scholarships_or_grants),
            }
            for f in model.form1098_ts
        ],
        "form1099_miscs": [
            {
                "id": f.id,
                "recipient_filer_id": f.recipient_filer_id,
                "payer_name": f.payer_name,
                "box1_rents": Money(f.box1_rents),
                "box2_royalties": Money(f.box2_royalties),
                "box3_other_income": Money(f.box3_other_income),
                "box4_federal_income_tax_withheld": Money(f.box4_federal_income_tax_withheld),
                "box8_substitute_payments": Money(f.box8_substitute_payments),
                "state_rows": [
                    {
                        "state": r.state,
                        "state_income": Money(r.state_income),
                        "state_tax_withheld": Money(r.state_tax_withheld),
                    }
                    for r in f.state_rows
                ],
            }
            for f in model.form1099_miscs
        ],
        "form1099_oids": [
            {
                "id": f.id,
                "recipient_filer_id": f.recipient_filer_id,
                "payer_name": f.payer_name,
                "box1_original_issue_discount": Money(f.box1_original_issue_discount),
                "box2_other_periodic_interest": Money(f.box2_other_periodic_interest),
                "box4_federal_income_tax_withheld": Money(f.box4_federal_income_tax_withheld),
                "box8_oid_on_us_treasury": Money(f.box8_oid_on_us_treasury),
                "box11_tax_exempt_oid": Money(f.box11_tax_exempt_oid),
                "state_rows": [
                    {
                        "state": r.state,
                        "state_income": Money(r.state_income),
                        "state_tax_withheld": Money(r.state_tax_withheld),
                    }
                    for r in f.state_rows
                ],
            }
            for f in model.form1099_oids
        ],
        "form1099_sas": [
            {
                "id": f.id,
                "recipient_filer_id": f.recipient_filer_id,
                "trustee_name": f.trustee_name,
                "box1_gross_distribution": Money(f.box1_gross_distribution),
                "box2_earnings_on_excess_contributions": Money(
                    f.box2_earnings_on_excess_contributions
                ),
                "box3_distribution_code": f.box3_distribution_code,
            }
            for f in model.form1099_sas
        ],
        "ssa1099s": [
            {
                "id": f.id,
                "recipient_filer_id": f.recipient_filer_id,
                "box3_benefits_paid": Money(f.box3_benefits_paid),
                "box4_benefits_repaid": Money(f.box4_benefits_repaid),
                "box5_net_benefits": Money(f.box5_net_benefits),
                "box6_voluntary_federal_tax_withheld": Money(
                    f.box6_voluntary_federal_tax_withheld
                ),
            }
            for f in model.ssa1099s
        ],
        "form1095_as": [
            {
                "id": f.id,
                "recipient_filer_id": f.recipient_filer_id,
                "marketplace_id": f.marketplace_id,
                "annual_enrollment_premiums": Money(f.annual_enrollment_premiums),
                "annual_slcsp_premium": Money(f.annual_slcsp_premium),
                "annual_advance_ptc": Money(f.annual_advance_ptc),
            }
            for f in model.form1095_as
        ],
    }


def _as_money(val: Any) -> Money:
    if isinstance(val, Money):
        return val
    if val is None or isinstance(val, bool):
        return Money(Decimal(0))
    if isinstance(val, (int, Decimal)):
        return Money(Decimal(val))
    return Money(Decimal(str(val)))


def _state_residency_entry(ret: Mapping[str, Any], state_code: str) -> Mapping[str, Any] | None:
    target = state_code.upper()
    for entry in ret.get("state_residencies") or ():
        if isinstance(entry, Mapping) and str(entry.get("state") or "").upper() == target:
            return entry
    return None


def _state_residency_status(ret: Mapping[str, Any], state_code: str) -> str | None:
    entry = _state_residency_entry(ret, state_code)
    if entry is not None:
        return str(entry.get("status") or "full_year")
    addr = ret.get("address")
    if isinstance(addr, Mapping) and str(addr.get("state") or "").upper() == state_code.upper():
        return "full_year"
    return None


def _row_matches_where(
    ret: Mapping[str, Any],
    doc_kind: str,
    parent: Mapping[str, Any],
    row: Mapping[str, Any],
    where: Mapping[str, bool | str],
) -> bool:
    for key, expected in where.items():
        if key == "state":
            if str(row.get("state") or "").upper() != str(expected).upper():
                return False
        elif key == "code":
            if str(row.get("code") or "").upper() != str(expected).upper():
                return False
        elif key == "distribution_code_contains":
            raw_code = str(row.get("box7_distribution_code") or "").upper()
            if str(expected).upper() not in raw_code:
                return False
        elif key == "owner":
            owner_id = parent.get("filer_id") or parent.get("recipient_filer_id")
            spouse = ret.get("spouse")
            spouse_id = spouse.get("id") if isinstance(spouse, Mapping) else None
            is_spouse = spouse_id is not None and owner_id == spouse_id
            if expected == "spouse" and not is_spouse:
                return False
            if expected == "primary" and is_spouse:
                return False
        elif key == "term":
            raw_term = str(row.get("term") or "").lower()
            if expected == "short" and not raw_term.startswith("short"):
                return False
            if expected == "long" and not raw_term.startswith("long"):
                return False
        elif key == "has_adjustment":
            adj = _as_money(row.get("adjustment_amount"))
            has_adj = adj != Money(Decimal(0)) or bool(row.get("adjustment_code"))
            if bool(expected) != has_adj:
                return False
        else:
            actual = row.get(key) if key in row else parent.get(key)
            if actual != expected:
                return False
    del doc_kind
    return True


def _compute_row_amount(row: Mapping[str, Any], source: DocumentSumSource) -> Money:
    if source.expr in {"positive_gain", "positive_loss", "net_gain"}:
        proceeds = _as_money(row.get("proceeds"))
        basis = _as_money(row.get("cost_basis"))
        adj = _as_money(row.get("adjustment_amount"))
        gain = proceeds - basis + adj
        if source.expr == "positive_gain":
            return max(Money(Decimal(0)), gain)
        if source.expr == "positive_loss":
            return max(Money(Decimal(0)), Money(Decimal(0)) - gain)
        return gain

    if not source.fields:
        return Money(Decimal(0))

    if len(source.fields) == 1 and source.fallback_field is not None:
        primary_val = row.get(source.fields[0])
        if primary_val is None:
            return _as_money(row.get(source.fallback_field))
        return _as_money(primary_val)

    total = Money(Decimal(0))
    for fname in source.fields:
        total = total + _as_money(row.get(fname))
    return total


def _extract_source_rows(
    ret: Mapping[str, Any],
    source: DocumentSumSource,
) -> list[tuple[Money, SourceContribution]]:
    ret_key, sub_key, doc_type, name_field = _DOC_COLLECTION_KEY[source.doc]
    display_prefix = _DOC_DISPLAY_PREFIX[doc_type]
    docs = ret.get(ret_key) or ()
    results: list[tuple[Money, SourceContribution]] = []

    for doc in docs:
        doc_id = str(doc.get("id") or "")
        entity_name = str(doc.get(name_field) or "")
        if sub_key is None:
            if not _row_matches_where(ret, source.doc, doc, doc, source.where):
                continue
            amt = _compute_row_amount(doc, source)
            tag = SourceContribution(
                doc_type=doc_type,
                doc_id=doc_id,
                label=f"{display_prefix} ({entity_name}) {source.label}",
                amount_cents=amt.to_int_cents(),
            )
            results.append((amt, tag))
        else:
            sub_rows = doc.get(sub_key) or ()
            matched_sub = [
                row
                for row in sub_rows
                if _row_matches_where(ret, source.doc, doc, row, source.where)
            ]
            matched_rows: list[tuple[Money, SourceContribution]] = []
            for row in matched_sub:
                amt = _compute_row_amount(row, source)
                desc = str(row.get("description") or "")
                suffix = f"{desc} {source.label}".strip() if desc else source.label
                tag = SourceContribution(
                    doc_type=doc_type,
                    doc_id=doc_id,
                    label=f"{display_prefix} ({entity_name}) {suffix}",
                    amount_cents=amt.to_int_cents(),
                )
                matched_rows.append((amt, tag))

            has_nonzero_matched = any(amt != Money(Decimal(0)) for amt, _ in matched_rows)
            if has_nonzero_matched:
                results.extend(matched_rows)
            elif source.fallback_when_full_year_field and "state" in source.where:
                st = str(source.where["state"]).upper()
                if _state_residency_status(ret, st) == "full_year":
                    amt = _as_money(doc.get(source.fallback_when_full_year_field))
                    if amt != Money(Decimal(0)):
                        tag = SourceContribution(
                            doc_type=doc_type,
                            doc_id=doc_id,
                            label=f"{display_prefix} ({entity_name}) {source.label} ({st} resident default)",
                            amount_cents=amt.to_int_cents(),
                        )
                        results.append((amt, tag))
                    elif matched_rows:
                        results.extend(matched_rows)
                elif matched_rows:
                    results.extend(matched_rows)
            elif matched_rows:
                results.extend(matched_rows)
    return results


_INPUT_RULE_CACHE: dict[
    tuple[Path, str], tuple[LoadedTaxPack, dict[str, Callable[..., Any]]]
] = {}


def _compile_input_rules(pack: LoadedTaxPack) -> dict[str, Callable[..., Any]]:
    if not pack.input_rules_source:
        return {}
    key = (pack.root_dir, pack.manifest.pack_version)
    cached = _INPUT_RULE_CACHE.get(key)
    if cached is not None and cached[0] is pack:
        return cached[1]

    compiled: dict[str, Callable[..., Any]] = {}

    def _input_rule(
        *, target: str, type: str
    ) -> Callable[[Callable[..., Any]], Callable[..., Any]]:
        del type

        def decorator(fn: Callable[..., Any]) -> Callable[..., Any]:
            compiled[target] = fn
            return fn

        return decorator

    def _source(
        doc_type: str,
        doc_id: str,
        label: str,
        amount: Money | int | None = None,
    ) -> SourceContribution:
        cents = (
            amount.to_int_cents()
            if isinstance(amount, Money)
            else (int(amount) if amount is not None else None)
        )
        return SourceContribution(doc_type=doc_type, doc_id=doc_id, label=label, amount_cents=cents)

    env: dict[str, Any] = {
        "input_rule": _input_rule,
        "source": _source,
        "value": lambda val, provenance=(), evidence=(): ("value", val, tuple(provenance)),
        "no_value": lambda evidence=(): ("no_value", None, ()),
        "dollars": dsl_dollars,
        "cents": dsl_cents,
        "round_dollars": dsl_round_dollars,
        "date": _intake_date,
        "whole_number": int,
        "Money": Money,
        "Decimal": Decimal,
    }
    exec_sandboxed_module(
        pack.input_rules_source,
        filename=str(pack.input_rules_path or f"{pack.pack_key}/input-rules.py"),
        env=env,
    )
    _INPUT_RULE_CACHE[key] = (pack, compiled)
    return compiled


class IntakeResolver:
    """Pull-based evaluator for declarative `intake-bindings.json` + optional `@input_rule`s."""

    def __init__(
        self,
        artifact: IntakeBindingsArtifact,
        ret: Mapping[str, Any],
        federal: Mapping[str, Any] | None = None,
        *,
        input_rules: Mapping[str, Callable[..., Any]] | None = None,
    ) -> None:
        self.artifact = artifact
        self.ret = ret
        self.federal = federal or {}
        self._input_rules = dict(input_rules or {})
        self._indexed_lookup: dict[str, tuple[IndexedIntakeBinding, int]] = {}
        for idx_binding in artifact.indexed_bindings:
            for slot_idx, slot_target in enumerate(idx_binding.slot_targets):
                self._indexed_lookup[slot_target] = (idx_binding, slot_idx)
        self._cache: dict[str, ResolvedInput] = {}

    def bound_target_ids(self) -> set[str]:
        ids = {
            tid
            for tid, binding in self.artifact.bindings.items()
            if not isinstance(binding, UserQuestionIntakeBinding)
        }
        ids.update(self._indexed_lookup)
        ids.update(self._input_rules)
        return ids

    def resolve(self, target_id: str) -> ResolvedInput:
        cached = self._cache.get(target_id)
        if cached is not None:
            return cached
        result = self._resolve_uncached(target_id)
        self._cache[target_id] = result
        return result

    def _resolve_uncached(self, target_id: str) -> ResolvedInput:
        if target_id in self._input_rules:
            fn = self._input_rules[target_id]
            out = fn(self.ret, self.federal)
            if isinstance(out, tuple) and len(out) >= 2 and out[0] == "value":
                prov = tuple(out[2]) if len(out) >= 3 else ()
                return ResolvedInput(value=out[1], source_kind="input_rule", provenance=prov)
            return ResolvedInput(value=None, source_kind="input_rule")

        if target_id in self._indexed_lookup:
            idx_binding, slot_idx = self._indexed_lookup[target_id]
            return self._eval_indexed(idx_binding, slot_idx)

        binding = self.artifact.bindings.get(target_id)
        if binding is None or isinstance(
            binding, (UserQuestionIntakeBinding, InputRuleIntakeBinding)
        ):
            return ResolvedInput(value=None, source_kind="unbound")

        return self._eval_scalar(binding)

    def _resolve_path(self, path: str) -> tuple[Any, str]:
        if path.startswith("federal.semantic_values."):
            sem_key = path.removeprefix("federal.semantic_values.")
            sems = self.federal.get("semantic_values")
            if isinstance(sems, Mapping):
                return sems.get(sem_key), "federal"
            return None, "federal"

        if path.startswith("state_residency."):
            st = path.split(".", 1)[1]
            return _state_residency_status(self.ret, st), st
        if path.startswith("state_residency_start."):
            st = path.split(".", 1)[1]
            entry = _state_residency_entry(self.ret, st)
            return (entry.get("start_date") if entry is not None else None), st
        if path.startswith("state_residency_end."):
            st = path.split(".", 1)[1]
            entry = _state_residency_entry(self.ret, st)
            return (entry.get("end_date") if entry is not None else None), st

        cur: Any = self.ret
        doc_id = "profile"
        for idx, part in enumerate(path.split(".")):
            if not isinstance(cur, Mapping):
                return None, doc_id
            cur = cur.get(part)
            if idx == 0 and isinstance(cur, Mapping) and cur.get("id"):
                doc_id = str(cur["id"])
        return cur, doc_id

    def _eval_scalar(self, binding: ScalarIntakeBinding) -> ResolvedInput:
        if isinstance(binding, ConstIntakeBinding):
            if binding.when_present == "address" and self.ret.get("address") is None:
                return ResolvedInput(value=None, source_kind="binding")
            if binding.when_present == "spouse" and self.ret.get("spouse") is None:
                return ResolvedInput(value=None, source_kind="binding")
            return ResolvedInput(value=binding.value, source_kind="binding")

        if isinstance(binding, FieldIntakeBinding):
            if binding.when_present == "spouse" and self.ret.get("spouse") is None:
                return ResolvedInput(value=None, source_kind="binding")
            if (
                binding.when_filing_status is not None
                and str(self.ret.get("filing_status") or "") != binding.when_filing_status
            ):
                return ResolvedInput(value=None, source_kind="binding")
            raw, doc_id = self._resolve_path(binding.path)
            if raw is None:
                return ResolvedInput(value=None, source_kind="binding")
            val: Any
            if binding.transform == "identity":
                val = raw
            elif binding.transform == "nonempty_str":
                val = raw if raw else None
            elif binding.transform == "first_and_middle":
                if not isinstance(raw, Mapping):
                    return ResolvedInput(value=None, source_kind="binding")
                first = str(raw.get("first_name") or "")
                mid = str(raw.get("middle_initial") or "")
                val = f"{first} {mid}" if mid else first
            elif binding.transform == "full_name":
                if not isinstance(raw, Mapping):
                    return ResolvedInput(value=None, source_kind="binding")
                first = str(raw.get("first_name") or "")
                mid = str(raw.get("middle_initial") or "")
                last = str(raw.get("last_name") or "")
                first_mid = f"{first} {mid}" if mid else first
                val = f"{first_mid} {last}".strip()
            elif binding.transform == "first_4_letters":
                letters = "".join(ch for ch in str(raw) if ch.isalpha())
                val = letters[:4].upper() if letters else None
            elif binding.transform == "valid_ssn":
                if not isinstance(raw, Mapping):
                    return ResolvedInput(value=None, source_kind="binding")
                tin_norm = str(raw.get("tin_normalized") or "")
                val = raw.get("tin_type") == "ssn" and len(tin_norm) == 9
            elif binding.transform == "date_month_2digit":
                dt = Date.fromisoformat(raw) if isinstance(raw, str) else raw
                val = f"{dt.month:02d}"
            elif binding.transform == "date_day_2digit":
                dt = Date.fromisoformat(raw) if isinstance(raw, str) else raw
                val = f"{dt.day:02d}"
            elif binding.transform == "date_year_4digit":
                dt = Date.fromisoformat(raw) if isinstance(raw, str) else raw
                val = f"{dt.year:04d}"
            elif binding.transform == "equals_head_of_household":
                val = str(raw) == "head_of_household"
            elif binding.transform == "is_negative":
                val = _as_money(raw) < Money(Decimal(0))
            elif binding.transform == "boolean_to_yes_no":
                val = "yes" if bool(raw) else "no"
            elif binding.transform == "is_full_year_resident":
                val = str(raw) == "full_year"
            elif binding.transform == "is_full_year_resident_yes_no":
                val = "yes" if str(raw) == "full_year" else "no"
            elif binding.transform == "is_part_year_resident":
                val = str(raw) == "part_year"
            elif binding.transform == "is_nonresident":
                val = str(raw) == "nonresident"
            elif binding.transform == "is_nonresident_or_part_year":
                val = str(raw) in {"nonresident", "part_year"}
            else:
                val = raw

            if val is None:
                return ResolvedInput(value=None, source_kind="binding")
            tag = SourceContribution(
                doc_type=binding.source_doc_type,
                doc_id=doc_id,
                label=binding.source_label,
                amount_cents=val.to_int_cents() if isinstance(val, Money) else None,
            )
            return ResolvedInput(value=val, source_kind="binding", provenance=(tag,))

        if isinstance(binding, MapChoiceIntakeBinding):
            if binding.when_present == "spouse" and self.ret.get("spouse") is None:
                return ResolvedInput(value=None, source_kind="binding")
            raw, _ = self._resolve_path(binding.path)
            if raw is None:
                return ResolvedInput(value=binding.default, source_kind="binding")
            raw_str = str(raw)
            if (
                binding.dependent_single_override is not None
                and raw_str == "single"
                and bool((self.ret.get("primary_filer") or {}).get("can_be_claimed_as_dependent"))
            ):
                return ResolvedInput(
                    value=binding.dependent_single_override, source_kind="binding"
                )
            mapped = binding.mapping.get(raw_str, binding.default)
            return ResolvedInput(value=mapped, source_kind="binding")

        if isinstance(binding, FilingStatusDiffersIntakeBinding):
            raw_status = self.ret.get("filing_status")
            if raw_status is None:
                return ResolvedInput(value=False, source_kind="binding")
            mapped = binding.mapping.get(str(raw_status), str(raw_status))
            return ResolvedInput(value=(mapped != str(raw_status)), source_kind="binding")

        if isinstance(binding, CountIntakeBinding):
            deps = self.ret.get("dependents") or ()
            cnt = len(deps)
            out: Any = cnt > binding.gt if binding.gt is not None else cnt
            if binding.as_yes_no:
                out = "yes" if bool(out) else "no"
            return ResolvedInput(value=out, source_kind="binding")

        if isinstance(binding, SumIntakeBinding):
            total = Money(Decimal(0))
            tags: list[SourceContribution] = []
            matched_any = False
            for src in binding.sources:
                for amt, tag in _extract_source_rows(self.ret, src):
                    matched_any = True
                    if amt != Money(Decimal(0)):
                        total = total + amt
                        tags.append(tag)
            if not tags:
                if binding.default_zero or (binding.emit_zero_if_matched and matched_any):
                    val_zero: Any = 0 if binding.split_part is not None else Money(Decimal(0))
                    return ResolvedInput(value=val_zero, source_kind="binding")
                return ResolvedInput(value=None, source_kind="binding")
            if binding.abs_value:
                total = Money(abs(total.cents))
            if binding.split_part == "dollars":
                whole_cents = int(total.cents)
                whole_dollars = (
                    -(abs(whole_cents) // 100) if whole_cents < 0 else (whole_cents // 100)
                )
                return ResolvedInput(
                    value=whole_dollars, source_kind="binding", provenance=tuple(tags)
                )
            if binding.split_part == "cents":
                return ResolvedInput(
                    value=abs(int(total.cents)) % 100, source_kind="binding", provenance=tuple(tags)
                )
            return ResolvedInput(value=total, source_kind="binding", provenance=tuple(tags))

        if isinstance(binding, ExistsIntakeBinding):
            total = Money(Decimal(0))
            matched_any = False
            tags = []
            for src in binding.sources:
                for amt, tag in _extract_source_rows(self.ret, src):
                    matched_any = True
                    total = total + amt
                    if amt != Money(Decimal(0)):
                        tags.append(tag)
            if binding.lt_sum is not None:
                if not matched_any:
                    return ResolvedInput(value=binding.default, source_kind="binding")
                return ResolvedInput(
                    value=(total < Money(Decimal(binding.lt_sum) * Decimal(100))),
                    source_kind="binding",
                    provenance=tuple(tags),
                )
            if binding.gt_amount is not None:
                return ResolvedInput(
                    value=(total > Money(Decimal(binding.gt_amount) * Decimal(100))),
                    source_kind="binding",
                    provenance=tuple(tags),
                )
            return ResolvedInput(
                value=(matched_any or binding.default),
                source_kind="binding",
                provenance=tuple(tags),
            )

        if isinstance(binding, ChoiceIfExistsIntakeBinding):
            tags = []
            matched = False
            for src in binding.sources:
                for amt, tag in _extract_source_rows(self.ret, src):
                    if amt != Money(Decimal(0)) or not src.fields:
                        matched = True
                        tags.append(tag)
            if not matched:
                return ResolvedInput(value=None, source_kind="binding")
            return ResolvedInput(
                value=binding.choice_value, source_kind="binding", provenance=tuple(tags)
            )

        return ResolvedInput(value=None, source_kind="unbound")

    def _eval_indexed(self, binding: IndexedIntakeBinding, slot_idx: int) -> ResolvedInput:
        if binding.doc == "dependents":
            deps = self.ret.get("dependents") or ()
            if slot_idx >= len(deps):
                return ResolvedInput(value=None, source_kind="binding")
            dep = deps[slot_idx]
            dep_id = str(dep.get("id") or f"dependent_{slot_idx + 1}")
            label = f"Dependent {dep.get('first_name') or ''} {dep.get('last_name') or ''}".strip()
            tag = SourceContribution(doc_type="dependent", doc_id=dep_id, label=label)
            months = dep.get("months_lived_with_taxpayer")
            months_int = int(months) if months is not None else 0

            val: Any
            if binding.transform == "identity":
                val = dep.get(binding.field)
                if binding.field == "tin_formatted" and not val:
                    val = None
            elif binding.transform == "first_and_middle":
                first = str(dep.get("first_name") or "")
                mid = str(dep.get("middle_initial") or "")
                val = f"{first} {mid}" if mid else first
            elif binding.transform == "full_name":
                first = str(dep.get("first_name") or "")
                last = str(dep.get("last_name") or "")
                val = f"{first} {last}".strip() or None
            elif binding.transform == "lived_over_half":
                val = months_int > 6
            elif binding.transform == "lived_in_us_over_half":
                if self.ret.get("address") is None:
                    return ResolvedInput(value=None, source_kind="binding")
                val = months_int > 6
            elif binding.transform == "days_in_state":
                val = (months_int * 365 + 6) // 12
            else:
                val = dep.get(binding.field)
            if val is None:
                return ResolvedInput(value=None, source_kind="binding")
            return ResolvedInput(value=val, source_kind="binding", provenance=(tag,))

        if binding.doc == "1099_int":
            items = [
                doc
                for doc in (self.ret.get("form1099_ints") or ())
                if (
                    _as_money(doc.get("box1_interest_income"))
                    + _as_money(doc.get("box3_us_savings_bonds_interest"))
                )
                != Money(Decimal(0))
            ]
            if slot_idx >= len(items):
                return ResolvedInput(value=None, source_kind="binding")
            item = items[slot_idx]
            amt = _as_money(item.get("box1_interest_income")) + _as_money(
                item.get("box3_us_savings_bonds_interest")
            )
            tag = SourceContribution(
                doc_type="1099_int",
                doc_id=str(item.get("id") or ""),
                label=f"1099-INT ({item.get('payer_name') or ''}) Taxable interest",
                amount_cents=amt.to_int_cents(),
            )
            val = amt if binding.transform == "sum_int_taxable" else item.get(binding.field)
            return ResolvedInput(value=val, source_kind="binding", provenance=(tag,))

        if binding.doc == "1099_div":
            items = [
                doc
                for doc in (self.ret.get("form1099_divs") or ())
                if _as_money(doc.get("box1a_ordinary_dividends")) != Money(Decimal(0))
            ]
            if slot_idx >= len(items):
                return ResolvedInput(value=None, source_kind="binding")
            item = items[slot_idx]
            amt = _as_money(item.get("box1a_ordinary_dividends"))
            tag = SourceContribution(
                doc_type="1099_div",
                doc_id=str(item.get("id") or ""),
                label=f"1099-DIV ({item.get('payer_name') or ''}) Box 1a Ordinary dividends",
                amount_cents=amt.to_int_cents(),
            )
            val = amt if binding.field == "box1a_ordinary_dividends" else item.get(binding.field)
            return ResolvedInput(value=val, source_kind="binding", provenance=(tag,))

        if binding.doc == "1098_t":
            items = list(self.ret.get("form1098_ts") or ())
            if slot_idx >= len(items):
                return ResolvedInput(value=None, source_kind="binding")
            item = items[slot_idx]
            val = item.get(binding.field)
            if not val:
                return ResolvedInput(value=None, source_kind="binding")
            tag = SourceContribution(
                doc_type="1098_t",
                doc_id=str(item.get("id") or ""),
                label=f"1098-T ({item.get('institution_name') or ''})",
            )
            return ResolvedInput(value=val, source_kind="binding", provenance=(tag,))

        return ResolvedInput(value=None, source_kind="unbound")


def _apply_scoped_manuals(compiled: CompiledInputs, model: TaxReturnInput, jurisdiction: str) -> None:
    prefix = f"{jurisdiction}."
    for key, val in model.manual_facts.items():
        if val is None:
            continue
        if "." in key and _is_jurisdiction_prefix(key.split(".", 1)[0]):
            if key.startswith(prefix):
                compiled.facts[key[len(prefix) :]] = val
        else:
            compiled.facts[key] = val

    for key, val in model.manual_choices.items():
        if not val:
            continue
        if "." in key and _is_jurisdiction_prefix(key.split(".", 1)[0]):
            if key.startswith(prefix):
                compiled.choices[key[len(prefix) :]] = val
        else:
            compiled.choices[key] = val

    for key, raw_val in model.elections.items():
        if not isinstance(raw_val, bool):
            continue
        if "." in key and _is_jurisdiction_prefix(key.split(".", 1)[0]):
            if key.startswith(prefix):
                compiled.elections[key[len(prefix) :]] = raw_val
        else:
            compiled.elections[key] = raw_val

    for coll, rows in model.manual_rows.items():
        compiled.row_inputs.setdefault(coll, []).extend(dict(r) for r in rows)


def _registry_kinds_and_types_by_target(
    pack: LoadedTaxPack,
) -> tuple[dict[str, set[str]], dict[str, set[str]]]:
    aliases = pack.registry.aliases
    kinds: dict[str, set[str]] = {}
    types: dict[str, set[str]] = {}
    for entry in pack.registry.inputs:
        canon = aliases.get(entry.requirement.id, entry.requirement.id)
        kinds.setdefault(canon, set()).add(entry.requirement.kind)
        types.setdefault(canon, set()).add(entry.requirement.type.value)
    return kinds, types


def _minimal_synthetic_fallback(compiled: CompiledInputs, model: TaxReturnInput) -> None:
    """Minimal fallback ONLY for tiny synthetic test packs that omit `intake-bindings.json`."""
    if model.filing_status is not None:
        compiled.choices["filing_status"] = model.filing_status.value
    for w2 in model.w2s:
        compiled.add_money(
            "wages_salaries_tips",
            w2.box1_wages,
            SourceContribution("w2", w2.id, f"W-2 ({w2.employer_name}) Box 1 Wages", w2.box1_wages),
        )


def run_taxpack_intake(
    pack: LoadedTaxPack,
    model: TaxReturnInput,
    federal_result: JurisdictionEvaluationResult | None = None,
) -> CompiledInputs:
    """Evaluate a TaxPack's declarative `intake-bindings.json` and optional `input-rules.py`."""
    compiled = CompiledInputs(jurisdiction=pack.jurisdiction)
    if pack.intake_bindings is not None:
        ret_data = serialize_return_for_intake(model)
        fed_data: dict[str, Any] = (
            {
                "active_return_form_id": federal_result.active_return_form_id,
                "semantic_values": dict(federal_result.semantic_values),
            }
            if federal_result is not None
            else {}
        )
        input_rules = _compile_input_rules(pack)
        resolver = IntakeResolver(
            pack.intake_bindings,
            ret_data,
            fed_data,
            input_rules=input_rules,
        )
        kinds_by_id, types_by_id = _registry_kinds_and_types_by_target(pack)
        for tid in sorted(resolver.bound_target_ids()):
            compiled.handled_input_ids.add(tid)
            res = resolver.resolve(tid)
            if res.value is None:
                continue
            target_kinds = kinds_by_id.get(tid) or {"fact"}
            target_types = types_by_id.get(tid) or set()
            if "choice" in target_kinds or "choice" in target_types:
                compiled.choices[tid] = res.value
            if "election" in target_kinds and isinstance(res.value, bool):
                compiled.elections[tid] = res.value
            if "fact" in target_kinds or not (target_kinds & {"choice", "election"}):
                compiled.facts[tid] = res.value
            if res.provenance:
                compiled.contributions.setdefault(tid, []).extend(res.provenance)
    else:
        _minimal_synthetic_fallback(compiled, model)

    _apply_scoped_manuals(compiled, model, pack.jurisdiction)
    return compiled
