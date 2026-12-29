"""Automated 50-topic schedule auto-activation & summary-metric audit across all 6 TaxPacks.

Verifies that answering each curated topic's steps (with `enabled_schedules == ()`) activates
its expected IRS/state schedule(s), evaluates without errors, and populates key summary metrics.
"""

from __future__ import annotations

from datetime import date
from typing import Any

import pytest

from swiftfile.flow.audit import (
    audit_taxpack_interview,
    find_missing_inputs_for_semantic,
    find_unexposed_fixture_inputs,
)
from swiftfile.flow.interview import build_interview_plan
from swiftfile.model import (
    W2,
    Address,
    Dependent,
    Filer,
    FilingStatus,
    Form1095A,
    Form1098,
    Form1098E,
    Form1098T,
    Form1099G,
    Form1099SA,
    ResidencyStatus,
    StateResidency,
    TaxReturnInput,
    Tin,
    TinType,
    W2StateRow,
    dollars,
)
from swiftfile.pipeline import evaluate_return
from swiftfile.taxpack import TaxPackRepository


@pytest.fixture(scope="module")
def repo() -> TaxPackRepository:
    return TaxPackRepository()


def _base_model(
    state: str = "CA",
    *,
    dob: date = date(1990, 5, 10),
    wages: str = "65000",
    **kwargs: Any,
) -> TaxReturnInput:
    return TaxReturnInput(
        tax_year=2025,
        filing_status=FilingStatus.SINGLE,
        primary_filer=Filer(
            id="f1",
            first_name="Jane",
            last_name="Doe",
            date_of_birth=dob,
            tin=Tin(value="123-45-6789", type=TinType.SSN),
        ),
        address=Address(line1="123 Main St", city="City", state=state, postal_code="10001"),
        state_residencies=(StateResidency(state=state, status=ResidencyStatus.FULL_YEAR),),
        w2s=(
            W2(
                id="w2_1",
                filer_id="f1",
                employer_name="Acme Corp",
                employer_ein="12-3456789",
                box1_wages=dollars(wages),
                box2_federal_income_tax_withheld=dollars("10000"),
                state_rows=(
                    W2StateRow(
                        state=state,
                        box16_state_wages=dollars(wages),
                        box17_state_income_tax=dollars("3000"),
                    ),
                ),
            ),
        ),
        **kwargs,
    )


