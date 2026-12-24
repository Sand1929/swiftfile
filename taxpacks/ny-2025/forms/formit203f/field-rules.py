@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_1.field_1",
    type="text",
    mode="copied",
)
def name_as_shown_on_it203(context):
    name = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name as shown on Form IT-203",
    )
    cite = embedded("Name as shown on Form IT-203")
    if name is None:
        return no_value(evidence=[cite])
    return value(name, evidence=[cite])


@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_1.field_2",
    type="text",
    mode="copied",
)
def taxpayer_social_security_number(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your Social Security number",
    )
    cite = embedded("Your social security number")
    if ssn is None:
        return no_value(evidence=[cite])
    return value(ssn, evidence=[cite])


@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_1.field_3",
    type="text",
    mode="user_entry",
)
def it203f_tax_year(context):
    tax_yr = fact(
        context,
        "tax_year.occurrence_1",
        type="text",
        label="Tax year",
    )
    cite = embedded("Tax year")
    if tax_yr is None:
        return no_value(evidence=[cite])
    return value(tax_yr, evidence=[cite])


@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_1.field_4",
    type="date",
    mode="user_entry",
)
def allocation_1_period_start_date(context):
    start_date = fact(
        context,
        "allocation_period_start_date.allocation_1",
        type="date",
        label="Period this allocation covers (beginning date)",
    )
    cite = embedded("Period this allocation covers (mmddyyyy)")
    if start_date is None:
        return no_value(evidence=[cite])
    return value(start_date, evidence=[cite])


@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_1.field_5",
    type="date",
    mode="user_entry",
)
def allocation_1_period_end_date(context):
    end_date = fact(
        context,
        "allocation_period_end_date.allocation_1",
        type="date",
        label="Period this allocation covers (ending date)",
    )
    cite = embedded("to")
    if end_date is None:
        return no_value(evidence=[cite])
    return value(end_date, evidence=[cite])

@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_1.field_6",
    type="text",
    mode="user_entry",
)
def allocation_1_income_type(context):
    inc_type = fact(
        context,
        "income_type_allocated.allocation_1",
        type="text",
        label="Type of income you are allocating",
    )
    cite = embedded("Type of income you are allocating")
    if inc_type is None:
        return no_value(evidence=[cite])
    return value(inc_type, evidence=[cite])


@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_1.field_7",
    type="text",
    mode="user_entry",
)
def allocation_1_row_1_tax_year(context):
    yr = fact(
        context,
        "tax_year.allocation_1_row_1",
        type="text",
        label="Tax year",
    )
    cite = embedded("Tax year")
    if yr is None:
        return no_value(evidence=[cite])
    return value(yr, evidence=[cite])


@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_1.field_8",
    type="money",
    mode="user_entry",
)
def allocation_1_row_1_total_compensation(context):
    comp = fact(
        context,
        "total_compensation_amount.allocation_1_row_1",
        type="money",
        label="A – Total compensation",
    )
    cite = embedded("A – Total compensation")
    if comp is None:
        return no_value(evidence=[cite])
    return value(comp, evidence=[cite])


@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_1.field_9",
    type="money",
    mode="user_entry",
)
def allocation_1_row_1_new_york_amount(context):
    ny_amount = fact(
        context,
        "new_york_compensation_amount.allocation_1_row_1",
        type="money",
        label="B – New York amounts",
    )
    cite = embedded("B – New York amounts")
    if ny_amount is None:
        return no_value(evidence=[cite])
    return value(ny_amount, evidence=[cite])


@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_1.field_10",
    type="text",
    mode="user_entry",
)
def allocation_1_row_2_tax_year(context):
    yr = fact(
        context,
        "tax_year.allocation_1_row_2",
        type="text",
        label="Tax year",
    )
    cite = embedded("Tax year")
    if yr is None:
        return no_value(evidence=[cite])
    return value(yr, evidence=[cite])

@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_1.field_11",
    type="money",
    mode="user_entry",
)
def allocation_1_row_2_total_compensation(context):
    comp = fact(
        context,
        "total_compensation_amount.allocation_1_row_2",
        type="money",
        label="A – Total compensation",
    )
    cite = embedded("A – Total compensation")
    if comp is None:
        return no_value(evidence=[cite])
    return value(comp, evidence=[cite])


@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_1.field_12",
    type="money",
    mode="user_entry",
)
def allocation_1_row_2_new_york_amount(context):
    ny_amount = fact(
        context,
        "new_york_compensation_amount.allocation_1_row_2",
        type="money",
        label="B – New York amounts",
    )
    cite = embedded("B – New York amounts")
    if ny_amount is None:
        return no_value(evidence=[cite])
    return value(ny_amount, evidence=[cite])


