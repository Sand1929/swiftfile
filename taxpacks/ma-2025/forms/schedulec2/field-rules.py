@field_rule(
    target="ma.source_documents.2025_schedule_c_2.page_1.field_1",
    type="money",
    mode="copied",
)
def line_1_total_5_percent_income_or_loss(context):
    source = embedded(
        "1 Total 5.0% income or (loss) (from Form 1, line 10; Form 1-NR/PY, line 12; Form NRCR, line 5a; or Form 2, line 7)"
    )
    form1_income = semantic_value(context, "return.total_5_percent_income", type="money")
    if form1_income is not None:
        return value(form1_income, evidence=[source])
    nrpy_income = semantic_value(context, "total_5_percent_income", type="money")
    if nrpy_income is not None:
        return value(nrpy_income, evidence=[source])
    return no_value(evidence=[source])


@field_rule(
    target="ma.source_documents.2025_schedule_c_2.page_1.field_2",
    type="boolean",
    mode="calculated",
    provides="total_5_percent_income_or_loss_is_loss",
)
def line_1_total_5_percent_income_or_loss_is_loss(context):
    source = embedded("Fill in oval if showing a loss")
    line_1 = field(
        context,
        "ma.source_documents.2025_schedule_c_2.page_1.field_1",
        type="money",
    )
    if line_1 is None:
        return no_value(evidence=[source])
    form1_income = semantic_value(context, "return.total_5_percent_income", type="money")
    if form1_income is not None:
        source_is_loss = semantic_value(
            context,
            "return.total_5_percent_income_is_loss",
            type="boolean",
        )
    else:
        source_is_loss = semantic_value(
            context,
            "total_5_percent_income_is_loss",
            type="boolean",
        )
    is_loss = line_1 < dollars(0) or (source_is_loss is True and line_1 != dollars(0))
    return value(boolean(is_loss), evidence=[source])


@field_rule(
    target="ma.source_documents.2025_schedule_c_2.page_1.field_3",
    type="money",
    mode="calculated",
    provides="schedule_c2_abandoned_building_renovation_deduction",
)
def line_3_abandoned_building_renovation_deduction(context):
    source = embedded(
        "3 Abandoned Building Renovation Deduction (from Schedule C, line 30; Schedule E, line 57; or Form 2, Schedule E, line 3)"
    )
    sched_e_val = semantic_value(
        context,
        "abandoned_building_renovation_deduction",
        type="money",
    )
    sched_c_net = semantic_value(
        context,
        "net_profit_or_loss",
        type="money",
    )
    sched_c_val = None
    if sched_c_net is not None and sched_c_net != dollars(0):
        sched_c_val = fact(
            context,
            "schedule_c_abandoned_building_renovation_deduction",
            type="money",
            label="Schedule C, line 30 Abandoned Building Renovation Deduction",
            description="Abandoned Building Renovation Deduction claimed on Schedule C, line 30.",
        )
    if sched_e_val is None and sched_c_val is None:
        return no_value(evidence=[source])
    total = dollars(0)
    if sched_e_val is not None:
        total = total + abs(sched_e_val)
    if sched_c_val is not None:
        total = total + abs(sched_c_val)
    return value(total, evidence=[source])


@field_rule(
    target="ma.source_documents.2025_schedule_c_2.page_1.field_4",
    type="money",
    mode="calculated",
    provides="combine_lines_1_2_and_3",
)
def line_4_combine_lines_1_2_and_3(context):
    source = embedded("Combine lines 1, 2 and 3.")
    line_2_note = instruction(
        "ma.source_documents.2025_schedule_c_2.section_0001",
        "2 Reserved for Future Use.",
    )
    line_1 = field(
        context,
        "ma.source_documents.2025_schedule_c_2.page_1.field_1",
        type="money",
        blank="zero",
    )
    line_1_is_loss = field(
        context,
        "ma.source_documents.2025_schedule_c_2.page_1.field_2",
        type="boolean",
    )
    line_3 = field(
        context,
        "ma.source_documents.2025_schedule_c_2.page_1.field_3",
        type="money",
        blank="zero",
    )
    if line_1_is_loss is True and line_1 > dollars(0):
        signed_line_1 = dollars(0) - line_1
    else:
        signed_line_1 = line_1
    result = signed_line_1 + abs(line_3)
    return value(result, evidence=[source, line_2_note])