# Each entry: (topic_id, model_kwargs, expected_active_forms, expected_metric_labels)
FEDERAL_MATRIX: list[tuple[str, dict[str, Any], tuple[str, ...], tuple[str, ...]]] = [
    (
        "ira_contributions",
        {
            "wages": "30000",
            "interview_answers": {"federal._ira_type": "both"},
            "manual_facts": {
                "federal.traditional_ira_contributions.taxpayer": 5000,
                "federal.nondeductible_contributions_traditional_iras": 2000,
                "federal.ira_and_able_contributions.you": 2000,
            },
        },
        ("federal.schedule1", "federal.form8606", "federal.form8880"),
        ("IRA Deduction",),
    ),
    (
        "hsa",
        {
            "manual_choices": {"federal.hdhp_coverage_type": "self_only"},
            "manual_facts": {
                "federal.hsa_eligible_same_coverage_all_year": True,
                "federal.hsa_no_medicare_all_year": True,
                "federal.hsa_contributions_made": 3000,
                "federal.hsa_qualified_medical_expenses": 500,
            },
            "form1099_sas": (
                Form1099SA(
                    id="sa1",
                    recipient_filer_id="f1",
                    trustee_name="Lively",
                    box1_gross_distribution=dollars("500"),
                ),
            ),
        },
        ("federal.form8889",),
        ("HSA Deduction",),
    ),
    (
        "homeownership_mortgage",
        {
            "form1098s": (
                Form1098(
                    id="m1",
                    recipient_filer_id="f1",
                    lender_name="Bank",
                    box1_mortgage_interest_received=dollars("18000"),
                    box10_property_taxes=dollars("6000"),
                ),
            ),
        },
        ("federal.schedulea",),
        ("Mortgage Interest", "SALT Deduction"),
    ),
    (
        "charitable_donations",
        {"manual_facts": {"federal.charitable_cash_contributions": 20000}},
        ("federal.schedulea",),
        ("Charitable Deductions",),
    ),
    (
        "medical_salt_itemized",
        {
            "manual_facts": {"federal.other_medical_and_dental_expenses": 25000},
            "elections": {"federal.elect_to_itemize": True},
        },
        ("federal.schedulea",),
        ("Deductible Medical",),
    ),
    (
        "student_loan_educator",
        {
            "form1098_es": (
                Form1098E(
                    id="e1",
                    recipient_filer_id="f1",
                    lender_name="Nelnet",
                    box1_student_loan_interest_received=dollars("1500"),
                ),
            ),
            "manual_facts": {"federal.educator_expenses": 300},
        },
        ("federal.schedule1",),
        ("Student Loan Deduction",),
    ),
    (
        "additional_deductions_2025",
        {
            "interview_answers": {"federal._s1a_areas": ["tips", "overtime", "car_loan"]},
            "manual_facts": {
                "federal.federal.schedule1a.line_4a": 2000,
                "federal.federal.schedule1a.line_14a": 3000,
                "federal.federal.schedule1a.line_22a_i": "1HGBH41JXMN109186",
                "federal.federal.schedule1a.line_22a_iii": 1200,
            },
        },
        ("federal.schedule1a",),
        (),
    ),
    (
        "child_dependent_care",
        {
            "dependents": (
                Dependent(
                    id="d1",
                    first_name="Kid",
                    last_name="Doe",
                    date_of_birth=date(2020, 1, 1),
                    relationship="Child",
                    months_lived_with_taxpayer=12,
                    tin=Tin(value="987-65-4321", type=TinType.SSN),
                ),
            ),
            "manual_facts": {
                "federal.care_provider_name.provider_1": "Sunny Daycare",
                "federal.care_provider_id_number.provider_1": "12-3456789",
                "federal.care_provider_amount_paid.provider_1": 3000,
                "federal.qualifying_person_first_name.qualifying_person_1": "Kid",
                "federal.qualifying_person_last_name.qualifying_person_1": "Doe",
                "federal.qualifying_person_ssn.qualifying_person_1": "987-65-4321",
                "federal.qualifying_person_qualified_expenses.qualifying_person_1": 3000,
                "federal.taxpayer_earned_income": 65000,
            },
        },
        ("federal.form2441",),
        ("Child Care Credit",),
    ),
    (
        "college_education",
        {
            "form1098_ts": (
                Form1098T(
                    id="t1",
                    recipient_filer_id="f1",
                    institution_name="State U",
                    box1_payments_received=dollars("4000"),
                    box5_scholarships_or_grants=dollars("0"),
                ),
            ),
            "manual_facts": {
                "federal.student_name": "Jane Doe",
                "federal.first_educational_institution_name": "State U",
                "federal.american_opportunity_credit_qualified_expenses": 4000,
            },
            "manual_choices": {
                "federal.student_enrolled_at_least_half_time": "yes",
                "federal.student_completed_first_4_years_postsecondary_education": "no",
                "federal.american_opportunity_credit_claimed_4_prior_years": "no",
                "federal.student_felony_drug_conviction": "no",
            },
        },
        ("federal.form8863",),
        ("Refundable AOTC",),
    ),
    (
        "household_employees",
        {
            "manual_choices": {"federal.paid_household_employee_cash_wages_threshold": "yes"},
            "manual_facts": {
                "federal.employer_ein": "98-7654321",
                "federal.cash_wages_subject_to_social_security_tax": 5000,
                "federal.cash_wages_subject_to_medicare_tax": 5000,
                "federal.cash_wages_subject_to_futa_tax": 5000,
            },
        },
        ("federal.scheduleh",),
        ("Household Employment Tax",),
    ),
    (
        "self_employment",
        {
            "manual_facts": {
                "federal.operated_sole_proprietor_business": True,
                "federal.principal_business_or_profession": "Software Consulting",
                "federal.gross_receipts_or_sales": 25000,
                "federal.qualified_business_income_loss.business_1": 23000,
                "federal.office_expense": 2000,
                "federal.business_area": 200,
                "federal.total_home_area": 1000,
            },
            "elections": {"federal.has_schedule_c_home_office_expenses": True},
        },
        ("federal.schedulec", "federal.form8829", "federal.form8995", "federal.schedulese"),
        ("Net Business Profit",),
    ),
    (
        "rental_royalties",
        {
            "manual_facts": {
                "federal.has_rental_real_estate": True,
                "federal.rental_property_address.property_a": "456 Oak St",
                "federal.fair_rental_days.property_a": 365,
                "federal.personal_use_days.property_a": 0,
                "federal.rents_received.property_a": 24000,
                "federal.utilities_expense.property_a": 1200,
            },
        },
        ("federal.schedulee",),
        ("Total Rents Received",),
    ),
    (
        "farming_fishing",
        {
            "manual_choices": {"federal.federal.schedulef.accounting_method": "cash"},
            "manual_facts": {
                "federal.had_farming_business_income_or_expenses": True,
                "federal.principal_crop_or_activity": "Apples",
                "federal.sales_raised_livestock_produce_grains_products": 30000,
            },
        },
        ("federal.schedulef",),
        ("Net Farm Profit",),
    ),
    (
        "other_income_adjustments",
        {"manual_facts": {"federal.gambling_income": 2500, "federal.jury_duty_pay": 150}},
        ("federal.schedule1",),
        ("Additional Income",),
    ),
    (
        "marketplace_health",
        {
            "form1095_as": (
                Form1095A(
                    id="a1",
                    recipient_filer_id="f1",
                    marketplace_id="CA",
                    annual_enrollment_premiums=dollars("6000"),
                    annual_slcsp_premium=dollars("6500"),
                    annual_advance_ptc=dollars("2000"),
                ),
            ),
            "manual_facts": {"federal.tax_family_size": 1},
        },
        ("federal.form8962",),
        (),
    ),
    (
        "clean_energy_credits",
        {"manual_facts": {"federal.qualified_solar_electric_property_costs": 20000}},
        ("federal.form5695",),
        ("Clean Energy Credit",),
    ),
    (
        "foreign_tax_credit",
        {
            "manual_facts": {
                "federal.foreign_country_name.column_a": "Canada",
                "federal.gross_foreign_income.column_a": 5000,
                "federal.foreign_tax_withheld_dividends_us_dollars.country_a": 500,
            },
        },
        ("federal.form1116",),
        (),
    ),
    (
        "estimated_payments_security",
        {
            "manual_facts": {
                "federal.estimated_tax_payments_and_amount_applied_from_prior_year": 2000,
                "federal.extension_payment": 500,
            },
        },
        ("federal.form1040", "federal.schedule3"),
        (),
    ),
]


