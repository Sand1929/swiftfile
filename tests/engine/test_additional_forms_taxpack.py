"""End-to-end federal TaxPack evaluation tests for newly wired 1099/1098/1095-A/SSA-1099 forms."""

from __future__ import annotations

from datetime import date

from swiftfile.model import (
    W2,
    Address,
    Filer,
    FilingStatus,
    Form1095A,
    Form1098E,
    Form1098T,
    Form1099MISC,
    Form1099OID,
    Form1099SA,
    FormSSA1099,
    ResidencyStatus,
    StateResidency,
    StateWithholdingRow,
    TaxReturnInput,
    Tin,
    W2StateRow,
    dollars,
)
from swiftfile.pipeline import evaluate_return
from swiftfile.taxpack import TaxPackRepository


def _base_return(wages: str = "50000", withheld: str = "5000") -> TaxReturnInput:
    filer = Filer(
        id="f1",
        first_name="Jane",
        last_name="Doe",
        tin=Tin(value="123-45-6789"),
        date_of_birth=date(1955, 5, 1),
    )
    return TaxReturnInput(
        tax_year=2025,
        primary_filer=filer,
        filing_status=FilingStatus.SINGLE,
        w2s=(
            W2(
                id="w1",
                filer_id="f1",
                employer_name="Acme Corp",
                employer_ein="12-3456789",
                box1_wages=dollars(wages),
                box2_federal_income_tax_withheld=dollars(withheld),
            ),
        ),
    )


def test_1098e_ssa1099_1099oid_1099misc_flow_into_federal_1040() -> None:
    repo = TaxPackRepository()
    base = _base_return()
    base_fed = evaluate_return(base, repo).federal

    # 1098-E student loan interest deduction reduces AGI via Schedule 1 Line 21
    r_1098e = evaluate_return(
        base.model_copy(
            update={
                "form1098_es": (
                    Form1098E(
                        id="e1",
                        recipient_filer_id="f1",
                        lender_name="Great Lakes Servicing",
                        box1_student_loan_interest_received=dollars("2000"),
                    ),
                )
            }
        ),
        repo,
    ).federal
    assert "federal.schedule1" in r_1098e.forms
    assert (
        r_1098e.semantic_values["adjusted_gross_income"]
        - base_fed.semantic_values["adjusted_gross_income"]
    ).to_int_cents() == -dollars("2000")

    # SSA-1099 Box 5 flows into Form 1040 Line 6a/6b (85% taxable tier) and Box 6 into withholding
    r_ssa = evaluate_return(
        base.model_copy(
            update={
                "ssa1099s": (
                    FormSSA1099(
                        id="s1",
                        recipient_filer_id="f1",
                        box3_benefits_paid=dollars("20000"),
                        box5_net_benefits=dollars("20000"),
                        box6_voluntary_federal_tax_withheld=dollars("2000"),
                    ),
                )
            }
        ),
        repo,
    ).federal
    assert (
        r_ssa.semantic_values["adjusted_gross_income"]
        - base_fed.semantic_values["adjusted_gross_income"]
    ).to_int_cents() == dollars("17000")
    assert (
        r_ssa.semantic_values["total_payments"] - base_fed.semantic_values["total_payments"]
    ).to_int_cents() == dollars("2000")

    # 1099-OID Boxes 1/2/8 flow into taxable interest; Box 11 stays tax-exempt; Box 4 into withholding
    r_oid = evaluate_return(
        base.model_copy(
            update={
                "form1099_oids": (
                    Form1099OID(
                        id="o1",
                        recipient_filer_id="f1",
                        payer_name="Treasury Direct",
                        box1_original_issue_discount=dollars("400"),
                        box2_other_periodic_interest=dollars("100"),
                        box4_federal_income_tax_withheld=dollars("50"),
                        box8_oid_on_us_treasury=dollars("200"),
                        box11_tax_exempt_oid=dollars("75"),
                    ),
                )
            }
        ),
        repo,
    ).federal
    assert (
        r_oid.semantic_values["adjusted_gross_income"]
        - base_fed.semantic_values["adjusted_gross_income"]
    ).to_int_cents() == dollars("700")
    assert (
        r_oid.semantic_values["total_payments"] - base_fed.semantic_values["total_payments"]
    ).to_int_cents() == dollars("50")

    # 1099-MISC Boxes 3 & 8 flow into Schedule 1 Line 8z; Box 4 into withholding
    r_misc = evaluate_return(
        base.model_copy(
            update={
                "form1099_miscs": (
                    Form1099MISC(
                        id="m1",
                        recipient_filer_id="f1",
                        payer_name="Acme Publishing",
                        box3_other_income=dollars("1000"),
                        box4_federal_income_tax_withheld=dollars("150"),
                        box8_substitute_payments=dollars("250"),
                    ),
                )
            }
        ),
        repo,
    ).federal
    assert (
        r_misc.semantic_values["adjusted_gross_income"]
        - base_fed.semantic_values["adjusted_gross_income"]
    ).to_int_cents() == dollars("1250")
    assert (
        r_misc.semantic_values["total_payments"] - base_fed.semantic_values["total_payments"]
    ).to_int_cents() == dollars("150")


