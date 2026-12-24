@field_rule(target="ny.source_documents.it196_2025_fill_in.page_1.field_1", type="text", mode="copied")
def it196_page_1_taxpayer_name(context):
    source = embedded("Name(s) as shown on your Form IT-201 or IT-203")
    name = fact(context, "taxpayer_name", type="text", label="Name as shown on income tax return or sales and use tax return")
    if name is None:
        return no_value(evidence=[source])
    return value(name, evidence=[source])

@field_rule(target="ny.source_documents.it196_2025_fill_in.page_1.field_2", type="text", mode="copied")
def it196_page_1_taxpayer_ssn(context):
    source = embedded("Your Social Security number")
    ssn = fact(context, "taxpayer_ssn", type="text", label="Your Social Security number")
    if ssn is None:
        return no_value(evidence=[source])
    return value(ssn, evidence=[source])

@field_rule(target="ny.source_documents.it196_2025_fill_in.page_1.field_3", type="money", mode="user_entry")
def it196_page_1_line_1_medical_expenses(context):
    source = embedded("1 Medical and dental expenses")
    expenses = fact(context, "medical_and_dental_expenses", type="money", label="Medical and dental expenses")
    if expenses is None:
        return no_value(evidence=[source])
    return value(expenses, evidence=[source])

@field_rule(target="ny.source_documents.it196_2025_fill_in.page_1.field_4", type="money", mode="copied")
def it196_page_1_line_2_fagi(context):
    source = embedded("2 Enter amount from Form IT-201 or IT-203, line 19")
    val = semantic_value(context, "federal_adjusted_gross_income", type="money")
    if val is None:
        val = semantic_value(context, "federal_adjusted_gross_income.federal", type="money")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(target="ny.source_documents.it196_2025_fill_in.page_1.field_5", type="money", mode="calculated",
            provides="medical_expense_limitation")
def it196_page_1_line_3_medical_expense_limitation(context):
    source = embedded("3 Multiply line 2 by 10% (0.10)")
    line_2 = field(context, "ny.source_documents.it196_2025_fill_in.page_1.field_4", type="money")
    if line_2 is None:
        return no_value(evidence=[source])
    if line_2 <= 0:
        return value(dollars(0), evidence=[source])
    return value(round_dollars(line_2 * 0.10), evidence=[source])

@field_rule(target="ny.source_documents.it196_2025_fill_in.page_1.field_6", type="money", mode="calculated",
            provides="deductible_medical_and_dental_expenses")
def it196_page_1_line_4_deductible_medical_expenses(context):
    source = embedded("4 Subtract line 3 from line 1 (if line 3 is more than line 1, leave blank)")
    line_1 = field(context, "ny.source_documents.it196_2025_fill_in.page_1.field_3", type="money")
    line_3 = field(context, "ny.source_documents.it196_2025_fill_in.page_1.field_5", type="money")
    if line_1 is None or line_3 is None:
        return no_value(evidence=[source])
    if line_3 >= line_1:
        return no_value(evidence=[source])
    return value(line_1 - line_3, evidence=[source])

@field_rule(target="ny.source_documents.it196_2025_fill_in.page_1.field_7", type="choice", mode="choice")
def it196_page_1_line_5a_income_taxes(context):
    source = embedded("5 State and local (Mark an X in only one box)")
    tax_type = choice(
        context,
        "state_and_local_tax_deduction_type",
        label="State and local tax deduction type",
        options={
            "income_taxes": "Income taxes",
            "general_sales_tax": "General sales tax",
        },
    )
    if tax_type == "income_taxes":
        return value("income_taxes", evidence=[source])
    return no_value(evidence=[source])

@field_rule(target="ny.source_documents.it196_2025_fill_in.page_1.field_8", type="choice", mode="choice")
def it196_page_1_line_5b_general_sales_tax(context):
    source = embedded("5 State and local (Mark an X in only one box)")
    tax_type = choice(
        context,
        "state_and_local_tax_deduction_type",
        label="State and local tax deduction type",
        options={
            "income_taxes": "Income taxes",
            "general_sales_tax": "General sales tax",
        },
    )
    if tax_type == "general_sales_tax":
        return value("general_sales_tax", evidence=[source])
    return no_value(evidence=[source])

@field_rule(target="ny.source_documents.it196_2025_fill_in.page_1.field_9", type="money", mode="user_entry")
def it196_page_1_line_5_state_and_local_taxes(context):
    source = embedded("5 State and local (Mark an X in only one box)")
    taxes = fact(
        context,
        "state_and_local_income_or_sales_taxes",
        type="money",
        label="State and local (Income taxes or General sales tax)",
    )
    if taxes is None:
        return no_value(evidence=[source])
    return value(taxes, evidence=[source])

@field_rule(target="ny.source_documents.it196_2025_fill_in.page_1.field_10", type="money", mode="user_entry")
def it196_page_1_line_6_real_estate_taxes(context):
    source = embedded("6 State and local real estate taxes")
    taxes = fact(
        context,
        "state_and_local_real_estate_taxes",
        type="money",
        label="State and local real estate taxes",
    )
    if taxes is None:
        return no_value(evidence=[source])
    return value(taxes, evidence=[source])

@field_rule(target="ny.source_documents.it196_2025_fill_in.page_1.field_11", type="money", mode="user_entry")
def it196_page_1_line_7_personal_property_taxes(context):
    source = embedded("7 State and local personal property taxes 7")
    taxes = fact(
        context,
        "state_and_local_personal_property_taxes",
        type="money",
        label="State and local personal property taxes",
    )
    if taxes is None:
        return no_value(evidence=[source])
    return value(taxes, evidence=[source])

@field_rule(target="ny.source_documents.it196_2025_fill_in.page_1.field_12", type="text", mode="user_entry")
def it196_page_1_line_8_other_taxes_description_1(context):
    source = embedded("8 Other taxes. List type and amount")
    desc = fact(
        context,
        "other_taxes_type_and_amount_description.line_1",
        type="text",
        label="Other taxes. List type and amount",
    )
    if desc is None:
        return no_value(evidence=[source])
    return value(desc, evidence=[source])

@field_rule(target="ny.source_documents.it196_2025_fill_in.page_1.field_13", type="text", mode="user_entry")
def it196_page_1_line_8_other_taxes_description_2(context):
    source = embedded("8 Other taxes. List type and amount")
    desc = fact(
        context,
        "other_taxes_type_and_amount_description.line_2",
        type="text",
        label="Other taxes. List type and amount (line 2)",
    )
    if desc is None:
        return no_value(evidence=[source])
    return value(desc, evidence=[source])

@field_rule(target="ny.source_documents.it196_2025_fill_in.page_1.field_14", type="money", mode="user_entry")
def it196_page_1_line_8_other_taxes(context):
    source = embedded("8 Other taxes. List type and amount")
    taxes = fact(
        context,
        "other_taxes",
        type="money",
        label="Other taxes",
    )
    if taxes is None:
        return no_value(evidence=[source])
    return value(taxes, evidence=[source])

@field_rule(target="ny.source_documents.it196_2025_fill_in.page_1.field_15", type="money", mode="calculated",
            provides="total_taxes_paid")
