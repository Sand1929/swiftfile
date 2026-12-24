@field_rule(target="ny.source_documents.it182_2025_fill_in.page_1.field_1", type="text", mode="copied")
def name_as_shown_on_return(context):
    name = fact(context, "taxpayer_name", type="text", label="Name as shown on return")
    return value(name, evidence=[embedded("Name as shown on return")])

@field_rule(target="ny.source_documents.it182_2025_fill_in.page_1.field_2", type="text", mode="copied")
def identifying_number_as_shown_on_return(context):
    identifying_number = fact(context, "taxpayer_identifying_number", type="text", label="Identifying number as shown on return")
    return value(identifying_number, evidence=[embedded("Identifying number as shown on return")])

@field_rule(target="ny.source_documents.it182_2025_fill_in.page_1.field_3", type="money", mode="copied")
def activities_with_net_income_line_1a(context):
    source = embedded("1a Activities with net income from Part IV, column (a)......................................... 1a")
    val = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_41", type="money")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(target="ny.source_documents.it182_2025_fill_in.page_1.field_4", type="money", mode="copied")
def activities_with_net_loss_line_1b(context):
    source = embedded("1b Activities with net loss from Part IV, column (b).............................................. 1b")
    val = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_42", type="money")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(target="ny.source_documents.it182_2025_fill_in.page_1.field_5", type="money", mode="copied")
def prior_years_unallowed_losses_line_1c(context):
    source = embedded("1c Prior years unallowed losses from Part IV, column (c) (see instructions).......... 1c")
    val = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_43", type="money")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_1.field_6",
    type="money",
    mode="calculated",
    provides="passive_rental_real_estate_total"
)
def passive_rental_real_estate_total_line_1d(context):
    source = embedded("1d Add lines 1a, 1b, and 1c............................................................................................................................ 1d")
    line_1a_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_1.field_3", type="money")
    line_1b_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_1.field_4", type="money")
    line_1c_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_1.field_5", type="money")
    if line_1a_raw is None and line_1b_raw is None and line_1c_raw is None:
        return no_value(evidence=[source])
    line_1a = field(context, "ny.source_documents.it182_2025_fill_in.page_1.field_3", type="money", blank="zero")
    line_1b = field(context, "ny.source_documents.it182_2025_fill_in.page_1.field_4", type="money", blank="zero")
    line_1c = field(context, "ny.source_documents.it182_2025_fill_in.page_1.field_5", type="money", blank="zero")
    return value(line_1a + line_1b + line_1c, evidence=[source])

@field_rule(target="ny.source_documents.it182_2025_fill_in.page_1.field_7", type="money", mode="copied")
def activities_with_net_income_line_2a(context):
    source = embedded("2a Activities with net income from Part V, column (a).......................................... 2a")
    val = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_84", type="money")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(target="ny.source_documents.it182_2025_fill_in.page_1.field_8", type="money", mode="copied")
def activities_with_net_loss_line_2b(context):
    source = embedded("2b Activities with net loss from Part V, column (b)............................................... 2b")
    val = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_85", type="money")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(target="ny.source_documents.it182_2025_fill_in.page_1.field_9", type="money", mode="copied")
