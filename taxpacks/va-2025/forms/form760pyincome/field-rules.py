@field_rule(target="va.source_documents.2025_760py_schedule_of_income.page_1.field_1", type="text", mode="calculated",
            provides="taxpayer.name")
def schedule_of_income_your_name(context):
    first_name = fact(context, "taxpayer_first_name", type="text", label="Your first name")
    middle_initial = fact(context, "taxpayer_middle_initial", type="text", label="Your middle initial")
    last_name = fact(context, "taxpayer_last_name", type="text", label="Your last name")
    suffix = fact(context, "primary_taxpayer_suffix", type="text", label="Your name suffix")
    source = embedded("Your Name")
    full_name = ""
    if first_name is not None and first_name != "":
        full_name = first_name
    if middle_initial is not None and middle_initial != "":
        full_name = (full_name + " " + middle_initial) if full_name != "" else middle_initial
    if last_name is not None and last_name != "":
        full_name = (full_name + " " + last_name) if full_name != "" else last_name
    if suffix is not None and suffix != "":
        full_name = (full_name + " " + suffix) if full_name != "" else suffix
    if full_name == "":
        return no_value(evidence=[source])
    return value(full_name, evidence=[source])


@field_rule(target="va.source_documents.2025_760py_schedule_of_income.page_1.field_2", type="text", mode="user_entry")
def schedule_of_income_your_ssn(context):
    ssn = fact(context, "taxpayer_ssn", type="text", label="Your Social Security Number")
    return value(ssn, evidence=[embedded("Your SSN")])


@field_rule(target="va.source_documents.2025_760py_schedule_of_income.page_1.field_3", type="money", mode="user_entry")
def section_a_line_1_wages_federal_return(context):
    wages = fact(
        context,
        "income.wages_salaries_tips.federal.taxpayer",
        type="money",
        label="Wages, salaries, tips, etc. (Federal Return - You)",
        description="Total amount of wages, salaries, tips, etc. as shown on your federal return (include spouse if Filing Status 2).",
    )
    return value(
        wages,
        evidence=[
            embedded("1. Wages, salaries, tips, etc............................................1"),
            embedded("Column A1"),
            embedded("Federal Return"),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0008",
                "Enter in Column 1 the total amount of wages as shown on\nyour federal return.",
            ),
        ],
    )


@field_rule(target="va.source_documents.2025_760py_schedule_of_income.page_1.field_4", type="money", mode="user_entry")
def section_a_line_1_wages_while_va_resident(context):
    wages = fact(
        context,
        "income.wages_salaries_tips.va_resident.taxpayer",
        type="money",
        label="Wages, salaries, tips, etc. (While VA Resident - You)",
        description="Portion of wages, salaries, tips, etc. attributable to your period of residence in Virginia (include spouse if Filing Status 2).",
    )
    return value(
        wages,
        evidence=[
            embedded("1. Wages, salaries, tips, etc............................................1"),
            embedded("Column A2"),
            embedded("While VA Resident"),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0008",
                "In Column 2, enter the portion of wages\nattributable to your period of residence in Virginia.",
            ),
        ],
    )


@field_rule(target="va.source_documents.2025_760py_schedule_of_income.page_1.field_5", type="money", mode="calculated",
            provides="income.wages_salaries_tips.not_va_resident.taxpayer")
def section_a_line_1_wages_while_not_va_resident(context):
    col_a1 = field(context, "va.source_documents.2025_760py_schedule_of_income.page_1.field_3", type="money")
    col_a2 = field(context, "va.source_documents.2025_760py_schedule_of_income.page_1.field_4", type="money")
    ev_line = embedded("Wages, salaries, tips, etc.")
    ev_col = embedded("Column A3")
    ev_hdr = embedded("While NOT VA Resident")
    ev_inst = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "Enter in Column 1 the total amount of wages as shown on\nyour federal return. In Column 2, enter the portion of wages\nattributable to your period of residence in Virginia. Enter the\nbalance in Column 3.",
    )
    if col_a1 is None and col_a2 is None:
        return no_value(evidence=[ev_line, ev_col, ev_hdr, ev_inst])
    federal_wages = col_a1 if col_a1 is not None else dollars(0)
    va_wages = col_a2 if col_a2 is not None else dollars(0)
    return value(federal_wages - va_wages, evidence=[ev_line, ev_col, ev_hdr, ev_inst])

@field_rule(target="va.source_documents.2025_760py_schedule_of_income.page_1.field_6", type="money", mode="user_entry")
def section_a_line_2_interest_dividends_federal(context):
    form_line = embedded("2.  Interest and dividends.................................................2")
    column = embedded("Column A1")
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "Enter in Column 1 the total amount of interest and dividends\nas shown on your federal return.",
    )
    interest_dividends = fact(
        context,
        "income.interest_dividends.federal.taxpayer",
        type="money",
        label="Interest and dividends (Federal return, Column A1)",
        description="Total interest and dividends as shown on your federal return for Section A (include spouse if Filing Status 2).",
    )
    if interest_dividends is None:
        return no_value(evidence=[form_line, column, source])
    return value(interest_dividends, evidence=[form_line, column, source])


@field_rule(target="va.source_documents.2025_760py_schedule_of_income.page_1.field_7", type="money", mode="user_entry")
def section_a_line_2_interest_dividends_va_resident(context):
    form_line = embedded("2.  Interest and dividends.................................................2")
    column = embedded("Column A2")
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "In Column 2, enter the\nportion of interest and dividends attributable to your period\nof residence in Virginia.",
    )
    interest_dividends = fact(
        context,
        "income.interest_dividends.va_resident.taxpayer",
        type="money",
        label="Interest and dividends while a Virginia resident (Column A2)",
        description="Portion of interest and dividends attributable to your period of residence in Virginia for Section A.",
    )
    if interest_dividends is None:
        return no_value(evidence=[form_line, column, source])
    return value(interest_dividends, evidence=[form_line, column, source])


@field_rule(
    target="va.source_documents.2025_760py_schedule_of_income.page_1.field_8",
    type="money",
    mode="calculated",
    provides="income.interest_dividends.not_va_resident.taxpayer",
)
def section_a_line_2_interest_dividends_not_va_resident(context):
    col_a1 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_6",
        type="money",
    )
    col_a2 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_7",
        type="money",
    )
    column = embedded("Column A3")
    header = embedded("While NOT VA Resident")
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "Enter in Column 1 the total amount of interest and dividends\nas shown on your federal return. In Column 2, enter the\nportion of interest and dividends attributable to your period\nof residence in Virginia. Enter the balance in Column 3.",
    )
    if col_a1 is None and col_a2 is None:
        return no_value(evidence=[column, header, source])
    federal_amount = col_a1 if col_a1 is not None else dollars(0)
    va_resident_amount = col_a2 if col_a2 is not None else dollars(0)
    return value(federal_amount - va_resident_amount, evidence=[column, header, source])

@field_rule(target="va.source_documents.2025_760py_schedule_of_income.page_1.field_9", type="money", mode="user_entry")
def section_a_line_3_pension_and_other_income_federal(context):
    form_line = embedded("3. Pension and other income..........................................3")
    column = embedded("Column A1")
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "Enter in Column 1 the net amount of other income as shown\non your federal return. This includes, but is not limited to,\nrefunds of state and local income taxes, alimony received,\nbusiness income, taxable pensions and capital or other gains\nand losses.",
    )
    pension_and_other = fact(
        context,
        "income.pension_and_other.federal.taxpayer",
        type="money",
        label="Pension and other income (Federal return, Column A1)",
        description="Net amount of pension and other income as shown on your federal return for Section A (include spouse if Filing Status 2).",
    )
    if pension_and_other is None:
        return no_value(evidence=[form_line, column, source])
    return value(pension_and_other, evidence=[form_line, column, source])


@field_rule(target="va.source_documents.2025_760py_schedule_of_income.page_1.field_10", type="money", mode="user_entry")
def section_a_line_3_pension_and_other_income_va_resident(context):
    form_line = embedded("3. Pension and other income..........................................3")
    column = embedded("Column A2")
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "In Column 2, enter the portion of other income\nattributable to your period of residence in Virginia.",
    )
    pension_and_other = fact(
        context,
        "income.pension_and_other.va_resident.taxpayer",
        type="money",
        label="Pension and other income while a Virginia resident (Column A2)",
        description="Portion of pension and other income attributable to your period of residence in Virginia for Section A.",
    )
    if pension_and_other is None:
        return no_value(evidence=[form_line, column, source])
    return value(pension_and_other, evidence=[form_line, column, source])


@field_rule(
    target="va.source_documents.2025_760py_schedule_of_income.page_1.field_11",
    type="money",
    mode="calculated",
    provides="income.pension_and_other.not_va_resident.taxpayer",
)
def section_a_line_3_pension_and_other_income_not_va_resident(context):
    col_a1 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_9",
        type="money",
    )
    col_a2 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_10",
        type="money",
    )
    column = embedded("Column A3")
    header = embedded("While NOT VA Resident")
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "Enter in Column 1 the net amount of other income as shown\non your federal return. This includes, but is not limited to,\nrefunds of state and local income taxes, alimony received,\nbusiness income, taxable pensions and capital or other gains\nand losses. In Column 2, enter the portion of other income\nattributable to your period of residence in Virginia. Enter the\nbalance in Column 3.",
    )
    if col_a1 is None and col_a2 is None:
        return no_value(evidence=[column, header, source])
    federal_amount = col_a1 if col_a1 is not None else dollars(0)
    va_resident_amount = col_a2 if col_a2 is not None else dollars(0)
    return value(federal_amount - va_resident_amount, evidence=[column, header, source])

@field_rule(
    target="va.source_documents.2025_760py_schedule_of_income.page_1.field_12",
    type="money",
    mode="calculated",
    provides="income.gross_income.federal",
)
def section_a_line_4_gross_income_federal(context):
    line_1 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_3",
        type="money",
    )
    line_2 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_6",
        type="money",
    )
    line_3 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_9",
        type="money",
    )
    form_line = embedded("4. Gross income (add Lines 1, 2 and 3)..........................4")
    column = embedded("Column A1")
    header = embedded("Federal Return")
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "Add Lines 1, 2, and 3 and enter the total here.",
    )
    if line_1 is None and line_2 is None and line_3 is None:
        return no_value(evidence=[form_line, column, header, source])
    wages = line_1 if line_1 is not None else dollars(0)
    interest_dividends = line_2 if line_2 is not None else dollars(0)
    pension_other = line_3 if line_3 is not None else dollars(0)
    return value(
        wages + interest_dividends + pension_other,
        evidence=[form_line, column, header, source],
    )


@field_rule(
    target="va.source_documents.2025_760py_schedule_of_income.page_1.field_13",
    type="money",
    mode="calculated",
    provides="income.gross_income.va_resident",
)
def section_a_line_4_gross_income_va_resident(context):
    line_1 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_4",
        type="money",
    )
    line_2 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_7",
        type="money",
    )
    line_3 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_10",
        type="money",
    )
    form_line = embedded("4. Gross income (add Lines 1, 2 and 3)..........................4")
    column = embedded("Column A2")
    header = embedded("While VA Resident")
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "Add Lines 1, 2, and 3 and enter the total here.",
    )
    if line_1 is None and line_2 is None and line_3 is None:
        return no_value(evidence=[form_line, column, header, source])
    wages = line_1 if line_1 is not None else dollars(0)
    interest_dividends = line_2 if line_2 is not None else dollars(0)
    pension_other = line_3 if line_3 is not None else dollars(0)
    return value(
        wages + interest_dividends + pension_other,
        evidence=[form_line, column, header, source],
    )


@field_rule(
    target="va.source_documents.2025_760py_schedule_of_income.page_1.field_14",
    type="money",
    mode="calculated",
    provides="income.gross_income.not_va_resident",
)
def section_a_line_4_gross_income_not_va_resident(context):
    line_1 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_5",
        type="money",
    )
    line_2 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_8",
        type="money",
    )
    line_3 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_11",
        type="money",
    )
    form_line = embedded("4. Gross income (add Lines 1, 2 and 3)..........................4")
    column = embedded("Column A3")
    header = embedded("While NOT VA Resident")
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "Add Lines 1, 2, and 3 and enter the total here.",
    )
    if line_1 is None and line_2 is None and line_3 is None:
        return no_value(evidence=[form_line, column, header, source])
    wages = line_1 if line_1 is not None else dollars(0)
    interest_dividends = line_2 if line_2 is not None else dollars(0)
    pension_other = line_3 if line_3 is not None else dollars(0)
    return value(
        wages + interest_dividends + pension_other,
        evidence=[form_line, column, header, source],
    )

@field_rule(target="va.source_documents.2025_760py_schedule_of_income.page_1.field_15", type="money", mode="user_entry")
def section_a_line_5_moving_expenses_federal(context):
    form_line = embedded("5. Adjustments to income: moving expenses.................5")
    column = embedded("Column A1")
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "Enter in Column 1 the total moving expenses claimed as an\nadjustment to income on your federal return.",
    )
    moving_expenses = fact(
        context,
        "adjustments.moving_expenses.federal.taxpayer",
        type="money",
        label="Adjustments to income: moving expenses (Federal return, Column A1)",
        description="Total moving expenses claimed as an adjustment to income on your federal return for Section A (include spouse if Filing Status 2).",
    )
    if moving_expenses is None:
        return no_value(evidence=[form_line, column, source])
    return value(moving_expenses, evidence=[form_line, column, source])


@field_rule(target="va.source_documents.2025_760py_schedule_of_income.page_1.field_16", type="money", mode="user_entry")
def section_a_line_5_moving_expenses_va_resident(context):
    form_line = embedded("5. Adjustments to income: moving expenses.................5")
    column = embedded("Column A2")
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "If you moved\nto Virginia, claim the moving expenses in Column A2 and/or\nB2 as an expense to Virginia income.",
    )
    moving_expenses = fact(
        context,
        "adjustments.moving_expenses.va_resident.taxpayer",
        type="money",
        label="Adjustments to income: moving expenses while a Virginia resident (Column A2)",
        description="Moving expenses claimed as an expense to Virginia income if you moved to Virginia for Section A.",
    )
    if moving_expenses is None:
        return no_value(evidence=[form_line, column, source])
    return value(moving_expenses, evidence=[form_line, column, source])


