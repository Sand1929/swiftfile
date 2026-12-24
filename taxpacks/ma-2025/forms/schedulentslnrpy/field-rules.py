@field_rule(target="ma.source_documents.2025_schedule_nts_l_nrpy.page_1.field_1", type="text", mode="user_entry")
def schedule_nts_l_nrpy_taxpayer_first_name(context):
    first_name = fact(context, "taxpayer_first_name", type="text", label="First name")
    return value(first_name, evidence=[embedded("FIRST NAME")])


@field_rule(target="ma.source_documents.2025_schedule_nts_l_nrpy.page_1.field_2", type="text", mode="user_entry")
def schedule_nts_l_nrpy_taxpayer_middle_initial(context):
    middle_initial = fact(context, "taxpayer_middle_initial", type="text", label="Middle initial")
    return value(middle_initial, evidence=[embedded("M.I.")])


@field_rule(target="ma.source_documents.2025_schedule_nts_l_nrpy.page_1.field_3", type="text", mode="user_entry")
def schedule_nts_l_nrpy_taxpayer_last_name(context):
    last_name = fact(context, "taxpayer_last_name", type="text", label="Last name")
    return value(last_name, evidence=[embedded("LAST NAME")])


@field_rule(target="ma.source_documents.2025_schedule_nts_l_nrpy.page_1.field_4", type="text", mode="user_entry")
def schedule_nts_l_nrpy_taxpayer_ssn(context):
    ssn = fact(context, "taxpayer_ssn", type="text", label="Social Security number")
    return value(ssn, evidence=[embedded("SOCIAL SECURITY NUMBER")])


@field_rule(
    target="ma.source_documents.2025_schedule_nts_l_nrpy.page_1.field_5",
    type="money",
    mode="calculated",
    provides="schedule_nts_l_nrpy_five_percent_income",
)
def schedule_nts_l_nrpy_line_1_five_percent_income(context):
    five_percent_income = semantic_value(context, "total_5_percent_income", type="money")
    is_loss = semantic_value(context, "total_5_percent_income_is_loss", type="boolean")
    source = embedded("5.0% income from this return (from Form 1-NR/PY, line 12).")
    if five_percent_income is None:
        return no_value(evidence=[source])
    if is_loss is True or five_percent_income < dollars(0):
        return value(dollars(0), evidence=[source])
    return value(five_percent_income, evidence=[source])

@field_rule(
    target="ma.source_documents.2025_schedule_nts_l_nrpy.page_1.field_6",
    type="money",
    mode="calculated",
    provides="adjustments_to_income_sched_y",
)
def schedule_nts_l_nrpy_line_2_adjustments_to_income(context):
    sched_y_2 = semantic_value(
        context,
        "penalty_early_savings_withdrawal_deduction",
        type="money",
        blank="zero",
    )
    sched_y_3 = semantic_value(
        context,
        "deductible_alimony_paid",
        type="money",
        blank="zero",
    )
    sched_y_4a = semantic_value(
        context,
        "firefighter_police_officer_excludible_income",
        type="money",
        blank="zero",
    )
    sched_y_4b = semantic_value(
        context,
        "income_exempt_under_us_tax_treaty",
        type="money",
        blank="zero",
    )
    sched_y_5 = semantic_value(
        context,
        "moving_expenses_armed_forces_deduction",
        type="money",
        blank="zero",
    )
    sched_y_6 = semantic_value(
        context,
        "medical_savings_account_deduction",
        type="money",
        blank="zero",
    )
    sched_y_7 = semantic_value(
        context,
        "self_employed_health_insurance_deduction",
        type="money",
        blank="zero",
    )
    sched_y_8 = semantic_value(
        context,
        "health_savings_accounts_deduction",
        type="money",
        blank="zero",
    )
    sched_y_9a = semantic_value(
        context,
        "certain_qualified_deductions_from_us_form_1040",
        type="money",
        blank="zero",
    )
    sched_y_9b = semantic_value(
        context,
        "certain_business_expenses_from_us_form_1040",
        type="money",
        blank="zero",
    )
    sched_y_10 = semantic_value(
        context,
        "student_loan_interest_deduction",
        type="money",
        blank="zero",
    )
    source = embedded(
        "Adjustments to income (enter the total of Schedule Y, lines 2 through 9b and line 10)"
    )
    total = (
        sched_y_2
        + sched_y_3
        + sched_y_4a
        + sched_y_4b
        + sched_y_5
        + sched_y_6
        + sched_y_7
        + sched_y_8
        + sched_y_9a
        + sched_y_9b
        + sched_y_10
    )
    return value(total, evidence=[source])