def prior_years_unallowed_losses_line_2c(context):
    source = embedded("2c Prior years unallowed losses from Part V, column (c) (see instructions)........... 2c")
    val = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_86", type="money")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_1.field_10",
    type="money",
    mode="calculated",
    provides="other_passive_activities_total"
)
def other_passive_activities_total_line_2d(context):
    source = embedded("2d Add lines 2a, 2b, and 2c............................................................................................................................ 2d")
    line_2a_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_1.field_7", type="money")
    line_2b_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_1.field_8", type="money")
    line_2c_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_1.field_9", type="money")
    if line_2a_raw is None and line_2b_raw is None and line_2c_raw is None:
        return no_value(evidence=[source])
    line_2a = field(context, "ny.source_documents.it182_2025_fill_in.page_1.field_7", type="money", blank="zero")
    line_2b = field(context, "ny.source_documents.it182_2025_fill_in.page_1.field_8", type="money", blank="zero")
    line_2c = field(context, "ny.source_documents.it182_2025_fill_in.page_1.field_9", type="money", blank="zero")
    return value(line_2a + line_2b + line_2c, evidence=[source])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_1.field_11",
    type="money",
    mode="calculated",
    provides="total_passive_activity_income_or_loss"
)
def total_passive_activity_income_or_loss_line_3(context):
    source = embedded("3 Add lines 1d and 2d and subtract any prior year unallowed CRD (see instructions). Note: If this line is zero or more, stop here and")
    line_1d_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_1.field_6", type="money")
    line_2d_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_1.field_10", type="money")
    if line_1d_raw is None and line_2d_raw is None:
        return no_value(evidence=[source])
    line_1d = field(context, "ny.source_documents.it182_2025_fill_in.page_1.field_6", type="money", blank="zero")
    line_2d = field(context, "ny.source_documents.it182_2025_fill_in.page_1.field_10", type="money", blank="zero")
    return value(line_1d + line_2d, evidence=[source])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_1.field_12",
    type="money",
    mode="calculated",
    provides="rental_real_estate_smaller_loss_line_1d_or_line_3",
)
def rental_real_estate_smaller_loss_line_1d_or_line_3_line_4(context):
    source = embedded("4 Enter the smaller of the loss on line 1d or the loss on line 3.....................................................................")
    line_1d = field(context, "ny.source_documents.it182_2025_fill_in.page_1.field_6", type="money")
    line_3 = field(context, "ny.source_documents.it182_2025_fill_in.page_1.field_11", type="money")
    if line_1d is None or line_3 is None:
        return no_value(evidence=[source])
    if line_1d >= dollars(0) or line_3 >= dollars(0):
        return no_value(evidence=[source])
    loss_1d = -line_1d
    loss_3 = -line_3
    return value(min(loss_1d, loss_3), evidence=[source])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_1.field_13",
    type="money",
    mode="calculated",
    provides="rental_real_estate_phaseout_threshold",
)
def rental_real_estate_phaseout_threshold_line_5(context):
    source = embedded("5 Enter 150,000 (if married filing separately, see instructions)..................................")
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "head_of_household": "Head of household",
            "married_filing_jointly": "Married filing joint",
            "married_filing_separately": "Married filing separate",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
            "single": "Single",
        },
    )
    if status == "married_filing_separately":
        instr = instruction(
            "ny.source_documents.it182_2025_fill_in.section_0005",
            "Line 5 – Married persons filing separate returns who lived apart from\n"
            "their spouses at all times during the year must enter $75,000 on line 5\n"
            "instead of $150,000.",
        )
        return value(dollars(75000), evidence=[instr])
    return value(dollars(150000), evidence=[source])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_1.field_14",
    type="money",
    mode="user_entry",
)
def federal_modified_adjusted_gross_income_line_6(context):
    source = embedded("6 Enter federal modified adjusted gross income, but not less than zero (see instr.).")
    val = fact(
        context,
        "federal_modified_adjusted_gross_income",
        type="money",
        label="Federal modified adjusted gross income",
        description="Enter federal modified adjusted gross income, but not less than zero",
    )
    if val is None:
        return no_value(evidence=[source])
    if val < dollars(0):
        return value(dollars(0), evidence=[source])
    return value(val, evidence=[source])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_1.field_15",
    type="money",
    mode="calculated",
    provides="rental_real_estate_phaseout_excess",
)
def rental_real_estate_phaseout_excess_line_7(context):
    source = embedded("7 Subtract line 6 from line 5...............................................................................")
    line_5 = field(context, "ny.source_documents.it182_2025_fill_in.page_1.field_13", type="money")
    line_6 = field(context, "ny.source_documents.it182_2025_fill_in.page_1.field_14", type="money")
    if line_5 is None or line_6 is None:
        return no_value(evidence=[source])
    note = embedded(
        "Note: If line 6 is greater than or equal to line 5, skip lines 7 and 8, and\n"
        "leave line 9 blank. Otherwise, go to line 7."
    )
    if line_6 >= line_5:
        return no_value(evidence=[note])
    return value(line_5 - line_6, evidence=[source])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_1.field_16",
    type="money",
    mode="calculated",
    provides="rental_real_estate_special_allowance_calculated",
)
def rental_real_estate_special_allowance_calculated_line_8(context):
    source = embedded("8 Multiply line 7 by 50% (.5). Do not enter more than 25,000.")
    line_7 = field(context, "ny.source_documents.it182_2025_fill_in.page_1.field_15", type="money")
    if line_7 is None:
        return no_value(evidence=[source])
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "head_of_household": "Head of household",
            "married_filing_jointly": "Married filing joint",
            "married_filing_separately": "Married filing separate",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
            "single": "Single",
        },
    )
    if status == "married_filing_separately":
        instr = instruction(
            "ny.source_documents.it182_2025_fill_in.section_0005",
            "Line 8 – Do not enter more than $12,500 on line 8 if you are married\n"
            "filing a separate return and you and your spouse lived apart at all times\n"
            "during the year.",
        )
        cap = dollars(12500)
        calculated = round_dollars(line_7 * 0.5)
        return value(min(calculated, cap), evidence=[instr, source])
    cap = dollars(25000)
    calculated = round_dollars(line_7 * 0.5)
    return value(min(calculated, cap), evidence=[source])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_1.field_17",
    type="money",
    mode="calculated",
    provides="rental_real_estate_special_allowance_allowed",
)
def rental_real_estate_special_allowance_allowed_line_9(context):
    source = embedded("9 Enter the smaller of line 4 or line 8 (if line 3 includes any CRD, see instructions) 9")
    line_4 = field(context, "ny.source_documents.it182_2025_fill_in.page_1.field_12", type="money")
    line_8 = field(context, "ny.source_documents.it182_2025_fill_in.page_1.field_16", type="money")
    if line_4 is None or line_8 is None:
        return no_value(evidence=[source])
    return value(min(line_4, line_8), evidence=[source])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_1.field_18",
    type="money",
    mode="calculated",
    provides="passive_activities_total_gains_income",
)
def passive_activities_total_gains_income_line_10(context):
    source = embedded("10 Add the income, if any, from lines 1a and 2a and enter the total............................................................... 10")
    line_1a_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_1.field_3", type="money")
    line_2a_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_1.field_7", type="money")
    if line_1a_raw is None and line_2a_raw is None:
        return no_value(evidence=[source])
    line_1a = field(context, "ny.source_documents.it182_2025_fill_in.page_1.field_3", type="money", blank="zero")
    line_2a = field(context, "ny.source_documents.it182_2025_fill_in.page_1.field_7", type="money", blank="zero")
    return value(line_1a + line_2a, evidence=[source])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_1.field_19",
    type="money",
    mode="calculated",
    provides="passive_activities_total_losses_allowed",
)
def passive_activities_total_losses_allowed_line_11(context):
    source = embedded("instructions to find out how to report the losses on your return.)....................................................................... 11")
    line_9_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_1.field_17", type="money")
    line_10_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_1.field_18", type="money")
    if line_9_raw is None and line_10_raw is None:
        return no_value(evidence=[source])
    line_9 = field(context, "ny.source_documents.it182_2025_fill_in.page_1.field_17", type="money", blank="zero")
    line_10 = field(context, "ny.source_documents.it182_2025_fill_in.page_1.field_18", type="money", blank="zero")
    return value(line_9 + line_10, evidence=[source])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_1",
    type="text",
    mode="user_entry",
)
def rental_real_estate_activity_description_1(context):
    source = instruction(
        "ny.source_documents.it182_2025_fill_in.section_0004",
        "Parts IV and V – Enter the name of the activity or the description and\n"
        "address of the property.",
    )
    desc = fact(
        context,
        "rental_real_estate_activity_description.rental_real_estate_1",
        type="text",
        label="Part IV Name of activity/property description and address",
    )
    if desc is None:
        return no_value(evidence=[source])
    return value(desc, evidence=[source])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_2",
    type="date",
    mode="user_entry",
)
def rental_real_estate_acquisition_date_1(context):
    source = instruction(
        "ny.source_documents.it182_2025_fill_in.section_0004",
        "Enter the acquisition date and the sale date, if\n"
        "applicable, of rental real estate activity in the columns indicated.",
    )
    acq_date = fact(
        context,
        "rental_real_estate_acquisition_date.rental_real_estate_1",
        type="date",
        label="Part IV Date of acquisition",
    )
    if acq_date is None:
        return no_value(evidence=[source])
    return value(acq_date, evidence=[source])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_3",
    type="date",
    mode="user_entry",
)
def rental_real_estate_sale_date_1(context):
    source = instruction(
        "ny.source_documents.it182_2025_fill_in.section_0004",
        "Enter the acquisition date and the sale date, if\n"
        "applicable, of rental real estate activity in the columns indicated.",
    )
    sale_date = fact(
        context,
        "rental_real_estate_sale_date.rental_real_estate_1",
        type="date",
        label="Part IV Date of sale",
    )
    if sale_date is None:
        return no_value(evidence=[source])
    return value(sale_date, evidence=[source])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_4",
    type="money",
    mode="user_entry",
)
def rental_real_estate_current_year_net_income_1(context):
    source = embedded("Net income")
    val = fact(
        context,
        "rental_real_estate_current_year_net_income.rental_real_estate_1",
        type="money",
        label="Part IV Current year (a) Net income (line 1a)",
    )
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_5",
    type="money",
    mode="user_entry",
)
def rental_real_estate_current_year_net_loss_1(context):
    source = embedded("Net loss")
    val = fact(
        context,
        "rental_real_estate_current_year_net_loss.rental_real_estate_1",
        type="money",
        label="Part IV Current year (b) Net loss (line 1b)",
    )
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_6",
    type="money",
    mode="user_entry",
)
def rental_real_estate_prior_year_unallowed_loss_1(context):
    source = embedded("Prior years")
    val = fact(
        context,
        "rental_real_estate_prior_year_unallowed_loss.rental_real_estate_1",
        type="money",
        label="Part IV Prior years (c) Unallowed loss (line 1c)",
    )
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_7",
    type="money",
    mode="calculated",
    provides="rental_real_estate_activity_1_overall_gain",
)
def rental_real_estate_activity_1_overall_gain(context):
    source = embedded("Overall gain or loss")
    gain_label = embedded("Gain")
    col_a_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_4", type="money")
    col_b_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_5", type="money")
    col_c_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_6", type="money")
    if col_a_raw is None and col_b_raw is None and col_c_raw is None:
        return no_value(evidence=[source, gain_label])
    col_a = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_4", type="money", blank="zero")
    col_b = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_5", type="money", blank="zero")
    col_c = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_6", type="money", blank="zero")
    loss_b = abs(col_b)
    loss_c = abs(col_c)
    net_result = col_a - loss_b - loss_c
    if net_result > dollars(0):
        return value(net_result, evidence=[source, gain_label])
    return no_value(evidence=[source, gain_label])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_8",
    type="money",
    mode="calculated",
    provides="rental_real_estate_activity_1_overall_loss",
)
def rental_real_estate_activity_1_overall_loss(context):
    source = embedded("Overall gain or loss")
    loss_label = embedded("Loss")
    col_a_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_4", type="money")
    col_b_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_5", type="money")
    col_c_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_6", type="money")
    if col_a_raw is None and col_b_raw is None and col_c_raw is None:
        return no_value(evidence=[source, loss_label])
    col_a = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_4", type="money", blank="zero")
    col_b = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_5", type="money", blank="zero")
    col_c = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_6", type="money", blank="zero")
    loss_b = abs(col_b)
    loss_c = abs(col_c)
    net_result = col_a - loss_b - loss_c
    if net_result < dollars(0):
        return value(-net_result, evidence=[source, loss_label])
    return no_value(evidence=[source, loss_label])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_9",
    type="text",
    mode="user_entry",
)
def rental_real_estate_activity_description_2(context):
    source = instruction(
        "ny.source_documents.it182_2025_fill_in.section_0004",
        "Parts IV and V – Enter the name of the activity or the description and\n"
        "address of the property.",
    )
    desc = fact(
        context,
        "rental_real_estate_activity_description.rental_real_estate_2",
        type="text",
        label="Part IV Name of activity/property description and address",
    )
    if desc is None:
        return no_value(evidence=[source])
    return value(desc, evidence=[source])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_10",
    type="date",
    mode="user_entry",
)
def rental_real_estate_acquisition_date_2(context):
    source = instruction(
        "ny.source_documents.it182_2025_fill_in.section_0004",
        "Enter the acquisition date and the sale date, if\n"
        "applicable, of rental real estate activity in the columns indicated.",
    )
    acq_date = fact(
        context,
        "rental_real_estate_acquisition_date.rental_real_estate_2",
        type="date",
        label="Part IV Date of acquisition",
    )
    if acq_date is None:
        return no_value(evidence=[source])
    return value(acq_date, evidence=[source])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_11",
    type="date",
    mode="user_entry",
)
def rental_real_estate_sale_date_2(context):
    source = instruction(
        "ny.source_documents.it182_2025_fill_in.section_0004",
        "Enter the acquisition date and the sale date, if\n"
        "applicable, of rental real estate activity in the columns indicated.",
    )
    sale_date = fact(
        context,
        "rental_real_estate_sale_date.rental_real_estate_2",
        type="date",
        label="Part IV Date of sale",
    )
    if sale_date is None:
        return no_value(evidence=[source])
    return value(sale_date, evidence=[source])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_12",
    type="money",
    mode="user_entry",
)
def rental_real_estate_current_year_net_income_2(context):
    source = embedded("Net income")
    val = fact(
        context,
        "rental_real_estate_current_year_net_income.rental_real_estate_2",
        type="money",
        label="Part IV Current year (a) Net income (line 1a)",
    )
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_13",
    type="money",
    mode="user_entry",
)
def rental_real_estate_current_year_net_loss_2(context):
    source = embedded("Net loss")
    val = fact(
        context,
        "rental_real_estate_current_year_net_loss.rental_real_estate_2",
        type="money",
        label="Part IV Current year (b) Net loss (line 1b)",
    )
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_14",
    type="money",
    mode="user_entry",
)
def rental_real_estate_prior_year_unallowed_loss_2(context):
    source = embedded("Prior years")
    val = fact(
        context,
        "rental_real_estate_prior_year_unallowed_loss.rental_real_estate_2",
        type="money",
        label="Part IV Prior years (c) Unallowed loss (line 1c)",
    )
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_15",
    type="money",
    mode="calculated",
    provides="rental_real_estate_activity_2_overall_gain",
)
def rental_real_estate_activity_2_overall_gain(context):
    source = embedded("Overall gain or loss")
    gain_label = embedded("Gain")
    col_a_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_12", type="money")
    col_b_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_13", type="money")
    col_c_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_14", type="money")
    if col_a_raw is None and col_b_raw is None and col_c_raw is None:
        return no_value(evidence=[source, gain_label])
    col_a = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_12", type="money", blank="zero")
    col_b = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_13", type="money", blank="zero")
    col_c = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_14", type="money", blank="zero")
    loss_b = abs(col_b)
    loss_c = abs(col_c)
    net_result = col_a - loss_b - loss_c
    if net_result > dollars(0):
        return value(net_result, evidence=[source, gain_label])
    return no_value(evidence=[source, gain_label])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_16",
    type="money",
    mode="calculated",
    provides="rental_real_estate_activity_2_overall_loss",
)
def rental_real_estate_activity_2_overall_loss(context):
    source = embedded("Overall gain or loss")
    loss_label = embedded("Loss")
    col_a_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_12", type="money")
    col_b_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_13", type="money")
    col_c_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_14", type="money")
    if col_a_raw is None and col_b_raw is None and col_c_raw is None:
        return no_value(evidence=[source, loss_label])
    col_a = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_12", type="money", blank="zero")
    col_b = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_13", type="money", blank="zero")
    col_c = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_14", type="money", blank="zero")
    loss_b = abs(col_b)
    loss_c = abs(col_c)
    net_result = col_a - loss_b - loss_c
    if net_result < dollars(0):
        return value(-net_result, evidence=[source, loss_label])
    return no_value(evidence=[source, loss_label])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_17",
    type="text",
    mode="user_entry",
)
def rental_real_estate_activity_description_3(context):
    source = instruction(
        "ny.source_documents.it182_2025_fill_in.section_0004",
        "Parts IV and V – Enter the name of the activity or the description and\n"
        "address of the property.",
    )
    desc = fact(
        context,
        "rental_real_estate_activity_description.rental_real_estate_3",
        type="text",
        label="Part IV Name of activity/property description and address",
    )
    if desc is None:
        return no_value(evidence=[source])
    return value(desc, evidence=[source])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_18",
    type="date",
    mode="user_entry",
)
def rental_real_estate_acquisition_date_3(context):
    source = instruction(
        "ny.source_documents.it182_2025_fill_in.section_0004",
        "Enter the acquisition date and the sale date, if\n"
        "applicable, of rental real estate activity in the columns indicated.",
    )
    acq_date = fact(
        context,
        "rental_real_estate_acquisition_date.rental_real_estate_3",
        type="date",
        label="Part IV Date of acquisition",
    )
    if acq_date is None:
        return no_value(evidence=[source])
    return value(acq_date, evidence=[source])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_19",
    type="date",
    mode="user_entry",
)
def rental_real_estate_sale_date_3(context):
    source = instruction(
        "ny.source_documents.it182_2025_fill_in.section_0004",
        "Enter the acquisition date and the sale date, if\n"
        "applicable, of rental real estate activity in the columns indicated.",
    )
    sale_date = fact(
        context,
        "rental_real_estate_sale_date.rental_real_estate_3",
        type="date",
        label="Part IV Date of sale",
    )
    if sale_date is None:
        return no_value(evidence=[source])
    return value(sale_date, evidence=[source])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_20",
    type="money",
    mode="user_entry",
)
def rental_real_estate_current_year_net_income_3(context):
    source = embedded("Net income")
    val = fact(
        context,
        "rental_real_estate_current_year_net_income.rental_real_estate_3",
        type="money",
        label="Part IV Current year (a) Net income (line 1a)",
    )
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_21",
    type="money",
    mode="user_entry",
)
def rental_real_estate_current_year_net_loss_3(context):
    source = embedded("Net loss")
    val = fact(
        context,
        "rental_real_estate_current_year_net_loss.rental_real_estate_3",
        type="money",
        label="Part IV Current year (b) Net loss (line 1b)",
    )
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_22",
    type="money",
    mode="user_entry",
)
def rental_real_estate_prior_year_unallowed_loss_3(context):
    source = embedded("Prior years")
    val = fact(
        context,
        "rental_real_estate_prior_year_unallowed_loss.rental_real_estate_3",
        type="money",
        label="Part IV Prior years (c) Unallowed loss (line 1c)",
    )
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_23",
    type="money",
    mode="calculated",
    provides="rental_real_estate_activity_3_overall_gain",
)
def rental_real_estate_activity_3_overall_gain(context):
    source = embedded("Overall gain or loss")
    gain_label = embedded("Gain")
    col_a_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_20", type="money")
    col_b_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_21", type="money")
    col_c_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_22", type="money")
    if col_a_raw is None and col_b_raw is None and col_c_raw is None:
        return no_value(evidence=[source, gain_label])
    col_a = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_20", type="money", blank="zero")
    col_b = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_21", type="money", blank="zero")
    col_c = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_22", type="money", blank="zero")
    loss_b = abs(col_b)
    loss_c = abs(col_c)
    net_result = col_a - loss_b - loss_c
    if net_result > dollars(0):
        return value(net_result, evidence=[source, gain_label])
    return no_value(evidence=[source, gain_label])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_24",
    type="money",
    mode="calculated",
    provides="rental_real_estate_activity_3_overall_loss",
)
def rental_real_estate_activity_3_overall_loss(context):
    source = embedded("Overall gain or loss")
    loss_label = embedded("Loss")
    col_a_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_20", type="money")
    col_b_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_21", type="money")
    col_c_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_22", type="money")
    if col_a_raw is None and col_b_raw is None and col_c_raw is None:
        return no_value(evidence=[source, loss_label])
    col_a = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_20", type="money", blank="zero")
    col_b = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_21", type="money", blank="zero")
    col_c = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_22", type="money", blank="zero")
    loss_b = abs(col_b)
    loss_c = abs(col_c)
    net_result = col_a - loss_b - loss_c
    if net_result < dollars(0):
        return value(-net_result, evidence=[source, loss_label])
    return no_value(evidence=[source, loss_label])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_25",
    type="text",
    mode="user_entry",
)
def rental_real_estate_activity_description_4(context):
    source = instruction(
        "ny.source_documents.it182_2025_fill_in.section_0004",
        "Parts IV and V – Enter the name of the activity or the description and\n"
        "address of the property.",
    )
    desc = fact(
        context,
        "rental_real_estate_activity_description.rental_real_estate_4",
        type="text",
        label="Part IV Name of activity/property description and address",
    )
    if desc is None:
        return no_value(evidence=[source])
    return value(desc, evidence=[source])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_26",
    type="date",
    mode="user_entry",
)
def rental_real_estate_acquisition_date_4(context):
    source = instruction(
        "ny.source_documents.it182_2025_fill_in.section_0004",
        "Enter the acquisition date and the sale date, if\n"
        "applicable, of rental real estate activity in the columns indicated.",
    )
    acq_date = fact(
        context,
        "rental_real_estate_acquisition_date.rental_real_estate_4",
        type="date",
        label="Part IV Date of acquisition",
    )
    if acq_date is None:
        return no_value(evidence=[source])
    return value(acq_date, evidence=[source])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_27",
    type="date",
    mode="user_entry",
)
def rental_real_estate_sale_date_4(context):
    source = instruction(
        "ny.source_documents.it182_2025_fill_in.section_0004",
        "Enter the acquisition date and the sale date, if\n"
        "applicable, of rental real estate activity in the columns indicated.",
    )
    sale_date = fact(
        context,
        "rental_real_estate_sale_date.rental_real_estate_4",
        type="date",
        label="Part IV Date of sale",
    )
    if sale_date is None:
        return no_value(evidence=[source])
    return value(sale_date, evidence=[source])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_28",
    type="money",
    mode="user_entry",
)
def rental_real_estate_current_year_net_income_4(context):
    source = embedded("Net income")
    val = fact(
        context,
        "rental_real_estate_current_year_net_income.rental_real_estate_4",
        type="money",
        label="Part IV Current year (a) Net income (line 1a)",
    )
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_29",
    type="money",
    mode="user_entry",
)
def rental_real_estate_current_year_net_loss_4(context):
    source = embedded("Net loss")
    val = fact(
        context,
        "rental_real_estate_current_year_net_loss.rental_real_estate_4",
        type="money",
        label="Part IV Current year (b) Net loss (line 1b)",
    )
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_30",
    type="money",
    mode="user_entry",
)
def rental_real_estate_prior_year_unallowed_loss_4(context):
    source = embedded("Prior years")
    val = fact(
        context,
        "rental_real_estate_prior_year_unallowed_loss.rental_real_estate_4",
        type="money",
        label="Part IV Prior years (c) Unallowed loss (line 1c)",
    )
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_31",
    type="money",
    mode="calculated",
    provides="rental_real_estate_activity_4_overall_gain",
)
def rental_real_estate_activity_4_overall_gain(context):
    source = embedded("Overall gain or loss")
    gain_label = embedded("Gain")
    col_a_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_28", type="money")
    col_b_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_29", type="money")
    col_c_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_30", type="money")
    if col_a_raw is None and col_b_raw is None and col_c_raw is None:
        return no_value(evidence=[source, gain_label])
    col_a = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_28", type="money", blank="zero")
    col_b = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_29", type="money", blank="zero")
    col_c = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_30", type="money", blank="zero")
    loss_b = abs(col_b)
    loss_c = abs(col_c)
    net_result = col_a - loss_b - loss_c
    if net_result > dollars(0):
        return value(net_result, evidence=[source, gain_label])
    return no_value(evidence=[source, gain_label])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_32",
    type="money",
    mode="calculated",
    provides="rental_real_estate_activity_4_overall_loss",
)
def rental_real_estate_activity_4_overall_loss(context):
    source = embedded("Overall gain or loss")
    loss_label = embedded("Loss")
    col_a_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_28", type="money")
    col_b_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_29", type="money")
    col_c_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_30", type="money")
    if col_a_raw is None and col_b_raw is None and col_c_raw is None:
        return no_value(evidence=[source, loss_label])
    col_a = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_28", type="money", blank="zero")
    col_b = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_29", type="money", blank="zero")
    col_c = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_30", type="money", blank="zero")
    loss_b = abs(col_b)
    loss_c = abs(col_c)
    net_result = col_a - loss_b - loss_c
    if net_result < dollars(0):
        return value(-net_result, evidence=[source, loss_label])
    return no_value(evidence=[source, loss_label])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_33",
    type="text",
    mode="user_entry",
)
def rental_real_estate_activity_description_5(context):
    source = instruction(
        "ny.source_documents.it182_2025_fill_in.section_0004",
        "Parts IV and V – Enter the name of the activity or the description and\n"
        "address of the property.",
    )
    desc = fact(
        context,
        "rental_real_estate_activity_description.rental_real_estate_5",
        type="text",
        label="Part IV Name of activity/property description and address",
    )
    if desc is None:
        return no_value(evidence=[source])
    return value(desc, evidence=[source])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_34",
    type="date",
    mode="user_entry",
)
def rental_real_estate_acquisition_date_5(context):
    source = instruction(
        "ny.source_documents.it182_2025_fill_in.section_0004",
        "Enter the acquisition date and the sale date, if\n"
        "applicable, of rental real estate activity in the columns indicated.",
    )
    acq_date = fact(
        context,
        "rental_real_estate_acquisition_date.rental_real_estate_5",
        type="date",
        label="Part IV Date of acquisition",
    )
    if acq_date is None:
        return no_value(evidence=[source])
    return value(acq_date, evidence=[source])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_35",
    type="date",
    mode="user_entry",
)
def rental_real_estate_sale_date_5(context):
    source = instruction(
        "ny.source_documents.it182_2025_fill_in.section_0004",
        "Enter the acquisition date and the sale date, if\n"
        "applicable, of rental real estate activity in the columns indicated.",
    )
    sale_date = fact(
        context,
        "rental_real_estate_sale_date.rental_real_estate_5",
        type="date",
        label="Part IV Date of sale",
    )
    if sale_date is None:
        return no_value(evidence=[source])
    return value(sale_date, evidence=[source])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_36",
    type="money",
    mode="user_entry",
)
def rental_real_estate_current_year_net_income_5(context):
    source = embedded("Net income")
    val = fact(
        context,
        "rental_real_estate_current_year_net_income.rental_real_estate_5",
        type="money",
        label="Part IV Current year (a) Net income (line 1a)",
    )
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_37",
    type="money",
    mode="user_entry",
)
def rental_real_estate_current_year_net_loss_5(context):
    source = embedded("Net loss")
    val = fact(
        context,
        "rental_real_estate_current_year_net_loss.rental_real_estate_5",
        type="money",
        label="Part IV Current year (b) Net loss (line 1b)",
    )
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_38",
    type="money",
    mode="user_entry",
)
def rental_real_estate_prior_year_unallowed_loss_5(context):
    source = embedded("Prior years")
    val = fact(
        context,
        "rental_real_estate_prior_year_unallowed_loss.rental_real_estate_5",
        type="money",
        label="Part IV Prior years (c) Unallowed loss (line 1c)",
    )
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_39",
    type="money",
    mode="calculated",
    provides="rental_real_estate_activity_5_overall_gain",
)
def rental_real_estate_activity_5_overall_gain(context):
    source = embedded("Overall gain or loss")
    gain_label = embedded("Gain")
    col_a_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_36", type="money")
    col_b_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_37", type="money")
    col_c_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_38", type="money")
    if col_a_raw is None and col_b_raw is None and col_c_raw is None:
        return no_value(evidence=[source, gain_label])
    col_a = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_36", type="money", blank="zero")
    col_b = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_37", type="money", blank="zero")
    col_c = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_38", type="money", blank="zero")
    loss_b = abs(col_b)
    loss_c = abs(col_c)
    net_result = col_a - loss_b - loss_c
    if net_result > dollars(0):
        return value(net_result, evidence=[source, gain_label])
    return no_value(evidence=[source, gain_label])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_40",
    type="money",
    mode="calculated",
    provides="rental_real_estate_activity_5_overall_loss",
)
def rental_real_estate_activity_5_overall_loss(context):
    source = embedded("Overall gain or loss")
    loss_label = embedded("Loss")
    col_a_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_36", type="money")
    col_b_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_37", type="money")
    col_c_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_38", type="money")
    if col_a_raw is None and col_b_raw is None and col_c_raw is None:
        return no_value(evidence=[source, loss_label])
    col_a = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_36", type="money", blank="zero")
    col_b = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_37", type="money", blank="zero")
    col_c = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_38", type="money", blank="zero")
    loss_b = abs(col_b)
    loss_c = abs(col_c)
    net_result = col_a - loss_b - loss_c
    if net_result < dollars(0):
        return value(-net_result, evidence=[source, loss_label])
    return no_value(evidence=[source, loss_label])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_41",
    type="money",
    mode="calculated",
    provides="rental_real_estate_total_net_income",
)
def rental_real_estate_total_net_income(context):
    source = embedded("Totals. Enter on Part I, lines 1a, 1b, and 1c....................")
    act_1_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_4", type="money")
    act_2_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_12", type="money")
    act_3_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_20", type="money")
    act_4_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_28", type="money")
    act_5_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_36", type="money")
    if (
        act_1_raw is None
        and act_2_raw is None
        and act_3_raw is None
        and act_4_raw is None
        and act_5_raw is None
    ):
        return no_value(evidence=[source])
    act_1 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_4", type="money", blank="zero")
    act_2 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_12", type="money", blank="zero")
    act_3 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_20", type="money", blank="zero")
    act_4 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_28", type="money", blank="zero")
    act_5 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_36", type="money", blank="zero")
    total = act_1 + act_2 + act_3 + act_4 + act_5
    return value(total, evidence=[source])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_42",
    type="money",
    mode="calculated",
    provides="rental_real_estate_total_net_loss",
)
def rental_real_estate_total_net_loss(context):
    source = embedded("Totals. Enter on Part I, lines 1a, 1b, and 1c....................")
    act_1_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_5", type="money")
    act_2_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_13", type="money")
    act_3_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_21", type="money")
    act_4_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_29", type="money")
    act_5_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_37", type="money")
    if (
        act_1_raw is None
        and act_2_raw is None
        and act_3_raw is None
        and act_4_raw is None
        and act_5_raw is None
    ):
        return no_value(evidence=[source])
    act_1 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_5", type="money", blank="zero")
    act_2 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_13", type="money", blank="zero")
    act_3 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_21", type="money", blank="zero")
    act_4 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_29", type="money", blank="zero")
    act_5 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_37", type="money", blank="zero")
    total_loss = abs(act_1) + abs(act_2) + abs(act_3) + abs(act_4) + abs(act_5)
    return value(dollars(0) - total_loss, evidence=[source])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_43",
    type="money",
    mode="calculated",
    provides="rental_real_estate_total_prior_year_unallowed_loss",
)
def rental_real_estate_total_prior_year_unallowed_loss(context):
    source = embedded("Totals. Enter on Part I, lines 1a, 1b, and 1c....................")
    act_1_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_6", type="money")
    act_2_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_14", type="money")
    act_3_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_22", type="money")
    act_4_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_30", type="money")
    act_5_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_38", type="money")
    if (
        act_1_raw is None
        and act_2_raw is None
        and act_3_raw is None
        and act_4_raw is None
        and act_5_raw is None
    ):
        return no_value(evidence=[source])
    act_1 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_6", type="money", blank="zero")
    act_2 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_14", type="money", blank="zero")
    act_3 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_22", type="money", blank="zero")
    act_4 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_30", type="money", blank="zero")
    act_5 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_38", type="money", blank="zero")
    total_unallowed = abs(act_1) + abs(act_2) + abs(act_3) + abs(act_4) + abs(act_5)
    return value(dollars(0) - total_unallowed, evidence=[source])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_44",
    type="text",
    mode="user_entry",
)
def other_passive_activity_description_1(context):
    source = instruction(
        "ny.source_documents.it182_2025_fill_in.section_0004",
        "Parts IV and V – Enter the name of the activity or the description and\n"
        "address of the property.",
    )
    desc = fact(
        context,
        "other_passive_activity_description.other_passive_activity_1",
        type="text",
        label="Part V Name of activity/property description and address",
    )
    if desc is None:
        return no_value(evidence=[source])
    return value(desc, evidence=[source])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_45",
    type="date",
    mode="user_entry",
)
def other_passive_activity_acquisition_date_1(context):
    source = instruction(
        "ny.source_documents.it182_2025_fill_in.section_0004",
        "Enter the acquisition date and the sale date, if\n"
        "applicable, of rental real estate activity in the columns indicated.",
    )
    acq_date = fact(
        context,
        "other_passive_activity_acquisition_date.other_passive_activity_1",
        type="date",
        label="Part V Date of acquisition",
    )
    if acq_date is None:
        return no_value(evidence=[source])
    return value(acq_date, evidence=[source])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_46",
    type="date",
    mode="user_entry",
)
def other_passive_activity_sale_date_1(context):
    source = instruction(
        "ny.source_documents.it182_2025_fill_in.section_0004",
        "Enter the acquisition date and the sale date, if\n"
        "applicable, of rental real estate activity in the columns indicated.",
    )
    sale_date = fact(
        context,
        "other_passive_activity_sale_date.other_passive_activity_1",
        type="date",
        label="Part V Date of sale",
    )
    if sale_date is None:
        return no_value(evidence=[source])
    return value(sale_date, evidence=[source])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_47",
    type="money",
    mode="user_entry",
)
def other_passive_activity_current_year_net_income_1(context):
    source = embedded("Net income")
    val = fact(
        context,
        "other_passive_activity_current_year_net_income.other_passive_activity_1",
        type="money",
        label="Part V Current year (a) Net income (line 2a)",
    )
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_48",
    type="money",
    mode="user_entry",
)
def other_passive_activity_current_year_net_loss_1(context):
    source = embedded("Net loss")
    val = fact(
        context,
        "other_passive_activity_current_year_net_loss.other_passive_activity_1",
        type="money",
        label="Part V Current year (b) Net loss (line 2b)",
    )
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_49",
    type="money",
    mode="user_entry",
)
def other_passive_activity_prior_year_unallowed_loss_1(context):
    source = embedded("Prior years")
    val = fact(
        context,
        "other_passive_activity_prior_year_unallowed_loss.other_passive_activity_1",
        type="money",
        label="Part V Prior years (c) Unallowed loss (line 2c)",
    )
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_50",
    type="money",
    mode="calculated",
    provides="other_passive_activity_1_overall_gain",
)
def other_passive_activity_1_overall_gain(context):
    source = embedded("Overall gain or loss")
    gain_label = embedded("Gain")
    col_a_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_47", type="money")
    col_b_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_48", type="money")
    col_c_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_49", type="money")
    if col_a_raw is None and col_b_raw is None and col_c_raw is None:
        return no_value(evidence=[source, gain_label])
    col_a = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_47", type="money", blank="zero")
    col_b = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_48", type="money", blank="zero")
    col_c = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_49", type="money", blank="zero")
    loss_b = abs(col_b)
    loss_c = abs(col_c)
    net_result = col_a - loss_b - loss_c
    if net_result > dollars(0):
        return value(net_result, evidence=[source, gain_label])
    return no_value(evidence=[source, gain_label])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_51",
    type="money",
    mode="calculated",
    provides="other_passive_activity_1_overall_loss",
)
def other_passive_activity_1_overall_loss(context):
    source = embedded("Overall gain or loss")
    loss_label = embedded("Loss")
    col_a_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_47", type="money")
    col_b_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_48", type="money")
    col_c_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_49", type="money")
    if col_a_raw is None and col_b_raw is None and col_c_raw is None:
        return no_value(evidence=[source, loss_label])
    col_a = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_47", type="money", blank="zero")
    col_b = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_48", type="money", blank="zero")
    col_c = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_49", type="money", blank="zero")
    loss_b = abs(col_b)
    loss_c = abs(col_c)
    net_result = col_a - loss_b - loss_c
    if net_result < dollars(0):
        return value(-net_result, evidence=[source, loss_label])
    return no_value(evidence=[source, loss_label])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_52",
    type="text",
    mode="user_entry",
)
def other_passive_activity_description_2(context):
    source = instruction(
        "ny.source_documents.it182_2025_fill_in.section_0004",
        "Parts IV and V – Enter the name of the activity or the description and\n"
        "address of the property.",
    )
    desc = fact(
        context,
        "other_passive_activity_description.other_passive_activity_2",
        type="text",
        label="Part V Name of activity/property description and address",
    )
    if desc is None:
        return no_value(evidence=[source])
    return value(desc, evidence=[source])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_53",
    type="date",
    mode="user_entry",
)
def other_passive_activity_acquisition_date_2(context):
    source = embedded("Part V – For Part I, lines 2a, 2b, and 2c (see instructions)")
    val = fact(
        context,
        "other_passive_activity_acquisition_date.other_passive_activity_2",
        type="date",
        label="Part V Date of acquisition",
    )
    if val is None:
        return no_value(evidence=[source, embedded("Date of"), embedded("acquisition")])
    return value(val, evidence=[source, embedded("Date of"), embedded("acquisition")])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_54",
    type="date",
    mode="user_entry",
)
def other_passive_activity_sale_date_2(context):
    source = embedded("Part V – For Part I, lines 2a, 2b, and 2c (see instructions)")
    val = fact(
        context,
        "other_passive_activity_sale_date.other_passive_activity_2",
        type="date",
        label="Part V Date of sale",
    )
    if val is None:
        return no_value(evidence=[source, embedded("Date of"), embedded("sale")])
    return value(val, evidence=[source, embedded("Date of"), embedded("sale")])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_55",
    type="money",
    mode="user_entry",
)
def other_passive_activity_current_year_net_income_2(context):
    source = embedded("Net income")
    val = fact(
        context,
        "other_passive_activity_current_year_net_income.other_passive_activity_2",
        type="money",
        label="Part V Current year (a) Net income (line 2a)",
    )
    if val is None:
        return no_value(evidence=[source, embedded("Current year"), embedded("(line 2a)")])
    return value(val, evidence=[source, embedded("Current year"), embedded("(line 2a)")])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_56",
    type="money",
    mode="user_entry",
)
def other_passive_activity_current_year_net_loss_2(context):
    source = embedded("Net loss")
    val = fact(
        context,
        "other_passive_activity_current_year_net_loss.other_passive_activity_2",
        type="money",
        label="Part V Current year (b) Net loss (line 2b)",
    )
    if val is None:
        return no_value(evidence=[source, embedded("Current year"), embedded("(line 2b)")])
    return value(val, evidence=[source, embedded("Current year"), embedded("(line 2b)")])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_57",
    type="money",
    mode="user_entry",
)
def other_passive_activity_prior_year_unallowed_loss_2(context):
    source = embedded("Prior years")
    val = fact(
        context,
        "other_passive_activity_prior_year_unallowed_loss.other_passive_activity_2",
        type="money",
        label="Part V Prior years (c) Unallowed loss (line 2c)",
    )
    if val is None:
        return no_value(evidence=[source, embedded("Unallowed"), embedded("loss (line 2c)")])
    return value(val, evidence=[source, embedded("Unallowed"), embedded("loss (line 2c)")])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_58",
    type="money",
    mode="calculated",
    provides="other_passive_activity_2_overall_gain",
)
def other_passive_activity_2_overall_gain(context):
    source = embedded("Overall gain or loss")
    gain_label = embedded("Gain")
    col_a_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_55", type="money")
    col_b_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_56", type="money")
    col_c_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_57", type="money")
    if col_a_raw is None and col_b_raw is None and col_c_raw is None:
        return no_value(evidence=[source, gain_label])
    col_a = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_55", type="money", blank="zero")
    col_b = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_56", type="money", blank="zero")
    col_c = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_57", type="money", blank="zero")
    loss_b = abs(col_b)
    loss_c = abs(col_c)
    net_result = col_a - loss_b - loss_c
    if net_result > dollars(0):
        return value(net_result, evidence=[source, gain_label])
    return no_value(evidence=[source, gain_label])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_59",
    type="money",
    mode="calculated",
    provides="other_passive_activity_2_overall_loss",
)
def other_passive_activity_2_overall_loss(context):
    source = embedded("Overall gain or loss")
    loss_label = embedded("Loss")
    col_a_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_55", type="money")
    col_b_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_56", type="money")
    col_c_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_57", type="money")
    if col_a_raw is None and col_b_raw is None and col_c_raw is None:
        return no_value(evidence=[source, loss_label])
    col_a = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_55", type="money", blank="zero")
    col_b = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_56", type="money", blank="zero")
    col_c = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_57", type="money", blank="zero")
    loss_b = abs(col_b)
    loss_c = abs(col_c)
    net_result = col_a - loss_b - loss_c
    if net_result < dollars(0):
        return value(-net_result, evidence=[source, loss_label])
    return no_value(evidence=[source, loss_label])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_60",
    type="text",
    mode="user_entry",
)
def other_passive_activity_description_3(context):
    source = instruction(
        "ny.source_documents.it182_2025_fill_in.section_0004",
        "Parts IV and V – Enter the name of the activity or the description and\n"
        "address of the property.",
    )
    desc = fact(
        context,
        "other_passive_activity_description.other_passive_activity_3",
        type="text",
        label="Part V Name of activity/property description and address",
    )
    if desc is None:
        return no_value(evidence=[source])
    return value(desc, evidence=[source])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_61",
    type="date",
    mode="user_entry",
)
def other_passive_activity_acquisition_date_3(context):
    source = embedded("Part V – For Part I, lines 2a, 2b, and 2c (see instructions)")
    val = fact(
        context,
        "other_passive_activity_acquisition_date.other_passive_activity_3",
        type="date",
        label="Part V Date of acquisition",
    )
    if val is None:
        return no_value(evidence=[source, embedded("Date of"), embedded("acquisition")])
    return value(val, evidence=[source, embedded("Date of"), embedded("acquisition")])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_62",
    type="date",
    mode="user_entry",
)
def other_passive_activity_sale_date_3(context):
    source = embedded("Part V – For Part I, lines 2a, 2b, and 2c (see instructions)")
    val = fact(
        context,
        "other_passive_activity_sale_date.other_passive_activity_3",
        type="date",
        label="Part V Date of sale",
    )
    if val is None:
        return no_value(evidence=[source, embedded("Date of"), embedded("sale")])
    return value(val, evidence=[source, embedded("Date of"), embedded("sale")])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_63",
    type="money",
    mode="user_entry",
)
def other_passive_activity_current_year_net_income_3(context):
    source = embedded("Net income")
    val = fact(
        context,
        "other_passive_activity_current_year_net_income.other_passive_activity_3",
        type="money",
        label="Part V Current year (a) Net income (line 2a)",
    )
    if val is None:
        return no_value(evidence=[source, embedded("Current year"), embedded("(line 2a)")])
    return value(val, evidence=[source, embedded("Current year"), embedded("(line 2a)")])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_64",
    type="money",
    mode="user_entry",
)
def other_passive_activity_current_year_net_loss_3(context):
    source = embedded("Net loss")
    val = fact(
        context,
        "other_passive_activity_current_year_net_loss.other_passive_activity_3",
        type="money",
        label="Part V Current year (b) Net loss (line 2b)",
    )
    if val is None:
        return no_value(evidence=[source, embedded("Current year"), embedded("(line 2b)")])
    return value(val, evidence=[source, embedded("Current year"), embedded("(line 2b)")])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_65",
    type="money",
    mode="user_entry",
)
def other_passive_activity_prior_year_unallowed_loss_3(context):
    source = embedded("Prior years")
    val = fact(
        context,
        "other_passive_activity_prior_year_unallowed_loss.other_passive_activity_3",
        type="money",
        label="Part V Prior years (c) Unallowed loss (line 2c)",
    )
    if val is None:
        return no_value(evidence=[source, embedded("Unallowed"), embedded("loss (line 2c)")])
    return value(val, evidence=[source, embedded("Unallowed"), embedded("loss (line 2c)")])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_66",
    type="money",
    mode="calculated",
    provides="other_passive_activity_3_overall_gain",
)
def other_passive_activity_3_overall_gain(context):
    source = embedded("Overall gain or loss")
    gain_label = embedded("Gain")
    col_a_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_63", type="money")
    col_b_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_64", type="money")
    col_c_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_65", type="money")
    if col_a_raw is None and col_b_raw is None and col_c_raw is None:
        return no_value(evidence=[source, gain_label])
    col_a = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_63", type="money", blank="zero")
    col_b = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_64", type="money", blank="zero")
    col_c = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_65", type="money", blank="zero")
    loss_b = abs(col_b)
    loss_c = abs(col_c)
    net_result = col_a - loss_b - loss_c
    if net_result > dollars(0):
        return value(net_result, evidence=[source, gain_label])
    return no_value(evidence=[source, gain_label])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_67",
    type="money",
    mode="calculated",
    provides="other_passive_activity_3_overall_loss",
)
def other_passive_activity_3_overall_loss(context):
    source = embedded("Overall gain or loss")
    loss_label = embedded("Loss")
    col_a_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_63", type="money")
    col_b_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_64", type="money")
    col_c_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_65", type="money")
    if col_a_raw is None and col_b_raw is None and col_c_raw is None:
        return no_value(evidence=[source, loss_label])
    col_a = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_63", type="money", blank="zero")
    col_b = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_64", type="money", blank="zero")
    col_c = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_65", type="money", blank="zero")
    loss_b = abs(col_b)
    loss_c = abs(col_c)
    net_result = col_a - loss_b - loss_c
    if net_result < dollars(0):
        return value(-net_result, evidence=[source, loss_label])
    return no_value(evidence=[source, loss_label])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_68",
    type="text",
    mode="user_entry",
)
def other_passive_activity_description_4(context):
    source = instruction(
        "ny.source_documents.it182_2025_fill_in.section_0004",
        "Parts IV and V – Enter the name of the activity or the description and\n"
        "address of the property.",
    )
    desc = fact(
        context,
        "other_passive_activity_description.other_passive_activity_4",
        type="text",
        label="Part V Name of activity/property description and address",
    )
    if desc is None:
        return no_value(evidence=[source])
    return value(desc, evidence=[source])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_69",
    type="date",
    mode="user_entry",
)
def other_passive_activity_acquisition_date_4(context):
    source = embedded("Part V – For Part I, lines 2a, 2b, and 2c (see instructions)")
    val = fact(
        context,
        "other_passive_activity_acquisition_date.other_passive_activity_4",
        type="date",
        label="Part V Date of acquisition",
    )
    if val is None:
        return no_value(evidence=[source, embedded("Date of"), embedded("acquisition")])
    return value(val, evidence=[source, embedded("Date of"), embedded("acquisition")])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_70",
    type="date",
    mode="user_entry",
)
def other_passive_activity_sale_date_4(context):
    source = embedded("Part V – For Part I, lines 2a, 2b, and 2c (see instructions)")
    val = fact(
        context,
        "other_passive_activity_sale_date.other_passive_activity_4",
        type="date",
        label="Part V Date of sale",
    )
    if val is None:
        return no_value(evidence=[source, embedded("Date of"), embedded("sale")])
    return value(val, evidence=[source, embedded("Date of"), embedded("sale")])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_71",
    type="money",
    mode="user_entry",
)
def other_passive_activity_current_year_net_income_4(context):
    source = embedded("Net income")
    val = fact(
        context,
        "other_passive_activity_current_year_net_income.other_passive_activity_4",
        type="money",
        label="Part V Current year (a) Net income (line 2a)",
    )
    if val is None:
        return no_value(evidence=[source, embedded("Current year"), embedded("(line 2a)")])
    return value(val, evidence=[source, embedded("Current year"), embedded("(line 2a)")])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_72",
    type="money",
    mode="user_entry",
)
def other_passive_activity_current_year_net_loss_4(context):
    source = embedded("Net loss")
    val = fact(
        context,
        "other_passive_activity_current_year_net_loss.other_passive_activity_4",
        type="money",
        label="Part V Current year (b) Net loss (line 2b)",
    )
    if val is None:
        return no_value(evidence=[source, embedded("Current year"), embedded("(line 2b)")])
    return value(val, evidence=[source, embedded("Current year"), embedded("(line 2b)")])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_73",
    type="money",
    mode="user_entry",
)
def other_passive_activity_prior_year_unallowed_loss_4(context):
    source = embedded("Prior years")
    val = fact(
        context,
        "other_passive_activity_prior_year_unallowed_loss.other_passive_activity_4",
        type="money",
        label="Part V Prior years (c) Unallowed loss (line 2c)",
    )
    if val is None:
        return no_value(evidence=[source, embedded("Unallowed"), embedded("loss (line 2c)")])
    return value(val, evidence=[source, embedded("Unallowed"), embedded("loss (line 2c)")])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_74",
    type="money",
    mode="calculated",
    provides="other_passive_activity_4_overall_gain",
)
def other_passive_activity_4_overall_gain(context):
    source = embedded("Overall gain or loss")
    gain_label = embedded("Gain")
    col_a_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_71", type="money")
    col_b_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_72", type="money")
    col_c_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_73", type="money")
    if col_a_raw is None and col_b_raw is None and col_c_raw is None:
        return no_value(evidence=[source, gain_label])
    col_a = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_71", type="money", blank="zero")
    col_b = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_72", type="money", blank="zero")
    col_c = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_73", type="money", blank="zero")
    loss_b = abs(col_b)
    loss_c = abs(col_c)
    net_result = col_a - loss_b - loss_c
    if net_result > dollars(0):
        return value(net_result, evidence=[source, gain_label])
    return no_value(evidence=[source, gain_label])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_75",
    type="money",
    mode="calculated",
    provides="other_passive_activity_4_overall_loss",
)
def other_passive_activity_4_overall_loss(context):
    source = embedded("Overall gain or loss")
    loss_label = embedded("Loss")
    col_a_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_71", type="money")
    col_b_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_72", type="money")
    col_c_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_73", type="money")
    if col_a_raw is None and col_b_raw is None and col_c_raw is None:
        return no_value(evidence=[source, loss_label])
    col_a = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_71", type="money", blank="zero")
    col_b = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_72", type="money", blank="zero")
    col_c = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_73", type="money", blank="zero")
    loss_b = abs(col_b)
    loss_c = abs(col_c)
    net_result = col_a - loss_b - loss_c
    if net_result < dollars(0):
        return value(-net_result, evidence=[source, loss_label])
    return no_value(evidence=[source, loss_label])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_76",
    type="text",
    mode="user_entry",
)
def other_passive_activity_description_5(context):
    source = instruction(
        "ny.source_documents.it182_2025_fill_in.section_0004",
        "Parts IV and V – Enter the name of the activity or the description and\n"
        "address of the property.",
    )
    desc = fact(
        context,
        "other_passive_activity_description.other_passive_activity_5",
        type="text",
        label="Part V Name of activity/property description and address",
    )
    if desc is None:
        return no_value(evidence=[source])
    return value(desc, evidence=[source])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_77",
    type="date",
    mode="user_entry",
)
def other_passive_activity_acquisition_date_5(context):
    source = embedded("Part V – For Part I, lines 2a, 2b, and 2c (see instructions)")
    val = fact(
        context,
        "other_passive_activity_acquisition_date.other_passive_activity_5",
        type="date",
        label="Part V Date of acquisition",
    )
    if val is None:
        return no_value(evidence=[source, embedded("Date of"), embedded("acquisition")])
    return value(val, evidence=[source, embedded("Date of"), embedded("acquisition")])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_78",
    type="date",
    mode="user_entry",
)
def other_passive_activity_sale_date_5(context):
    source = embedded("Part V – For Part I, lines 2a, 2b, and 2c (see instructions)")
    val = fact(
        context,
        "other_passive_activity_sale_date.other_passive_activity_5",
        type="date",
        label="Part V Date of sale",
    )
    if val is None:
        return no_value(evidence=[source, embedded("Date of"), embedded("sale")])
    return value(val, evidence=[source, embedded("Date of"), embedded("sale")])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_79",
    type="money",
    mode="user_entry",
)
def other_passive_activity_current_year_net_income_5(context):
    source = embedded("Net income")
    val = fact(
        context,
        "other_passive_activity_current_year_net_income.other_passive_activity_5",
        type="money",
        label="Part V Current year (a) Net income (line 2a)",
    )
    if val is None:
        return no_value(evidence=[source, embedded("Current year"), embedded("(line 2a)")])
    return value(val, evidence=[source, embedded("Current year"), embedded("(line 2a)")])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_80",
    type="money",
    mode="user_entry",
)
def other_passive_activity_current_year_net_loss_5(context):
    source = embedded("Net loss")
    val = fact(
        context,
        "other_passive_activity_current_year_net_loss.other_passive_activity_5",
        type="money",
        label="Part V Current year (b) Net loss (line 2b)",
    )
    if val is None:
        return no_value(evidence=[source, embedded("Current year"), embedded("(line 2b)")])
    return value(val, evidence=[source, embedded("Current year"), embedded("(line 2b)")])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_81",
    type="money",
    mode="user_entry",
)
def other_passive_activity_prior_year_unallowed_loss_5(context):
    source = embedded("Prior years")
    val = fact(
        context,
        "other_passive_activity_prior_year_unallowed_loss.other_passive_activity_5",
        type="money",
        label="Part V Prior years (c) Unallowed loss (line 2c)",
    )
    if val is None:
        return no_value(evidence=[source, embedded("Unallowed"), embedded("loss (line 2c)")])
    return value(val, evidence=[source, embedded("Unallowed"), embedded("loss (line 2c)")])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_82",
    type="money",
    mode="calculated",
    provides="other_passive_activity_5_overall_gain",
)
def other_passive_activity_5_overall_gain(context):
    source = embedded("Overall gain or loss")
    gain_label = embedded("Gain")
    col_a_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_79", type="money")
    col_b_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_80", type="money")
    col_c_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_81", type="money")
    if col_a_raw is None and col_b_raw is None and col_c_raw is None:
        return no_value(evidence=[source, gain_label])
    col_a = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_79", type="money", blank="zero")
    col_b = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_80", type="money", blank="zero")
    col_c = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_81", type="money", blank="zero")
    loss_b = abs(col_b)
    loss_c = abs(col_c)
    net_result = col_a - loss_b - loss_c
    if net_result > dollars(0):
        return value(net_result, evidence=[source, gain_label])
    return no_value(evidence=[source, gain_label])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_83",
    type="money",
    mode="calculated",
    provides="other_passive_activity_5_overall_loss",
)
def other_passive_activity_5_overall_loss(context):
    source = embedded("Overall gain or loss")
    loss_label = embedded("Loss")
    col_a_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_79", type="money")
    col_b_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_80", type="money")
    col_c_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_81", type="money")
    if col_a_raw is None and col_b_raw is None and col_c_raw is None:
        return no_value(evidence=[source, loss_label])
    col_a = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_79", type="money", blank="zero")
    col_b = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_80", type="money", blank="zero")
    col_c = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_81", type="money", blank="zero")
    loss_b = abs(col_b)
    loss_c = abs(col_c)
    net_result = col_a - loss_b - loss_c
    if net_result < dollars(0):
        return value(-net_result, evidence=[source, loss_label])
    return no_value(evidence=[source, loss_label])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_84",
    type="money",
    mode="calculated",
    provides="other_passive_activity_total_net_income",
)
def other_passive_activity_total_net_income(context):
    source = embedded("Totals. Enter on Part I, lines 2a, 2b, and 2c....................")
    act_1_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_47", type="money")
    act_2_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_55", type="money")
    act_3_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_63", type="money")
    act_4_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_71", type="money")
    act_5_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_79", type="money")
    if (
        act_1_raw is None
        and act_2_raw is None
        and act_3_raw is None
        and act_4_raw is None
        and act_5_raw is None
    ):
        return no_value(evidence=[source])
    act_1 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_47", type="money", blank="zero")
    act_2 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_55", type="money", blank="zero")
    act_3 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_63", type="money", blank="zero")
    act_4 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_71", type="money", blank="zero")
    act_5 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_79", type="money", blank="zero")
    total = act_1 + act_2 + act_3 + act_4 + act_5
    return value(total, evidence=[source])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_85",
    type="money",
    mode="calculated",
    provides="other_passive_activity_total_net_loss",
)
def other_passive_activity_total_net_loss(context):
    source = embedded("Totals. Enter on Part I, lines 2a, 2b, and 2c....................")
    act_1_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_48", type="money")
    act_2_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_56", type="money")
    act_3_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_64", type="money")
    act_4_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_72", type="money")
    act_5_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_80", type="money")
    if (
        act_1_raw is None
        and act_2_raw is None
        and act_3_raw is None
        and act_4_raw is None
        and act_5_raw is None
    ):
        return no_value(evidence=[source])
    act_1 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_48", type="money", blank="zero")
    act_2 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_56", type="money", blank="zero")
    act_3 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_64", type="money", blank="zero")
    act_4 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_72", type="money", blank="zero")
    act_5 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_80", type="money", blank="zero")
    total_loss = abs(act_1) + abs(act_2) + abs(act_3) + abs(act_4) + abs(act_5)
    return value(dollars(0) - total_loss, evidence=[source])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_86",
    type="money",
    mode="calculated",
    provides="other_passive_activity_total_prior_year_unallowed_loss",
)
def other_passive_activity_total_prior_year_unallowed_loss(context):
    source = embedded("Totals. Enter on Part I, lines 2a, 2b, and 2c....................")
    act_1_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_49", type="money")
    act_2_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_57", type="money")
    act_3_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_65", type="money")
    act_4_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_73", type="money")
    act_5_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_81", type="money")
    if (
        act_1_raw is None
        and act_2_raw is None
        and act_3_raw is None
        and act_4_raw is None
        and act_5_raw is None
    ):
        return no_value(evidence=[source])
    act_1 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_49", type="money", blank="zero")
    act_2 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_57", type="money", blank="zero")
    act_3 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_65", type="money", blank="zero")
    act_4 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_73", type="money", blank="zero")
    act_5 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_81", type="money", blank="zero")
    total_unallowed = abs(act_1) + abs(act_2) + abs(act_3) + abs(act_4) + abs(act_5)
    return value(dollars(0) - total_unallowed, evidence=[source])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_87",
    type="text",
    mode="user_entry",
)
def special_allowance_activity_description_1(context):
    source = embedded("Part VI – Use this Part if an amount is shown on Part II, line 9 (see instructions)")
    desc = fact(
        context,
        "special_allowance_activity_description.special_allowance_activity_1",
        type="text",
        label="Part VI Name of activity/property description and address",
    )
    if desc is None:
        return no_value(evidence=[source])
    return value(desc, evidence=[source])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_88",
    type="text",
    mode="user_entry",
)
def special_allowance_activity_form_or_schedule_1(context):
    source_form = embedded("Form or schedule")
    source_line = embedded("and line number")
    source_report = embedded("to be reported on")
    val = fact(
        context,
        "special_allowance_activity_form_or_schedule.special_allowance_activity_1",
        type="text",
        label="Part VI Form or schedule and line number to be reported on",
    )
    if val is None:
        return no_value(evidence=[source_form, source_line, source_report])
    return value(val, evidence=[source_form, source_line, source_report])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_89",
    type="money",
    mode="user_entry",
)
def special_allowance_activity_loss_1(context):
    source_a = embedded("(a)")
    source_loss = embedded("Loss")
    val = fact(
        context,
        "special_allowance_activity_loss.special_allowance_activity_1",
        type="money",
        label="Part VI (a) Loss",
    )
    if val is None:
        return no_value(evidence=[source_a, source_loss])
    return value(val, evidence=[source_a, source_loss])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_90",
    type="rate",
    mode="calculated",
    provides="special_allowance_activity_1_ratio",
)
def special_allowance_activity_1_ratio(context):
    source_b = embedded("(b)")
    source_ratio = embedded("Ratio")
    loss_1 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_89", type="money")
    if loss_1 is None:
        return no_value(evidence=[source_b, source_ratio])
    loss_1_val = abs(loss_1)
    if loss_1_val == dollars(0):
        return no_value(evidence=[source_b, source_ratio])
    loss_2 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_95", type="money", blank="zero")
    loss_3 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_101", type="money", blank="zero")
    loss_4 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_107", type="money", blank="zero")
    total_loss = loss_1_val + abs(loss_2) + abs(loss_3) + abs(loss_4)
    if total_loss == dollars(0):
        return no_value(evidence=[source_b, source_ratio])
    return value(loss_1_val / total_loss, evidence=[source_b, source_ratio])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_91",
    type="money",
    mode="calculated",
    provides="special_allowance_activity_1_special_allowance",
)
def special_allowance_activity_1_special_allowance(context):
    source_c = embedded("(c)")
    source_special = embedded("Special")
    source_allowance = embedded("Allowance")
    ratio = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_90", type="rate")
    line_9 = field(context, "ny.source_documents.it182_2025_fill_in.page_1.field_17", type="money")
    if ratio is None or line_9 is None:
        return no_value(evidence=[source_c, source_special, source_allowance])
    return value(round_dollars(line_9 * ratio), evidence=[source_c, source_special, source_allowance])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_92",
    type="money",
    mode="calculated",
    provides="special_allowance_activity_1_remaining_loss",
)
def special_allowance_activity_1_remaining_loss(context):
    source_d = embedded("(d)")
    source_sub = embedded("Subtract column (c)")
    source_from = embedded("from column (a)")
    col_a = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_89", type="money")
    col_c = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_91", type="money")
    if col_a is None or col_c is None:
        return no_value(evidence=[source_d, source_sub, source_from])
    remaining = max(dollars(0), abs(col_a) - col_c)
    return value(remaining, evidence=[source_d, source_sub, source_from])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_93",
    type="text",
    mode="user_entry",
)
def special_allowance_activity_description_2(context):
    source = embedded("Part VI – Use this Part if an amount is shown on Part II, line 9 (see instructions)")
    desc = fact(
        context,
        "special_allowance_activity_description.special_allowance_activity_2",
        type="text",
        label="Part VI Name of activity/property description and address",
    )
    if desc is None:
        return no_value(evidence=[source])
    return value(desc, evidence=[source])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_94",
    type="text",
    mode="user_entry",
)
def special_allowance_activity_form_or_schedule_2(context):
    source_form = embedded("Form or schedule")
    source_line = embedded("and line number")
    source_report = embedded("to be reported on")
    val = fact(
        context,
        "special_allowance_activity_form_or_schedule.special_allowance_activity_2",
        type="text",
        label="Part VI Form or schedule and line number to be reported on",
    )
    if val is None:
        return no_value(evidence=[source_form, source_line, source_report])
    return value(val, evidence=[source_form, source_line, source_report])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_95",
    type="money",
    mode="user_entry",
)
def special_allowance_activity_loss_2(context):
    source_a = embedded("(a)")
    source_loss = embedded("Loss")
    val = fact(
        context,
        "special_allowance_activity_loss.special_allowance_activity_2",
        type="money",
        label="Part VI (a) Loss",
    )
    if val is None:
        return no_value(evidence=[source_a, source_loss])
    return value(val, evidence=[source_a, source_loss])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_96",
    type="rate",
    mode="calculated",
    provides="special_allowance_activity_2_ratio",
)
def special_allowance_activity_2_ratio(context):
    source_b = embedded("(b)")
    source_ratio = embedded("Ratio")
    loss_2 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_95", type="money")
    if loss_2 is None:
        return no_value(evidence=[source_b, source_ratio])
    loss_2_val = abs(loss_2)
    if loss_2_val == dollars(0):
        return no_value(evidence=[source_b, source_ratio])
    loss_1 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_89", type="money", blank="zero")
    loss_3 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_101", type="money", blank="zero")
    loss_4 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_107", type="money", blank="zero")
    total_loss = abs(loss_1) + loss_2_val + abs(loss_3) + abs(loss_4)
    if total_loss == dollars(0):
        return no_value(evidence=[source_b, source_ratio])
    return value(loss_2_val / total_loss, evidence=[source_b, source_ratio])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_97",
    type="money",
    mode="calculated",
    provides="special_allowance_activity_2_special_allowance",
)
def special_allowance_activity_2_special_allowance(context):
    source_c = embedded("(c)")
    source_special = embedded("Special")
    source_allowance = embedded("Allowance")
    ratio = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_96", type="rate")
    line_9 = field(context, "ny.source_documents.it182_2025_fill_in.page_1.field_17", type="money")
    if ratio is None or line_9 is None:
        return no_value(evidence=[source_c, source_special, source_allowance])
    return value(round_dollars(line_9 * ratio), evidence=[source_c, source_special, source_allowance])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_98",
    type="money",
    mode="calculated",
    provides="special_allowance_activity_2_remaining_loss",
)
def special_allowance_activity_2_remaining_loss(context):
    source_d = embedded("(d)")
    source_sub = embedded("Subtract column (c)")
    source_from = embedded("from column (a)")
    col_a = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_95", type="money")
    col_c = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_97", type="money")
    if col_a is None or col_c is None:
        return no_value(evidence=[source_d, source_sub, source_from])
    remaining = max(dollars(0), abs(col_a) - col_c)
    return value(remaining, evidence=[source_d, source_sub, source_from])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_99",
    type="text",
    mode="user_entry",
)
def special_allowance_activity_description_3(context):
    source = embedded("Part VI – Use this Part if an amount is shown on Part II, line 9 (see instructions)")
    desc = fact(
        context,
        "special_allowance_activity_description.special_allowance_activity_3",
        type="text",
        label="Part VI Name of activity/property description and address",
    )
    if desc is None:
        return no_value(evidence=[source])
    return value(desc, evidence=[source])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_100",
    type="text",
    mode="user_entry",
)
def special_allowance_activity_form_or_schedule_3(context):
    source_form = embedded("Form or schedule")
    source_line = embedded("and line number")
    source_report = embedded("to be reported on")
    val = fact(
        context,
        "special_allowance_activity_form_or_schedule.special_allowance_activity_3",
        type="text",
        label="Part VI Form or schedule and line number to be reported on",
    )
    if val is None:
        return no_value(evidence=[source_form, source_line, source_report])
    return value(val, evidence=[source_form, source_line, source_report])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_101",
    type="money",
    mode="user_entry",
)
def special_allowance_activity_loss_3(context):
    source_a = embedded("(a)")
    source_loss = embedded("Loss")
    val = fact(
        context,
        "special_allowance_activity_loss.special_allowance_activity_3",
        type="money",
        label="Part VI (a) Loss",
    )
    if val is None:
        return no_value(evidence=[source_a, source_loss])
    return value(val, evidence=[source_a, source_loss])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_102",
    type="rate",
    mode="calculated",
    provides="special_allowance_activity_3_ratio",
)
def special_allowance_activity_3_ratio(context):
    source_b = embedded("(b)")
    source_ratio = embedded("Ratio")
    loss_3 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_101", type="money")
    if loss_3 is None:
        return no_value(evidence=[source_b, source_ratio])
    loss_3_val = abs(loss_3)
    if loss_3_val == dollars(0):
        return no_value(evidence=[source_b, source_ratio])
    loss_1 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_89", type="money", blank="zero")
    loss_2 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_95", type="money", blank="zero")
    loss_4 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_107", type="money", blank="zero")
    total_loss = abs(loss_1) + abs(loss_2) + loss_3_val + abs(loss_4)
    if total_loss == dollars(0):
        return no_value(evidence=[source_b, source_ratio])
    return value(loss_3_val / total_loss, evidence=[source_b, source_ratio])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_103",
    type="money",
    mode="calculated",
    provides="special_allowance_activity_3_special_allowance",
)
def special_allowance_activity_3_special_allowance(context):
    source_c = embedded("(c)")
    source_special = embedded("Special")
    source_allowance = embedded("Allowance")
    ratio = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_102", type="rate")
    line_9 = field(context, "ny.source_documents.it182_2025_fill_in.page_1.field_17", type="money")
    if ratio is None or line_9 is None:
        return no_value(evidence=[source_c, source_special, source_allowance])
    return value(round_dollars(line_9 * ratio), evidence=[source_c, source_special, source_allowance])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_104",
    type="money",
    mode="calculated",
    provides="special_allowance_activity_3_remaining_loss",
)
def special_allowance_activity_3_remaining_loss(context):
    source_d = embedded("(d)")
    source_sub = embedded("Subtract column (c)")
    source_from = embedded("from column (a)")
    col_a = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_101", type="money")
    col_c = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_103", type="money")
    if col_a is None or col_c is None:
        return no_value(evidence=[source_d, source_sub, source_from])
    remaining = max(dollars(0), abs(col_a) - col_c)
    return value(remaining, evidence=[source_d, source_sub, source_from])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_105",
    type="text",
    mode="user_entry",
)
def special_allowance_activity_description_4(context):
    source = embedded("Name of activity/property")
    source_desc = embedded("description and address")
    desc = fact(
        context,
        "special_allowance_activity_description.special_allowance_activity_4",
        type="text",
        label="Part VI Name of activity/property description and address",
    )
    if desc is None:
        return no_value(evidence=[source, source_desc])
    return value(desc, evidence=[source, source_desc])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_106",
    type="text",
    mode="user_entry",
)
def special_allowance_activity_form_or_schedule_4(context):
    source_form = embedded("Form or schedule")
    source_line = embedded("and line number")
    source_report = embedded("to be reported on")
    val = fact(
        context,
        "special_allowance_activity_form_or_schedule.special_allowance_activity_4",
        type="text",
        label="Part VI Form or schedule and line number to be reported on",
    )
    if val is None:
        return no_value(evidence=[source_form, source_line, source_report])
    return value(val, evidence=[source_form, source_line, source_report])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_107",
    type="money",
    mode="user_entry",
)
def special_allowance_activity_loss_4(context):
    source_a = embedded("(a)")
    source_loss = embedded("Loss")
    val = fact(
        context,
        "special_allowance_activity_loss.special_allowance_activity_4",
        type="money",
        label="Part VI (a) Loss",
    )
    if val is None:
        return no_value(evidence=[source_a, source_loss])
    return value(val, evidence=[source_a, source_loss])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_108",
    type="rate",
    mode="calculated",
    provides="special_allowance_activity_4_ratio",
)
def special_allowance_activity_4_ratio(context):
    source_b = embedded("(b)")
    source_ratio = embedded("Ratio")
    loss_4 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_107", type="money")
    if loss_4 is None:
        return no_value(evidence=[source_b, source_ratio])
    loss_4_val = abs(loss_4)
    if loss_4_val == dollars(0):
        return no_value(evidence=[source_b, source_ratio])
    loss_1 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_89", type="money", blank="zero")
    loss_2 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_95", type="money", blank="zero")
    loss_3 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_101", type="money", blank="zero")
    total_loss = abs(loss_1) + abs(loss_2) + abs(loss_3) + loss_4_val
    if total_loss == dollars(0):
        return no_value(evidence=[source_b, source_ratio])
    return value(loss_4_val / total_loss, evidence=[source_b, source_ratio])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_109",
    type="money",
    mode="calculated",
    provides="special_allowance_activity_4_special_allowance",
)
def special_allowance_activity_4_special_allowance(context):
    source_c = embedded("(c)")
    source_special = embedded("Special")
    source_allowance = embedded("Allowance")
    ratio = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_108", type="rate")
    line_9 = field(context, "ny.source_documents.it182_2025_fill_in.page_1.field_17", type="money")
    if ratio is None or line_9 is None:
        return no_value(evidence=[source_c, source_special, source_allowance])
    return value(round_dollars(line_9 * ratio), evidence=[source_c, source_special, source_allowance])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_110",
    type="money",
    mode="calculated",
    provides="special_allowance_activity_4_remaining_loss",
)
def special_allowance_activity_4_remaining_loss(context):
    source_d = embedded("(d)")
    source_sub = embedded("Subtract column (c)")
    source_from = embedded("from column (a)")
    col_a = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_107", type="money")
    col_c = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_109", type="money")
    if col_a is None or col_c is None:
        return no_value(evidence=[source_d, source_sub, source_from])
    remaining = max(dollars(0), abs(col_a) - col_c)
    return value(remaining, evidence=[source_d, source_sub, source_from])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_111",
    type="money",
    mode="calculated",
    provides="special_allowance_total_loss",
)
def special_allowance_total_loss(context):
    source_totals = embedded("Totals...................................................................................")
    source_a = embedded("(a)")
    source_loss = embedded("Loss")
    act_1_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_89", type="money")
    act_2_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_95", type="money")
    act_3_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_101", type="money")
    act_4_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_107", type="money")
    if (
        act_1_raw is None
        and act_2_raw is None
        and act_3_raw is None
        and act_4_raw is None
    ):
        return no_value(evidence=[source_totals, source_a, source_loss])
    act_1 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_89", type="money", blank="zero")
    act_2 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_95", type="money", blank="zero")
    act_3 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_101", type="money", blank="zero")
    act_4 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_107", type="money", blank="zero")
    total_loss = abs(act_1) + abs(act_2) + abs(act_3) + abs(act_4)
    return value(total_loss, evidence=[source_totals, source_a, source_loss])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_112",
    type="money",
    mode="calculated",
    provides="special_allowance_total_special_allowance",
)
def special_allowance_total_special_allowance(context):
    source_totals = embedded("Totals...................................................................................")
    source_c = embedded("(c)")
    source_special = embedded("Special")
    source_allowance = embedded("Allowance")
    act_1_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_91", type="money")
    act_2_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_97", type="money")
    act_3_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_103", type="money")
    act_4_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_109", type="money")
    if (
        act_1_raw is None
        and act_2_raw is None
        and act_3_raw is None
        and act_4_raw is None
    ):
        return no_value(evidence=[source_totals, source_c, source_special, source_allowance])
    act_1 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_91", type="money", blank="zero")
    act_2 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_97", type="money", blank="zero")
    act_3 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_103", type="money", blank="zero")
    act_4 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_109", type="money", blank="zero")
    total_special = act_1 + act_2 + act_3 + act_4
    return value(total_special, evidence=[source_totals, source_c, source_special, source_allowance])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_113",
    type="money",
    mode="calculated",
    provides="special_allowance_total_remaining_loss",
)
def special_allowance_total_remaining_loss(context):
    source_totals = embedded("Totals...................................................................................")
    source_d = embedded("(d)")
    source_sub = embedded("Subtract column (c)")
    source_from = embedded("from column (a)")
    col_a_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_111", type="money")
    col_c_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_112", type="money")
    if col_a_raw is None and col_c_raw is None:
        return no_value(evidence=[source_totals, source_d, source_sub, source_from])
    col_a = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_111", type="money", blank="zero")
    col_c = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_112", type="money", blank="zero")
    remaining = max(dollars(0), col_a - col_c)
    return value(remaining, evidence=[source_totals, source_d, source_sub, source_from])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_114",
    type="text",
    mode="user_entry",
)
def unallowed_loss_activity_description_1(context):
    source = embedded("Part VII – Allocation of unallowed losses (see instructions)")
    name_label = embedded("Name of activity/property")
    desc_label = embedded("description and address")
    desc = fact(
        context,
        "unallowed_loss_activity_description.unallowed_loss_activity_1",
        type="text",
        label="Part VII Name of activity/property description and address",
    )
    if desc is None:
        return no_value(evidence=[source, name_label, desc_label])
    return value(desc, evidence=[source, name_label, desc_label])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_115",
    type="text",
    mode="user_entry",
)
def unallowed_loss_activity_form_or_schedule_1(context):
    source_part = embedded("Part VII – Allocation of unallowed losses (see instructions)")
    source_form = embedded("Form or schedule")
    source_line = embedded("and line number")
    source_report = embedded("to be reported on")
    val = fact(
        context,
        "unallowed_loss_activity_form_or_schedule.unallowed_loss_activity_1",
        type="text",
        label="Part VII Form or schedule and line number to be reported on",
    )
    if val is None:
        return no_value(evidence=[source_part, source_form, source_line, source_report])
    return value(val, evidence=[source_part, source_form, source_line, source_report])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_116",
    type="money",
    mode="user_entry",
)
def unallowed_loss_activity_loss_1(context):
    source_part = embedded("Part VII – Allocation of unallowed losses (see instructions)")
    source_a = embedded("(a)")
    source_loss = embedded("Loss")
    val = fact(
        context,
        "unallowed_loss_activity_loss.unallowed_loss_activity_1",
        type="money",
        label="Part VII (a) Loss",
    )
    if val is None:
        return no_value(evidence=[source_part, source_a, source_loss])
    return value(val, evidence=[source_part, source_a, source_loss])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_117",
    type="rate",
    mode="calculated",
    provides="unallowed_loss_activity_1_ratio",
)
def unallowed_loss_activity_1_ratio(context):
    source_part = embedded("Part VII – Allocation of unallowed losses (see instructions)")
    source_b = embedded("(b)")
    source_ratio = embedded("Ratio")
    loss_1 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_116", type="money")
    if loss_1 is None:
        return no_value(evidence=[source_part, source_b, source_ratio])
    loss_1_val = abs(loss_1)
    if loss_1_val == dollars(0):
        return no_value(evidence=[source_part, source_b, source_ratio])
    loss_2 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_121", type="money", blank="zero")
    loss_3 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_126", type="money", blank="zero")
    loss_4 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_131", type="money", blank="zero")
    total_loss = loss_1_val + abs(loss_2) + abs(loss_3) + abs(loss_4)
    if total_loss == dollars(0):
        return no_value(evidence=[source_part, source_b, source_ratio])
    return value(loss_1_val / total_loss, evidence=[source_part, source_b, source_ratio])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_118",
    type="money",
    mode="calculated",
    provides="unallowed_loss_activity_1_unallowed_loss",
)
def unallowed_loss_activity_1_unallowed_loss(context):
    source_part = embedded("Part VII – Allocation of unallowed losses (see instructions)")
    source_c = embedded("(c)")
    source_unallowed = embedded("Unallowed")
    source_loss = embedded("loss")
    line_3 = field(context, "ny.source_documents.it182_2025_fill_in.page_1.field_11", type="money")
    ratio = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_117", type="rate")
    if line_3 is None or ratio is None:
        return no_value(evidence=[source_part, source_c, source_unallowed, source_loss])
    if line_3 >= dollars(0):
        return no_value(evidence=[source_part, source_c, source_unallowed, source_loss])
    line_9 = field(context, "ny.source_documents.it182_2025_fill_in.page_1.field_17", type="money", blank="zero")
    net_loss = -line_3
    unallowed_total = max(dollars(0), net_loss - line_9)
    return value(round_dollars(unallowed_total * ratio), evidence=[source_part, source_c, source_unallowed, source_loss])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_119",
    type="text",
    mode="user_entry",
)
def unallowed_loss_activity_description_2(context):
    source_part = embedded("Part VII – Allocation of unallowed losses (see instructions)")
    source_name = embedded("Name of activity/property")
    source_desc = embedded("description and address")
    desc = fact(
        context,
        "unallowed_loss_activity_description.unallowed_loss_activity_2",
        type="text",
        label="Part VII Name of activity/property description and address",
    )
    if desc is None:
        return no_value(evidence=[source_part, source_name, source_desc])
    return value(desc, evidence=[source_part, source_name, source_desc])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_120",
    type="text",
    mode="user_entry",
)
def unallowed_loss_activity_form_or_schedule_2(context):
    source_part = embedded("Part VII – Allocation of unallowed losses (see instructions)")
    source_form = embedded("Form or schedule")
    source_line = embedded("and line number")
    source_report = embedded("to be reported on")
    val = fact(
        context,
        "unallowed_loss_activity_form_or_schedule.unallowed_loss_activity_2",
        type="text",
        label="Part VII Form or schedule and line number to be reported on",
    )
    if val is None:
        return no_value(evidence=[source_part, source_form, source_line, source_report])
    return value(val, evidence=[source_part, source_form, source_line, source_report])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_121",
    type="money",
    mode="user_entry",
)
def unallowed_loss_activity_loss_2(context):
    source_part = embedded("Part VII – Allocation of unallowed losses (see instructions)")
    source_a = embedded("(a)")
    source_loss = embedded("Loss")
    val = fact(
        context,
        "unallowed_loss_activity_loss.unallowed_loss_activity_2",
        type="money",
        label="Part VII (a) Loss",
    )
    if val is None:
        return no_value(evidence=[source_part, source_a, source_loss])
    return value(val, evidence=[source_part, source_a, source_loss])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_122",
    type="rate",
    mode="calculated",
    provides="unallowed_loss_activity_2_ratio",
)
def unallowed_loss_activity_2_ratio(context):
    source_part = embedded("Part VII – Allocation of unallowed losses (see instructions)")
    source_b = embedded("(b)")
    source_ratio = embedded("Ratio")
    loss_2 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_121", type="money")
    if loss_2 is None:
        return no_value(evidence=[source_part, source_b, source_ratio])
    loss_2_val = abs(loss_2)
    if loss_2_val == dollars(0):
        return no_value(evidence=[source_part, source_b, source_ratio])
    loss_1 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_116", type="money", blank="zero")
    loss_3 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_126", type="money", blank="zero")
    loss_4 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_131", type="money", blank="zero")
    total_loss = abs(loss_1) + loss_2_val + abs(loss_3) + abs(loss_4)
    if total_loss == dollars(0):
        return no_value(evidence=[source_part, source_b, source_ratio])
    return value(loss_2_val / total_loss, evidence=[source_part, source_b, source_ratio])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_123",
    type="money",
    mode="calculated",
    provides="unallowed_loss_activity_2_unallowed_loss",
)
def unallowed_loss_activity_2_unallowed_loss(context):
    source_part = embedded("Part VII – Allocation of unallowed losses (see instructions)")
    source_c = embedded("(c)")
    source_unallowed = embedded("Unallowed")
    source_loss = embedded("loss")
    line_3 = field(context, "ny.source_documents.it182_2025_fill_in.page_1.field_11", type="money")
    ratio = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_122", type="rate")
    if line_3 is None or ratio is None:
        return no_value(evidence=[source_part, source_c, source_unallowed, source_loss])
    if line_3 >= dollars(0):
        return no_value(evidence=[source_part, source_c, source_unallowed, source_loss])
    line_9 = field(context, "ny.source_documents.it182_2025_fill_in.page_1.field_17", type="money", blank="zero")
    net_loss = -line_3
    unallowed_total = max(dollars(0), net_loss - line_9)
    return value(round_dollars(unallowed_total * ratio), evidence=[source_part, source_c, source_unallowed, source_loss])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_124",
    type="text",
    mode="user_entry",
)
def unallowed_loss_activity_description_3(context):
    source_part = embedded("Part VII – Allocation of unallowed losses (see instructions)")
    source_name = embedded("Name of activity/property")
    source_desc = embedded("description and address")
    desc = fact(
        context,
        "unallowed_loss_activity_description.unallowed_loss_activity_3",
        type="text",
        label="Part VII Name of activity/property description and address",
    )
    if desc is None:
        return no_value(evidence=[source_part, source_name, source_desc])
    return value(desc, evidence=[source_part, source_name, source_desc])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_125",
    type="text",
    mode="user_entry",
)
def unallowed_loss_activity_form_or_schedule_3(context):
    source_part = embedded("Part VII – Allocation of unallowed losses (see instructions)")
    source_form = embedded("Form or schedule")
    source_line = embedded("and line number")
    source_report = embedded("to be reported on")
    val = fact(
        context,
        "unallowed_loss_activity_form_or_schedule.unallowed_loss_activity_3",
        type="text",
        label="Part VII Form or schedule and line number to be reported on",
    )
    if val is None:
        return no_value(evidence=[source_part, source_form, source_line, source_report])
    return value(val, evidence=[source_part, source_form, source_line, source_report])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_126",
    type="money",
    mode="user_entry",
)
def unallowed_loss_activity_loss_3(context):
    source_part = embedded("Part VII – Allocation of unallowed losses (see instructions)")
    source_a = embedded("(a)")
    source_loss = embedded("Loss")
    val = fact(
        context,
        "unallowed_loss_activity_loss.unallowed_loss_activity_3",
        type="money",
        label="Part VII (a) Loss",
    )
    if val is None:
        return no_value(evidence=[source_part, source_a, source_loss])
    return value(val, evidence=[source_part, source_a, source_loss])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_127",
    type="rate",
    mode="calculated",
    provides="unallowed_loss_activity_3_ratio",
)
def unallowed_loss_activity_3_ratio(context):
    source_part = embedded("Part VII – Allocation of unallowed losses (see instructions)")
    source_b = embedded("(b)")
    source_ratio = embedded("Ratio")
    loss_3 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_126", type="money")
    if loss_3 is None:
        return no_value(evidence=[source_part, source_b, source_ratio])
    loss_3_val = abs(loss_3)
    if loss_3_val == dollars(0):
        return no_value(evidence=[source_part, source_b, source_ratio])
    loss_1 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_116", type="money", blank="zero")
    loss_2 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_121", type="money", blank="zero")
    loss_4 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_131", type="money", blank="zero")
    total_loss = abs(loss_1) + abs(loss_2) + loss_3_val + abs(loss_4)
    if total_loss == dollars(0):
        return no_value(evidence=[source_part, source_b, source_ratio])
    return value(loss_3_val / total_loss, evidence=[source_part, source_b, source_ratio])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_128",
    type="money",
    mode="calculated",
    provides="unallowed_loss_activity_3_unallowed_loss",
)
def unallowed_loss_activity_3_unallowed_loss(context):
    source_part = embedded("Part VII – Allocation of unallowed losses (see instructions)")
    source_c = embedded("(c)")
    source_unallowed = embedded("Unallowed")
    source_loss = embedded("loss")
    line_3 = field(context, "ny.source_documents.it182_2025_fill_in.page_1.field_11", type="money")
    ratio = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_127", type="rate")
    if line_3 is None or ratio is None:
        return no_value(evidence=[source_part, source_c, source_unallowed, source_loss])
    if line_3 >= dollars(0):
        return no_value(evidence=[source_part, source_c, source_unallowed, source_loss])
    line_9 = field(context, "ny.source_documents.it182_2025_fill_in.page_1.field_17", type="money", blank="zero")
    net_loss = -line_3
    unallowed_total = max(dollars(0), net_loss - line_9)
    return value(round_dollars(unallowed_total * ratio), evidence=[source_part, source_c, source_unallowed, source_loss])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_129",
    type="text",
    mode="user_entry",
)
def unallowed_loss_activity_description_4(context):
    source_part = embedded("Part VII – Allocation of unallowed losses (see instructions)")
    source_name = embedded("Name of activity/property")
    source_desc = embedded("description and address")
    desc = fact(
        context,
        "unallowed_loss_activity_description.unallowed_loss_activity_4",
        type="text",
        label="Part VII Name of activity/property description and address",
    )
    if desc is None:
        return no_value(evidence=[source_part, source_name, source_desc])
    return value(desc, evidence=[source_part, source_name, source_desc])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_130",
    type="text",
    mode="user_entry",
)
def unallowed_loss_activity_form_or_schedule_4(context):
    source_part = embedded("Part VII – Allocation of unallowed losses (see instructions)")
    source_form = embedded("Form or schedule")
    source_line = embedded("and line number")
    source_report = embedded("to be reported on")
    val = fact(
        context,
        "unallowed_loss_activity_form_or_schedule.unallowed_loss_activity_4",
        type="text",
        label="Part VII Form or schedule and line number to be reported on",
    )
    if val is None:
        return no_value(evidence=[source_part, source_form, source_line, source_report])
    return value(val, evidence=[source_part, source_form, source_line, source_report])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_131",
    type="money",
    mode="user_entry",
)
def unallowed_loss_activity_loss_4(context):
    source_part = embedded("Part VII – Allocation of unallowed losses (see instructions)")
    source_a = embedded("(a)")
    source_loss = embedded("Loss")
    val = fact(
        context,
        "unallowed_loss_activity_loss.unallowed_loss_activity_4",
        type="money",
        label="Part VII (a) Loss",
    )
    if val is None:
        return no_value(evidence=[source_part, source_a, source_loss])
    return value(val, evidence=[source_part, source_a, source_loss])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_132",
    type="rate",
    mode="calculated",
    provides="unallowed_loss_activity_4_ratio",
)
def unallowed_loss_activity_4_ratio(context):
    source_part = embedded("Part VII – Allocation of unallowed losses (see instructions)")
    source_b = embedded("(b)")
    source_ratio = embedded("Ratio")
    loss_4 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_131", type="money")
    if loss_4 is None:
        return no_value(evidence=[source_part, source_b, source_ratio])
    loss_4_val = abs(loss_4)
    if loss_4_val == dollars(0):
        return no_value(evidence=[source_part, source_b, source_ratio])
    loss_1 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_116", type="money", blank="zero")
    loss_2 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_121", type="money", blank="zero")
    loss_3 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_126", type="money", blank="zero")
    total_loss = abs(loss_1) + abs(loss_2) + abs(loss_3) + loss_4_val
    if total_loss == dollars(0):
        return no_value(evidence=[source_part, source_b, source_ratio])
    return value(loss_4_val / total_loss, evidence=[source_part, source_b, source_ratio])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_133",
    type="money",
    mode="calculated",
    provides="unallowed_loss_activity_4_unallowed_loss",
)
def unallowed_loss_activity_4_unallowed_loss(context):
    source_part = embedded("Part VII – Allocation of unallowed losses (see instructions)")
    source_c = embedded("(c)")
    source_unallowed = embedded("Unallowed")
    source_loss = embedded("loss")
    line_3 = field(context, "ny.source_documents.it182_2025_fill_in.page_1.field_11", type="money")
    ratio = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_132", type="rate")
    if line_3 is None or ratio is None:
        return no_value(evidence=[source_part, source_c, source_unallowed, source_loss])
    if line_3 >= dollars(0):
        return no_value(evidence=[source_part, source_c, source_unallowed, source_loss])
    line_9 = field(context, "ny.source_documents.it182_2025_fill_in.page_1.field_17", type="money", blank="zero")
    net_loss = -line_3
    unallowed_total = max(dollars(0), net_loss - line_9)
    return value(round_dollars(unallowed_total * ratio), evidence=[source_part, source_c, source_unallowed, source_loss])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_134",
    type="text",
    mode="informational",
)
def unallowed_loss_totals(context):
    return None

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_135",
    type="money",
    mode="calculated",
    provides="unallowed_loss_total_loss",
)
def unallowed_loss_total_loss(context):
    source_part = embedded("Part VII – Allocation of unallowed losses (see instructions)")
    source_totals = embedded("Totals.......................................................")
    source_a = embedded("(a)")
    source_loss = embedded("Loss")
    act_1_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_116", type="money")
    act_2_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_121", type="money")
    act_3_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_126", type="money")
    act_4_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_131", type="money")
    if (
        act_1_raw is None
        and act_2_raw is None
        and act_3_raw is None
        and act_4_raw is None
    ):
        return no_value(evidence=[source_part, source_totals, source_a, source_loss])
    act_1 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_116", type="money", blank="zero")
    act_2 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_121", type="money", blank="zero")
    act_3 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_126", type="money", blank="zero")
    act_4 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_131", type="money", blank="zero")
    total_loss = abs(act_1) + abs(act_2) + abs(act_3) + abs(act_4)
    return value(total_loss, evidence=[source_part, source_totals, source_a, source_loss])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_2.field_136",
    type="money",
    mode="calculated",
    provides="unallowed_loss_total_unallowed_loss",
)
def unallowed_loss_total_unallowed_loss(context):
    source_part = embedded("Part VII – Allocation of unallowed losses (see instructions)")
    source_totals = embedded("Totals.......................................................")
    source_c = embedded("(c)")
    source_unallowed = embedded("Unallowed loss")
    act_1_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_118", type="money")
    act_2_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_123", type="money")
    act_3_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_128", type="money")
    act_4_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_133", type="money")
    if (
        act_1_raw is None
        and act_2_raw is None
        and act_3_raw is None
        and act_4_raw is None
    ):
        return no_value(evidence=[source_part, source_totals, source_c, source_unallowed])
    act_1 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_118", type="money", blank="zero")
    act_2 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_123", type="money", blank="zero")
    act_3 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_128", type="money", blank="zero")
    act_4 = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_133", type="money", blank="zero")
    total_unallowed = act_1 + act_2 + act_3 + act_4
    return value(total_unallowed, evidence=[source_part, source_totals, source_c, source_unallowed])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_3.field_1",
    type="text",
    mode="user_entry",
)
def allowed_loss_activity_description_1(context):
    source_part = embedded("Part VIII – Allowed losses (see instructions)")
    source_name = embedded("Name of activity/property")
    source_desc = embedded("description and address")
    desc = fact(
        context,
        "allowed_loss_activity_description.allowed_loss_activity_1",
        type="text",
        label="Part VIII Name of activity/property description and address",
    )
    if desc is None:
        return no_value(evidence=[source_part, source_name, source_desc])
    return value(desc, evidence=[source_part, source_name, source_desc])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_3.field_2",
    type="text",
    mode="user_entry",
)
def allowed_loss_activity_form_or_schedule_1(context):
    source_part = embedded("Part VIII – Allowed losses (see instructions)")
    source_form = embedded("Form or schedule")
    source_line = embedded("and line number")
    source_report = embedded("to be reported on")
    val = fact(
        context,
        "allowed_loss_activity_form_or_schedule.allowed_loss_activity_1",
        type="text",
        label="Part VIII Form or schedule and line number to be reported on",
    )
    if val is None:
        return no_value(evidence=[source_part, source_form, source_line, source_report])
    return value(val, evidence=[source_part, source_form, source_line, source_report])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_3.field_3",
    type="money",
    mode="user_entry",
)
def allowed_loss_activity_loss_1(context):
    source_part = embedded("Part VIII – Allowed losses (see instructions)")
    source_a = embedded("(a)")
    source_loss = embedded("Loss")
    val = fact(
        context,
        "allowed_loss_activity_loss.allowed_loss_activity_1",
        type="money",
        label="Part VIII (a) Loss",
    )
    if val is None:
        return no_value(evidence=[source_part, source_a, source_loss])
    return value(val, evidence=[source_part, source_a, source_loss])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_3.field_4",
    type="money",
    mode="user_entry",
)
def allowed_loss_activity_unallowed_loss_1(context):
    source_part = embedded("Part VIII – Allowed losses (see instructions)")
    source_b = embedded("(b)")
    source_unallowed = embedded("Unallowed")
    source_loss = embedded("loss")
    val = fact(
        context,
        "allowed_loss_activity_unallowed_loss.allowed_loss_activity_1",
        type="money",
        label="Part VIII (b) Unallowed loss",
    )
    if val is None:
        return no_value(evidence=[source_part, source_b, source_unallowed, source_loss])
    return value(val, evidence=[source_part, source_b, source_unallowed, source_loss])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_3.field_5",
    type="money",
    mode="calculated",
    provides="allowed_loss_activity_1_allowed_loss",
)
def allowed_loss_activity_1_allowed_loss(context):
    source_part = embedded("Part VIII – Allowed losses (see instructions)")
    source_c = embedded("(c)")
    source_allowed = embedded("Allowed")
    source_loss = embedded("loss")
    col_a = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_3", type="money")
    col_b = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_4", type="money")
    if col_a is None or col_b is None:
        return no_value(evidence=[source_part, source_c, source_allowed, source_loss])
    allowed = max(dollars(0), abs(col_a) - abs(col_b))
    return value(allowed, evidence=[source_part, source_c, source_allowed, source_loss])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_3.field_6",
    type="text",
    mode="user_entry",
)
def allowed_loss_activity_description_2(context):
    source_part = embedded("Part VIII – Allowed losses (see instructions)")
    source_name = embedded("Name of activity/property")
    source_desc = embedded("description and address")
    desc = fact(
        context,
        "allowed_loss_activity_description.allowed_loss_activity_2",
        type="text",
        label="Part VIII Name of activity/property description and address",
    )
    if desc is None:
        return no_value(evidence=[source_part, source_name, source_desc])
    return value(desc, evidence=[source_part, source_name, source_desc])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_3.field_7",
    type="text",
    mode="user_entry",
)
def allowed_loss_activity_form_or_schedule_2(context):
    source_part = embedded("Part VIII – Allowed losses (see instructions)")
    source_form = embedded("Form or schedule")
    source_line = embedded("and line number")
    source_report = embedded("to be reported on")
    val = fact(
        context,
        "allowed_loss_activity_form_or_schedule.allowed_loss_activity_2",
        type="text",
        label="Part VIII Form or schedule and line number to be reported on",
    )
    if val is None:
        return no_value(evidence=[source_part, source_form, source_line, source_report])
    return value(val, evidence=[source_part, source_form, source_line, source_report])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_3.field_8",
    type="money",
    mode="user_entry",
)
def allowed_loss_activity_loss_2(context):
    source_part = embedded("Part VIII – Allowed losses (see instructions)")
    source_a = embedded("(a)")
    source_loss = embedded("Loss")
    val = fact(
        context,
        "allowed_loss_activity_loss.allowed_loss_activity_2",
        type="money",
        label="Part VIII (a) Loss",
    )
    if val is None:
        return no_value(evidence=[source_part, source_a, source_loss])
    return value(val, evidence=[source_part, source_a, source_loss])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_3.field_9",
    type="money",
    mode="user_entry",
)
def allowed_loss_activity_unallowed_loss_2(context):
    source_part = embedded("Part VIII – Allowed losses (see instructions)")
    source_b = embedded("(b)")
    source_unallowed = embedded("Unallowed")
    source_loss = embedded("loss")
    val = fact(
        context,
        "allowed_loss_activity_unallowed_loss.allowed_loss_activity_2",
        type="money",
        label="Part VIII (b) Unallowed loss",
    )
    if val is None:
        return no_value(evidence=[source_part, source_b, source_unallowed, source_loss])
    return value(val, evidence=[source_part, source_b, source_unallowed, source_loss])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_3.field_10",
    type="money",
    mode="calculated",
    provides="allowed_loss_activity_2_allowed_loss",
)
def allowed_loss_activity_2_allowed_loss(context):
    source_part = embedded("Part VIII – Allowed losses (see instructions)")
    source_c = embedded("(c)")
    source_allowed = embedded("Allowed")
    source_loss = embedded("loss")
    col_a = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_8", type="money")
    col_b = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_9", type="money")
    if col_a is None or col_b is None:
        return no_value(evidence=[source_part, source_c, source_allowed, source_loss])
    allowed = max(dollars(0), abs(col_a) - abs(col_b))
    return value(allowed, evidence=[source_part, source_c, source_allowed, source_loss])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_3.field_11",
    type="text",
    mode="user_entry",
)
def allowed_loss_activity_description_3(context):
    source_part = embedded("Part VIII – Allowed losses (see instructions)")
    source_name = embedded("Name of activity/property")
    source_desc = embedded("description and address")
    desc = fact(
        context,
        "allowed_loss_activity_description.allowed_loss_activity_3",
        type="text",
        label="Part VIII Name of activity/property description and address",
    )
    if desc is None:
        return no_value(evidence=[source_part, source_name, source_desc])
    return value(desc, evidence=[source_part, source_name, source_desc])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_3.field_12",
    type="text",
    mode="user_entry",
)
def allowed_loss_activity_form_or_schedule_3(context):
    source_part = embedded("Part VIII – Allowed losses (see instructions)")
    source_form = embedded("Form or schedule")
    source_line = embedded("and line number")
    source_report = embedded("to be reported on")
    val = fact(
        context,
        "allowed_loss_activity_form_or_schedule.allowed_loss_activity_3",
        type="text",
        label="Part VIII Form or schedule and line number to be reported on",
    )
    if val is None:
        return no_value(evidence=[source_part, source_form, source_line, source_report])
    return value(val, evidence=[source_part, source_form, source_line, source_report])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_3.field_13",
    type="money",
    mode="user_entry",
)
def allowed_loss_activity_loss_3(context):
    source_part = embedded("Part VIII – Allowed losses (see instructions)")
    source_a = embedded("(a)")
    source_loss = embedded("Loss")
    val = fact(
        context,
        "allowed_loss_activity_loss.allowed_loss_activity_3",
        type="money",
        label="Part VIII (a) Loss",
    )
    if val is None:
        return no_value(evidence=[source_part, source_a, source_loss])
    return value(val, evidence=[source_part, source_a, source_loss])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_3.field_14",
    type="money",
    mode="user_entry",
)
def allowed_loss_activity_unallowed_loss_3(context):
    source_part = embedded("Part VIII – Allowed losses (see instructions)")
    source_b = embedded("(b)")
    source_unallowed = embedded("Unallowed")
    source_loss = embedded("loss")
    val = fact(
        context,
        "allowed_loss_activity_unallowed_loss.allowed_loss_activity_3",
        type="money",
        label="Part VIII (b) Unallowed loss",
    )
    if val is None:
        return no_value(evidence=[source_part, source_b, source_unallowed, source_loss])
    return value(val, evidence=[source_part, source_b, source_unallowed, source_loss])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_3.field_15",
    type="money",
    mode="calculated",
    provides="allowed_loss_activity_3_allowed_loss",
)
def allowed_loss_activity_3_allowed_loss(context):
    source_part = embedded("Part VIII – Allowed losses (see instructions)")
    source_c = embedded("(c)")
    source_allowed = embedded("Allowed")
    source_loss = embedded("loss")
    col_a = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_13", type="money")
    col_b = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_14", type="money")
    if col_a is None or col_b is None:
        return no_value(evidence=[source_part, source_c, source_allowed, source_loss])
    allowed = max(dollars(0), abs(col_a) - abs(col_b))
    return value(allowed, evidence=[source_part, source_c, source_allowed, source_loss])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_3.field_16",
    type="text",
    mode="user_entry",
)
def allowed_loss_activity_description_4(context):
    source_part = embedded("Part VIII – Allowed losses (see instructions)")
    source_name = embedded("Name of activity/property")
    source_desc = embedded("description and address")
    desc = fact(
        context,
        "allowed_loss_activity_description.allowed_loss_activity_4",
        type="text",
        label="Part VIII Name of activity/property description and address",
    )
    if desc is None:
        return no_value(evidence=[source_part, source_name, source_desc])
    return value(desc, evidence=[source_part, source_name, source_desc])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_3.field_17",
    type="text",
    mode="user_entry",
)
def allowed_loss_activity_form_or_schedule_4(context):
    source_part = embedded("Part VIII – Allowed losses (see instructions)")
    source_form = embedded("Form or schedule")
    source_line = embedded("and line number")
    source_report = embedded("to be reported on")
    val = fact(
        context,
        "allowed_loss_activity_form_or_schedule.allowed_loss_activity_4",
        type="text",
        label="Part VIII Form or schedule and line number to be reported on",
    )
    if val is None:
        return no_value(evidence=[source_part, source_form, source_line, source_report])
    return value(val, evidence=[source_part, source_form, source_line, source_report])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_3.field_18",
    type="money",
    mode="user_entry",
)
def allowed_loss_activity_loss_4(context):
    source_part = embedded("Part VIII – Allowed losses (see instructions)")
    source_a = embedded("(a)")
    source_loss = embedded("Loss")
    val = fact(
        context,
        "allowed_loss_activity_loss.allowed_loss_activity_4",
        type="money",
        label="Part VIII (a) Loss",
    )
    if val is None:
        return no_value(evidence=[source_part, source_a, source_loss])
    return value(val, evidence=[source_part, source_a, source_loss])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_3.field_19",
    type="money",
    mode="user_entry",
)
def allowed_loss_activity_unallowed_loss_4(context):
    source_part = embedded("Part VIII – Allowed losses (see instructions)")
    source_b = embedded("(b)")
    source_unallowed = embedded("Unallowed")
    source_loss = embedded("loss")
    val = fact(
        context,
        "allowed_loss_activity_unallowed_loss.allowed_loss_activity_4",
        type="money",
        label="Part VIII (b) Unallowed loss",
    )
    if val is None:
        return no_value(evidence=[source_part, source_b, source_unallowed, source_loss])
    return value(val, evidence=[source_part, source_b, source_unallowed, source_loss])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_3.field_20",
    type="money",
    mode="calculated",
    provides="allowed_loss_activity_4_allowed_loss",
)
def allowed_loss_activity_4_allowed_loss(context):
    source_part = embedded("Part VIII – Allowed losses (see instructions)")
    source_c = embedded("(c)")
    source_allowed = embedded("Allowed")
    source_loss = embedded("loss")
    col_a = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_18", type="money")
    col_b = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_19", type="money")
    if col_a is None or col_b is None:
        return no_value(evidence=[source_part, source_c, source_allowed, source_loss])
    allowed = max(dollars(0), abs(col_a) - abs(col_b))
    return value(allowed, evidence=[source_part, source_c, source_allowed, source_loss])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_3.field_21",
    type="text",
    mode="informational",
)
def allowed_loss_totals(context):
    return None

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_3.field_22",
    type="money",
    mode="calculated",
    provides="allowed_loss_total_loss",
)
def allowed_loss_total_loss(context):
    source_part = embedded("Part VIII – Allowed losses (see instructions)")
    source_totals = embedded("Totals.......................................................")
    source_a = embedded("(a)")
    source_loss = embedded("Loss")
    act_1_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_3", type="money")
    act_2_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_8", type="money")
    act_3_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_13", type="money")
    act_4_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_18", type="money")
    if (
        act_1_raw is None
        and act_2_raw is None
        and act_3_raw is None
        and act_4_raw is None
    ):
        return no_value(evidence=[source_part, source_totals, source_a, source_loss])
    act_1 = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_3", type="money", blank="zero")
    act_2 = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_8", type="money", blank="zero")
    act_3 = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_13", type="money", blank="zero")
    act_4 = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_18", type="money", blank="zero")
    total_loss = abs(act_1) + abs(act_2) + abs(act_3) + abs(act_4)
    return value(total_loss, evidence=[source_part, source_totals, source_a, source_loss])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_3.field_23",
    type="money",
    mode="calculated",
    provides="allowed_loss_total_unallowed_loss",
)
def allowed_loss_total_unallowed_loss(context):
    source_part = embedded("Part VIII – Allowed losses (see instructions)")
    source_totals = embedded("Totals.......................................................")
    source_b = embedded("(b)")
    source_unallowed = embedded("Unallowed")
    source_loss = embedded("loss")
    act_1_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_4", type="money")
    act_2_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_9", type="money")
    act_3_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_14", type="money")
    act_4_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_19", type="money")
    if (
        act_1_raw is None
        and act_2_raw is None
        and act_3_raw is None
        and act_4_raw is None
    ):
        return no_value(evidence=[source_part, source_totals, source_b, source_unallowed, source_loss])
    act_1 = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_4", type="money", blank="zero")
    act_2 = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_9", type="money", blank="zero")
    act_3 = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_14", type="money", blank="zero")
    act_4 = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_19", type="money", blank="zero")
    total_unallowed = abs(act_1) + abs(act_2) + abs(act_3) + abs(act_4)
    return value(total_unallowed, evidence=[source_part, source_totals, source_b, source_unallowed, source_loss])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_3.field_24",
    type="money",
    mode="calculated",
    provides="allowed_loss_total_allowed_loss",
)
def allowed_loss_total_allowed_loss(context):
    source_part = embedded("Part VIII – Allowed losses (see instructions)")
    source_totals = embedded("Totals.......................................................")
    source_c = embedded("(c)")
    source_allowed = embedded("Allowed")
    source_loss = embedded("loss")
    act_1_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_5", type="money")
    act_2_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_10", type="money")
    act_3_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_15", type="money")
    act_4_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_20", type="money")
    if (
        act_1_raw is None
        and act_2_raw is None
        and act_3_raw is None
        and act_4_raw is None
    ):
        return no_value(evidence=[source_part, source_totals, source_c, source_allowed, source_loss])
    act_1 = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_5", type="money", blank="zero")
    act_2 = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_10", type="money", blank="zero")
    act_3 = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_15", type="money", blank="zero")
    act_4 = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_20", type="money", blank="zero")
    total_allowed = act_1 + act_2 + act_3 + act_4
    return value(total_allowed, evidence=[source_part, source_totals, source_c, source_allowed, source_loss])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_3.field_25",
    type="text",
    mode="user_entry",
)
def multiple_forms_activity_description(context):
    source_part = embedded("Part IX – Activities with losses reported on two or more different forms or schedules (see instructions)")
    source_name = embedded("Name of activity/property description and address:")
    desc = fact(
        context,
        "multiple_forms_activity_description",
        type="text",
        label="Part IX Name of activity/property description and address",
    )
    if desc is None:
        return no_value(evidence=[source_part, source_name])
    return value(desc, evidence=[source_part, source_name])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_3.field_26",
    type="text",
    mode="user_entry",
)
def multiple_forms_activity_form_or_schedule_1(context):
    source_part = embedded("Part IX – Activities with losses reported on two or more different forms or schedules (see instructions)")
    source_form = embedded("Form or schedule and line number to be")
    source_report = embedded("reported on (see instructions):")
    val = fact(
        context,
        "multiple_forms_activity_form_or_schedule.multiple_forms_form_1",
        type="text",
        label="Part IX Form or schedule and line number to be reported on",
    )
    if val is None:
        return no_value(evidence=[source_part, source_form, source_report])
    return value(val, evidence=[source_part, source_form, source_report])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_3.field_27",
    type="money",
    mode="user_entry",
)
def multiple_forms_activity_net_loss_plus_prior_unallowed_1(context):
    source_part = embedded("Part IX – Activities with losses reported on two or more different forms or schedules (see instructions)")
    source_loss = embedded("1a Net loss plus prior year unallowed loss")
    source_form = embedded("from form or schedule.................................")
    val = fact(
        context,
        "multiple_forms_activity_net_loss_plus_prior_unallowed.multiple_forms_form_1",
        type="money",
        label="Part IX 1a Net loss plus prior year unallowed loss from form or schedule",
    )
    if val is None:
        return no_value(evidence=[source_part, source_loss, source_form])
    return value(val, evidence=[source_part, source_loss, source_form])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_3.field_28",
    type="money",
    mode="user_entry",
)
def multiple_forms_activity_net_income_1(context):
    source = embedded("1b Net income from form or schedule")
    val = fact(
        context,
        "multiple_forms_activity_net_income.multiple_forms_form_1",
        type="money",
        label="Part IX 1b Net income from form or schedule",
    )
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_3.field_29",
    type="money",
    mode="calculated",
    provides="multiple_forms_activity_1_loss",
)
def multiple_forms_activity_1_loss(context):
    source_b = embedded("(b)")
    source_sub = embedded("1c Subtract line 1b from line 1a. If zero or less, leave blank")
    line_1a = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_27", type="money")
    if line_1a is None:
        return no_value(evidence=[source_b, source_sub])
    line_1b = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_28", type="money", blank="zero")
    loss_a = abs(line_1a)
    diff = loss_a - line_1b
    if diff <= dollars(0):
        return no_value(evidence=[source_b, source_sub])
    return value(diff, evidence=[source_b, source_sub])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_3.field_30",
    type="rate",
    mode="calculated",
    provides="multiple_forms_activity_1_ratio",
)
def multiple_forms_activity_1_ratio(context):
    source_c = embedded("(c)")
    source_ratio = embedded("Ratio")
    loss_1 = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_29", type="money")
    if loss_1 is None:
        return no_value(evidence=[source_c, source_ratio])
    if loss_1 <= dollars(0):
        return no_value(evidence=[source_c, source_ratio])
    loss_2 = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_36", type="money", blank="zero")
    loss_3 = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_43", type="money", blank="zero")
    total_loss = loss_1 + loss_2 + loss_3
    if total_loss == dollars(0):
        return no_value(evidence=[source_c, source_ratio])
    return value(loss_1 / total_loss, evidence=[source_c, source_ratio])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_3.field_31",
    type="money",
    mode="calculated",
    provides="multiple_forms_activity_1_unallowed_loss",
)
def multiple_forms_activity_1_unallowed_loss(context):
    source_d = embedded("(d)")
    source_unallowed = embedded("Unallowed")
    source_loss = embedded("loss")
    ratio = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_30", type="rate")
    if ratio is None:
        return no_value(evidence=[source_d, source_unallowed, source_loss])

    desc = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_25", type="text")
    act_1_desc = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_114", type="text")
    act_2_desc = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_119", type="text")
    act_3_desc = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_124", type="text")
    act_4_desc = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_129", type="text")

    act_1_unallowed = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_118", type="money")
    act_2_unallowed = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_123", type="money")
    act_3_unallowed = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_128", type="money")
    act_4_unallowed = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_133", type="money")

    activity_unallowed = None
    if desc is not None:
        if desc == act_1_desc:
            activity_unallowed = act_1_unallowed
        elif desc == act_2_desc:
            activity_unallowed = act_2_unallowed
        elif desc == act_3_desc:
            activity_unallowed = act_3_unallowed
        elif desc == act_4_desc:
            activity_unallowed = act_4_unallowed

    if activity_unallowed is None:
        count = 0
        single_val = None
        if act_1_unallowed is not None:
            count = count + 1
            single_val = act_1_unallowed
        if act_2_unallowed is not None:
            count = count + 1
            single_val = act_2_unallowed
        if act_3_unallowed is not None:
            count = count + 1
            single_val = act_3_unallowed
        if act_4_unallowed is not None:
            count = count + 1
            single_val = act_4_unallowed
        if count == 1:
            activity_unallowed = single_val

    if activity_unallowed is None:
        line_3 = field(context, "ny.source_documents.it182_2025_fill_in.page_1.field_11", type="money")
        if line_3 is not None and line_3 >= dollars(0):
            activity_unallowed = dollars(0)

    if activity_unallowed is None:
        return no_value(evidence=[source_d, source_unallowed, source_loss])

    return value(round_dollars(activity_unallowed * ratio), evidence=[source_d, source_unallowed, source_loss])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_3.field_32",
    type="money",
    mode="calculated",
    provides="multiple_forms_activity_1_allowed_loss",
)
def multiple_forms_activity_1_allowed_loss(context):
    source_e = embedded("(e)")
    source_allowed = embedded("Allowed")
    source_loss = embedded("loss")
    col_b = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_29", type="money")
    if col_b is None:
        return no_value(evidence=[source_e, source_allowed, source_loss])
    col_d = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_31", type="money", blank="zero")
    allowed = max(dollars(0), col_b - col_d)
    return value(allowed, evidence=[source_e, source_allowed, source_loss])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_3.field_33",
    type="text",
    mode="user_entry",
)
def multiple_forms_activity_form_or_schedule_2(context):
    source_form = embedded("Form or schedule and line number to be")
    source_report = embedded("reported on (see instructions):")
    val = fact(
        context,
        "multiple_forms_activity_form_or_schedule.multiple_forms_form_2",
        type="text",
        label="Part IX Form or schedule and line number to be reported on",
    )
    if val is None:
        return no_value(evidence=[source_form, source_report])
    return value(val, evidence=[source_form, source_report])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_3.field_34",
    type="money",
    mode="user_entry",
)
def multiple_forms_activity_net_loss_plus_prior_unallowed_2(context):
    source_part = embedded("Part IX – Activities with losses reported on two or more different forms or schedules (see instructions)")
    source_loss = embedded("1a Net loss plus prior year unallowed loss")
    source_form = embedded("from form or schedule.................................")
    val = fact(
        context,
        "multiple_forms_activity_net_loss_plus_prior_unallowed.multiple_forms_form_2",
        type="money",
        label="Part IX 1a Net loss plus prior year unallowed loss from form or schedule",
    )
    if val is None:
        return no_value(evidence=[source_part, source_loss, source_form])
    return value(val, evidence=[source_part, source_loss, source_form])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_3.field_35",
    type="money",
    mode="user_entry",
)
def multiple_forms_activity_net_income_2(context):
    source = embedded("1b Net income from form or schedule")
    val = fact(
        context,
        "multiple_forms_activity_net_income.multiple_forms_form_2",
        type="money",
        label="Part IX 1b Net income from form or schedule",
    )
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_3.field_36",
    type="money",
    mode="calculated",
    provides="multiple_forms_activity_2_loss",
)
def multiple_forms_activity_2_loss(context):
    source_b = embedded("(b)")
    source_sub = embedded("1c Subtract line 1b from line 1a. If zero or less, leave blank........")
    line_1a = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_34", type="money")
    if line_1a is None:
        return no_value(evidence=[source_b, source_sub])
    line_1b = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_35", type="money", blank="zero")
    loss_a = abs(line_1a)
    diff = loss_a - line_1b
    if diff <= dollars(0):
        return no_value(evidence=[source_b, source_sub])
    return value(diff, evidence=[source_b, source_sub])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_3.field_37",
    type="rate",
    mode="calculated",
    provides="multiple_forms_activity_2_ratio",
)
def multiple_forms_activity_2_ratio(context):
    source_c = embedded("(c)")
    source_ratio = embedded("Ratio")
    loss_2 = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_36", type="money")
    if loss_2 is None:
        return no_value(evidence=[source_c, source_ratio])
    if loss_2 <= dollars(0):
        return no_value(evidence=[source_c, source_ratio])
    loss_1 = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_29", type="money", blank="zero")
    loss_3 = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_43", type="money", blank="zero")
    total_loss = loss_1 + loss_2 + loss_3
    if total_loss == dollars(0):
        return no_value(evidence=[source_c, source_ratio])
    return value(loss_2 / total_loss, evidence=[source_c, source_ratio])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_3.field_38",
    type="money",
    mode="calculated",
    provides="multiple_forms_activity_2_unallowed_loss",
)
def multiple_forms_activity_2_unallowed_loss(context):
    source_d = embedded("(d)")
    source_unallowed = embedded("Unallowed")
    source_loss = embedded("loss")
    ratio = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_37", type="rate")
    if ratio is None:
        return no_value(evidence=[source_d, source_unallowed, source_loss])

    desc = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_25", type="text")
    act_1_desc = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_114", type="text")
    act_2_desc = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_119", type="text")
    act_3_desc = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_124", type="text")
    act_4_desc = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_129", type="text")

    act_1_unallowed = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_118", type="money")
    act_2_unallowed = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_123", type="money")
    act_3_unallowed = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_128", type="money")
    act_4_unallowed = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_133", type="money")

    activity_unallowed = None
    if desc is not None:
        if desc == act_1_desc:
            activity_unallowed = act_1_unallowed
        elif desc == act_2_desc:
            activity_unallowed = act_2_unallowed
        elif desc == act_3_desc:
            activity_unallowed = act_3_unallowed
        elif desc == act_4_desc:
            activity_unallowed = act_4_unallowed

    if activity_unallowed is None:
        count = 0
        single_val = None
        if act_1_unallowed is not None:
            count = count + 1
            single_val = act_1_unallowed
        if act_2_unallowed is not None:
            count = count + 1
            single_val = act_2_unallowed
        if act_3_unallowed is not None:
            count = count + 1
            single_val = act_3_unallowed
        if act_4_unallowed is not None:
            count = count + 1
            single_val = act_4_unallowed
        if count == 1:
            activity_unallowed = single_val

    if activity_unallowed is None:
        line_3 = field(context, "ny.source_documents.it182_2025_fill_in.page_1.field_11", type="money")
        if line_3 is not None and line_3 >= dollars(0):
            activity_unallowed = dollars(0)

    if activity_unallowed is None:
        return no_value(evidence=[source_d, source_unallowed, source_loss])

    return value(round_dollars(activity_unallowed * ratio), evidence=[source_d, source_unallowed, source_loss])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_3.field_39",
    type="money",
    mode="calculated",
    provides="multiple_forms_activity_2_allowed_loss",
)
def multiple_forms_activity_2_allowed_loss(context):
    source_e = embedded("(e)")
    source_allowed = embedded("Allowed")
    source_loss = embedded("loss")
    col_b = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_36", type="money")
    if col_b is None:
        return no_value(evidence=[source_e, source_allowed, source_loss])
    col_d = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_38", type="money", blank="zero")
    allowed = max(dollars(0), col_b - col_d)
    return value(allowed, evidence=[source_e, source_allowed, source_loss])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_3.field_40",
    type="text",
    mode="user_entry",
)
def multiple_forms_activity_form_or_schedule_3(context):
    source_form = embedded("Form or schedule and line number to be")
    source_report = embedded("reported on (see instructions):")
    val = fact(
        context,
        "multiple_forms_activity_form_or_schedule.multiple_forms_form_3",
        type="text",
        label="Part IX Form or schedule and line number to be reported on",
    )
    if val is None:
        return no_value(evidence=[source_form, source_report])
    return value(val, evidence=[source_form, source_report])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_3.field_41",
    type="money",
    mode="user_entry",
)
def multiple_forms_activity_net_loss_plus_prior_unallowed_3(context):
    source_loss = embedded("1a Net loss plus prior year unallowed loss")
    source_form = embedded("from form or schedule.................................")
    val = fact(
        context,
        "multiple_forms_activity_net_loss_plus_prior_unallowed.multiple_forms_form_3",
        type="money",
        label="Part IX 1a Net loss plus prior year unallowed loss from form or schedule",
    )
    if val is None:
        return no_value(evidence=[source_loss, source_form])
    return value(val, evidence=[source_loss, source_form])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_3.field_42",
    type="money",
    mode="user_entry",
)
def multiple_forms_activity_net_income_3(context):
    source = embedded("1b Net income from form or schedule")
    val = fact(
        context,
        "multiple_forms_activity_net_income.multiple_forms_form_3",
        type="money",
        label="Part IX 1b Net income from form or schedule",
    )
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_3.field_43",
    type="money",
    mode="calculated",
    provides="multiple_forms_activity_3_loss",
)
def multiple_forms_activity_3_loss(context):
    source_b = embedded("(b)")
    source_sub = embedded("1c Subtract line 1b from line 1a. If zero or less, leave blank........")
    line_1a = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_41", type="money")
    if line_1a is None:
        return no_value(evidence=[source_b, source_sub])
    line_1b = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_42", type="money", blank="zero")
    loss_a = abs(line_1a)
    diff = loss_a - line_1b
    if diff <= dollars(0):
        return no_value(evidence=[source_b, source_sub])
    return value(diff, evidence=[source_b, source_sub])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_3.field_44",
    type="rate",
    mode="calculated",
    provides="multiple_forms_activity_3_ratio",
)
def multiple_forms_activity_3_ratio(context):
    source_c = embedded("(c)")
    source_ratio = embedded("Ratio")
    loss_3 = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_43", type="money")
    if loss_3 is None:
        return no_value(evidence=[source_c, source_ratio])
    if loss_3 <= dollars(0):
        return no_value(evidence=[source_c, source_ratio])
    loss_1 = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_29", type="money", blank="zero")
    loss_2 = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_36", type="money", blank="zero")
    total_loss = loss_1 + loss_2 + loss_3
    if total_loss == dollars(0):
        return no_value(evidence=[source_c, source_ratio])
    return value(loss_3 / total_loss, evidence=[source_c, source_ratio])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_3.field_45",
    type="money",
    mode="calculated",
    provides="multiple_forms_activity_3_unallowed_loss",
)
def multiple_forms_activity_3_unallowed_loss(context):
    source_d = embedded("(d)")
    source_unallowed = embedded("Unallowed")
    source_loss = embedded("loss")
    ratio = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_44", type="rate")
    if ratio is None:
        return no_value(evidence=[source_d, source_unallowed, source_loss])

    desc = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_25", type="text")
    act_1_desc = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_114", type="text")
    act_2_desc = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_119", type="text")
    act_3_desc = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_124", type="text")
    act_4_desc = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_129", type="text")

    act_1_unallowed = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_118", type="money")
    act_2_unallowed = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_123", type="money")
    act_3_unallowed = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_128", type="money")
    act_4_unallowed = field(context, "ny.source_documents.it182_2025_fill_in.page_2.field_133", type="money")

    activity_unallowed = None
    if desc is not None:
        if desc == act_1_desc:
            activity_unallowed = act_1_unallowed
        elif desc == act_2_desc:
            activity_unallowed = act_2_unallowed
        elif desc == act_3_desc:
            activity_unallowed = act_3_unallowed
        elif desc == act_4_desc:
            activity_unallowed = act_4_unallowed

    if activity_unallowed is None:
        count = 0
        single_val = None
        if act_1_unallowed is not None:
            count = count + 1
            single_val = act_1_unallowed
        if act_2_unallowed is not None:
            count = count + 1
            single_val = act_2_unallowed
        if act_3_unallowed is not None:
            count = count + 1
            single_val = act_3_unallowed
        if act_4_unallowed is not None:
            count = count + 1
            single_val = act_4_unallowed
        if count == 1:
            activity_unallowed = single_val

    if activity_unallowed is None:
        line_3 = field(context, "ny.source_documents.it182_2025_fill_in.page_1.field_11", type="money")
        if line_3 is not None and line_3 >= dollars(0):
            activity_unallowed = dollars(0)

    if activity_unallowed is None:
        return no_value(evidence=[source_d, source_unallowed, source_loss])

    return value(round_dollars(activity_unallowed * ratio), evidence=[source_d, source_unallowed, source_loss])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_3.field_46",
    type="money",
    mode="calculated",
    provides="multiple_forms_activity_3_allowed_loss",
)
def multiple_forms_activity_3_allowed_loss(context):
    source_e = embedded("(e)")
    source_allowed = embedded("Allowed")
    source_loss = embedded("loss")
    col_b = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_43", type="money")
    if col_b is None:
        return no_value(evidence=[source_e, source_allowed, source_loss])
    col_d = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_45", type="money", blank="zero")
    allowed = max(dollars(0), col_b - col_d)
    return value(allowed, evidence=[source_e, source_allowed, source_loss])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_3.field_47",
    type="money",
    mode="calculated",
    provides="multiple_forms_total_loss",
)
def multiple_forms_total_loss(context):
    source_totals = embedded("Totals.............................................................................................")
    source_b = embedded("(b)")
    act_1_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_29", type="money")
    act_2_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_36", type="money")
    act_3_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_43", type="money")
    if act_1_raw is None and act_2_raw is None and act_3_raw is None:
        return no_value(evidence=[source_totals, source_b])
    act_1 = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_29", type="money", blank="zero")
    act_2 = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_36", type="money", blank="zero")
    act_3 = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_43", type="money", blank="zero")
    total_loss = act_1 + act_2 + act_3
    return value(total_loss, evidence=[source_totals, source_b])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_3.field_48",
    type="money",
    mode="calculated",
    provides="multiple_forms_total_unallowed_loss",
)
def multiple_forms_total_unallowed_loss(context):
    source_totals = embedded("Totals.............................................................................................")
    source_d = embedded("(d)")
    source_unallowed = embedded("Unallowed")
    source_loss = embedded("loss")
    act_1_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_31", type="money")
    act_2_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_38", type="money")
    act_3_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_45", type="money")
    if act_1_raw is None and act_2_raw is None and act_3_raw is None:
        return no_value(evidence=[source_totals, source_d, source_unallowed, source_loss])
    act_1 = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_31", type="money", blank="zero")
    act_2 = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_38", type="money", blank="zero")
    act_3 = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_45", type="money", blank="zero")
    total_unallowed = act_1 + act_2 + act_3
    return value(total_unallowed, evidence=[source_totals, source_d, source_unallowed, source_loss])

@field_rule(
    target="ny.source_documents.it182_2025_fill_in.page_3.field_49",
    type="money",
    mode="calculated",
    provides="multiple_forms_total_allowed_loss",
)
def multiple_forms_total_allowed_loss(context):
    source_totals = embedded("Totals.............................................................................................")
    source_e = embedded("(e)")
    source_allowed = embedded("Allowed")
    source_loss = embedded("loss")
    act_1_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_32", type="money")
    act_2_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_39", type="money")
    act_3_raw = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_46", type="money")
    if act_1_raw is None and act_2_raw is None and act_3_raw is None:
        return no_value(evidence=[source_totals, source_e, source_allowed, source_loss])
    act_1 = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_32", type="money", blank="zero")
    act_2 = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_39", type="money", blank="zero")
    act_3 = field(context, "ny.source_documents.it182_2025_fill_in.page_3.field_46", type="money", blank="zero")
    total_allowed = act_1 + act_2 + act_3
    return value(total_allowed, evidence=[source_totals, source_e, source_allowed, source_loss])