STATE_MATRIX: dict[str, list[tuple[str, dict[str, Any], tuple[str, ...]]]] = {
    "ca": [
        (
            "ca_renters_credit",
            {
                "wages": "40000",
                "manual_facts": {
                    "ca.renters_credit.ca_resident_entire_year": True,
                    "ca.renters_credit.paid_rent_at_least_half_year": True,
                    "ca.renters_credit.taxpayer_claimed_homeowner_exemption": False,
                    "ca.renters_credit.rented_property_exempt_from_property_tax": False,
                },
            },
            ("ca.form540",),
        ),
        (
            "ca_adjustments",
            {
                "form1099_gs": (
                    Form1099G(
                        id="g1",
                        recipient_filer_id="f1",
                        payer_name="EDD",
                        box1_unemployment_compensation=dollars("2000"),
                    ),
                ),
                "manual_facts": {"ca.wages_salaries_tips_subtractions": 500},
            },
            ("ca.scheduleca540",),
        ),
        (
            "ca_child_care",
            {
                "dependents": (
                    Dependent(
                        id="d1",
                        first_name="Kid",
                        last_name="Doe",
                        date_of_birth=date(2020, 1, 1),
                        relationship="Child",
                        months_lived_with_taxpayer=12,
                        tin=Tin(value="987-65-4321", type=TinType.SSN),
                    ),
                ),
                "elections": {"ca.claim_child_and_dependent_care_credit": True},
                "manual_facts": {"ca.prior_year_qualified_expenses_paid_in_prior_year": 1000},
            },
            ("ca.form3506",),
        ),
        (
            "ca_eitc",
            {
                "wages": "18000",
                "dependents": (
                    Dependent(
                        id="d1",
                        first_name="Kid",
                        last_name="Doe",
                        date_of_birth=date(2022, 1, 1),
                        relationship="Child",
                        months_lived_with_taxpayer=12,
                        tin=Tin(value="987-65-4321", type=TinType.SSN),
                    ),
                ),
                "manual_facts": {"ca.qualifying_child_1_days_lived_in_california": 365},
            },
            ("ca.form3514",),
        ),
        (
            "ca_moving_expenses",
            {
                "manual_facts": {
                    "ca.moving_expense.qualifying_move_expenses_or_reimbursements_2025": True,
                    "ca.moving_expense.meets_distance_test": True,
                    "ca.moving_expense.meets_time_test": True,
                    "ca.moving_expense.transportation_and_storage": 2500,
                    "ca.moving_expense.travel_and_lodging": 500,
                },
            },
            ("ca.form3913",),
        ),
        ("ca_payments", {"manual_facts": {"ca.ca_estimated_tax_payments_other": 1000}}, ("ca.form540",)),
        (
            "ca_voluntary_contributions",
            {"manual_facts": {"ca.contributions.emergency_food_for_families": 25}},
            ("ca.form540",),
        ),
    ],
    "ny": [
        ("ny_529_deduction", {"manual_facts": {"ny.nys_529_college_savings_deduction": 5000}}, ("ny.formit201",)),
        (
            "ny_college_tuition",
            {
                "manual_facts": {
                    "ny.paid_qualified_tuition_expenses": True,
                    "ny.student_first_name.student_1": "Jane",
                    "ny.student_last_name.student_1": "Doe",
                    "ny.college_name.student_1": "SUNY",
                },
                "elections": {"ny.claim_college_tuition_credit": True},
            },
            ("ny.formit272",),
        ),
        (
            "ny_property_nyc_school",
            {
                "wages": "15000",
                "manual_choices": {"ny.occupied_same_residence_six_months": "yes"},
                "manual_facts": {
                    "ny.qualifying_residence_street": "123 Main St",
                    "ny.qualifying_residence_city": "Albany",
                    "ny.qualifying_residence_zip": "12207",
                },
            },
            ("ny.formit214",),
        ),
        (
            "ny_family_credits",
            {
                "dependents": (
                    Dependent(
                        id="d1",
                        first_name="Kid",
                        last_name="Doe",
                        date_of_birth=date(2022, 1, 1),
                        relationship="Child",
                        months_lived_with_taxpayer=12,
                        tin=Tin(value="987-65-4321", type=TinType.SSN),
                    ),
                ),
                "manual_facts": {
                    "ny.total_qualifying_persons": 1,
                    "ny.child_credit_qualifying_children_under_age_4_count": 1,
                    "ny.care_provider_name.care_provider_1": "NYC Care",
                    "ny.care_provider_amount_paid.care_provider_1": 3000,
                },
            },
            ("ny.formit213", "ny.formit216"),
        ),
        ("ny_modifications", {"manual_facts": {"ny.other_subtractions_nys_amount": 1500}}, ("ny.formit225",)),
        (
            "ny_other_state_tax",
            {
                "elections": {"ny.claim_resident_credit": True},
                "manual_facts": {
                    "ny.is_qualifying_resident_for_it112r": True,
                    "ny.resident_credit_wages_salaries_tips_taxed_other": 15000,
                },
            },
            ("ny.formit112r",),
        ),
        (
            "ny_specialty_credits",
            {
                "wages": "45000",
                "elections": {
                    "ny.claim_long_term_care_credit": True,
                    "ny.claim_central_business_district_toll_credit": True,
                },
                "manual_facts": {
                    "ny.solar_equipment_purchase_qualified_expenditures": 10000,
                    "ny.qualified_long_term_care_premiums_paid": 2000,
                    "ny.primary_residence_in_cbd": True,
                    "ny.paid_central_business_district_tolls": True,
                },
                "manual_choices": {
                    "ny.taxpayer_qualifying_volunteer": "yes",
                    "ny.ny_agi_less_than_60000": "yes",
                },
            },
            ("ny.formit255", "ny.formit249", "ny.formit245", "ny.formit268"),
        ),
        (
            "ny_payments_contributions",
            {
                "manual_facts": {"ny.total_estimated_tax_payments_and_amount_paid_with_form_it_370": 1000},
                "elections": {"ny.make_voluntary_contributions": True},
            },
            ("ny.formit201", "ny.formit227"),
        ),
    ],
    "ma": [
        ("ma_rent_deduction", {"manual_facts": {"ma.return.qualified_rent_paid": 12000}}, ("ma.form1",)),
        (
            "ma_circuit_breaker",
            {
                "dob": date(1955, 1, 1),
                "wages": "40000",
                "elections": {"ma.schedule_cb.claim_circuit_breaker_credit": True},
                "manual_facts": {"ma.total_rent_paid": 18000},
            },
            ("ma.schedulecb",),
        ),
        (
            "ma_other_deductions",
            {
                "manual_facts": {
                    "ma.taxpayer_commuter_ezpass_tolls": 800,
                    "ma.massachusetts_prepaid_tuition_or_529_contributions": 1000,
                }
            },
            ("ma.scheduley",),
        ),
        (
            "ma_other_state_tax",
            {
                "manual_facts": {
                    "ma.other_jurisdiction_postal_code_1": "NH",
                    "ma.return.other_jurisdiction_credit.five_percent_income_subject_to_tax": 10000,
                    "ma.return.other_jurisdiction_credit.five_percent_tax_due": 500,
                    "ma.other_jurisdiction_income_amount_1": 10000,
                    "ma.other_jurisdiction_tax_due_1": 500,
                }
            },
            ("ma.scheduleojc",),
        ),
        (
            "ma_home_energy_credits",
            {
                "elections": {
                    "ma.taxpayer.claims_septic_credit": True,
                    "ma.taxpayer.claims_lead_paint_credit": True,
                },
                "manual_facts": {
                    "ma.solar_wind_energy_property_cost": 10000,
                    "ma.taxpayer.is_massachusetts_residential_property_owner": True,
                    "ma.taxpayer.occupies_property_as_principal_residence": True,
                    "ma.septic_expenditure_actual_cost.row_1": 8000,
                    "ma.lead_paint_credit_prior_year_unused": 500,
                },
            },
            ("ma.scheduleec", "ma.schedulesc", "ma.schedulelp"),
        ),
        (
            "ma_business_rental",
            {
                "manual_facts": {
                    "federal.operated_sole_proprietor_business": True,
                    "federal.gross_receipts_or_sales": 15000,
                    "ma.insurance_other_than_health": 500,
                }
            },
            ("ma.schedulec",),
        ),
        ("ma_payments_contributions", {"manual_facts": {"ma.estimated_tax_payments": 1000}}, ("ma.form1",)),
    ],
    "md": [
        (
            "md_subtractions",
            {
                "manual_facts": {
                    "md.college_investment_plan_contributions_subtraction": 2500,
                    "md.prepaid_college_trust_advanced_tuition_payments_subtraction": 1500,
                }
            },
            ("md.form502su",),
        ),
        (
            "md_credits_other_state",
            {
                "manual_facts": {
                    "md.other_state_code": "VA",
                    "md.other_state_taxable_net_income": 15000,
                    "md.other_state_and_local_tax_liability": 700,
                }
            },
            ("md.form502cr",),
        ),
        (
            "md_itemized_decoupling",
            {
                "manual_facts": {
                    "md.depreciation_deductions_fed_as_filed": 5000,
                    "md.depreciation_deductions_fed_without_decoupled": 3000,
                }
            },
            ("md.form500dm",),
        ),
        (
            "md_retirement_capgains",
            {
                "dob": date(1955, 1, 1),
                "manual_facts": {"md.taxpayer_qualified_employee_retirement_system_income": 20000},
            },
            ("md.form502r",),
        ),
        (
            "md_payments_contributions",
            {"manual_facts": {"md.estimated_tax_payments_and_extension_payments.dollars": 1000}},
            ("md.form502",),
        ),
    ],
    "va": [
        (
            "va_subtractions_deductions",
            {"manual_facts": {"va.income_us_obligations_exempt_state_tax": 1200}},
            ("va.scheduleadj",),
        ),
        (
            "va_itemized",
            {
                "elections": {"federal.elect_to_itemize": True},
                "manual_facts": {
                    "federal.charitable_cash_contributions": 20000,
                    "va.federal_itemized_deductions_claimed": True,
                    "va.medical_and_dental_expenses": 5000,
                    "va.state_and_local_real_estate_taxes": 12000,
                },
            },
            ("va.schedulea",),
        ),
        (
            "va_other_state_tax",
            {
                "manual_facts": {
                    "va.other_state_code.credit_computation_1": "MD",
                    "va.qualifying_taxable_income.credit_computation_1": 15000,
                    "va.qualifying_tax_liability.credit_computation_1": 700,
                }
            },
            ("va.scheduleosc",),
        ),
        (
            "va_credits",
            {"manual_facts": {"va.neighborhood_assistance_credit_authorized_amount": 1000}},
            ("va.schedulecr",),
        ),
        (
            "va_payments_contributions",
            {
                "manual_facts": {"va.estimated_tax_payments": 1000},
                "elections": {"va.contribute_to_commonwealth_savers": True},
            },
            ("va.form760", "va.schedulevac"),
        ),
    ],
}