def it196_page_1_line_9_total_taxes(context):
    source = embedded("9 Add lines 5 through 8 9")
    line_5_raw = field(context, "ny.source_documents.it196_2025_fill_in.page_1.field_9", type="money")
    line_6_raw = field(context, "ny.source_documents.it196_2025_fill_in.page_1.field_10", type="money")
    line_7_raw = field(context, "ny.source_documents.it196_2025_fill_in.page_1.field_11", type="money")
    line_8_raw = field(context, "ny.source_documents.it196_2025_fill_in.page_1.field_14", type="money")
    if line_5_raw is None and line_6_raw is None and line_7_raw is None and line_8_raw is None:
        return no_value(evidence=[source])
    line_5 = field(context, "ny.source_documents.it196_2025_fill_in.page_1.field_9", type="money", blank="zero")
    line_6 = field(context, "ny.source_documents.it196_2025_fill_in.page_1.field_10", type="money", blank="zero")
    line_7 = field(context, "ny.source_documents.it196_2025_fill_in.page_1.field_11", type="money", blank="zero")
    line_8 = field(context, "ny.source_documents.it196_2025_fill_in.page_1.field_14", type="money", blank="zero")
    return value(line_5 + line_6 + line_7 + line_8, evidence=[source])

@field_rule(
    target="ny.source_documents.it196_2025_fill_in.page_1.field_16",
    type="money",
    mode="user_entry",
)
def it196_page_1_line_10_mortgage_interest_1098(context):
    source = embedded("10 Home mortgage interest and points reported to you on")
    val = fact(
        context,
        "home_mortgage_interest_and_points_reported_form_1098",
        type="money",
        label="Home mortgage interest and points reported to you on federal Form 1098",
    )
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])


@field_rule(
    target="ny.source_documents.it196_2025_fill_in.page_1.field_17",
    type="text",
    mode="user_entry",
)
def it196_page_1_line_11_seller_info_line_1(context):
    source = embedded("bought the home, show that person’s name, identifying")
    val = fact(
        context,
        "home_mortgage_interest_seller_info.line_1",
        type="text",
        label="Home mortgage interest not reported on Form 1098 - seller name, identifying number, and address (line 1)",
    )
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])


@field_rule(
    target="ny.source_documents.it196_2025_fill_in.page_1.field_18",
    type="text",
    mode="user_entry",
)
def it196_page_1_line_11_seller_info_line_2(context):
    source = embedded("number, and address")
    val = fact(
        context,
        "home_mortgage_interest_seller_info.line_2",
        type="text",
        label="Home mortgage interest not reported on Form 1098 - seller name, identifying number, and address (line 2)",
    )
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])


@field_rule(
    target="ny.source_documents.it196_2025_fill_in.page_1.field_19",
    type="money",
    mode="user_entry",
)
def it196_page_1_line_11_mortgage_interest_not_1098(context):
    source = embedded("11 Home mortgage interest not reported to you on federal")
    val = fact(
        context,
        "home_mortgage_interest_not_reported_form_1098",
        type="money",
        label="Home mortgage interest not reported to you on federal Form 1098",
    )
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])


@field_rule(
    target="ny.source_documents.it196_2025_fill_in.page_1.field_20",
    type="money",
    mode="user_entry",
)
def it196_page_1_line_12_points_not_1098(context):
    source = embedded(
        "12 Points not reported to you on federal Form 1098 ............. 12"
    )
    val = fact(
        context,
        "points_not_reported_form_1098",
        type="money",
        label="Points not reported to you on federal Form 1098",
    )
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(
    target="ny.source_documents.it196_2025_fill_in.page_1.field_21",
    type="money",
    mode="user_entry",
)
def it196_page_1_line_14_investment_interest(context):
    source = embedded("14 Investment interest ........................................................... 14")
    val = fact(
        context,
        "investment_interest",
        type="money",
        label="Investment interest",
    )
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])


@field_rule(
    target="ny.source_documents.it196_2025_fill_in.page_1.field_22",
    type="money",
    mode="calculated",
    provides="total_interest_paid",
)
def it196_page_1_line_15_total_interest(context):
    source = embedded("15 Add lines 10 through 14 .............................................................................................................. 15")
    line_10_raw = field(context, "ny.source_documents.it196_2025_fill_in.page_1.field_16", type="money")
    line_11_raw = field(context, "ny.source_documents.it196_2025_fill_in.page_1.field_19", type="money")
    line_12_raw = field(context, "ny.source_documents.it196_2025_fill_in.page_1.field_20", type="money")
    line_14_raw = field(context, "ny.source_documents.it196_2025_fill_in.page_1.field_21", type="money")
    if (
        line_10_raw is None
        and line_11_raw is None
        and line_12_raw is None
        and line_14_raw is None
    ):
        return no_value(evidence=[source])
    line_10 = field(context, "ny.source_documents.it196_2025_fill_in.page_1.field_16", type="money", blank="zero")
    line_11 = field(context, "ny.source_documents.it196_2025_fill_in.page_1.field_19", type="money", blank="zero")
    line_12 = field(context, "ny.source_documents.it196_2025_fill_in.page_1.field_20", type="money", blank="zero")
    line_14 = field(context, "ny.source_documents.it196_2025_fill_in.page_1.field_21", type="money", blank="zero")
    return value(line_10 + line_11 + line_12 + line_14, evidence=[source])


@field_rule(
    target="ny.source_documents.it196_2025_fill_in.page_1.field_23",
    type="money",
    mode="user_entry",
)
def it196_page_1_line_16_gifts_by_cash_or_check(context):
    source = embedded("16 Gifts by cash or check ...................................................... 16")
    val = fact(
        context,
        "gifts_to_charity_cash_or_check",
        type="money",
        label="Gifts by cash or check",
    )
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])


@field_rule(
    target="ny.source_documents.it196_2025_fill_in.page_1.field_24",
    type="money",
    mode="user_entry",
)
def it196_page_1_line_16a_qualified_contributions(context):
    source = embedded("16a Qualified contributions")
    val = fact(
        context,
        "qualified_charitable_contributions_in_line_16",
        type="money",
        label="Qualified contributions included in line 16",
    )
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])


@field_rule(
    target="ny.source_documents.it196_2025_fill_in.page_1.field_25",
    type="money",
    mode="user_entry",
)
def it196_page_1_line_16b_charitable_gifts_trust_fund_contributions(context):
    source = embedded("16b Contributions to New")
    val = fact(
        context,
        "charitable_gifts_trust_fund_contributions_in_line_16a",
        type="money",
        label="Contributions to New York Charitable Gifts Trust Fund included in line 16a",
    )
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(
    target="ny.source_documents.it196_2025_fill_in.page_1.field_26",
    type="money",
    mode="user_entry",
)
def it196_page_1_line_17_gifts_other_than_cash(context):
    source = embedded("17 Other than by cash or check ............................................. 17")
    val = fact(
        context,
        "gifts_to_charity_noncash",
        type="money",
        label="Other than by cash or check",
    )
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])


@field_rule(
    target="ny.source_documents.it196_2025_fill_in.page_1.field_27",
    type="money",
    mode="user_entry",
)
def it196_page_1_line_18_charitable_carryover(context):
    source = embedded("18 Carryover from prior year .................................................. 18")
    val = fact(
        context,
        "charitable_contributions_prior_year_carryover",
        type="money",
        label="Carryover from prior year",
    )
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])


@field_rule(
    target="ny.source_documents.it196_2025_fill_in.page_1.field_28",
    type="money",
    mode="calculated",
    provides="total_charitable_contributions",
)
def it196_page_1_line_19_total_gifts_to_charity(context):
    source = embedded("19 Add lines 16, 17, and 18 ............................................................................................................. 19")
    line_16_raw = field(context, "ny.source_documents.it196_2025_fill_in.page_1.field_23", type="money")
    line_17_raw = field(context, "ny.source_documents.it196_2025_fill_in.page_1.field_26", type="money")
    line_18_raw = field(context, "ny.source_documents.it196_2025_fill_in.page_1.field_27", type="money")
    if line_16_raw is None and line_17_raw is None and line_18_raw is None:
        return no_value(evidence=[source])
    line_16 = field(context, "ny.source_documents.it196_2025_fill_in.page_1.field_23", type="money", blank="zero")
    line_17 = field(context, "ny.source_documents.it196_2025_fill_in.page_1.field_26", type="money", blank="zero")
    line_18 = field(context, "ny.source_documents.it196_2025_fill_in.page_1.field_27", type="money", blank="zero")
    return value(line_16 + line_17 + line_18, evidence=[source])