@field_rule(
    target="va.source_documents.2025_760py_schedule_of_income.page_1.field_17",
    type="money",
    mode="calculated",
    provides="adjustments.moving_expenses.not_va_resident.taxpayer",
)
def section_a_line_5_moving_expenses_not_va_resident(context):
    col_a1 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_15",
        type="money",
    )
    col_a2 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_16",
        type="money",
    )
    column = embedded("Column A3")
    header = embedded("While NOT VA Resident")
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "Enter in Column 1 the total moving expenses claimed as an\nadjustment to income on your federal return. If you moved\nto Virginia, claim the moving expenses in Column A2 and/or\nB2 as an expense to Virginia income. If you moved outside\nof Virginia, claim the moving expenses in Column A3 and/\nor B3. Moving expenses are considered an expense to the\nincome from the state to which you move.",
    )
    if col_a1 is None and col_a2 is None:
        return no_value(evidence=[column, header, source])
    federal_amount = col_a1 if col_a1 is not None else dollars(0)
    va_resident_amount = col_a2 if col_a2 is not None else dollars(0)
    return value(federal_amount - va_resident_amount, evidence=[column, header, source])

@field_rule(target="va.source_documents.2025_760py_schedule_of_income.page_1.field_18", type="money", mode="user_entry")
def section_a_line_6_other_adjustments_federal(context):
    form_line = embedded("6. Other income adjustments (enclose explanation)")
    column = embedded("Column A1")
    header = embedded("Federal Return")
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "Enter in Column 1 all adjustments to income as shown on\nyour federal return other than the moving expenses included\non Schedule of Income, Line 5. This includes, but is not limited\nto, reimbursed employee business expenses, payments to an\nIRA and alimony paid.",
    )
    supporting(
        context,
        "adjustments.other.explanation.taxpayer",
        type="text",
        label="Explanation of other income adjustments",
        evidence=[form_line],
    )
    other_adjustments = fact(
        context,
        "adjustments.other.federal.taxpayer",
        type="money",
        label="Other income adjustments (Federal return, Column A1)",
        description="All adjustments to income as shown on your federal return other than moving expenses included on Line 5 for Section A (include spouse if Filing Status 2).",
    )
    if other_adjustments is None:
        return no_value(evidence=[form_line, column, header, source])
    if other_adjustments != dollars(0):
        require(context, "adjustments.other.explanation.taxpayer", evidence=[form_line])
    return value(other_adjustments, evidence=[form_line, column, header, source])


@field_rule(target="va.source_documents.2025_760py_schedule_of_income.page_1.field_19", type="money", mode="user_entry")
def section_a_line_6_other_adjustments_va_resident(context):
    form_line = embedded("6. Other income adjustments (enclose explanation)")
    column = embedded("Column A2")
    header = embedded("While VA Resident")
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "In Column 2, enter the portion of these\nadjustments that is attributable to your period of residence in\nVirginia.",
    )
    other_adjustments = fact(
        context,
        "adjustments.other.va_resident.taxpayer",
        type="money",
        label="Other income adjustments while a Virginia resident (Column A2)",
        description="Portion of other adjustments to income attributable to your period of residence in Virginia for Section A.",
    )
    if other_adjustments is None:
        return no_value(evidence=[form_line, column, header, source])
    return value(other_adjustments, evidence=[form_line, column, header, source])


@field_rule(
    target="va.source_documents.2025_760py_schedule_of_income.page_1.field_20",
    type="money",
    mode="calculated",
    provides="adjustments.other.not_va_resident.taxpayer",
)
def section_a_line_6_other_adjustments_not_va_resident(context):
    col_a1 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_18",
        type="money",
    )
    col_a2 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_19",
        type="money",
    )
    form_line = embedded("Other income adjustments (enclose explanation)")
    column = embedded("Column A3")
    header = embedded("While NOT VA Resident")
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "Enter in Column 1 all adjustments to income as shown on\nyour federal return other than the moving expenses included\non Schedule of Income, Line 5. This includes, but is not limited\nto, reimbursed employee business expenses, payments to an\nIRA and alimony paid. In Column 2, enter the portion of these\nadjustments that is attributable to your period of residence in\nVirginia. Enter in Column 3 the balance of these adjustments.",
    )
    if col_a1 is None and col_a2 is None:
        return no_value(evidence=[form_line, column, header, source])
    federal_amount = col_a1 if col_a1 is not None else dollars(0)
    va_resident_amount = col_a2 if col_a2 is not None else dollars(0)
    return value(federal_amount - va_resident_amount, evidence=[form_line, column, header, source])

@field_rule(
    target="va.source_documents.2025_760py_schedule_of_income.page_1.field_21",
    type="money",
    mode="calculated",
    provides="income.federal_adjusted_gross_income.federal",
)
def section_a_line_7_federal_agi_federal(context):
    line_4 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_12",
        type="money",
    )
    line_5 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_15",
        type="money",
    )
    line_6 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_18",
        type="money",
    )
    form_line = embedded("7. Federal adjusted gross income")
    form_formula = embedded("(Line 4 less Lines 5 and 6)*")
    column = embedded("Column A1")
    header = embedded("Federal Return")
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "Subtract the total of Line 5 and Line 6 from Line 4 and enter\nthe balance here.",
    )
    if line_4 is None and line_5 is None and line_6 is None:
        return no_value(evidence=[form_line, form_formula, column, header, source])
    gross_income = line_4 if line_4 is not None else dollars(0)
    moving_expenses = line_5 if line_5 is not None else dollars(0)
    other_adjustments = line_6 if line_6 is not None else dollars(0)
    return value(
        gross_income - (moving_expenses + other_adjustments),
        evidence=[form_line, form_formula, column, header, source],
    )


@field_rule(
    target="va.source_documents.2025_760py_schedule_of_income.page_1.field_22",
    type="money",
    mode="calculated",
    provides="income.federal_adjusted_gross_income.va_resident",
)
def section_a_line_7_federal_agi_va_resident(context):
    line_4 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_13",
        type="money",
    )
    line_5 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_16",
        type="money",
    )
    line_6 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_19",
        type="money",
    )
    form_line = embedded("7. Federal adjusted gross income")
    form_formula = embedded("(Line 4 less Lines 5 and 6)*")
    column = embedded("Column A2")
    header = embedded("While VA Resident")
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "Subtract the total of Line 5 and Line 6 from Line 4 and enter\nthe balance here.",
    )
    if line_4 is None and line_5 is None and line_6 is None:
        return no_value(evidence=[form_line, form_formula, column, header, source])
    gross_income = line_4 if line_4 is not None else dollars(0)
    moving_expenses = line_5 if line_5 is not None else dollars(0)
    other_adjustments = line_6 if line_6 is not None else dollars(0)
    return value(
        gross_income - (moving_expenses + other_adjustments),
        evidence=[form_line, form_formula, column, header, source],
    )


@field_rule(
    target="va.source_documents.2025_760py_schedule_of_income.page_1.field_23",
    type="money",
    mode="calculated",
    provides="income.federal_adjusted_gross_income.not_va_resident",
)
def section_a_line_7_federal_agi_not_va_resident(context):
    line_4 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_14",
        type="money",
    )
    line_5 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_17",
        type="money",
    )
    line_6 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_20",
        type="money",
    )
    form_line = embedded("7. Federal adjusted gross income")
    form_formula = embedded("(Line 4 less Lines 5 and 6)*")
    column = embedded("Column A3")
    header = embedded("While NOT VA Resident")
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "Subtract the total of Line 5 and Line 6 from Line 4 and enter\nthe balance here.",
    )
    if line_4 is None and line_5 is None and line_6 is None:
        return no_value(evidence=[form_line, form_formula, column, header, source])
    gross_income = line_4 if line_4 is not None else dollars(0)
    moving_expenses = line_5 if line_5 is not None else dollars(0)
    other_adjustments = line_6 if line_6 is not None else dollars(0)
    return value(
        gross_income - (moving_expenses + other_adjustments),
        evidence=[form_line, form_formula, column, header, source],
    )

@field_rule(
    target="va.source_documents.2025_760py_schedule_of_income.page_1.field_24",
    type="money",
    mode="calculated",
    provides="modifications.net_conformity.federal.taxpayer",
)
def section_a_line_8_net_conformity_modifications_federal(context):
    addition = fact(
        context,
        "primary_conformity_addition",
        type="money",
        label="Conformity addition (Schedule 760PY ADJ, Line 2a, Column A)",
        description="Conformity addition from Virginia Schedule 760PY ADJ, Line 2a, Column A (include spouse if Filing Status 2).",
    )
    subtraction = fact(
        context,
        "primary_conformity_subtraction",
        type="money",
        label="Conformity subtraction (Schedule 760PY ADJ, Line 6a, Column A)",
        description="Conformity subtraction from Virginia Schedule 760PY ADJ, Line 6a, Column A (include spouse if Filing Status 2).",
    )
    form_line = embedded("8. Net conformity modifications")
    column = embedded("Column A1")
    header = embedded("Federal Return")
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "Complete Schedule 760PY ADJ, Lines 2a and 6a, and enter\nthe net amount on Line 8, Column 1 of the Schedule of\nIncome.",
    )
    if addition is None and subtraction is None:
        return no_value(evidence=[form_line, column, header, source])
    addition_amount = addition if addition is not None else dollars(0)
    subtraction_amount = subtraction if subtraction is not None else dollars(0)
    return value(
        addition_amount - subtraction_amount,
        evidence=[form_line, column, header, source],
    )


@field_rule(
    target="va.source_documents.2025_760py_schedule_of_income.page_1.field_25",
    type="money",
    mode="user_entry",
)
def section_a_line_8_net_conformity_modifications_va_resident(context):
    form_line = embedded("8. Net conformity modifications")
    column = embedded("Column A2")
    header = embedded("While VA Resident")
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "In Column 2, enter the portion attributable to your\nperiod of residence in Virginia.",
    )
    va_conformity = fact(
        context,
        "modifications.net_conformity.va_resident.taxpayer",
        type="money",
        label="Net conformity modifications while a Virginia resident (Column A2)",
        description="Portion of net conformity modifications attributable to your period of residence in Virginia for Section A (include spouse if Filing Status 2).",
    )
    if va_conformity is None:
        return no_value(evidence=[form_line, column, header, source])
    return value(va_conformity, evidence=[form_line, column, header, source])


@field_rule(
    target="va.source_documents.2025_760py_schedule_of_income.page_1.field_26",
    type="money",
    mode="calculated",
    provides="modifications.net_conformity.not_va_resident.taxpayer",
)
def section_a_line_8_net_conformity_modifications_not_va_resident(context):
    col_a1 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_24",
        type="money",
    )
    col_a2 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_25",
        type="money",
    )
    form_line = embedded("Net conformity modifications")
    column = embedded("Column A3")
    header = embedded("While NOT VA Resident")
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "Complete Schedule 760PY ADJ, Lines 2a and 6a, and enter\nthe net amount on Line 8, Column 1 of the Schedule of\nIncome. In Column 2, enter the portion attributable to your\nperiod of residence in Virginia. Enter the balance in Column 3.",
    )
    if col_a1 is None and col_a2 is None:
        return no_value(evidence=[form_line, column, header, source])
    federal_amount = col_a1 if col_a1 is not None else dollars(0)
    va_resident_amount = col_a2 if col_a2 is not None else dollars(0)
    return value(
        federal_amount - va_resident_amount,
        evidence=[form_line, column, header, source],
    )

@field_rule(
    target="va.source_documents.2025_760py_schedule_of_income.page_1.field_27",
    type="money",
    mode="calculated",
    provides="income.conformity_federal_adjusted_gross_income.federal",
)
def section_a_line_9_conformity_fagi_federal(context):
    line_7 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_21",
        type="money",
    )
    line_8 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_24",
        type="money",
    )
    form_line = embedded("9. Conformity Federal Adjusted Gross Income (add")
    form_formula = embedded("Lines 7 and 8).............................................................9")
    column = embedded("Column A1")
    header = embedded("Federal Return")
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "Combine Line 7 and Line 8 and enter the result.",
    )
    if line_7 is None and line_8 is None:
        return no_value(evidence=[form_line, form_formula, column, header, source])
    federal_agi = line_7 if line_7 is not None else dollars(0)
    net_conformity = line_8 if line_8 is not None else dollars(0)
    return value(
        federal_agi + net_conformity,
        evidence=[form_line, form_formula, column, header, source],
    )


@field_rule(
    target="va.source_documents.2025_760py_schedule_of_income.page_1.field_28",
    type="money",
    mode="calculated",
    provides="income.conformity_federal_adjusted_gross_income.va_resident",
)
def section_a_line_9_conformity_fagi_va_resident(context):
    line_7 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_22",
        type="money",
    )
    line_8 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_25",
        type="money",
    )
    form_line = embedded("9. Conformity Federal Adjusted Gross Income (add")
    form_formula = embedded("Lines 7 and 8).............................................................9")
    column = embedded("Column A2")
    header = embedded("While VA Resident")
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "Combine Line 7 and Line 8 and enter the result.",
    )
    if line_7 is None and line_8 is None:
        return no_value(evidence=[form_line, form_formula, column, header, source])
    federal_agi = line_7 if line_7 is not None else dollars(0)
    net_conformity = line_8 if line_8 is not None else dollars(0)
    return value(
        federal_agi + net_conformity,
        evidence=[form_line, form_formula, column, header, source],
    )


@field_rule(
    target="va.source_documents.2025_760py_schedule_of_income.page_1.field_29",
    type="money",
    mode="calculated",
    provides="income.conformity_federal_adjusted_gross_income.not_va_resident",
)
def section_a_line_9_conformity_fagi_not_va_resident(context):
    line_7 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_23",
        type="money",
    )
    line_8 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_26",
        type="money",
    )
    form_line = embedded("9. Conformity Federal Adjusted Gross Income (add")
    form_formula = embedded("Lines 7 and 8).............................................................9")
    column = embedded("Column A3")
    header = embedded("While NOT VA Resident")
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "Combine Line 7 and Line 8 and enter the result. Enter the total\nof Line 9, Column 3, on Form 760PY, Line 7.",
    )
    if line_7 is None and line_8 is None:
        return no_value(evidence=[form_line, form_formula, column, header, source])
    federal_agi = line_7 if line_7 is not None else dollars(0)
    net_conformity = line_8 if line_8 is not None else dollars(0)
    return value(
        federal_agi + net_conformity,
        evidence=[form_line, form_formula, column, header, source],
    )

