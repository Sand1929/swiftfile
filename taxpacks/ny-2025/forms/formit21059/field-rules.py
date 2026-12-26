@field_rule(target="ny.source_documents.it2105_9_2025_fill_in.page_1.field_1", type="text", mode="copied")
def taxpayer_name(context):
    name = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name as shown on income tax return or sales and use tax return",
    )
    cite = embedded("Name(s) as shown on return")
    if name is None:
        return no_value(evidence=[cite])
    return value(name, evidence=[cite])

@field_rule(target="ny.source_documents.it2105_9_2025_fill_in.page_1.field_2", type="text", mode="copied")
def taxpayer_id(context):
    ident = fact(
        context,
        "taxpayer_id",
        type="text",
        label="Social Security or employer identification number",
    )
    cite = embedded("Identification number (SSN or EIN)")
    if ident is None:
        return no_value(evidence=[cite])
    return value(ident, evidence=[cite])

@field_rule(target="ny.source_documents.it2105_9_2025_fill_in.page_1.field_3", type="money", mode="calculated")
def total_tax_before_withholding_and_estimated_tax_payments(context):
    cite = embedded("1 Total tax from your 2025 return before withholding and estimated tax payments (caution: see instructions) .....................")
    tax = fact(
        context,
        "total_tax_before_withholding_and_estimated_tax_payments",
        type="money",
        label="Total tax from your 2025 return before withholding and estimated tax payments (caution: see instructions)",
    )
    if tax is not None:
        return value(tax, evidence=[cite])
    nys_201 = semantic_value(context, "total_nys_taxes", type="money")
    if nys_201 is not None:
        nyc_ynk_201 = semantic_value(context, "total_nyc_yonkers_taxes_surcharges_and_mctmt", type="money", blank="zero")
        return value(nys_201 + nyc_ynk_201, evidence=[cite])
    nys_203 = semantic_value(context, "total_new_york_state_taxes", type="money")
    if nys_203 is not None:
        nyc_ynk_203 = semantic_value(context, "total_nyc_yonkers_taxes_surcharges_and_mctmt", type="money", blank="zero")
        return value(nys_203 + nyc_ynk_203, evidence=[cite])
    return no_value(evidence=[cite])

@field_rule(target="ny.source_documents.it2105_9_2025_fill_in.page_1.field_4", type="money", mode="copied")
def empire_state_child_credit(context):
    credit = semantic_value(context, "empire_state_child_credit", type="money")
    cite = embedded("2 Empire State child credit (from Form IT-201, line 63) ...........................................................")
    if credit is None:
        return no_value(evidence=[cite])
    return value(credit, evidence=[cite])

@field_rule(target="ny.source_documents.it2105_9_2025_fill_in.page_1.field_5", type="money", mode="copied")
def nys_nyc_child_and_dependent_care_credit(context):
    credit = semantic_value(
        context,
        "total_refundable_nys_and_nyc_child_and_dependent_care_credit",
        type="money",
    )
    if credit is None:
        credit = semantic_value(
            context,
            "nys_child_and_dependent_care_credit",
            type="money",
        )
    if credit is None:
        credit = fact(
            context,
            "nys_nyc_child_and_dependent_care_credit",
            type="money",
            label="NYS/NYC child and dependent care credit",
        )
    cite = embedded("3 NYS/NYC child and dependent care credit (from Form IT-201, line 64) .................................")
    if credit is None:
        return no_value(evidence=[cite])
    return value(credit, evidence=[cite])

@field_rule(target="ny.source_documents.it2105_9_2025_fill_in.page_1.field_6", type="money", mode="copied")
def nys_earned_income_credit(context):
    credit = semantic_value(context, "nys_earned_income_credit", type="money")
    cite = embedded("4 NY State earned income credit (EIC) (from Form IT-201, line 65) ........................................")
    if credit is None:
        return no_value(evidence=[cite])
    return value(credit, evidence=[cite])

@field_rule(target="ny.source_documents.it2105_9_2025_fill_in.page_1.field_7", type="money", mode="copied")
def nys_noncustodial_parent_eic(context):
    credit = semantic_value(context, "noncustodial_eic", type="money")
    if credit is None:
        credit = fact(
            context,
            "nys_noncustodial_parent_eic",
            type="money",
            label="NYS noncustodial parent EIC",
        )
    cite = embedded("5 NY State noncustodial parent EIC (from Form IT-201, line 66) ............................................")
    if credit is None:
        return no_value(evidence=[cite])
    return value(credit, evidence=[cite])

@field_rule(target="ny.source_documents.it2105_9_2025_fill_in.page_1.field_8", type="money", mode="copied")
def real_property_tax_credit(context):
    credit = semantic_value(context, "real_property_tax_credit", type="money")
    cite = embedded("6 Real property tax credit (from Form IT-201, line 67) .............................................................")
    if credit is None:
        return no_value(evidence=[cite])
    return value(credit, evidence=[cite])

@field_rule(target="ny.source_documents.it2105_9_2025_fill_in.page_1.field_9", type="money", mode="copied")
def college_tuition_credit(context):
    credit = semantic_value(context, "college_tuition_credit_part_2", type="money")
    if credit is None:
        credit = semantic_value(context, "college_tuition_credit_part_3", type="money")
    if credit is None:
        credit = fact(
            context,
            "college_tuition_credit",
            type="money",
            label="College tuition credit",
        )
    cite = embedded("7 College tuition credit (from Form\u202fIT-201, line 68) .................................................................")
    if credit is None:
        return no_value(evidence=[cite])
    return value(credit, evidence=[cite])

@field_rule(target="ny.source_documents.it2105_9_2025_fill_in.page_1.field_10", type="money", mode="user_entry")
def total_star_credit(context):
    credit = fact(
        context,
        "total_star_credit",
        type="money",
        label="Enter the total amount of STAR credit (see instructions)",
    )
    cite = embedded("7a Enter the total amount of STAR credit (see instructions) ....................................................")
    if credit is None:
        return no_value(evidence=[cite])
    return value(credit, evidence=[cite])

@field_rule(target="ny.source_documents.it2105_9_2025_fill_in.page_1.field_11", type="money", mode="copied")
def nyc_school_tax_credit(context):
    cite = embedded("8 NY City school tax credit (from Form IT-201, lines 69 and 69a, or Form IT-203, lines 60 and 60a) ...")
    it201_fixed = semantic_value(context, "nyc_school_tax_credit_fixed_amount", type="money")
    it201_rate = semantic_value(context, "nyc_school_tax_credit_rate_reduction_amount", type="money")
    if it201_fixed is not None or it201_rate is not None:
        credit = (
            semantic_value(context, "nyc_school_tax_credit_fixed_amount", type="money", blank="zero")
            + semantic_value(context, "nyc_school_tax_credit_rate_reduction_amount", type="money", blank="zero")
        )
        return value(credit, evidence=[cite])
    it203_fixed = semantic_value(context, "part_year_nyc_school_tax_credit_fixed_amount", type="money")
    it203_rate = semantic_value(context, "part_year_nyc_school_tax_credit_rate_reduction_amount", type="money")
    if it203_fixed is not None or it203_rate is not None:
        credit = (
            semantic_value(context, "part_year_nyc_school_tax_credit_fixed_amount", type="money", blank="zero")
            + semantic_value(context, "part_year_nyc_school_tax_credit_rate_reduction_amount", type="money", blank="zero")
        )
        return value(credit, evidence=[cite])
    credit = fact(
        context,
        "nyc_school_tax_credit",
        type="money",
        label="NY City school tax credit (from Form IT-201, lines 69 and 69a, or Form IT-203, lines 60 and 60a)",
    )
    if credit is None:
        return no_value(evidence=[cite])
    return value(credit, evidence=[cite])

@field_rule(target="ny.source_documents.it2105_9_2025_fill_in.page_1.field_12", type="money", mode="copied")
def nyc_earned_income_credit(context):
    credit = semantic_value(context, "it215_nyc_eic", type="money")
    if credit is None:
        credit = semantic_value(context, "nyc_eic", type="money")
    if credit is None:
        credit = fact(
            context,
            "nyc_earned_income_credit",
            type="money",
            label="NY City earned income credit (from Form IT-201, line 70)",
        )
    cite = embedded("9 NY City earned income credit (from Form IT-201, line 70)")
    if credit is None:
        return no_value(evidence=[cite])
    return value(credit, evidence=[cite])