@field_rule(
    target="ma.source_documents.2025_schedule_c_2.page_1.field_5",
    type="boolean",
    mode="calculated",
    provides="combine_lines_1_2_and_3_is_loss",
)
def line_4_combine_lines_1_2_and_3_is_loss(context):
    source = embedded("Fill in oval if showing a loss")
    line_4 = field(
        context,
        "ma.source_documents.2025_schedule_c_2.page_1.field_4",
        type="money",
    )
    if line_4 is None:
        return no_value(evidence=[source])
    return value(boolean(line_4 < dollars(0)), evidence=[source])

@field_rule(
    target="ma.source_documents.2025_schedule_c_2.page_1.field_6",
    type="money",
    mode="calculated",
    provides="schedule_c2.additional_agi_deductions",
)
def line_5_additional_agi_deductions(context):
    source = embedded(
        "5 Additional adjusted gross income deductions (from Form 1 or Form 1-NR/PY, Schedule Y, total of lines 2 through 9b and 10; or Form 2, line 8. See Form 2 instructions)"
    )
    line_2 = semantic_value(
        context,
        "penalty_early_savings_withdrawal_deduction",
        type="money",
        blank="zero",
    )
    line_3 = semantic_value(
        context,
        "deductible_alimony_paid",
        type="money",
        blank="zero",
    )
    line_4a = semantic_value(
        context,
        "firefighter_police_officer_excludible_income",
        type="money",
        blank="zero",
    )
    line_4b = semantic_value(
        context,
        "income_exempt_under_us_tax_treaty",
        type="money",
        blank="zero",
    )
    line_5 = semantic_value(
        context,
        "moving_expenses_armed_forces_deduction",
        type="money",
        blank="zero",
    )
    line_6 = semantic_value(
        context,
        "medical_savings_account_deduction",
        type="money",
        blank="zero",
    )
    line_7 = semantic_value(
        context,
        "self_employed_health_insurance_deduction",
        type="money",
        blank="zero",
    )
    line_8 = semantic_value(
        context,
        "health_savings_accounts_deduction",
        type="money",
        blank="zero",
    )
    line_9a = semantic_value(
        context,
        "certain_qualified_deductions_from_us_form_1040",
        type="money",
        blank="zero",
    )
    line_9b = semantic_value(
        context,
        "certain_business_expenses_from_us_form_1040",
        type="money",
        blank="zero",
    )
    line_10 = semantic_value(
        context,
        "student_loan_interest_deduction",
        type="money",
        blank="zero",
    )
    total = (
        line_2
        + line_3
        + line_4a
        + line_4b
        + line_5
        + line_6
        + line_7
        + line_8
        + line_9a
        + line_9b
        + line_10
    )
    return value(total, evidence=[source])


@field_rule(
    target="ma.source_documents.2025_schedule_c_2.page_1.field_7",
    type="money",
    mode="calculated",
    provides="subtract_line_5_from_line_4",
)
def line_6_subtract_line_5_from_line_4(context):
    source = embedded("Subtract line 5 from line 4.")
    line_4 = field(
        context,
        "ma.source_documents.2025_schedule_c_2.page_1.field_4",
        type="money",
        blank="zero",
    )
    line_4_is_loss = field(
        context,
        "ma.source_documents.2025_schedule_c_2.page_1.field_5",
        type="boolean",
    )
    line_5 = field(
        context,
        "ma.source_documents.2025_schedule_c_2.page_1.field_6",
        type="money",
        blank="zero",
    )
    if line_4_is_loss is True and line_4 > dollars(0):
        signed_line_4 = dollars(0) - line_4
    else:
        signed_line_4 = line_4
    result = signed_line_4 - line_5
    return value(result, evidence=[source])