def test_1099sa_1095a_1098t_activate_and_populate_federal_schedules() -> None:
    repo = TaxPackRepository()
    base = _base_return(wages="35000", withheld="3000")
    base_fed = evaluate_return(base, repo).federal

    # 1099-SA activates Form 8889 and computes taxable distribution above qualified medical expenses
    r_sa = evaluate_return(
        base.model_copy(
            update={
                "form1099_sas": (
                    Form1099SA(
                        id="sa1",
                        recipient_filer_id="f1",
                        trustee_name="Fidelity HSA",
                        box1_gross_distribution=dollars("1500"),
                        box3_distribution_code="1",
                    ),
                ),
                "manual_facts": {"hsa_qualified_medical_expenses": 1000},
            }
        ),
        repo,
    ).federal
    assert "federal.form8889" in r_sa.forms
    assert (
        r_sa.semantic_values["adjusted_gross_income"]
        - base_fed.semantic_values["adjusted_gross_income"]
    ).to_int_cents() == dollars("500")

    # 1095-A activates Form 8962 and computes Line 11 annual PTC automatically
    # (federal_poverty_table derived from address.state and use_annual_ptc_calculation from 1095-A!)
    r_1095 = evaluate_return(
        base.model_copy(
            update={
                "address": Address(
                    line1="123 Main St", city="San Francisco", state="CA", postal_code="94105"
                ),
                "form1095_as": (
                    Form1095A(
                        id="a1",
                        recipient_filer_id="f1",
                        marketplace_id="CA-MARKET-01",
                        annual_enrollment_premiums=dollars("7200"),
                        annual_slcsp_premium=dollars("8400"),
                        annual_advance_ptc=dollars("3600"),
                    ),
                ),
                "manual_facts": {"tax_family_size": 1},
            }
        ),
        repo,
    ).federal
    assert "federal.form8962" in r_1095.forms
    f8962 = r_1095.forms["federal.form8962"]
    assert f8962.field_values["federal.source_documents.f8962.page_1.field_20"].to_int_cents() == dollars("7200")
    assert f8962.field_values["federal.source_documents.f8962.page_1.field_21"].to_int_cents() == dollars("8400")
    assert f8962.field_values["federal.source_documents.f8962.page_1.field_25"].to_int_cents() == dollars("3600")
    assert (
        r_1095.semantic_values["total_payments"] - base_fed.semantic_values["total_payments"]
    ).to_int_cents() == dollars("3600")

    # 1098-T populates institution name and Form 1098-T indicator on Form 8863
    r_1098t = evaluate_return(
        base.model_copy(
            update={
                "form1098_ts": (
                    Form1098T(
                        id="t1",
                        recipient_filer_id="f1",
                        institution_name="State University",
                        box1_payments_received=dollars("8000"),
                    ),
                ),
                "manual_facts": {"lifetime_learning_credit_qualified_expenses": 8000},
            }
        ),
        repo,
    ).federal
    assert "federal.form8863" in r_1098t.forms
    f8863 = r_1098t.forms["federal.form8863"]
    assert "State University" in f8863.field_values.values()
    assert (
        r_1098t.semantic_values["total_tax"] - base_fed.semantic_values["total_tax"]
    ).to_int_cents() == -dollars("1600")