@field_rule(target="ny.source_documents.it2105_9_2025_fill_in.page_1.field_13", type="money", mode="copied")
def nyc_income_tax_elimination_credit(context):
    credit = semantic_value(context, "nyc_income_tax_elimination_credit", type="money")
    cite = embedded("9a NY City income tax elimination credit (from Form IT-201, line 70a, or Form IT-203, line 60b) ...")
    if credit is None:
        return no_value(evidence=[cite])
    return value(credit, evidence=[cite])

@field_rule(target="ny.source_documents.it2105_9_2025_fill_in.page_1.field_14", type="money", mode="copied")
def other_refundable_credits(context):
    credit = semantic_value(context, "total_nys_nyc_yonkers_mctmt_other_refundable_credits", type="money")
    if credit is None:
        credit = semantic_value(context, "total_nys_nyc_yonkers_mctmt_refundable_credits", type="money")
    if credit is None:
        credit = fact(
            context,
            "other_refundable_credits",
            type="money",
            label="Other refundable credits (from Form IT-201, line 71; Form IT-203, line 61; or Form IT-205, line 33)",
        )
    cite = embedded("10 Other refundable credits (from Form IT-201, line 71; Form IT-203, line 61; or Form IT-205, line 33).")
    if credit is None:
        return no_value(evidence=[cite])
    return value(credit, evidence=[cite])

@field_rule(target="ny.source_documents.it2105_9_2025_fill_in.page_1.field_15", type="money", mode="calculated", provides="total_refundable_credits")
def total_refundable_credits(context):
    line_2 = field(context, "ny.source_documents.it2105_9_2025_fill_in.page_1.field_4", type="money", blank="zero")
    line_3 = field(context, "ny.source_documents.it2105_9_2025_fill_in.page_1.field_5", type="money", blank="zero")
    line_4 = field(context, "ny.source_documents.it2105_9_2025_fill_in.page_1.field_6", type="money", blank="zero")
    line_5 = field(context, "ny.source_documents.it2105_9_2025_fill_in.page_1.field_7", type="money", blank="zero")
    line_6 = field(context, "ny.source_documents.it2105_9_2025_fill_in.page_1.field_8", type="money", blank="zero")
    line_7 = field(context, "ny.source_documents.it2105_9_2025_fill_in.page_1.field_9", type="money", blank="zero")
    line_7a = field(context, "ny.source_documents.it2105_9_2025_fill_in.page_1.field_10", type="money", blank="zero")
    line_8 = field(context, "ny.source_documents.it2105_9_2025_fill_in.page_1.field_11", type="money", blank="zero")
    line_9 = field(context, "ny.source_documents.it2105_9_2025_fill_in.page_1.field_12", type="money", blank="zero")
    line_9a = field(context, "ny.source_documents.it2105_9_2025_fill_in.page_1.field_13", type="money", blank="zero")
    line_10 = field(context, "ny.source_documents.it2105_9_2025_fill_in.page_1.field_14", type="money", blank="zero")
    tot = (
        line_2
        + line_3
        + line_4
        + line_5
        + line_6
        + line_7
        + line_7a
        + line_8
        + line_9
        + line_9a
        + line_10
    )
    cite = embedded("11 Add lines 2 through 10")
    return value(tot, evidence=[cite])

@field_rule(target="ny.source_documents.it2105_9_2025_fill_in.page_1.field_16", type="money", mode="calculated", provides="current_year_tax")
def current_year_tax(context):
    line_1 = field(context, "ny.source_documents.it2105_9_2025_fill_in.page_1.field_3", type="money")
    line_11 = field(context, "ny.source_documents.it2105_9_2025_fill_in.page_1.field_15", type="money", blank="zero")
    cite = embedded("12 Current year tax (subtract line 11 from line 1)")
    if line_1 is None:
        return no_value(evidence=[cite])
    return value(line_1 - line_11, evidence=[cite])

@field_rule(target="ny.source_documents.it2105_9_2025_fill_in.page_1.field_17", type="money", mode="calculated", provides="ninety_percent_of_current_year_tax")
def ninety_percent_of_current_year_tax(context):
    line_12 = field(context, "ny.source_documents.it2105_9_2025_fill_in.page_1.field_16", type="money")
    cite = embedded("13 Multiply line 12 by 90% (.90)")
    if line_12 is None:
        return no_value(evidence=[cite])
    return value(round_dollars(line_12 * 0.90), evidence=[cite])

@field_rule(target="ny.source_documents.it2105_9_2025_fill_in.page_1.field_18", type="money", mode="copied")
def income_taxes_withheld(context):
    cite = embedded("14 Income taxes withheld (from Form IT-201, lines 72, 73, and 74; Form IT-203, lines 62, 63, and 64; or Form IT-205, lines 34, 35, and 36)")
    it201_nys = semantic_value(context, "it201_nys_tax_withheld", type="money")
    it201_nyc = semantic_value(context, "it201_nyc_tax_withheld", type="money")
    it201_ynk = semantic_value(context, "it201_yonkers_tax_withheld", type="money")
    if it201_nys is not None or it201_nyc is not None or it201_ynk is not None:
        withheld = (
            semantic_value(context, "it201_nys_tax_withheld", type="money", blank="zero")
            + semantic_value(context, "it201_nyc_tax_withheld", type="money", blank="zero")
            + semantic_value(context, "it201_yonkers_tax_withheld", type="money", blank="zero")
        )
        return value(withheld, evidence=[cite])
    it203_nys = semantic_value(context, "it203_nys_tax_withheld", type="money")
    it203_nyc = semantic_value(context, "it203_nyc_tax_withheld", type="money")
    it203_ynk = semantic_value(context, "it203_yonkers_tax_withheld", type="money")
    if it203_nys is not None or it203_nyc is not None or it203_ynk is not None:
        withheld = (
            semantic_value(context, "it203_nys_tax_withheld", type="money", blank="zero")
            + semantic_value(context, "it203_nyc_tax_withheld", type="money", blank="zero")
            + semantic_value(context, "it203_yonkers_tax_withheld", type="money", blank="zero")
        )
        return value(withheld, evidence=[cite])
    withheld = fact(
        context,
        "income_taxes_withheld",
        type="money",
        label="Income taxes withheld (from Form IT-201, lines 72, 73, and 74; Form IT-203, lines 62, 63, and 64; or Form IT-205, lines 34, 35, and 36)",
    )
    if withheld is None:
        return no_value(evidence=[cite])
    return value(withheld, evidence=[cite])

@field_rule(target="ny.source_documents.it2105_9_2025_fill_in.page_1.field_19", type="money", mode="calculated", provides="tax_difference_less_withholding")
def tax_difference_less_withholding(context):
    line_12 = field(context, "ny.source_documents.it2105_9_2025_fill_in.page_1.field_16", type="money")
    line_14 = field(context, "ny.source_documents.it2105_9_2025_fill_in.page_1.field_18", type="money", blank="zero")
    cite = embedded("15 Subtract line 14 from line 12. If the result is less than $300, do not complete the rest of this form (see instructions)")
    if line_12 is None:
        return no_value(evidence=[cite])
    return value(line_12 - line_14, evidence=[cite])

@field_rule(target="ny.source_documents.it2105_9_2025_fill_in.page_1.field_20", type="money", mode="user_entry")
def prior_year_tax(context):
    tax = fact(
        context,
        "prior_year_tax",
        type="money",
        label="Enter your 2024 tax (caution: see instructions)",
    )
    cite = embedded("16 Enter your 2024 tax (caution: see instructions)")
    if tax is None:
        return no_value(evidence=[cite])
    return value(tax, evidence=[cite])

@field_rule(
    target="ny.source_documents.it2105_9_2025_fill_in.page_1.field_21",
    type="money",
    mode="calculated",
    provides="smaller_of_ninety_percent_tax_or_prior_year_tax",
)
def smaller_of_ninety_percent_tax_or_prior_year_tax(context):
    line_13 = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_1.field_17",
        type="money",
    )
    line_16 = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_1.field_20",
        type="money",
    )
    form_cite = embedded(
        "17 Enter the smaller of line 13 or line 16 .............................................................................................................. 17"
    )
    instr_cite = instruction(
        "ny.source_documents.it2105_9i_2025.section_0004",
        "If you did not file a 2024 return or if your 2024 tax year was for a\nperiod of less than 12 months, do not complete line 16. Instead,\nenter the amount from line 13 on line 17.",
    )
    if line_13 is None:
        return no_value(evidence=[form_cite])
    if line_16 is None:
        return value(line_13, evidence=[instr_cite])
    return value(min(line_13, line_16), evidence=[form_cite])