@field_rule(
    target="ma.source_documents.2025_schedule_nts_l_nrpy.page_1.field_7",
    type="money",
    mode="calculated",
    provides="adjusted_five_pct_income",
)
def schedule_nts_l_nrpy_line_3_adjusted_five_percent_income(context):
    line_1 = field(
        context,
        "ma.source_documents.2025_schedule_nts_l_nrpy.page_1.field_5",
        type="money",
        blank="zero",
    )
    line_2 = field(
        context,
        "ma.source_documents.2025_schedule_nts_l_nrpy.page_1.field_6",
        type="money",
        blank="zero",
    )
    source = embedded(
        "Adjusted 5.0% income from this return. Subtract line 2 from line 1. Not less than 0."
    )
    return value(max(dollars(0), line_1 - line_2), evidence=[source])


@field_rule(
    target="ma.source_documents.2025_schedule_nts_l_nrpy.page_1.field_8",
    type="money",
    mode="copied",
)
def schedule_nts_l_nrpy_line_5_adjusted_gross_interest_dividends_and_capital_gains(context):
    sched_b_line_35 = semantic_value(
        context,
        "adjusted_gross_interest_dividends_and_certain_capital_gains",
        type="money",
    )
    ev1 = embedded(
        "Adjusted gross interest, dividends and certain capital gains (from Schedule B, line 35). If there is no"
    )
    ev2 = embedded(
        "entry in Schedule B, line 35, or if not filing Schedule B, enter the amount from Form 1-NR/PY, line 24."
    )
    ev3 = embedded("Not less than 0.")
    if sched_b_line_35 is not None:
        return value(max(dollars(0), sched_b_line_35), evidence=[ev1, ev2, ev3])
    form_1_nrpy_line_24 = semantic_value(
        context,
        "taxable_interest_and_dividends",
        type="money",
    )
    if form_1_nrpy_line_24 is not None:
        return value(max(dollars(0), form_1_nrpy_line_24), evidence=[ev1, ev2, ev3])
    divs = fact(
        context,
        "ordinary_dividends",
        type="money",
        label="Total ordinary dividends",
        description="Total ordinary dividends when Schedule B is not attached.",
    )
    non_ma_int = fact(
        context,
        "total_interest_income",
        type="money",
        label="Total interest income",
        description="Total taxable interest income when Schedule B is not attached.",
    )
    if divs is not None or non_ma_int is not None:
        amt = (divs if divs is not None else dollars(0)) + (
            non_ma_int if non_ma_int is not None else dollars(0)
        )
        return value(max(dollars(0), amt), evidence=[ev1, ev2, ev3])
    return no_value(evidence=[ev1, ev2, ev3])


