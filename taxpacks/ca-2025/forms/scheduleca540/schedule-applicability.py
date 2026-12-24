@decision_rule(target="ca.scheduleca540", kind="schedule")
def scheduleca540_requirement(context):
    purpose = instruction("ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0005", "Use Schedule CA (540) to make adjustments to your federal adjusted gross income")
    columns = instruction("ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0013", "Use these columns to enter subtractions and additions to the federal amounts in")
    line10_cite = instruction("ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0033", "Add Section A, line 1z through line 7a, and Section B, line 1 through line 7, line 9a")
    line26_cite = instruction("ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0036", "Add line 11 through line 23 and line 25 in column B and column C.")
    transfer = instruction("ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0036", "Line 27, column B to Form 540, line 14.")
    part2_columns = instruction("ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0039", "Use these columns to enter subtractions and additions to the federal amounts in")
    checkbox_cite = instruction("ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0037", "Then check the box at the top of Schedule CA")
    federal_cite = instruction("ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0038", "Enter on line 1 through line 16 the same amounts you entered on your federal")
    line29_cite = instruction("ca.source_documents.2025_instructions_for_schedule_ca_540_ftb_ca_gov.section_0052", "Transfer the amount from line 28 to line 29.")

    # Exclude Form 540NR / nonresident / part-year resident returns (use Schedule CA (540NR) instead)
    return_form_ca = choice(context, "california_return_form_type", label="Which California individual income tax return are you filing?", options={"form_540": "Form 540", "form_540_2ez": "Form 540 2EZ", "form_540nr": "Form 540NR"})
    if return_form_ca == "form_540nr" or return_form_ca == "form_540_2ez":
        return outcome("not_applicable", reason="Schedule CA (540) applies only to Form 540 full-year resident returns, not Form 540NR or Form 540 2EZ.", evidence=[purpose])
    tp_res_ca = choice(context, "taxpayer_ca_residency_status", label="1 My California (CA) Residency (Check one) a Myself", options={"nonresident": "Nonresident", "part_year_resident": "Part-year resident", "resident": "Resident"})
    if tp_res_ca == "nonresident" or tp_res_ca == "part_year_resident":
        return outcome("not_applicable", reason="Nonresidents and part-year residents must use Schedule CA (540NR), not Schedule CA (540).", evidence=[purpose])

    # Upstream other-schedule adjustments that flow into Schedule CA (540)
    cap_gain_sub = semantic_value(context, "capital_gain_loss.schedule_ca_subtraction", type="money", blank="zero")
    cap_gain_add = semantic_value(context, "capital_gain_loss.schedule_ca_addition", type="money", blank="zero")
    ord_gain_sub = semantic_value(context, "ordinary_gain_or_loss_adjustment_subtraction", type="money", blank="zero")
    ord_gain_add = semantic_value(context, "ordinary_gain_or_loss_adjustment_addition", type="money", blank="zero")
    moving_ded = semantic_value(context, "moving_expense.deduction", type="money", blank="zero")
    nol_used_1 = semantic_value(context, "prior_year_nol_amount_used_row_1", type="money", blank="zero")
    nol_used_2 = semantic_value(context, "prior_year_nol_amount_used_row_2", type="money", blank="zero")
    nol_used_3 = semantic_value(context, "prior_year_nol_amount_used_row_3", type="money", blank="zero")
    nol_used_4 = semantic_value(context, "prior_year_nol_amount_used_row_4", type="money", blank="zero")
    pal_c = semantic_value(context, "schedule_c_activities_california_adjustment", type="money", blank="zero")
    pal_e = semantic_value(context, "schedule_e_activities_california_adjustment", type="money", blank="zero")
    pal_f = semantic_value(context, "schedule_f_activities_california_adjustment", type="money", blank="zero")
    dep_sub = semantic_value(context, "depreciation_excess_california_over_federal", type="money", blank="zero")
    dep_add = semantic_value(context, "depreciation_excess_federal_over_california", type="money", blank="zero")
    amort_sub = semantic_value(context, "amortization_excess_california_over_federal", type="money", blank="zero")
    amort_add = semantic_value(context, "amortization_excess_federal_over_california", type="money", blank="zero")
    child_3803 = semantic_value(context, "child_income_exceeding_base_amount", type="money", blank="zero")
    ftb5870a_a = semantic_value(context, "ca.form5870a.part_2.section_a.line_2", type="money", blank="zero")
    ftb5870a_b = semantic_value(context, "ca.form5870a.part_2.section_b.line_4", type="money", blank="zero")
    reimb_3913 = semantic_value(context, "moving_expense.reimbursements_not_in_w2", type="money", blank="zero")
    exp_3913 = semantic_value(context, "moving_expense.total_expenses", type="money", blank="zero")

    if (
        cap_gain_sub != dollars(0)
        or cap_gain_add != dollars(0)
        or ord_gain_sub != dollars(0)
        or ord_gain_add != dollars(0)
        or nol_used_1 != dollars(0)
        or nol_used_2 != dollars(0)
        or nol_used_3 != dollars(0)
        or nol_used_4 != dollars(0)
        or pal_c != dollars(0)
        or pal_e != dollars(0)
        or pal_f != dollars(0)
        or dep_sub != dollars(0)
        or dep_add != dollars(0)
        or amort_sub != dollars(0)
        or amort_add != dollars(0)
        or ftb5870a_a != dollars(0)
        or ftb5870a_b != dollars(0)
    ):
        return outcome("required", reason="Part I has a California subtraction or addition from another schedule", evidence=[columns, transfer])

    fed_8814 = fact(
        context,
        "federal_form_8814_line_6",
        type="money",
        label="Federal Form 8814, line 6 amount",
    )
    fed_8814_amt = fed_8814 if fed_8814 is not None else dollars(0)
    if child_3803 != fed_8814_amt:
        return outcome("required", reason="Part I line 8z has a California adjustment from form FTB 3803 line 6", evidence=[columns, transfer])

    if moving_ded != dollars(0) or reimb_3913 > exp_3913:
        is_military = choice(
            context,
            "taxpayer.is_military_member",
            label="Are you a military member?",
            options={"no": "No", "yes": "Yes"},
        )
        if is_military != "yes":
            return outcome("required", reason="Part I has a non-military moving expense adjustment from form FTB 3913", evidence=[columns, transfer])

    # Automatic California nonconformity federal income/adjustment items (excluding line 8g Alaska PFD)
    nonconformity_facts = [
        fact(context, "taxable_social_security_benefits_federal", type="money", label="Taxable social security benefits (federal)"),
        fact(context, "unemployment_compensation_federal", type="money", label="Unemployment compensation (federal)"),
        fact(context, "taxable_refunds_credits_offsets_of_state_and_local_income_taxes_federal", type="money", label="Taxable refunds, credits, or offsets of state and local income taxes (federal)"),
        fact(context, "health_savings_account_deduction_federal", type="money", label="Health savings account deduction (federal)"),
        fact(context, "federal_net_operating_loss_federal", type="money", label="Federal net operating loss (federal)"),
        fact(context, "foreign_earned_income_exclusion_federal", type="money", label="Foreign earned income exclusion (federal)"),
        fact(context, "irc_section_951_a_inclusion_federal", type="money", label="IRC Section 951(a) inclusion (federal)"),
        fact(context, "irc_section_951a_a_inclusion_federal", type="money", label="IRC Section 951A(a) inclusion (federal)"),
        fact(context, "irc_section_461_l_excess_business_loss_adjustment_federal", type="money", label="IRC Section 461(l) excess business loss adjustment (federal)"),
        fact(context, "educator_expenses_federal", type="money", label="Educator expenses (federal)"),
        fact(context, "attorney_fees_and_court_costs_irs_award_federal", type="money", label="Attorney fees and court costs paid in connection with an IRS whistleblower award - Federal Amounts"),
        fact(context, "housing_deduction_form_2555_federal", type="money", label="Housing deduction from Form 2555 (federal)"),
    ]
    for amt in nonconformity_facts:
        if amt is not None and amt != dollars(0):
            return outcome("required", reason="Part I has a California nonconformity subtraction or addition to federal AGI", evidence=[columns, transfer])

    # Line 21 Student loan interest adjustment for non-CA domiciled military spouse in community property state
    student_loan_fed = fact(context, "student_loan_interest_deduction_federal", type="money", label="Student loan interest deduction (federal)")
    if student_loan_fed is not None and student_loan_fed > dollars(0):
        is_mil_spouse = fact(
            context,
            "spouse_of_non_ca_domiciled_military_in_community_property_state",
            type="boolean",
            label="Spouse/RDP of a non-California domiciled military taxpayer residing in a community property state",
        )
        if is_mil_spouse:
            return outcome("required", reason="Part I line 21 student loan interest adjustment applies to a non-California domiciled military spouse", evidence=[columns, transfer])

    # Direct Part I income/adjustment subtraction and addition facts
    part1_diff_facts = [
        fact(context, "wages_salaries_tips_subtractions", type="money", label="Wages, salaries, tips subtractions"),
        fact(context, "wages_salaries_tips_additions", type="money", label="Wages, salaries, tips additions"),
        fact(context, "household_employee_wages_not_reported_subtractions", type="money", label="Household employee wages not reported on Form(s) W-2 subtractions"),
        fact(context, "household_employee_wages_not_reported_additions", type="money", label="Household employee wages not reported on Form(s) W-2 additions"),
        fact(context, "tip_income_not_reported_subtractions", type="money", label="Tip income not reported on line 1a subtractions"),
        fact(context, "tip_income_not_reported_additions", type="money", label="Tip income not reported on line 1a additions"),
        fact(context, "medicaid_waiver_payments_not_reported_subtractions", type="money", label="Medicaid waiver payments not reported on Form(s) W-2 subtractions"),
        fact(context, "medicaid_waiver_payments_not_reported_additions", type="money", label="Medicaid waiver payments not reported on Form(s) W-2 additions"),
        fact(context, "taxable_dependent_care_benefits_subtractions", type="money", label="Taxable dependent care benefits subtractions"),
        fact(context, "taxable_dependent_care_benefits_additions", type="money", label="Taxable dependent care benefits additions"),
        fact(context, "employer_provided_adoption_benefits_subtractions", type="money", label="Employer-provided adoption benefits subtractions"),
        fact(context, "employer_provided_adoption_benefits_additions", type="money", label="Employer-provided adoption benefits additions"),
        fact(context, "wages_from_form_8919_subtractions", type="money", label="Wages from Form 8919 subtractions"),
        fact(context, "wages_from_form_8919_additions", type="money", label="Wages from Form 8919 additions"),
        fact(context, "other_earned_income_subtractions", type="money", label="Other earned income subtractions"),
        fact(context, "other_earned_income_additions", type="money", label="Other earned income additions"),
        fact(context, "nontaxable_combat_pay_election_additions", type="money", label="Nontaxable combat pay election additions"),
        fact(context, "taxable_interest_subtractions", type="money", label="Taxable interest subtractions"),
        fact(context, "taxable_interest_additions", type="money", label="Taxable interest additions"),
        fact(context, "ordinary_dividends_subtractions", type="money", label="Ordinary dividends subtractions"),
        fact(context, "ordinary_dividends_additions", type="money", label="Ordinary dividends additions"),
        fact(context, "taxable_ira_distributions_subtractions", type="money", label="Taxable IRA distributions subtractions"),
        fact(context, "taxable_ira_distributions_additions", type="money", label="Taxable IRA distributions additions"),
        fact(context, "taxable_pensions_and_annuities_subtractions", type="money", label="Taxable pensions and annuities subtractions"),
        fact(context, "taxable_pensions_and_annuities_additions", type="money", label="Taxable pensions and annuities additions"),
        fact(context, "business_income_or_loss_subtractions", type="money", label="Business income or loss subtractions"),
        fact(context, "business_income_or_loss_additions", type="money", label="Business income or loss additions"),
        fact(context, "rental_real_estate_royalties_partnerships_s_corporations_trusts_subtractions", type="money", label="Rental real estate, royalties, partnerships, S corporations, trusts subtractions"),
        fact(context, "rental_real_estate_royalties_partnerships_s_corporations_trusts_additions", type="money", label="Rental real estate, royalties, partnerships, S corporations, trusts additions"),
        fact(context, "farm_income_or_loss_subtractions", type="money", label="Farm income or loss subtractions"),
        fact(context, "farm_income_or_loss_additions", type="money", label="Farm income or loss additions"),
        fact(context, "gambling_income_subtractions", type="money", label="Gambling income subtractions"),
        fact(context, "cancellation_of_debt_subtractions", type="money", label="Cancellation of debt subtractions"),
        fact(context, "cancellation_of_debt_additions", type="money", label="Cancellation of debt additions"),
        fact(context, "income_from_form_8853_additions", type="money", label="Income from Form 8853 additions"),
        fact(context, "income_from_form_8889_subtractions", type="money", label="Income from Form 8889 subtractions"),
        fact(context, "digital_assets_received_as_ordinary_income_subtractions", type="money", label="Digital assets received as ordinary income subtractions"),
        fact(context, "digital_assets_received_as_ordinary_income_additions", type="money", label="Digital assets received as ordinary income additions"),
        fact(context, "other_income_subtractions", type="money", label="Other income subtractions"),
        fact(context, "other_income_additions", type="money", label="Other income additions"),
        fact(context, "alimony_received_additions", type="money", label="Alimony received additions"),
        fact(context, "alimony_paid_additions", type="money", label="Alimony paid additions"),
        fact(context, "certain_business_expenses_reservists_performing_artists_fee_basis_government_officials_subtractions", type="money", label="Certain business expenses of reservists, performing artists, and fee-basis government officials subtractions"),
        fact(context, "certain_business_expenses_reservists_performing_artists_fee_basis_government_officials_additions", type="money", label="Certain business expenses of reservists, performing artists, and fee-basis government officials additions"),
        fact(context, "ira_deduction_subtractions", type="money", label="IRA deduction subtractions"),
        fact(context, "ira_deduction_additions", type="money", label="IRA deduction additions"),
        fact(context, "self_employed_health_insurance_deduction_subtractions", type="money", label="Self-employed health insurance deduction subtractions"),
        fact(context, "deductible_part_of_self_employment_tax_subtractions", type="money", label="Deductible part of self-employment tax subtractions"),
        fact(context, "deductible_expenses_rental_personal_property_subtractions", type="money", label="Deductible expenses related to income from the rental of personal property subtractions"),
        fact(context, "deductible_expenses_rental_personal_property_additions", type="money", label="Deductible expenses related to income from the rental of personal property additions"),
        fact(context, "reforestation_amortization_and_expenses_subtractions", type="money", label="Reforestation amortization and expenses subtractions"),
        fact(context, "contributions_to_irc_section_501_c_18_d_pension_plans_subtractions", type="money", label="Contributions to IRC Section 501(c)(18)(D) pension plans subtractions"),
        fact(context, "contributions_to_irc_section_501_c_18_d_pension_plans_additions", type="money", label="Contributions to IRC Section 501(c)(18)(D) pension plans additions"),
        fact(context, "contributions_by_certain_chaplains_to_irc_section_403_b_plans_subtractions", type="money", label="Contributions by certain chaplains to IRC Section 403(b) plans subtractions"),
        fact(context, "contributions_by_certain_chaplains_to_irc_section_403_b_plans_additions", type="money", label="Contributions by certain chaplains to IRC Section 403(b) plans additions"),
        fact(context, "other_adjustments_subtractions", type="money", label="Other adjustments subtractions"),
        fact(context, "other_adjustments_additions", type="money", label="Other adjustments additions"),
        fact(context, "nol_deduction_ftb_3805z_3807_3809_subtractions", type="money", label="NOL deduction from forms FTB 3805Z, 3807, or 3809 subtractions"),
        fact(context, "irc_section_461_l_excess_business_loss_adjustment_additions", type="money", label="IRC Section 461(l) excess business loss adjustment additions"),
        fact(context, "stock_options_additions", type="money", label="Stock options additions"),
    ]
    for amt in part1_diff_facts:
        if amt is not None and amt != dollars(0):
            return outcome("required", reason="Part I line 10 or line 26 has a California subtraction or addition", evidence=[columns, line10_cite, line26_cite])

    # Part II itemized deduction adjustments and elections
    inv_int_adj = semantic_value(context, "california_investment_interest_expense_deduction_adjustment", type="money", blank="zero")
    part2_diff_facts = [
        fact(context, "medical_and_dental_expenses_additions", type="money", label="Medical and dental expenses additions"),
        fact(context, "other_taxes_subtractions", type="money", label="Other taxes subtractions"),
        fact(context, "other_taxes_additions", type="money", label="Other taxes additions"),
        fact(context, "total_home_mortgage_interest_and_points_subtractions", type="money", label="Home mortgage interest and points subtractions"),
        fact(context, "home_mortgage_interest_and_points_form_1098_additions", type="money", label="Home mortgage interest and points Form 1098 additions"),
        fact(context, "home_mortgage_interest_not_reported_form_1098_additions", type="money", label="Home mortgage interest not reported on Form 1098 additions"),
        fact(context, "points_not_reported_form_1098_additions", type="money", label="Points not reported on Form 1098 additions"),
        fact(context, "gifts_by_cash_or_check_subtractions", type="money", label="Gifts by cash or check subtractions"),
        fact(context, "gifts_by_cash_or_check_additions", type="money", label="Gifts by cash or check additions"),
        fact(context, "gifts_other_than_by_cash_or_check_subtractions", type="money", label="Gifts other than by cash or check subtractions"),
        fact(context, "gifts_other_than_by_cash_or_check_additions", type="money", label="Gifts other than by cash or check additions"),
        fact(context, "gifts_carryover_from_prior_year_subtractions", type="money", label="Gifts carryover from prior year subtractions"),
        fact(context, "gifts_carryover_from_prior_year_additions", type="money", label="Gifts carryover from prior year additions"),
        fact(context, "casualty_or_theft_losses_subtractions", type="money", label="Casualty or theft losses subtractions"),
        fact(context, "casualty_or_theft_losses_additions", type="money", label="Casualty or theft losses additions"),
        fact(context, "other_itemized_deductions_subtractions", type="money", label="Other itemized deductions subtractions"),
        fact(context, "other_itemized_deductions_additions", type="money", label="Other itemized deductions additions"),
        fact(context, "other_itemized_deductions_adjustments_amount", type="money", label="Other itemized deductions adjustments amount"),
    ]
    if inv_int_adj != dollars(0):
        return outcome("required", reason="Part II itemized deductions have a California investment interest adjustment", evidence=[part2_columns])
    for amt in part2_diff_facts:
        if amt is not None and amt != dollars(0):
            return outcome("required", reason="Part II itemized deductions have a California subtraction or addition", evidence=[part2_columns])

    checked = fact(context, "did_not_itemize_federal_itemize_california", type="boolean", label="Check the box if you did NOT itemize for federal but will itemize for California")
    if checked is True:
        return outcome("required", reason="Taxpayer did not itemize federally but will itemize for California", evidence=[checkbox_cite])

    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married/RDP filing jointly",
            "married_filing_separately": "Married/RDP filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
        },
    )
    if filing_status == "married_filing_separately":
        spouse_itemizes = fact(context, "spouse_itemizes_deductions", type="boolean", label="Does your spouse/RDP itemize deductions on a separate return?")
        if spouse_itemizes is True:
            return outcome("required", reason="Spouse/RDP itemizes deductions on a separate return, requiring Part II of Schedule CA (540)", evidence=[line29_cite])

    federal_itemized_facts = [
        fact(context, "medical_and_dental_expenses", type="money", label="Medical and dental expenses"),
        fact(context, "state_and_local_income_or_sales_taxes_federal", type="money", label="State and local income or sales taxes (federal)"),
        fact(context, "state_and_local_real_estate_taxes_federal", type="money", label="State and local real estate taxes (federal)"),
        fact(context, "state_and_local_personal_property_taxes_federal", type="money", label="State and local personal property taxes (federal)"),
        fact(context, "other_taxes_federal", type="money", label="Other taxes (federal)"),
        fact(context, "home_mortgage_interest_and_points_form_1098_federal", type="money", label="Home mortgage interest and points reported on Form 1098 (federal)"),
        fact(context, "home_mortgage_interest_not_reported_form_1098_federal", type="money", label="Home mortgage interest not reported on Form 1098 (federal)"),
        fact(context, "points_not_reported_form_1098_federal", type="money", label="Points not reported on Form 1098 (federal)"),
        fact(context, "investment_interest_federal", type="money", label="Investment interest (federal)"),
        fact(context, "gifts_by_cash_or_check_federal", type="money", label="Gifts by cash or check (federal)"),
        fact(context, "gifts_other_than_by_cash_or_check_federal", type="money", label="Gifts other than by cash or check (federal)"),
        fact(context, "gifts_carryover_from_prior_year_federal", type="money", label="Gifts carryover from prior year (federal)"),
        fact(context, "casualty_or_theft_losses_federal", type="money", label="Casualty or theft losses (federal)"),
        fact(context, "other_itemized_deductions_federal", type="money", label="Other itemized deductions (federal)"),
        fact(context, "unreimbursed_employee_expenses", type="money", label="Unreimbursed employee expenses"),
        fact(context, "tax_preparation_fees", type="money", label="Tax preparation fees"),
        fact(context, "other_expenses_amount", type="money", label="Other expenses amount"),
    ]
    for amt in federal_itemized_facts:
        if amt is not None and amt > dollars(0):
            return outcome("required", reason="Federal itemized deductions are present, so line 30 must be completed to determine Form 540 line 18", evidence=[federal_cite, line29_cite])

    return outcome("not_applicable", reason="No Part I adjustments and the taxpayer takes the standard deduction; no differences to report", evidence=[purpose])