@field_rule(
    target="ny.source_documents.it2105_9_2025_fill_in.page_1.field_22",
    type="money",
    mode="copied",
)
def short_method_income_taxes_withheld(context):
    cite = embedded(
        "18 Enter the amount from line 14 above .............................................................................. 18"
    )
    withheld = fact(
        context,
        "short_method_income_taxes_withheld",
        type="money",
        label="Enter the amount from line 14 above",
    )
    if withheld is not None:
        return value(withheld, evidence=[cite])
    line_14 = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_1.field_18",
        type="money",
    )
    if line_14 is None:
        return no_value(evidence=[cite])
    return value(line_14, evidence=[cite])

@field_rule(
    target="ny.source_documents.it2105_9_2025_fill_in.page_1.field_23",
    type="money",
    mode="user_entry",
)
def total_estimated_tax_payments(context):
    payments = fact(
        context,
        "estimated_tax_payments",
        type="money",
        label="Enter the total amount of estimated tax payments you made (see instructions)",
    )
    cite = embedded(
        "19 Enter the total amount of estimated tax payments you made (see instructions) ................ 19"
    )
    if payments is None:
        return no_value(evidence=[cite])
    return value(payments, evidence=[cite])

@field_rule(
    target="ny.source_documents.it2105_9_2025_fill_in.page_1.field_24",
    type="money",
    mode="calculated",
    provides="total_payments_short_method",
)
def total_payments_short_method(context):
    line_18 = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_1.field_22",
        type="money",
    )
    line_19 = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_1.field_23",
        type="money",
    )
    cite = embedded(
        "20 Add lines 18 and 19 .......................................................................................................................................................... 20"
    )
    if line_18 is None and line_19 is None:
        return no_value(evidence=[cite])
    val_18 = line_18 if line_18 is not None else dollars(0)
    val_19 = line_19 if line_19 is not None else dollars(0)
    return value(val_18 + val_19, evidence=[cite])

@field_rule(
    target="ny.source_documents.it2105_9_2025_fill_in.page_1.field_25",
    type="money",
    mode="calculated",
    provides="total_underpayment_for_year_short_method",
)
def total_underpayment_for_year_short_method(context):
    line_17 = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_1.field_21",
        type="money",
    )
    line_20 = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_1.field_24",
        type="money",
    )
    cite = embedded(
        "21 Total underpayment for year. Subtract line 20 from line 17 (if zero or less, you do not owe the penalty) ............................. 21"
    )
    if line_17 is None or line_20 is None:
        return no_value(evidence=[cite])
    if line_20 >= line_17:
        return value(dollars(0), evidence=[cite])
    return value(line_17 - line_20, evidence=[cite])

@field_rule(
    target="ny.source_documents.it2105_9_2025_fill_in.page_1.field_26",
    type="money",
    mode="calculated",
    provides="short_method_tentative_penalty",
)
def short_method_tentative_penalty(context):
    line_21 = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_1.field_25",
        type="money",
    )
    cite = embedded(
        "22 Multiply line 21 by .06313 and enter the result ................................................................................................................. 22"
    )
    if line_21 is None:
        return no_value(evidence=[cite])
    return value(round_dollars(line_21 * 0.06313), evidence=[cite])

@field_rule(
    target="ny.source_documents.it2105_9_2025_fill_in.page_1.field_27",
    type="money",
    mode="calculated",
    provides="penalty_reduction_for_early_payment",
)
def penalty_reduction_for_early_payment(context):
    line_21 = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_1.field_25",
        type="money",
    )
    form_cite = embedded(
        "Amount on line 21 × number of days paid before April 15, 2026 × .00026 = ..................................................... 23"
    )
    zero_cite = embedded(
        "23 If the amount on line 21 was paid on or after April 15, 2026, enter 0. If the amount on line 21 was paid before"
    )
    if line_21 is None:
        return no_value(evidence=[form_cite])
    if line_21 == dollars(0):
        return value(dollars(0), evidence=[zero_cite])
    days_early = fact(
        context,
        "days_paid_before_april_15_2026",
        type="whole_number",
        label="Number of days the underpayment on line 21 was paid before April 15, 2026",
    )
    if days_early is None or days_early <= 0:
        return value(dollars(0), evidence=[zero_cite])
    reduction = round_dollars(line_21 * days_early * 0.00026)
    return value(reduction, evidence=[form_cite])

@field_rule(
    target="ny.source_documents.it2105_9_2025_fill_in.page_1.field_28",
    type="money",
    mode="calculated",
    provides="underpayment_penalty_short_method",
)
def underpayment_penalty_short_method(context):
    line_15 = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_1.field_19",
        type="money",
    )
    cite = embedded(
        "24 Penalty. Subtract line 23 from line 22 .............................................................................................................. 24"
    )
    if line_15 is not None and line_15 < dollars(300):
        return no_value(evidence=[cite])
    line_22 = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_1.field_26",
        type="money",
    )
    line_23 = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_1.field_27",
        type="money",
        blank="zero",
    )
    if line_22 is None:
        return no_value(evidence=[cite])
    result = line_22 - line_23
    if result < dollars(0):
        return value(dollars(0), evidence=[cite])
    return value(result, evidence=[cite])

@field_rule(
    target="ny.source_documents.it2105_9_2025_fill_in.page_1.field_29",
    type="money",
    mode="calculated",
    provides="first_installment_required_installment",
)
def first_installment_required_installment(context):
    line_17 = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_1.field_21",
        type="money",
    )
    form_cite = embedded("25 Required installments. Enter ¼ of line 17")
    col_cite = embedded("A   4/15/25")
    instr_cite = instruction(
        "ny.source_documents.it2105_9i_2025.section_0006",
        "Line 25 – Enter on line 25, columns A through D, the amount of your\nrequired installment for the due date shown in each column heading.\nFor most taxpayers, this is the amount shown on line 17 divided by\nfour.",
    )
    if line_17 is None:
        return no_value(evidence=[form_cite])
    return value(round_dollars(line_17 / 4), evidence=[form_cite, col_cite, instr_cite])

@field_rule(
    target="ny.source_documents.it2105_9_2025_fill_in.page_1.field_30",
    type="money",
    mode="calculated",
    provides="second_installment_required_installment",
)
def second_installment_required_installment(context):
    line_17 = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_1.field_21",
        type="money",
    )
    form_cite = embedded("25 Required installments. Enter ¼ of line 17")
    col_cite = embedded("B   6/15/25")
    date_cite = embedded("A   4/15/25")
    instr_cite = instruction(
        "ny.source_documents.it2105_9i_2025.section_0006",
        "Line 25 – Enter on line 25, columns A through D, the amount of your\nrequired installment for the due date shown in each column heading.\nFor most taxpayers, this is the amount shown on line 17 divided by\nfour.",
    )
    if line_17 is None:
        return no_value(evidence=[form_cite])
    return value(round_dollars(line_17 / 4), evidence=[form_cite, col_cite, date_cite, instr_cite])

@field_rule(
    target="ny.source_documents.it2105_9_2025_fill_in.page_1.field_31",
    type="money",
    mode="calculated",
    provides="third_installment_required_installment",
)
def third_installment_required_installment(context):
    line_17 = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_1.field_21",
        type="money",
    )
    form_cite = embedded("25 Required installments. Enter ¼ of line 17")
    col_cite = embedded("C   9/15/25")
    date_cite = embedded("A   4/15/25")
    instr_cite = instruction(
        "ny.source_documents.it2105_9i_2025.section_0006",
        "Line 25 – Enter on line 25, columns A through D, the amount of your\nrequired installment for the due date shown in each column heading.\nFor most taxpayers, this is the amount shown on line 17 divided by\nfour.",
    )
    if line_17 is None:
        return no_value(evidence=[form_cite])
    return value(round_dollars(line_17 / 4), evidence=[form_cite, col_cite, date_cite, instr_cite])

@field_rule(
    target="ny.source_documents.it2105_9_2025_fill_in.page_1.field_32",
    type="money",
    mode="calculated",
    provides="fourth_installment_required_installment",
)
def fourth_installment_required_installment(context):
    line_17 = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_1.field_21",
        type="money",
    )
    form_cite = embedded("25 Required installments. Enter ¼ of line 17")
    col_cite = embedded("D   1/15/26")
    date_cite = embedded("A   4/15/25")
    instr_cite = instruction(
        "ny.source_documents.it2105_9i_2025.section_0006",
        "Line 25 – Enter on line 25, columns A through D, the amount of your\nrequired installment for the due date shown in each column heading.\nFor most taxpayers, this is the amount shown on line 17 divided by\nfour.",
    )
    if line_17 is None:
        return no_value(evidence=[form_cite])
    return value(round_dollars(line_17 / 4), evidence=[form_cite, col_cite, date_cite, instr_cite])