@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_1.field_13",
    type="text",
    mode="user_entry",
)
def allocation_1_row_3_tax_year(context):
    yr = fact(
        context,
        "tax_year.allocation_1_row_3",
        type="text",
        label="Tax year",
    )
    cite = embedded("Tax year")
    if yr is None:
        return no_value(evidence=[cite])
    return value(yr, evidence=[cite])


@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_1.field_14",
    type="money",
    mode="user_entry",
)
def allocation_1_row_3_total_compensation(context):
    comp = fact(
        context,
        "total_compensation_amount.allocation_1_row_3",
        type="money",
        label="A – Total compensation",
    )
    cite = embedded("A – Total compensation")
    if comp is None:
        return no_value(evidence=[cite])
    return value(comp, evidence=[cite])


@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_1.field_15",
    type="money",
    mode="user_entry",
)
def allocation_1_row_3_new_york_amount(context):
    ny_amount = fact(
        context,
        "new_york_compensation_amount.allocation_1_row_3",
        type="money",
        label="B – New York amounts",
    )
    cite = embedded("B – New York amounts")
    if ny_amount is None:
        return no_value(evidence=[cite])
    return value(ny_amount, evidence=[cite])

@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_1.field_16",
    type="text",
    mode="user_entry",
)
def allocation_1_row_4_tax_year(context):
    yr = fact(
        context,
        "tax_year.allocation_1_row_4",
        type="text",
        label="Tax year",
    )
    cite = embedded("Tax year")
    if yr is None:
        return no_value(evidence=[cite])
    return value(yr, evidence=[cite])


@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_1.field_17",
    type="money",
    mode="user_entry",
)
def allocation_1_row_4_total_compensation(context):
    comp = fact(
        context,
        "total_compensation_amount.allocation_1_row_4",
        type="money",
        label="A – Total compensation",
    )
    cite = embedded("A – Total compensation")
    if comp is None:
        return no_value(evidence=[cite])
    return value(comp, evidence=[cite])


@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_1.field_18",
    type="money",
    mode="user_entry",
)
def allocation_1_row_4_new_york_amount(context):
    ny_amount = fact(
        context,
        "new_york_compensation_amount.allocation_1_row_4",
        type="money",
        label="B – New York amounts",
    )
    cite = embedded("B – New York amounts")
    if ny_amount is None:
        return no_value(evidence=[cite])
    return value(ny_amount, evidence=[cite])

@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_1.field_19",
    type="money",
    mode="calculated",
    provides="total_compensation_total_allocation_1",
)
def allocation_1_total_compensation(context):
    r1 = field(
        context,
        "ny.source_documents.it203f_2025_fill_in.page_1.field_8",
        type="money",
    )
    cite = instruction(
        "ny.source_documents.it203fi_2025.section_0003",
        "Line 1a: Enter the totals for column A and column B.",
    )
    if r1 is None:
        return no_value(evidence=[cite])
    r2 = field(
        context,
        "ny.source_documents.it203f_2025_fill_in.page_1.field_11",
        type="money",
        blank="zero",
    )
    r3 = field(
        context,
        "ny.source_documents.it203f_2025_fill_in.page_1.field_14",
        type="money",
        blank="zero",
    )
    r4 = field(
        context,
        "ny.source_documents.it203f_2025_fill_in.page_1.field_17",
        type="money",
        blank="zero",
    )
    return value(r1 + r2 + r3 + r4, evidence=[cite])


@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_1.field_20",
    type="money",
    mode="calculated",
    provides="new_york_compensation_total_allocation_1",
)
def allocation_1_new_york_compensation(context):
    col_a = field(
        context,
        "ny.source_documents.it203f_2025_fill_in.page_1.field_19",
        type="money",
    )
    cite = instruction(
        "ny.source_documents.it203fi_2025.section_0003",
        "Line 1a: Enter the totals for column A and column B.",
    )
    if col_a is None:
        return no_value(evidence=[cite])
    r1 = field(
        context,
        "ny.source_documents.it203f_2025_fill_in.page_1.field_9",
        type="money",
        blank="zero",
    )
    r2 = field(
        context,
        "ny.source_documents.it203f_2025_fill_in.page_1.field_12",
        type="money",
        blank="zero",
    )
    r3 = field(
        context,
        "ny.source_documents.it203f_2025_fill_in.page_1.field_15",
        type="money",
        blank="zero",
    )
    r4 = field(
        context,
        "ny.source_documents.it203f_2025_fill_in.page_1.field_18",
        type="money",
        blank="zero",
    )
    return value(r1 + r2 + r3 + r4, evidence=[cite])