@field_rule(
    target="ny.source_documents.it196_2025_fill_in.page_2.field_1",
    type="text",
    mode="copied",
)
def it196_page_2_taxpayer_ssn(context):
    source = embedded("Your Social Security number")
    ssn = fact(context, "taxpayer_ssn", type="text", label="Your Social Security number")
    if ssn is None:
        return no_value(evidence=[source])
    return value(ssn, evidence=[source])


@field_rule(
    target="ny.source_documents.it196_2025_fill_in.page_2.field_2",
    type="money",
    mode="user_entry",
)
def it196_page_2_line_20_casualty_theft_losses(context):
    source = embedded("20 Casualty or theft loss(es) other than federal qualified disaster losses (see instructions)")
    val = fact(
        context,
        "casualty_or_theft_losses_other_than_federal_qualified_disaster_losses",
        type="money",
        label="Casualty or theft loss(es) other than federal qualified disaster losses (see instructions)",
    )
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(
    target="ny.source_documents.it196_2025_fill_in.page_2.field_3",
    type="money",
    mode="user_entry",
)
def it196_page_2_line_21_unreimbursed_employee_expenses(context):
    source = embedded("union dues, etc. 21")
    val = fact(
        context,
        "unreimbursed_employee_expenses",
        type="money",
        label="Unreimbursed employee expenses – job travel, union dues, etc.",
    )
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])


@field_rule(
    target="ny.source_documents.it196_2025_fill_in.page_2.field_4",
    type="money",
    mode="user_entry",
)
def it196_page_2_line_22_job_related_education_expenses(context):
    source = embedded("22 Job related education expenses 22")
    val = fact(
        context,
        "job_related_education_expenses",
        type="money",
        label="Job related education expenses",
    )
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])


@field_rule(
    target="ny.source_documents.it196_2025_fill_in.page_2.field_5",
    type="money",
    mode="user_entry",
)
def it196_page_2_line_23_tax_preparation_fees(context):
    source = embedded("23 Tax preparation fees 23")
    val = fact(
        context,
        "tax_preparation_fees",
        type="money",
        label="Tax preparation fees",
    )
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(
    target="ny.source_documents.it196_2025_fill_in.page_2.field_6",
    type="text",
    mode="user_entry",
)
def it196_page_2_line_24_other_expenses_description_1(context):
    source = embedded("24 Other expenses – investment, safe deposit box, etc.")
    desc = fact(
        context,
        "other_expenses_type_and_amount_description.line_1",
        type="text",
        label="Other expenses – investment, safe deposit box, etc. List type and amount",
    )
    if desc is None:
        return no_value(evidence=[source])
    return value(desc, evidence=[source])


@field_rule(
    target="ny.source_documents.it196_2025_fill_in.page_2.field_7",
    type="text",
    mode="user_entry",
)
def it196_page_2_line_24_other_expenses_description_2(context):
    source = embedded("24 Other expenses – investment, safe deposit box, etc.")
    desc = fact(
        context,
        "other_expenses_type_and_amount_description.line_2",
        type="text",
        label="Other expenses – investment, safe deposit box, etc. List type and amount (line 2)",
    )
    if desc is None:
        return no_value(evidence=[source])
    return value(desc, evidence=[source])


@field_rule(
    target="ny.source_documents.it196_2025_fill_in.page_2.field_8",
    type="money",
    mode="user_entry",
)
def it196_page_2_line_24_other_expenses(context):
    source = embedded("24 Other expenses – investment, safe deposit box, etc.")
    expenses = fact(
        context,
        "other_expenses",
        type="money",
        label="Other expenses – investment, safe deposit box, etc.",
    )
    if expenses is None:
        return no_value(evidence=[source])
    return value(expenses, evidence=[source])


@field_rule(
    target="ny.source_documents.it196_2025_fill_in.page_2.field_9",
    type="money",
    mode="calculated",
    provides="total_job_expenses_and_certain_miscellaneous_deductions",
)
def it196_page_2_line_25_total_job_and_misc_expenses(context):
    source = embedded("25 Add lines 21 through 24")
    line_21_raw = field(
        context,
        "ny.source_documents.it196_2025_fill_in.page_2.field_3",
        type="money",
    )
    line_22_raw = field(
        context,
        "ny.source_documents.it196_2025_fill_in.page_2.field_4",
        type="money",
    )
    line_23_raw = field(
        context,
        "ny.source_documents.it196_2025_fill_in.page_2.field_5",
        type="money",
    )
    line_24_raw = field(
        context,
        "ny.source_documents.it196_2025_fill_in.page_2.field_8",
        type="money",
    )
    if (
        line_21_raw is None
        and line_22_raw is None
        and line_23_raw is None
        and line_24_raw is None
    ):
        return no_value(evidence=[source])
    line_21 = field(
        context,
        "ny.source_documents.it196_2025_fill_in.page_2.field_3",
        type="money",
        blank="zero",
    )
    line_22 = field(
        context,
        "ny.source_documents.it196_2025_fill_in.page_2.field_4",
        type="money",
        blank="zero",
    )
    line_23 = field(
        context,
        "ny.source_documents.it196_2025_fill_in.page_2.field_5",
        type="money",
        blank="zero",
    )
    line_24 = field(
        context,
        "ny.source_documents.it196_2025_fill_in.page_2.field_8",
        type="money",
        blank="zero",
    )
    return value(line_21 + line_22 + line_23 + line_24, evidence=[source])


@field_rule(
    target="ny.source_documents.it196_2025_fill_in.page_2.field_10",
    type="money",
    mode="copied",
)
def it196_page_2_line_26_fagi(context):
    source = embedded("26 Enter amount from Form IT-201 or IT-203, line 19")
    val = semantic_value(context, "federal_adjusted_gross_income", type="money")
    if val is None:
        val = semantic_value(context, "federal_adjusted_gross_income.federal", type="money")
    if val is None:
        val = fact(
            context,
            "federal_adjusted_gross_income_miscellaneous_deductions",
            type="money",
            label="Enter amount from Form IT-201 or IT-203, line 19",
        )
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(
    target="ny.source_documents.it196_2025_fill_in.page_2.field_11",
    type="money",
    mode="calculated",
    provides="miscellaneous_deductions_limitation",
)
def it196_page_2_line_27_misc_deductions_limitation(context):
    source = embedded("27 Multiply line 26 by 2% (0.02)")
    line_26 = field(
        context,
        "ny.source_documents.it196_2025_fill_in.page_2.field_10",
        type="money",
    )
    if line_26 is None:
        return no_value(evidence=[source])
    if line_26 <= 0:
        return value(dollars(0), evidence=[source])
    return value(round_dollars(line_26 * 0.02), evidence=[source])


@field_rule(
    target="ny.source_documents.it196_2025_fill_in.page_2.field_12",
    type="money",
    mode="calculated",
    provides="deductible_job_expenses_and_miscellaneous_deductions",
)
def it196_page_2_line_28_deductible_job_expenses(context):
    source = embedded("28 Subtract line 27 from line 25 (if line 27 is more than line 25, leave blank)")
    line_25 = field(
        context,
        "ny.source_documents.it196_2025_fill_in.page_2.field_9",
        type="money",
    )
    line_27 = field(
        context,
        "ny.source_documents.it196_2025_fill_in.page_2.field_11",
        type="money",
    )
    if line_25 is None or line_27 is None:
        return no_value(evidence=[source])
    if line_27 >= line_25:
        return no_value(evidence=[source])
    return value(line_25 - line_27, evidence=[source])