@field_rule(
    target="ny.source_documents.it2105_9_2025_fill_in.page_1.field_33",
    type="money",
    mode="calculated",
)
def estimated_tax_paid_and_tax_withheld_column_a(context):
    cite = embedded("26 Estimated tax paid and tax withheld")
    col_cite = embedded("A   4/15/25")
    amount = fact(
        context,
        "estimated_tax_paid_and_tax_withheld.column_a",
        type="money",
        label="Estimated tax paid and tax withheld (see instructions) Column A 4/15/25",
    )
    if amount is not None:
        return value(amount, evidence=[cite, col_cite])
    line_14 = field(context, "ny.source_documents.it2105_9_2025_fill_in.page_1.field_18", type="money")
    if line_14 is not None and line_14 > dollars(0):
        return value(round_dollars(line_14 * 0.25), evidence=[cite, col_cite])
    return no_value(evidence=[cite, col_cite])

@field_rule(
    target="ny.source_documents.it2105_9_2025_fill_in.page_1.field_34",
    type="money",
    mode="calculated",
)
def estimated_tax_paid_and_tax_withheld_column_b(context):
    cite = embedded("26 Estimated tax paid and tax withheld")
    col_cite = embedded("B   6/15/25")
    amount = fact(
        context,
        "estimated_tax_paid_and_tax_withheld.column_b",
        type="money",
        label="Estimated tax paid and tax withheld (see instructions) Column B 6/15/25",
    )
    if amount is not None:
        return value(amount, evidence=[cite, col_cite])
    line_14 = field(context, "ny.source_documents.it2105_9_2025_fill_in.page_1.field_18", type="money")
    if line_14 is not None and line_14 > dollars(0):
        return value(round_dollars(line_14 * 0.25), evidence=[cite, col_cite])
    return no_value(evidence=[cite, col_cite])

@field_rule(
    target="ny.source_documents.it2105_9_2025_fill_in.page_1.field_35",
    type="money",
    mode="calculated",
)
def estimated_tax_paid_and_tax_withheld_column_c(context):
    cite = embedded("26 Estimated tax paid and tax withheld")
    col_cite = embedded("C   9/15/25")
    amount = fact(
        context,
        "estimated_tax_paid_and_tax_withheld.column_c",
        type="money",
        label="Estimated tax paid and tax withheld (see instructions) Column C 9/15/25",
    )
    if amount is not None:
        return value(amount, evidence=[cite, col_cite])
    line_14 = field(context, "ny.source_documents.it2105_9_2025_fill_in.page_1.field_18", type="money")
    if line_14 is not None and line_14 > dollars(0):
        return value(round_dollars(line_14 * 0.25), evidence=[cite, col_cite])
    return no_value(evidence=[cite, col_cite])

@field_rule(
    target="ny.source_documents.it2105_9_2025_fill_in.page_1.field_36",
    type="money",
    mode="calculated",
)
def estimated_tax_paid_and_tax_withheld_column_d(context):
    cite = embedded("26 Estimated tax paid and tax withheld")
    col_cite = embedded("D   1/15/26")
    amount = fact(
        context,
        "estimated_tax_paid_and_tax_withheld.column_d",
        type="money",
        label="Estimated tax paid and tax withheld (see instructions) Column D 1/15/26",
    )
    if amount is not None:
        return value(amount, evidence=[cite, col_cite])
    line_14 = field(context, "ny.source_documents.it2105_9_2025_fill_in.page_1.field_18", type="money")
    if line_14 is not None and line_14 > dollars(0):
        return value(round_dollars(line_14 * 0.25), evidence=[cite, col_cite])
    return no_value(evidence=[cite, col_cite])

@field_rule(
    target="ny.source_documents.it2105_9_2025_fill_in.page_1.field_37",
    type="money",
    mode="calculated",
    provides="second_installment_overpayment_or_underpayment_from_prior_period",
)
def second_installment_overpayment_or_underpayment_from_prior_period(context):
    line_25_a = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_1.field_29",
        type="money",
    )
    line_26_a = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_1.field_33",
        type="money",
        blank="zero",
    )
    form_cite = embedded("27 Overpayment or underpayment from")
    prior_cite = embedded("prior period")
    col_cite = embedded("B   6/15/25")
    instr_cite_27 = instruction(
        "ny.source_documents.it2105_9i_2025.section_0006",
        "Line 27 – Enter any overpayment (or underpayment) from the prior\npayment period.",
    )
    instr_cite_29 = instruction(
        "ny.source_documents.it2105_9i_2025.section_0006",
        "Line 29 – If line 25 is greater than line 28, subtract line 28 from\nline 25. The result is an underpayment that should also be entered\non line 30 for the same payment due date and on line 27 for the\nnext payment due date. If line 28 is greater than line 25, subtract\nline 25 from line 28. The result is an overpayment that should also\nbe entered on line 27 for the next payment due date.",
    )
    if line_25_a is None:
        return no_value(evidence=[form_cite, col_cite])
    if line_25_a > line_26_a:
        res = line_25_a - line_26_a
    else:
        res = line_26_a - line_25_a
    return value(res, evidence=[form_cite, prior_cite, col_cite, instr_cite_27, instr_cite_29])

@field_rule(
    target="ny.source_documents.it2105_9_2025_fill_in.page_1.field_38",
    type="money",
    mode="calculated",
    provides="third_installment_overpayment_or_underpayment_from_prior_period",
)
def third_installment_overpayment_or_underpayment_from_prior_period(context):
    line_25_a = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_1.field_29",
        type="money",
    )
    line_26_a = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_1.field_33",
        type="money",
        blank="zero",
    )
    line_25_b = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_1.field_30",
        type="money",
    )
    line_26_b = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_1.field_34",
        type="money",
        blank="zero",
    )
    line_27_b = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_1.field_37",
        type="money",
        blank="zero",
    )
    form_cite = embedded("27 Overpayment or underpayment from")
    prior_cite = embedded("prior period")
    col_cite = embedded("C   9/15/25")
    instr_cite_27 = instruction(
        "ny.source_documents.it2105_9i_2025.section_0006",
        "Line 27 – Enter any overpayment (or underpayment) from the prior\npayment period.",
    )
    instr_cite_28 = instruction(
        "ny.source_documents.it2105_9i_2025.section_0006",
        "Line 28 – In column A, enter the amount from line 26. In the other columns, if line 27 is an overpayment, add lines 26 and 27.\n\nIf line 27 is an underpayment, subtract line 27 from line 26.",
    )
    instr_cite_29 = instruction(
        "ny.source_documents.it2105_9i_2025.section_0006",
        "Line 29 – If line 25 is greater than line 28, subtract line 28 from\nline 25. The result is an underpayment that should also be entered\non line 30 for the same payment due date and on line 27 for the\nnext payment due date. If line 28 is greater than line 25, subtract\nline 25 from line 28. The result is an overpayment that should also\nbe entered on line 27 for the next payment due date.",
    )
    if line_25_b is None or line_25_a is None:
        return no_value(evidence=[form_cite, col_cite])
    if line_26_a >= line_25_a:
        line_28_b = line_26_b + line_27_b
    else:
        line_28_b = line_26_b - line_27_b
    if line_28_b > line_25_b:
        res = line_28_b - line_25_b
    else:
        res = line_25_b - line_28_b
    return value(res, evidence=[form_cite, prior_cite, col_cite, instr_cite_27, instr_cite_28, instr_cite_29])

