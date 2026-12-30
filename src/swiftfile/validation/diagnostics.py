"""Jurisdiction-agnostic pre-filing validation diagnostics."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from enum import StrEnum

from swiftfile.engine.intake import CompiledInputs
from swiftfile.engine.money import Money
from swiftfile.engine.runner import JurisdictionEvaluationResult
from swiftfile.flow.interview import build_interview_plan
from swiftfile.model.taxpayer import TaxReturnInput
from swiftfile.taxpack.models import LoadedTaxPack


class DiagnosticSeverity(StrEnum):
    ERROR = "error"
    WARNING = "warning"
    INFO = "info"


@dataclass(frozen=True)
class Diagnostic:
    code: str
    severity: DiagnosticSeverity
    jurisdiction: str
    message: str
    form_id: str | None = None
    field_id: str | None = None


def _total_federal_withholding_cents(model: TaxReturnInput) -> int:
    return (
        sum(w2.box2_federal_income_tax_withheld for w2 in model.w2s)
        + sum(f.box4_federal_income_tax_withheld for f in model.form1099_ints)
        + sum(f.box4_federal_income_tax_withheld for f in model.form1099_divs)
        + sum(f.box4_federal_income_tax_withheld for f in model.form1099_gs)
        + sum(f.box4_federal_income_tax_withheld for f in model.form1099_necs)
        + sum(f.box4_federal_income_tax_withheld for f in model.form1099_rs)
        + sum(f.federal_income_tax_withheld for f in model.form1099_bs)
        + sum(f.box4_federal_income_tax_withheld for f in model.form1099_miscs)
        + sum(f.box4_federal_income_tax_withheld for f in model.form1099_oids)
        + sum(f.box6_voluntary_federal_tax_withheld for f in model.ssa1099s)
    )


def _total_state_withholding_cents(model: TaxReturnInput, state_code: str) -> int:
    target = state_code.upper()
    total: int = sum(
        row.box17_state_income_tax
        for w2 in model.w2s
        for row in w2.state_rows
        if row.state.upper() == target
    )
    for docs in (
        model.form1099_ints,
        model.form1099_divs,
        model.form1099_gs,
        model.form1099_necs,
        model.form1099_rs,
        model.form1099_miscs,
        model.form1099_oids,
    ):
        total += sum(
            row.state_tax_withheld
            for doc in docs
            for row in doc.state_rows
            if row.state.upper() == target
        )
    return total


def validate_return(
    model: TaxReturnInput,
    federal: JurisdictionEvaluationResult,
    states: dict[str, JurisdictionEvaluationResult],
    *,
    packs: Mapping[str, LoadedTaxPack] | None = None,
    compiled_inputs: Mapping[str, CompiledInputs] | None = None,
) -> tuple[Diagnostic, ...]:
    """Run generic, jurisdiction-agnostic pre-filing checks across inputs and evaluated returns."""
    diags: list[Diagnostic] = []

    if model.filing_status is None:
        diags.append(
            Diagnostic(
                code="missing_filing_status",
                severity=DiagnosticSeverity.ERROR,
                jurisdiction="federal",
                message="Filing status must be selected before exporting forms.",
                form_id=federal.active_return_form_id,
            )
        )

    if model.address is None:
        diags.append(
            Diagnostic(
                code="missing_address",
                severity=DiagnosticSeverity.ERROR,
                jurisdiction="federal",
                message="Taxpayer mailing address is required before filing.",
                form_id=federal.active_return_form_id,
            )
        )

    for index, dep in enumerate(model.dependents, start=1):
        if dep.date_of_birth.year > model.tax_year:
            diags.append(
                Diagnostic(
                    code="dependent_born_after_tax_year",
                    severity=DiagnosticSeverity.ERROR,
                    jurisdiction="federal",
                    message=(
                        f"Dependent {index} was born after {model.tax_year} and is excluded "
                        "from calculations. Correct the birth date or remove this dependent."
                    ),
                )
            )

    all_results: list[JurisdictionEvaluationResult] = [federal, *states.values()]
    for res in all_results:
        if res.filing_decision and res.filing_decision.outcome == "not_applicable":
            diags.append(
                Diagnostic(
                    code="inapplicable_return",
                    severity=DiagnosticSeverity.ERROR,
                    jurisdiction=res.jurisdiction,
                    message=res.filing_decision.reason,
                    form_id=res.active_return_form_id,
                )
            )
        for cycle in res.cycles_detected:
            diags.append(
                Diagnostic(
                    code="rule_cycle_detected",
                    severity=DiagnosticSeverity.ERROR,
                    jurisdiction=res.jurisdiction,
                    message=f"Circular rule dependency detected: {' -> '.join(cycle)}",
                )
            )
        for req_stmt in res.required_statements:
            diags.append(
                Diagnostic(
                    code="required_statement",
                    severity=DiagnosticSeverity.INFO,
                    jurisdiction=res.jurisdiction,
                    message=f"Attachment/statement required: {req_stmt}",
                )
            )

    # Generic refund-filing recommendation when withholding > 0 despite not_required outcome
    total_fed_wh = _total_federal_withholding_cents(model)
    if (
        federal.filing_decision is not None
        and federal.filing_decision.outcome == "not_required"
        and total_fed_wh > 0
    ):
        diags.append(
            Diagnostic(
                code="federal_refund_filing_recommended",
                severity=DiagnosticSeverity.WARNING,
                jurisdiction="federal",
                message=(
                    f"You are not legally required to file a federal return, but you had "
                    f"${total_fed_wh / 100:,.2f} in federal tax withheld. Filing is recommended "
                    "to claim your refund."
                ),
                form_id=federal.active_return_form_id,
            )
        )

    for state_code, state_res in sorted(states.items()):
        state_wh = _total_state_withholding_cents(model, state_code)
        if (
            state_res.filing_decision is not None
            and state_res.filing_decision.outcome == "not_required"
            and state_wh > 0
        ):
            diags.append(
                Diagnostic(
                    code=f"{state_code}_refund_filing_recommended",
                    severity=DiagnosticSeverity.WARNING,
                    jurisdiction=state_code,
                    message=(
                        f"You are not legally required to file a {state_code.upper()} return, "
                        f"but you had ${state_wh / 100:,.2f} in {state_code.upper()} tax withheld. "
                        "Filing is recommended to claim your refund."
                    ),
                    form_id=state_res.active_return_form_id,
                )
            )

    # Sanity check: ensure no negative total_tax amounts slip through unexpectedly
    fed_tax = federal.get_semantic("total_tax")
    if isinstance(fed_tax, Money) and fed_tax.cents < 0:
        diags.append(
            Diagnostic(
                code="negative_federal_total_tax",
                severity=DiagnosticSeverity.ERROR,
                jurisdiction="federal",
                message=f"Computed negative federal total tax ({fed_tax}); review input entries.",
                form_id=federal.active_return_form_id,
            )
        )

    # Check unanswered required questions across essentials, in-progress topics, and active forms
    if packs is not None:
        comp_map = compiled_inputs or {}
        for res in all_results:
            pack = packs.get(res.jurisdiction)
            if pack is None:
                continue
            plan = build_interview_plan(
                model,
                res,
                taxpack=pack,
                compiled_inputs=comp_map.get(res.jurisdiction),
                federal_result=federal,
            )
            for step in plan.essentials:
                for item in step.items:
                    if item.required and item.status == "unanswered":
                        diags.append(
                            Diagnostic(
                                code="missing_required_essential",
                                severity=DiagnosticSeverity.WARNING,
                                jurisdiction=res.jurisdiction,
                                message=(
                                    f"Required question not answered ({step.title}): "
                                    f"{item.question or item.id}"
                                ),
                                form_id=res.active_return_form_id,
                                field_id=item.id,
                            )
                        )
            for topic in plan.topics:
                if topic.status != "in_progress":
                    continue
                topic_form_id = topic.related_form_ids[0] if topic.related_form_ids else None
                for step in topic.steps:
                    for item in step.items:
                        if item.required and item.status == "unanswered":
                            diags.append(
                                Diagnostic(
                                    code="missing_required_topic_input",
                                    severity=DiagnosticSeverity.WARNING,
                                    jurisdiction=res.jurisdiction,
                                    message=(
                                        f"Required question not answered in {topic.title}: "
                                        f"{item.question or item.id}"
                                    ),
                                    form_id=topic_form_id,
                                    field_id=item.id,
                                )
                            )
            for group in plan.required_unanswered:
                for item in group.items:
                    if item.status == "unanswered":
                        diags.append(
                            Diagnostic(
                                code="missing_required_form_input",
                                severity=DiagnosticSeverity.WARNING,
                                jurisdiction=res.jurisdiction,
                                message=(
                                    f"{group.form_title}: required question not answered — "
                                    f"{item.question or item.id}"
                                ),
                                form_id=group.form_id,
                                field_id=item.id,
                            )
                        )

    return tuple(diags)