@field_rule(
    target="ny.source_documents.it196_2025_fill_in.page_2.field_13",
    type="money",
    mode="user_entry",
)
def it196_page_2_line_29_gambling_losses(context):
    source = embedded("29 Gambling losses (see instructions)")
    val = fact(
        context,
        "gambling_losses",
        type="money",
        label="Gambling losses (see instructions)",
    )
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])


@field_rule(
    target="ny.source_documents.it196_2025_fill_in.page_2.field_14",
    type="money",
    mode="user_entry",
)
def it196_page_2_line_30_casualty_theft_losses(context):
    source = embedded("30 Casualty and theft losses of income-producing property")
    val = fact(
        context,
        "casualty_and_theft_losses_income_producing_property",
        type="money",
        label="Casualty and theft losses of income-producing property (see instructions)",
    )
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])


@field_rule(
    target="ny.source_documents.it196_2025_fill_in.page_2.field_15",
    type="money",
    mode="user_entry",
)
def it196_page_2_line_31_estate_tax(context):
    source = embedded("31 Federal estate tax on income in respect of a decedent")
    val = fact(
        context,
        "federal_estate_tax_income_in_respect_of_decedent",
        type="money",
        label="Federal estate tax on income in respect of a decedent (see instructions)",
    )
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(
    target="ny.source_documents.it196_2025_fill_in.page_2.field_16",
    type="money",
    mode="user_entry",
)
def it196_page_2_line_32_amortizable_bond_premiums(context):
    source = embedded("32 Deduction for amortizable bond premiums (see instructions) 32")
    val = fact(
        context,
        "amortizable_bond_premiums_deduction",
        type="money",
        label="Deduction for amortizable bond premiums (see instructions)",
    )
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])


@field_rule(
    target="ny.source_documents.it196_2025_fill_in.page_2.field_17",
    type="money",
    mode="user_entry",
)
def it196_page_2_line_33_ordinary_loss_debt_instrument(context):
    source = embedded("debt instrument or an inflation-indexed debt instrument 33")
    val = fact(
        context,
        "ordinary_loss_contingent_payment_or_inflation_indexed_debt_instrument",
        type="money",
        label="An ordinary loss attributable to a contingent payment debt instrument or an inflation-indexed debt instrument",
    )
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])


@field_rule(
    target="ny.source_documents.it196_2025_fill_in.page_2.field_18",
    type="money",
    mode="user_entry",
)
def it196_page_2_line_34_claim_of_right_repayment(context):
    source = embedded("right if over $3000 (see instructions) 34")
    val = fact(
        context,
        "repayment_under_claim_of_right_deduction",
        type="money",
        label="Deduction for repayment of amounts under a claim of right if over $3000 (see instructions)",
    )
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])


@field_rule(
    target="ny.source_documents.it196_2025_fill_in.page_2.field_19",
    type="money",
    mode="user_entry",
)
def it196_page_2_line_35_unrecovered_pension_investments(context):
    source = embedded("35 Certain unrecovered investments in a pension (see instructions) 35")
    val = fact(
        context,
        "unrecovered_investments_in_pension",
        type="money",
        label="Certain unrecovered investments in a pension (see instructions)",
    )
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])


@field_rule(
    target="ny.source_documents.it196_2025_fill_in.page_2.field_20",
    type="money",
    mode="user_entry",
)
def it196_page_2_line_36_impairment_related_work_expenses(context):
    source = embedded("(see instructions) 36")
    val = fact(
        context,
        "impairment_related_work_expenses",
        type="money",
        label="Impairment-related work expenses of a disabled person (see instructions)",
    )
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(
    target="ny.source_documents.it196_2025_fill_in.page_2.field_21",
    type="money",
    mode="user_entry",
)
def it196_page_2_line_37_disaster_loss(context):
    source = embedded("37 Federal qualified disaster loss (see instructions)")
    val = fact(
        context,
        "federal_qualified_disaster_loss",
        type="money",
        label="Federal qualified disaster loss (see instructions)",
    )
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])


@field_rule(
    target="ny.source_documents.it196_2025_fill_in.page_2.field_22",
    type="money",
    mode="user_entry",
)
def it196_page_2_line_38_partnership_deductions(context):
    source = embedded("38 Other itemized deductions from partnerships (see instructions)")
    val = fact(
        context,
        "other_itemized_deductions_from_partnerships",
        type="money",
        label="Other itemized deductions from partnerships (see instructions)",
    )
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])


@field_rule(
    target="ny.source_documents.it196_2025_fill_in.page_2.field_23",
    type="money",
    mode="calculated",
    provides="total_other_itemized_deductions",
)
def it196_page_2_line_39_total_other_itemized_deductions(context):
    source = embedded("39 Add lines 29 through 38")
    l29_raw = field(
        context,
        "ny.source_documents.it196_2025_fill_in.page_2.field_13",
        type="money",
    )
    l30_raw = field(
        context,
        "ny.source_documents.it196_2025_fill_in.page_2.field_14",
        type="money",
    )
    l31_raw = field(
        context,
        "ny.source_documents.it196_2025_fill_in.page_2.field_15",
        type="money",
    )
    l32_raw = field(
        context,
        "ny.source_documents.it196_2025_fill_in.page_2.field_16",
        type="money",
    )
    l33_raw = field(
        context,
        "ny.source_documents.it196_2025_fill_in.page_2.field_17",
        type="money",
    )
    l34_raw = field(
        context,
        "ny.source_documents.it196_2025_fill_in.page_2.field_18",
        type="money",
    )
    l35_raw = field(
        context,
        "ny.source_documents.it196_2025_fill_in.page_2.field_19",
        type="money",
    )
    l36_raw = field(
        context,
        "ny.source_documents.it196_2025_fill_in.page_2.field_20",
        type="money",
    )
    l37_raw = field(
        context,
        "ny.source_documents.it196_2025_fill_in.page_2.field_21",
        type="money",
    )
    l38_raw = field(
        context,
        "ny.source_documents.it196_2025_fill_in.page_2.field_22",
        type="money",
    )
    if (
        l29_raw is None
        and l30_raw is None
        and l31_raw is None
        and l32_raw is None
        and l33_raw is None
        and l34_raw is None
        and l35_raw is None
        and l36_raw is None
        and l37_raw is None
        and l38_raw is None
    ):
        return no_value(evidence=[source])
    l29 = field(
        context,
        "ny.source_documents.it196_2025_fill_in.page_2.field_13",
        type="money",
        blank="zero",
    )
    l30 = field(
        context,
        "ny.source_documents.it196_2025_fill_in.page_2.field_14",
        type="money",
        blank="zero",
    )
    l31 = field(
        context,
        "ny.source_documents.it196_2025_fill_in.page_2.field_15",
        type="money",
        blank="zero",
    )
    l32 = field(
        context,
        "ny.source_documents.it196_2025_fill_in.page_2.field_16",
        type="money",
        blank="zero",
    )
    l33 = field(
        context,
        "ny.source_documents.it196_2025_fill_in.page_2.field_17",
        type="money",
        blank="zero",
    )
    l34 = field(
        context,
        "ny.source_documents.it196_2025_fill_in.page_2.field_18",
        type="money",
        blank="zero",
    )
    l35 = field(
        context,
        "ny.source_documents.it196_2025_fill_in.page_2.field_19",
        type="money",
        blank="zero",
    )
    l36 = field(
        context,
        "ny.source_documents.it196_2025_fill_in.page_2.field_20",
        type="money",
        blank="zero",
    )
    l37 = field(
        context,
        "ny.source_documents.it196_2025_fill_in.page_2.field_21",
        type="money",
        blank="zero",
    )
    l38 = field(
        context,
        "ny.source_documents.it196_2025_fill_in.page_2.field_22",
        type="money",
        blank="zero",
    )
    return value(
        l29 + l30 + l31 + l32 + l33 + l34 + l35 + l36 + l37 + l38,
        evidence=[source],
    )