@field_rule(target="va.source_documents.2025_760py_schedule_of_income.page_1.field_30", type="money", mode="user_entry")
def section_b_line_1_wages_federal(context):
    section_b = embedded("Spouse Must Complete Section B if claiming Filing Status 4")
    form_line = embedded("1. Wages, salaries, tips, etc............................................1")
    column = embedded("Column B1")
    header = embedded("Federal Return")
    status_note = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "Note: If claiming Filing Status 4, complete both the “A” and “B”\nsections of the schedule. For all other filing statuses, complete\nonly the “A” section.",
    )
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "Enter in Column 1 the total amount of wages as shown on\nyour federal return.",
    )
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single (Filing Status 1)",
            "married_filing_jointly": "Married Filing Jointly (Filing Status 2)",
            "married_filing_separately": "Married Filing Separately (Filing Status 3)",
            "married_filing_combined": "Married Filing Combined Return (Filing Status 4)",
        },
        description="Virginia Form 760PY filing status.",
    )
    if filing_status != "married_filing_combined":
        return no_value(evidence=[section_b, status_note])
    wages = fact(
        context,
        "income.wages_salaries_tips.federal.spouse",
        type="money",
        label="Spouse's wages, salaries, tips, etc. (Federal return, Column B1)",
        description="Total wages, salaries, tips, etc. as shown on your federal return for spouse in Section B (Filing Status 4 only).",
    )
    if wages is None:
        return no_value(evidence=[section_b, form_line, column, header, status_note, source])
    return value(wages, evidence=[section_b, form_line, column, header, status_note, source])


@field_rule(target="va.source_documents.2025_760py_schedule_of_income.page_1.field_31", type="money", mode="user_entry")
def section_b_line_1_wages_va_resident(context):
    section_b = embedded("Spouse Must Complete Section B if claiming Filing Status 4")
    form_line = embedded("1. Wages, salaries, tips, etc............................................1")
    column = embedded("Column B2")
    header = embedded("While VA Resident")
    status_note = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "Note: If claiming Filing Status 4, complete both the “A” and “B”\nsections of the schedule. For all other filing statuses, complete\nonly the “A” section.",
    )
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "In Column 2, enter the portion of wages\nattributable to your period of residence in Virginia.",
    )
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single (Filing Status 1)",
            "married_filing_jointly": "Married Filing Jointly (Filing Status 2)",
            "married_filing_separately": "Married Filing Separately (Filing Status 3)",
            "married_filing_combined": "Married Filing Combined Return (Filing Status 4)",
        },
        description="Virginia Form 760PY filing status.",
    )
    if filing_status != "married_filing_combined":
        return no_value(evidence=[section_b, status_note])
    wages = fact(
        context,
        "income.wages_salaries_tips.va_resident.spouse",
        type="money",
        label="Spouse's wages, salaries, tips, etc. while a Virginia resident (Column B2)",
        description="Portion of spouse's wages, salaries, tips, etc. attributable to their period of residence in Virginia for Section B (Filing Status 4 only).",
    )
    if wages is None:
        return no_value(evidence=[section_b, form_line, column, header, status_note, source])
    return value(wages, evidence=[section_b, form_line, column, header, status_note, source])


@field_rule(
    target="va.source_documents.2025_760py_schedule_of_income.page_1.field_32",
    type="money",
    mode="calculated",
    provides="income.wages_salaries_tips.not_va_resident.spouse",
)
def section_b_line_1_wages_not_va_resident(context):
    section_b = embedded("Spouse Must Complete Section B if claiming Filing Status 4")
    form_line = embedded("Wages, salaries, tips, etc.")
    column = embedded("Column B3")
    header = embedded("While NOT VA Resident")
    status_note = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "Note: If claiming Filing Status 4, complete both the “A” and “B”\nsections of the schedule. For all other filing statuses, complete\nonly the “A” section.",
    )
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "Enter in Column 1 the total amount of wages as shown on\nyour federal return. In Column 2, enter the portion of wages\nattributable to your period of residence in Virginia. Enter the\nbalance in Column 3.",
    )
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single (Filing Status 1)",
            "married_filing_jointly": "Married Filing Jointly (Filing Status 2)",
            "married_filing_separately": "Married Filing Separately (Filing Status 3)",
            "married_filing_combined": "Married Filing Combined Return (Filing Status 4)",
        },
        description="Virginia Form 760PY filing status.",
    )
    if filing_status != "married_filing_combined":
        return no_value(evidence=[section_b, status_note])
    col_b1 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_30",
        type="money",
    )
    col_b2 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_31",
        type="money",
    )
    if col_b1 is None and col_b2 is None:
        return no_value(evidence=[section_b, form_line, column, header, status_note, source])
    federal_wages = col_b1 if col_b1 is not None else dollars(0)
    va_resident_wages = col_b2 if col_b2 is not None else dollars(0)
    return value(
        federal_wages - va_resident_wages,
        evidence=[section_b, form_line, column, header, status_note, source],
    )

@field_rule(target="va.source_documents.2025_760py_schedule_of_income.page_1.field_33", type="money", mode="user_entry")
def section_b_line_2_interest_dividends_federal(context):
    section_b = embedded("Spouse Must Complete Section B if claiming Filing Status 4")
    form_line = embedded("2.  Interest and dividends.................................................2")
    column = embedded("Column B1")
    header = embedded("Federal Return")
    status_note = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "Note: If claiming Filing Status 4, complete both the “A” and “B”\nsections of the schedule. For all other filing statuses, complete\nonly the “A” section.",
    )
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "Enter in Column 1 the total amount of interest and dividends\nas shown on your federal return.",
    )
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single (Filing Status 1)",
            "married_filing_jointly": "Married Filing Jointly (Filing Status 2)",
            "married_filing_separately": "Married Filing Separately (Filing Status 3)",
            "married_filing_combined": "Married Filing Combined Return (Filing Status 4)",
        },
        description="Virginia Form 760PY filing status.",
    )
    if filing_status != "married_filing_combined":
        return no_value(evidence=[section_b, status_note])
    interest_dividends = fact(
        context,
        "income.interest_dividends.federal.spouse",
        type="money",
        label="Spouse's interest and dividends (Federal return, Column B1)",
        description="Total interest and dividends as shown on your federal return for spouse in Section B (Filing Status 4 only).",
    )
    if interest_dividends is None:
        return no_value(evidence=[section_b, form_line, column, header, status_note, source])
    return value(
        interest_dividends,
        evidence=[section_b, form_line, column, header, status_note, source],
    )


@field_rule(target="va.source_documents.2025_760py_schedule_of_income.page_1.field_34", type="money", mode="user_entry")
def section_b_line_2_interest_dividends_va_resident(context):
    section_b = embedded("Spouse Must Complete Section B if claiming Filing Status 4")
    form_line = embedded("2.  Interest and dividends.................................................2")
    column = embedded("Column B2")
    header = embedded("While VA Resident")
    status_note = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "Note: If claiming Filing Status 4, complete both the “A” and “B”\nsections of the schedule. For all other filing statuses, complete\nonly the “A” section.",
    )
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "In Column 2, enter the\nportion of interest and dividends attributable to your period\nof residence in Virginia.",
    )
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single (Filing Status 1)",
            "married_filing_jointly": "Married Filing Jointly (Filing Status 2)",
            "married_filing_separately": "Married Filing Separately (Filing Status 3)",
            "married_filing_combined": "Married Filing Combined Return (Filing Status 4)",
        },
        description="Virginia Form 760PY filing status.",
    )
    if filing_status != "married_filing_combined":
        return no_value(evidence=[section_b, status_note])
    interest_dividends = fact(
        context,
        "income.interest_dividends.va_resident.spouse",
        type="money",
        label="Spouse's interest and dividends while a Virginia resident (Column B2)",
        description="Portion of spouse's interest and dividends attributable to their period of residence in Virginia for Section B (Filing Status 4 only).",
    )
    if interest_dividends is None:
        return no_value(evidence=[section_b, form_line, column, header, status_note, source])
    return value(
        interest_dividends,
        evidence=[section_b, form_line, column, header, status_note, source],
    )


@field_rule(
    target="va.source_documents.2025_760py_schedule_of_income.page_1.field_35",
    type="money",
    mode="calculated",
    provides="income.interest_dividends.not_va_resident.spouse",
)
def section_b_line_2_interest_dividends_not_va_resident(context):
    section_b = embedded("Spouse Must Complete Section B if claiming Filing Status 4")
    form_line = embedded("Interest and dividends")
    column = embedded("Column B3")
    header = embedded("While NOT VA Resident")
    status_note = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "Note: If claiming Filing Status 4, complete both the “A” and “B”\nsections of the schedule. For all other filing statuses, complete\nonly the “A” section.",
    )
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "Enter in Column 1 the total amount of interest and dividends\nas shown on your federal return. In Column 2, enter the\nportion of interest and dividends attributable to your period\nof residence in Virginia. Enter the balance in Column 3.",
    )
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single (Filing Status 1)",
            "married_filing_jointly": "Married Filing Jointly (Filing Status 2)",
            "married_filing_separately": "Married Filing Separately (Filing Status 3)",
            "married_filing_combined": "Married Filing Combined Return (Filing Status 4)",
        },
        description="Virginia Form 760PY filing status.",
    )
    if filing_status != "married_filing_combined":
        return no_value(evidence=[section_b, status_note])
    col_b1 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_33",
        type="money",
    )
    col_b2 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_34",
        type="money",
    )
    if col_b1 is None and col_b2 is None:
        return no_value(evidence=[section_b, form_line, column, header, status_note, source])
    federal_amount = col_b1 if col_b1 is not None else dollars(0)
    va_resident_amount = col_b2 if col_b2 is not None else dollars(0)
    return value(
        federal_amount - va_resident_amount,
        evidence=[section_b, form_line, column, header, status_note, source],
    )

@field_rule(target="va.source_documents.2025_760py_schedule_of_income.page_1.field_36", type="money", mode="user_entry")
def section_b_line_3_pension_and_other_income_federal(context):
    section_b = embedded("Spouse Must Complete Section B if claiming Filing Status 4")
    form_line = embedded("3. Pension and other income..........................................3")
    column = embedded("Column B1")
    header = embedded("Federal Return")
    status_note = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "Note: If claiming Filing Status 4, complete both the “A” and “B”\nsections of the schedule. For all other filing statuses, complete\nonly the “A” section.",
    )
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "Enter in Column 1 the net amount of other income as shown\non your federal return. This includes, but is not limited to,\nrefunds of state and local income taxes, alimony received,\nbusiness income, taxable pensions and capital or other gains\nand losses.",
    )
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single (Filing Status 1)",
            "married_filing_jointly": "Married Filing Jointly (Filing Status 2)",
            "married_filing_separately": "Married Filing Separately (Filing Status 3)",
            "married_filing_combined": "Married Filing Combined Return (Filing Status 4)",
        },
        description="Virginia Form 760PY filing status.",
    )
    if filing_status != "married_filing_combined":
        return no_value(evidence=[section_b, status_note])
    pension_and_other = fact(
        context,
        "income.pension_and_other.federal.spouse",
        type="money",
        label="Spouse's pension and other income (Federal return, Column B1)",
        description="Net amount of spouse's pension and other income as shown on your federal return for Section B (Filing Status 4 only).",
    )
    if pension_and_other is None:
        return no_value(evidence=[section_b, form_line, column, header, status_note, source])
    return value(
        pension_and_other,
        evidence=[section_b, form_line, column, header, status_note, source],
    )


@field_rule(target="va.source_documents.2025_760py_schedule_of_income.page_1.field_37", type="money", mode="user_entry")
def section_b_line_3_pension_and_other_income_va_resident(context):
    section_b = embedded("Spouse Must Complete Section B if claiming Filing Status 4")
    form_line = embedded("3. Pension and other income..........................................3")
    column = embedded("Column B2")
    header = embedded("While VA Resident")
    status_note = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "Note: If claiming Filing Status 4, complete both the “A” and “B”\nsections of the schedule. For all other filing statuses, complete\nonly the “A” section.",
    )
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "In Column 2, enter the portion of other income\nattributable to your period of residence in Virginia.",
    )
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single (Filing Status 1)",
            "married_filing_jointly": "Married Filing Jointly (Filing Status 2)",
            "married_filing_separately": "Married Filing Separately (Filing Status 3)",
            "married_filing_combined": "Married Filing Combined Return (Filing Status 4)",
        },
        description="Virginia Form 760PY filing status.",
    )
    if filing_status != "married_filing_combined":
        return no_value(evidence=[section_b, status_note])
    pension_and_other = fact(
        context,
        "income.pension_and_other.va_resident.spouse",
        type="money",
        label="Spouse's pension and other income while a Virginia resident (Column B2)",
        description="Portion of spouse's pension and other income attributable to their period of residence in Virginia for Section B (Filing Status 4 only).",
    )
    if pension_and_other is None:
        return no_value(evidence=[section_b, form_line, column, header, status_note, source])
    return value(
        pension_and_other,
        evidence=[section_b, form_line, column, header, status_note, source],
    )


@field_rule(
    target="va.source_documents.2025_760py_schedule_of_income.page_1.field_38",
    type="money",
    mode="calculated",
    provides="income.pension_and_other.not_va_resident.spouse",
)
def section_b_line_3_pension_and_other_income_not_va_resident(context):
    section_b = embedded("Spouse Must Complete Section B if claiming Filing Status 4")
    form_line = embedded("Pension and other income")
    column = embedded("Column B3")
    header = embedded("While NOT VA Resident")
    status_note = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "Note: If claiming Filing Status 4, complete both the “A” and “B”\nsections of the schedule. For all other filing statuses, complete\nonly the “A” section.",
    )
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "Enter in Column 1 the net amount of other income as shown\non your federal return. This includes, but is not limited to,\nrefunds of state and local income taxes, alimony received,\nbusiness income, taxable pensions and capital or other gains\nand losses. In Column 2, enter the portion of other income\nattributable to your period of residence in Virginia. Enter the\nbalance in Column 3.",
    )
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single (Filing Status 1)",
            "married_filing_jointly": "Married Filing Jointly (Filing Status 2)",
            "married_filing_separately": "Married Filing Separately (Filing Status 3)",
            "married_filing_combined": "Married Filing Combined Return (Filing Status 4)",
        },
        description="Virginia Form 760PY filing status.",
    )
    if filing_status != "married_filing_combined":
        return no_value(evidence=[section_b, status_note])
    col_b1 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_36",
        type="money",
    )
    col_b2 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_37",
        type="money",
    )
    if col_b1 is None and col_b2 is None:
        return no_value(evidence=[section_b, form_line, column, header, status_note, source])
    federal_amount = col_b1 if col_b1 is not None else dollars(0)
    va_resident_amount = col_b2 if col_b2 is not None else dollars(0)
    return value(
        federal_amount - va_resident_amount,
        evidence=[section_b, form_line, column, header, status_note, source],
    )