@field_rule(
    target="ma.source_documents.2025_schedule_nts_l_nrpy.page_1.field_9",
    type="money",
    mode="calculated",
    provides="schedule_nts_l_nrpy_long_term_capital_gain_income",
)
def schedule_nts_l_nrpy_line_6_long_term_capital_gain_income(context):
    dis_line_22 = semantic_value(
        context,
        "subtotal_subtract_line_21_from_line_20",
        type="money",
    )
    dis_col_a = semantic_value(
        context,
        "subtotal_subtract_line_6_from_line_5_col_a",
        type="money",
    )
    dis_col_b = semantic_value(
        context,
        "subtotal_subtract_line_6_from_line_5_col_b",
        type="money",
    )
    dis_col_c = semantic_value(
        context,
        "subtotal_subtract_line_6_from_line_5_col_c",
        type="money",
    )
    dis_col_d = semantic_value(
        context,
        "subtotal_subtract_line_6_from_line_5_col_d",
        type="money",
    )
    dis_col_e = semantic_value(
        context,
        "subtotal_subtract_line_6_from_line_5_col_e",
        type="money",
    )
    dis_col_f = semantic_value(
        context,
        "subtotal_subtract_line_6_from_line_5_col_f",
        type="money",
    )
    source = embedded("Long-term capital gain income. From Schedule D, line 19. Not less than 0.")
    has_dis_values = (
        dis_line_22 is not None
        or dis_col_a is not None
        or dis_col_b is not None
        or dis_col_c is not None
        or dis_col_d is not None
        or dis_col_e is not None
        or dis_col_f is not None
    )
    use_dis = has_dis_values
    if not use_dis:
        filing_dis = fact(
            context,
            "return.is_filing_schedule_d_is",
            type="boolean",
            label="Filing Schedule D-IS, Installment Sales",
        )
        if filing_dis is True:
            use_dis = True
    if use_dis:
        total_dis = dollars(0)
        if dis_line_22 is not None:
            total_dis = total_dis + dis_line_22
        if dis_col_a is not None:
            total_dis = total_dis + dis_col_a
        if dis_col_b is not None:
            total_dis = total_dis + dis_col_b
        if dis_col_c is not None:
            total_dis = total_dis + dis_col_c
        if dis_col_d is not None:
            total_dis = total_dis + dis_col_d
        if dis_col_e is not None:
            total_dis = total_dis + dis_col_e
        if dis_col_f is not None:
            total_dis = total_dis + dis_col_f
        return value(max(dollars(0), total_dis), evidence=[source])
    sched_d_line_19 = semantic_value(
        context,
        "capital_gains_subtotal_line_19_amount",
        type="money",
    )
    if sched_d_line_19 is None:
        return no_value(evidence=[source])
    return value(max(dollars(0), sched_d_line_19), evidence=[source])

@field_rule(target="ma.source_documents.2025_schedule_nts_l_nrpy.page_1.field_10", type="boolean", mode="user_entry")
def schedule_nts_l_nrpy_line_7_is_loss(context):
    source = embedded("Income/loss not included above in lines 1-6 while nonresident/part-year resident. See instructions.")
    is_loss = fact(context, "income_not_included_lines_1_to_6_is_loss", type="boolean", label="Income/loss not included above in lines 1-6 while nonresident/part-year resident (fill in if loss)")
    if is_loss is None:
        return no_value(evidence=[source])
    return value(is_loss, evidence=[source])

@field_rule(target="ma.source_documents.2025_schedule_nts_l_nrpy.page_1.field_11", type="money", mode="user_entry")
def schedule_nts_l_nrpy_line_7_amount(context):
    source = embedded("Income/loss not included above in lines 1-6 while nonresident/part-year resident. See instructions.")
    amount = fact(context, "income_not_included_lines_1_to_6", type="money", label="Income/loss not included above in lines 1-6 while nonresident/part-year resident")
    if amount is None:
        return no_value(evidence=[source])
    return value(amount, evidence=[source])

@field_rule(target="ma.source_documents.2025_schedule_nts_l_nrpy.page_1.field_12", type="money", mode="calculated",
            provides="total_income")
def schedule_nts_l_nrpy_line_8(context):
    source = embedded("Total income. Combine lines 3 through 7. Not less than 0.")
    line_3 = field(context, "ma.source_documents.2025_schedule_nts_l_nrpy.page_1.field_7", type="money", blank="zero")
    line_5 = field(context, "ma.source_documents.2025_schedule_nts_l_nrpy.page_1.field_8", type="money", blank="zero")
    line_6 = field(context, "ma.source_documents.2025_schedule_nts_l_nrpy.page_1.field_9", type="money", blank="zero")
    line_7_is_loss = field(context, "ma.source_documents.2025_schedule_nts_l_nrpy.page_1.field_10", type="boolean")
    line_7_amount = field(context, "ma.source_documents.2025_schedule_nts_l_nrpy.page_1.field_11", type="money", blank="zero")

    if line_7_is_loss:
        total = line_3 + line_5 + line_6 - line_7_amount
    else:
        total = line_3 + line_5 + line_6 + line_7_amount

    if total < dollars(0):
        total = dollars(0)
    return value(total, evidence=[source])

@field_rule(target="ma.source_documents.2025_schedule_nts_l_nrpy.page_1.field_13", type="money", mode="user_entry")
def schedule_nts_l_nrpy_line_9(context):
    source = embedded("Additional adjustments to income while a nonresident/part-year resident. See instructions.")
    amount = fact(context, "additional_adjustments_to_income", type="money", label="Additional adjustments to income while a nonresident/part-year resident")
    if amount is None:
        return no_value(evidence=[source])
    return value(amount, evidence=[source])