@field_rule(
    target="ny.source_documents.it196_2025_fill_in.page_2.field_24",
    type="choice",
    mode="choice",
)
def it196_page_2_over_line19_no(context):
    source = embedded(
        "Is Form IT-201 or IT-203, line 19, over $204,400? (Mark an X in the appropriate box)"
    )
    ans = choice(
        context,
        "federal_agi_over_itemized_deduction_limit",
        label="Is Form IT-201 or IT-203, line 19, over $204,400?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if ans == "no":
        return value("no", evidence=[source])
    return no_value(evidence=[source])


@field_rule(
    target="ny.source_documents.it196_2025_fill_in.page_2.field_25",
    type="choice",
    mode="choice",
)
def it196_page_2_over_line19_yes(context):
    source = embedded(
        "Is Form IT-201 or IT-203, line 19, over $204,400? (Mark an X in the appropriate box)"
    )
    ans = choice(
        context,
        "federal_agi_over_itemized_deduction_limit",
        label="Is Form IT-201 or IT-203, line 19, over $204,400?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if ans == "yes":
        return value("yes", evidence=[source])
    return no_value(evidence=[source])

@field_rule(target='ny.source_documents.it196_2025_fill_in.page_2.field_26', type='money', mode='calculated', provides='total_itemized_deductions')
def it196_page_2_line_40_total_itemized_deductions(context):
    source_line_4 = instruction('ny.source_documents.it196i_2025.section_0024', '4 Multiply line 3 by 80% (.80)')
    source_line_6 = instruction('ny.source_documents.it196i_2025.section_0024', '6 Enter $408,850 if married filing\njointly or qualifying surviving\nspouse; $374,800 if head of\nhousehold; $340,700 if single;\nor $204,400 if married filing\nseparately')
    source_line_8 = instruction('ny.source_documents.it196i_2025.section_0024', '8 Multiply line 7 by 3% (.03)')
    source_line_10 = instruction('ny.source_documents.it196i_2025.section_0024', '10 Total itemized deductions. Subtract line 9\nfrom line 1. Enter the result here and on\nForm IT-196, line 40')
    l4_raw = field(context, 'ny.source_documents.it196_2025_fill_in.page_1.field_6', type='money')
    l9_raw = field(context, 'ny.source_documents.it196_2025_fill_in.page_1.field_15', type='money')
    l15_raw = field(context, 'ny.source_documents.it196_2025_fill_in.page_1.field_22', type='money')
    l19_raw = field(context, 'ny.source_documents.it196_2025_fill_in.page_1.field_28', type='money')
    l20_raw = field(context, 'ny.source_documents.it196_2025_fill_in.page_2.field_2', type='money')
    l28_raw = field(context, 'ny.source_documents.it196_2025_fill_in.page_2.field_12', type='money')
    l39_raw = field(context, 'ny.source_documents.it196_2025_fill_in.page_2.field_23', type='money')
    if l4_raw is None and l9_raw is None and (l15_raw is None) and (l19_raw is None) and (l20_raw is None) and (l28_raw is None) and (l39_raw is None):
        return no_value(evidence=[source_line_10])
    l4 = field(context, 'ny.source_documents.it196_2025_fill_in.page_1.field_6', type='money', blank='zero')
    l9 = field(context, 'ny.source_documents.it196_2025_fill_in.page_1.field_15', type='money', blank='zero')
    l15 = field(context, 'ny.source_documents.it196_2025_fill_in.page_1.field_22', type='money', blank='zero')
    l19 = field(context, 'ny.source_documents.it196_2025_fill_in.page_1.field_28', type='money', blank='zero')
    l20 = field(context, 'ny.source_documents.it196_2025_fill_in.page_2.field_2', type='money', blank='zero')
    l28 = field(context, 'ny.source_documents.it196_2025_fill_in.page_2.field_12', type='money', blank='zero')
    l39 = field(context, 'ny.source_documents.it196_2025_fill_in.page_2.field_23', type='money', blank='zero')
    ws_line_1 = l4 + l9 + l15 + l19 + l20 + l28 + l39
    l14 = field(context, 'ny.source_documents.it196_2025_fill_in.page_1.field_21', type='money', blank='zero')
    l16a = field(context, 'ny.source_documents.it196_2025_fill_in.page_1.field_24', type='money', blank='zero')
    l29 = field(context, 'ny.source_documents.it196_2025_fill_in.page_2.field_13', type='money', blank='zero')
    l30 = field(context, 'ny.source_documents.it196_2025_fill_in.page_2.field_14', type='money', blank='zero')
    l37 = field(context, 'ny.source_documents.it196_2025_fill_in.page_2.field_21', type='money', blank='zero')
    ws_line_2 = l4 + l14 + l16a + l20 + l29 + l30 + l37
    citations = [source_line_10, source_line_6, source_line_4, source_line_8]
    if ws_line_2 >= ws_line_1:
        return value(ws_line_1, evidence=[source_line_10, source_line_6, source_line_4, source_line_8])
    ws_line_3 = ws_line_1 - ws_line_2
    ws_line_4 = round_dollars(ws_line_3 * 0.8)
    fagi = field(context, 'ny.source_documents.it196_2025_fill_in.page_1.field_4', type='money')
    status = choice(context, 'filing_status', label='Filing status', options={'single': 'Single', 'married_filing_jointly': 'Married filing joint', 'married_filing_separately': 'Married filing separate', 'head_of_household': 'Head of household', 'qualifying_surviving_spouse': 'Qualifying surviving spouse'})
    if status == 'married_filing_jointly' or status == 'qualifying_surviving_spouse':
        threshold = dollars(408850)
    elif status == 'head_of_household':
        threshold = dollars(374800)
    elif status == 'single':
        threshold = dollars(340700)
    elif status == 'married_filing_separately':
        threshold = dollars(204400)
    else:
        threshold = None
    if fagi is None or threshold is None or fagi <= threshold:
        return value(ws_line_1, evidence=[source_line_10, source_line_6, source_line_4, source_line_8])
    ws_line_7 = fagi - threshold
    ws_line_8 = round_dollars(ws_line_7 * 0.03)
    ws_line_9 = min(ws_line_4, ws_line_8)
    ws_line_10 = max(dollars(0), ws_line_1 - ws_line_9)
    return value(ws_line_10, evidence=[source_line_10, source_line_6, source_line_4, source_line_8])

@field_rule(
    target="ny.source_documents.it196_2025_fill_in.page_3.field_1",
    type="text",
    mode="copied",
)
def it196_page_3_taxpayer_ssn(context):
    source = embedded("Your Social Security number")
    ssn = fact(context, "taxpayer_ssn", type="text", label="Your Social Security number")
    if ssn is None:
        return no_value(evidence=[source])
    return value(ssn, evidence=[source])

@field_rule(target='ny.source_documents.it196_2025_fill_in.page_3.field_2', type='money', mode='calculated', provides='subtraction_adjustments_to_itemized_deductions')
def it196_page_3_line_41_subtraction_adjustments(context):
    source_sec_0025 = instruction('ny.source_documents.it196i_2025.section_0025', 'Add the amounts of the adjustments described in items A\nthrough F below that you included in lines 1 through 40.')
    source_sec_0027_less = instruction('ny.source_documents.it196i_2025.section_0027', 'If the amount on Form IT-201, line 19 or IT-203, line 19\n(Federal amount column) is equal to or less than the\napplicable amount in Table 1 below based on your filing\nstatus, enter the total of your subtraction adjustments on\nline 41.')
    source_sec_0027_more = instruction('ny.source_documents.it196i_2025.section_0027', 'If the amount on Form IT-201, line 19 or IT-203, line 19\n(Federal amount column) is more than the applicable\namount in Table 1 below based on your filing status, you must\ncomplete Worksheet 2 below.')
    source_ws_line_4 = instruction('ny.source_documents.it196i_2025.section_0024', '4 Multiply line 3 by 80% (.80)')
    source_ws_line_8 = instruction('ny.source_documents.it196i_2025.section_0024', '8 Multiply line 7 by 3% (.03)')
    source_ws2_line_11 = instruction('ny.source_documents.it196i_2025.section_0029', '11 Add lines 8, 9, and 10.\nEnter the total on Form IT-196, line 41..1 1')
    line_40 = field(context, 'ny.source_documents.it196_2025_fill_in.page_2.field_26', type='money')
    if line_40 is None:
        return no_value(evidence=[source_sec_0025])
    line_5 = field(context, 'ny.source_documents.it196_2025_fill_in.page_1.field_9', type='money', blank='zero')
    foreign_taxes = fact(context, 'foreign_income_taxes_included_in_line_8', type='money', label='Foreign income taxes included on Form IT-196, line 8')
    if foreign_taxes is None:
        foreign_taxes = dollars(0)
    adj_a = line_5 + foreign_taxes
    adj_b_c_e = fact(context, 'subtraction_adjustments_b_c_and_portion_of_e', type='money', label='Subtraction adjustments B, C, and portion of E included in lines 19, 28, and 39')
    if adj_b_c_e is None:
        adj_b_c_e = dollars(0)
    adj_d_e = fact(context, 'subtraction_adjustments_d_and_e_remainder', type='money', label='Subtraction adjustments D and E (excluding portion of E included in lines 19, 28, and 39)')
    if adj_d_e is None:
        adj_d_e = dollars(0)
    ws1_line_1 = fact(context, 'long_term_care_premiums_federal_schedule_a_line_1', type='money', label='Long-term care insurance premiums included on federal Schedule A, line 1')
    if ws1_line_1 is not None and ws1_line_1 > 0:
        ws1_line_2 = fact(context, 'medical_expenses_federal_schedule_a_line_1', type='money', label='Medical and dental expenses from federal Schedule A, line 1')
        if ws1_line_2 is None or ws1_line_2 <= 0:
            ws1_line_2 = field(context, 'ny.source_documents.it196_2025_fill_in.page_1.field_3', type='money', blank='zero')
        ws1_line_4 = fact(context, 'deductible_medical_expenses_federal_schedule_a_line_4', type='money', label='Deductible medical and dental expenses from federal Schedule A, line 4')
        if ws1_line_4 is None:
            ws1_line_4 = field(context, 'ny.source_documents.it196_2025_fill_in.page_1.field_6', type='money', blank='zero')
        if ws1_line_2 > 0:
            ws1_ratio = round_cents(dollars(100) * (ws1_line_1 / ws1_line_2)) / dollars(100)
            adj_f = round_dollars(ws1_line_4 * ws1_ratio)
        else:
            adj_f = dollars(0)
    else:
        adj_f = dollars(0)
    status = choice(context, 'filing_status', label='Filing status', options={'single': 'Single', 'married_filing_jointly': 'Married filing joint', 'married_filing_separately': 'Married filing separate', 'head_of_household': 'Head of household', 'qualifying_surviving_spouse': 'Qualifying surviving spouse'})
    if status == 'married_filing_jointly':
        table_status = 'married_filing_jointly'
    elif status == 'married_filing_separately':
        table_status = 'married_filing_separately'
    else:
        table_status = status
    applicable_amount = lookup(context, 'ny.formit196.table_1_line_41', keys=[table_status], type='money', column='applicable_amount')
    fagi = field(context, 'ny.source_documents.it196_2025_fill_in.page_1.field_4', type='money')
    if fagi is None:
        fagi = semantic_value(context, 'federal_adjusted_gross_income', type='money')
    if fagi is None:
        fagi = semantic_value(context, 'federal_adjusted_gross_income.federal', type='money')
    all_evidence = [source_sec_0025, source_sec_0027_less, source_sec_0027_more, source_ws_line_4, source_ws_line_8, source_ws2_line_11]
    if fagi is None or applicable_amount is None or fagi <= applicable_amount:
        total_subtractions = adj_a + adj_b_c_e + adj_d_e + adj_f
        return value(total_subtractions, evidence=[source_sec_0025, source_sec_0027_less, source_sec_0027_more, source_ws_line_4, source_ws_line_8, source_ws2_line_11])
    l4 = field(context, 'ny.source_documents.it196_2025_fill_in.page_1.field_6', type='money', blank='zero')
    l9 = field(context, 'ny.source_documents.it196_2025_fill_in.page_1.field_15', type='money', blank='zero')
    l15 = field(context, 'ny.source_documents.it196_2025_fill_in.page_1.field_22', type='money', blank='zero')
    l19 = field(context, 'ny.source_documents.it196_2025_fill_in.page_1.field_28', type='money', blank='zero')
    l20 = field(context, 'ny.source_documents.it196_2025_fill_in.page_2.field_2', type='money', blank='zero')
    l28 = field(context, 'ny.source_documents.it196_2025_fill_in.page_2.field_12', type='money', blank='zero')
    l39 = field(context, 'ny.source_documents.it196_2025_fill_in.page_2.field_23', type='money', blank='zero')
    ws_line_1 = l4 + l9 + l15 + l19 + l20 + l28 + l39
    l14 = field(context, 'ny.source_documents.it196_2025_fill_in.page_1.field_21', type='money', blank='zero')
    l16a = field(context, 'ny.source_documents.it196_2025_fill_in.page_1.field_24', type='money', blank='zero')
    l29 = field(context, 'ny.source_documents.it196_2025_fill_in.page_2.field_13', type='money', blank='zero')
    l30 = field(context, 'ny.source_documents.it196_2025_fill_in.page_2.field_14', type='money', blank='zero')
    l37 = field(context, 'ny.source_documents.it196_2025_fill_in.page_2.field_21', type='money', blank='zero')
    ws_line_2 = l4 + l14 + l16a + l20 + l29 + l30 + l37
    if ws_line_2 >= ws_line_1:
        total_subtractions = adj_a + adj_b_c_e + adj_d_e + adj_f
        return value(total_subtractions, evidence=[source_sec_0025, source_sec_0027_less, source_sec_0027_more, source_ws_line_4, source_ws_line_8, source_ws2_line_11])
    ws_line_3 = ws_line_1 - ws_line_2
    ws_line_4 = round_dollars(ws_line_3 * 0.8)
    ws_line_7 = fagi - applicable_amount
    ws_line_8 = round_dollars(ws_line_7 * 0.03)
    ws_line_9 = min(ws_line_4, ws_line_8)
    ws2_line_1 = ws_line_9
    ws2_line_2 = ws_line_3
    if ws2_line_2 > 0:
        ws2_line_3 = round_cents(dollars(100) * (ws2_line_1 / ws2_line_2)) / dollars(100)
    else:
        ws2_line_3 = 0
    ws2_line_4 = adj_a
    ws2_line_5 = adj_b_c_e
    ws2_line_6 = ws2_line_4 + ws2_line_5
    ws2_line_7 = round_dollars(ws2_line_6 * ws2_line_3)
    ws2_line_8 = max(dollars(0), ws2_line_6 - ws2_line_7)
    ws2_line_9 = adj_d_e
    ws2_line_10 = adj_f
    ws2_line_11 = ws2_line_8 + ws2_line_9 + ws2_line_10
    return value(ws2_line_11, evidence=[source_sec_0025, source_sec_0027_less, source_sec_0027_more, source_ws_line_4, source_ws_line_8, source_ws2_line_11])

@field_rule(
    target="ny.source_documents.it196_2025_fill_in.page_3.field_3",
    type="money",
    mode="calculated",
    provides="itemized_deductions_less_subtraction_adjustments",
)
def it196_page_3_line_42_deductions_less_subtractions(context):
    source = instruction(
        "ny.source_documents.it196i_2025.section_0030",
        "Subtract line 41 from line 40 and enter the result. If you made no\nentry on line 41, enter the amount from line 40 on line 42.",
    )
    line_40 = field(
        context,
        "ny.source_documents.it196_2025_fill_in.page_2.field_26",
        type="money",
    )
    if line_40 is None:
        return no_value(evidence=[source])
    line_41 = field(
        context,
        "ny.source_documents.it196_2025_fill_in.page_3.field_2",
        type="money",
        blank="zero",
    )
    return value(max(dollars(0), line_40 - line_41), evidence=[source])


@field_rule(
    target="ny.source_documents.it196_2025_fill_in.page_3.field_4",
    type="money",
    mode="copied",
)
def it196_page_3_line_43_college_tuition_deduction(context):
    source = embedded(
        "43 College tuition itemized deduction (Form IT-203 filers only, IT-201 filers leave blank and skip to line 44)"
    )
    val = semantic_value(
        context, "college_tuition_itemized_deduction", type="money"
    )
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])


