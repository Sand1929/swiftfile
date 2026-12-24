@field_rule(
    target="va.source_documents.2025_form_760f.page_1.field_1",
    type="text",
    mode="user_entry",
)
def taxable_year_beginning_date(context):
    val = fact(
        context,
        "taxable_year_begin_date",
        type="text",
        label="Calendar Year 2025 or taxable year beginning",
    )
    return value(
        val, evidence=[embedded("Calendar Year 2025 or taxable year beginning")]
    )


@field_rule(
    target="va.source_documents.2025_form_760f.page_1.field_2",
    type="text",
    mode="user_entry",
)
def taxable_year_ending_month_day(context):
    val = fact(
        context,
        "taxable_year_end_date.month_day",
        type="text",
        label="taxable year ending month and day",
    )
    return value(val, evidence=[embedded(", 2025 and ending")])


@field_rule(
    target="va.source_documents.2025_form_760f.page_1.field_3",
    type="text",
    mode="user_entry",
)
def taxable_year_ending_year(context):
    val = fact(
        context,
        "taxable_year_end_date.year",
        type="text",
        label="taxable year ending year",
    )
    return value(val, evidence=[embedded("taxable year ending year")])


@field_rule(
    target="va.source_documents.2025_form_760f.page_1.field_4",
    type="text",
    mode="user_entry",
)
def taxpayer_name_or_estate_trust(context):
    val = fact(
        context,
        "taxpayer_name",
        type="text",
        label="First Name, Middle Initial, and Last Name (of Both If Joint) - OR - Name of Estate or Trust",
    )
    return value(
        val,
        evidence=[
            embedded(
                "First Name, Middle Initial and Last Name (of Both if Joint) - OR - Name of Estate or Trust"
            )
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760f.page_1.field_5",
    type="text",
    mode="user_entry",
)
def taxpayer_ssn_or_fein(context):
    val = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your Social Security Number or FEIN",
    )
    return value(
        val, evidence=[embedded("Your Social Security Number or FEIN")]
    )

@field_rule(
    target="va.source_documents.2025_form_760f.page_1.field_6",
    type="text",
    mode="user_entry",
)
def fiduciary_name_and_title(context):
    val = fact(
        context,
        "fiduciary_name_and_title",
        type="text",
        label="If Estate or Trust, Name and Title of Fiduciary",
    )
    return value(
        val,
        evidence=[embedded("If Estate or Trust, Name and Title of Fiduciary")],
    )


@field_rule(
    target="va.source_documents.2025_form_760f.page_1.field_7",
    type="money",
    mode="calculated",
    provides="exception_1_prior_year_tax",
)
def exception_1_prior_year_tax(context):
    part_1_inst = instruction(
        "va.source_documents.2025_form_760f.section_0005",
        "If you underpaid your tax, complete this section to determine if\nyou meet one of the exceptions on Line 1 or Line 2. If you meet\neither exception, complete the appropriate line on this form.",
    )
    exception_1_form = embedded("1. Exception 1 – 2024 Virginia Income Tax")
    exception_1_inst = instruction(
        "va.source_documents.2025_form_760f.section_0005",
        "Line 1. Exception 1: You qualify if:\n(1) your withholding and any timely estimated tax\n\nthe tax (minus any Spouse Tax Adjustment, Tax\nCredit for Low Income Individuals, Credit for Tax\nPaid to Another State, and the tax credits from\nSchedule CR) on your return for the 2024 taxable\nyear; AND\n(2) You filed a 2024 Virginia return showing a tax liability;\n\nAND\n(3) the return was for a period of twelve months.",
    )
    line_4 = field(
        context,
        "va.source_documents.2025_form_760f.page_1.field_13",
        type="money",
    )
    if line_4 is None:
        return no_value(evidence=[part_1_inst, exception_1_form, exception_1_inst])
    line_7_dollars = field(
        context,
        "va.source_documents.2025_form_760f.page_1.field_19",
        type="money",
        blank="zero",
    )
    line_7_cents = field(
        context,
        "va.source_documents.2025_form_760f.page_1.field_20",
        type="whole_number",
        blank="zero",
    )
    line_7 = line_7_dollars + cents(line_7_cents)
    if line_7 >= line_4:
        return no_value(evidence=[part_1_inst, exception_1_form, exception_1_inst])
    line_5_dollars = field(
        context,
        "va.source_documents.2025_form_760f.page_1.field_15",
        type="money",
        blank="zero",
    )
    line_5_cents = field(
        context,
        "va.source_documents.2025_form_760f.page_1.field_16",
        type="whole_number",
        blank="zero",
    )
    line_5 = line_5_dollars + cents(line_5_cents)
    if line_5 <= dollars(0) or line_7 < line_5:
        return no_value(evidence=[part_1_inst, exception_1_form, exception_1_inst])
    showed_liability = fact(
        context,
        "prior_year_return_showed_tax_liability",
        type="boolean",
        label="Did you file a 2024 Virginia return showing a tax liability?",
    )
    if not showed_liability:
        return no_value(evidence=[part_1_inst, exception_1_form, exception_1_inst])
    twelve_months = fact(
        context,
        "prior_year_return_covered_full_12_month_year",
        type="boolean",
        label="Did your 2024 Virginia income tax return cover a full 12-month taxable year?",
    )
    if not twelve_months:
        return no_value(evidence=[part_1_inst, exception_1_form, exception_1_inst])
    return value(line_5, evidence=[part_1_inst, exception_1_form, exception_1_inst])