@field_rule(target="ma.source_documents.2025_schedule_nts_l_nrpy.page_1.field_14", type="money", mode="calculated",
            provides="schedule_nts_l_nrpy_massachusetts_adjusted_gross_income")
def schedule_nts_l_nrpy_line_10(context):
    source = embedded("Massachusetts Adjusted Gross Income (AGI). Subtract line 9 from line 8. Not less than 0.")
    line_8 = field(context, "ma.source_documents.2025_schedule_nts_l_nrpy.page_1.field_12", type="money", blank="zero")
    line_9 = field(context, "ma.source_documents.2025_schedule_nts_l_nrpy.page_1.field_13", type="money", blank="zero")
    diff = line_8 - line_9
    if diff < dollars(0):
        diff = dollars(0)
    return value(diff, evidence=[source])

@field_rule(
    target="ma.source_documents.2025_schedule_nts_l_nrpy.page_1.field_15",
    type="money",
    mode="calculated",
    provides="no_tax_status_threshold_mfj_hoh",
)
def schedule_nts_l_nrpy_line_11_no_tax_status_threshold_mfj_hoh(context):
    residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    source_1 = embedded(
        "11 If married and filing a joint return, multiply the number of dependents (from Form 1-NR/PY, line 4b)"
    )
    source_2 = embedded(
        "by $1,000 and add $16,400 to that amount. If head of household, multiply the number of dependents"
    )
    source_3 = embedded(
        "(from Form 1-NR/PY, line 4b) by $1,000 and add $14,400 to that amount. If line 10 is less than or"
    )
    source_4 = embedded(
        "equal to line 11, you qualify for No Tax Status. See the instructions for Form 1-NR/PY, line 31."
    )
    if residency == "nonresident_composite_return":
        return no_value(evidence=[source_1, source_2, source_3, source_4])
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
        },
    )
    if filing_status not in ("married_filing_jointly", "head_of_household"):
        return no_value(evidence=[source_1, source_2, source_3, source_4])
    dependent_exemption = semantic_value(
        context, "dependent_exemption_amount", type="money", blank="zero"
    )
    if filing_status == "married_filing_jointly":
        return value(
            dollars(16400) + dependent_exemption,
            evidence=[source_1, source_2, source_4],
        )
    return value(
        dollars(14400) + dependent_exemption,
        evidence=[source_2, source_3, source_4],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_nts_l_nrpy.page_1.field_16",
    type="money",
    mode="calculated",
    provides="limited_income_credit_threshold_mfj_hoh",
)
def schedule_nts_l_nrpy_line_12_limited_income_credit_threshold_mfj_hoh(context):
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
        },
    )
    line_10 = field(
        context,
        "ma.source_documents.2025_schedule_nts_l_nrpy.page_1.field_14",
        type="money",
    )
    line_11 = field(
        context,
        "ma.source_documents.2025_schedule_nts_l_nrpy.page_1.field_15",
        type="money",
    )
    source_1 = embedded(
        "12 If you do not qualify for No Tax Status and you are married and filing a joint return, multiply the"
    )
    source_2 = embedded(
        "number of dependents (from Form 1-NR/PY, line 4b) by $1,750 and add $28,700 to that amount."
    )
    source_3 = embedded(
        "If head of household, multiply the number of dependents (from Form 1-NR/PY, line 4b) by $1,750"
    )
    source_4 = embedded(
        "and add $25,200 to that amount. Enter the result here. If line 10 is less than or equal to line 12,"
    )
    source_5 = embedded(
        "you may qualify for the Limited Income Credit. Go to line 13."
    )
    source_dep_unit = embedded(
        "by $1,000 and add $16,400 to that amount. If head of household, multiply the number of dependents"
    )
    if filing_status not in ("married_filing_jointly", "head_of_household"):
        return no_value(evidence=[source_1, source_2, source_3, source_4, source_5])
    if line_10 is None or line_11 is None or line_10 <= line_11:
        return no_value(evidence=[source_1, source_2, source_3, source_4, source_5])
    dependent_exemption = semantic_value(
        context, "dependent_exemption_amount", type="money", blank="zero"
    )
    dependent_addition = round_dollars((dependent_exemption / 1000) * 1750)
    if filing_status == "married_filing_jointly":
        return value(
            dollars(28700) + dependent_addition,
            evidence=[source_1, source_2, source_4, source_5, source_dep_unit],
        )
    return value(
        dollars(25200) + dependent_addition,
        evidence=[source_1, source_3, source_4, source_5, source_dep_unit],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_nts_l_nrpy.page_1.field_17",
    type="money",
    mode="calculated",
    provides="no_tax_status_threshold",
)
def schedule_nts_l_nrpy_line_13_no_tax_status_threshold(context):
    residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    source_1 = embedded(
        "No Tax Status threshold. Enter $8,000 if single. If married filing a joint return or head of household,"
    )
    source_2 = embedded("enter the amount from line 11.")
    source_mfs = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0005",
        "Note: If married filing separately you do not qualify",
    )
    if residency == "nonresident_composite_return":
        return no_value(evidence=[source_1, source_2])
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
        },
    )
    line_11 = field(
        context,
        "ma.source_documents.2025_schedule_nts_l_nrpy.page_1.field_15",
        type="money",
    )
    if filing_status == "single":
        return value(dollars(8000), evidence=[source_1, source_2])
    if filing_status in ("married_filing_jointly", "head_of_household"):
        if line_11 is None:
            return no_value(evidence=[source_1, source_2])
        return value(line_11, evidence=[source_1, source_2])
    return no_value(evidence=[source_1, source_2, source_mfs])