@field_rule(
    target="ma.source_documents.2025_schedule_c_2.page_1.field_8",
    type="boolean",
    mode="calculated",
    provides="subtract_line_5_from_line_4_is_loss",
)
def line_6_subtract_line_5_from_line_4_is_loss(context):
    source = embedded("Fill in oval if showing a loss")
    line_6 = field(
        context,
        "ma.source_documents.2025_schedule_c_2.page_1.field_7",
        type="money",
    )
    if line_6 is None:
        return no_value(evidence=[source])
    return value(boolean(line_6 < dollars(0)), evidence=[source])

@field_rule(target="ma.source_documents.2025_schedule_c_2.page_1.field_9", type="money", mode="user_entry")
def schedule_c2_line_7a_capital_gains_effectively_connected(context):
    source = embedded("a. Schedule B capital gains effectively connected with the active conduct of your trade or business (attach statement) 7a")
    gate = instruction("ma.source_documents.2025_schedule_c_2.section_0001", "If line 6 is 0 or greater, you have no excess deductions. Omit remainder of schedule. If line 6 is less than 0, enter in lines 7a and 7b any of the")
    line_6_loss = field(context, "ma.source_documents.2025_schedule_c_2.page_1.field_8", type="boolean")
    if line_6_loss is None or not line_6_loss:
        return value(dollars(0), evidence=[source, gate])
    amount = fact(context, "schedule_b_capital_gains_effectively_connected", type="money",
                  label="Schedule B capital gains connected with your active trade or business",
                  description="Capital gains included in Massachusetts Schedule B, line 13c that are effectively connected with the active conduct of your trade or business (attach statement).")
    if amount is None:
        return no_value(evidence=[source, gate])
    return value(amount, evidence=[source, gate])


@field_rule(target="ma.source_documents.2025_schedule_c_2.page_1.field_10", type="money", mode="user_entry")
def schedule_c2_line_7b_capital_gains_from_passive_activities(context):
    source = embedded("b. Schedule B capital gains from passive activities allowed to offset (losses) from passive activities in the current")
    gate = instruction("ma.source_documents.2025_schedule_c_2.section_0001", "If line 6 is 0 or greater, you have no excess deductions. Omit remainder of schedule. If line 6 is less than 0, enter in lines 7a and 7b any of the")
    line_6_loss = field(context, "ma.source_documents.2025_schedule_c_2.page_1.field_8", type="boolean")
    if line_6_loss is None or not line_6_loss:
        return value(dollars(0), evidence=[source, gate])
    amount = fact(context, "schedule_b_capital_gains_from_passive_activities", type="money",
                  label="Schedule B capital gains from passive activities",
                  description="Capital gains included in Massachusetts Schedule B, line 13c from passive activities allowed to offset losses from passive activities in the current taxable year.")
    if amount is None:
        return no_value(evidence=[source, gate])
    return value(amount, evidence=[source, gate])


@field_rule(target="ma.source_documents.2025_schedule_c_2.page_1.field_11", type="money", mode="calculated",
            provides="add_lines_7a_and_7b")
def schedule_c2_line_7_add_lines_7a_7b(context):
    source = embedded("Add lines 7a and 7b. 7")
    calc = instruction("ma.source_documents.2025_schedule_c_2.section_0001", "Add lines 7a and 7b.")
    line_7a = field(context, "ma.source_documents.2025_schedule_c_2.page_1.field_9", type="money", blank="zero")
    line_7b = field(context, "ma.source_documents.2025_schedule_c_2.page_1.field_10", type="money", blank="zero")
    return value(line_7a + line_7b, evidence=[source, calc])


@field_rule(target="ma.source_documents.2025_schedule_c_2.page_1.field_12", type="money", mode="calculated",
            provides="allowable_deduction_against_schedule_b_capital_gains")