@field_rule(
    target="va.source_documents.2025_760py_schedule_of_income.page_1.field_39",
    type="money",
    mode="calculated",
    provides="spouse.income.gross_income.federal",
)
def section_b_line_4_gross_income_federal(context):
    section_b = embedded("Spouse Must Complete Section B if claiming Filing Status 4")
    form_line = embedded("4. Gross income (add Lines 1, 2 and 3)..........................4")
    column = embedded("Column B1")
    header = embedded("Federal Return")
    status_note = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "Note: If claiming Filing Status 4, complete both the “A” and “B”\nsections of the schedule. For all other filing statuses, complete\nonly the “A” section.",
    )
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "Add Lines 1, 2, and 3 and enter the total here.",
    )
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single (Filing Status 1)",
            "married_filing_jointly": "Married Filing Jointly (Filing Status 2)",
            "married_filing_separately": "Married Filing Separately (Filing Status 3)",
            "married_filing_combined": "Married Filing Combined Return (Filing Status 4)",
        },
        description="Virginia Form 760PY filing status.",
    )
    if filing_status != "married_filing_combined":
        return no_value(evidence=[section_b, status_note])
    line_1 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_30",
        type="money",
        blank="zero",
    )
    line_2 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_33",
        type="money",
        blank="zero",
    )
    line_3 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_36",
        type="money",
        blank="zero",
    )
    return value(
        line_1 + line_2 + line_3,
        evidence=[section_b, form_line, column, header, status_note, source],
    )


@field_rule(
    target="va.source_documents.2025_760py_schedule_of_income.page_1.field_40",
    type="money",
    mode="calculated",
    provides="spouse.income.gross_income.va_resident",
)
def section_b_line_4_gross_income_va_resident(context):
    section_b = embedded("Spouse Must Complete Section B if claiming Filing Status 4")
    form_line = embedded("4. Gross income (add Lines 1, 2 and 3)..........................4")
    column = embedded("Column B2")
    header = embedded("While VA Resident")
    status_note = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "Note: If claiming Filing Status 4, complete both the “A” and “B”\nsections of the schedule. For all other filing statuses, complete\nonly the “A” section.",
    )
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "Add Lines 1, 2, and 3 and enter the total here.",
    )
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single (Filing Status 1)",
            "married_filing_jointly": "Married Filing Jointly (Filing Status 2)",
            "married_filing_separately": "Married Filing Separately (Filing Status 3)",
            "married_filing_combined": "Married Filing Combined Return (Filing Status 4)",
        },
        description="Virginia Form 760PY filing status.",
    )
    if filing_status != "married_filing_combined":
        return no_value(evidence=[section_b, status_note])
    line_1 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_31",
        type="money",
        blank="zero",
    )
    line_2 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_34",
        type="money",
        blank="zero",
    )
    line_3 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_37",
        type="money",
        blank="zero",
    )
    return value(
        line_1 + line_2 + line_3,
        evidence=[section_b, form_line, column, header, status_note, source],
    )


@field_rule(
    target="va.source_documents.2025_760py_schedule_of_income.page_1.field_41",
    type="money",
    mode="calculated",
    provides="spouse.income.gross_income.not_va_resident",
)
def section_b_line_4_gross_income_not_va_resident(context):
    section_b = embedded("Spouse Must Complete Section B if claiming Filing Status 4")
    form_line = embedded("4. Gross income (add Lines 1, 2 and 3)..........................4")
    column = embedded("Column B3")
    header = embedded("While NOT VA Resident")
    status_note = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "Note: If claiming Filing Status 4, complete both the “A” and “B”\nsections of the schedule. For all other filing statuses, complete\nonly the “A” section.",
    )
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "Add Lines 1, 2, and 3 and enter the total here.",
    )
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single (Filing Status 1)",
            "married_filing_jointly": "Married Filing Jointly (Filing Status 2)",
            "married_filing_separately": "Married Filing Separately (Filing Status 3)",
            "married_filing_combined": "Married Filing Combined Return (Filing Status 4)",
        },
        description="Virginia Form 760PY filing status.",
    )
    if filing_status != "married_filing_combined":
        return no_value(evidence=[section_b, status_note])
    line_1 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_32",
        type="money",
        blank="zero",
    )
    line_2 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_35",
        type="money",
        blank="zero",
    )
    line_3 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_38",
        type="money",
        blank="zero",
    )
    return value(
        line_1 + line_2 + line_3,
        evidence=[section_b, form_line, column, header, status_note, source],
    )

@field_rule(target="va.source_documents.2025_760py_schedule_of_income.page_1.field_42", type="money", mode="user_entry")
def section_b_line_5_moving_expenses_federal(context):
    section_b = embedded("Spouse Must Complete Section B if claiming Filing Status 4")
    form_line = embedded("5. Adjustments to income: moving expenses.................5")
    column = embedded("Column B1")
    header = embedded("Federal Return")
    status_note = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "Note: If claiming Filing Status 4, complete both the “A” and “B”\nsections of the schedule. For all other filing statuses, complete\nonly the “A” section.",
    )
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "Enter in Column 1 the total moving expenses claimed as an\nadjustment to income on your federal return.",
    )
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single (Filing Status 1)",
            "married_filing_jointly": "Married Filing Jointly (Filing Status 2)",
            "married_filing_separately": "Married Filing Separately (Filing Status 3)",
            "married_filing_combined": "Married Filing Combined Return (Filing Status 4)",
        },
        description="Virginia Form 760PY filing status.",
    )
    if filing_status != "married_filing_combined":
        return no_value(evidence=[section_b, status_note])
    moving_expenses = fact(
        context,
        "adjustments.moving_expenses.federal.spouse",
        type="money",
        label="Spouse's adjustments to income: moving expenses (Federal return, Column B1)",
        description="Total moving expenses claimed as an adjustment to income on your federal return for spouse in Section B (Filing Status 4 only).",
    )
    if moving_expenses is None:
        return no_value(evidence=[section_b, form_line, column, header, status_note, source])
    return value(
        moving_expenses,
        evidence=[section_b, form_line, column, header, status_note, source],
    )


@field_rule(target="va.source_documents.2025_760py_schedule_of_income.page_1.field_43", type="money", mode="user_entry")
def section_b_line_5_moving_expenses_va_resident(context):
    section_b = embedded("Spouse Must Complete Section B if claiming Filing Status 4")
    form_line = embedded("5. Adjustments to income: moving expenses.................5")
    column = embedded("Column B2")
    header = embedded("While VA Resident")
    status_note = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "Note: If claiming Filing Status 4, complete both the “A” and “B”\nsections of the schedule. For all other filing statuses, complete\nonly the “A” section.",
    )
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "If you moved\nto Virginia, claim the moving expenses in Column A2 and/or\nB2 as an expense to Virginia income.",
    )
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single (Filing Status 1)",
            "married_filing_jointly": "Married Filing Jointly (Filing Status 2)",
            "married_filing_separately": "Married Filing Separately (Filing Status 3)",
            "married_filing_combined": "Married Filing Combined Return (Filing Status 4)",
        },
        description="Virginia Form 760PY filing status.",
    )
    if filing_status != "married_filing_combined":
        return no_value(evidence=[section_b, status_note])
    moving_expenses = fact(
        context,
        "adjustments.moving_expenses.va_resident.spouse",
        type="money",
        label="Spouse's adjustments to income: moving expenses while a Virginia resident (Column B2)",
        description="Spouse's moving expenses claimed as an expense to Virginia income if moving to Virginia for Section B (Filing Status 4 only).",
    )
    if moving_expenses is None:
        return no_value(evidence=[section_b, form_line, column, header, status_note, source])
    return value(
        moving_expenses,
        evidence=[section_b, form_line, column, header, status_note, source],
    )


@field_rule(
    target="va.source_documents.2025_760py_schedule_of_income.page_1.field_44",
    type="money",
    mode="calculated",
    provides="adjustments.moving_expenses.not_va_resident.spouse",
)
def section_b_line_5_moving_expenses_not_va_resident(context):
    section_b = embedded("Spouse Must Complete Section B if claiming Filing Status 4")
    form_line = embedded("Adjustments to income: moving expenses")
    column = embedded("Column B3")
    header = embedded("While NOT VA Resident")
    status_note = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "Note: If claiming Filing Status 4, complete both the “A” and “B”\nsections of the schedule. For all other filing statuses, complete\nonly the “A” section.",
    )
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "Enter in Column 1 the total moving expenses claimed as an\nadjustment to income on your federal return. If you moved\nto Virginia, claim the moving expenses in Column A2 and/or\nB2 as an expense to Virginia income. If you moved outside\nof Virginia, claim the moving expenses in Column A3 and/\nor B3. Moving expenses are considered an expense to the\nincome from the state to which you move.",
    )
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single (Filing Status 1)",
            "married_filing_jointly": "Married Filing Jointly (Filing Status 2)",
            "married_filing_separately": "Married Filing Separately (Filing Status 3)",
            "married_filing_combined": "Married Filing Combined Return (Filing Status 4)",
        },
        description="Virginia Form 760PY filing status.",
    )
    if filing_status != "married_filing_combined":
        return no_value(evidence=[section_b, status_note])
    col_b1 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_42",
        type="money",
    )
    col_b2 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_43",
        type="money",
    )
    if col_b1 is None and col_b2 is None:
        return no_value(evidence=[section_b, form_line, column, header, status_note, source])
    federal_amount = col_b1 if col_b1 is not None else dollars(0)
    va_resident_amount = col_b2 if col_b2 is not None else dollars(0)
    return value(
        federal_amount - va_resident_amount,
        evidence=[section_b, form_line, column, header, status_note, source],
    )

@field_rule(target="va.source_documents.2025_760py_schedule_of_income.page_1.field_45", type="money", mode="user_entry")
def section_b_line_6_other_adjustments_federal(context):
    section_b = embedded("Spouse Must Complete Section B if claiming Filing Status 4")
    form_line = embedded("6. Other income adjustments (enclose explanation).......6")
    column = embedded("Column B1")
    header = embedded("Federal Return")
    status_note = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "Note: If claiming Filing Status 4, complete both the “A” and “B”\nsections of the schedule. For all other filing statuses, complete\nonly the “A” section.",
    )
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "Enter in Column 1 all adjustments to income as shown on\nyour federal return other than the moving expenses included\non Schedule of Income, Line 5. This includes, but is not limited\nto, reimbursed employee business expenses, payments to an\nIRA and alimony paid.",
    )
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single (Filing Status 1)",
            "married_filing_jointly": "Married Filing Jointly (Filing Status 2)",
            "married_filing_separately": "Married Filing Separately (Filing Status 3)",
            "married_filing_combined": "Married Filing Combined Return (Filing Status 4)",
        },
        description="Virginia Form 760PY filing status.",
    )
    if filing_status != "married_filing_combined":
        return no_value(evidence=[section_b, status_note])
    supporting(
        context,
        "adjustments.other.explanation.spouse",
        type="text",
        label="Explanation of spouse's other income adjustments",
        evidence=[form_line],
    )
    other_adjustments = fact(
        context,
        "adjustments.other.federal.spouse",
        type="money",
        label="Spouse's other income adjustments (Federal return, Column B1)",
        description="All adjustments to income as shown on your federal return other than moving expenses included on Line 5 for spouse in Section B (Filing Status 4 only).",
    )
    if other_adjustments is None:
        return no_value(evidence=[section_b, form_line, column, header, status_note, source])
    if other_adjustments != dollars(0):
        require(context, "adjustments.other.explanation.spouse", evidence=[form_line])
    return value(
        other_adjustments,
        evidence=[section_b, form_line, column, header, status_note, source],
    )


@field_rule(target="va.source_documents.2025_760py_schedule_of_income.page_1.field_46", type="money", mode="user_entry")
def section_b_line_6_other_adjustments_va_resident(context):
    section_b = embedded("Spouse Must Complete Section B if claiming Filing Status 4")
    form_line = embedded("6. Other income adjustments (enclose explanation).......6")
    column = embedded("Column B2")
    header = embedded("While VA Resident")
    status_note = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "Note: If claiming Filing Status 4, complete both the “A” and “B”\nsections of the schedule. For all other filing statuses, complete\nonly the “A” section.",
    )
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "In Column 2, enter the portion of these\nadjustments that is attributable to your period of residence in\nVirginia.",
    )
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single (Filing Status 1)",
            "married_filing_jointly": "Married Filing Jointly (Filing Status 2)",
            "married_filing_separately": "Married Filing Separately (Filing Status 3)",
            "married_filing_combined": "Married Filing Combined Return (Filing Status 4)",
        },
        description="Virginia Form 760PY filing status.",
    )
    if filing_status != "married_filing_combined":
        return no_value(evidence=[section_b, status_note])
    other_adjustments = fact(
        context,
        "adjustments.other.va_resident.spouse",
        type="money",
        label="Spouse's other income adjustments while a Virginia resident (Column B2)",
        description="Portion of spouse's other adjustments to income attributable to their period of residence in Virginia for Section B (Filing Status 4 only).",
    )
    if other_adjustments is None:
        return no_value(evidence=[section_b, form_line, column, header, status_note, source])
    return value(
        other_adjustments,
        evidence=[section_b, form_line, column, header, status_note, source],
    )


@field_rule(
    target="va.source_documents.2025_760py_schedule_of_income.page_1.field_47",
    type="money",
    mode="calculated",
    provides="adjustments.other.not_va_resident.spouse",
)
def section_b_line_6_other_adjustments_not_va_resident(context):
    section_b = embedded("Spouse Must Complete Section B if claiming Filing Status 4")
    form_line = embedded("Other income adjustments (enclose explanation)")
    column = embedded("Column B3")
    header = embedded("While NOT VA Resident")
    status_note = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "Note: If claiming Filing Status 4, complete both the “A” and “B”\nsections of the schedule. For all other filing statuses, complete\nonly the “A” section.",
    )
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "Enter in Column 1 all adjustments to income as shown on\nyour federal return other than the moving expenses included\non Schedule of Income, Line 5. This includes, but is not limited\nto, reimbursed employee business expenses, payments to an\nIRA and alimony paid. In Column 2, enter the portion of these\nadjustments that is attributable to your period of residence in\nVirginia. Enter in Column 3 the balance of these adjustments.",
    )
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single (Filing Status 1)",
            "married_filing_jointly": "Married Filing Jointly (Filing Status 2)",
            "married_filing_separately": "Married Filing Separately (Filing Status 3)",
            "married_filing_combined": "Married Filing Combined Return (Filing Status 4)",
        },
        description="Virginia Form 760PY filing status.",
    )
    if filing_status != "married_filing_combined":
        return no_value(evidence=[section_b, status_note])
    col_b1 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_45",
        type="money",
    )
    col_b2 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_46",
        type="money",
    )
    if col_b1 is None and col_b2 is None:
        return no_value(evidence=[section_b, form_line, column, header, status_note, source])
    federal_amount = col_b1 if col_b1 is not None else dollars(0)
    va_resident_amount = col_b2 if col_b2 is not None else dollars(0)
    return value(
        federal_amount - va_resident_amount,
        evidence=[section_b, form_line, column, header, status_note, source],
    )