@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_1.field_21",
    type="rate",
    mode="calculated",
    provides="allocation_percentage_allocation_1",
)
def allocation_1_percentage(context):
    col_a = field(
        context,
        "ny.source_documents.it203f_2025_fill_in.page_1.field_19",
        type="money",
    )
    col_b = field(
        context,
        "ny.source_documents.it203f_2025_fill_in.page_1.field_20",
        type="money",
    )
    cite = embedded(
        "1b Divide line 1a, column B, by line 1a, column A (carry to four decimals)"
    )
    if col_a is None or col_b is None:
        return no_value(evidence=[cite])
    if col_a <= 0:
        return no_value(evidence=[cite])
    return value(col_b / col_a, evidence=[cite])


@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_1.field_22",
    type="money",
    mode="user_entry",
)
def allocation_1_current_year_income(context):
    income = fact(
        context,
        "current_year_income_to_be_allocated.allocation_1",
        type="money",
        label="1c Current year income to be allocated",
    )
    cite = embedded("1c Current year income to be allocated")
    if income is None:
        return no_value(evidence=[cite])
    return value(income, evidence=[cite])


@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_1.field_23",
    type="money",
    mode="calculated",
    provides="new_york_allocated_income_allocation_1",
)
def allocation_1_new_york_allocated_income(context):
    line_1c = field(
        context,
        "ny.source_documents.it203f_2025_fill_in.page_1.field_22",
        type="money",
    )
    line_1b = field(
        context,
        "ny.source_documents.it203f_2025_fill_in.page_1.field_21",
        type="rate",
    )
    cite = embedded(
        "1d Multiply line 1c by the decimal on line 1b; include this amount on Form IT-203, line 1, in the"
    )
    if line_1c is None or line_1b is None:
        return no_value(evidence=[cite])
    return value(round_dollars(line_1c * line_1b), evidence=[cite])

@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_1.field_24",
    type="date",
    mode="user_entry",
)
def allocation_2_period_start_date(context):
    start_date = fact(
        context,
        "allocation_period_start_date.allocation_2",
        type="date",
        label="Period this allocation covers (beginning date)",
    )
    cite = embedded("Period this allocation covers (mmddyyyy)")
    if start_date is None:
        return no_value(evidence=[cite])
    return value(start_date, evidence=[cite])


@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_1.field_25",
    type="date",
    mode="user_entry",
)
def allocation_2_period_end_date(context):
    end_date = fact(
        context,
        "allocation_period_end_date.allocation_2",
        type="date",
        label="Period this allocation covers (ending date)",
    )
    cite = embedded("to")
    if end_date is None:
        return no_value(evidence=[cite])
    return value(end_date, evidence=[cite])


@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_1.field_26",
    type="text",
    mode="user_entry",
)
def allocation_2_income_type(context):
    inc_type = fact(
        context,
        "income_type_allocated.allocation_2",
        type="text",
        label="Type of income you are allocating",
    )
    cite = embedded("Type of income you are allocating")
    if inc_type is None:
        return no_value(evidence=[cite])
    return value(inc_type, evidence=[cite])


@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_1.field_27",
    type="text",
    mode="user_entry",
)
def allocation_2_row_1_tax_year(context):
    yr = fact(
        context,
        "tax_year.allocation_2_row_1",
        type="text",
        label="Tax year",
    )
    cite = embedded("Tax year")
    if yr is None:
        return no_value(evidence=[cite])
    return value(yr, evidence=[cite])


@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_1.field_28",
    type="money",
    mode="user_entry",
)
def allocation_2_row_1_total_compensation(context):
    comp = fact(
        context,
        "total_compensation_amount.allocation_2_row_1",
        type="money",
        label="A – Total compensation",
    )
    cite = embedded("A – Total compensation")
    if comp is None:
        return no_value(evidence=[cite])
    return value(comp, evidence=[cite])

@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_1.field_29",
    type="money",
    mode="user_entry",
)
def allocation_2_row_1_new_york_amount(context):
    ny_amount = fact(
        context,
        "new_york_compensation_amount.allocation_2_row_1",
        type="money",
        label="B – New York amounts",
    )
    cite = embedded("B – New York amounts")
    if ny_amount is None:
        return no_value(evidence=[cite])
    return value(ny_amount, evidence=[cite])


