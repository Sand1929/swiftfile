"""Pre-filing validation diagnostics and smart tax review warnings."""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum

from swiftfile.engine.money import Money
from swiftfile.engine.runner import JurisdictionEvaluationResult
from swiftfile.model.taxpayer import TaxReturnInput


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


def validate_return(
    model: TaxReturnInput,
    federal: JurisdictionEvaluationResult,
    states: dict[str, JurisdictionEvaluationResult],
) -> tuple[Diagnostic, ...]:
    """Run deterministic pre-filing checks across inputs and evaluated returns."""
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

    # Check cycles across all jurisdictions
    all_results: list[JurisdictionEvaluationResult] = [federal, *states.values()]
    for res in all_results:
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

    # Smart tax warning: W-2 Box 12 Code W (employer HSA) without Form 8889 active
    has_box12_w = any(
        (item.code.upper() == "W" and item.amount > 0) for w2 in model.w2s for item in w2.box12_items
    ) or any("W" in w2.box12_codes for w2 in model.w2s)
    if has_box12_w and "federal.form8889" not in federal.active_form_ids:
        diags.append(
            Diagnostic(
                code="hsa_w2_box12_w_missing_8889",
                severity=DiagnosticSeverity.WARNING,
                jurisdiction="federal",
                message=(
                    "A W-2 reports Box 12 Code W (employer HSA contributions). "
                    "Form 8889 is typically required, and California does not conform to "
                    "the federal HSA exclusion (Schedule CA addition may apply)."
                ),
                form_id="federal.form8889",
            )
        )

    # Smart tax warning: Federal not_required to file, but withholding > 0 (refund opportunity)
    total_fed_wh = sum(w2.box2_federal_income_tax_withheld for w2 in model.w2s) + sum(
        f.box4_federal_income_tax_withheld for f in model.form1099_ints
    )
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

    # Smart CA warnings
    ca_res = states.get("ca")
    if ca_res is not None:
        us_treasury = sum(f.box3_us_savings_bonds_interest for f in model.form1099_ints)
        if us_treasury > 0:
            diags.append(
                Diagnostic(
                    code="ca_us_treasury_interest_subtraction",
                    severity=DiagnosticSeverity.WARNING,
                    jurisdiction="ca",
                    message=(
                        f"Form 1099-INT Box 3 includes ${us_treasury / 100:,.2f} in U.S. Savings "
                        "Bond / Treasury interest, which is generally exempt from California tax "
                        "(verify Schedule CA subtraction)."
                    ),
                    form_id="ca.scheduleca540",
                )
            )
        unemployment = sum(f.box1_unemployment_compensation for f in model.form1099_gs)
        if unemployment > 0:
            diags.append(
                Diagnostic(
                    code="ca_unemployment_subtraction",
                    severity=DiagnosticSeverity.WARNING,
                    jurisdiction="ca",
                    message=(
                        f"Form 1099-G includes ${unemployment / 100:,.2f} in unemployment "
                        "compensation, which is nontaxable in California (verify Schedule CA subtraction)."
                    ),
                    form_id="ca.scheduleca540",
                )
            )
        if any(p.id == "had_full_year_health_care_coverage" for p in ca_res.unanswered_prompts):
            diags.append(
                Diagnostic(
                    code="ca_health_coverage_unanswered",
                    severity=DiagnosticSeverity.WARNING,
                    jurisdiction="ca",
                    message=(
                        "Confirm whether your household had full-year health care coverage "
                        "for California Form 540 Line 92 (Individual Shared Responsibility Penalty)."
                    ),
                    form_id=ca_res.active_return_form_id,
                )
            )

        ca_wh = sum(
            row.box17_state_income_tax
            for w2 in model.w2s
            for row in w2.state_rows
            if row.state.upper() == "CA"
        )
        if (
            ca_res.filing_decision is not None
            and ca_res.filing_decision.outcome == "not_required"
            and ca_wh > 0
        ):
            diags.append(
                Diagnostic(
                    code="ca_refund_filing_recommended",
                    severity=DiagnosticSeverity.WARNING,
                    jurisdiction="ca",
                    message=(
                        f"You are not legally required to file a California return, but you had "
                        f"${ca_wh / 100:,.2f} in CA tax withheld. Filing is recommended to claim "
                        "your refund."
                    ),
                    form_id=ca_res.active_return_form_id,
                )
            )

    # Sanity check: ensure no negative tax amounts slip through unexpectedly
    fed_tax = federal.get_semantic("total_tax")
    if isinstance(fed_tax, Money) and fed_tax.cents < 0:
        diags.append(
            Diagnostic(
                code="negative_federal_total_tax",
                severity=DiagnosticSeverity.ERROR,
                jurisdiction="federal",
                message=f"Computed negative federal total tax ({fed_tax}).",
                form_id=federal.active_return_form_id,
            )
        )

    return tuple(diags)