@field_rule(
    target="va.source_documents.2025_760py_schedule_of_income.page_1.field_48",
    type="money",
    mode="calculated",
    provides="spouse.income.federal_adjusted_gross_income.federal",
)
def section_b_line_7_federal_adjusted_gross_income_federal(context):
    section_b = embedded("Spouse Must Complete Section B if claiming Filing Status 4")
    form_line = embedded("7. Federal Adjusted gross income")
    formula_text = embedded("(Line 4 less Lines 5 and 6)**.......................................7")
    column = embedded("Column B1")
    header = embedded("Federal Return")
    status_note = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "Note: If claiming Filing Status 4, complete both the “A” and “B”\nsections of the schedule. For all other filing statuses, complete\nonly the “A” section.",
    )
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "Subtract the total of Line 5 and Line 6 from Line 4 and enter\nthe balance here.",
    )
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single (Filing Status 1)",
            "married_filing_jointly": "Married Filing Jointly (Filing Status 2)",
            "married_filing_separately": "Married Filing Separately (Filing Status 3)",
            "married_filing_combined": "Married Filing Combined Return (Filing Status 4)",
        },
        description="Virginia Form 760PY filing status.",
    )
    if filing_status != "married_filing_combined":
        return no_value(evidence=[section_b, status_note])
    line_4 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_39",
        type="money",
        blank="zero",
    )
    line_5 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_42",
        type="money",
        blank="zero",
    )
    line_6 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_45",
        type="money",
        blank="zero",
    )
    return value(
        line_4 - (line_5 + line_6),
        evidence=[section_b, form_line, formula_text, column, header, status_note, source],
    )


@field_rule(
    target="va.source_documents.2025_760py_schedule_of_income.page_1.field_49",
    type="money",
    mode="calculated",
    provides="spouse.income.federal_adjusted_gross_income.va_resident",
)
def section_b_line_7_federal_adjusted_gross_income_va_resident(context):
    section_b = embedded("Spouse Must Complete Section B if claiming Filing Status 4")
    form_line = embedded("7. Federal Adjusted gross income")
    formula_text = embedded("(Line 4 less Lines 5 and 6)**.......................................7")
    column = embedded("Column B2")
    header = embedded("While VA Resident")
    status_note = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "Note: If claiming Filing Status 4, complete both the “A” and “B”\nsections of the schedule. For all other filing statuses, complete\nonly the “A” section.",
    )
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "Subtract the total of Line 5 and Line 6 from Line 4 and enter\nthe balance here.",
    )
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single (Filing Status 1)",
            "married_filing_jointly": "Married Filing Jointly (Filing Status 2)",
            "married_filing_separately": "Married Filing Separately (Filing Status 3)",
            "married_filing_combined": "Married Filing Combined Return (Filing Status 4)",
        },
        description="Virginia Form 760PY filing status.",
    )
    if filing_status != "married_filing_combined":
        return no_value(evidence=[section_b, status_note])
    line_4 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_40",
        type="money",
        blank="zero",
    )
    line_5 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_43",
        type="money",
        blank="zero",
    )
    line_6 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_46",
        type="money",
        blank="zero",
    )
    return value(
        line_4 - (line_5 + line_6),
        evidence=[section_b, form_line, formula_text, column, header, status_note, source],
    )


@field_rule(
    target="va.source_documents.2025_760py_schedule_of_income.page_1.field_50",
    type="money",
    mode="calculated",
    provides="spouse.income.federal_adjusted_gross_income.not_va_resident",
)
def section_b_line_7_federal_adjusted_gross_income_not_va_resident(context):
    section_b = embedded("Spouse Must Complete Section B if claiming Filing Status 4")
    form_line = embedded("7. Federal Adjusted gross income")
    formula_text = embedded("(Line 4 less Lines 5 and 6)**.......................................7")
    column = embedded("Column B3")
    header = embedded("While NOT VA Resident")
    status_note = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "Note: If claiming Filing Status 4, complete both the “A” and “B”\nsections of the schedule. For all other filing statuses, complete\nonly the “A” section.",
    )
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "Subtract the total of Line 5 and Line 6 from Line 4 and enter\nthe balance here.",
    )
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single (Filing Status 1)",
            "married_filing_jointly": "Married Filing Jointly (Filing Status 2)",
            "married_filing_separately": "Married Filing Separately (Filing Status 3)",
            "married_filing_combined": "Married Filing Combined Return (Filing Status 4)",
        },
        description="Virginia Form 760PY filing status.",
    )
    if filing_status != "married_filing_combined":
        return no_value(evidence=[section_b, status_note])
    line_4 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_41",
        type="money",
        blank="zero",
    )
    line_5 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_44",
        type="money",
        blank="zero",
    )
    line_6 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_47",
        type="money",
        blank="zero",
    )
    return value(
        line_4 - (line_5 + line_6),
        evidence=[section_b, form_line, formula_text, column, header, status_note, source],
    )

@field_rule(
    target="va.source_documents.2025_760py_schedule_of_income.page_1.field_51",
    type="money",
    mode="calculated",
    provides="modifications.net_conformity.federal.spouse",
)
def section_b_line_8_net_conformity_modifications_federal(context):
    section_b = embedded("Spouse Must Complete Section B if claiming Filing Status 4")
    form_line = embedded("8. Net conformity modifications.......................................8")
    column = embedded("Column B1")
    header = embedded("Federal Return")
    status_note = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "Note: If claiming Filing Status 4, complete both the “A” and “B”\nsections of the schedule. For all other filing statuses, complete\nonly the “A” section.",
    )
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "Complete Schedule 760PY ADJ, Lines 2a and 6a, and enter\nthe net amount on Line 8, Column 1 of the Schedule of\nIncome.",
    )
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single (Filing Status 1)",
            "married_filing_jointly": "Married Filing Jointly (Filing Status 2)",
            "married_filing_separately": "Married Filing Separately (Filing Status 3)",
            "married_filing_combined": "Married Filing Combined Return (Filing Status 4)",
        },
        description="Virginia Form 760PY filing status.",
    )
    if filing_status != "married_filing_combined":
        return no_value(evidence=[section_b, status_note])
    addition = fact(
        context,
        "spouse_conformity_addition",
        type="money",
        label="Spouse's conformity addition (Schedule 760PY ADJ, Line 2a, Column B)",
        description="Spouse's conformity addition from Virginia Schedule 760PY ADJ, Line 2a, Column B (Filing Status 4 only).",
    )
    subtraction = fact(
        context,
        "spouse_conformity_subtraction",
        type="money",
        label="Spouse's conformity subtraction (Schedule 760PY ADJ, Line 6a, Column B)",
        description="Spouse's conformity subtraction from Virginia Schedule 760PY ADJ, Line 6a, Column B (Filing Status 4 only).",
    )
    if addition is None and subtraction is None:
        return no_value(evidence=[section_b, form_line, column, header, status_note, source])
    addition_amount = addition if addition is not None else dollars(0)
    subtraction_amount = subtraction if subtraction is not None else dollars(0)
    return value(
        addition_amount - subtraction_amount,
        evidence=[section_b, form_line, column, header, status_note, source],
    )


@field_rule(
    target="va.source_documents.2025_760py_schedule_of_income.page_1.field_52",
    type="money",
    mode="user_entry",
)
def section_b_line_8_net_conformity_modifications_va_resident(context):
    section_b = embedded("Spouse Must Complete Section B if claiming Filing Status 4")
    form_line = embedded("8. Net conformity modifications.......................................8")
    column = embedded("Column B2")
    header = embedded("While VA Resident")
    status_note = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "Note: If claiming Filing Status 4, complete both the “A” and “B”\nsections of the schedule. For all other filing statuses, complete\nonly the “A” section.",
    )
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "In Column 2, enter the portion attributable to your\nperiod of residence in Virginia.",
    )
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single (Filing Status 1)",
            "married_filing_jointly": "Married Filing Jointly (Filing Status 2)",
            "married_filing_separately": "Married Filing Separately (Filing Status 3)",
            "married_filing_combined": "Married Filing Combined Return (Filing Status 4)",
        },
        description="Virginia Form 760PY filing status.",
    )
    if filing_status != "married_filing_combined":
        return no_value(evidence=[section_b, status_note])
    va_conformity = fact(
        context,
        "modifications.net_conformity.va_resident.spouse",
        type="money",
        label="Spouse's net conformity modifications while a Virginia resident (Column B2)",
        description="Portion of spouse's net conformity modifications attributable to their period of residence in Virginia for Section B (Filing Status 4 only).",
    )
    if va_conformity is None:
        return no_value(evidence=[section_b, form_line, column, header, status_note, source])
    return value(
        va_conformity,
        evidence=[section_b, form_line, column, header, status_note, source],
    )


@field_rule(
    target="va.source_documents.2025_760py_schedule_of_income.page_1.field_53",
    type="money",
    mode="calculated",
    provides="modifications.net_conformity.not_va_resident.spouse",
)
def section_b_line_8_net_conformity_modifications_not_va_resident(context):
    section_b = embedded("Spouse Must Complete Section B if claiming Filing Status 4")
    form_line = embedded("Net conformity modifications")
    column = embedded("Column B3")
    header = embedded("While NOT VA Resident")
    status_note = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "Note: If claiming Filing Status 4, complete both the “A” and “B”\nsections of the schedule. For all other filing statuses, complete\nonly the “A” section.",
    )
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "Complete Schedule 760PY ADJ, Lines 2a and 6a, and enter\nthe net amount on Line 8, Column 1 of the Schedule of\nIncome. In Column 2, enter the portion attributable to your\nperiod of residence in Virginia. Enter the balance in Column 3.",
    )
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single (Filing Status 1)",
            "married_filing_jointly": "Married Filing Jointly (Filing Status 2)",
            "married_filing_separately": "Married Filing Separately (Filing Status 3)",
            "married_filing_combined": "Married Filing Combined Return (Filing Status 4)",
        },
        description="Virginia Form 760PY filing status.",
    )
    if filing_status != "married_filing_combined":
        return no_value(evidence=[section_b, status_note])
    col_b1 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_51",
        type="money",
    )
    col_b2 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_52",
        type="money",
    )
    if col_b1 is None and col_b2 is None:
        return no_value(evidence=[section_b, form_line, column, header, status_note, source])
    federal_amount = col_b1 if col_b1 is not None else dollars(0)
    va_resident_amount = col_b2 if col_b2 is not None else dollars(0)
    return value(
        federal_amount - va_resident_amount,
        evidence=[section_b, form_line, column, header, status_note, source],
    )

@field_rule(
    target="va.source_documents.2025_760py_schedule_of_income.page_1.field_54",
    type="money",
    mode="calculated",
    provides="spouse.income.conformity_federal_adjusted_gross_income.federal",
)
def section_b_line_9_conformity_fagi_federal(context):
    section_b = embedded("Spouse Must Complete Section B if claiming Filing Status 4")
    form_line = embedded("9. Conformity Federal Adjusted Gross Income (add")
    formula_text = embedded("Lines 7 and 8) ............................................................9")
    column = embedded("Column B1")
    header = embedded("Federal Return")
    status_note = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "Note: If claiming Filing Status 4, complete both the “A” and “B”\nsections of the schedule. For all other filing statuses, complete\nonly the “A” section.",
    )
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "Combine Line 7 and Line 8 and enter the result.",
    )
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single (Filing Status 1)",
            "married_filing_jointly": "Married Filing Jointly (Filing Status 2)",
            "married_filing_separately": "Married Filing Separately (Filing Status 3)",
            "married_filing_combined": "Married Filing Combined Return (Filing Status 4)",
        },
        description="Virginia Form 760PY filing status.",
    )
    if filing_status != "married_filing_combined":
        return no_value(evidence=[section_b, status_note])
    line_7 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_48",
        type="money",
        blank="zero",
    )
    line_8 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_51",
        type="money",
        blank="zero",
    )
    return value(
        line_7 + line_8,
        evidence=[section_b, form_line, formula_text, column, header, status_note, source],
    )


@field_rule(
    target="va.source_documents.2025_760py_schedule_of_income.page_1.field_55",
    type="money",
    mode="calculated",
    provides="spouse.income.conformity_federal_adjusted_gross_income.va_resident",
)
def section_b_line_9_conformity_fagi_va_resident(context):
    section_b = embedded("Spouse Must Complete Section B if claiming Filing Status 4")
    form_line = embedded("9. Conformity Federal Adjusted Gross Income (add")
    formula_text = embedded("Lines 7 and 8) ............................................................9")
    column = embedded("Column B2")
    header = embedded("While VA Resident")
    status_note = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "Note: If claiming Filing Status 4, complete both the “A” and “B”\nsections of the schedule. For all other filing statuses, complete\nonly the “A” section.",
    )
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "Combine Line 7 and Line 8 and enter the result.",
    )
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single (Filing Status 1)",
            "married_filing_jointly": "Married Filing Jointly (Filing Status 2)",
            "married_filing_separately": "Married Filing Separately (Filing Status 3)",
            "married_filing_combined": "Married Filing Combined Return (Filing Status 4)",
        },
        description="Virginia Form 760PY filing status.",
    )
    if filing_status != "married_filing_combined":
        return no_value(evidence=[section_b, status_note])
    line_7 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_49",
        type="money",
        blank="zero",
    )
    line_8 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_52",
        type="money",
        blank="zero",
    )
    return value(
        line_7 + line_8,
        evidence=[section_b, form_line, formula_text, column, header, status_note, source],
    )