@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_1.field_30",
    type="text",
    mode="user_entry",
)
def allocation_2_row_2_tax_year(context):
    yr = fact(
        context,
        "tax_year.allocation_2_row_2",
        type="text",
        label="Tax year",
    )
    cite = embedded("Tax year")
    if yr is None:
        return no_value(evidence=[cite])
    return value(yr, evidence=[cite])


@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_1.field_31",
    type="money",
    mode="user_entry",
)
def allocation_2_row_2_total_compensation(context):
    comp = fact(
        context,
        "total_compensation_amount.allocation_2_row_2",
        type="money",
        label="A – Total compensation",
    )
    cite = embedded("A – Total compensation")
    if comp is None:
        return no_value(evidence=[cite])
    return value(comp, evidence=[cite])


@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_1.field_32",
    type="money",
    mode="user_entry",
)
def allocation_2_row_2_new_york_amount(context):
    ny_amount = fact(
        context,
        "new_york_compensation_amount.allocation_2_row_2",
        type="money",
        label="B – New York amounts",
    )
    cite = embedded("B – New York amounts")
    if ny_amount is None:
        return no_value(evidence=[cite])
    return value(ny_amount, evidence=[cite])


@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_1.field_33",
    type="text",
    mode="user_entry",
)
def allocation_2_row_3_tax_year(context):
    yr = fact(
        context,
        "tax_year.allocation_2_row_3",
        type="text",
        label="Tax year",
    )
    cite = embedded("Tax year")
    if yr is None:
        return no_value(evidence=[cite])
    return value(yr, evidence=[cite])

@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_1.field_34",
    type="money",
    mode="user_entry",
)
def allocation_2_row_3_total_compensation(context):
    comp = fact(
        context,
        "total_compensation_amount.allocation_2_row_3",
        type="money",
        label="A – Total compensation",
    )
    cite = embedded("A – Total compensation")
    if comp is None:
        return no_value(evidence=[cite])
    return value(comp, evidence=[cite])


@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_1.field_35",
    type="money",
    mode="user_entry",
)
def allocation_2_row_3_new_york_amount(context):
    ny_amount = fact(
        context,
        "new_york_compensation_amount.allocation_2_row_3",
        type="money",
        label="B – New York amounts",
    )
    cite = embedded("B – New York amounts")
    if ny_amount is None:
        return no_value(evidence=[cite])
    return value(ny_amount, evidence=[cite])


@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_1.field_36",
    type="text",
    mode="user_entry",
)
def allocation_2_row_4_tax_year(context):
    yr = fact(
        context,
        "tax_year.allocation_2_row_4",
        type="text",
        label="Tax year",
    )
    cite = embedded("Tax year")
    if yr is None:
        return no_value(evidence=[cite])
    return value(yr, evidence=[cite])


@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_1.field_37",
    type="money",
    mode="user_entry",
)
def allocation_2_row_4_total_compensation(context):
    comp = fact(
        context,
        "total_compensation_amount.allocation_2_row_4",
        type="money",
        label="A – Total compensation",
    )
    cite = embedded("A – Total compensation")
    if comp is None:
        return no_value(evidence=[cite])
    return value(comp, evidence=[cite])


@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_1.field_38",
    type="money",
    mode="user_entry",
)
def allocation_2_row_4_new_york_amount(context):
    ny_amount = fact(
        context,
        "new_york_compensation_amount.allocation_2_row_4",
        type="money",
        label="B – New York amounts",
    )
    cite = embedded("B – New York amounts")
    if ny_amount is None:
        return no_value(evidence=[cite])
    return value(ny_amount, evidence=[cite])

@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_1.field_39",
    type="money",
    mode="calculated",
    provides="total_compensation_total_allocation_2",
)
def allocation_2_total_compensation(context):
    r1 = field(
        context,
        "ny.source_documents.it203f_2025_fill_in.page_1.field_28",
        type="money",
    )
    cite = embedded("2a Totals")
    if r1 is None:
        return no_value(evidence=[cite])
    r2 = field(
        context,
        "ny.source_documents.it203f_2025_fill_in.page_1.field_31",
        type="money",
        blank="zero",
    )
    r3 = field(
        context,
        "ny.source_documents.it203f_2025_fill_in.page_1.field_34",
        type="money",
        blank="zero",
    )
    r4 = field(
        context,
        "ny.source_documents.it203f_2025_fill_in.page_1.field_37",
        type="money",
        blank="zero",
    )
    return value(r1 + r2 + r3 + r4, evidence=[cite])