@field_rule(
    target="ny.source_documents.it2105_9_2025_fill_in.page_1.field_39",
    type="money",
    mode="calculated",
    provides="fourth_installment_overpayment_or_underpayment_from_prior_period",
)
def fourth_installment_overpayment_or_underpayment_from_prior_period(context):
    line_25_a = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_1.field_29",
        type="money",
    )
    line_26_a = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_1.field_33",
        type="money",
        blank="zero",
    )
    line_25_b = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_1.field_30",
        type="money",
    )
    line_26_b = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_1.field_34",
        type="money",
        blank="zero",
    )
    line_27_b = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_1.field_37",
        type="money",
        blank="zero",
    )
    line_25_c = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_1.field_31",
        type="money",
    )
    line_26_c = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_1.field_35",
        type="money",
        blank="zero",
    )
    line_27_c = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_1.field_38",
        type="money",
        blank="zero",
    )
    form_cite = embedded("27 Overpayment or underpayment from")
    prior_cite = embedded("prior period")
    col_cite = embedded("D   1/15/26")
    instr_cite_27 = instruction(
        "ny.source_documents.it2105_9i_2025.section_0006",
        "Line 27 – Enter any overpayment (or underpayment) from the prior\npayment period.",
    )
    instr_cite_28 = instruction(
        "ny.source_documents.it2105_9i_2025.section_0006",
        "Line 28 – In column A, enter the amount from line 26. In the other columns, if line 27 is an overpayment, add lines 26 and 27.\n\nIf line 27 is an underpayment, subtract line 27 from line 26.",
    )
    instr_cite_29 = instruction(
        "ny.source_documents.it2105_9i_2025.section_0006",
        "Line 29 – If line 25 is greater than line 28, subtract line 28 from\nline 25. The result is an underpayment that should also be entered\non line 30 for the same payment due date and on line 27 for the\nnext payment due date. If line 28 is greater than line 25, subtract\nline 25 from line 28. The result is an overpayment that should also\nbe entered on line 27 for the next payment due date.",
    )
    if line_25_c is None or line_25_b is None or line_25_a is None:
        return no_value(evidence=[form_cite, col_cite])
    if line_26_a >= line_25_a:
        line_28_b = line_26_b + line_27_b
    else:
        line_28_b = line_26_b - line_27_b
    if line_28_b > line_25_b:
        line_28_c = line_26_c + line_27_c
    else:
        line_28_c = line_26_c - line_27_c
    if line_28_c > line_25_c:
        res = line_28_c - line_25_c
    else:
        res = line_25_c - line_28_c
    return value(res, evidence=[form_cite, prior_cite, col_cite, instr_cite_27, instr_cite_28, instr_cite_29])

@field_rule(
    target="ny.source_documents.it2105_9_2025_fill_in.page_1.field_40",
    type="money",
    mode="calculated",
    provides="first_installment_adjusted_estimated_tax_paid_and_tax_withheld",
)
def first_installment_adjusted_estimated_tax_paid_and_tax_withheld(context):
    line_25_a = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_1.field_29",
        type="money",
    )
    line_26_a = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_1.field_33",
        type="money",
    )
    form_cite = embedded("28 If line 27 is an overpayment, add lines 26")
    col_cite = embedded("A   4/15/25")
    instr_cite = instruction(
        "ny.source_documents.it2105_9i_2025.section_0006",
        "Line 28 – In column A, enter the amount from line 26.",
    )
    if line_25_a is None and line_26_a is None:
        return no_value(evidence=[form_cite, col_cite, instr_cite])
    res = line_26_a if line_26_a is not None else dollars(0)
    return value(res, evidence=[form_cite, col_cite, instr_cite])

@field_rule(
    target="ny.source_documents.it2105_9_2025_fill_in.page_1.field_41",
    type="money",
    mode="calculated",
    provides="second_installment_adjusted_estimated_tax_paid_and_tax_withheld",
)
def second_installment_adjusted_estimated_tax_paid_and_tax_withheld(context):
    line_25_b = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_1.field_30",
        type="money",
    )
    form_cite = embedded("28 If line 27 is an overpayment, add lines 26")
    col_cite = embedded("B   6/15/25")
    instr_cite = instruction(
        "ny.source_documents.it2105_9i_2025.section_0006",
        "In the other\ncolumns, if line 27 is an overpayment, add lines 26 and 27.\n\nIf line 27 is an underpayment, subtract line 27 from line 26.",
    )
    if line_25_b is None:
        return no_value(evidence=[form_cite, col_cite, instr_cite])
    line_25_a = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_1.field_29",
        type="money",
        blank="zero",
    )
    line_28_a = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_1.field_40",
        type="money",
        blank="zero",
    )
    line_26_b = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_1.field_34",
        type="money",
        blank="zero",
    )
    line_27_b = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_1.field_37",
        type="money",
        blank="zero",
    )
    if line_28_a >= line_25_a:
        res = line_26_b + line_27_b
    else:
        res = line_26_b - line_27_b
    return value(res, evidence=[form_cite, col_cite, instr_cite])

@field_rule(
    target="ny.source_documents.it2105_9_2025_fill_in.page_1.field_42",
    type="money",
    mode="calculated",
    provides="third_installment_adjusted_estimated_tax_paid_and_tax_withheld",
)
def third_installment_adjusted_estimated_tax_paid_and_tax_withheld(context):
    line_25_c = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_1.field_31",
        type="money",
    )
    form_cite = embedded("28 If line 27 is an overpayment, add lines 26")
    col_cite = embedded("C   9/15/25")
    instr_cite = instruction(
        "ny.source_documents.it2105_9i_2025.section_0006",
        "In the other\ncolumns, if line 27 is an overpayment, add lines 26 and 27.\n\nIf line 27 is an underpayment, subtract line 27 from line 26.",
    )
    if line_25_c is None:
        return no_value(evidence=[form_cite, col_cite, instr_cite])
    line_25_b = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_1.field_30",
        type="money",
        blank="zero",
    )
    line_28_b = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_1.field_41",
        type="money",
        blank="zero",
    )
    line_26_c = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_1.field_35",
        type="money",
        blank="zero",
    )
    line_27_c = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_1.field_38",
        type="money",
        blank="zero",
    )
    if line_28_b >= line_25_b:
        res = line_26_c + line_27_c
    else:
        res = line_26_c - line_27_c
    return value(res, evidence=[form_cite, col_cite, instr_cite])

@field_rule(
    target="ny.source_documents.it2105_9_2025_fill_in.page_1.field_43",
    type="money",
    mode="calculated",
    provides="fourth_installment_adjusted_estimated_tax_paid_and_tax_withheld",
)
def fourth_installment_adjusted_estimated_tax_paid_and_tax_withheld(context):
    line_25_d = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_1.field_32",
        type="money",
    )
    form_cite = embedded("28 If line 27 is an overpayment, add lines 26")
    col_cite = embedded("D   1/15/26")
    instr_cite = instruction(
        "ny.source_documents.it2105_9i_2025.section_0006",
        "In the other\ncolumns, if line 27 is an overpayment, add lines 26 and 27.\n\nIf line 27 is an underpayment, subtract line 27 from line 26.",
    )
    if line_25_d is None:
        return no_value(evidence=[form_cite, col_cite, instr_cite])
    line_25_c = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_1.field_31",
        type="money",
        blank="zero",
    )
    line_28_c = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_1.field_42",
        type="money",
        blank="zero",
    )
    line_26_d = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_1.field_36",
        type="money",
        blank="zero",
    )
    line_27_d = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_1.field_39",
        type="money",
        blank="zero",
    )
    if line_28_c >= line_25_c:
        res = line_26_d + line_27_d
    else:
        res = line_26_d - line_27_d
    return value(res, evidence=[form_cite, col_cite, instr_cite])

@field_rule(
    target="ny.source_documents.it2105_9_2025_fill_in.page_1.field_44",
    type="money",
    mode="calculated",
    provides="first_installment_underpayment_or_overpayment",
)
def first_installment_underpayment_or_overpayment(context):
    line_25 = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_1.field_29",
        type="money",
    )
    line_28 = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_1.field_40",
        type="money",
    )
    form_cite = embedded("29 Underpayment (subtract line 28 from")
    col_cite = embedded("A   4/15/25")
    instr_cite = instruction(
        "ny.source_documents.it2105_9i_2025.section_0006",
        "Line 29 – If line 25 is greater than line 28, subtract line 28 from\nline 25. The result is an underpayment that should also be entered\non line 30 for the same payment due date and on line 27 for the\nnext payment due date. If line 28 is greater than line 25, subtract\nline 25 from line 28. The result is an overpayment that should also\nbe entered on line 27 for the next payment due date.\n\nIf line 28 is a negative amount, your total underpayment at line 29 is\nthe installment due at line 25 plus the line 28 amount.",
    )
    if line_25 is None or line_28 is None:
        return no_value(evidence=[form_cite, col_cite, instr_cite])
    if line_28 > line_25:
        res = line_28 - line_25
    else:
        res = line_25 - line_28
    return value(res, evidence=[form_cite, col_cite, instr_cite])