def schedule_c2_line_8_allowable_deduction_schedule_b_gains(context):
    source = embedded("8 Allowable deduction. Enter the smaller of line 6 (considered as a positive amount) or line 7 here and in Schedule B, line 14 (Forms 1, 1-NR/PY or MA NRCR); or Schedule B, line 16 (Form 2)")
    calc = instruction("ma.source_documents.2025_schedule_c_2.section_0001", "Enter the smaller of line 6 (considered as a positive amount) or line 7 here and in Schedule B,")
    gate = instruction("ma.source_documents.2025_schedule_c_2.section_0001", "If line 6 is 0 or greater, you have no excess deductions. Omit remainder of schedule.")
    line_6_loss = field(context, "ma.source_documents.2025_schedule_c_2.page_1.field_8", type="boolean")
    if line_6_loss is None or not line_6_loss:
        return value(dollars(0), evidence=[source, gate])
    line_6 = field(context, "ma.source_documents.2025_schedule_c_2.page_1.field_7", type="money")
    line_7 = field(context, "ma.source_documents.2025_schedule_c_2.page_1.field_11", type="money", blank="zero")
    if line_6 is None:
        return no_value(evidence=[source, calc, gate])
    return value(min(abs(line_6), line_7), evidence=[source, calc, gate])

@field_rule(target="ma.source_documents.2025_schedule_c_2.page_1.field_13", type="money", mode="calculated",
            provides="combine_lines_6_and_8")
def schedule_c2_line_9_combine_lines_6_and_8(context):
    source = embedded("9 Combine lines 6 and 8. 9")
    calc = instruction("ma.source_documents.2025_schedule_c_2.section_0001", "9 Combine lines 6 and 8.")
    line_6 = field(context, "ma.source_documents.2025_schedule_c_2.page_1.field_7", type="money")
    line_8 = field(context, "ma.source_documents.2025_schedule_c_2.page_1.field_12", type="money", blank="zero")
    if line_6 is None:
        return no_value(evidence=[source, calc])
    return value(line_6 + line_8, evidence=[source, calc])


@field_rule(target="ma.source_documents.2025_schedule_c_2.page_1.field_14", type="boolean", mode="calculated",
            provides="combine_lines_6_and_8_is_loss")
def schedule_c2_line_9_loss_oval(context):
    oval = embedded("Fill in oval if showing a loss")
    line_text = embedded("9 Combine lines 6 and 8. 9")
    line_9 = field(context, "ma.source_documents.2025_schedule_c_2.page_1.field_13", type="money")
    if line_9 is None:
        return no_value(evidence=[oval, line_text])
    return value(boolean(line_9 < dollars(0)), evidence=[oval, line_text])


@field_rule(target="ma.source_documents.2025_schedule_c_2.page_1.field_15", type="money", mode="user_entry")
def schedule_c2_line_10a_interest_dividends_effectively_connected(context):
    source = embedded("a. Interest (other than from Massachusetts banks) and dividends effectively connected with the active conduct of")
    gate = instruction("ma.source_documents.2025_schedule_c_2.section_0001", "If line 9 is 0 or greater, you have no excess deductions. Omit remainder of schedule. If line 9 is less than 0, enter in lines 10a and 10b any of")
    line_9_loss = field(context, "ma.source_documents.2025_schedule_c_2.page_1.field_14", type="boolean")
    if line_9_loss is None or not line_9_loss:
        return value(dollars(0), evidence=[source, gate])
    amount = fact(context, "interest_and_dividends_effectively_connected", type="money",
                  label="Interest and dividends connected with your active trade or business",
                  description="Interest (other than from Massachusetts banks) and dividends included in Massachusetts Schedule B, line 7 that are effectively connected with the active conduct of your trade or business (attach statement).")
    if amount is None:
        return no_value(evidence=[source, gate])
    return value(amount, evidence=[source, gate])


@field_rule(target="ma.source_documents.2025_schedule_c_2.page_1.field_16", type="money", mode="user_entry")
def schedule_c2_line_10b_interest_dividends_from_passive_activities(context):
    source = embedded("b. Interest (other than from Massachusetts banks) and dividends from passive activities allowed to offset (losses)")
    gate = instruction("ma.source_documents.2025_schedule_c_2.section_0001", "If line 9 is 0 or greater, you have no excess deductions. Omit remainder of schedule. If line 9 is less than 0, enter in lines 10a and 10b any of")
    line_9_loss = field(context, "ma.source_documents.2025_schedule_c_2.page_1.field_14", type="boolean")
    if line_9_loss is None or not line_9_loss:
        return value(dollars(0), evidence=[source, gate])
    amount = fact(context, "interest_and_dividends_from_passive_activities", type="money",
                  label="Interest and dividends from passive activities",
                  description="Interest (other than from Massachusetts banks) and dividends included in Massachusetts Schedule B, line 7 from passive activities allowed to offset losses from passive activities in the current taxable year.")
    if amount is None:
        return no_value(evidence=[source, gate])
    return value(amount, evidence=[source, gate])