@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_1.field_40",
    type="money",
    mode="calculated",
    provides="new_york_compensation_total_allocation_2",
)
def allocation_2_new_york_compensation(context):
    col_a = field(
        context,
        "ny.source_documents.it203f_2025_fill_in.page_1.field_39",
        type="money",
    )
    cite = embedded("2a Totals")
    if col_a is None:
        return no_value(evidence=[cite])
    r1 = field(
        context,
        "ny.source_documents.it203f_2025_fill_in.page_1.field_29",
        type="money",
        blank="zero",
    )
    r2 = field(
        context,
        "ny.source_documents.it203f_2025_fill_in.page_1.field_32",
        type="money",
        blank="zero",
    )
    r3 = field(
        context,
        "ny.source_documents.it203f_2025_fill_in.page_1.field_35",
        type="money",
        blank="zero",
    )
    r4 = field(
        context,
        "ny.source_documents.it203f_2025_fill_in.page_1.field_38",
        type="money",
        blank="zero",
    )
    return value(r1 + r2 + r3 + r4, evidence=[cite])


@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_1.field_41",
    type="rate",
    mode="calculated",
    provides="allocation_percentage_allocation_2",
)
def allocation_2_percentage(context):
    col_a = field(
        context,
        "ny.source_documents.it203f_2025_fill_in.page_1.field_39",
        type="money",
    )
    col_b = field(
        context,
        "ny.source_documents.it203f_2025_fill_in.page_1.field_40",
        type="money",
    )
    cite = embedded(
        "2b Divide line 2a, column B, by line 2a, column A (carry to four decimals)"
    )
    if col_a is None or col_b is None:
        return no_value(evidence=[cite])
    if col_a <= 0:
        return no_value(evidence=[cite])
    return value(col_b / col_a, evidence=[cite])


@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_1.field_42",
    type="money",
    mode="user_entry",
)
def allocation_2_current_year_income(context):
    income = fact(
        context,
        "current_year_income_to_be_allocated.allocation_2",
        type="money",
        label="2c Current year income to be allocated",
    )
    cite = embedded("2c Current year income to be allocated")
    if income is None:
        return no_value(evidence=[cite])
    return value(income, evidence=[cite])


@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_1.field_43",
    type="money",
    mode="calculated",
    provides="new_york_allocated_income_allocation_2",
)
def allocation_2_new_york_allocated_income(context):
    line_2c = field(
        context,
        "ny.source_documents.it203f_2025_fill_in.page_1.field_42",
        type="money",
    )
    line_2b = field(
        context,
        "ny.source_documents.it203f_2025_fill_in.page_1.field_41",
        type="rate",
    )
    cite = embedded(
        "2d Multiply line 2c by the decimal on line 2b; include this amount on Form IT-203, line 1, in the"
    )
    if line_2c is None or line_2b is None:
        return no_value(evidence=[cite])
    return value(round_dollars(line_2c * line_2b), evidence=[cite])

@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_2.field_1",
    type="text",
    mode="copied",
)
def schedule_b_taxpayer_ssn(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your Social Security number",
    )
    cite = embedded("Your social security number")
    if ssn is None:
        return no_value(evidence=[cite])
    return value(ssn, evidence=[cite])


@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_2.field_2",
    type="text",
    mode="user_entry",
)
def stock_description_entry(context):
    desc = fact(
        context,
        "stock_description",
        type="text",
        label="Description of stock",
    )
    cite = embedded("Description of stock")
    if desc is None:
        return no_value(evidence=[cite])
    return value(desc, evidence=[cite])


@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_2.field_3",
    type="date",
    mode="user_entry",
)
def stock_grant_date_entry(context):
    grant_dt = fact(
        context,
        "stock_grant_date",
        type="date",
        label="Grant date",
    )
    cite = embedded("Grant date")
    if grant_dt is None:
        return no_value(evidence=[cite])
    return value(grant_dt, evidence=[cite])


@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_2.field_4",
    type="date",
    mode="user_entry",
)
def stock_vest_date_entry(context):
    vest_dt = fact(
        context,
        "stock_vest_date",
        type="date",
        label="Vest date",
    )
    cite = embedded("Vest date")
    if vest_dt is None:
        return no_value(evidence=[cite])
    return value(vest_dt, evidence=[cite])


@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_2.field_5",
    type="date",
    mode="user_entry",
)
def stock_exercise_date_entry(context):
    ex_dt = fact(
        context,
        "stock_exercise_date",
        type="date",
        label="Exercise date",
    )
    cite = embedded("Exercise date")
    if ex_dt is None:
        return no_value(evidence=[cite])
    return value(ex_dt, evidence=[cite])