@field_rule(
    target="ny.source_documents.it2105_9_2025_fill_in.page_1.field_45",
    type="money",
    mode="calculated",
    provides="second_installment_underpayment_or_overpayment",
)
def second_installment_underpayment_or_overpayment(context):
    line_25 = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_1.field_30",
        type="money",
    )
    line_28 = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_1.field_41",
        type="money",
    )
    form_cite = embedded("29 Underpayment (subtract line 28 from")
    col_cite = embedded("B   6/15/25")
    instr_cite = instruction(
        "ny.source_documents.it2105_9i_2025.section_0006",
        "Line 29 – If line 25 is greater than line 28, subtract line 28 from\nline 25. The result is an underpayment that should also be entered\non line 30 for the same payment due date and on line 27 for the\nnext payment due date. If line 28 is greater than line 25, subtract\nline 25 from line 28. The result is an overpayment that should also\nbe entered on line 27 for the next payment due date.\n\nIf line 28 is a negative amount, your total underpayment at line 29 is\nthe installment due at line 25 plus the line 28 amount.",
    )
    if line_25 is None or line_28 is None:
        return no_value(evidence=[form_cite, col_cite, instr_cite])
    if line_28 > line_25:
        res = line_28 - line_25
    else:
        res = line_25 - line_28
    return value(res, evidence=[form_cite, col_cite, instr_cite])

@field_rule(
    target="ny.source_documents.it2105_9_2025_fill_in.page_1.field_46",
    type="money",
    mode="calculated",
    provides="third_installment_underpayment_or_overpayment",
)
def third_installment_underpayment_or_overpayment(context):
    line_25 = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_1.field_31",
        type="money",
    )
    line_28 = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_1.field_42",
        type="money",
    )
    form_cite = embedded("29 Underpayment (subtract line 28 from")
    col_cite = embedded("C   9/15/25")
    instr_cite = instruction(
        "ny.source_documents.it2105_9i_2025.section_0006",
        "Line 29 – If line 25 is greater than line 28, subtract line 28 from\nline 25. The result is an underpayment that should also be entered\non line 30 for the same payment due date and on line 27 for the\nnext payment due date. If line 28 is greater than line 25, subtract\nline 25 from line 28. The result is an overpayment that should also\nbe entered on line 27 for the next payment due date.\n\nIf line 28 is a negative amount, your total underpayment at line 29 is\nthe installment due at line 25 plus the line 28 amount.",
    )
    if line_25 is None or line_28 is None:
        return no_value(evidence=[form_cite, col_cite, instr_cite])
    if line_28 > line_25:
        res = line_28 - line_25
    else:
        res = line_25 - line_28
    return value(res, evidence=[form_cite, col_cite, instr_cite])

@field_rule(
    target="ny.source_documents.it2105_9_2025_fill_in.page_1.field_47",
    type="money",
    mode="calculated",
    provides="fourth_installment_underpayment_or_overpayment",
)
def fourth_installment_underpayment_or_overpayment(context):
    line_25 = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_1.field_32",
        type="money",
    )
    line_28 = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_1.field_43",
        type="money",
    )
    form_cite = embedded("29 Underpayment (subtract line 28 from")
    col_cite = embedded("D   1/15/26")
    instr_cite = instruction(
        "ny.source_documents.it2105_9i_2025.section_0006",
        "Line 29 – If line 25 is greater than line 28, subtract line 28 from\nline 25. The result is an underpayment that should also be entered\non line 30 for the same payment due date and on line 27 for the\nnext payment due date. If line 28 is greater than line 25, subtract\nline 25 from line 28. The result is an overpayment that should also\nbe entered on line 27 for the next payment due date.\n\nIf line 28 is a negative amount, your total underpayment at line 29 is\nthe installment due at line 25 plus the line 28 amount.",
    )
    if line_25 is None or line_28 is None:
        return no_value(evidence=[form_cite, col_cite, instr_cite])
    if line_28 > line_25:
        res = line_28 - line_25
    else:
        res = line_25 - line_28
    return value(res, evidence=[form_cite, col_cite, instr_cite])

@field_rule(
    target="ny.source_documents.it2105_9_2025_fill_in.page_2.field_1",
    type="money",
    mode="copied",
)
def first_installment_underpayment_amount(context):
    amount = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_1.field_44",
        type="money",
    )
    line_cite = embedded("30 Amount of underpayment (from line 29) ...........  30")
    col_cite = embedded("A    4/15/25")
    if amount is None:
        return no_value(evidence=[line_cite, col_cite])
    return value(amount, evidence=[line_cite, col_cite])

@field_rule(
    target="ny.source_documents.it2105_9_2025_fill_in.page_2.field_2",
    type="money",
    mode="copied",
)
def second_installment_underpayment_amount(context):
    amount = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_1.field_45",
        type="money",
    )
    line_cite = embedded("30 Amount of underpayment (from line 29) ...........  30")
    col_cite = embedded("B    6/15/25")
    if amount is None:
        return no_value(evidence=[line_cite, col_cite])
    return value(amount, evidence=[line_cite, col_cite])

@field_rule(
    target="ny.source_documents.it2105_9_2025_fill_in.page_2.field_3",
    type="money",
    mode="copied",
)
def third_installment_underpayment_amount(context):
    amount = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_1.field_46",
        type="money",
    )
    line_cite = embedded("30 Amount of underpayment (from line 29) ...........  30")
    col_cite = embedded("C    9/15/25")
    if amount is None:
        return no_value(evidence=[line_cite, col_cite])
    return value(amount, evidence=[line_cite, col_cite])

@field_rule(
    target="ny.source_documents.it2105_9_2025_fill_in.page_2.field_4",
    type="money",
    mode="copied",
)
def fourth_installment_underpayment_amount(context):
    amount = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_1.field_47",
        type="money",
    )
    line_cite = embedded("30 Amount of underpayment (from line 29) ...........  30")
    col_cite = embedded("D    1/15/26")
    if amount is None:
        return no_value(evidence=[line_cite, col_cite])
    return value(amount, evidence=[line_cite, col_cite])

@field_rule(
    target="ny.source_documents.it2105_9_2025_fill_in.page_2.field_5",
    type="date",
    mode="user_entry",
)
def first_installment_payment_date(context):
    dt = fact(
        context,
        "first_installment_payment_date",
        type="date",
        label="First installment penalty period date paid (April 15 - )",
    )
    cite = embedded("April 15 -         =")
    if dt is None:
        return no_value(evidence=[cite])
    return value(dt, evidence=[cite])

@field_rule(
    target="ny.source_documents.it2105_9_2025_fill_in.page_2.field_6",
    type="whole_number",
    mode="user_entry",
)
def first_installment_penalty_days(context):
    days = fact(
        context,
        "first_installment_penalty_days",
        type="whole_number",
        label="First installment penalty period number of days",
    )
    cite = embedded("(     ÷ 365) × 9.5% =   .")
    if days is None:
        return no_value(evidence=[cite])
    return value(days, evidence=[cite])

@field_rule(
    target="ny.source_documents.it2105_9_2025_fill_in.page_2.field_7",
    type="rate",
    mode="calculated",
    provides="first_installment_early_payment_penalty_rate",
)
def first_installment_early_payment_penalty_rate(context):
    days = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_2.field_6",
        type="whole_number",
    )
    form_cite = embedded("(     ÷ 365) × 9.5% =   .")
    instr_cite = instruction(
        "ny.source_documents.it2105_9i_2025.section_0007",
        "compute the number of days from April 15,\n2025, to the date the payment was made and divide by 365. Then\nmultiply the result by the interest rate shown to compute the factor to\nenter on line 31.",
    )
    if days is None:
        return no_value(evidence=[form_cite])
    step1 = round_rate(days / 365, 4)
    rate = round_rate(step1 * 95 / 1000, 5)
    return value(rate, evidence=[form_cite, instr_cite])

@field_rule(
    target="ny.source_documents.it2105_9_2025_fill_in.page_2.field_8",
    type="rate",
    mode="calculated",
    provides="first_installment_penalty_rate",
)
def first_installment_penalty_rate(context):
    line_25 = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_1.field_29",
        type="money",
    )
    line_28 = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_1.field_40",
        type="money",
        blank="zero",
    )
    early_rate = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_2.field_7",
        type="rate",
    )
    default_cite = embedded("(61 ÷ 365) × 9.5% = .01587")
    instr_cite = instruction(
        "ny.source_documents.it2105_9i_2025.section_0007",
        "Line 31 – Enter on line 31, column A, the factor .01587 if no\npayment was made before June 15, 2025. If any payment was made\nbefore June 15, 2025, compute the number of days from April 15,\n2025, to the date the payment was made and divide by 365. Then\nmultiply the result by the interest rate shown to compute the factor to\nenter on line 31.",
    )
    underpayment_condition_cite = instruction(
        "ny.source_documents.it2105_9i_2025.section_0007",
        "Complete only those lines from line 31 through 38 for periods in which there are underpayments.",
    )
    if line_25 is None or line_25 <= line_28:
        return no_value(evidence=[underpayment_condition_cite])
    if early_rate is not None:
        return value(early_rate, evidence=[instr_cite])
    return value(0.01587, evidence=[default_cite, instr_cite])