@field_rule(
    target="va.source_documents.2025_760py_schedule_of_income.page_1.field_56",
    type="money",
    mode="calculated",
    provides="spouse.income.conformity_federal_adjusted_gross_income.not_va_resident",
)
def section_b_line_9_conformity_fagi_not_va_resident(context):
    section_b = embedded("Spouse Must Complete Section B if claiming Filing Status 4")
    form_line = embedded("9. Conformity Federal Adjusted Gross Income (add")
    formula_text = embedded("Lines 7 and 8) ............................................................9")
    column = embedded("Column B3")
    header = embedded("While NOT VA Resident")
    status_note = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "Note: If claiming Filing Status 4, complete both the “A” and “B”\nsections of the schedule. For all other filing statuses, complete\nonly the “A” section.",
    )
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "Combine Line 7 and Line 8 and enter the result. Enter the total\nof Line 9, Column 3, on Form 760PY, Line 7.",
    )
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single (Filing Status 1)",
            "married_filing_jointly": "Married Filing Jointly (Filing Status 2)",
            "married_filing_separately": "Married Filing Separately (Filing Status 3)",
            "married_filing_combined": "Married Filing Combined Return (Filing Status 4)",
        },
        description="Virginia Form 760PY filing status.",
    )
    if filing_status != "married_filing_combined":
        return no_value(evidence=[section_b, status_note])
    line_7 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_50",
        type="money",
        blank="zero",
    )
    line_8 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_53",
        type="money",
        blank="zero",
    )
    return value(
        line_7 + line_8,
        evidence=[section_b, form_line, formula_text, column, header, status_note, source],
    )


@field_rule(
    target="va.source_documents.2025_760py_schedule_of_income.page_2.field_1",
    type="text",
    mode="copied",
)
def schedule_of_income_page_2_your_name(context):
    source = embedded("Your Name")
    name = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_1",
        type="text",
    )
    if name is None:
        return no_value(evidence=[source])
    return value(name, evidence=[source])


@field_rule(
    target="va.source_documents.2025_760py_schedule_of_income.page_2.field_2",
    type="text",
    mode="copied",
)
def schedule_of_income_page_2_your_ssn(context):
    source = embedded("Your SSN")
    ssn = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_2",
        type="text",
    )
    if ssn is None:
        return no_value(evidence=[source])
    return value(ssn, evidence=[source])

@field_rule(target="va.source_documents.2025_760py_schedule_of_income.page_2.field_3", type="whole_number", mode="user_entry")
def part_2_line_1_personal_exemption_spouse(context):
    form_line = embedded("1. Your exemption..............................................................................1")
    column = embedded("Column B")
    header = embedded("Spouse")
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0009",
        "Each spouse must compute their own prorated personal\nexemptions based on the number of exemptions claimed in\nthe Exemption Section. Use the separate exemption amounts\nfor “you” and your “spouse” when completing Lines 1-11 of\nthe Prorated Exemption Worksheet in Part 2 of the Schedule\nof Income. Enter in the appropriate column on Form 760PY,\nLine 13. If claiming Filing Status 2, the combined exemption\namount for you and spouse should be entered on Form\n760PY, Line 13, Column A.",
    )
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single (Filing Status 1)",
            "married_filing_jointly": "Married Filing Jointly (Filing Status 2)",
            "married_filing_separately": "Married Filing Separately (Filing Status 3)",
            "married_filing_combined": "Married Filing Combined Return (Filing Status 4)",
        },
        description="Virginia Form 760PY filing status.",
    )
    if filing_status not in ("married_filing_jointly", "married_filing_combined"):
        return no_value(evidence=[column, header, source])
    exemptions = fact(
        context,
        "prorated_exemptions.personal_count.spouse",
        type="whole_number",
        label="Spouse's personal exemption (Part 2, Line 1, Column B)",
        description="Number of personal exemptions for your spouse on Part 2, Prorated Exemption Worksheet, Line 1, Column B.",
    )
    if exemptions is None:
        return no_value(evidence=[form_line, column, header, source])
    return value(exemptions, evidence=[form_line, column, header, source])


@field_rule(target="va.source_documents.2025_760py_schedule_of_income.page_2.field_4", type="whole_number", mode="user_entry")
def part_2_line_1_personal_exemption_taxpayer(context):
    form_line = embedded("1. Your exemption..............................................................................1")
    column = embedded("Column A")
    header = embedded("You")
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0009",
        "Use the separate exemption amounts\nfor “you” and your “spouse” when completing Lines 1-11 of\nthe Prorated Exemption Worksheet in Part 2 of the Schedule\nof Income.",
    )
    exemptions = fact(
        context,
        "prorated_exemptions.personal_count.taxpayer",
        type="whole_number",
        label="Your personal exemption (Part 2, Line 1, Column A)",
        description="Number of personal exemptions for you on Part 2, Prorated Exemption Worksheet, Line 1, Column A.",
    )
    if exemptions is None:
        return no_value(evidence=[form_line, column, header, source])
    return value(exemptions, evidence=[form_line, column, header, source])


@field_rule(target="va.source_documents.2025_760py_schedule_of_income.page_2.field_5", type="whole_number", mode="user_entry")
def part_2_line_2_dependents_exemption_spouse(context):
    form_line = embedded("2. Dependents...................................................................................2")
    column = embedded("Column B")
    header = embedded("Spouse")
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0009",
        "Each spouse must compute their own prorated personal\nexemptions based on the number of exemptions claimed in\nthe Exemption Section. Use the separate exemption amounts\nfor “you” and your “spouse” when completing Lines 1-11 of\nthe Prorated Exemption Worksheet in Part 2 of the Schedule\nof Income. Enter in the appropriate column on Form 760PY,\nLine 13. If claiming Filing Status 2, the combined exemption\namount for you and spouse should be entered on Form\n760PY, Line 13, Column A.",
    )
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single (Filing Status 1)",
            "married_filing_jointly": "Married Filing Jointly (Filing Status 2)",
            "married_filing_separately": "Married Filing Separately (Filing Status 3)",
            "married_filing_combined": "Married Filing Combined Return (Filing Status 4)",
        },
        description="Virginia Form 760PY filing status.",
    )
    if filing_status not in ("married_filing_jointly", "married_filing_combined"):
        return no_value(evidence=[column, header, source])
    dependents = fact(
        context,
        "prorated_exemptions.dependents_count.spouse",
        type="whole_number",
        label="Spouse's dependents exemptions (Part 2, Line 2, Column B)",
        description="Number of dependent exemptions for your spouse on Part 2, Prorated Exemption Worksheet, Line 2, Column B.",
    )
    if dependents is None:
        return no_value(evidence=[form_line, column, header, source])
    return value(dependents, evidence=[form_line, column, header, source])


@field_rule(target="va.source_documents.2025_760py_schedule_of_income.page_2.field_6", type="whole_number", mode="user_entry")
def part_2_line_2_dependents_exemption_taxpayer(context):
    form_line = embedded("2. Dependents...................................................................................2")
    column = embedded("Column A")
    header = embedded("You")
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0009",
        "Use the separate exemption amounts\nfor “you” and your “spouse” when completing Lines 1-11 of\nthe Prorated Exemption Worksheet in Part 2 of the Schedule\nof Income.",
    )
    dependents = fact(
        context,
        "prorated_exemptions.dependents_count.taxpayer",
        type="whole_number",
        label="Your dependents exemptions (Part 2, Line 2, Column A)",
        description="Number of dependent exemptions for you on Part 2, Prorated Exemption Worksheet, Line 2, Column A.",
    )
    if dependents is None:
        return no_value(evidence=[form_line, column, header, source])
    return value(dependents, evidence=[form_line, column, header, source])

@field_rule(
    target="va.source_documents.2025_760py_schedule_of_income.page_2.field_7",
    type="whole_number",
    mode="calculated",
    provides="spouse.prorated_exemptions.total_personal_and_dependents_count",
)
def part_2_line_3_total_personal_and_dependents_exemptions_spouse(context):
    form_line = embedded("3. Add Lines 1 and 2..........................................................................3")
    column = embedded("Column B")
    header = embedded("Spouse")
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0009",
        "Each spouse must compute their own prorated personal\nexemptions based on the number of exemptions claimed in\nthe Exemption Section. Use the separate exemption amounts\nfor “you” and your “spouse” when completing Lines 1-11 of\nthe Prorated Exemption Worksheet in Part 2 of the Schedule\nof Income. Enter in the appropriate column on Form 760PY,\nLine 13. If claiming Filing Status 2, the combined exemption\namount for you and spouse should be entered on Form\n760PY, Line 13, Column A.",
    )
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single (Filing Status 1)",
            "married_filing_jointly": "Married Filing Jointly (Filing Status 2)",
            "married_filing_separately": "Married Filing Separately (Filing Status 3)",
            "married_filing_combined": "Married Filing Combined Return (Filing Status 4)",
        },
        description="Virginia Form 760PY filing status.",
    )
    if filing_status not in ("married_filing_jointly", "married_filing_combined"):
        return no_value(evidence=[column, header, source])
    line_1 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_2.field_3",
        type="whole_number",
        blank="zero",
    )
    line_2 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_2.field_5",
        type="whole_number",
        blank="zero",
    )
    return value(
        line_1 + line_2,
        evidence=[form_line, column, header, source],
    )


@field_rule(
    target="va.source_documents.2025_760py_schedule_of_income.page_2.field_8",
    type="whole_number",
    mode="calculated",
    provides="prorated_exemptions.total_personal_and_dependents_count",
)
def part_2_line_3_total_personal_and_dependents_exemptions_taxpayer(context):
    form_line = embedded("3. Add Lines 1 and 2..........................................................................3")
    column = embedded("Column A")
    header = embedded("You")
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0009",
        "Use the separate exemption amounts\nfor “you” and your “spouse” when completing Lines 1-11 of\nthe Prorated Exemption Worksheet in Part 2 of the Schedule\nof Income.",
    )
    line_1 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_2.field_4",
        type="whole_number",
        blank="zero",
    )
    line_2 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_2.field_6",
        type="whole_number",
        blank="zero",
    )
    return value(
        line_1 + line_2,
        evidence=[form_line, column, header, source],
    )

@field_rule(
    target="va.source_documents.2025_760py_schedule_of_income.page_2.field_9",
    type="money",
    mode="calculated",
    provides="spouse.prorated_exemptions.personal_and_dependents_amount",
)
def part_2_line_4_personal_and_dependents_exemption_amount_spouse(context):
    form_line = embedded("4. Multiply Line 3 by $930..................................................................4")
    column = embedded("Column B")
    header = embedded("Spouse")
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0009",
        "Each spouse must compute their own prorated personal\nexemptions based on the number of exemptions claimed in\nthe Exemption Section. Use the separate exemption amounts\nfor “you” and your “spouse” when completing Lines 1-11 of\nthe Prorated Exemption Worksheet in Part 2 of the Schedule\nof Income. Enter in the appropriate column on Form 760PY,\nLine 13. If claiming Filing Status 2, the combined exemption\namount for you and spouse should be entered on Form\n760PY, Line 13, Column A.",
    )
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single (Filing Status 1)",
            "married_filing_jointly": "Married Filing Jointly (Filing Status 2)",
            "married_filing_separately": "Married Filing Separately (Filing Status 3)",
            "married_filing_combined": "Married Filing Combined Return (Filing Status 4)",
        },
        description="Virginia Form 760PY filing status.",
    )
    if filing_status not in ("married_filing_jointly", "married_filing_combined"):
        return no_value(evidence=[column, header, source])
    line_3 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_2.field_7",
        type="whole_number",
        blank="zero",
    )
    return value(
        line_3 * dollars(930),
        evidence=[form_line, column, header, source],
    )


@field_rule(
    target="va.source_documents.2025_760py_schedule_of_income.page_2.field_10",
    type="money",
    mode="calculated",
    provides="prorated_exemptions.personal_and_dependents_amount",
)
def part_2_line_4_personal_and_dependents_exemption_amount_taxpayer(context):
    form_line = embedded("4. Multiply Line 3 by $930..................................................................4")
    column = embedded("Column A")
    header = embedded("You")
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0009",
        "Use the separate exemption amounts\nfor “you” and your “spouse” when completing Lines 1-11 of\nthe Prorated Exemption Worksheet in Part 2 of the Schedule\nof Income.",
    )
    line_3 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_2.field_8",
        type="whole_number",
        blank="zero",
    )
    return value(
        line_3 * dollars(930),
        evidence=[form_line, column, header, source],
    )

@field_rule(target="va.source_documents.2025_760py_schedule_of_income.page_2.field_11", type="whole_number", mode="user_entry")
def part_2_line_5_age_65_or_over_exemption_spouse(context):
    form_line = embedded("5. 65 or over......................................................................................5")
    column = embedded("Column B")
    header = embedded("Spouse")
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0009",
        "Each spouse must compute their own prorated personal\nexemptions based on the number of exemptions claimed in\nthe Exemption Section. Use the separate exemption amounts\nfor “you” and your “spouse” when completing Lines 1-11 of\nthe Prorated Exemption Worksheet in Part 2 of the Schedule\nof Income. Enter in the appropriate column on Form 760PY,\nLine 13. If claiming Filing Status 2, the combined exemption\namount for you and spouse should be entered on Form\n760PY, Line 13, Column A.",
    )
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single (Filing Status 1)",
            "married_filing_jointly": "Married Filing Jointly (Filing Status 2)",
            "married_filing_separately": "Married Filing Separately (Filing Status 3)",
            "married_filing_combined": "Married Filing Combined Return (Filing Status 4)",
        },
        description="Virginia Form 760PY filing status.",
    )
    if filing_status not in ("married_filing_jointly", "married_filing_combined"):
        return no_value(evidence=[column, header, source])
    age_65_or_over = fact(
        context,
        "prorated_exemptions.age_65_or_over_count.spouse",
        type="whole_number",
        label="Spouse's 65 or over exemption (Part 2, Line 5, Column B)",
        description="Number of age 65 or over exemptions for your spouse on Part 2, Prorated Exemption Worksheet, Line 5, Column B.",
    )
    if age_65_or_over is None:
        return no_value(evidence=[form_line, column, header, source])
    return value(age_65_or_over, evidence=[form_line, column, header, source])


@field_rule(target="va.source_documents.2025_760py_schedule_of_income.page_2.field_12", type="whole_number", mode="user_entry")
def part_2_line_5_age_65_or_over_exemption_taxpayer(context):
    form_line = embedded("5. 65 or over......................................................................................5")
    column = embedded("Column A")
    header = embedded("You")
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0009",
        "Use the separate exemption amounts\nfor “you” and your “spouse” when completing Lines 1-11 of\nthe Prorated Exemption Worksheet in Part 2 of the Schedule\nof Income.",
    )
    age_65_or_over = fact(
        context,
        "prorated_exemptions.age_65_or_over_count.taxpayer",
        type="whole_number",
        label="Your 65 or over exemption (Part 2, Line 5, Column A)",
        description="Number of age 65 or over exemptions for you on Part 2, Prorated Exemption Worksheet, Line 5, Column A.",
    )
    if age_65_or_over is None:
        return no_value(evidence=[form_line, column, header, source])
    return value(age_65_or_over, evidence=[form_line, column, header, source])