@field_rule(
    target="va.source_documents.2025_form_760f.page_1.field_8",
    type="money",
    mode="informational",
)
def exception_1_prior_year_tax_cents(context):
    return None


@field_rule(
    target="va.source_documents.2025_form_760f.page_1.field_9",
    type="money",
    mode="calculated",
    provides="exception_2_tax",
)
def exception_2_tax(context):
    part_1_inst = instruction(
        "va.source_documents.2025_form_760f.section_0005",
        "If you underpaid your tax, complete this section to determine if\nyou meet one of the exceptions on Line 1 or Line 2. If you meet\neither exception, complete the appropriate line on this form.",
    )
    exception_2_form = embedded(
        "2. Exception 2 – Estimated Tax Based on 2024 Income Using 2025 Rates and Exemptions"
    )
    exception_2_inst = instruction(
        "va.source_documents.2025_form_760f.section_0005",
        "Line 2. Exception 2: You qualify if your withholding and any timely\n\nestimated income tax payments (Line 7) for the 2025\nTaxable Year equal or exceed the amount that would be\ndue by computing your 2024 tax using the 2025 income\ntax rates and personal exemptions.",
    )
    line_8 = field(
        context,
        "va.source_documents.2025_form_760f.page_1.field_21",
        type="money",
    )
    if line_8 is None or line_8 <= dollars(0):
        return no_value(evidence=[part_1_inst, exception_2_form, exception_2_inst])
    line_7_dollars = field(
        context,
        "va.source_documents.2025_form_760f.page_1.field_19",
        type="money",
        blank="zero",
    )
    line_7_cents = field(
        context,
        "va.source_documents.2025_form_760f.page_1.field_20",
        type="whole_number",
        blank="zero",
    )
    line_7 = line_7_dollars + cents(line_7_cents)
    recomputed_tax = fact(
        context,
        "prior_year_tax_recomputed_using_current_year_rates_and_exemptions",
        type="money",
        label="2024 tax recomputed using 2025 Virginia Form 760/760PY/763/770 rates and exemptions",
        description="Tax computed on your 2024 Virginia return (Form 760, 760PY, 763, or 770) income using the 2025 income tax rates and personal exemptions from the 2025 Virginia income tax return instructions. Leave blank if not computed.",
    )
    if recomputed_tax is None or line_7 < recomputed_tax:
        return no_value(evidence=[part_1_inst, exception_2_form, exception_2_inst])
    return value(
        recomputed_tax, evidence=[part_1_inst, exception_2_form, exception_2_inst]
    )


@field_rule(
    target="va.source_documents.2025_form_760f.page_1.field_10",
    type="money",
    mode="informational",
)
def exception_2_tax_cents(context):
    return None