@field_rule(
    target="ny.source_documents.it196_2025_fill_in.page_3.field_5",
    type="money",
    mode="user_entry",
)
def it196_page_3_line_44_addition_adjustments(context):
    source = embedded(
        "44 Addition adjustments (see instructions) ......................................................................................... 44"
    )
    val = fact(
        context,
        "addition_adjustments_to_itemized_deductions",
        type="money",
        label="Addition adjustments (see instructions)",
    )
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])


@field_rule(
    target="ny.source_documents.it196_2025_fill_in.page_3.field_6",
    type="money",
    mode="calculated",
    provides="itemized_deductions_subtotal_after_additions",
)
def it196_page_3_line_45_subtotal_after_additions(context):
    source = embedded(
        "45 Add lines 42, 43, and 44 ............................................................................................................. 45"
    )
    l42_raw = field(
        context,
        "ny.source_documents.it196_2025_fill_in.page_3.field_3",
        type="money",
    )
    l43_raw = field(
        context,
        "ny.source_documents.it196_2025_fill_in.page_3.field_4",
        type="money",
    )
    l44_raw = field(
        context,
        "ny.source_documents.it196_2025_fill_in.page_3.field_5",
        type="money",
    )
    if l42_raw is None and l43_raw is None and l44_raw is None:
        return no_value(evidence=[source])
    l42 = field(
        context,
        "ny.source_documents.it196_2025_fill_in.page_3.field_3",
        type="money",
        blank="zero",
    )
    l43 = field(
        context,
        "ny.source_documents.it196_2025_fill_in.page_3.field_4",
        type="money",
        blank="zero",
    )
    l44 = field(
        context,
        "ny.source_documents.it196_2025_fill_in.page_3.field_5",
        type="money",
        blank="zero",
    )
    return value(l42 + l43 + l44, evidence=[source])