def test_all_bundled_taxpacks_pass_static_interview_audit(repo: TaxPackRepository) -> None:
    for jur, year in repo.available_packs():
        pack = repo.load(jur, year)
        report = audit_taxpack_interview(pack)
        assert report.errors == (), f"{pack.pack_key} audit errors: {report.errors}"
        assert report.warnings == (), f"{pack.pack_key} audit warnings: {report.warnings}"


def test_matrix_covers_every_curated_topic_in_all_6_packs(repo: TaxPackRepository) -> None:
    fed_pack = repo.load("federal", 2025)
    assert fed_pack.interview is not None
    assert {t.id for t in fed_pack.interview.topics} == {tid for tid, *_ in FEDERAL_MATRIX}

    for jur, cases in STATE_MATRIX.items():
        pack = repo.load(jur, 2025)
        assert pack.interview is not None
        assert {t.id for t in pack.interview.topics} == {tid for tid, *_ in cases}


@pytest.mark.parametrize(
    ("topic_id", "kwargs", "expected_forms", "expected_metrics"),
    FEDERAL_MATRIX,
    ids=[row[0] for row in FEDERAL_MATRIX],
)
def test_federal_topic_auto_activates_without_enabled_schedules(
    repo: TaxPackRepository,
    topic_id: str,
    kwargs: dict[str, Any],
    expected_forms: tuple[str, ...],
    expected_metrics: tuple[str, ...],
) -> None:
    model = _base_model("CA", **kwargs)
    assert model.enabled_schedules == ()
    fed_pack = repo.load("federal", 2025)
    unexposed = find_unexposed_fixture_inputs(fed_pack, topic_id, model)
    assert unexposed == [], f"{topic_id}: fixture uses inputs not exposed by topic UI: {unexposed}"

    ev = evaluate_return(model, repo)
    for fid in expected_forms:
        assert fid in ev.federal.active_form_ids, (
            f"{topic_id}: expected {fid} active, got decision={ev.federal.schedule_decisions.get(fid)}"
        )

    plan = build_interview_plan(
        model,
        ev.federal,
        taxpack=ev.packs["federal"],
        compiled_inputs=ev.compiled_inputs["federal"],
    )
    topic = next(t for t in plan.topics if t.id == topic_id)
    metric_labels = {m.label for m in topic.summary_metrics}
    topic_spec = fed_pack.interview.topics_by_id()[topic_id]  # type: ignore[union-attr]
    metric_sem_by_label = {m.label: m.semantic_id for m in topic_spec.summary_metrics}
    for label in expected_metrics:
        if label not in metric_labels:
            sem_id = metric_sem_by_label.get(label, "")
            missing = find_missing_inputs_for_semantic(ev.federal, sem_id) if sem_id else ()
            pytest.fail(
                f"{topic_id}: expected metric {label!r} ({sem_id}), got {topic.summary_metrics}. "
                f"Unanswered upstream inputs read by {sem_id}: {missing}"
            )