@field_rule(target="ma.source_documents.2025_schedule_c_2.page_1.field_17", type="money", mode="calculated",
            provides="add_lines_10a_and_10b")
def schedule_c2_line_10_add_lines_10a_10b(context):
    source = embedded("Add lines 10a and 10b 10")
    calc = instruction("ma.source_documents.2025_schedule_c_2.section_0001", "Add lines 10a and 10b")
    line_10a = field(context, "ma.source_documents.2025_schedule_c_2.page_1.field_15", type="money", blank="zero")
    line_10b = field(context, "ma.source_documents.2025_schedule_c_2.page_1.field_16", type="money", blank="zero")
    return value(line_10a + line_10b, evidence=[source, calc])

@field_rule(target="ma.source_documents.2025_schedule_c_2.page_1.field_18", type="money", mode="calculated",
            provides="allowable_deduction_against_interest_and_dividends")
def schedule_c2_line_11_allowable_deduction_interest_dividends(context):
    source = embedded("11 Allowable deduction. Enter the smaller of line 9 (considered as a positive amount) or line 10 here and in Schedule B, line 8 of Forms 1, 1-NR/PY or MA NRCR; or Form 2, Schedule B, line 10")
    calc = instruction("ma.source_documents.2025_schedule_c_2.section_0001", "Enter the smaller of line 9 (considered as a positive amount) or line 10 here and in Schedule B,")
    gate = instruction("ma.source_documents.2025_schedule_c_2.section_0001", "If line 9 is 0 or greater, you have no excess deductions. Omit remainder of schedule.")
    line_9_loss = field(context, "ma.source_documents.2025_schedule_c_2.page_1.field_14", type="boolean")
    if line_9_loss is None or not line_9_loss:
        return value(dollars(0), evidence=[source, gate])
    line_9 = field(context, "ma.source_documents.2025_schedule_c_2.page_1.field_13", type="money")
    line_10 = field(context, "ma.source_documents.2025_schedule_c_2.page_1.field_17", type="money", blank="zero")
    if line_9 is None:
        return no_value(evidence=[source, calc, gate])
    return value(min(abs(line_9), line_10), evidence=[source, calc, gate])


@field_rule(target="ma.source_documents.2025_schedule_c_2.page_1.field_19", type="money", mode="calculated",
            provides="combine_lines_9_and_11")
def schedule_c2_line_12_combine_lines_9_and_11(context):
    source = embedded("12 Combine lines 9 and 11 12")
    calc = instruction("ma.source_documents.2025_schedule_c_2.section_0001", "12 Combine lines 9 and 11")
    line_9 = field(context, "ma.source_documents.2025_schedule_c_2.page_1.field_13", type="money")
    line_11 = field(context, "ma.source_documents.2025_schedule_c_2.page_1.field_18", type="money", blank="zero")
    if line_9 is None:
        return no_value(evidence=[source, calc])
    return value(line_9 + line_11, evidence=[source, calc])


@field_rule(target="ma.source_documents.2025_schedule_c_2.page_1.field_20", type="boolean", mode="calculated",
            provides="combine_lines_9_and_11_is_loss")
def schedule_c2_line_12_loss_oval(context):
    oval = embedded("Fill in oval if showing a loss")
    line_text = embedded("12 Combine lines 9 and 11 12")
    line_12 = field(context, "ma.source_documents.2025_schedule_c_2.page_1.field_19", type="money")
    if line_12 is None:
        return no_value(evidence=[oval, line_text])
    return value(boolean(line_12 < dollars(0)), evidence=[oval, line_text])