@field_rule(
    target="ny.source_documents.it196_2025_fill_in.page_3.field_7",
    type="money",
    mode="calculated",
    provides="itemized_deduction_adjustment",
)
def it196_page_3_line_46_itemized_deduction_adjustment(context):
    source_sec_30 = instruction(
        "ny.source_documents.it196i_2025.section_0030",
        "• $100,000 or less, leave line 46 blank and go to line 47;",
    )
    source_range_ws3 = instruction(
        "ny.source_documents.it196i_2025.section_0030",
        "• more than $100,000 but not more than $475,000, fill in\nWorksheet 3 below;",
    )
    source_range_ws4 = instruction(
        "ny.source_documents.it196i_2025.section_0030",
        "• more than $475,000 but not more than $525,000, fill in\nWorksheet 4 below;",
    )
    source_range_50 = instruction(
        "ny.source_documents.it196i_2025.section_0030",
        "• more than $525,000 but not more than $1,000,000, enter 50%\n(.50) of line 45 on line 46;",
    )
    source_range_over_1m = instruction(
        "ny.source_documents.it196i_2025.section_0030",
        "• more than $1,000,000, leave line 46 blank and go to line 47.",
    )
    source_ws3_line_2 = instruction(
        "ny.source_documents.it196i_2025.section_0031",
        "2 Filing status  or  enter $100,000 or\nfiling status  enter $150,000, or\nfiling status  or  enter $200,000",
    )
    source_ws3_line_3 = instruction(
        "ny.source_documents.it196i_2025.section_0031",
        "3 Subtract line 2 from line 1. (If line 2 is more\nthan line 1, leave line 46 blank. Do not continue\nwith this worksheet.)",
    )
    source_ws3_line_4 = instruction(
        "ny.source_documents.it196i_2025.section_0031",
        "4 Enter the lesser of line 3 or $50,000",
    )
    source_ws3_line_5 = instruction(
        "ny.source_documents.it196i_2025.section_0031",
        "5 Divide line 4 by $50,000 and round to\nthe fourth decimal place",
    )
    source_ws3_line_6 = instruction(
        "ny.source_documents.it196i_2025.section_0031",
        "6 Enter 25% (.25) of line 45",
    )
    source_ws3_line_7 = instruction(
        "ny.source_documents.it196i_2025.section_0031",
        "7 Multiply line 5 by line 6................................. 7\nEnter this amount on line 46.",
    )
    source_ws4_line_1 = instruction(
        "ny.source_documents.it196i_2025.section_0032",
        "1 Enter the excess of NYAGI over $475,000\n(cannot exceed $50,000)",
    )
    source_ws4_line_2 = instruction(
        "ny.source_documents.it196i_2025.section_0032",
        "2 Divide line 1 by $50,000 and round to the\nfourth decimal place",
    )
    source_ws4_line_3 = instruction(
        "ny.source_documents.it196i_2025.section_0032",
        "3 Enter 25% (.25) of line 45",
    )
    source_ws4_line_4 = instruction(
        "ny.source_documents.it196i_2025.section_0032",
        "4 Multiply line 2 by line 3",
    )
    source_ws4_line_5 = instruction(
        "ny.source_documents.it196i_2025.section_0032",
        "5 Add lines 3 and 4 ......................................... 5\nEnter this amount on line 46.",
    )

    nyagi = semantic_value(context, "new_york_adjusted_gross_income", type="money")
    if nyagi is None:
        nyagi = semantic_value(
            context, "new_york_adjusted_gross_income_federal", type="money"
        )
    if nyagi is None:
        nyagi = semantic_value(
            context, "new_york_adjusted_gross_income_nys", type="money"
        )
    if nyagi is None:
        return no_value(evidence=[source_sec_30])

    if nyagi <= dollars(100000):
        return no_value(evidence=[source_sec_30])

    if nyagi > dollars(1000000):
        return no_value(evidence=[source_range_over_1m])

    line_45 = field(
        context,
        "ny.source_documents.it196_2025_fill_in.page_3.field_6",
        type="money",
    )
    if line_45 is None:
        return no_value(evidence=[source_sec_30])

    if nyagi <= dollars(475000):
        status = choice(
            context,
            "filing_status",
            label="Filing status",
            options={
                "single": "Single",
                "married_filing_jointly": "Married filing joint",
                "married_filing_separately": "Married filing separate",
                "head_of_household": "Head of household",
                "qualifying_surviving_spouse": "Qualifying surviving spouse",
            },
        )
        if status == "single" or status == "married_filing_separately":
            ws3_line_2 = dollars(100000)
        elif status == "head_of_household":
            ws3_line_2 = dollars(150000)
        elif status == "married_filing_jointly" or status == "qualifying_surviving_spouse":
            ws3_line_2 = dollars(200000)
        else:
            ws3_line_2 = None

        if ws3_line_2 is None:
            return no_value(evidence=[source_ws3_line_2, source_range_ws3])

        if ws3_line_2 >= nyagi:
            return no_value(
                evidence=[source_ws3_line_3, source_ws3_line_2, source_range_ws3]
            )

        ws3_line_3 = nyagi - ws3_line_2
        ws3_line_4 = min(ws3_line_3, dollars(50000))
        ws3_line_5 = round_cents(dollars(100) * (ws3_line_4 / dollars(50000))) / dollars(100)
        ws3_line_6 = line_45 * 0.25
        ws3_line_7 = round_dollars(ws3_line_5 * ws3_line_6)
        return value(
            ws3_line_7,
            evidence=[
                source_range_ws3,
                source_ws3_line_2,
                source_ws3_line_3,
                source_ws3_line_4,
                source_ws3_line_5,
                source_ws3_line_6,
                source_ws3_line_7,
            ],
        )

    if nyagi <= dollars(525000):
        ws4_line_1 = min(nyagi - dollars(475000), dollars(50000))
        ws4_line_2 = round_cents(dollars(100) * (ws4_line_1 / dollars(50000))) / dollars(100)
        ws4_line_3 = line_45 * 0.25
        ws4_line_4 = ws4_line_2 * ws4_line_3
        ws4_line_5 = round_dollars(ws4_line_3 + ws4_line_4)
        return value(
            ws4_line_5,
            evidence=[
                source_range_ws4,
                source_ws4_line_1,
                source_ws4_line_2,
                source_ws4_line_3,
                source_ws4_line_4,
                source_ws4_line_5,
            ],
        )

    return value(
        round_dollars(line_45 * 0.50),
        evidence=[source_range_50],
    )