_STATE_PARAMS = [
    (jur, tid, kw, forms)
    for jur, cases in STATE_MATRIX.items()
    for tid, kw, forms in cases
]


@pytest.mark.parametrize(
    ("jur", "topic_id", "kwargs", "expected_forms"),
    _STATE_PARAMS,
    ids=[f"{jur}.{tid}" for jur, tid, *_ in _STATE_PARAMS],
)
def test_state_topic_auto_activates_without_enabled_schedules(
    repo: TaxPackRepository,
    jur: str,
    topic_id: str,
    kwargs: dict[str, Any],
    expected_forms: tuple[str, ...],
) -> None:
    model = _base_model(jur.upper(), **kwargs)
    assert model.enabled_schedules == ()
    state_pack = repo.load(jur, 2025)
    unexposed = find_unexposed_fixture_inputs(state_pack, topic_id, model)
    assert unexposed == [], (
        f"{jur}.{topic_id}: fixture uses inputs not exposed by topic UI: {unexposed}"
    )

    ev = evaluate_return(model, repo)
    res = ev.states[jur]
    for fid in expected_forms:
        assert fid in res.active_form_ids, (
            f"{jur}.{topic_id}: expected {fid} active, got decision={res.schedule_decisions.get(fid)}"
        )
    plan = build_interview_plan(
        model,
        res,
        taxpack=ev.packs[jur],
        compiled_inputs=ev.compiled_inputs[jur],
        federal_result=ev.federal,
    )
    assert any(t.id == topic_id for t in plan.topics)