@field_rule(
    target="ma.source_documents.2025_schedule_nts_l_nrpy.page_1.field_18",
    type="money",
    mode="calculated",
    provides="income_for_limited_income_credit",
)
def schedule_nts_l_nrpy_line_14_income_for_limited_income_credit(context):
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
        },
    )
    line_10 = field(
        context,
        "ma.source_documents.2025_schedule_nts_l_nrpy.page_1.field_14",
        type="money",
    )
    line_12 = field(
        context,
        "ma.source_documents.2025_schedule_nts_l_nrpy.page_1.field_16",
        type="money",
    )
    line_13 = field(
        context,
        "ma.source_documents.2025_schedule_nts_l_nrpy.page_1.field_17",
        type="money",
    )
    source_line_14 = embedded(
        "Income for Limited Income Credit. Subtract line 13 from line 10."
    )
    source_line_12 = embedded(
        "you may qualify for the Limited Income Credit. Go to line 13."
    )
    source_single_limit = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0007",
        "$8,000 and $14,000",
    )
    source_mfs = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0005",
        "Note: If married filing separately you do not qualify",
    )
    if filing_status not in (
        "single",
        "married_filing_jointly",
        "head_of_household",
    ):
        return no_value(
            evidence=[source_line_14, source_line_12, source_single_limit, source_mfs]
        )
    if line_10 is None or line_13 is None or line_10 <= line_13:
        return no_value(
            evidence=[source_line_14, source_line_12, source_single_limit, source_mfs]
        )
    if filing_status == "single":
        if line_10 <= dollars(14000):
            return value(
                line_10 - line_13,
                evidence=[source_line_14, source_single_limit],
            )
        return no_value(
            evidence=[source_line_14, source_single_limit]
        )
    if line_12 is not None and line_10 <= line_12:
        return value(
            line_10 - line_13,
            evidence=[source_line_14, source_line_12],
        )
    return no_value(
        evidence=[source_line_14, source_line_12]
    )