@field_rule(
    target="ny.source_documents.it2105_9_2025_fill_in.page_2.field_9",
    type="money",
    mode="calculated",
    provides="first_installment_penalty",
)
def first_installment_penalty(context):
    line_30_a = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_2.field_1",
        type="money",
    )
    line_31 = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_2.field_8",
        type="rate",
    )
    form_cite = embedded("32  Multiply line 30, column A by line 31 ..............  32")
    instr_cite = instruction(
        "ny.source_documents.it2105_9i_2025.section_0007",
        "Line 32 – Compute line 32 by multiplying the underpayment on\nline 30 by the factor on line 31.",
    )
    if line_30_a is None or line_31 is None:
        return no_value(evidence=[form_cite])
    penalty = round_dollars(line_30_a * line_31)
    return value(penalty, evidence=[form_cite, instr_cite])

@field_rule(
    target="ny.source_documents.it2105_9_2025_fill_in.page_2.field_10",
    type="date",
    mode="user_entry",
)
def second_installment_payment_date(context):
    dt = fact(
        context,
        "second_installment_payment_date",
        type="date",
        label="Second installment penalty period date paid (June 15 - )",
    )
    cite = embedded("June 15 -")
    if dt is None:
        return no_value(evidence=[cite])
    return value(dt, evidence=[cite])

@field_rule(
    target="ny.source_documents.it2105_9_2025_fill_in.page_2.field_11",
    type="whole_number",
    mode="user_entry",
)
def second_installment_penalty_days(context):
    days = fact(
        context,
        "second_installment_penalty_days",
        type="whole_number",
        label="Second installment penalty period number of days",
    )
    cite = embedded("(     ÷ 365) × 9.5% =   .")
    if days is None:
        return no_value(evidence=[cite])
    return value(days, evidence=[cite])

@field_rule(
    target="ny.source_documents.it2105_9_2025_fill_in.page_2.field_12",
    type="rate",
    mode="calculated",
    provides="second_installment_early_payment_penalty_rate",
)
def second_installment_early_payment_penalty_rate(context):
    days = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_2.field_11",
        type="whole_number",
    )
    form_cite = embedded("(     ÷ 365) × 9.5% =   .")
    instr_cite = instruction(
        "ny.source_documents.it2105_9i_2025.section_0007",
        "compute\nthe number of days from June 15, 2025, to the date the payment\nwas made and divide by 365. Then multiply the result by the interest\nrate to compute the factor to enter on line 33.",
    )
    if days is None:
        return no_value(evidence=[form_cite])
    step1 = round_rate(days / 365, 4)
    rate = round_rate(step1 * 95 / 1000, 5)
    return value(rate, evidence=[form_cite, instr_cite])

@field_rule(
    target="ny.source_documents.it2105_9_2025_fill_in.page_2.field_13",
    type="rate",
    mode="calculated",
    provides="second_installment_penalty_rate",
)
def second_installment_penalty_rate(context):
    line_25 = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_1.field_30",
        type="money",
    )
    line_28 = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_1.field_41",
        type="money",
        blank="zero",
    )
    early_rate = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_2.field_12",
        type="rate",
    )
    default_cite = embedded("(92 ÷ 365) × 9.5% = .02394")
    instr_cite = instruction(
        "ny.source_documents.it2105_9i_2025.section_0007",
        "Line 33 – Enter on line 33, column B, the factor .02394 if no\npayment was made before September 15, 2025. If any payment was\nmade after June 15, 2025, but before September 15, 2025, compute\nthe number of days from June 15, 2025, to the date the payment\nwas made and divide by 365. Then multiply the result by the interest\nrate to compute the factor to enter on line 33.",
    )
    underpayment_condition_cite = instruction(
        "ny.source_documents.it2105_9i_2025.section_0007",
        "Complete only those lines from line 31 through 38 for periods in which there are underpayments.",
    )
    if line_25 is None or line_25 <= line_28:
        return no_value(evidence=[underpayment_condition_cite])
    if early_rate is not None:
        return value(early_rate, evidence=[instr_cite])
    return value(0.02394, evidence=[default_cite, instr_cite])

@field_rule(
    target="ny.source_documents.it2105_9_2025_fill_in.page_2.field_14",
    type="money",
    mode="calculated",
    provides="second_installment_penalty",
)
def second_installment_penalty(context):
    line_30_b = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_2.field_2",
        type="money",
    )
    line_33 = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_2.field_13",
        type="rate",
    )
    form_cite = embedded("34  Multiply line 30, column B by line 33")
    instr_cite = instruction(
        "ny.source_documents.it2105_9i_2025.section_0007",
        "Line 34 – Compute line 34 by multiplying the underpayment on\nline 30 by the factor on line 33.",
    )
    if line_30_b is None or line_33 is None:
        return no_value(evidence=[form_cite])
    penalty = round_dollars(line_30_b * line_33)
    return value(penalty, evidence=[form_cite, instr_cite])

@field_rule(
    target="ny.source_documents.it2105_9_2025_fill_in.page_2.field_15",
    type="date",
    mode="user_entry",
)
def third_installment_september_december_payment_date(context):
    dt = fact(
        context,
        "third_installment_september_december_payment_date",
        type="date",
        label="Third installment penalty period date paid (September 15 - )",
    )
    cite = embedded("September 15 -")
    if dt is None:
        return no_value(evidence=[cite])
    return value(dt, evidence=[cite])

@field_rule(
    target="ny.source_documents.it2105_9_2025_fill_in.page_2.field_16",
    type="whole_number",
    mode="user_entry",
)
def third_installment_september_december_penalty_days(context):
    days = fact(
        context,
        "third_installment_september_december_penalty_days",
        type="whole_number",
        label="Third installment penalty period (September 15 - December 31) number of days",
    )
    cite = embedded("September 15 - =  (     ÷ 365)  × 9.5%  =    .")
    if days is None:
        return no_value(evidence=[cite])
    return value(days, evidence=[cite])

@field_rule(
    target="ny.source_documents.it2105_9_2025_fill_in.page_2.field_17",
    type="rate",
    mode="calculated",
    provides="third_installment_september_december_early_payment_penalty_rate",
)
def third_installment_september_december_early_payment_penalty_rate(context):
    days = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_2.field_16",
        type="whole_number",
    )
    form_cite = embedded("September 15 - =  (     ÷ 365)  × 9.5%  =    .")
    instr_cite = instruction(
        "ny.source_documents.it2105_9i_2025.section_0007",
        "If any payment was\nmade after September 15, 2025, but before December 31, 2025,\ncompute the number of days from September 15, 2025, to the\ndate the payment was made and divide by 365.",
    )
    if days is None:
        return no_value(evidence=[form_cite])
    step1 = round_rate(days / 365, 4)
    rate = round_rate(step1 * 95 / 1000, 5)
    return value(rate, evidence=[form_cite, instr_cite])

@field_rule(
    target="ny.source_documents.it2105_9_2025_fill_in.page_2.field_18",
    type="date",
    mode="user_entry",
)
def third_installment_january_payment_date(context):
    dt = fact(
        context,
        "third_installment_january_payment_date",
        type="date",
        label="Third installment penalty period date paid (January 1 - )",
    )
    cite = embedded("January 1 -")
    if dt is None:
        return no_value(evidence=[cite])
    return value(dt, evidence=[cite])

@field_rule(
    target="ny.source_documents.it2105_9_2025_fill_in.page_2.field_19",
    type="whole_number",
    mode="user_entry",
)
def third_installment_january_penalty_days(context):
    days = fact(
        context,
        "third_installment_january_penalty_days",
        type="whole_number",
        label="Third installment penalty period (January 1 - January 15) number of days",
    )
    cite = embedded("January 1 -                 =  (     ÷ 365)  × 9.5%  =    .")
    if days is None:
        return no_value(evidence=[cite])
    return value(days, evidence=[cite])