@field_rule(target="ma.source_documents.2025_schedule_c_2.page_1.field_21", type="money", mode="user_entry")
def schedule_c2_line_13a_long_term_gains_effectively_connected(context):
    source = embedded("a. Long-term capital gains effectively connected with the active conduct of your trade or business (attach statement) 13a")
    gate = instruction("ma.source_documents.2025_schedule_c_2.section_0001", "If line 12 is 0 or greater, you have no excess deductions. Omit remainder of schedule. If line 12 is less than 0, enter in lines 13a and 13b any of")
    line_12_loss = field(context, "ma.source_documents.2025_schedule_c_2.page_1.field_20", type="boolean")
    if line_12_loss is None or not line_12_loss:
        return value(dollars(0), evidence=[source, gate])
    amount = fact(context, "long_term_capital_gains_effectively_connected", type="money",
                  label="Long-term capital gains connected with your active trade or business",
                  description="Long-term capital gains included in Massachusetts Schedule D, line 13 that are effectively connected with the active conduct of your trade or business (attach statement).")
    if amount is None:
        return no_value(evidence=[source, gate])
    return value(amount, evidence=[source, gate])


@field_rule(target="ma.source_documents.2025_schedule_c_2.page_1.field_22", type="money", mode="user_entry")
def schedule_c2_line_13b_long_term_gains_from_passive_activities(context):
    source = embedded("b. Long-term capital gains from passive activities allowed to offset (losses) from passive activities in the current")
    gate = instruction("ma.source_documents.2025_schedule_c_2.section_0001", "If line 12 is 0 or greater, you have no excess deductions. Omit remainder of schedule. If line 12 is less than 0, enter in lines 13a and 13b any of")
    line_12_loss = field(context, "ma.source_documents.2025_schedule_c_2.page_1.field_20", type="boolean")
    if line_12_loss is None or not line_12_loss:
        return value(dollars(0), evidence=[source, gate])
    amount = fact(context, "long_term_capital_gains_from_passive_activities", type="money",
                  label="Long-term capital gains from passive activities",
                  description="Long-term capital gains included in Massachusetts Schedule D, line 13 from passive activities allowed to offset losses from passive activities in the current taxable year.")
    if amount is None:
        return no_value(evidence=[source, gate])
    return value(amount, evidence=[source, gate])


@field_rule(target="ma.source_documents.2025_schedule_c_2.page_1.field_23", type="money", mode="calculated",
            provides="add_lines_13a_and_13b")
def schedule_c2_line_13_add_lines_13a_13b(context):
    source = embedded("Add lines 13a and 13b 13")
    calc = instruction("ma.source_documents.2025_schedule_c_2.section_0001", "Add lines 13a and 13b")
    line_13a = field(context, "ma.source_documents.2025_schedule_c_2.page_1.field_21", type="money", blank="zero")
    line_13b = field(context, "ma.source_documents.2025_schedule_c_2.page_1.field_22", type="money", blank="zero")
    return value(line_13a + line_13b, evidence=[source, calc])


@field_rule(target="ma.source_documents.2025_schedule_c_2.page_1.field_24", type="money", mode="calculated",
            provides="allowable_deduction_against_long_term_capital_gains")
def schedule_c2_line_14_allowable_deduction_long_term_gains(context):
    source = embedded("14 Allowable deduction. Enter the smaller of line 12 (considered as a positive amount) or line 13 here and in Schedule D, line 1 8 of Forms 1, 1-NR/PY or MA NRCR; or Form 2, Schedule D, line 17.")
    calc = instruction("ma.source_documents.2025_schedule_c_2.section_0001", "Enter the smaller of line 12 (considered as a positive amount) or line 13 here and in Schedule D,")
    gate = instruction("ma.source_documents.2025_schedule_c_2.section_0001", "If line 12 is 0 or greater, you have no excess deductions. Omit remainder of schedule.")
    line_12_loss = field(context, "ma.source_documents.2025_schedule_c_2.page_1.field_20", type="boolean")
    if line_12_loss is None or not line_12_loss:
        return value(dollars(0), evidence=[source, gate])
    line_12 = field(context, "ma.source_documents.2025_schedule_c_2.page_1.field_19", type="money")
    line_13 = field(context, "ma.source_documents.2025_schedule_c_2.page_1.field_23", type="money", blank="zero")
    if line_12 is None:
        return no_value(evidence=[source, calc, gate])
    return value(min(abs(line_12), line_13), evidence=[source, calc, gate])