@field_rule(
    target="va.source_documents.2025_form_760f.page_1.field_11",
    type="money",
    mode="calculated",
    provides="income_tax_liability_after_credits",
)
def current_year_tax_liability_after_credits(context):
    line_cite = embedded("Adjustment and Tax Credits. See instructions.")
    intro_cite = instruction(
        "va.source_documents.2025_form_760f.section_0006",
        "Line 3. To compute your 2025 Virginia income tax liability:",
    )
    form_760_cite = instruction(
        "va.source_documents.2025_form_760f.section_0006",
        "A. Form 760 – Subtract from Form 760, Line 19 the total",
    )
    form_760py_cite = instruction(
        "va.source_documents.2025_form_760f.section_0006",
        "B. Form 760PY – Subtract from Form 760PY, Line 19 the",
    )
    form_763_cite = instruction(
        "va.source_documents.2025_form_760f.section_0006",
        "C. Form 763 – Subtract from Form 763, Line 19 the total",
    )
    form_770_cite = instruction(
        "va.source_documents.2025_form_760f.section_0006",
        "D. Form 770 – Subtract from Form 770, Line 4 the total",
    )
    credits_cite = instruction(
        "va.source_documents.2025_form_760f.section_0006",
        "of Lines 23 through 25, and enter the result; or",
    )

    osc_credit = semantic_value(context, "total_credit", type="money", blank="zero")
    cr_credits = semantic_value(
        context, "total_current_year_credits", type="money", blank="zero"
    )

    net_tax_760 = semantic_value(context, "net_amount_of_tax", type="money")
    if net_tax_760 is not None:
        low_income = semantic_value(
            context,
            "credit_for_low_income_individuals_or_earned_income_credit",
            type="money",
            blank="zero",
        )
        result = net_tax_760 - (low_income + osc_credit + cr_credits)
        return value(
            max(result, dollars(0)),
            evidence=[line_cite, intro_cite, form_760_cite, credits_cite],
        )

    total_tax_760py = semantic_value(context, "total_tax", type="money")
    if total_tax_760py is not None:
        low_income = semantic_value(
            context, "credit_amount_low_income_or_eic", type="money", blank="zero"
        )
        result = total_tax_760py - (low_income + osc_credit + cr_credits)
        return value(
            max(result, dollars(0)),
            evidence=[line_cite, intro_cite, form_760py_cite, credits_cite],
        )

    tax_763 = semantic_value(context, "nonresident_income_tax", type="money")
    if tax_763 is not None:
        low_income = semantic_value(
            context, "low_income_credit.credit_amount", type="money", blank="zero"
        )
        result = tax_763 - (low_income + osc_credit + cr_credits)
        return value(
            max(result, dollars(0)),
            evidence=[line_cite, intro_cite, form_763_cite, credits_cite],
        )

    tax_770 = fact(
        context,
        "form_770_line_4_tax",
        type="money",
        label="Form 770, Line 4 tax",
        description="The tax amount shown on Line 4 of your 2025 Virginia Form 770 (fiduciary income tax return).",
    )
    if tax_770 is None:
        return no_value(evidence=[line_cite, intro_cite, form_770_cite])
    credits_770 = fact(
        context,
        "form_770_line_5_credits",
        type="money",
        label="Form 770, Line 5 credits",
        description="The total of the credits included on Line 5 of your 2025 Virginia Form 770.",
    )
    if credits_770 is None:
        credits_770 = dollars(0)
    result = tax_770 - credits_770
    return value(
        max(result, dollars(0)),
        evidence=[line_cite, intro_cite, form_770_cite],
    )


@field_rule(
    target="va.source_documents.2025_form_760f.page_1.field_12",
    type="money",
    mode="informational",
)
def current_year_tax_liability_cents_display(context):
    return None


@field_rule(
    target="va.source_documents.2025_form_760f.page_1.field_13",
    type="money",
    mode="calculated",
    provides="two_thirds_current_year_tax",
)
def two_thirds_of_current_year_tax(context):
    form_cite = embedded(
        "4. Enter 66 and thirdsand thirdsand thirds% (.667) of the Amount on Line 3"
    )
    instr_cite = instruction(
        "va.source_documents.2025_form_760f.section_0006",
        "Line 4. Enter 662/3% (.667) of the amount on Line 3.",
    )
    line_3 = field(
        context, "va.source_documents.2025_form_760f.page_1.field_11", type="money"
    )
    if line_3 is None:
        return no_value(evidence=[form_cite, instr_cite])
    return value(round_cents(line_3 * 0.667), evidence=[form_cite, instr_cite])


@field_rule(
    target="va.source_documents.2025_form_760f.page_1.field_14",
    type="money",
    mode="informational",
)
def two_thirds_current_year_tax_cents_display(context):
    return None