@field_rule(
    target="ny.source_documents.it2105_9_2025_fill_in.page_2.field_20",
    type="rate",
    mode="calculated",
    provides="third_installment_january_early_payment_penalty_rate",
)
def third_installment_january_early_payment_penalty_rate(context):
    days = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_2.field_19",
        type="whole_number",
    )
    form_cite = embedded("January 1 -                 =  (     ÷ 365)  × 9.5%  =    .")
    instr_cite = instruction(
        "ny.source_documents.it2105_9i_2025.section_0007",
        "If any payment\nwas made after December 31, 2025, but before January 15, 2026,\ncompute the number of days from January 1, 2026, to the date the\npayment was made and divide by 365. Then multiply the result by\nthe interest rate to compute the factor to enter on line 35.",
    )
    if days is None:
        return no_value(evidence=[form_cite])
    step1 = round_rate(days / 365, 4)
    rate = round_rate(step1 * 95 / 1000, 5)
    return value(rate, evidence=[form_cite, instr_cite])

@field_rule(
    target="ny.source_documents.it2105_9_2025_fill_in.page_2.field_21",
    type="rate",
    mode="calculated",
    provides="third_installment_early_payment_total_penalty_rate",
)
def third_installment_early_payment_total_penalty_rate(context):
    rate_1 = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_2.field_17",
        type="rate",
    )
    rate_2 = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_2.field_20",
        type="rate",
    )
    cite = embedded("Total")
    if rate_1 is None and rate_2 is None:
        return no_value(evidence=[cite])
    val_1 = rate_1 if rate_1 is not None else 0
    val_2 = rate_2 if rate_2 is not None else 0
    return value(round_rate(val_1 + val_2, 5), evidence=[cite])

@field_rule(
    target="ny.source_documents.it2105_9_2025_fill_in.page_2.field_22",
    type="rate",
    mode="calculated",
    provides="third_installment_penalty_rate",
)
def third_installment_penalty_rate(context):
    line_25 = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_1.field_31",
        type="money",
    )
    line_28 = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_1.field_42",
        type="money",
        blank="zero",
    )
    early_rate = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_2.field_21",
        type="rate",
    )
    default_cite = embedded(".03173")
    instr_cite = instruction(
        "ny.source_documents.it2105_9i_2025.section_0007",
        "Line 35 – Enter on line 35, column C, the factor .03173 if no\npayment was made before January 15, 2026.",
    )
    underpayment_condition_cite = instruction(
        "ny.source_documents.it2105_9i_2025.section_0007",
        "Complete only those lines from line 31 through 38 for periods in which there are underpayments.",
    )
    if line_25 is None or line_25 <= line_28:
        return no_value(evidence=[underpayment_condition_cite])
    if early_rate is not None:
        return value(early_rate, evidence=[instr_cite])
    return value(0.03173, evidence=[default_cite, instr_cite])

@field_rule(
    target="ny.source_documents.it2105_9_2025_fill_in.page_2.field_23",
    type="money",
    mode="calculated",
    provides="third_installment_penalty",
)
def third_installment_penalty(context):
    line_30_c = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_2.field_3",
        type="money",
    )
    line_35 = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_2.field_22",
        type="rate",
    )
    form_cite = embedded("36  Multiply line 30, column C by line 35")
    instr_cite = instruction(
        "ny.source_documents.it2105_9i_2025.section_0007",
        "Line 36 – Compute line 36 by multiplying the underpayment on\nline 30 by the factor on line 35.",
    )
    if line_30_c is None or line_35 is None:
        return no_value(evidence=[form_cite])
    penalty = round_dollars(line_30_c * line_35)
    return value(penalty, evidence=[form_cite, instr_cite])

@field_rule(
    target="ny.source_documents.it2105_9_2025_fill_in.page_2.field_24",
    type="date",
    mode="user_entry",
)
def fourth_installment_payment_date(context):
    dt = fact(
        context,
        "fourth_installment_payment_date",
        type="date",
        label="Fourth installment penalty period date paid (January 15 - )",
    )
    cite = embedded("January 15 -")
    if dt is None:
        return no_value(evidence=[cite])
    return value(dt, evidence=[cite])

@field_rule(
    target="ny.source_documents.it2105_9_2025_fill_in.page_2.field_25",
    type="whole_number",
    mode="user_entry",
)
def fourth_installment_penalty_days(context):
    days = fact(
        context,
        "fourth_installment_penalty_days",
        type="whole_number",
        label="Fourth installment penalty period number of days",
    )
    cite = embedded("(     ÷ 365) × 9.5% =")
    if days is None:
        return no_value(evidence=[cite])
    return value(days, evidence=[cite])

@field_rule(
    target="ny.source_documents.it2105_9_2025_fill_in.page_2.field_26",
    type="rate",
    mode="calculated",
    provides="fourth_installment_early_payment_penalty_rate",
)
def fourth_installment_early_payment_penalty_rate(context):
    days = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_2.field_25",
        type="whole_number",
    )
    form_cite = embedded("(     ÷ 365) × 9.5% =")
    instr_cite = instruction(
        "ny.source_documents.it2105_9i_2025.section_0007",
        "compute the\nnumber of days from January 15, 2026, to the date the payment was\nmade and divide by 365. Then multiply the result by the interest rate\nto compute the factor to enter on line 37.",
    )
    if days is None:
        return no_value(evidence=[form_cite])
    step1 = round_rate(days / 365, 4)
    rate = round_rate(step1 * 95 / 1000, 5)
    return value(rate, evidence=[form_cite, instr_cite])

@field_rule(
    target="ny.source_documents.it2105_9_2025_fill_in.page_2.field_27",
    type="rate",
    mode="calculated",
    provides="fourth_installment_penalty_rate",
)
def fourth_installment_penalty_rate(context):
    line_25 = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_1.field_32",
        type="money",
    )
    line_28 = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_1.field_43",
        type="money",
        blank="zero",
    )
    early_rate = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_2.field_26",
        type="rate",
    )
    default_cite = embedded(".02341")
    instr_cite = instruction(
        "ny.source_documents.it2105_9i_2025.section_0007",
        "Line 37 – Enter on line 37, column D, the factor .02341 if no\npayment was made before April 15, 2026.",
    )
    underpayment_condition_cite = instruction(
        "ny.source_documents.it2105_9i_2025.section_0007",
        "Complete only those lines from line 31 through 38 for periods in which there are underpayments.",
    )
    if line_25 is None or line_25 <= line_28:
        return no_value(evidence=[underpayment_condition_cite])
    if early_rate is not None:
        return value(early_rate, evidence=[instr_cite])
    return value(0.02341, evidence=[default_cite, instr_cite])

@field_rule(
    target="ny.source_documents.it2105_9_2025_fill_in.page_2.field_28",
    type="money",
    mode="calculated",
    provides="fourth_installment_penalty",
)
def fourth_installment_penalty(context):
    line_30_d = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_2.field_4",
        type="money",
    )
    line_37 = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_2.field_27",
        type="rate",
    )
    form_cite = embedded("38  Multiply line 30, column D by line 37")
    instr_cite = instruction(
        "ny.source_documents.it2105_9i_2025.section_0007",
        "Line 38 – Compute line 38 by multiplying the underpayment on line\n30 by the factor on line 37.",
    )
    if line_30_d is None or line_37 is None:
        return no_value(evidence=[form_cite])
    penalty = round_dollars(line_30_d * line_37)
    return value(penalty, evidence=[form_cite, instr_cite])

@field_rule(
    target="ny.source_documents.it2105_9_2025_fill_in.page_2.field_29",
    type="money",
    mode="calculated",
    provides="underpayment_penalty_regular_method",
)
def underpayment_penalty_regular_method(context):
    line_15 = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_1.field_19",
        type="money",
    )
    cite_1 = embedded("39  Penalty. Add lines 32, 34, 36, and 38. Enter here and on Form IT-201, line 81;")
    cite_2 = embedded("Form IT-203, line 71; or Form IT-205, line 42")
    if line_15 is not None and line_15 < dollars(300):
        return no_value(evidence=[cite_1, cite_2])
    line_32 = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_2.field_9",
        type="money",
    )
    line_34 = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_2.field_14",
        type="money",
    )
    line_36 = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_2.field_23",
        type="money",
    )
    line_38 = field(
        context,
        "ny.source_documents.it2105_9_2025_fill_in.page_2.field_28",
        type="money",
    )
    if line_32 is None and line_34 is None and line_36 is None and line_38 is None:
        return no_value(evidence=[cite_1, cite_2])
    val_32 = line_32 if line_32 is not None else dollars(0)
    val_34 = line_34 if line_34 is not None else dollars(0)
    val_36 = line_36 if line_36 is not None else dollars(0)
    val_38 = line_38 if line_38 is not None else dollars(0)
    tot = val_32 + val_34 + val_36 + val_38
    return value(tot, evidence=[cite_1, cite_2])