@field_rule(target='ny.source_documents.it196_2025_fill_in.page_3.field_8', type='money', mode='calculated', provides='itemized_deductions_after_adjustment')
def it196_page_3_line_47_itemized_deductions_after_adjustment(context):
    source_le_100k = instruction('ny.source_documents.it196i_2025.section_0033', '• $100,000 or less, enter the amount from line 45;')
    source_100k_1m = instruction('ny.source_documents.it196i_2025.section_0033', '• more than $100,000 but not more than $1,000,000, subtract\nline 46 from line 45;')
    source_1m_10m = instruction('ny.source_documents.it196i_2025.section_0033', '• more than $1,000,000, but not more than $10,000,000, enter\n50% of line 19;')
    source_gt_10m = instruction('ny.source_documents.it196i_2025.section_0033', '• more than $10,000,000, enter 25% of line 19.')
    all_evidence = [source_le_100k, source_100k_1m, source_1m_10m, source_gt_10m]
    nyagi = semantic_value(context, 'new_york_adjusted_gross_income', type='money')
    if nyagi is None:
        nyagi = semantic_value(context, 'new_york_adjusted_gross_income_federal', type='money')
    if nyagi is None:
        nyagi = semantic_value(context, 'new_york_adjusted_gross_income_nys', type='money')
    if nyagi is None:
        return no_value(evidence=[source_le_100k, source_100k_1m, source_1m_10m, source_gt_10m])
    line_45 = field(context, 'ny.source_documents.it196_2025_fill_in.page_3.field_6', type='money')
    if nyagi <= dollars(100000):
        if line_45 is None:
            return no_value(evidence=[source_le_100k, source_100k_1m, source_1m_10m, source_gt_10m])
        return value(line_45, evidence=[source_le_100k, source_100k_1m, source_1m_10m, source_gt_10m])
    if nyagi <= dollars(1000000):
        if line_45 is None:
            return no_value(evidence=[source_le_100k, source_100k_1m, source_1m_10m, source_gt_10m])
        line_46 = field(context, 'ny.source_documents.it196_2025_fill_in.page_3.field_7', type='money', blank='zero')
        return value(max(dollars(0), line_45 - line_46), evidence=[source_le_100k, source_100k_1m, source_1m_10m, source_gt_10m])
    line_19 = field(context, 'ny.source_documents.it196_2025_fill_in.page_1.field_28', type='money', blank='zero')
    if nyagi <= dollars(10000000):
        return value(round_dollars(line_19 * 0.5), evidence=[source_le_100k, source_100k_1m, source_1m_10m, source_gt_10m])
    return value(round_dollars(line_19 * 0.25), evidence=[source_le_100k, source_100k_1m, source_1m_10m, source_gt_10m])

@field_rule(target='ny.source_documents.it196_2025_fill_in.page_3.field_9', type='money', mode='copied')
def it196_page_3_line_48_college_tuition_deduction(context):
    source = embedded('48 College tuition itemized deduction (Form IT-201 filers only, IT-203 filers leave blank and skip to')
    elected = fact(
        context,
        'elect_college_tuition_itemized_deduction',
        type='boolean',
        label='Mark an X in this box only if you elect to claim the college tuition itemized deduction',
    )
    if not elected:
        return no_value(evidence=[source])
    val = semantic_value(context, 'total_qualified_college_tuition_expenses', type='money')
    if val is None:
        return no_value(evidence=[source])
    # IT-272-I Worksheet 1: apply NY itemized deduction high-AGI reduction to Line 48
    nyagi_48 = semantic_value(context, 'new_york_adjusted_gross_income', type='money')
    if nyagi_48 is not None:
        if nyagi_48 > dollars(1000000):
            return value(dollars(0), evidence=[source])
        status_48 = choice(
            context,
            'filing_status',
            label='Filing status',
            options={
                'single': 'Single',
                'married_filing_jointly': 'Married filing joint',
                'married_filing_separately': 'Married filing separate',
                'head_of_household': 'Head of household',
                'qualifying_surviving_spouse': 'Qualifying surviving spouse',
            },
        )
        if status_48 == 'married_filing_jointly' or status_48 == 'qualifying_surviving_spouse':
            t_48 = dollars(200000)
        elif status_48 == 'head_of_household':
            t_48 = dollars(150000)
        else:
            t_48 = dollars(100000)
        if nyagi_48 > dollars(525000):
            val = round_dollars(val * 0.50)
        elif nyagi_48 > dollars(475000):
            r48 = round_cents(dollars(100) * (min(nyagi_48 - dollars(475000), dollars(50000)) / dollars(50000))) / dollars(100)
            val = max(dollars(0), val - round_dollars(val * 0.25 + (val * 0.25) * r48))
        elif nyagi_48 > t_48:
            r48 = round_cents(dollars(100) * (min(nyagi_48 - t_48, dollars(50000)) / dollars(50000))) / dollars(100)
            val = max(dollars(0), val - round_dollars((val * 0.25) * r48))
    return value(val, evidence=[source])

@field_rule(target='ny.source_documents.it196_2025_fill_in.page_3.field_10', type='money', mode='calculated', provides='new_york_state_itemized_deduction')
def it196_page_3_line_49_nys_itemized_deduction(context):
    source = embedded('49 New York State itemized deduction (add lines 47 and 48; enter on Form IT-201, line 34 or')
    line_47_raw = field(context, 'ny.source_documents.it196_2025_fill_in.page_3.field_8', type='money')
    line_48_raw = field(context, 'ny.source_documents.it196_2025_fill_in.page_3.field_9', type='money')
    if line_47_raw is None and line_48_raw is None:
        return no_value(evidence=[source])
    line_47 = field(context, 'ny.source_documents.it196_2025_fill_in.page_3.field_8', type='money', blank='zero')
    line_48 = field(context, 'ny.source_documents.it196_2025_fill_in.page_3.field_9', type='money', blank='zero')
    return value(line_47 + line_48, evidence=[source])