@field_rule(target="va.source_documents.2025_760py_schedule_of_income.page_2.field_13", type="whole_number", mode="user_entry")
def part_2_line_6_blind_exemption_spouse(context):
    form_line = embedded("6. Blind...............................................................................................6")
    column = embedded("Column B")
    header = embedded("Spouse")
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0009",
        "Each spouse must compute their own prorated personal\nexemptions based on the number of exemptions claimed in\nthe Exemption Section. Use the separate exemption amounts\nfor “you” and your “spouse” when completing Lines 1-11 of\nthe Prorated Exemption Worksheet in Part 2 of the Schedule\nof Income. Enter in the appropriate column on Form 760PY,\nLine 13. If claiming Filing Status 2, the combined exemption\namount for you and spouse should be entered on Form\n760PY, Line 13, Column A.",
    )
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single (Filing Status 1)",
            "married_filing_jointly": "Married Filing Jointly (Filing Status 2)",
            "married_filing_separately": "Married Filing Separately (Filing Status 3)",
            "married_filing_combined": "Married Filing Combined Return (Filing Status 4)",
        },
        description="Virginia Form 760PY filing status.",
    )
    if filing_status not in ("married_filing_jointly", "married_filing_combined"):
        return no_value(evidence=[column, header, source])
    blind = fact(
        context,
        "prorated_exemptions.blind_count.spouse",
        type="whole_number",
        label="Spouse's blind exemption (Part 2, Line 6, Column B)",
        description="Number of blind exemptions for your spouse on Part 2, Prorated Exemption Worksheet, Line 6, Column B.",
    )
    if blind is None:
        return no_value(evidence=[form_line, column, header, source])
    return value(blind, evidence=[form_line, column, header, source])


@field_rule(target="va.source_documents.2025_760py_schedule_of_income.page_2.field_14", type="whole_number", mode="user_entry")
def part_2_line_6_blind_exemption_taxpayer(context):
    form_line = embedded("6. Blind...............................................................................................6")
    column = embedded("Column A")
    header = embedded("You")
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0009",
        "Use the separate exemption amounts\nfor “you” and your “spouse” when completing Lines 1-11 of\nthe Prorated Exemption Worksheet in Part 2 of the Schedule\nof Income.",
    )
    blind = fact(
        context,
        "prorated_exemptions.blind_count.taxpayer",
        type="whole_number",
        label="Your blind exemption (Part 2, Line 6, Column A)",
        description="Number of blind exemptions for you on Part 2, Prorated Exemption Worksheet, Line 6, Column A.",
    )
    if blind is None:
        return no_value(evidence=[form_line, column, header, source])
    return value(blind, evidence=[form_line, column, header, source])

@field_rule(
    target="va.source_documents.2025_760py_schedule_of_income.page_2.field_15",
    type="whole_number",
    mode="calculated",
    provides="spouse.prorated_exemptions.total_age_65_and_blind_count",
)
def part_2_line_7_total_age_65_and_blind_exemptions_spouse(context):
    form_line = embedded("7. Add Lines 5 and 6..........................................................................7")
    column = embedded("Column B")
    header = embedded("Spouse")
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0009",
        "Each spouse must compute their own prorated personal\nexemptions based on the number of exemptions claimed in\nthe Exemption Section. Use the separate exemption amounts\nfor “you” and your “spouse” when completing Lines 1-11 of\nthe Prorated Exemption Worksheet in Part 2 of the Schedule\nof Income. Enter in the appropriate column on Form 760PY,\nLine 13. If claiming Filing Status 2, the combined exemption\namount for you and spouse should be entered on Form\n760PY, Line 13, Column A.",
    )
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single (Filing Status 1)",
            "married_filing_jointly": "Married Filing Jointly (Filing Status 2)",
            "married_filing_separately": "Married Filing Separately (Filing Status 3)",
            "married_filing_combined": "Married Filing Combined Return (Filing Status 4)",
        },
        description="Virginia Form 760PY filing status.",
    )
    if filing_status not in ("married_filing_jointly", "married_filing_combined"):
        return no_value(evidence=[column, header, source])
    line_5 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_2.field_11",
        type="whole_number",
        blank="zero",
    )
    line_6 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_2.field_13",
        type="whole_number",
        blank="zero",
    )
    return value(
        line_5 + line_6,
        evidence=[form_line, column, header, source],
    )


@field_rule(
    target="va.source_documents.2025_760py_schedule_of_income.page_2.field_16",
    type="whole_number",
    mode="calculated",
    provides="prorated_exemptions.total_age_65_and_blind_count",
)
def part_2_line_7_total_age_65_and_blind_exemptions_taxpayer(context):
    form_line = embedded("7. Add Lines 5 and 6..........................................................................7")
    column = embedded("Column A")
    header = embedded("You")
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0009",
        "Use the separate exemption amounts\nfor “you” and your “spouse” when completing Lines 1-11 of\nthe Prorated Exemption Worksheet in Part 2 of the Schedule\nof Income.",
    )
    line_5 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_2.field_12",
        type="whole_number",
        blank="zero",
    )
    line_6 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_2.field_14",
        type="whole_number",
        blank="zero",
    )
    return value(
        line_5 + line_6,
        evidence=[form_line, column, header, source],
    )

@field_rule(
    target="va.source_documents.2025_760py_schedule_of_income.page_2.field_17",
    type="money",
    mode="calculated",
    provides="spouse.prorated_exemptions.age_65_and_blind_amount",
)
def part_2_line_8_age_65_and_blind_exemption_amount_spouse(context):
    form_line = embedded("8. Multiply Line 7 by $800..................................................................8")
    column = embedded("Column B")
    header = embedded("Spouse")
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0009",
        "Each spouse must compute their own prorated personal\nexemptions based on the number of exemptions claimed in\nthe Exemption Section. Use the separate exemption amounts\nfor “you” and your “spouse” when completing Lines 1-11 of\nthe Prorated Exemption Worksheet in Part 2 of the Schedule\nof Income. Enter in the appropriate column on Form 760PY,\nLine 13. If claiming Filing Status 2, the combined exemption\namount for you and spouse should be entered on Form\n760PY, Line 13, Column A.",
    )
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single (Filing Status 1)",
            "married_filing_jointly": "Married Filing Jointly (Filing Status 2)",
            "married_filing_separately": "Married Filing Separately (Filing Status 3)",
            "married_filing_combined": "Married Filing Combined Return (Filing Status 4)",
        },
        description="Virginia Form 760PY filing status.",
    )
    if filing_status not in ("married_filing_jointly", "married_filing_combined"):
        return no_value(evidence=[column, header, source])
    line_7 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_2.field_15",
        type="whole_number",
        blank="zero",
    )
    return value(
        line_7 * dollars(800),
        evidence=[form_line, column, header, source],
    )


@field_rule(
    target="va.source_documents.2025_760py_schedule_of_income.page_2.field_18",
    type="money",
    mode="calculated",
    provides="prorated_exemptions.age_65_and_blind_amount",
)
def part_2_line_8_age_65_and_blind_exemption_amount_taxpayer(context):
    form_line = embedded("8. Multiply Line 7 by $800..................................................................8")
    column = embedded("Column A")
    header = embedded("You")
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0009",
        "Use the separate exemption amounts\nfor “you” and your “spouse” when completing Lines 1-11 of\nthe Prorated Exemption Worksheet in Part 2 of the Schedule\nof Income.",
    )
    line_7 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_2.field_16",
        type="whole_number",
        blank="zero",
    )
    return value(
        line_7 * dollars(800),
        evidence=[form_line, column, header, source],
    )

@field_rule(
    target="va.source_documents.2025_760py_schedule_of_income.page_2.field_19",
    type="money",
    mode="calculated",
    provides="spouse.prorated_exemptions.total_unprorated_exemption_amount",
)
def part_2_line_9_total_unprorated_exemption_amount_spouse(context):
    form_line = embedded("9. Add Lines 4 and 8..........................................................................9")
    column = embedded("Column B")
    header = embedded("Spouse")
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0009",
        "Each spouse must compute their own prorated personal\nexemptions based on the number of exemptions claimed in\nthe Exemption Section. Use the separate exemption amounts\nfor “you” and your “spouse” when completing Lines 1-11 of\nthe Prorated Exemption Worksheet in Part 2 of the Schedule\nof Income. Enter in the appropriate column on Form 760PY,\nLine 13. If claiming Filing Status 2, the combined exemption\namount for you and spouse should be entered on Form\n760PY, Line 13, Column A.",
    )
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single (Filing Status 1)",
            "married_filing_jointly": "Married Filing Jointly (Filing Status 2)",
            "married_filing_separately": "Married Filing Separately (Filing Status 3)",
            "married_filing_combined": "Married Filing Combined Return (Filing Status 4)",
        },
        description="Virginia Form 760PY filing status.",
    )
    if filing_status not in ("married_filing_jointly", "married_filing_combined"):
        return no_value(evidence=[column, header, source])
    line_4 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_2.field_9",
        type="money",
    )
    line_8 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_2.field_17",
        type="money",
    )
    if line_4 is None and line_8 is None:
        return no_value(evidence=[form_line, column, header, source])
    personal_amount = line_4 if line_4 is not None else dollars(0)
    age_blind_amount = line_8 if line_8 is not None else dollars(0)
    return value(
        personal_amount + age_blind_amount,
        evidence=[form_line, column, header, source],
    )


@field_rule(
    target="va.source_documents.2025_760py_schedule_of_income.page_2.field_20",
    type="money",
    mode="calculated",
    provides="prorated_exemptions.total_unprorated_exemption_amount",
)
def part_2_line_9_total_unprorated_exemption_amount_taxpayer(context):
    form_line = embedded("9. Add Lines 4 and 8..........................................................................9")
    column = embedded("Column A")
    header = embedded("You")
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0009",
        "Use the separate exemption amounts\nfor “you” and your “spouse” when completing Lines 1-11 of\nthe Prorated Exemption Worksheet in Part 2 of the Schedule\nof Income.",
    )
    line_4 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_2.field_10",
        type="money",
    )
    line_8 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_2.field_18",
        type="money",
    )
    if line_4 is None and line_8 is None:
        return no_value(evidence=[form_line, column, header, source])
    personal_amount = line_4 if line_4 is not None else dollars(0)
    age_blind_amount = line_8 if line_8 is not None else dollars(0)
    return value(
        personal_amount + age_blind_amount,
        evidence=[form_line, column, header, source],
    )

@field_rule(
    target="va.source_documents.2025_760py_schedule_of_income.page_2.field_21",
    type="rate",
    mode="calculated",
    provides="spouse.prorated_exemptions.ratio",
)
def part_2_line_10_personal_exemption_ratio_spouse(context):
    form_line_1 = embedded("10. Enter the ratio amount from the Personal Exemption Ratio")
    form_line_2 = embedded("Schedule in the Form 760PY Instructions................................... 10")
    column = embedded("Column B")
    header = embedded("Spouse")
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0009",
        "The prorated exemptions worksheet is used to reduce your\npersonal and dependent exemptions to an amount which is\nproportional to the number of days you resided in Virginia\nduring the taxable year.",
    )
    spouse_note = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0009",
        "Each spouse must compute their own prorated personal\nexemptions based on the number of exemptions claimed in\nthe Exemption Section. Use the separate exemption amounts\nfor “you” and your “spouse” when completing Lines 1-11 of\nthe Prorated Exemption Worksheet in Part 2 of the Schedule\nof Income. Enter in the appropriate column on Form 760PY,\nLine 13. If claiming Filing Status 2, the combined exemption\namount for you and spouse should be entered on Form\n760PY, Line 13, Column A.",
    )
    exception_note = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0009",
        "If 100% of your federal adjusted gross income was earned\nwhile you were a Virginia resident, you do not have to prorate\nyour personal exemptions. If you are married, each spouse’s\npersonal exemption is prorated separately based on that\nspouse’s period of residence in Virginia. However, if 100% of\neither spouse’s income is from Virginia sources, that spouse’s\npersonal exemption does not have to be prorated.",
    )
    multiple_periods_note = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0009",
        "If you moved into and out of Virginia during the year (or vice\nversa), base the proration on the total number of days that\nyou were a Virginia resident.",
    )
    ratio_example = embedded("X .504 (Ratio Schedule factor for July 1 move to Virginia)")
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single (Filing Status 1)",
            "married_filing_jointly": "Married Filing Jointly (Filing Status 2)",
            "married_filing_separately": "Married Filing Separately (Filing Status 3)",
            "married_filing_combined": "Married Filing Combined Return (Filing Status 4)",
        },
        description="Virginia Form 760PY filing status.",
    )
    if filing_status not in ("married_filing_jointly", "married_filing_combined"):
        return no_value(evidence=[column, header, spouse_note])
    line_9 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_2.field_19",
        type="money",
    )
    if line_9 is None or line_9 == dollars(0):
        return no_value(evidence=[form_line_1, form_line_2, column, header, spouse_note])
    if filing_status == "married_filing_combined":
        col_b1 = field(
            context,
            "va.source_documents.2025_760py_schedule_of_income.page_1.field_48",
            type="money",
            blank="zero",
        )
        col_b3 = field(
            context,
            "va.source_documents.2025_760py_schedule_of_income.page_1.field_50",
            type="money",
            blank="zero",
        )
        if col_b3 == dollars(0) and col_b1 != dollars(0):
            return value(
                1.0,
                evidence=[form_line_1, form_line_2, column, header, spouse_note, exception_note],
            )
        if col_b3 != dollars(0):
            spouse_all_va = fact(
                context,
                "prorated_exemptions.all_income_virginia.spouse",
                type="boolean",
                label="Was 100% of your spouse's income earned while a Virginia resident or from Virginia sources?",
                description="Indicates whether 100% of your spouse's federal adjusted gross income was earned while a Virginia resident or from Virginia sources.",
            )
            if spouse_all_va is True:
                return value(
                    1.0,
                    evidence=[form_line_1, form_line_2, column, header, spouse_note, exception_note],
                )
    else:
        col_a1 = field(
            context,
            "va.source_documents.2025_760py_schedule_of_income.page_1.field_21",
            type="money",
            blank="zero",
        )
        col_a3 = field(
            context,
            "va.source_documents.2025_760py_schedule_of_income.page_1.field_23",
            type="money",
            blank="zero",
        )
        if col_a3 == dollars(0) and col_a1 != dollars(0):
            return value(
                1.0,
                evidence=[form_line_1, form_line_2, column, header, spouse_note, exception_note],
            )
        if col_a3 != dollars(0):
            spouse_all_va = fact(
                context,
                "prorated_exemptions.all_income_virginia.spouse",
                type="boolean",
                label="Was 100% of your spouse's income earned while a Virginia resident or from Virginia sources?",
                description="Indicates whether 100% of your spouse's federal adjusted gross income was earned while a Virginia resident or from Virginia sources.",
            )
            if spouse_all_va is True:
                return value(
                    1.0,
                    evidence=[form_line_1, form_line_2, column, header, spouse_note, exception_note],
                )
    year_start = date("2025-01-01")
    year_end = date("2025-12-31")
    one_day = date("2025-01-02") - date("2025-01-01")
    year_days = (year_end - year_start) // one_day + 1
    start_date = fact(
        context,
        "spouse_va_residence_start_date",
        type="date",
        label="Spouse's Virginia residence start date",
        description="Date your spouse's period of Virginia residence began in 2025 (from Form 760PY).",
    )
    end_date = fact(
        context,
        "spouse_va_residence_end_date",
        type="date",
        label="Spouse's Virginia residence end date",
        description="Date your spouse's period of Virginia residence ended in 2025 (from Form 760PY).",
    )
    if start_date is not None and end_date is not None:
        multiple_periods = fact(
            context,
            "prorated_exemptions.multiple_va_residence_periods.spouse",
            type="boolean",
            label="Did your spouse have multiple separate periods of Virginia residence in 2025?",
            description="Indicates whether your spouse moved into and out of Virginia (or vice versa) across multiple separate residency periods in 2025.",
        )
        if multiple_periods is not True:
            clamped_start = max(start_date, year_start)
            clamped_end = min(end_date, year_end)
            if clamped_end < clamped_start:
                clamped_days = 0
            else:
                clamped_days = (clamped_end - clamped_start) // one_day + 1
            return value(
                round_rate(clamped_days / year_days, 3),
                evidence=[form_line_1, form_line_2, column, header, source, spouse_note, ratio_example],
            )
    resident_days = fact(
        context,
        "prorated_exemptions.va_resident_days.spouse",
        type="whole_number",
        label="Total days your spouse was a Virginia resident in 2025",
        description="Total number of days during 2025 that your spouse resided in Virginia across all residency periods.",
    )
    if resident_days is None:
        return no_value(
            evidence=[form_line_1, form_line_2, column, header, source, spouse_note, multiple_periods_note]
        )
    clamped_days = min(max(resident_days, 0), year_days)
    return value(
        round_rate(clamped_days / year_days, 3),
        evidence=[
            form_line_1,
            form_line_2,
            column,
            header,
            source,
            spouse_note,
            multiple_periods_note,
            ratio_example,
        ],
    )


