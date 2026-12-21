"""Federal-to-California deterministic bridge compiler for TY2025."""

from __future__ import annotations

from swiftfile.compiler.base import CompiledInputs
from swiftfile.compiler.federal import _apply_scoped_manuals
from swiftfile.engine.money import Money
from swiftfile.engine.runner import JurisdictionEvaluationResult
from swiftfile.model.taxpayer import ResidencyStatus, TaxReturnInput
from swiftfile.trace.models import SourceContribution


def compile_ca_inputs(
    model: TaxReturnInput,
    federal_result: JurisdictionEvaluationResult,
) -> CompiledInputs:
    """Compile household, CA source document boxes, and Federal outputs into CA TaxPack facts."""
    compiled = CompiledInputs(jurisdiction="ca")
    primary = model.primary_filer
    profile_src = SourceContribution(doc_type="profile", doc_id=primary.id, label="Taxpayer profile")

    # Residency status
    ca_res = next((r for r in model.state_residencies if r.state == "CA"), None)
    is_full_year = ca_res is None or ca_res.status == ResidencyStatus.FULL_YEAR
    compiled.set_fact("full_year_resident", is_full_year, profile_src)
    compiled.choices["california_filing_form"] = "form_540_or_540nr"

    if model.filing_status is not None:
        compiled.choices["filing_status"] = model.filing_status.value

    # Primary & spouse identity (canonical cross-jurisdiction vocabulary)
    compiled.set_fact("taxpayer_first_name", primary.first_name, profile_src)
    if primary.middle_initial:
        compiled.set_fact("taxpayer.middle_initial", primary.middle_initial, profile_src)
    compiled.set_fact("taxpayer_last_name", primary.last_name, profile_src)
    if primary.suffix:
        compiled.set_fact("taxpayer.suffix", primary.suffix, profile_src)
    compiled.set_fact("taxpayer_ssn", primary.tin.formatted, profile_src)
    compiled.set_fact("taxpayer_date_of_birth", primary.date_of_birth, profile_src)
    compiled.set_fact("taxpayer_is_blind", primary.is_blind, profile_src)
    compiled.set_fact(
        "taxpayer_can_be_claimed_as_dependent", primary.can_be_claimed_as_dependent, profile_src
    )
    compiled.choices["taxpayer_can_be_claimed_as_dependent"] = (
        "yes" if primary.can_be_claimed_as_dependent else "no"
    )

    if model.spouse is not None:
        spouse = model.spouse
        spouse_src = SourceContribution(doc_type="profile", doc_id=spouse.id, label="Spouse profile")
        compiled.set_fact("spouse_first_name", spouse.first_name, spouse_src)
        if spouse.middle_initial:
            compiled.set_fact("spouse.middle_initial", spouse.middle_initial, spouse_src)
        compiled.set_fact("spouse_last_name", spouse.last_name, spouse_src)
        if spouse.suffix:
            compiled.set_fact("spouse.suffix", spouse.suffix, spouse_src)
        compiled.set_fact("spouse_ssn", spouse.tin.formatted, spouse_src)
        compiled.set_fact("spouse_date_of_birth", spouse.date_of_birth, spouse_src)
        compiled.set_fact("spouse_is_blind", spouse.is_blind, spouse_src)
        compiled.set_fact(
            "spouse_can_be_claimed_as_dependent", spouse.can_be_claimed_as_dependent, spouse_src
        )
        compiled.choices["spouse_can_be_claimed_as_dependent"] = (
            "yes" if spouse.can_be_claimed_as_dependent else "no"
        )

    # Address
    if model.address is not None:
        addr = model.address
        addr_src = SourceContribution(doc_type="profile", doc_id="address", label="Home address")
        compiled.set_fact("is_principal_residence_same_as_mailing_address", True, addr_src)
        compiled.set_fact("principal_residence.street_address", addr.line1, addr_src)
        compiled.set_fact("principal_residence.city", addr.city, addr_src)
        compiled.set_fact("principal_residence.state", addr.state, addr_src)
        compiled.set_fact("principal_residence.zip_code", addr.postal_code, addr_src)

    # Dependents (Form 540 has 3 physical rows)
    compiled.set_fact("dependents_count", len(model.dependents))
    for idx, dep in enumerate(model.dependents[:3], start=1):
        dep_src = SourceContribution(
            doc_type="dependent", doc_id=dep.id, label=f"Dependent {dep.first_name} {dep.last_name}"
        )
        suffix = f"dependent_{idx}"
        compiled.set_fact(f"dependent.first_name.{suffix}", dep.first_name, dep_src)
        compiled.set_fact(f"dependent.last_name.{suffix}", dep.last_name, dep_src)
        if dep.tin is not None:
            compiled.set_fact(f"dependent.ssn.{suffix}", dep.tin.formatted, dep_src)
        compiled.set_fact(f"dependent.relationship.{suffix}", dep.relationship, dep_src)

    # Bridge computed Federal outputs into CA
    fed_agi = federal_result.get_semantic("adjusted_gross_income")
    if isinstance(fed_agi, Money):
        compiled.set_fact(
            "federal_adjusted_gross_income",
            fed_agi,
            SourceContribution(
                doc_type="federal_return",
                doc_id=federal_result.active_return_form_id,
                label="Federal Form 1040 Adjusted Gross Income",
                amount_cents=fed_agi.to_int_cents(),
            ),
        )
        compiled.set_fact("federal_agi_is_loss", fed_agi.cents < 0)

    # W-2 CA wages, CA withholding, and CA SDI
    for w2 in model.w2s:
        ca_rows = [row for row in w2.state_rows if row.state.upper() == "CA"]
        if ca_rows:
            for row in ca_rows:
                compiled.add_money(
                    "w2_state_wages",
                    row.box16_state_wages,
                    SourceContribution(
                        doc_type="w2",
                        doc_id=w2.id,
                        label=f"W-2 ({w2.employer_name}) Box 16 CA State Wages",
                        amount_cents=row.box16_state_wages,
                    ),
                )
                compiled.add_money(
                    "ca_income_tax_withheld",
                    row.box17_state_income_tax,
                    SourceContribution(
                        doc_type="w2",
                        doc_id=w2.id,
                        label=f"W-2 ({w2.employer_name}) Box 17 CA Income Tax Withheld",
                        amount_cents=row.box17_state_income_tax,
                    ),
                )
        elif is_full_year and w2.box1_wages:
            # Full-year CA resident without explicit Box 16 row falls back to Federal Box 1
            compiled.add_money(
                "w2_state_wages",
                w2.box1_wages,
                SourceContribution(
                    doc_type="w2",
                    doc_id=w2.id,
                    label=f"W-2 ({w2.employer_name}) Box 1 Wages (CA resident default)",
                    amount_cents=w2.box1_wages,
                ),
            )

        for item in w2.box14_items:
            if item.label.upper().replace(" ", "") in {"CASDI", "SDI", "VPDI", "CA-SDI"}:
                compiled.add_money(
                    "ca_sdi_withheld_total",
                    item.amount,
                    SourceContribution(
                        doc_type="w2",
                        doc_id=w2.id,
                        label=f"W-2 ({w2.employer_name}) Box 14 {item.label}",
                        amount_cents=item.amount,
                    ),
                )

    # 1099 state withholding for CA
    for doc_type, docs in (
        ("1099_int", model.form1099_ints),
        ("1099_div", model.form1099_divs),
        ("1099_nec", model.form1099_necs),
        ("1099_r", model.form1099_rs),
        ("1099_g", model.form1099_gs),
    ):
        for doc in docs:
            for srow in doc.state_rows:
                if srow.state.upper() == "CA":
                    compiled.add_money(
                        "ca_income_tax_withheld",
                        srow.state_tax_withheld,
                        SourceContribution(
                            doc_type=doc_type,
                            doc_id=doc.id,
                            label=f"{doc_type.upper()} ({doc.payer_name}) CA Tax Withheld",
                            amount_cents=srow.state_tax_withheld,
                        ),
                    )

    # Apply manual facts / choices / elections
    _apply_scoped_manuals(compiled, model, "ca")
    return compiled