@field_rule(
    target="ma.source_documents.2025_schedule_nts_l_nrpy.page_1.field_19",
    type="money",
    mode="calculated",
    provides="tax_before_adjustments",
)
def schedule_nts_l_nrpy_line_15_tax_before_adjustments(context):
    source_1 = embedded(
        "Tax before adjustments (from Form 1-NR/PY, line 32 less any Credit Recapture Amount entered"
    )
    source_2 = embedded(
        "in line 29 and/or Additional Tax on Installment Sales entered on line 30)."
    )
    line_14 = field(
        context,
        "ma.source_documents.2025_schedule_nts_l_nrpy.page_1.field_18",
        type="money",
    )
    if line_14 is None:
        return no_value(evidence=[source_1, source_2])
    form_1_nrpy_line_32 = semantic_value(context, "total_tax", type="money")
    if form_1_nrpy_line_32 is None:
        return no_value(evidence=[source_1, source_2])
    credit_recapture = semantic_value(
        context, "credit_recapture_amount", type="money", blank="zero"
    )
    additional_tax_installment = fact(
        context,
        "additional_tax_on_installment_sales",
        type="money",
        label="Additional tax on installment sales (Form 1-NR/PY, line 30)",
        description="Additional tax on installment sales entered on Form 1-NR/PY, line 30.",
    )
    if additional_tax_installment is None:
        additional_tax_installment = dollars(0)
    return value(
        form_1_nrpy_line_32 - credit_recapture - additional_tax_installment,
        evidence=[source_1, source_2],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_nts_l_nrpy.page_1.field_20",
    type="money",
    mode="calculated",
    provides="tax_for_limited_income_credit",
)
def schedule_nts_l_nrpy_line_16_tax_for_limited_income_credit(context):
    line_14 = field(
        context,
        "ma.source_documents.2025_schedule_nts_l_nrpy.page_1.field_18",
        type="money",
    )
    source = embedded("Tax for Limited Income Credit. Multiply line 14 by 10% (.10).")
    if line_14 is None:
        return no_value(evidence=[source])
    return value(round_dollars(line_14 * 0.10), evidence=[source])


@field_rule(
    target="ma.source_documents.2025_schedule_nts_l_nrpy.page_1.field_21",
    type="money",
    mode="calculated",
    provides="limited_income_credit",
)
def schedule_nts_l_nrpy_line_17_limited_income_credit(context):
    residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    source_1 = embedded(
        "Limited Income Credit. Subtract line 16 from line 15 and enter the result here and in line 33 of"
    )
    source_2 = embedded(
        "Form 1-NR/PY. If line 15 is smaller than line 16, you are not eligible for this credit.."
    )
    if residency == "nonresident_composite_return":
        return no_value(evidence=[source_1, source_2])
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
        },
    )
    line_10 = field(
        context,
        "ma.source_documents.2025_schedule_nts_l_nrpy.page_1.field_14",
        type="money",
    )
    line_12 = field(
        context,
        "ma.source_documents.2025_schedule_nts_l_nrpy.page_1.field_16",
        type="money",
    )
    line_15 = field(
        context,
        "ma.source_documents.2025_schedule_nts_l_nrpy.page_1.field_19",
        type="money",
    )
    line_16 = field(
        context,
        "ma.source_documents.2025_schedule_nts_l_nrpy.page_1.field_20",
        type="money",
    )
    source_line_11 = embedded(
        "by $1,000 and add $16,400 to that amount. If head of household, multiply the number of dependents"
    )
    source_line_12_rate = embedded(
        "number of dependents (from Form 1-NR/PY, line 4b) by $1,750 and add $28,700 to that amount."
    )
    source_line_12 = embedded(
        "you may qualify for the Limited Income Credit. Go to line 13."
    )
    source_line_13 = embedded(
        "No Tax Status threshold. Enter $8,000 if single. If married filing a joint return or head of household,"
    )
    if filing_status not in (
        "single",
        "married_filing_jointly",
        "head_of_household",
    ):
        return no_value(evidence=[source_1, source_2, source_line_13])
    if line_10 is None:
        return no_value(evidence=[source_1, source_2])
    if filing_status == "single":
        single_limit = round_dollars((dollars(8000) / 1000) * 1750)
        if line_10 > single_limit:
            return no_value(
                evidence=[
                    source_1,
                    source_2,
                    source_line_13,
                    source_line_11,
                    source_line_12_rate,
                ]
            )
    else:
        if line_12 is None or line_10 > line_12:
            return no_value(evidence=[source_1, source_2, source_line_12])
    if line_15 is None or line_16 is None:
        return no_value(evidence=[source_1, source_2])
    if line_15 > line_16:
        if filing_status == "single":
            return value(
                line_15 - line_16,
                evidence=[
                    source_1,
                    source_2,
                    source_line_13,
                    source_line_11,
                    source_line_12_rate,
                ],
            )
        return value(
            line_15 - line_16,
            evidence=[source_1, source_2, source_line_12],
        )
    return no_value(evidence=[source_1, source_2])