@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_2.field_6",
    type="date",
    mode="user_entry",
)
def stock_allocation_period_start_date_entry(context):
    start_date = fact(
        context,
        "stock_allocation_period_start_date",
        type="date",
        label="Allocation period (beginning date)",
    )
    cite = embedded("Allocation period (see instructions)")
    if start_date is None:
        return no_value(evidence=[cite])
    return value(start_date, evidence=[cite])


@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_2.field_7",
    type="date",
    mode="user_entry",
)
def stock_allocation_period_end_date_entry(context):
    end_date = fact(
        context,
        "stock_allocation_period_end_date",
        type="date",
        label="Allocation period (ending date)",
    )
    cite = embedded("to")
    if end_date is None:
        return no_value(evidence=[cite])
    return value(end_date, evidence=[cite])

@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_2.field_8",
    type="choice",
    mode="choice",
)
def stock_type_statutory(context):
    selected = choice(
        context,
        "stock_type",
        label="Stock type",
        options={
            "appreciation_right": "Appreciation right",
            "non_statutory": "Non-statutory",
            "restricted_stock": "Restricted stock",
            "statutory": "Statutory",
        },
    )
    cite = embedded("Statutory")
    if selected == "statutory":
        return value("statutory", evidence=[cite])
    return no_value(evidence=[cite])


@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_2.field_9",
    type="choice",
    mode="choice",
)
def stock_type_non_statutory(context):
    selected = choice(
        context,
        "stock_type",
        label="Stock type",
        options={
            "appreciation_right": "Appreciation right",
            "non_statutory": "Non-statutory",
            "restricted_stock": "Restricted stock",
            "statutory": "Statutory",
        },
    )
    cite = embedded("Non-statutory")
    if selected == "non_statutory":
        return value("non_statutory", evidence=[cite])
    return no_value(evidence=[cite])


@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_2.field_10",
    type="choice",
    mode="choice",
)
def stock_type_restricted_stock(context):
    selected = choice(
        context,
        "stock_type",
        label="Stock type",
        options={
            "appreciation_right": "Appreciation right",
            "non_statutory": "Non-statutory",
            "restricted_stock": "Restricted stock",
            "statutory": "Statutory",
        },
    )
    cite = embedded("Restricted stock")
    if selected == "restricted_stock":
        return value("restricted_stock", evidence=[cite])
    return no_value(evidence=[cite])


@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_2.field_11",
    type="choice",
    mode="choice",
)
def stock_type_appreciation_right(context):
    selected = choice(
        context,
        "stock_type",
        label="Stock type",
        options={
            "appreciation_right": "Appreciation right",
            "non_statutory": "Non-statutory",
            "restricted_stock": "Restricted stock",
            "statutory": "Statutory",
        },
    )
    cite = embedded("Appreciation right")
    if selected == "appreciation_right":
        return value("appreciation_right", evidence=[cite])
    return no_value(evidence=[cite])


@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_2.field_12",
    type="money",
    mode="calculated",
    provides="schedule_b_table_column_a_amount",
)
def schedule_b_column_a_amount(context):
    amt = record(
        context,
        "schedule_b_column_a_amount_per_records",
        type="money",
        label="Applicable Column A amount from Schedule B Table, from your records",
        description="Enter the applicable Column A amount from Schedule B Table in the IT-203-F instructions.",
    )
    cite = instruction(
        "ny.source_documents.it203fi_2025.section_0004",
        "Lines 3 and 4: See Schedule B Table.",
    )
    if amt is None:
        return no_value(evidence=[cite])
    return value(amt, evidence=[cite])

@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_2.field_13",
    type="money",
    mode="calculated",
    provides="schedule_b_table_column_b_amount",
)
def schedule_b_column_b_amount(context):
    amt = record(
        context,
        "schedule_b_column_b_amount_per_records",
        type="money",
        label="Applicable Column B amount from Schedule B Table, from your records",
        description="Enter the applicable Column B amount from Schedule B Table in the IT-203-F instructions.",
    )
    cite = instruction(
        "ny.source_documents.it203fi_2025.section_0004",
        "Lines 3 and 4: See Schedule B Table.",
    )
    if amt is None:
        return no_value(evidence=[cite])
    return value(amt, evidence=[cite])