@field_rule(
    target="va.source_documents.2025_760py_schedule_of_income.page_2.field_22",
    type="rate",
    mode="calculated",
    provides="prorated_exemptions.ratio",
)
def part_2_line_10_personal_exemption_ratio_taxpayer(context):
    form_line_1 = embedded("10. Enter the ratio amount from the Personal Exemption Ratio")
    form_line_2 = embedded("Schedule in the Form 760PY Instructions................................... 10")
    column = embedded("Column A")
    header = embedded("You")
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0009",
        "The prorated exemptions worksheet is used to reduce your\npersonal and dependent exemptions to an amount which is\nproportional to the number of days you resided in Virginia\nduring the taxable year.",
    )
    exception_note = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0009",
        "If 100% of your federal adjusted gross income was earned\nwhile you were a Virginia resident, you do not have to prorate\nyour personal exemptions. If you are married, each spouse’s\npersonal exemption is prorated separately based on that\nspouse’s period of residence in Virginia. However, if 100% of\neither spouse’s income is from Virginia sources, that spouse’s\npersonal exemption does not have to be prorated.",
    )
    multiple_periods_note = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0009",
        "If you moved into and out of Virginia during the year (or vice\nversa), base the proration on the total number of days that\nyou were a Virginia resident.",
    )
    ratio_example = embedded("X .504 (Ratio Schedule factor for July 1 move to Virginia)")
    line_9 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_2.field_20",
        type="money",
    )
    if line_9 is None or line_9 == dollars(0):
        return no_value(evidence=[form_line_1, form_line_2, column, header, source])
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single (Filing Status 1)",
            "married_filing_jointly": "Married Filing Jointly (Filing Status 2)",
            "married_filing_separately": "Married Filing Separately (Filing Status 3)",
            "married_filing_combined": "Married Filing Combined Return (Filing Status 4)",
        },
        description="Virginia Form 760PY filing status.",
    )
    col_a1 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_21",
        type="money",
        blank="zero",
    )
    col_a3 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_1.field_23",
        type="money",
        blank="zero",
    )
    if col_a3 == dollars(0) and col_a1 != dollars(0):
        return value(
            1.0,
            evidence=[form_line_1, form_line_2, column, header, source, exception_note],
        )
    if col_a3 != dollars(0) and filing_status in (
        "married_filing_jointly",
        "married_filing_separately",
        "married_filing_combined",
    ):
        taxpayer_all_va = fact(
            context,
            "prorated_exemptions.all_income_virginia.taxpayer",
            type="boolean",
            label="Was 100% of your own income earned while a Virginia resident or from Virginia sources?",
            description="Indicates whether 100% of your own federal adjusted gross income was earned while you were a Virginia resident or from Virginia sources.",
        )
        if taxpayer_all_va is True:
            return value(
                1.0,
                evidence=[form_line_1, form_line_2, column, header, source, exception_note],
            )
    year_start = date("2025-01-01")
    year_end = date("2025-12-31")
    one_day = date("2025-01-02") - date("2025-01-01")
    year_days = (year_end - year_start) // one_day + 1
    start_date = fact(
        context,
        "primary_taxpayer_va_residence_start_date",
        type="date",
        label="Your Virginia residence start date",
        description="Date your period of Virginia residence began in 2025 (from Form 760PY).",
    )
    end_date = fact(
        context,
        "primary_taxpayer_va_residence_end_date",
        type="date",
        label="Your Virginia residence end date",
        description="Date your period of Virginia residence ended in 2025 (from Form 760PY).",
    )
    if start_date is not None and end_date is not None:
        multiple_periods = fact(
            context,
            "prorated_exemptions.multiple_va_residence_periods.taxpayer",
            type="boolean",
            label="Did you have multiple separate periods of Virginia residence in 2025?",
            description="Indicates whether you moved into and out of Virginia (or vice versa) across multiple separate residency periods in 2025.",
        )
        if multiple_periods is not True:
            clamped_start = max(start_date, year_start)
            clamped_end = min(end_date, year_end)
            if clamped_end < clamped_start:
                clamped_days = 0
            else:
                clamped_days = (clamped_end - clamped_start) // one_day + 1
            return value(
                round_rate(clamped_days / year_days, 3),
                evidence=[form_line_1, form_line_2, column, header, source, ratio_example],
            )
    resident_days = fact(
        context,
        "prorated_exemptions.va_resident_days.taxpayer",
        type="whole_number",
        label="Total days you were a Virginia resident in 2025",
        description="Total number of days during 2025 that you resided in Virginia across all residency periods.",
    )
    if resident_days is None:
        return no_value(
            evidence=[form_line_1, form_line_2, column, header, source, multiple_periods_note]
        )
    clamped_days = min(max(resident_days, 0), year_days)
    return value(
        round_rate(clamped_days / year_days, 3),
        evidence=[
            form_line_1,
            form_line_2,
            column,
            header,
            source,
            multiple_periods_note,
            ratio_example,
        ],
    )

@field_rule(
    target="va.source_documents.2025_760py_schedule_of_income.page_2.field_23",
    type="money",
    mode="calculated",
    provides="spouse.prorated_exemptions.prorated_exemption_amount",
)
def prorated_exemptions_prorated_exemption_amount_spouse(context):
    line_9 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_2.field_19",
        type="money",
    )
    line_10 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_2.field_21",
        type="rate",
    )
    if line_9 is None or line_10 is None:
        return no_value(
            evidence=[
                embedded("11. Multiply Line 9 by Line 10 and enter the result in the appropriate"),
                embedded("column on Form 760PY, Line 13.................................................. 11"),
            ]
        )
    return value(
        round_dollars(line_9 * line_10),
        evidence=[
            embedded("11. Multiply Line 9 by Line 10 and enter the result in the appropriate"),
            embedded("column on Form 760PY, Line 13.................................................. 11"),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0009",
                "(Be sure to round to $469.00)",
            ),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0009",
                "Enter in the appropriate column on Form 760PY,\nLine 13. If claiming Filing Status 2, the combined exemption\namount for you and spouse should be entered on Form\n760PY, Line 13, Column A.",
            ),
        ],
    )

@field_rule(
    target="va.source_documents.2025_760py_schedule_of_income.page_2.field_24",
    type="money",
    mode="calculated",
    provides="prorated_exemptions.prorated_exemption_amount",
)
def prorated_exemptions_prorated_exemption_amount_taxpayer(context):
    line_9 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_2.field_20",
        type="money",
    )
    line_10 = field(
        context,
        "va.source_documents.2025_760py_schedule_of_income.page_2.field_22",
        type="rate",
    )
    if line_9 is None or line_10 is None:
        return no_value(
            evidence=[
                embedded("11. Multiply Line 9 by Line 10 and enter the result in the appropriate"),
                embedded("column on Form 760PY, Line 13.................................................. 11"),
            ]
        )
    return value(
        round_dollars(line_9 * line_10),
        evidence=[
            embedded("11. Multiply Line 9 by Line 10 and enter the result in the appropriate"),
            embedded("column on Form 760PY, Line 13.................................................. 11"),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0009",
                "(Be sure to round to $469.00)",
            ),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0009",
                "Enter in the appropriate column on Form 760PY,\nLine 13. If claiming Filing Status 2, the combined exemption\namount for you and spouse should be entered on Form\n760PY, Line 13, Column A.",
            ),
        ],
    )

@field_rule(
    target="va.source_documents.2025_760py_schedule_of_income.page_2.field_25",
    type="text",
    mode="user_entry",
)
def part_3_line_1a_prior_state_of_residence_taxpayer(context):
    form_line = embedded(
        "1a. If YOU moved into Virginia in 2025, prior state of residence"
    )
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0010",
        "If you moved into Virginia during the year, enter your prior\nstate or foreign country of residence.",
    )
    prior_state = fact(
        context,
        "moving_info.prior_state_of_residence.taxpayer",
        type="text",
        label="Your prior state or foreign country of residence (if moved into Virginia in 2025)",
        description="If you moved into Virginia in 2025, enter your prior state or foreign country of residence.",
    )
    if prior_state is None:
        return no_value(evidence=[form_line, source])
    return value(prior_state, evidence=[form_line, source])


@field_rule(
    target="va.source_documents.2025_760py_schedule_of_income.page_2.field_26",
    type="text",
    mode="user_entry",
)
def part_3_line_1b_state_moved_to_taxpayer(context):
    form_line = embedded("1b. If YOU moved out of Virginia in 2025, state moved to")
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0010",
        "If you moved out of Virginia during the year, enter the state\nor foreign country to which you moved.",
    )
    state_moved_to = fact(
        context,
        "moving_info.state_moved_to.taxpayer",
        type="text",
        label="State or foreign country you moved to (if moved out of Virginia in 2025)",
        description="If you moved out of Virginia in 2025, enter the state or foreign country to which you moved.",
    )
    if state_moved_to is None:
        return no_value(evidence=[form_line, source])
    return value(state_moved_to, evidence=[form_line, source])


@field_rule(
    target="va.source_documents.2025_760py_schedule_of_income.page_2.field_27",
    type="text",
    mode="user_entry",
)
def part_3_line_2a_prior_state_of_residence_spouse(context):
    form_line = embedded(
        "2a. If SPOUSE moved into Virginia in 2025, prior state of residence"
    )
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0010",
        "If you moved into Virginia during the year, enter your prior\nstate or foreign country of residence. If you are filing a\njoint return, also enter the prior state or foreign country of\nresidence for your spouse.",
    )
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single (Filing Status 1)",
            "married_filing_jointly": "Married Filing Jointly (Filing Status 2)",
            "married_filing_separately": "Married Filing Separately (Filing Status 3)",
            "married_filing_combined": "Married Filing Combined Return (Filing Status 4)",
        },
        description="Virginia Form 760PY filing status.",
    )
    if filing_status not in ("married_filing_jointly", "married_filing_combined"):
        return no_value(evidence=[form_line, source])
    prior_state = fact(
        context,
        "moving_info.prior_state_of_residence.spouse",
        type="text",
        label="Spouse's prior state or foreign country of residence (if moved into Virginia in 2025)",
        description="If your spouse moved into Virginia in 2025, enter your spouse's prior state or foreign country of residence.",
    )
    if prior_state is None:
        return no_value(evidence=[form_line, source])
    return value(prior_state, evidence=[form_line, source])


@field_rule(
    target="va.source_documents.2025_760py_schedule_of_income.page_2.field_28",
    type="text",
    mode="user_entry",
)
def part_3_line_2b_state_moved_to_spouse(context):
    form_line = embedded("2b. If SPOUSE moved out of Virginia in 2025, state moved to")
    source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0010",
        "If you moved out of Virginia during the year, enter the state\nor foreign country to which you moved. If you are filing a joint\nreturn, also enter the state or foreign country to which your\nspouse moved.",
    )
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single (Filing Status 1)",
            "married_filing_jointly": "Married Filing Jointly (Filing Status 2)",
            "married_filing_separately": "Married Filing Separately (Filing Status 3)",
            "married_filing_combined": "Married Filing Combined Return (Filing Status 4)",
        },
        description="Virginia Form 760PY filing status.",
    )
    if filing_status not in ("married_filing_jointly", "married_filing_combined"):
        return no_value(evidence=[form_line, source])
    state_moved_to = fact(
        context,
        "moving_info.state_moved_to.spouse",
        type="text",
        label="State or foreign country spouse moved to (if moved out of Virginia in 2025)",
        description="If your spouse moved out of Virginia in 2025, enter the state or foreign country to which your spouse moved.",
    )
    if state_moved_to is None:
        return no_value(evidence=[form_line, source])
    return value(state_moved_to, evidence=[form_line, source])