@field_rule(
    target="va.source_documents.2025_form_760f.page_1.field_15",
    type="money",
    mode="user_entry",
)
def prior_year_tax_liability_after_credits_dollars(context):
    val = fact(
        context,
        "prior_year_tax_liability_after_credits.dollars",
        type="money",
        label="2024 Virginia income tax liability after credits (dollars)",
        description="Whole-dollar part of your 2024 Virginia income tax liability after the Spouse Tax Adjustment and tax credits, from your 2024 Virginia return.",
    )
    return value(
        val,
        evidence=[
            embedded(
                "5. Enter 2024 Income Tax Liability After the Spouse Tax Adjustment and Tax Credits"
            ),
            instruction(
                "va.source_documents.2025_form_760f.section_0006",
                "Line 5. Enter the amount of your 2024 income tax liability after",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760f.page_1.field_16",
    type="whole_number",
    mode="user_entry",
)
def prior_year_tax_liability_after_credits_cents(context):
    val = fact(
        context,
        "prior_year_tax_liability_after_credits.cents",
        type="whole_number",
        label="2024 Virginia income tax liability after credits (cents)",
        description="Cents part (0-99) of your 2024 Virginia income tax liability after the Spouse Tax Adjustment and tax credits, from your 2024 Virginia return.",
    )
    return value(
        val,
        evidence=[
            embedded(
                "5. Enter 2024 Income Tax Liability After the Spouse Tax Adjustment and Tax Credits - cents"
            )
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760f.page_1.field_17",
    type="money",
    mode="calculated",
    provides="required_annual_payment",
)
def lesser_of_line_4_or_line_5(context):
    form_cite = embedded("6. Enter the Amount from Line 4 or Line 5, Whichever is Less")
    instr_cite = instruction(
        "va.source_documents.2025_form_760f.section_0006",
        "Line 6. Enter the amount from Line 4 or Line 5, whichever is less.",
    )
    line_4 = field(
        context, "va.source_documents.2025_form_760f.page_1.field_13", type="money"
    )
    line_5_dollars = field(
        context, "va.source_documents.2025_form_760f.page_1.field_15", type="money"
    )
    if line_5_dollars is None:
        if line_4 is None:
            return no_value(evidence=[form_cite, instr_cite])
        return value(line_4, evidence=[form_cite, instr_cite])
    line_5_cents = field(
        context,
        "va.source_documents.2025_form_760f.page_1.field_16",
        type="whole_number",
        blank="zero",
    )
    line_5 = line_5_dollars + cents(line_5_cents)
    if line_4 is None:
        return value(line_5, evidence=[form_cite, instr_cite])
    return value(min(line_4, line_5), evidence=[form_cite, instr_cite])


@field_rule(
    target="va.source_documents.2025_form_760f.page_1.field_18",
    type="money",
    mode="informational",
)
def lesser_of_line_4_or_line_5_cents_display(context):
    return None

@field_rule(
    target="va.source_documents.2025_form_760f.page_1.field_19",
    type="money",
    mode="user_entry",
)
def tax_withheld_and_estimated_paid_dollars(context):
    val = fact(
        context,
        "tax_withheld_and_estimated_payments.dollars",
        type="money",
        label="Virginia tax withheld and estimated tax paid by January 15, 2026 (dollars)",
        description="Whole-dollar part of the total 2025 Virginia income tax withheld plus any estimated tax paid or credited by January 15, 2026 (fiscal year filers use the corresponding fiscal year date).",
    )
    return value(
        val,
        evidence=[
            embedded(
                "7. Enter the Amount of Tax Withheld and/or the Amount of Estimated Tax Paid or Credited by"
            ),
            embedded("January 15, 2026"),
            instruction(
                "va.source_documents.2025_form_760f.section_0006",
                "Line 7. Enter the total amount of income tax withheld and any",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760f.page_1.field_20",
    type="whole_number",
    mode="user_entry",
)
def tax_withheld_and_estimated_paid_cents(context):
    val = fact(
        context,
        "tax_withheld_and_estimated_payments.cents",
        type="whole_number",
        label="Virginia tax withheld and estimated tax paid by January 15, 2026 (cents)",
        description="Cents part (0-99) of the total 2025 Virginia income tax withheld plus any estimated tax paid or credited by January 15, 2026.",
    )
    return value(
        val,
        evidence=[
            embedded("January 15, 2026"),
            instruction(
                "va.source_documents.2025_form_760f.section_0006",
                "Line 7. Enter the total amount of income tax withheld and any",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760f.page_1.field_21",
    type="money",
    mode="calculated",
    provides="underpayment_of_estimated_tax",
)
def underpayment_of_estimated_tax_line_8(context):
    form_cite = embedded("(Subtract the amount on Line 7 from the amount on Line 6)")
    instr_cite = instruction(
        "va.source_documents.2025_form_760f.section_0006",
        "Line 8. Underpayment of Estimated Tax – Subtract the amount",
    )
    line_6 = field(
        context, "va.source_documents.2025_form_760f.page_1.field_17", type="money"
    )
    if line_6 is None:
        return no_value(evidence=[form_cite, instr_cite])
    line_7_dollars = field(
        context,
        "va.source_documents.2025_form_760f.page_1.field_19",
        type="money",
        blank="zero",
    )
    line_7_cents = field(
        context,
        "va.source_documents.2025_form_760f.page_1.field_20",
        type="whole_number",
        blank="zero",
    )
    line_7 = line_7_dollars + cents(line_7_cents)
    result = line_6 - line_7
    return value(max(result, dollars(0)), evidence=[form_cite, instr_cite])


@field_rule(
    target="va.source_documents.2025_form_760f.page_1.field_22",
    type="money",
    mode="informational",
)
def underpayment_of_estimated_tax_line_8_cents(context):
    return None

@field_rule(
    target="va.source_documents.2025_form_760f.page_1.field_23",
    type="money",
    mode="copied",
)
def underpayment_from_line_8(context):
    form_cite = embedded("9. Amount of Underpayment From Line 8")
    line_9_cite = instruction(
        "va.source_documents.2025_form_760f.section_0007",
        "Line 9. If Line 8 is an underpayment, enter the amount here.",
    )
    part_i_cite = instruction(
        "va.source_documents.2025_form_760f.section_0005",
        "If you underpaid your tax, complete this section to determine if\n"
        "you meet one of the exceptions on Line 1 or Line 2. If you meet\n"
        "either exception, complete the appropriate line on this form. If you\n"
        "do not meet either exception, complete PART III to compute the\n"
        "addition to tax.",
    )
    line_8 = field(
        context,
        "va.source_documents.2025_form_760f.page_1.field_21",
        type="money",
    )
    if line_8 is None or line_8 <= dollars(0):
        return no_value(evidence=[form_cite, line_9_cite])
    line_7_dollars = field(
        context,
        "va.source_documents.2025_form_760f.page_1.field_19",
        type="money",
        blank="zero",
    )
    line_7_cents = field(
        context,
        "va.source_documents.2025_form_760f.page_1.field_20",
        type="whole_number",
        blank="zero",
    )
    line_7 = line_7_dollars + cents(line_7_cents)
    line_1 = field(
        context,
        "va.source_documents.2025_form_760f.page_1.field_7",
        type="money",
    )
    if line_1 is not None and line_7 >= line_1:
        return no_value(evidence=[form_cite, line_9_cite, part_i_cite])
    line_2 = field(
        context,
        "va.source_documents.2025_form_760f.page_1.field_9",
        type="money",
    )
    if line_2 is not None and line_7 >= line_2:
        return no_value(evidence=[form_cite, line_9_cite, part_i_cite])
    return value(line_8, evidence=[form_cite, line_9_cite, part_i_cite])


@field_rule(
    target="va.source_documents.2025_form_760f.page_1.field_24",
    type="money",
    mode="informational",
)
def underpayment_from_line_8_cents_display(context):
    return None


@field_rule(
    target="va.source_documents.2025_form_760f.page_1.field_25",
    type="whole_number",
    mode="user_entry",
)
def underpayment_days_subject_to_interest(context):
    form_cite = embedded(
        "10. Number of Days After January 15, 2026, Through the Date the Amount on Line 9 Was Paid or\n"
        "May 1, 2026, Whichever is Earlier\n"
        "(If May 1 is earlier, enter 106)"
    )
    instr_cite = instruction(
        "va.source_documents.2025_form_760f.section_0007",
        "Line 10. Compute the number of days that the underpayment on\n\n"
        "Line 9 was late.\n"
        "NOTE: Fiscal year taxpayers \u2013 If you filed your return on\n"
        "a fiscal year basis, compute the number of days based\n"
        "on the due date of your income tax return.",
    )
    line_9 = field(
        context,
        "va.source_documents.2025_form_760f.page_1.field_23",
        type="money",
    )
    if line_9 is None or line_9 <= dollars(0):
        return no_value(evidence=[form_cite, instr_cite])
    days = fact(
        context,
        "underpayment_days_subject_to_interest",
        type="whole_number",
        label="Number of days after January 15, 2026 through date paid or May 1, 2026",
        description="Number of days after January 15, 2026 through the date the Line 9 underpayment was paid or May 1, 2026, whichever is earlier (enter 106 if May 1 is earlier; fiscal year filers compute days based on their return due date).",
    )
    if days is None:
        return no_value(evidence=[form_cite, instr_cite])
    return value(days, evidence=[form_cite, instr_cite])


@field_rule(
    target="va.source_documents.2025_form_760f.page_1.field_26",
    type="rate",
    mode="calculated",
    provides="underpayment_interest_rate_factor",
)
def underpayment_interest_rate_factor(context):
    form_cite = embedded(
        "11. Multiply Line 10 by the Daily Interest Rate of .00025 (9% per annum)"
    )
    instr_cite = instruction(
        "va.source_documents.2025_form_760f.section_0007",
        "Line 11. Multiply Line 10 by the daily rate of .00025 (9% per\n\n"
        "annum).\n"
        "NOTE: Fiscal year taxpayers - If you filed your return on\n"
        "a fiscal year basis, change the interest rate to correspond\n"
        "to the daily interest rate applicable to the due date of your\n"
        "income tax return.",
    )
    line_9 = field(
        context,
        "va.source_documents.2025_form_760f.page_1.field_23",
        type="money",
    )
    if line_9 is None or line_9 <= dollars(0):
        return no_value(evidence=[form_cite, instr_cite])
    days = field(
        context,
        "va.source_documents.2025_form_760f.page_1.field_25",
        type="whole_number",
    )
    if days is None:
        return no_value(evidence=[form_cite, instr_cite])
    fy_begin = field(
        context,
        "va.source_documents.2025_form_760f.page_1.field_1",
        type="text",
    )
    fy_end_month_day = field(
        context,
        "va.source_documents.2025_form_760f.page_1.field_2",
        type="text",
    )
    fy_end_year = field(
        context,
        "va.source_documents.2025_form_760f.page_1.field_3",
        type="text",
    )
    is_fiscal_year = (
        (fy_begin is not None and fy_begin != "")
        or (fy_end_month_day is not None and fy_end_month_day != "")
        or (fy_end_year is not None and fy_end_year != "")
    )
    daily_rate = 0.00025
    if is_fiscal_year:
        fiscal_rate = fact(
            context,
            "fiscal_year_daily_interest_rate",
            type="rate",
            label="Daily interest rate applicable to your fiscal-year return due date",
            description="Daily interest rate published by the Virginia Department of Taxation applicable to the due date of your fiscal-year Virginia income tax return (leave blank to use .00025).",
        )
        if fiscal_rate is not None and 0 <= fiscal_rate <= 0.002:
            daily_rate = fiscal_rate
    max_days = 365 if is_fiscal_year else 106
    eff_days = min(max(days, 0), max_days)
    return value(min(eff_days * daily_rate, 1.0), evidence=[form_cite, instr_cite])

@field_rule(
    target="va.source_documents.2025_form_760f.page_1.field_27",
    type="money",
    mode="calculated",
    provides="addition_to_tax_balance_due",
)
def addition_to_tax_balance_due(context):
    form_cite = embedded(
        "12. Addition to Tax Balance Due – Multiply the Amount on Line 9 by Line 11"
    )
    instr_cite = instruction(
        "va.source_documents.2025_form_760f.section_0007",
        "Line 12. Addition to Tax – Multiply the amount on Line 9 by Line 11.",
    )
    line_9_cite = instruction(
        "va.source_documents.2025_form_760f.section_0007",
        "Line 9. If Line 8 is an underpayment, enter the amount here.",
    )
    line_9 = field(
        context, "va.source_documents.2025_form_760f.page_1.field_23", type="money"
    )
    if line_9 is None or line_9 <= dollars(0):
        return no_value(evidence=[form_cite, instr_cite, line_9_cite])
    line_11 = field(
        context, "va.source_documents.2025_form_760f.page_1.field_26", type="rate"
    )
    if line_11 is None:
        return no_value(evidence=[form_cite, instr_cite])
    return value(round_cents(line_9 * line_11), evidence=[form_cite, instr_cite])


@field_rule(
    target="va.source_documents.2025_form_760f.page_1.field_28",
    type="money",
    mode="informational",
)
def addition_to_tax_balance_due_cents(context):
    return None