@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_2.field_14",
    type="money",
    mode="calculated",
    provides="stock_compensation_to_be_allocated",
)
def stock_compensation_to_be_allocated(context):
    line_3 = field(
        context,
        "ny.source_documents.it203f_2025_fill_in.page_2.field_12",
        type="money",
    )
    cite = embedded("5 Compensation to be allocated (subtract line 4 from line 3)")
    if line_3 is None:
        return no_value(evidence=[cite])
    line_4 = field(
        context,
        "ny.source_documents.it203f_2025_fill_in.page_2.field_13",
        type="money",
        blank="zero",
    )
    return value(line_3 - line_4, evidence=[cite])


@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_2.field_15",
    type="whole_number",
    mode="user_entry",
)
def stock_total_days_in_allocation_period(context):
    days = fact(
        context,
        "total_days_in_allocation_period",
        type="whole_number",
        label="6 Total days in allocation period",
    )
    cite = embedded("6 Total days in allocation period")
    if days is None:
        return no_value(evidence=[cite])
    return value(days, evidence=[cite])


@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_2.field_16",
    type="whole_number",
    mode="user_entry",
)
def stock_saturdays_sundays_not_worked(context):
    days = fact(
        context,
        "saturdays_and_sundays_not_worked_days",
        type="whole_number",
        label="7 Saturdays and Sundays (not worked)",
    )
    cite = embedded("7 Saturdays and Sundays (not worked)")
    if days is None:
        return no_value(evidence=[cite])
    return value(days, evidence=[cite])


@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_2.field_17",
    type="whole_number",
    mode="user_entry",
)
def stock_holidays_not_worked(context):
    days = fact(
        context,
        "holidays_not_worked_days",
        type="whole_number",
        label="8 Holidays (not worked)",
    )
    cite = embedded("8 Holidays (not worked)")
    if days is None:
        return no_value(evidence=[cite])
    return value(days, evidence=[cite])

@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_2.field_18",
    type="whole_number",
    mode="user_entry",
)
def stock_sick_leave_days(context):
    days = fact(
        context,
        "sick_leave_days",
        type="whole_number",
        label="9 Sick leave",
    )
    cite = embedded("9 Sick leave")
    if days is None:
        return no_value(evidence=[cite])
    return value(days, evidence=[cite])


@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_2.field_19",
    type="whole_number",
    mode="user_entry",
)
def stock_vacation_days(context):
    days = fact(
        context,
        "vacation_days",
        type="whole_number",
        label="10 Vacation",
    )
    cite = embedded("10 Vacation")
    if days is None:
        return no_value(evidence=[cite])
    return value(days, evidence=[cite])


@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_2.field_20",
    type="whole_number",
    mode="user_entry",
)
def stock_other_nonworking_days(context):
    days = fact(
        context,
        "other_nonworking_days",
        type="whole_number",
        label="11 Other nonworking days",
    )
    cite = embedded("11 Other nonworking days")
    if days is None:
        return no_value(evidence=[cite])
    return value(days, evidence=[cite])


@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_2.field_21",
    type="whole_number",
    mode="calculated",
    provides="total_nonworking_days",
)
def stock_total_nonworking_days(context):
    line_7_check = field(
        context,
        "ny.source_documents.it203f_2025_fill_in.page_2.field_16",
        type="whole_number",
    )
    line_6_check = field(
        context,
        "ny.source_documents.it203f_2025_fill_in.page_2.field_15",
        type="whole_number",
    )
    cite = embedded("12 Total nonworking days (add lines 7 through 11)")
    if line_7_check is None and line_6_check is None:
        return no_value(evidence=[cite])
    line_7 = field(
        context,
        "ny.source_documents.it203f_2025_fill_in.page_2.field_16",
        type="whole_number",
        blank="zero",
    )
    line_8 = field(
        context,
        "ny.source_documents.it203f_2025_fill_in.page_2.field_17",
        type="whole_number",
        blank="zero",
    )
    line_9 = field(
        context,
        "ny.source_documents.it203f_2025_fill_in.page_2.field_18",
        type="whole_number",
        blank="zero",
    )
    line_10 = field(
        context,
        "ny.source_documents.it203f_2025_fill_in.page_2.field_19",
        type="whole_number",
        blank="zero",
    )
    line_11 = field(
        context,
        "ny.source_documents.it203f_2025_fill_in.page_2.field_20",
        type="whole_number",
        blank="zero",
    )
    return value(line_7 + line_8 + line_9 + line_10 + line_11, evidence=[cite])


