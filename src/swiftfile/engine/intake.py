"""Sandboxed, tax-law-free executor for TaxPack-owned `intake-rules.py` modules.

Translates raw `TaxReturnInput` source documents into a normalized read-only dict,
runs the TaxPack's SHA-256-verified, AST-sandboxed `intake-rules.py`, and overlays
user manual answers/elections. Zero jurisdiction- or tax-year-specific tax law lives here.
"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass, field
from datetime import date as Date
from decimal import Decimal
from pathlib import Path
from typing import Any

from swiftfile.engine.money import Money, dsl_cents, dsl_dollars, dsl_round_dollars
from swiftfile.engine.runner import JurisdictionEvaluationResult
from swiftfile.engine.sandbox import exec_sandboxed_module
from swiftfile.model.taxpayer import Filer, TaxReturnInput
from swiftfile.taxpack.models import LoadedTaxPack
from swiftfile.trace.models import SourceContribution

_KNOWN_JURISDICTION_PREFIXES = frozenset({"federal", "ca", "ny", "ma", "va", "md"})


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
    """Build a pure-data, Money-typed dictionary view of `TaxReturnInput` for `intake-rules.py`."""
    return {
        "tax_year": model.tax_year,
        "filing_status": model.filing_status.value if model.filing_status is not None else None,
        "primary_filer": _serialize_filer(model.primary_filer),
        "spouse": _serialize_filer(model.spouse) if model.spouse is not None else None,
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
                "box5_medicare_wages": Money(w2.box5_medicare_wages),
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
                "box2a_taxable_amount": Money(f.box2a_taxable_amount),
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
    }


def _apply_scoped_manuals(compiled: CompiledInputs, model: TaxReturnInput, jurisdiction: str) -> None:
    prefix = f"{jurisdiction}."
    for key, val in model.manual_facts.items():
        if "." in key and key.split(".", 1)[0] in _KNOWN_JURISDICTION_PREFIXES:
            if key.startswith(prefix):
                compiled.facts[key[len(prefix) :]] = val
        else:
            compiled.facts[key] = val

    for key, val in model.manual_choices.items():
        if "." in key and key.split(".", 1)[0] in _KNOWN_JURISDICTION_PREFIXES:
            if key.startswith(prefix):
                compiled.choices[key[len(prefix) :]] = val
        else:
            compiled.choices[key] = val

    for key, raw_val in model.elections.items():
        if isinstance(raw_val, bool):
            compiled.elections[key] = raw_val

    for coll, rows in model.manual_rows.items():
        compiled.row_inputs.setdefault(coll, []).extend(dict(r) for r in rows)


_INTAKE_FN_CACHE: dict[tuple[Path, str], tuple[LoadedTaxPack, tuple[Callable[..., Any], ...]]] = {}


def _compile_intake_rules(pack: LoadedTaxPack) -> tuple[Callable[..., Any], ...]:
    key = (pack.root_dir, pack.manifest.pack_version)
    cached = _INTAKE_FN_CACHE.get(key)
    if cached is not None and cached[0] is pack:
        return cached[1]

    if not pack.intake_rules_source:
        return ()

    fns: list[Callable[..., Any]] = []

    def _intake_rule() -> Callable[[Callable[..., Any]], Callable[..., Any]]:
        def decorator(fn: Callable[..., Any]) -> Callable[..., Any]:
            fns.append(fn)
            return fn

        return decorator

    def _source(
        doc_type: str, doc_id: str, label: str, amount: Money | int | None = None
    ) -> SourceContribution:
        cents = (
            amount.to_int_cents()
            if isinstance(amount, Money)
            else (int(amount) if amount is not None else None)
        )
        return SourceContribution(doc_type=doc_type, doc_id=doc_id, label=label, amount_cents=cents)

    def _set_fact(
        ctx: CompiledInputs, fact_id: str, value: Any, src: SourceContribution | None = None
    ) -> None:
        ctx.set_fact(fact_id, value, src)

    def _add_money(
        ctx: CompiledInputs,
        fact_id: str,
        amount: Money | int,
        src: SourceContribution | None = None,
    ) -> None:
        ctx.add_money(fact_id, amount, src)

    def _set_choice(ctx: CompiledInputs, choice_id: str, value: Any) -> None:
        ctx.choices[choice_id] = value

    def _set_election(ctx: CompiledInputs, election_id: str, value: bool) -> None:
        ctx.elections[election_id] = bool(value)

    def _mark_handled(ctx: CompiledInputs, *input_ids: str) -> None:
        ctx.mark_handled(*input_ids)

    env: dict[str, Any] = {
        "intake_rule": _intake_rule,
        "source": _source,
        "set_fact": _set_fact,
        "add_money": _add_money,
        "set_choice": _set_choice,
        "set_election": _set_election,
        "mark_handled": _mark_handled,
        "dollars": dsl_dollars,
        "cents": dsl_cents,
        "round_dollars": dsl_round_dollars,
        "date": _intake_date,
        "Money": Money,
        "Decimal": Decimal,
    }
    exec_sandboxed_module(
        pack.intake_rules_source,
        filename=str(pack.intake_rules_path or f"{pack.pack_key}/intake-rules.py"),
        env=env,
    )
    compiled_tuple = tuple(fns)
    _INTAKE_FN_CACHE[key] = (pack, compiled_tuple)
    return compiled_tuple


def _minimal_legacy_fallback(compiled: CompiledInputs, model: TaxReturnInput) -> None:
    """Minimal fallback ONLY for legacy synthetic packs that omit `intake-rules.py`."""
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
    """Execute a TaxPack's sandboxed `intake-rules.py` against `TaxReturnInput`."""
    compiled = CompiledInputs(jurisdiction=pack.jurisdiction)
    fns = _compile_intake_rules(pack)
    if fns:
        ret_data = serialize_return_for_intake(model)
        fed_data: dict[str, Any] = (
            {
                "active_return_form_id": federal_result.active_return_form_id,
                "semantic_values": dict(federal_result.semantic_values),
            }
            if federal_result is not None
            else {}
        )
        for fn in fns:
            fn(compiled, ret_data, fed_data)
    else:
        _minimal_legacy_fallback(compiled, model)

    _apply_scoped_manuals(compiled, model, pack.jurisdiction)
    return compiled
