@decision_rule(target="ma.schedulec2", kind="schedule")
def schedule_c2_excess_deductions(context):
    elig_cite = instruction(
        "ma.source_documents.2025_schedule_c_2.section_0001",
        "Generally, taxpayers may not use excess 5.0% deductions to offset\ninterest (other than from Massachusetts banks), dividends and capi\xad\ntal gains income. However, where the taxpayer files a Massachusetts\nSchedule C or a Massachusetts Schedule E, Massachusetts law al\xad\nlows such offsets if the following requirements are met:",
    )
    determine = instruction(
        "ma.source_documents.2025_schedule_c_2.section_0001",
        "To determine if you have excess deductions, complete lines 1 through\n6. If line 6 is 0 or greater, you have no excess deductions. If line 6 is\nless than 0, you have excess deductions and should complete the\nremainder of Schedule C-2.",
    )
    line1_cite = instruction(
        "ma.source_documents.2025_schedule_c_2.section_0001",
        "1 Total 5.0% income or (loss) (from Form 1, line 10; Form 1-NR/PY, line 12; Form NRCR, line 5a; or Form 2, line 7)",
    )
    line3_cite = instruction(
        "ma.source_documents.2025_schedule_c_2.section_0001",
        "3 Abandoned Building Renovation Deduction (from Schedule C, line 30; Schedule E, line 57; or Form 2, Schedule E,\nline 3)",
    )
    line4_cite = instruction(
        "ma.source_documents.2025_schedule_c_2.section_0001",
        "4 Combine lines 1, 2 and 3",
    )
    line5_cite = instruction(
        "ma.source_documents.2025_schedule_c_2.section_0001",
        "5 Additional adjusted gross income deductions (from Form 1 or Form 1-NR/PY, Schedule Y, total of lines 2 through 9b\nand 10; or Form 2, line 8. See Form 2 instructions)",
    )
    line6_cite = instruction(
        "ma.source_documents.2025_schedule_c_2.section_0001",
        "6 Subtract line 5 from line 4",
    )

    schedule_c_net = semantic_value(context, "net_profit_or_loss", type="money")
    schedule_e_total = semantic_value(context, "total_schedule_e_income_or_loss", type="money")
    if schedule_c_net is None and schedule_e_total is None:
        return outcome(
            "not_applicable",
            reason="You are not filing Massachusetts Schedule C or Schedule E, so you cannot claim excess 5.0% deductions on Schedule C-2.",
            evidence=[elig_cite],
        )

    form1_income = semantic_value(context, "return.total_5_percent_income", type="money")
    form1_is_loss = semantic_value(context, "return.total_5_percent_income_is_loss", type="boolean")
    nrpy_income = semantic_value(context, "total_5_percent_income", type="money")
    nrpy_is_loss = semantic_value(context, "total_5_percent_income_is_loss", type="boolean")

    line1 = dollars(0)
    if form1_income is not None:
        line1 = form1_income
        if form1_is_loss == True and form1_income > dollars(0):
            line1 = dollars(0) - form1_income
    elif nrpy_income is not None:
        line1 = nrpy_income
        if nrpy_is_loss == True and nrpy_income > dollars(0):
            line1 = dollars(0) - nrpy_income

    line3_c = dollars(0)
    line3_e = semantic_value(
        context,
        "abandoned_building_renovation_deduction",
        type="money",
    )
    if schedule_c_net is not None:
        line3_fact = fact(
            context,
            "schedule_c_abandoned_building_renovation_deduction",
            type="money",
            label="Schedule C, line 30 Abandoned Building Renovation Deduction",
        )
        if line3_fact is None:
            line3_fact = fact(
                context,
                "abandoned_building_renovation_deduction",
                type="money",
                label="30 Abandoned Building Renovation Deduction",
            )
        if line3_fact is not None:
            line3_c = line3_fact
    if line3_c < dollars(0):
        line3_c = dollars(0) - line3_c

    line3_e_val = dollars(0)
    if line3_e is not None:
        line3_e_val = line3_e
    if line3_e_val < dollars(0):
        line3_e_val = dollars(0) - line3_e_val

    line3 = line3_c + line3_e_val
    line4 = line1 + line3

    y2 = semantic_value(
        context,
        "penalty_early_savings_withdrawal_deduction",
        type="money",
        blank="zero",
    )
    y3 = semantic_value(
        context,
        "deductible_alimony_paid",
        type="money",
        blank="zero",
    )
    y4a = semantic_value(
        context,
        "firefighter_police_officer_excludible_income",
        type="money",
        blank="zero",
    )
    y4b = semantic_value(
        context,
        "income_exempt_under_us_tax_treaty",
        type="money",
        blank="zero",
    )
    y5 = semantic_value(
        context,
        "moving_expenses_armed_forces_deduction",
        type="money",
        blank="zero",
    )
    y6 = semantic_value(
        context,
        "medical_savings_account_deduction",
        type="money",
        blank="zero",
    )
    y7 = semantic_value(
        context,
        "self_employed_health_insurance_deduction",
        type="money",
        blank="zero",
    )
    y8 = semantic_value(
        context,
        "health_savings_accounts_deduction",
        type="money",
        blank="zero",
    )
    y9a = semantic_value(
        context,
        "certain_qualified_deductions_from_us_form_1040",
        type="money",
        blank="zero",
    )
    y9b = semantic_value(
        context,
        "certain_business_expenses_from_us_form_1040",
        type="money",
        blank="zero",
    )
    y10 = semantic_value(
        context,
        "student_loan_interest_deduction",
        type="money",
        blank="zero",
    )
    line5 = y2 + y3 + y4a + y4b + y5 + y6 + y7 + y8 + y9a + y9b + y10

    line6 = line4 - line5

    if line6 < dollars(0):
        return outcome(
            "required",
            reason="Schedule C-2 line 6 is less than 0, so you have excess deductions and must complete the schedule.",
            evidence=[elig_cite, determine, line1_cite, line3_cite, line4_cite, line5_cite, line6_cite],
        )
    return outcome(
        "not_applicable",
        reason="Schedule C-2 line 6 is 0 or greater, so you have no excess deductions.",
        evidence=[elig_cite, determine, line1_cite, line3_cite, line4_cite, line5_cite, line6_cite],
    )