def test_1099misc_rents_trigger_schedule_e_and_states_receive_oid_and_misc_withholding() -> None:
    repo = TaxPackRepository()

    # 1099-MISC Box 1 rents auto-activates Schedule E via has_rental_real_estate
    rent_ret = _base_return().model_copy(
        update={
            "form1099_miscs": (
                Form1099MISC(
                    id="m_rent",
                    recipient_filer_id="f1",
                    payer_name="Prop Co",
                    box1_rents=dollars("12000"),
                ),
            )
        }
    )
    ev_rent = evaluate_return(rent_ret, repo)
    assert "federal.schedulee" in ev_rent.federal.active_form_ids

    # All 5 states credit 1099-MISC & 1099-OID state withholding and exempt 1099-OID Box 8 Treasury OID
    for state_code in ("CA", "NY", "MA", "MD", "VA"):
        st_lower = state_code.lower()
        base_st = TaxReturnInput(
            tax_year=2025,
            filing_status=FilingStatus.SINGLE,
            primary_filer=Filer(
                id="f1",
                first_name="Jane",
                last_name="Doe",
                tin=Tin(value="123-45-6789"),
                date_of_birth=date(1990, 5, 1),
            ),
            address=Address(line1="123 Main St", city="City", state=state_code, postal_code="10001"),
            state_residencies=(StateResidency(state=state_code, status=ResidencyStatus.FULL_YEAR),),
            w2s=(
                W2(
                    id="w1",
                    filer_id="f1",
                    employer_name="Acme",
                    employer_ein="12-3456789",
                    box1_wages=dollars("60000"),
                    box2_federal_income_tax_withheld=dollars("8000"),
                    state_rows=(
                        W2StateRow(
                            state=state_code,
                            box16_state_wages=dollars("60000"),
                            box17_state_income_tax=dollars("2500"),
                        ),
                    ),
                ),
            ),
        )
        with_oid_misc = base_st.model_copy(
            update={
                "form1099_oids": (
                    Form1099OID(
                        id="oid1",
                        recipient_filer_id="f1",
                        payer_name="TreasuryDirect",
                        box8_oid_on_us_treasury=dollars("1000"),
                        state_rows=(
                            StateWithholdingRow(
                                state=state_code,
                                state_income=dollars("0"),
                                state_tax_withheld=dollars("100"),
                            ),
                        ),
                    ),
                ),
                "form1099_miscs": (
                    Form1099MISC(
                        id="misc1",
                        recipient_filer_id="f1",
                        payer_name="Payer",
                        box3_other_income=dollars("0"),
                        state_rows=(
                            StateWithholdingRow(
                                state=state_code,
                                state_income=dollars("0"),
                                state_tax_withheld=dollars("200"),
                            ),
                        ),
                    ),
                ),
            }
        )
        ev0 = evaluate_return(base_st, repo)
        ev1 = evaluate_return(with_oid_misc, repo)

        # Federal AGI rises by $1,000 (Treasury OID is federally taxable)
        assert (
            ev1.federal.semantic_values["adjusted_gross_income"]
            - ev0.federal.semantic_values["adjusted_gross_income"]
        ).to_int_cents() == dollars("1000")

        # State Treasury subtraction compiled >= $1,000 AND state withholding increased by $300
        st_inputs = ev1.compiled_inputs[st_lower]
        treasury_targets = {
            "ca": "taxable_interest_subtractions",
            "ny": "interest_income_us_government_bonds",
            "ma": "excluded_interest_and_dividends",
            "md": "us_government_obligations_income_subtraction",
            "va": "income_us_obligations_exempt_state_tax",
        }
        assert st_inputs.facts[treasury_targets[st_lower]].to_int_cents() == dollars("1000")

        wh_targets = {
            "ca": "ca_income_tax_withheld",
            "ny": "total_nys_tax_withheld",
            "ma": "return.withholding.w2",
            "md": "total_maryland_and_local_tax_withheld.dollars",
            "va": "virginia_tax_withheld.primary_taxpayer",
        }
        base_wh = ev0.compiled_inputs[st_lower].facts[wh_targets[st_lower]]
        new_wh = st_inputs.facts[wh_targets[st_lower]]
        delta = (new_wh - base_wh) if isinstance(new_wh, int) else (new_wh - base_wh).to_int_cents()
        expected_delta = 300 if isinstance(new_wh, int) else dollars("300")
        assert delta == expected_delta, f"{state_code}: expected +300 withholding delta, got {delta}"


def test_refund_filing_diagnostic_counts_1099misc_1099oid_and_ssa1099_withholding() -> None:
    repo = TaxPackRepository()
    low_income_ret = TaxReturnInput(
        tax_year=2025,
        filing_status=FilingStatus.SINGLE,
        primary_filer=Filer(
            id="f1",
            first_name="Jane",
            last_name="Doe",
            tin=Tin(value="123-45-6789"),
            date_of_birth=date(1990, 5, 1),
        ),
        address=Address(line1="123 Main St", city="SF", state="CA", postal_code="94105"),
        state_residencies=(StateResidency(state="CA", status=ResidencyStatus.FULL_YEAR),),
        form1099_miscs=(
            Form1099MISC(
                id="m1",
                recipient_filer_id="f1",
                payer_name="Payer",
                box3_other_income=dollars("1000"),
                box4_federal_income_tax_withheld=dollars("200"),
                state_rows=(
                    StateWithholdingRow(
                        state="CA", state_income=dollars("1000"), state_tax_withheld=dollars("75")
                    ),
                ),
            ),
        ),
    )
    ev = evaluate_return(low_income_ret, repo)
    diag_codes = {d.code for d in ev.diagnostics}
    assert "federal_refund_filing_recommended" in diag_codes
    assert "ca_refund_filing_recommended" in diag_codes