@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_2.field_22",
    type="whole_number",
    mode="calculated",
    provides="total_days_worked_in_allocation_period",
)
def stock_total_days_worked_in_allocation_period(context):
    line_6 = field(
        context,
        "ny.source_documents.it203f_2025_fill_in.page_2.field_15",
        type="whole_number",
    )
    line_12 = field(
        context,
        "ny.source_documents.it203f_2025_fill_in.page_2.field_21",
        type="whole_number",
        blank="zero",
    )
    cite = embedded(
        "13 Total days worked in allocation period at this job (subtract line 12 from line 6)"
    )
    if line_6 is None:
        return no_value(evidence=[cite])
    return value(line_6 - line_12, evidence=[cite])

@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_2.field_23",
    type="whole_number",
    mode="user_entry",
)
def stock_days_worked_outside_new_york_state(context):
    days = fact(
        context,
        "days_worked_outside_new_york_state",
        type="whole_number",
        label="14 Total days included in line 13 worked outside New York State",
    )
    cite = embedded("14 Total days included in line 13 worked outside")
    if days is None:
        return no_value(evidence=[cite])
    return value(days, evidence=[cite])


@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_2.field_24",
    type="whole_number",
    mode="user_entry",
)
def stock_days_worked_at_home(context):
    days = fact(
        context,
        "days_worked_at_home",
        type="whole_number",
        label="15 Number of days worked at home included in line 14.....",
    )
    cite = embedded("15 Number of days worked at home included in line 14.....")
    if days is None:
        return no_value(evidence=[cite])
    return value(days, evidence=[cite])


@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_2.field_25",
    type="whole_number",
    mode="calculated",
    provides="days_worked_outside_new_york_state_less_home",
)
def stock_days_worked_outside_new_york_state_less_home(context):
    line_14 = field(
        context,
        "ny.source_documents.it203f_2025_fill_in.page_2.field_23",
        type="whole_number",
    )
    cite = embedded("16 Subtract line 15 from line 14")
    if line_14 is None:
        return no_value(evidence=[cite])
    line_15 = field(
        context,
        "ny.source_documents.it203f_2025_fill_in.page_2.field_24",
        type="whole_number",
        blank="zero",
    )
    return value(line_14 - line_15, evidence=[cite])


@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_2.field_26",
    type="whole_number",
    mode="calculated",
    provides="days_worked_in_new_york_state",
)
def stock_days_worked_in_new_york_state(context):
    line_13 = field(
        context,
        "ny.source_documents.it203f_2025_fill_in.page_2.field_22",
        type="whole_number",
    )
    cite = embedded(
        "17 Days worked in New York State (subtract line 16 from line 13)"
    )
    if line_13 is None:
        return no_value(evidence=[cite])
    line_16 = field(
        context,
        "ny.source_documents.it203f_2025_fill_in.page_2.field_25",
        type="whole_number",
        blank="zero",
    )
    return value(line_13 - line_16, evidence=[cite])


@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_2.field_27",
    type="whole_number",
    mode="copied",
)
def stock_allocation_days_worked_copy(context):
    line_13 = field(
        context,
        "ny.source_documents.it203f_2025_fill_in.page_2.field_22",
        type="whole_number",
    )
    cite = embedded("18 Enter number of days from line 13 above")
    if line_13 is None:
        return no_value(evidence=[cite])
    return value(line_13, evidence=[cite])

@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_2.field_28",
    type="rate",
    mode="calculated",
    provides="stock_allocation_percentage",
)
def stock_allocation_percentage(context):
    line_17 = field(
        context,
        "ny.source_documents.it203f_2025_fill_in.page_2.field_26",
        type="whole_number",
    )
    line_18 = field(
        context,
        "ny.source_documents.it203f_2025_fill_in.page_2.field_27",
        type="whole_number",
    )
    cite = embedded(
        "19 Divide line 17 by line 18; round the result to the fourth decimal place"
    )
    if line_17 is None or line_18 is None:
        return no_value(evidence=[cite])
    if line_18 <= 0:
        return no_value(evidence=[cite])
    return value(line_17 / line_18, evidence=[cite])


@field_rule(
    target="ny.source_documents.it203f_2025_fill_in.page_2.field_29",
    type="money",
    mode="calculated",
    provides="new_york_allocated_stock_compensation",
)
def new_york_allocated_stock_compensation(context):
    line_19 = field(
        context,
        "ny.source_documents.it203f_2025_fill_in.page_2.field_28",
        type="rate",
    )
    line_5 = field(
        context,
        "ny.source_documents.it203f_2025_fill_in.page_2.field_14",
        type="money",
    )
    cite = embedded("20 Multiply line 19 by line 5")
    if line_19 is None or line_5 is None:
        return no_value(evidence=[cite])
    return value(round_dollars(line_19 * line_5), evidence=[cite])
