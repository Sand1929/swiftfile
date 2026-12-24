@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_1",
    type="text",
    mode="user_entry",
)
def fiscal_year_beginning_month_day(context):
    beginning_date = fact(
        context,
        "fiscal_year_beginning_month_day",
        type="text",
        label="Fiscal Year Filers: Enter beginning date",
    )
    return value(
        beginning_date,
        evidence=[embedded("Fiscal Year Filers: Enter beginning date")],
    )


@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_2",
    type="text",
    mode="user_entry",
)
def fiscal_year_beginning_year(context):
    beginning_year = fact(
        context,
        "fiscal_year_beginning_year",
        type="text",
        label="Fiscal Year Filers: Enter beginning date 20",
    )
    return value(
        beginning_year,
        evidence=[embedded("Fiscal Year Filers: Enter beginning date")],
    )


@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_3",
    type="text",
    mode="user_entry",
)
def fiscal_year_ending_month_day(context):
    ending_date = fact(
        context,
        "fiscal_year_ending_month_day",
        type="text",
        label="ending date",
    )
    return value(ending_date, evidence=[embedded("ending date")])


@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_4",
    type="text",
    mode="user_entry",
)
def fiscal_year_ending_year(context):
    ending_year = fact(
        context,
        "fiscal_year_ending_year",
        type="text",
        label="ending date 20",
    )
    return value(ending_year, evidence=[embedded("ending date")])


@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_5",
    type="boolean",
    mode="user_entry",
)
def fiscal_year_filer(context):
    is_fiscal_year = fact(
        context,
        "fiscal_year_filer",
        type="boolean",
        label="and check here",
    )
    return value(is_fiscal_year, evidence=[embedded("and check here")])

@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_6",
    type="text",
    mode="user_entry",
)
def form_760c_taxpayer_or_estate_name(context):
    name = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name (of both if joint) or name of estate or trust",
        description="First name, middle initial, and last name (of both if joint), or the name of the estate or trust.",
    )
    return value(
        name,
        evidence=[embedded("First Name, Middle Initial, and Last Name (of Both If Joint) - OR - Name of Estate or Trust")],
    )


@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_7",
    type="text",
    mode="user_entry",
)
def form_760c_taxpayer_ssn_or_fein(context):
    ssn_or_fein = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your Social Security Number or FEIN",
    )
    return value(ssn_or_fein, evidence=[embedded("Your Social Security Number or FEIN")])


@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_8",
    type="text",
    mode="user_entry",
)
def form_760c_fiduciary_name_and_title(context):
    fiduciary = fact(
        context,
        "fiduciary_name_and_title",
        type="text",
        label="Fiduciary name and title (estates or trusts only)",
        description="If filing for an estate or trust, the name and title of the fiduciary.",
    )
    return value(fiduciary, evidence=[embedded("If Estate or Trust, Name and Title of Fiduciary")])


@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_9",
    type="text",
    mode="user_entry",
)
def form_760c_spouse_ssn(context):
    fs_760c = choice(
        context,
        "filing_status",
        label="Virginia filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married, filing joint return",
            "married_filing_separately": "Married, filing separate return",
            "married_filing_combined": "Married, filing separately on this combined return (Form 760PY Filing Status 4)",
            "married_spouse_no_income": "Married, spouse has no income from any source (Form 763)",
        },
    )
    if fs_760c not in ("married_filing_jointly", "married_filing_combined", "2", "4"):
        return no_value(evidence=[embedded("Spouse's Social Security Number")])
    spouse_ssn_value = fact(
        context,
        "spouse_ssn",
        type="text",
        label="Spouse's Social Security Number",
    )
    return value(spouse_ssn_value, evidence=[embedded("Spouse's Social Security Number")])


@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_10",
    type="money",
    mode="calculated",
    provides="income_tax_liability_after_spouse_tax_adjustment_and_tax_credits",
)
def form_760c_line_1_current_year_tax_liability_after_credits(context):
    line_label = embedded("1. 2025 Income Tax Liability After Spouse Tax Adjustment and Tax Credits")
    start = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "Line 1 - Start with the tax liability reported on your income tax return.",
    )
    subtract = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "Subtract the Spouse Tax Adjustment and tax credits and enter the",
    )
    note = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "(NOTE: Estimated tax payments, income tax withheld,\nand extension payments are not tax credits.)",
    )
    osc_credit = semantic_value(context, "total_credit", type="money", blank="zero")
    cr_credits = semantic_value(context, "total_current_year_credits", type="money", blank="zero")

    resident_tax = semantic_value(context, "net_amount_of_tax", type="money")
    if resident_tax is not None:
        low_income = semantic_value(
            context, "credit_for_low_income_individuals_or_earned_income_credit", type="money", blank="zero"
        )
        result = resident_tax - low_income - osc_credit - cr_credits
        return value(max(result, dollars(0)), evidence=[line_label, start, subtract, note])

    part_year_tax = semantic_value(context, "total_tax", type="money")
    if part_year_tax is not None:
        low_income_py = semantic_value(context, "credit_amount_low_income_or_eic", type="money", blank="zero")
        result_py = part_year_tax - low_income_py - osc_credit - cr_credits
        return value(max(result_py, dollars(0)), evidence=[line_label, start, subtract, note])

    nonresident_tax = semantic_value(context, "nonresident_income_tax", type="money")
    if nonresident_tax is not None:
        low_income_nr = semantic_value(context, "low_income_credit.credit_amount", type="money", blank="zero")
        result_nr = nonresident_tax - low_income_nr - osc_credit - cr_credits
        return value(max(result_nr, dollars(0)), evidence=[line_label, start, subtract, note])

    return no_value(evidence=[line_label, start])

@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_11",
    type="money",
    mode="calculated",
    provides="ninety_percent_of_tax_liability",
)
def ninety_percent_of_tax_liability(context):
    line_1 = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_10",
        type="money",
    )
    source = embedded("2. Enter 90% of the Amount Shown on Line 1")
    if line_1 is None:
        return no_value(evidence=[source])
    return value(round_cents(line_1 * 0.9), evidence=[source])


@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_12",
    type="money",
    mode="user_entry",
)
def prior_year_income_tax_liability_after_spouse_tax_adjustment_and_tax_credits(context):
    liability = fact(
        context,
        "prior_year_income_tax_liability_after_spouse_tax_adjustment_and_tax_credits",
        type="money",
        label="2024 Income Tax Liability After Spouse Tax Adjustment and Tax Credits",
    )
    return value(
        liability,
        evidence=[
            embedded(
                "3. 2024 Income Tax Liability After Spouse Tax Adjustment and Tax Credits"
            )
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_13",
    type="money",
    mode="calculated",
    provides="lesser_of_ninety_percent_current_year_or_prior_year_tax",
)
def lesser_of_ninety_percent_current_year_or_prior_year_tax(context):
    line_2 = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_11",
        type="money",
    )
    line_3 = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_12",
        type="money",
    )
    source = embedded("4. Enter the Amount From Line 2 or Line 3, Whichever Is Less")
    if line_2 is None and line_3 is None:
        return no_value(evidence=[source])
    if line_2 is None:
        return value(line_3, evidence=[source])
    if line_3 is None:
        return value(line_2, evidence=[source])
    return value(min(line_2, line_3), evidence=[source])

@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_14",
    type="whole_number",
    mode="calculated",
    provides="number_of_installment_periods_liable",
)
def number_of_installment_periods_liable(context):
    is_fiscal_year = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_5",
        type="boolean",
    )
    source = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "Line 5 - Enter the number of payments required.",
    )
    if is_fiscal_year:
        payments = fact(
            context,
            "fiscal_year_payments_required",
            type="whole_number",
            label="Number of payments required for fiscal year",
        )
        if payments is None:
            return no_value(evidence=[source])
        return value(payments, evidence=[source])

    date_received = fact(
        context,
        "date_income_received",
        type="date",
        label="Date when income subject to estimated tax was first received in 2025",
    )
    if date_received is None:
        line_4 = field(
            context,
            "va.source_documents.2025_form_760c.page_1.field_13",
            type="money",
        )
        if line_4 is not None and line_4 > dollars(0):
            return value(whole_number(4), evidence=[source])
        return no_value(evidence=[source])
    payments = lookup(
        context,
        "va.form760c.payments_required_table",
        keys=[date_received],
        type="whole_number",
        column="payments_required",
    )
    if payments is None:
        return no_value(evidence=[source])
    return value(payments, evidence=[source])

@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_15",
    type="money",
    mode="calculated",
    provides="installment_tax_liability_period_1",
)
def installment_tax_liability_period_1(context):
    line_4 = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_13",
        type="money",
    )
    line_5 = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_14",
        type="whole_number",
    )
    form_text = embedded(
        "7. Tax Liability (Divide the amount on Line 4 by the number of installments reported on Line 5 and enter the result in the appropriate columns.)"
    )
    inst_text = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "4 payments were required",
    )
    if line_4 is None or line_5 is None or line_5 < 4:
        return no_value(evidence=[form_text, inst_text])
    return value(round_cents(line_4 / line_5), evidence=[form_text, inst_text])


@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_16",
    type="money",
    mode="calculated",
    provides="installment_tax_liability_period_2",
)
def installment_tax_liability_period_2(context):
    line_4 = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_13",
        type="money",
    )
    line_5 = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_14",
        type="whole_number",
    )
    form_text = embedded(
        "7. Tax Liability (Divide the amount on Line 4 by the number of installments reported on Line 5 and enter the result in the appropriate columns.)"
    )
    inst_text = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "3 payments were required",
    )
    if line_4 is None or line_5 is None or line_5 < 3:
        return no_value(evidence=[form_text, inst_text])
    return value(round_cents(line_4 / line_5), evidence=[form_text, inst_text])


@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_17",
    type="money",
    mode="calculated",
    provides="installment_tax_liability_period_3",
)
def installment_tax_liability_period_3(context):
    line_4 = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_13",
        type="money",
    )
    line_5 = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_14",
        type="whole_number",
    )
    form_text = embedded(
        "7. Tax Liability (Divide the amount on Line 4 by the number of installments reported on Line 5 and enter the result in the appropriate columns.)"
    )
    inst_text = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "2 payments were required",
    )
    if line_4 is None or line_5 is None or line_5 < 2:
        return no_value(evidence=[form_text, inst_text])
    return value(round_cents(line_4 / line_5), evidence=[form_text, inst_text])


@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_18",
    type="money",
    mode="calculated",
    provides="installment_tax_liability_period_4",
)
def installment_tax_liability_period_4(context):
    line_4 = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_13",
        type="money",
    )
    line_5 = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_14",
        type="whole_number",
    )
    form_text = embedded(
        "7. Tax Liability (Divide the amount on Line 4 by the number of installments reported on Line 5 and enter the result in the appropriate columns.)"
    )
    inst_text = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "1 payment was required",
    )
    if line_4 is None or line_5 is None or line_5 < 1:
        return no_value(evidence=[form_text, inst_text])
    return value(round_cents(line_4 / line_5), evidence=[form_text, inst_text])

@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_19",
    type="money",
    mode="calculated",
)
def income_tax_withheld_col_a(context):
    ev = [embedded("8. Enter the Income Tax Withheld for Each Installment Period")]
    amount = fact(
        context,
        "income_tax_withheld.col_a",
        type="money",
        label="Enter the Income Tax Withheld for Each Installment Period",
    )
    if amount is not None:
        return value(amount, evidence=ev)
    tp_wh = fact(context, "taxpayer_virginia_withholding", type="money", label="Your Virginia income tax withheld")
    sp_wh = fact(context, "virginia_tax_withheld.spouse", type="money", label="Spouse's Virginia income tax withheld")
    if tp_wh is not None or sp_wh is not None:
        tot_wh = (tp_wh if tp_wh is not None else dollars(0)) + (sp_wh if sp_wh is not None else dollars(0))
        if tot_wh > dollars(0):
            return value(round_cents(tot_wh * 0.25), evidence=ev)
    return no_value(evidence=ev)


@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_20",
    type="money",
    mode="calculated",
)
def income_tax_withheld_col_b(context):
    ev = [embedded("8. Enter the Income Tax Withheld for Each Installment Period")]
    amount = fact(
        context,
        "income_tax_withheld.col_b",
        type="money",
        label="Enter the Income Tax Withheld for Each Installment Period",
    )
    if amount is not None:
        return value(amount, evidence=ev)
    tp_wh = fact(context, "taxpayer_virginia_withholding", type="money", label="Your Virginia income tax withheld")
    sp_wh = fact(context, "virginia_tax_withheld.spouse", type="money", label="Spouse's Virginia income tax withheld")
    if tp_wh is not None or sp_wh is not None:
        tot_wh = (tp_wh if tp_wh is not None else dollars(0)) + (sp_wh if sp_wh is not None else dollars(0))
        if tot_wh > dollars(0):
            return value(round_cents(tot_wh * 0.25), evidence=ev)
    return no_value(evidence=ev)


@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_21",
    type="money",
    mode="calculated",
)
def income_tax_withheld_col_c(context):
    ev = [embedded("8. Enter the Income Tax Withheld for Each Installment Period")]
    amount = fact(
        context,
        "income_tax_withheld.col_c",
        type="money",
        label="Enter the Income Tax Withheld for Each Installment Period",
    )
    if amount is not None:
        return value(amount, evidence=ev)
    tp_wh = fact(context, "taxpayer_virginia_withholding", type="money", label="Your Virginia income tax withheld")
    sp_wh = fact(context, "virginia_tax_withheld.spouse", type="money", label="Spouse's Virginia income tax withheld")
    if tp_wh is not None or sp_wh is not None:
        tot_wh = (tp_wh if tp_wh is not None else dollars(0)) + (sp_wh if sp_wh is not None else dollars(0))
        if tot_wh > dollars(0):
            return value(round_cents(tot_wh * 0.25), evidence=ev)
    return no_value(evidence=ev)


@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_22",
    type="money",
    mode="calculated",
)
def income_tax_withheld_col_d(context):
    ev = [embedded("8. Enter the Income Tax Withheld for Each Installment Period")]
    amount = fact(
        context,
        "income_tax_withheld.col_d",
        type="money",
        label="Enter the Income Tax Withheld for Each Installment Period",
    )
    if amount is not None:
        return value(amount, evidence=ev)
    tp_wh = fact(context, "taxpayer_virginia_withholding", type="money", label="Your Virginia income tax withheld")
    sp_wh = fact(context, "virginia_tax_withheld.spouse", type="money", label="Spouse's Virginia income tax withheld")
    if tp_wh is not None or sp_wh is not None:
        tot_wh = (tp_wh if tp_wh is not None else dollars(0)) + (sp_wh if sp_wh is not None else dollars(0))
        if tot_wh > dollars(0):
            return value(round_cents(tot_wh * 0.25), evidence=ev)
    return no_value(evidence=ev)

@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_23",
    type="money",
    mode="user_entry",
)
def prior_year_overpayment_credit_col_a(context):
    amount = fact(
        context,
        "prior_year_overpayment_credit.col_a",
        type="money",
        label="Enter the Overpayment Credit From Your 2024 Income Tax Return",
    )
    return value(
        amount,
        evidence=[
            embedded(
                "9. Enter the Overpayment Credit From Your 2024 Income Tax Return"
            )
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_24",
    type="money",
    mode="user_entry",
)
def prior_year_overpayment_credit_col_b(context):
    amount = fact(
        context,
        "prior_year_overpayment_credit.col_b",
        type="money",
        label="Enter the Overpayment Credit From Your 2024 Income Tax Return",
    )
    return value(
        amount,
        evidence=[
            embedded(
                "9. Enter the Overpayment Credit From Your 2024 Income Tax Return"
            )
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_25",
    type="money",
    mode="user_entry",
)
def prior_year_overpayment_credit_col_c(context):
    amount = fact(
        context,
        "prior_year_overpayment_credit.col_c",
        type="money",
        label="Enter the Overpayment Credit From Your 2024 Income Tax Return",
    )
    return value(
        amount,
        evidence=[
            embedded(
                "9. Enter the Overpayment Credit From Your 2024 Income Tax Return"
            )
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_26",
    type="money",
    mode="user_entry",
)
def prior_year_overpayment_credit_col_d(context):
    amount = fact(
        context,
        "prior_year_overpayment_credit.col_d",
        type="money",
        label="Enter the Overpayment Credit From Your 2024 Income Tax Return",
    )
    return value(
        amount,
        evidence=[
            embedded(
                "9. Enter the Overpayment Credit From Your 2024 Income Tax Return"
            )
        ],
    )

@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_27",
    type="money",
    mode="user_entry",
)
def timely_installment_payment_col_a(context):
    amount = fact(
        context,
        "timely_installment_payment.col_a",
        type="money",
        label="Enter the Amount of Any Timely Payment Made for Each Installment Period in the Appropriate Column (Do not enter any late payments.)",
    )
    return value(
        amount,
        evidence=[
            embedded("(Do not enter any late payments.)"),
            instruction(
                "va.source_documents.2025_form_760c_instructions.section_0007",
                "Lines 8 through 10 - Use these lines to report timely payments and credits\n\nfor each installment period.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_28",
    type="money",
    mode="user_entry",
)
def timely_installment_payment_col_b(context):
    amount = fact(
        context,
        "timely_installment_payment.col_b",
        type="money",
        label="Enter the Amount of Any Timely Payment Made for Each Installment Period in the Appropriate Column (Do not enter any late payments.)",
    )
    return value(
        amount,
        evidence=[
            embedded("(Do not enter any late payments.)"),
            instruction(
                "va.source_documents.2025_form_760c_instructions.section_0007",
                "Lines 8 through 10 - Use these lines to report timely payments and credits\n\nfor each installment period.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_29",
    type="money",
    mode="user_entry",
)
def timely_installment_payment_col_c(context):
    amount = fact(
        context,
        "timely_installment_payment.col_c",
        type="money",
        label="Enter the Amount of Any Timely Payment Made for Each Installment Period in the Appropriate Column (Do not enter any late payments.)",
    )
    return value(
        amount,
        evidence=[
            embedded("(Do not enter any late payments.)"),
            instruction(
                "va.source_documents.2025_form_760c_instructions.section_0007",
                "Lines 8 through 10 - Use these lines to report timely payments and credits\n\nfor each installment period.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_30",
    type="money",
    mode="user_entry",
)
def timely_installment_payment_col_d(context):
    amount = fact(
        context,
        "timely_installment_payment.col_d",
        type="money",
        label="Enter the Amount of Any Timely Payment Made for Each Installment Period in the Appropriate Column (Do not enter any late payments.)",
    )
    return value(
        amount,
        evidence=[
            embedded("(Do not enter any late payments.)"),
            instruction(
                "va.source_documents.2025_form_760c_instructions.section_0007",
                "Lines 8 through 10 - Use these lines to report timely payments and credits\n\nfor each installment period.",
            ),
        ],
    )

@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_31",
    type="money",
    mode="calculated",
    provides="underpayment_or_overpayment_period_1",
)
def underpayment_or_overpayment_period_1(context):
    line_5 = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_14",
        type="whole_number",
    )
    line_7 = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_15",
        type="money",
    )
    line_8 = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_19",
        type="money",
        blank="zero",
    )
    line_9 = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_23",
        type="money",
        blank="zero",
    )
    line_10 = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_27",
        type="money",
        blank="zero",
    )
    form_text = embedded(
        "11. Underpayment or [Overpayment]\n(Subtract Lines 8, 9, and 10 From Line 7. See instructions for\noverpayment.)"
    )
    inst_text = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "Line 11 - If you overpaid your tax liability in any column, indicate this by\n\nplacing the amount in brackets, for example, [$500.00].",
    )
    periods_text = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "4 payments were required",
    )
    payments = line_8 + line_9 + line_10
    if line_7 is None:
        if line_5 is not None and line_5 < 4 and payments > dollars(0):
            return value(
                dollars(0) - payments,
                evidence=[form_text, inst_text, periods_text],
            )
        return no_value(evidence=[form_text, inst_text, periods_text])
    return value(line_7 - payments, evidence=[form_text, inst_text, periods_text])


@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_32",
    type="money",
    mode="calculated",
    provides="underpayment_or_overpayment_period_2",
)
def underpayment_or_overpayment_period_2(context):
    line_5 = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_14",
        type="whole_number",
    )
    line_7 = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_16",
        type="money",
    )
    line_8 = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_20",
        type="money",
        blank="zero",
    )
    line_9 = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_24",
        type="money",
        blank="zero",
    )
    line_10 = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_28",
        type="money",
        blank="zero",
    )
    form_text = embedded(
        "11. Underpayment or [Overpayment]\n(Subtract Lines 8, 9, and 10 From Line 7. See instructions for\noverpayment.)"
    )
    inst_text = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "Line 11 - If you overpaid your tax liability in any column, indicate this by\n\nplacing the amount in brackets, for example, [$500.00].",
    )
    periods_text = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "3 payments were required",
    )
    payments = line_8 + line_9 + line_10
    if line_7 is None:
        if line_5 is not None and line_5 < 3 and payments > dollars(0):
            return value(
                dollars(0) - payments,
                evidence=[form_text, inst_text, periods_text],
            )
        return no_value(evidence=[form_text, inst_text, periods_text])
    return value(line_7 - payments, evidence=[form_text, inst_text, periods_text])


@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_33",
    type="money",
    mode="calculated",
    provides="underpayment_or_overpayment_period_3",
)
def underpayment_or_overpayment_period_3(context):
    line_5 = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_14",
        type="whole_number",
    )
    line_7 = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_17",
        type="money",
    )
    line_8 = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_21",
        type="money",
        blank="zero",
    )
    line_9 = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_25",
        type="money",
        blank="zero",
    )
    line_10 = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_29",
        type="money",
        blank="zero",
    )
    form_text = embedded(
        "11. Underpayment or [Overpayment]\n(Subtract Lines 8, 9, and 10 From Line 7. See instructions for\noverpayment.)"
    )
    inst_text = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "Line 11 - If you overpaid your tax liability in any column, indicate this by\n\nplacing the amount in brackets, for example, [$500.00].",
    )
    periods_text = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "2 payments were required",
    )
    payments = line_8 + line_9 + line_10
    if line_7 is None:
        if line_5 is not None and line_5 < 2 and payments > dollars(0):
            return value(
                dollars(0) - payments,
                evidence=[form_text, inst_text, periods_text],
            )
        return no_value(evidence=[form_text, inst_text, periods_text])
    return value(line_7 - payments, evidence=[form_text, inst_text, periods_text])


@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_34",
    type="money",
    mode="calculated",
    provides="underpayment_or_overpayment_period_4",
)
def underpayment_or_overpayment_period_4(context):
    line_7 = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_18",
        type="money",
    )
    line_8 = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_22",
        type="money",
        blank="zero",
    )
    line_9 = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_26",
        type="money",
        blank="zero",
    )
    line_10 = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_30",
        type="money",
        blank="zero",
    )
    form_text = embedded(
        "11. Underpayment or [Overpayment]\n(Subtract Lines 8, 9, and 10 From Line 7. See instructions for\noverpayment.)"
    )
    inst_text = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "Line 11 - If you overpaid your tax liability in any column, indicate this by\n\nplacing the amount in brackets, for example, [$500.00].",
    )
    if line_7 is None:
        return no_value(evidence=[form_text, inst_text])
    return value(line_7 - (line_8 + line_9 + line_10), evidence=[form_text, inst_text])

@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_35",
    type="money",
    mode="calculated",
    provides="other_payments_period_1",
)
def other_payments_line_12_col_a(context):
    first_amount = field(context, "va.source_documents.2025_form_760c.page_1.field_42", type="money")
    row_a = field(context, "va.source_documents.2025_form_760c.page_1.field_43", type="money", blank="zero")
    row_b = field(context, "va.source_documents.2025_form_760c.page_1.field_51", type="money", blank="zero")
    row_c = field(context, "va.source_documents.2025_form_760c.page_1.field_59", type="money", blank="zero")
    row_d = field(context, "va.source_documents.2025_form_760c.page_1.field_67", type="money", blank="zero")
    form_text = embedded("12. Other Payments")
    limit_text = embedded("enter more than the underpayment in any column.)")
    inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "Repeat this step for Lines 12b, 12c, and 12d.",
    )
    if first_amount is None:
        return no_value(evidence=[form_text, inst])
    return value(row_a + row_b + row_c + row_d, evidence=[form_text, limit_text, inst])


@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_36",
    type="money",
    mode="calculated",
    provides="other_payments_period_2",
)
def other_payments_line_12_col_b(context):
    first_amount = field(context, "va.source_documents.2025_form_760c.page_1.field_42", type="money")
    row_a = field(context, "va.source_documents.2025_form_760c.page_1.field_44", type="money", blank="zero")
    row_b = field(context, "va.source_documents.2025_form_760c.page_1.field_52", type="money", blank="zero")
    row_c = field(context, "va.source_documents.2025_form_760c.page_1.field_60", type="money", blank="zero")
    row_d = field(context, "va.source_documents.2025_form_760c.page_1.field_68", type="money", blank="zero")
    form_text = embedded("12. Other Payments")
    limit_text = embedded("enter more than the underpayment in any column.)")
    inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "Repeat this step for Lines 12b, 12c, and 12d.",
    )
    if first_amount is None:
        return no_value(evidence=[form_text, inst])
    return value(row_a + row_b + row_c + row_d, evidence=[form_text, limit_text, inst])


@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_37",
    type="money",
    mode="calculated",
    provides="other_payments_period_3",
)
def other_payments_line_12_col_c(context):
    first_amount = field(context, "va.source_documents.2025_form_760c.page_1.field_42", type="money")
    row_a = field(context, "va.source_documents.2025_form_760c.page_1.field_45", type="money", blank="zero")
    row_b = field(context, "va.source_documents.2025_form_760c.page_1.field_53", type="money", blank="zero")
    row_c = field(context, "va.source_documents.2025_form_760c.page_1.field_61", type="money", blank="zero")
    row_d = field(context, "va.source_documents.2025_form_760c.page_1.field_69", type="money", blank="zero")
    form_text = embedded("12. Other Payments")
    limit_text = embedded("enter more than the underpayment in any column.)")
    inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "Repeat this step for Lines 12b, 12c, and 12d.",
    )
    if first_amount is None:
        return no_value(evidence=[form_text, inst])
    return value(row_a + row_b + row_c + row_d, evidence=[form_text, limit_text, inst])


@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_38",
    type="money",
    mode="calculated",
    provides="other_payments_period_4",
)
def other_payments_line_12_col_d(context):
    first_amount = field(context, "va.source_documents.2025_form_760c.page_1.field_42", type="money")
    row_a = field(context, "va.source_documents.2025_form_760c.page_1.field_46", type="money", blank="zero")
    row_b = field(context, "va.source_documents.2025_form_760c.page_1.field_54", type="money", blank="zero")
    row_c = field(context, "va.source_documents.2025_form_760c.page_1.field_62", type="money", blank="zero")
    row_d = field(context, "va.source_documents.2025_form_760c.page_1.field_70", type="money", blank="zero")
    form_text = embedded("12. Other Payments")
    limit_text = embedded("enter more than the underpayment in any column.)")
    inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "Repeat this step for Lines 12b, 12c, and 12d.",
    )
    if first_amount is None:
        return no_value(evidence=[form_text, inst])
    return value(row_a + row_b + row_c + row_d, evidence=[form_text, limit_text, inst])


@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_39",
    type="text",
    mode="calculated",
    provides="first_other_payment_date.month",
)
def first_other_payment_month(context):
    d1 = field(context, "va.source_documents.2025_form_760c.page_1.field_79", type="date")
    d2 = field(context, "va.source_documents.2025_form_760c.page_1.field_80", type="date")
    d3 = field(context, "va.source_documents.2025_form_760c.page_1.field_81", type="date")
    d4 = field(context, "va.source_documents.2025_form_760c.page_1.field_82", type="date")
    a1 = field(context, "va.source_documents.2025_form_760c.page_1.field_83", type="money")
    a2 = field(context, "va.source_documents.2025_form_760c.page_1.field_84", type="money")
    a3 = field(context, "va.source_documents.2025_form_760c.page_1.field_85", type="money")
    a4 = field(context, "va.source_documents.2025_form_760c.page_1.field_86", type="money")
    form_text = embedded("a. First Payment")
    line_text = embedded("12. Other Payments")
    inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "On Line 12a, enter the earliest late payment",
    )
    v1 = d1 is not None and a1 is not None
    v2 = d2 is not None and a2 is not None
    v3 = d3 is not None and a3 is not None
    v4 = d4 is not None and a4 is not None
    r1 = ((1 if v2 and d2 < d1 else 0) + (1 if v3 and d3 < d1 else 0) + (1 if v4 and d4 < d1 else 0)) if v1 else 1
    r2 = ((1 if v1 and d1 <= d2 else 0) + (1 if v3 and d3 < d2 else 0) + (1 if v4 and d4 < d2 else 0)) if v2 else 1
    r3 = ((1 if v1 and d1 <= d3 else 0) + (1 if v2 and d2 <= d3 else 0) + (1 if v4 and d4 < d3 else 0)) if v3 else 1
    r4 = ((1 if v1 and d1 <= d4 else 0) + (1 if v2 and d2 <= d4 else 0) + (1 if v3 and d3 <= d4 else 0)) if v4 else 1
    selected = None
    if v1 and r1 == 0:
        selected = d1
    elif v2 and r2 == 0:
        selected = d2
    elif v3 and r3 == 0:
        selected = d3
    elif v4 and r4 == 0:
        selected = d4
    if selected is None:
        return no_value(evidence=[form_text, inst])
    if selected >= date("2027-01-01"):
        return no_value(evidence=[form_text, inst])
    total = 0
    for start in (
        "2025-01-01", "2025-02-01", "2025-03-01", "2025-04-01", "2025-05-01", "2025-06-01",
        "2025-07-01", "2025-08-01", "2025-09-01", "2025-10-01", "2025-11-01", "2025-12-01",
        "2026-01-01", "2026-02-01", "2026-03-01", "2026-04-01", "2026-05-01", "2026-06-01",
        "2026-07-01", "2026-08-01", "2026-09-01", "2026-10-01", "2026-11-01", "2026-12-01",
    ):
        if date(start) <= selected:
            total = total + 1
    if total == 0:
        return no_value(evidence=[form_text, inst])
    month_number = total - 12 if total > 12 else total
    return value(
        text(digit(month_number, 1, 2) + digit(month_number, 2, 2)),
        evidence=[form_text, line_text, inst],
    )


@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_40",
    type="text",
    mode="calculated",
    provides="first_other_payment_date.day",
)
def first_other_payment_day(context):
    d1 = field(context, "va.source_documents.2025_form_760c.page_1.field_79", type="date")
    d2 = field(context, "va.source_documents.2025_form_760c.page_1.field_80", type="date")
    d3 = field(context, "va.source_documents.2025_form_760c.page_1.field_81", type="date")
    d4 = field(context, "va.source_documents.2025_form_760c.page_1.field_82", type="date")
    a1 = field(context, "va.source_documents.2025_form_760c.page_1.field_83", type="money")
    a2 = field(context, "va.source_documents.2025_form_760c.page_1.field_84", type="money")
    a3 = field(context, "va.source_documents.2025_form_760c.page_1.field_85", type="money")
    a4 = field(context, "va.source_documents.2025_form_760c.page_1.field_86", type="money")
    form_text = embedded("a. First Payment")
    inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "On Line 12a, enter the earliest late payment",
    )
    v1 = d1 is not None and a1 is not None
    v2 = d2 is not None and a2 is not None
    v3 = d3 is not None and a3 is not None
    v4 = d4 is not None and a4 is not None
    r1 = ((1 if v2 and d2 < d1 else 0) + (1 if v3 and d3 < d1 else 0) + (1 if v4 and d4 < d1 else 0)) if v1 else 1
    r2 = ((1 if v1 and d1 <= d2 else 0) + (1 if v3 and d3 < d2 else 0) + (1 if v4 and d4 < d2 else 0)) if v2 else 1
    r3 = ((1 if v1 and d1 <= d3 else 0) + (1 if v2 and d2 <= d3 else 0) + (1 if v4 and d4 < d3 else 0)) if v3 else 1
    r4 = ((1 if v1 and d1 <= d4 else 0) + (1 if v2 and d2 <= d4 else 0) + (1 if v3 and d3 <= d4 else 0)) if v4 else 1
    selected = None
    if v1 and r1 == 0:
        selected = d1
    elif v2 and r2 == 0:
        selected = d2
    elif v3 and r3 == 0:
        selected = d3
    elif v4 and r4 == 0:
        selected = d4
    if selected is None:
        return no_value(evidence=[form_text, inst])
    if selected >= date("2027-01-01"):
        return no_value(evidence=[form_text, inst])
    year_str = None
    month_str = None
    for y in ("2025", "2026"):
        for m in ("01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11", "12"):
            if date(y + "-" + m + "-01") <= selected:
                year_str = y
                month_str = m
    if month_str is None:
        return no_value(evidence=[form_text, inst])
    day_str = None
    found = False
    for dd in (
        "01", "02", "03", "04", "05", "06", "07", "08", "09", "10",
        "11", "12", "13", "14", "15", "16", "17", "18", "19", "20",
        "21", "22", "23", "24", "25", "26", "27", "28", "29", "30", "31",
    ):
        if not found:
            if date(year_str + "-" + month_str + "-" + dd) == selected:
                day_str = dd
                found = True
    if day_str is None:
        return no_value(evidence=[form_text, inst])
    return value(text(day_str), evidence=[form_text, inst])


@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_41",
    type="text",
    mode="calculated",
    provides="first_other_payment_date.year",
)
def first_other_payment_year(context):
    d1 = field(context, "va.source_documents.2025_form_760c.page_1.field_79", type="date")
    d2 = field(context, "va.source_documents.2025_form_760c.page_1.field_80", type="date")
    d3 = field(context, "va.source_documents.2025_form_760c.page_1.field_81", type="date")
    d4 = field(context, "va.source_documents.2025_form_760c.page_1.field_82", type="date")
    a1 = field(context, "va.source_documents.2025_form_760c.page_1.field_83", type="money")
    a2 = field(context, "va.source_documents.2025_form_760c.page_1.field_84", type="money")
    a3 = field(context, "va.source_documents.2025_form_760c.page_1.field_85", type="money")
    a4 = field(context, "va.source_documents.2025_form_760c.page_1.field_86", type="money")
    form_text = embedded("a. First Payment")
    year_a = embedded("May 1, 2025")
    year_d = embedded("Jan. 15, 2026")
    inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "On Line 12a, enter the earliest late payment",
    )
    v1 = d1 is not None and a1 is not None
    v2 = d2 is not None and a2 is not None
    v3 = d3 is not None and a3 is not None
    v4 = d4 is not None and a4 is not None
    r1 = ((1 if v2 and d2 < d1 else 0) + (1 if v3 and d3 < d1 else 0) + (1 if v4 and d4 < d1 else 0)) if v1 else 1
    r2 = ((1 if v1 and d1 <= d2 else 0) + (1 if v3 and d3 < d2 else 0) + (1 if v4 and d4 < d2 else 0)) if v2 else 1
    r3 = ((1 if v1 and d1 <= d3 else 0) + (1 if v2 and d2 <= d3 else 0) + (1 if v4 and d4 < d3 else 0)) if v3 else 1
    r4 = ((1 if v1 and d1 <= d4 else 0) + (1 if v2 and d2 <= d4 else 0) + (1 if v3 and d3 <= d4 else 0)) if v4 else 1
    selected = None
    if v1 and r1 == 0:
        selected = d1
    elif v2 and r2 == 0:
        selected = d2
    elif v3 and r3 == 0:
        selected = d3
    elif v4 and r4 == 0:
        selected = d4
    if selected is None:
        return no_value(evidence=[form_text, inst])
    if selected < date("2025-01-01") or selected >= date("2027-01-01"):
        return no_value(evidence=[form_text, inst])
    if selected >= date("2026-01-01"):
        return value(text("2026"), evidence=[form_text, year_d, inst])
    return value(text("2025"), evidence=[form_text, year_a, inst])


@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_42",
    type="money",
    mode="calculated",
    provides="first_other_payment_amount",
)
def first_other_payment_amount(context):
    d1 = field(context, "va.source_documents.2025_form_760c.page_1.field_79", type="date")
    d2 = field(context, "va.source_documents.2025_form_760c.page_1.field_80", type="date")
    d3 = field(context, "va.source_documents.2025_form_760c.page_1.field_81", type="date")
    d4 = field(context, "va.source_documents.2025_form_760c.page_1.field_82", type="date")
    a1 = field(context, "va.source_documents.2025_form_760c.page_1.field_83", type="money")
    a2 = field(context, "va.source_documents.2025_form_760c.page_1.field_84", type="money")
    a3 = field(context, "va.source_documents.2025_form_760c.page_1.field_85", type="money")
    a4 = field(context, "va.source_documents.2025_form_760c.page_1.field_86", type="money")
    form_text = embedded("a. First Payment")
    inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "On Line 12a, enter the earliest late payment",
    )
    v1 = d1 is not None and a1 is not None
    v2 = d2 is not None and a2 is not None
    v3 = d3 is not None and a3 is not None
    v4 = d4 is not None and a4 is not None
    r1 = ((1 if v2 and d2 < d1 else 0) + (1 if v3 and d3 < d1 else 0) + (1 if v4 and d4 < d1 else 0)) if v1 else 1
    r2 = ((1 if v1 and d1 <= d2 else 0) + (1 if v3 and d3 < d2 else 0) + (1 if v4 and d4 < d2 else 0)) if v2 else 1
    r3 = ((1 if v1 and d1 <= d3 else 0) + (1 if v2 and d2 <= d3 else 0) + (1 if v4 and d4 < d3 else 0)) if v3 else 1
    r4 = ((1 if v1 and d1 <= d4 else 0) + (1 if v2 and d2 <= d4 else 0) + (1 if v3 and d3 <= d4 else 0)) if v4 else 1
    if v1 and r1 == 0:
        return value(a1, evidence=[form_text, inst])
    if v2 and r2 == 0:
        return value(a2, evidence=[form_text, inst])
    if v3 and r3 == 0:
        return value(a3, evidence=[form_text, inst])
    if v4 and r4 == 0:
        return value(a4, evidence=[form_text, inst])
    return no_value(evidence=[form_text, inst])


@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_43",
    type="money",
    mode="calculated",
    provides="first_other_payment_applied_period_1",
)
def first_other_payment_applied_col_a(context):
    amount = field(context, "va.source_documents.2025_form_760c.page_1.field_42", type="money")
    under_a = field(context, "va.source_documents.2025_form_760c.page_1.field_31", type="money", blank="zero")
    form_text = embedded("a. First Payment")
    inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "Then, enter\nthe amount needed in each column to satisfy the underpayment in each\nperiod.",
    )
    if amount is None:
        return no_value(evidence=[form_text, inst])
    applied = min(amount, max(under_a, dollars(0)))
    return value(applied, evidence=[form_text, inst])


@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_44",
    type="money",
    mode="calculated",
    provides="first_other_payment_applied_period_2",
)
def first_other_payment_applied_col_b(context):
    amount = field(context, "va.source_documents.2025_form_760c.page_1.field_42", type="money")
    applied_a = field(context, "va.source_documents.2025_form_760c.page_1.field_43", type="money", blank="zero")
    under_b = field(context, "va.source_documents.2025_form_760c.page_1.field_32", type="money", blank="zero")
    form_text = embedded("a. First Payment")
    inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "any excess should be carried over and applied in Column B, then\nColumn C, then to Column D.",
    )
    if amount is None:
        return no_value(evidence=[form_text, inst])
    remaining = max(amount - applied_a, dollars(0))
    applied = min(remaining, max(under_b, dollars(0)))
    return value(applied, evidence=[form_text, inst])


@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_45",
    type="money",
    mode="calculated",
    provides="first_other_payment_applied_period_3",
)
def first_other_payment_applied_col_c(context):
    amount = field(context, "va.source_documents.2025_form_760c.page_1.field_42", type="money")
    applied_a = field(context, "va.source_documents.2025_form_760c.page_1.field_43", type="money", blank="zero")
    applied_b = field(context, "va.source_documents.2025_form_760c.page_1.field_44", type="money", blank="zero")
    under_c = field(context, "va.source_documents.2025_form_760c.page_1.field_33", type="money", blank="zero")
    form_text = embedded("a. First Payment")
    inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "any excess should be carried over and applied in Column B, then\nColumn C, then to Column D.",
    )
    if amount is None:
        return no_value(evidence=[form_text, inst])
    remaining = max(amount - applied_a - applied_b, dollars(0))
    applied = min(remaining, max(under_c, dollars(0)))
    return value(applied, evidence=[form_text, inst])


@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_46",
    type="money",
    mode="calculated",
    provides="first_other_payment_applied_period_4",
)
def first_other_payment_applied_col_d(context):
    amount = field(context, "va.source_documents.2025_form_760c.page_1.field_42", type="money")
    applied_a = field(context, "va.source_documents.2025_form_760c.page_1.field_43", type="money", blank="zero")
    applied_b = field(context, "va.source_documents.2025_form_760c.page_1.field_44", type="money", blank="zero")
    applied_c = field(context, "va.source_documents.2025_form_760c.page_1.field_45", type="money", blank="zero")
    under_d = field(context, "va.source_documents.2025_form_760c.page_1.field_34", type="money", blank="zero")
    form_text = embedded("a. First Payment")
    inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "any excess should be carried over and applied in Column B, then\nColumn C, then to Column D.",
    )
    if amount is None:
        return no_value(evidence=[form_text, inst])
    remaining = max(amount - applied_a - applied_b - applied_c, dollars(0))
    applied = min(remaining, max(under_d, dollars(0)))
    return value(applied, evidence=[form_text, inst])

@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_47",
    type="text",
    mode="calculated",
    provides="second_other_payment_date.month",
)
def second_other_payment_month(context):
    d1 = field(context, "va.source_documents.2025_form_760c.page_1.field_79", type="date")
    d2 = field(context, "va.source_documents.2025_form_760c.page_1.field_80", type="date")
    d3 = field(context, "va.source_documents.2025_form_760c.page_1.field_81", type="date")
    d4 = field(context, "va.source_documents.2025_form_760c.page_1.field_82", type="date")
    a1 = field(context, "va.source_documents.2025_form_760c.page_1.field_83", type="money")
    a2 = field(context, "va.source_documents.2025_form_760c.page_1.field_84", type="money")
    a3 = field(context, "va.source_documents.2025_form_760c.page_1.field_85", type="money")
    a4 = field(context, "va.source_documents.2025_form_760c.page_1.field_86", type="money")
    form_text = embedded("b. Second Payment")
    inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "Repeat this step for Lines 12b, 12c, and 12d.",
    )
    v1 = d1 is not None and a1 is not None
    v2 = d2 is not None and a2 is not None
    v3 = d3 is not None and a3 is not None
    v4 = d4 is not None and a4 is not None
    r1 = ((1 if v2 and d2 < d1 else 0) + (1 if v3 and d3 < d1 else 0) + (1 if v4 and d4 < d1 else 0)) if v1 else 0
    r2 = ((1 if v1 and d1 <= d2 else 0) + (1 if v3 and d3 < d2 else 0) + (1 if v4 and d4 < d2 else 0)) if v2 else 0
    r3 = ((1 if v1 and d1 <= d3 else 0) + (1 if v2 and d2 <= d3 else 0) + (1 if v4 and d4 < d3 else 0)) if v3 else 0
    r4 = ((1 if v1 and d1 <= d4 else 0) + (1 if v2 and d2 <= d4 else 0) + (1 if v3 and d3 <= d4 else 0)) if v4 else 0
    selected = None
    if v1 and r1 == 1:
        selected = d1
    elif v2 and r2 == 1:
        selected = d2
    elif v3 and r3 == 1:
        selected = d3
    elif v4 and r4 == 1:
        selected = d4
    if selected is None:
        return no_value(evidence=[form_text, inst])
    if selected >= date("2027-01-01"):
        return no_value(evidence=[form_text, inst])
    month_str = None
    for y in ("2025", "2026"):
        for m in ("01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11", "12"):
            if date(y + "-" + m + "-01") <= selected:
                month_str = m
    if month_str is None:
        return no_value(evidence=[form_text, inst])
    return value(text(month_str), evidence=[form_text, inst])


@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_48",
    type="text",
    mode="calculated",
    provides="second_other_payment_date.day",
)
def second_other_payment_day(context):
    d1 = field(context, "va.source_documents.2025_form_760c.page_1.field_79", type="date")
    d2 = field(context, "va.source_documents.2025_form_760c.page_1.field_80", type="date")
    d3 = field(context, "va.source_documents.2025_form_760c.page_1.field_81", type="date")
    d4 = field(context, "va.source_documents.2025_form_760c.page_1.field_82", type="date")
    a1 = field(context, "va.source_documents.2025_form_760c.page_1.field_83", type="money")
    a2 = field(context, "va.source_documents.2025_form_760c.page_1.field_84", type="money")
    a3 = field(context, "va.source_documents.2025_form_760c.page_1.field_85", type="money")
    a4 = field(context, "va.source_documents.2025_form_760c.page_1.field_86", type="money")
    form_text = embedded("b. Second Payment")
    inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "Repeat this step for Lines 12b, 12c, and 12d.",
    )
    v1 = d1 is not None and a1 is not None
    v2 = d2 is not None and a2 is not None
    v3 = d3 is not None and a3 is not None
    v4 = d4 is not None and a4 is not None
    r1 = ((1 if v2 and d2 < d1 else 0) + (1 if v3 and d3 < d1 else 0) + (1 if v4 and d4 < d1 else 0)) if v1 else 0
    r2 = ((1 if v1 and d1 <= d2 else 0) + (1 if v3 and d3 < d2 else 0) + (1 if v4 and d4 < d2 else 0)) if v2 else 0
    r3 = ((1 if v1 and d1 <= d3 else 0) + (1 if v2 and d2 <= d3 else 0) + (1 if v4 and d4 < d3 else 0)) if v3 else 0
    r4 = ((1 if v1 and d1 <= d4 else 0) + (1 if v2 and d2 <= d4 else 0) + (1 if v3 and d3 <= d4 else 0)) if v4 else 0
    selected = None
    if v1 and r1 == 1:
        selected = d1
    elif v2 and r2 == 1:
        selected = d2
    elif v3 and r3 == 1:
        selected = d3
    elif v4 and r4 == 1:
        selected = d4
    if selected is None:
        return no_value(evidence=[form_text, inst])
    if selected >= date("2027-01-01"):
        return no_value(evidence=[form_text, inst])
    year_str = None
    month_str = None
    for y in ("2025", "2026"):
        for m in ("01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11", "12"):
            if date(y + "-" + m + "-01") <= selected:
                year_str = y
                month_str = m
    if month_str is None:
        return no_value(evidence=[form_text, inst])
    day_str = None
    found = False
    for dd in (
        "01", "02", "03", "04", "05", "06", "07", "08", "09", "10",
        "11", "12", "13", "14", "15", "16", "17", "18", "19", "20",
        "21", "22", "23", "24", "25", "26", "27", "28", "29", "30", "31",
    ):
        if not found:
            if date(year_str + "-" + month_str + "-" + dd) == selected:
                day_str = dd
                found = True
    if day_str is None:
        return no_value(evidence=[form_text, inst])
    return value(text(day_str), evidence=[form_text, inst])


@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_49",
    type="text",
    mode="calculated",
    provides="second_other_payment_date.year",
)
def second_other_payment_year(context):
    d1 = field(context, "va.source_documents.2025_form_760c.page_1.field_79", type="date")
    d2 = field(context, "va.source_documents.2025_form_760c.page_1.field_80", type="date")
    d3 = field(context, "va.source_documents.2025_form_760c.page_1.field_81", type="date")
    d4 = field(context, "va.source_documents.2025_form_760c.page_1.field_82", type="date")
    a1 = field(context, "va.source_documents.2025_form_760c.page_1.field_83", type="money")
    a2 = field(context, "va.source_documents.2025_form_760c.page_1.field_84", type="money")
    a3 = field(context, "va.source_documents.2025_form_760c.page_1.field_85", type="money")
    a4 = field(context, "va.source_documents.2025_form_760c.page_1.field_86", type="money")
    form_text = embedded("b. Second Payment")
    inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "Repeat this step for Lines 12b, 12c, and 12d.",
    )
    v1 = d1 is not None and a1 is not None
    v2 = d2 is not None and a2 is not None
    v3 = d3 is not None and a3 is not None
    v4 = d4 is not None and a4 is not None
    r1 = ((1 if v2 and d2 < d1 else 0) + (1 if v3 and d3 < d1 else 0) + (1 if v4 and d4 < d1 else 0)) if v1 else 0
    r2 = ((1 if v1 and d1 <= d2 else 0) + (1 if v3 and d3 < d2 else 0) + (1 if v4 and d4 < d2 else 0)) if v2 else 0
    r3 = ((1 if v1 and d1 <= d3 else 0) + (1 if v2 and d2 <= d3 else 0) + (1 if v4 and d4 < d3 else 0)) if v3 else 0
    r4 = ((1 if v1 and d1 <= d4 else 0) + (1 if v2 and d2 <= d4 else 0) + (1 if v3 and d3 <= d4 else 0)) if v4 else 0
    selected = None
    if v1 and r1 == 1:
        selected = d1
    elif v2 and r2 == 1:
        selected = d2
    elif v3 and r3 == 1:
        selected = d3
    elif v4 and r4 == 1:
        selected = d4
    if selected is None:
        return no_value(evidence=[form_text, inst])
    if selected >= date("2027-01-01"):
        return no_value(evidence=[form_text, inst])
    year_str = None
    for y in ("2025", "2026"):
        if date(y + "-01-01") <= selected:
            year_str = y
    if year_str is None:
        return no_value(evidence=[form_text, inst])
    return value(text(year_str), evidence=[form_text, inst])


@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_50",
    type="money",
    mode="calculated",
    provides="second_other_payment_amount",
)
def second_other_payment_amount(context):
    d1 = field(context, "va.source_documents.2025_form_760c.page_1.field_79", type="date")
    d2 = field(context, "va.source_documents.2025_form_760c.page_1.field_80", type="date")
    d3 = field(context, "va.source_documents.2025_form_760c.page_1.field_81", type="date")
    d4 = field(context, "va.source_documents.2025_form_760c.page_1.field_82", type="date")
    a1 = field(context, "va.source_documents.2025_form_760c.page_1.field_83", type="money")
    a2 = field(context, "va.source_documents.2025_form_760c.page_1.field_84", type="money")
    a3 = field(context, "va.source_documents.2025_form_760c.page_1.field_85", type="money")
    a4 = field(context, "va.source_documents.2025_form_760c.page_1.field_86", type="money")
    form_text = embedded("b. Second Payment")
    inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "Repeat this step for Lines 12b, 12c, and 12d.",
    )
    v1 = d1 is not None and a1 is not None
    v2 = d2 is not None and a2 is not None
    v3 = d3 is not None and a3 is not None
    v4 = d4 is not None and a4 is not None
    r1 = ((1 if v2 and d2 < d1 else 0) + (1 if v3 and d3 < d1 else 0) + (1 if v4 and d4 < d1 else 0)) if v1 else 0
    r2 = ((1 if v1 and d1 <= d2 else 0) + (1 if v3 and d3 < d2 else 0) + (1 if v4 and d4 < d2 else 0)) if v2 else 0
    r3 = ((1 if v1 and d1 <= d3 else 0) + (1 if v2 and d2 <= d3 else 0) + (1 if v4 and d4 < d3 else 0)) if v3 else 0
    r4 = ((1 if v1 and d1 <= d4 else 0) + (1 if v2 and d2 <= d4 else 0) + (1 if v3 and d3 <= d4 else 0)) if v4 else 0
    if v1 and r1 == 1:
        return value(a1, evidence=[form_text, inst])
    if v2 and r2 == 1:
        return value(a2, evidence=[form_text, inst])
    if v3 and r3 == 1:
        return value(a3, evidence=[form_text, inst])
    if v4 and r4 == 1:
        return value(a4, evidence=[form_text, inst])
    return no_value(evidence=[form_text, inst])


@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_51",
    type="money",
    mode="calculated",
    provides="second_other_payment_applied_period_1",
)
def second_other_payment_applied_col_a(context):
    amount = field(context, "va.source_documents.2025_form_760c.page_1.field_50", type="money")
    under_a = field(context, "va.source_documents.2025_form_760c.page_1.field_31", type="money", blank="zero")
    first_a = field(context, "va.source_documents.2025_form_760c.page_1.field_43", type="money", blank="zero")
    form_text = embedded("b. Second Payment")
    inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "Repeat this step for Lines 12b, 12c, and 12d. Do not enter more\nthan is needed to satisfy the underpayment.",
    )
    if amount is None:
        return no_value(evidence=[form_text, inst])
    need = max(under_a - first_a, dollars(0))
    return value(min(amount, need), evidence=[form_text, inst])


@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_52",
    type="money",
    mode="calculated",
    provides="second_other_payment_applied_period_2",
)
def second_other_payment_applied_col_b(context):
    amount = field(context, "va.source_documents.2025_form_760c.page_1.field_50", type="money")
    applied_a = field(context, "va.source_documents.2025_form_760c.page_1.field_51", type="money", blank="zero")
    under_b = field(context, "va.source_documents.2025_form_760c.page_1.field_32", type="money", blank="zero")
    first_b = field(context, "va.source_documents.2025_form_760c.page_1.field_44", type="money", blank="zero")
    form_text = embedded("b. Second Payment")
    inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "any excess should be carried over and applied in Column B, then\nColumn C, then to Column D.",
    )
    if amount is None:
        return no_value(evidence=[form_text, inst])
    remaining = max(amount - applied_a, dollars(0))
    need = max(under_b - first_b, dollars(0))
    return value(min(remaining, need), evidence=[form_text, inst])


@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_53",
    type="money",
    mode="calculated",
    provides="second_other_payment_applied_period_3",
)
def second_other_payment_applied_col_c(context):
    amount = field(context, "va.source_documents.2025_form_760c.page_1.field_50", type="money")
    applied_a = field(context, "va.source_documents.2025_form_760c.page_1.field_51", type="money", blank="zero")
    applied_b = field(context, "va.source_documents.2025_form_760c.page_1.field_52", type="money", blank="zero")
    under_c = field(context, "va.source_documents.2025_form_760c.page_1.field_33", type="money", blank="zero")
    first_c = field(context, "va.source_documents.2025_form_760c.page_1.field_45", type="money", blank="zero")
    form_text = embedded("b. Second Payment")
    inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "any excess should be carried over and applied in Column B, then\nColumn C, then to Column D.",
    )
    if amount is None:
        return no_value(evidence=[form_text, inst])
    remaining = max(amount - applied_a - applied_b, dollars(0))
    need = max(under_c - first_c, dollars(0))
    return value(min(remaining, need), evidence=[form_text, inst])


@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_54",
    type="money",
    mode="calculated",
    provides="second_other_payment_applied_period_4",
)
def second_other_payment_applied_col_d(context):
    amount = field(context, "va.source_documents.2025_form_760c.page_1.field_50", type="money")
    applied_a = field(context, "va.source_documents.2025_form_760c.page_1.field_51", type="money", blank="zero")
    applied_b = field(context, "va.source_documents.2025_form_760c.page_1.field_52", type="money", blank="zero")
    applied_c = field(context, "va.source_documents.2025_form_760c.page_1.field_53", type="money", blank="zero")
    under_d = field(context, "va.source_documents.2025_form_760c.page_1.field_34", type="money", blank="zero")
    first_d = field(context, "va.source_documents.2025_form_760c.page_1.field_46", type="money", blank="zero")
    form_text = embedded("b. Second Payment")
    inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "any excess should be carried over and applied in Column B, then\nColumn C, then to Column D.",
    )
    if amount is None:
        return no_value(evidence=[form_text, inst])
    remaining = max(amount - applied_a - applied_b - applied_c, dollars(0))
    need = max(under_d - first_d, dollars(0))
    return value(min(remaining, need), evidence=[form_text, inst])

@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_55",
    type="text",
    mode="calculated",
    provides="third_other_payment_date.month",
)
def third_other_payment_month(context):
    d1 = field(context, "va.source_documents.2025_form_760c.page_1.field_79", type="date")
    d2 = field(context, "va.source_documents.2025_form_760c.page_1.field_80", type="date")
    d3 = field(context, "va.source_documents.2025_form_760c.page_1.field_81", type="date")
    d4 = field(context, "va.source_documents.2025_form_760c.page_1.field_82", type="date")
    a1 = field(context, "va.source_documents.2025_form_760c.page_1.field_83", type="money")
    a2 = field(context, "va.source_documents.2025_form_760c.page_1.field_84", type="money")
    a3 = field(context, "va.source_documents.2025_form_760c.page_1.field_85", type="money")
    a4 = field(context, "va.source_documents.2025_form_760c.page_1.field_86", type="money")
    form_text = embedded("c. Third Payment")
    inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "Repeat this step for Lines 12b, 12c, and 12d.",
    )
    v1 = d1 is not None and a1 is not None
    v2 = d2 is not None and a2 is not None
    v3 = d3 is not None and a3 is not None
    v4 = d4 is not None and a4 is not None
    r1 = ((1 if v2 and d2 < d1 else 0) + (1 if v3 and d3 < d1 else 0) + (1 if v4 and d4 < d1 else 0)) if v1 else 0
    r2 = ((1 if v1 and d1 <= d2 else 0) + (1 if v3 and d3 < d2 else 0) + (1 if v4 and d4 < d2 else 0)) if v2 else 0
    r3 = ((1 if v1 and d1 <= d3 else 0) + (1 if v2 and d2 <= d3 else 0) + (1 if v4 and d4 < d3 else 0)) if v3 else 0
    r4 = ((1 if v1 and d1 <= d4 else 0) + (1 if v2 and d2 <= d4 else 0) + (1 if v3 and d3 <= d4 else 0)) if v4 else 0
    selected = None
    if v1 and r1 == 2:
        selected = d1
    elif v2 and r2 == 2:
        selected = d2
    elif v3 and r3 == 2:
        selected = d3
    elif v4 and r4 == 2:
        selected = d4
    if selected is None:
        return no_value(evidence=[form_text, inst])
    if selected >= date("2027-01-01"):
        return no_value(evidence=[form_text, inst])
    month_str = None
    for y in ("2025", "2026"):
        for m in ("01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11", "12"):
            if date(y + "-" + m + "-01") <= selected:
                month_str = m
    if month_str is None:
        return no_value(evidence=[form_text, inst])
    return value(text(month_str), evidence=[form_text, inst])


@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_56",
    type="text",
    mode="calculated",
    provides="third_other_payment_date.day",
)
def third_other_payment_day(context):
    d1 = field(context, "va.source_documents.2025_form_760c.page_1.field_79", type="date")
    d2 = field(context, "va.source_documents.2025_form_760c.page_1.field_80", type="date")
    d3 = field(context, "va.source_documents.2025_form_760c.page_1.field_81", type="date")
    d4 = field(context, "va.source_documents.2025_form_760c.page_1.field_82", type="date")
    a1 = field(context, "va.source_documents.2025_form_760c.page_1.field_83", type="money")
    a2 = field(context, "va.source_documents.2025_form_760c.page_1.field_84", type="money")
    a3 = field(context, "va.source_documents.2025_form_760c.page_1.field_85", type="money")
    a4 = field(context, "va.source_documents.2025_form_760c.page_1.field_86", type="money")
    form_text = embedded("c. Third Payment")
    inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "Repeat this step for Lines 12b, 12c, and 12d.",
    )
    v1 = d1 is not None and a1 is not None
    v2 = d2 is not None and a2 is not None
    v3 = d3 is not None and a3 is not None
    v4 = d4 is not None and a4 is not None
    r1 = ((1 if v2 and d2 < d1 else 0) + (1 if v3 and d3 < d1 else 0) + (1 if v4 and d4 < d1 else 0)) if v1 else 0
    r2 = ((1 if v1 and d1 <= d2 else 0) + (1 if v3 and d3 < d2 else 0) + (1 if v4 and d4 < d2 else 0)) if v2 else 0
    r3 = ((1 if v1 and d1 <= d3 else 0) + (1 if v2 and d2 <= d3 else 0) + (1 if v4 and d4 < d3 else 0)) if v3 else 0
    r4 = ((1 if v1 and d1 <= d4 else 0) + (1 if v2 and d2 <= d4 else 0) + (1 if v3 and d3 <= d4 else 0)) if v4 else 0
    selected = None
    if v1 and r1 == 2:
        selected = d1
    elif v2 and r2 == 2:
        selected = d2
    elif v3 and r3 == 2:
        selected = d3
    elif v4 and r4 == 2:
        selected = d4
    if selected is None:
        return no_value(evidence=[form_text, inst])
    if selected >= date("2027-01-01"):
        return no_value(evidence=[form_text, inst])
    year_str = None
    month_str = None
    for y in ("2025", "2026"):
        for m in ("01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11", "12"):
            if date(y + "-" + m + "-01") <= selected:
                year_str = y
                month_str = m
    if month_str is None:
        return no_value(evidence=[form_text, inst])
    day_str = None
    found = False
    for dd in (
        "01", "02", "03", "04", "05", "06", "07", "08", "09", "10",
        "11", "12", "13", "14", "15", "16", "17", "18", "19", "20",
        "21", "22", "23", "24", "25", "26", "27", "28", "29", "30", "31",
    ):
        if not found:
            if date(year_str + "-" + month_str + "-" + dd) == selected:
                day_str = dd
                found = True
    if day_str is None:
        return no_value(evidence=[form_text, inst])
    return value(text(day_str), evidence=[form_text, inst])


@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_57",
    type="text",
    mode="calculated",
    provides="third_other_payment_date.year",
)
def third_other_payment_year(context):
    d1 = field(context, "va.source_documents.2025_form_760c.page_1.field_79", type="date")
    d2 = field(context, "va.source_documents.2025_form_760c.page_1.field_80", type="date")
    d3 = field(context, "va.source_documents.2025_form_760c.page_1.field_81", type="date")
    d4 = field(context, "va.source_documents.2025_form_760c.page_1.field_82", type="date")
    a1 = field(context, "va.source_documents.2025_form_760c.page_1.field_83", type="money")
    a2 = field(context, "va.source_documents.2025_form_760c.page_1.field_84", type="money")
    a3 = field(context, "va.source_documents.2025_form_760c.page_1.field_85", type="money")
    a4 = field(context, "va.source_documents.2025_form_760c.page_1.field_86", type="money")
    form_text = embedded("c. Third Payment")
    inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "Repeat this step for Lines 12b, 12c, and 12d.",
    )
    v1 = d1 is not None and a1 is not None
    v2 = d2 is not None and a2 is not None
    v3 = d3 is not None and a3 is not None
    v4 = d4 is not None and a4 is not None
    r1 = ((1 if v2 and d2 < d1 else 0) + (1 if v3 and d3 < d1 else 0) + (1 if v4 and d4 < d1 else 0)) if v1 else 0
    r2 = ((1 if v1 and d1 <= d2 else 0) + (1 if v3 and d3 < d2 else 0) + (1 if v4 and d4 < d2 else 0)) if v2 else 0
    r3 = ((1 if v1 and d1 <= d3 else 0) + (1 if v2 and d2 <= d3 else 0) + (1 if v4 and d4 < d3 else 0)) if v3 else 0
    r4 = ((1 if v1 and d1 <= d4 else 0) + (1 if v2 and d2 <= d4 else 0) + (1 if v3 and d3 <= d4 else 0)) if v4 else 0
    selected = None
    if v1 and r1 == 2:
        selected = d1
    elif v2 and r2 == 2:
        selected = d2
    elif v3 and r3 == 2:
        selected = d3
    elif v4 and r4 == 2:
        selected = d4
    if selected is None:
        return no_value(evidence=[form_text, inst])
    if selected >= date("2027-01-01"):
        return no_value(evidence=[form_text, inst])
    year_str = None
    for y in ("2025", "2026"):
        if date(y + "-01-01") <= selected:
            year_str = y
    if year_str is None:
        return no_value(evidence=[form_text, inst])
    return value(text(year_str), evidence=[form_text, inst])


@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_58",
    type="money",
    mode="calculated",
    provides="third_other_payment_amount",
)
def third_other_payment_amount(context):
    d1 = field(context, "va.source_documents.2025_form_760c.page_1.field_79", type="date")
    d2 = field(context, "va.source_documents.2025_form_760c.page_1.field_80", type="date")
    d3 = field(context, "va.source_documents.2025_form_760c.page_1.field_81", type="date")
    d4 = field(context, "va.source_documents.2025_form_760c.page_1.field_82", type="date")
    a1 = field(context, "va.source_documents.2025_form_760c.page_1.field_83", type="money")
    a2 = field(context, "va.source_documents.2025_form_760c.page_1.field_84", type="money")
    a3 = field(context, "va.source_documents.2025_form_760c.page_1.field_85", type="money")
    a4 = field(context, "va.source_documents.2025_form_760c.page_1.field_86", type="money")
    form_text = embedded("c. Third Payment")
    inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "Repeat this step for Lines 12b, 12c, and 12d.",
    )
    v1 = d1 is not None and a1 is not None
    v2 = d2 is not None and a2 is not None
    v3 = d3 is not None and a3 is not None
    v4 = d4 is not None and a4 is not None
    r1 = ((1 if v2 and d2 < d1 else 0) + (1 if v3 and d3 < d1 else 0) + (1 if v4 and d4 < d1 else 0)) if v1 else 0
    r2 = ((1 if v1 and d1 <= d2 else 0) + (1 if v3 and d3 < d2 else 0) + (1 if v4 and d4 < d2 else 0)) if v2 else 0
    r3 = ((1 if v1 and d1 <= d3 else 0) + (1 if v2 and d2 <= d3 else 0) + (1 if v4 and d4 < d3 else 0)) if v3 else 0
    r4 = ((1 if v1 and d1 <= d4 else 0) + (1 if v2 and d2 <= d4 else 0) + (1 if v3 and d3 <= d4 else 0)) if v4 else 0
    if v1 and r1 == 2:
        return value(a1, evidence=[form_text, inst])
    if v2 and r2 == 2:
        return value(a2, evidence=[form_text, inst])
    if v3 and r3 == 2:
        return value(a3, evidence=[form_text, inst])
    if v4 and r4 == 2:
        return value(a4, evidence=[form_text, inst])
    return no_value(evidence=[form_text, inst])


@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_59",
    type="money",
    mode="calculated",
    provides="third_other_payment_applied_period_1",
)
def third_other_payment_applied_col_a(context):
    amount = field(context, "va.source_documents.2025_form_760c.page_1.field_58", type="money")
    under_a = field(context, "va.source_documents.2025_form_760c.page_1.field_31", type="money", blank="zero")
    first_a = field(context, "va.source_documents.2025_form_760c.page_1.field_43", type="money", blank="zero")
    second_a = field(context, "va.source_documents.2025_form_760c.page_1.field_51", type="money", blank="zero")
    form_text = embedded("c. Third Payment")
    inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "Repeat this step for Lines 12b, 12c, and 12d. Do not enter more\nthan is needed to satisfy the underpayment.",
    )
    if amount is None:
        return no_value(evidence=[form_text, inst])
    need = max(under_a - first_a - second_a, dollars(0))
    return value(min(amount, need), evidence=[form_text, inst])


@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_60",
    type="money",
    mode="calculated",
    provides="third_other_payment_applied_period_2",
)
def third_other_payment_applied_col_b(context):
    amount = field(context, "va.source_documents.2025_form_760c.page_1.field_58", type="money")
    applied_a = field(context, "va.source_documents.2025_form_760c.page_1.field_59", type="money", blank="zero")
    under_b = field(context, "va.source_documents.2025_form_760c.page_1.field_32", type="money", blank="zero")
    first_b = field(context, "va.source_documents.2025_form_760c.page_1.field_44", type="money", blank="zero")
    second_b = field(context, "va.source_documents.2025_form_760c.page_1.field_52", type="money", blank="zero")
    form_text = embedded("c. Third Payment")
    inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "any excess should be carried over and applied in Column B, then\nColumn C, then to Column D.",
    )
    if amount is None:
        return no_value(evidence=[form_text, inst])
    remaining = max(amount - applied_a, dollars(0))
    need = max(under_b - first_b - second_b, dollars(0))
    return value(min(remaining, need), evidence=[form_text, inst])


@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_61",
    type="money",
    mode="calculated",
    provides="third_other_payment_applied_period_3",
)
def third_other_payment_applied_col_c(context):
    amount = field(context, "va.source_documents.2025_form_760c.page_1.field_58", type="money")
    applied_a = field(context, "va.source_documents.2025_form_760c.page_1.field_59", type="money", blank="zero")
    applied_b = field(context, "va.source_documents.2025_form_760c.page_1.field_60", type="money", blank="zero")
    under_c = field(context, "va.source_documents.2025_form_760c.page_1.field_33", type="money", blank="zero")
    first_c = field(context, "va.source_documents.2025_form_760c.page_1.field_45", type="money", blank="zero")
    second_c = field(context, "va.source_documents.2025_form_760c.page_1.field_53", type="money", blank="zero")
    form_text = embedded("c. Third Payment")
    inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "any excess should be carried over and applied in Column B, then\nColumn C, then to Column D.",
    )
    if amount is None:
        return no_value(evidence=[form_text, inst])
    remaining = max(amount - applied_a - applied_b, dollars(0))
    need = max(under_c - first_c - second_c, dollars(0))
    return value(min(remaining, need), evidence=[form_text, inst])


@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_62",
    type="money",
    mode="calculated",
    provides="third_other_payment_applied_period_4",
)
def third_other_payment_applied_col_d(context):
    amount = field(context, "va.source_documents.2025_form_760c.page_1.field_58", type="money")
    applied_a = field(context, "va.source_documents.2025_form_760c.page_1.field_59", type="money", blank="zero")
    applied_b = field(context, "va.source_documents.2025_form_760c.page_1.field_60", type="money", blank="zero")
    applied_c = field(context, "va.source_documents.2025_form_760c.page_1.field_61", type="money", blank="zero")
    under_d = field(context, "va.source_documents.2025_form_760c.page_1.field_34", type="money", blank="zero")
    first_d = field(context, "va.source_documents.2025_form_760c.page_1.field_46", type="money", blank="zero")
    second_d = field(context, "va.source_documents.2025_form_760c.page_1.field_54", type="money", blank="zero")
    form_text = embedded("c. Third Payment")
    inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "any excess should be carried over and applied in Column B, then\nColumn C, then to Column D.",
    )
    if amount is None:
        return no_value(evidence=[form_text, inst])
    remaining = max(amount - applied_a - applied_b - applied_c, dollars(0))
    need = max(under_d - first_d - second_d, dollars(0))
    return value(min(remaining, need), evidence=[form_text, inst])

@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_63",
    type="text",
    mode="calculated",
    provides="fourth_other_payment_date.month",
)
def fourth_other_payment_month(context):
    d1 = field(context, "va.source_documents.2025_form_760c.page_1.field_79", type="date")
    d2 = field(context, "va.source_documents.2025_form_760c.page_1.field_80", type="date")
    d3 = field(context, "va.source_documents.2025_form_760c.page_1.field_81", type="date")
    d4 = field(context, "va.source_documents.2025_form_760c.page_1.field_82", type="date")
    a1 = field(context, "va.source_documents.2025_form_760c.page_1.field_83", type="money")
    a2 = field(context, "va.source_documents.2025_form_760c.page_1.field_84", type="money")
    a3 = field(context, "va.source_documents.2025_form_760c.page_1.field_85", type="money")
    a4 = field(context, "va.source_documents.2025_form_760c.page_1.field_86", type="money")
    form_text = embedded("d. Fourth Payment")
    inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "Repeat this step for Lines 12b, 12c, and 12d.",
    )
    all_valid = (
        d1 is not None and a1 is not None and d2 is not None and a2 is not None
        and d3 is not None and a3 is not None and d4 is not None and a4 is not None
    )
    if not all_valid:
        return no_value(evidence=[form_text, inst])
    selected = None
    if d2 < d1 and d3 < d1 and d4 < d1:
        selected = d1
    elif d1 <= d2 and d3 < d2 and d4 < d2:
        selected = d2
    elif d1 <= d3 and d2 <= d3 and d4 < d3:
        selected = d3
    elif d1 <= d4 and d2 <= d4 and d3 <= d4:
        selected = d4
    if selected is None:
        return no_value(evidence=[form_text, inst])
    if selected >= date("2027-01-01"):
        return no_value(evidence=[form_text, inst])
    month_str = None
    for y in ("2025", "2026"):
        for m in ("01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11", "12"):
            if date(y + "-" + m + "-01") <= selected:
                month_str = m
    if month_str is None:
        return no_value(evidence=[form_text, inst])
    return value(text(month_str), evidence=[form_text, inst])


@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_64",
    type="text",
    mode="calculated",
    provides="fourth_other_payment_date.day",
)
def fourth_other_payment_day(context):
    d1 = field(context, "va.source_documents.2025_form_760c.page_1.field_79", type="date")
    d2 = field(context, "va.source_documents.2025_form_760c.page_1.field_80", type="date")
    d3 = field(context, "va.source_documents.2025_form_760c.page_1.field_81", type="date")
    d4 = field(context, "va.source_documents.2025_form_760c.page_1.field_82", type="date")
    a1 = field(context, "va.source_documents.2025_form_760c.page_1.field_83", type="money")
    a2 = field(context, "va.source_documents.2025_form_760c.page_1.field_84", type="money")
    a3 = field(context, "va.source_documents.2025_form_760c.page_1.field_85", type="money")
    a4 = field(context, "va.source_documents.2025_form_760c.page_1.field_86", type="money")
    form_text = embedded("d. Fourth Payment")
    inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "Repeat this step for Lines 12b, 12c, and 12d.",
    )
    all_valid = (
        d1 is not None and a1 is not None and d2 is not None and a2 is not None
        and d3 is not None and a3 is not None and d4 is not None and a4 is not None
    )
    if not all_valid:
        return no_value(evidence=[form_text, inst])
    selected = None
    if d2 < d1 and d3 < d1 and d4 < d1:
        selected = d1
    elif d1 <= d2 and d3 < d2 and d4 < d2:
        selected = d2
    elif d1 <= d3 and d2 <= d3 and d4 < d3:
        selected = d3
    elif d1 <= d4 and d2 <= d4 and d3 <= d4:
        selected = d4
    if selected is None:
        return no_value(evidence=[form_text, inst])
    if selected >= date("2027-01-01"):
        return no_value(evidence=[form_text, inst])
    year_str = None
    month_str = None
    for y in ("2025", "2026"):
        for m in ("01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11", "12"):
            if date(y + "-" + m + "-01") <= selected:
                year_str = y
                month_str = m
    if month_str is None:
        return no_value(evidence=[form_text, inst])
    day_str = None
    found = False
    for dd in (
        "01", "02", "03", "04", "05", "06", "07", "08", "09", "10",
        "11", "12", "13", "14", "15", "16", "17", "18", "19", "20",
        "21", "22", "23", "24", "25", "26", "27", "28", "29", "30", "31",
    ):
        if not found:
            if date(year_str + "-" + month_str + "-" + dd) == selected:
                day_str = dd
                found = True
    if day_str is None:
        return no_value(evidence=[form_text, inst])
    return value(text(day_str), evidence=[form_text, inst])


@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_65",
    type="text",
    mode="calculated",
    provides="fourth_other_payment_date.year",
)
def fourth_other_payment_year(context):
    d1 = field(context, "va.source_documents.2025_form_760c.page_1.field_79", type="date")
    d2 = field(context, "va.source_documents.2025_form_760c.page_1.field_80", type="date")
    d3 = field(context, "va.source_documents.2025_form_760c.page_1.field_81", type="date")
    d4 = field(context, "va.source_documents.2025_form_760c.page_1.field_82", type="date")
    a1 = field(context, "va.source_documents.2025_form_760c.page_1.field_83", type="money")
    a2 = field(context, "va.source_documents.2025_form_760c.page_1.field_84", type="money")
    a3 = field(context, "va.source_documents.2025_form_760c.page_1.field_85", type="money")
    a4 = field(context, "va.source_documents.2025_form_760c.page_1.field_86", type="money")
    form_text = embedded("d. Fourth Payment")
    inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "Repeat this step for Lines 12b, 12c, and 12d.",
    )
    all_valid = (
        d1 is not None and a1 is not None and d2 is not None and a2 is not None
        and d3 is not None and a3 is not None and d4 is not None and a4 is not None
    )
    if not all_valid:
        return no_value(evidence=[form_text, inst])
    selected = None
    if d2 < d1 and d3 < d1 and d4 < d1:
        selected = d1
    elif d1 <= d2 and d3 < d2 and d4 < d2:
        selected = d2
    elif d1 <= d3 and d2 <= d3 and d4 < d3:
        selected = d3
    elif d1 <= d4 and d2 <= d4 and d3 <= d4:
        selected = d4
    if selected is None:
        return no_value(evidence=[form_text, inst])
    if selected >= date("2027-01-01"):
        return no_value(evidence=[form_text, inst])
    year_str = None
    for y in ("2025", "2026"):
        if date(y + "-01-01") <= selected:
            year_str = y
    if year_str is None:
        return no_value(evidence=[form_text, inst])
    return value(text(year_str), evidence=[form_text, inst])


@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_66",
    type="money",
    mode="calculated",
    provides="fourth_other_payment_amount",
)
def fourth_other_payment_amount(context):
    d1 = field(context, "va.source_documents.2025_form_760c.page_1.field_79", type="date")
    d2 = field(context, "va.source_documents.2025_form_760c.page_1.field_80", type="date")
    d3 = field(context, "va.source_documents.2025_form_760c.page_1.field_81", type="date")
    d4 = field(context, "va.source_documents.2025_form_760c.page_1.field_82", type="date")
    a1 = field(context, "va.source_documents.2025_form_760c.page_1.field_83", type="money")
    a2 = field(context, "va.source_documents.2025_form_760c.page_1.field_84", type="money")
    a3 = field(context, "va.source_documents.2025_form_760c.page_1.field_85", type="money")
    a4 = field(context, "va.source_documents.2025_form_760c.page_1.field_86", type="money")
    form_text = embedded("d. Fourth Payment")
    inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "Repeat this step for Lines 12b, 12c, and 12d.",
    )
    all_valid = (
        d1 is not None and a1 is not None and d2 is not None and a2 is not None
        and d3 is not None and a3 is not None and d4 is not None and a4 is not None
    )
    if not all_valid:
        return no_value(evidence=[form_text, inst])
    if d2 < d1 and d3 < d1 and d4 < d1:
        return value(a1, evidence=[form_text, inst])
    if d1 <= d2 and d3 < d2 and d4 < d2:
        return value(a2, evidence=[form_text, inst])
    if d1 <= d3 and d2 <= d3 and d4 < d3:
        return value(a3, evidence=[form_text, inst])
    if d1 <= d4 and d2 <= d4 and d3 <= d4:
        return value(a4, evidence=[form_text, inst])
    return no_value(evidence=[form_text, inst])


@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_67",
    type="money",
    mode="calculated",
    provides="fourth_other_payment_applied_period_1",
)
def fourth_other_payment_applied_col_a(context):
    amount = field(context, "va.source_documents.2025_form_760c.page_1.field_66", type="money")
    under_a = field(context, "va.source_documents.2025_form_760c.page_1.field_31", type="money", blank="zero")
    first_a = field(context, "va.source_documents.2025_form_760c.page_1.field_43", type="money", blank="zero")
    second_a = field(context, "va.source_documents.2025_form_760c.page_1.field_51", type="money", blank="zero")
    third_a = field(context, "va.source_documents.2025_form_760c.page_1.field_59", type="money", blank="zero")
    form_text = embedded("d. Fourth Payment")
    inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "Repeat this step for Lines 12b, 12c, and 12d. Do not enter more\nthan is needed to satisfy the underpayment.",
    )
    if amount is None:
        return no_value(evidence=[form_text, inst])
    need = max(under_a - first_a - second_a - third_a, dollars(0))
    return value(min(amount, need), evidence=[form_text, inst])


@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_68",
    type="money",
    mode="calculated",
    provides="fourth_other_payment_applied_period_2",
)
def fourth_other_payment_applied_col_b(context):
    amount = field(context, "va.source_documents.2025_form_760c.page_1.field_66", type="money")
    applied_a = field(context, "va.source_documents.2025_form_760c.page_1.field_67", type="money", blank="zero")
    under_b = field(context, "va.source_documents.2025_form_760c.page_1.field_32", type="money", blank="zero")
    first_b = field(context, "va.source_documents.2025_form_760c.page_1.field_44", type="money", blank="zero")
    second_b = field(context, "va.source_documents.2025_form_760c.page_1.field_52", type="money", blank="zero")
    third_b = field(context, "va.source_documents.2025_form_760c.page_1.field_60", type="money", blank="zero")
    form_text = embedded("d. Fourth Payment")
    inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "any excess should be carried over and applied in Column B, then\nColumn C, then to Column D.",
    )
    if amount is None:
        return no_value(evidence=[form_text, inst])
    remaining = max(amount - applied_a, dollars(0))
    need = max(under_b - first_b - second_b - third_b, dollars(0))
    return value(min(remaining, need), evidence=[form_text, inst])


@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_69",
    type="money",
    mode="calculated",
    provides="fourth_other_payment_applied_period_3",
)
def fourth_other_payment_applied_col_c(context):
    amount = field(context, "va.source_documents.2025_form_760c.page_1.field_66", type="money")
    applied_a = field(context, "va.source_documents.2025_form_760c.page_1.field_67", type="money", blank="zero")
    applied_b = field(context, "va.source_documents.2025_form_760c.page_1.field_68", type="money", blank="zero")
    under_c = field(context, "va.source_documents.2025_form_760c.page_1.field_33", type="money", blank="zero")
    first_c = field(context, "va.source_documents.2025_form_760c.page_1.field_45", type="money", blank="zero")
    second_c = field(context, "va.source_documents.2025_form_760c.page_1.field_53", type="money", blank="zero")
    third_c = field(context, "va.source_documents.2025_form_760c.page_1.field_61", type="money", blank="zero")
    form_text = embedded("d. Fourth Payment")
    inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "any excess should be carried over and applied in Column B, then\nColumn C, then to Column D.",
    )
    if amount is None:
        return no_value(evidence=[form_text, inst])
    remaining = max(amount - applied_a - applied_b, dollars(0))
    need = max(under_c - first_c - second_c - third_c, dollars(0))
    return value(min(remaining, need), evidence=[form_text, inst])


@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_70",
    type="money",
    mode="calculated",
    provides="fourth_other_payment_applied_period_4",
)
def fourth_other_payment_applied_col_d(context):
    amount = field(context, "va.source_documents.2025_form_760c.page_1.field_66", type="money")
    applied_a = field(context, "va.source_documents.2025_form_760c.page_1.field_67", type="money", blank="zero")
    applied_b = field(context, "va.source_documents.2025_form_760c.page_1.field_68", type="money", blank="zero")
    applied_c = field(context, "va.source_documents.2025_form_760c.page_1.field_69", type="money", blank="zero")
    under_d = field(context, "va.source_documents.2025_form_760c.page_1.field_34", type="money", blank="zero")
    first_d = field(context, "va.source_documents.2025_form_760c.page_1.field_46", type="money", blank="zero")
    second_d = field(context, "va.source_documents.2025_form_760c.page_1.field_54", type="money", blank="zero")
    third_d = field(context, "va.source_documents.2025_form_760c.page_1.field_62", type="money", blank="zero")
    form_text = embedded("d. Fourth Payment")
    inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "any excess should be carried over and applied in Column B, then\nColumn C, then to Column D.",
    )
    if amount is None:
        return no_value(evidence=[form_text, inst])
    remaining = max(amount - applied_a - applied_b - applied_c, dollars(0))
    need = max(under_d - first_d - second_d - third_d, dollars(0))
    return value(min(remaining, need), evidence=[form_text, inst])

@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_71",
    type="money",
    mode="calculated",
    provides="total_timely_payments_as_of_installment_due_date_period_1",
)
def total_timely_payments_line_13_column_a(context):
    form_text = embedded("13. Enter the Total Timely Payments Made as of Each Installment")
    due_text = embedded("(For ex., in Column A enter all payments made by May 1, 2025)")
    inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "Line 13 - Enter the total timely payments reported on Lines 8, 9, 10, and 12.\n\nIn considering amounts from Line 12, compare the date of payment\nwith the installment due date.",
    )
    due_key = "20250501"
    line_8 = field(context, "va.source_documents.2025_form_760c.page_1.field_19", type="money", blank="zero")
    line_9 = field(context, "va.source_documents.2025_form_760c.page_1.field_23", type="money", blank="zero")
    line_10 = field(context, "va.source_documents.2025_form_760c.page_1.field_27", type="money", blank="zero")
    total = line_8 + line_9 + line_10

    a_month = field(context, "va.source_documents.2025_form_760c.page_1.field_39", type="text")
    a_day = field(context, "va.source_documents.2025_form_760c.page_1.field_40", type="text")
    a_year = field(context, "va.source_documents.2025_form_760c.page_1.field_41", type="text")
    a_applied = field(context, "va.source_documents.2025_form_760c.page_1.field_43", type="money")
    if a_applied is not None and a_month is not None and a_day is not None and a_year is not None:
        if a_year + a_month + a_day <= due_key:
            total = total + a_applied

    b_month = field(context, "va.source_documents.2025_form_760c.page_1.field_47", type="text")
    b_day = field(context, "va.source_documents.2025_form_760c.page_1.field_48", type="text")
    b_year = field(context, "va.source_documents.2025_form_760c.page_1.field_49", type="text")
    b_applied = field(context, "va.source_documents.2025_form_760c.page_1.field_51", type="money")
    if b_applied is not None and b_month is not None and b_day is not None and b_year is not None:
        if b_year + b_month + b_day <= due_key:
            total = total + b_applied

    c_month = field(context, "va.source_documents.2025_form_760c.page_1.field_55", type="text")
    c_day = field(context, "va.source_documents.2025_form_760c.page_1.field_56", type="text")
    c_year = field(context, "va.source_documents.2025_form_760c.page_1.field_57", type="text")
    c_applied = field(context, "va.source_documents.2025_form_760c.page_1.field_59", type="money")
    if c_applied is not None and c_month is not None and c_day is not None and c_year is not None:
        if c_year + c_month + c_day <= due_key:
            total = total + c_applied

    d_month = field(context, "va.source_documents.2025_form_760c.page_1.field_63", type="text")
    d_day = field(context, "va.source_documents.2025_form_760c.page_1.field_64", type="text")
    d_year = field(context, "va.source_documents.2025_form_760c.page_1.field_65", type="text")
    d_applied = field(context, "va.source_documents.2025_form_760c.page_1.field_67", type="money")
    if d_applied is not None and d_month is not None and d_day is not None and d_year is not None:
        if d_year + d_month + d_day <= due_key:
            total = total + d_applied

    return value(total, evidence=[form_text, due_text, inst])


@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_72",
    type="money",
    mode="calculated",
    provides="total_timely_payments_as_of_installment_due_date_period_2",
)
def total_timely_payments_line_13_column_b(context):
    form_text = embedded("13. Enter the Total Timely Payments Made as of Each Installment")
    due_text = embedded("June 15, 2025")
    inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "Line 13 - Enter the total timely payments reported on Lines 8, 9, 10, and 12.\n\nIn considering amounts from Line 12, compare the date of payment\nwith the installment due date.",
    )
    due_key = "20250615"
    line_8 = field(context, "va.source_documents.2025_form_760c.page_1.field_20", type="money", blank="zero")
    line_9 = field(context, "va.source_documents.2025_form_760c.page_1.field_24", type="money", blank="zero")
    line_10 = field(context, "va.source_documents.2025_form_760c.page_1.field_28", type="money", blank="zero")
    total = line_8 + line_9 + line_10

    a_month = field(context, "va.source_documents.2025_form_760c.page_1.field_39", type="text")
    a_day = field(context, "va.source_documents.2025_form_760c.page_1.field_40", type="text")
    a_year = field(context, "va.source_documents.2025_form_760c.page_1.field_41", type="text")
    a_applied = field(context, "va.source_documents.2025_form_760c.page_1.field_44", type="money")
    if a_applied is not None and a_month is not None and a_day is not None and a_year is not None:
        if a_year + a_month + a_day <= due_key:
            total = total + a_applied

    b_month = field(context, "va.source_documents.2025_form_760c.page_1.field_47", type="text")
    b_day = field(context, "va.source_documents.2025_form_760c.page_1.field_48", type="text")
    b_year = field(context, "va.source_documents.2025_form_760c.page_1.field_49", type="text")
    b_applied = field(context, "va.source_documents.2025_form_760c.page_1.field_52", type="money")
    if b_applied is not None and b_month is not None and b_day is not None and b_year is not None:
        if b_year + b_month + b_day <= due_key:
            total = total + b_applied

    c_month = field(context, "va.source_documents.2025_form_760c.page_1.field_55", type="text")
    c_day = field(context, "va.source_documents.2025_form_760c.page_1.field_56", type="text")
    c_year = field(context, "va.source_documents.2025_form_760c.page_1.field_57", type="text")
    c_applied = field(context, "va.source_documents.2025_form_760c.page_1.field_60", type="money")
    if c_applied is not None and c_month is not None and c_day is not None and c_year is not None:
        if c_year + c_month + c_day <= due_key:
            total = total + c_applied

    d_month = field(context, "va.source_documents.2025_form_760c.page_1.field_63", type="text")
    d_day = field(context, "va.source_documents.2025_form_760c.page_1.field_64", type="text")
    d_year = field(context, "va.source_documents.2025_form_760c.page_1.field_65", type="text")
    d_applied = field(context, "va.source_documents.2025_form_760c.page_1.field_68", type="money")
    if d_applied is not None and d_month is not None and d_day is not None and d_year is not None:
        if d_year + d_month + d_day <= due_key:
            total = total + d_applied

    return value(total, evidence=[form_text, due_text, inst])


@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_73",
    type="money",
    mode="calculated",
    provides="total_timely_payments_as_of_installment_due_date_period_3",
)
def total_timely_payments_line_13_column_c(context):
    form_text = embedded("13. Enter the Total Timely Payments Made as of Each Installment")
    due_text = embedded("Sept. 15, 2025")
    inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "Line 13 - Enter the total timely payments reported on Lines 8, 9, 10, and 12.\n\nIn considering amounts from Line 12, compare the date of payment\nwith the installment due date.",
    )
    due_key = "20250915"
    line_8 = field(context, "va.source_documents.2025_form_760c.page_1.field_21", type="money", blank="zero")
    line_9 = field(context, "va.source_documents.2025_form_760c.page_1.field_25", type="money", blank="zero")
    line_10 = field(context, "va.source_documents.2025_form_760c.page_1.field_29", type="money", blank="zero")
    total = line_8 + line_9 + line_10

    a_month = field(context, "va.source_documents.2025_form_760c.page_1.field_39", type="text")
    a_day = field(context, "va.source_documents.2025_form_760c.page_1.field_40", type="text")
    a_year = field(context, "va.source_documents.2025_form_760c.page_1.field_41", type="text")
    a_applied = field(context, "va.source_documents.2025_form_760c.page_1.field_45", type="money")
    if a_applied is not None and a_month is not None and a_day is not None and a_year is not None:
        if a_year + a_month + a_day <= due_key:
            total = total + a_applied

    b_month = field(context, "va.source_documents.2025_form_760c.page_1.field_47", type="text")
    b_day = field(context, "va.source_documents.2025_form_760c.page_1.field_48", type="text")
    b_year = field(context, "va.source_documents.2025_form_760c.page_1.field_49", type="text")
    b_applied = field(context, "va.source_documents.2025_form_760c.page_1.field_53", type="money")
    if b_applied is not None and b_month is not None and b_day is not None and b_year is not None:
        if b_year + b_month + b_day <= due_key:
            total = total + b_applied

    c_month = field(context, "va.source_documents.2025_form_760c.page_1.field_55", type="text")
    c_day = field(context, "va.source_documents.2025_form_760c.page_1.field_56", type="text")
    c_year = field(context, "va.source_documents.2025_form_760c.page_1.field_57", type="text")
    c_applied = field(context, "va.source_documents.2025_form_760c.page_1.field_61", type="money")
    if c_applied is not None and c_month is not None and c_day is not None and c_year is not None:
        if c_year + c_month + c_day <= due_key:
            total = total + c_applied

    d_month = field(context, "va.source_documents.2025_form_760c.page_1.field_63", type="text")
    d_day = field(context, "va.source_documents.2025_form_760c.page_1.field_64", type="text")
    d_year = field(context, "va.source_documents.2025_form_760c.page_1.field_65", type="text")
    d_applied = field(context, "va.source_documents.2025_form_760c.page_1.field_69", type="money")
    if d_applied is not None and d_month is not None and d_day is not None and d_year is not None:
        if d_year + d_month + d_day <= due_key:
            total = total + d_applied

    return value(total, evidence=[form_text, due_text, inst])


@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_74",
    type="money",
    mode="calculated",
    provides="total_timely_payments_as_of_installment_due_date_period_4",
)
def total_timely_payments_line_13_column_d(context):
    form_text = embedded("13. Enter the Total Timely Payments Made as of Each Installment")
    due_text = embedded("Jan. 15, 2026")
    inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "Line 13 - Enter the total timely payments reported on Lines 8, 9, 10, and 12.\n\nIn considering amounts from Line 12, compare the date of payment\nwith the installment due date.",
    )
    due_key = "20260115"
    line_8 = field(context, "va.source_documents.2025_form_760c.page_1.field_22", type="money", blank="zero")
    line_9 = field(context, "va.source_documents.2025_form_760c.page_1.field_26", type="money", blank="zero")
    line_10 = field(context, "va.source_documents.2025_form_760c.page_1.field_30", type="money", blank="zero")
    total = line_8 + line_9 + line_10

    a_month = field(context, "va.source_documents.2025_form_760c.page_1.field_39", type="text")
    a_day = field(context, "va.source_documents.2025_form_760c.page_1.field_40", type="text")
    a_year = field(context, "va.source_documents.2025_form_760c.page_1.field_41", type="text")
    a_applied = field(context, "va.source_documents.2025_form_760c.page_1.field_46", type="money")
    if a_applied is not None and a_month is not None and a_day is not None and a_year is not None:
        if a_year + a_month + a_day <= due_key:
            total = total + a_applied

    b_month = field(context, "va.source_documents.2025_form_760c.page_1.field_47", type="text")
    b_day = field(context, "va.source_documents.2025_form_760c.page_1.field_48", type="text")
    b_year = field(context, "va.source_documents.2025_form_760c.page_1.field_49", type="text")
    b_applied = field(context, "va.source_documents.2025_form_760c.page_1.field_54", type="money")
    if b_applied is not None and b_month is not None and b_day is not None and b_year is not None:
        if b_year + b_month + b_day <= due_key:
            total = total + b_applied

    c_month = field(context, "va.source_documents.2025_form_760c.page_1.field_55", type="text")
    c_day = field(context, "va.source_documents.2025_form_760c.page_1.field_56", type="text")
    c_year = field(context, "va.source_documents.2025_form_760c.page_1.field_57", type="text")
    c_applied = field(context, "va.source_documents.2025_form_760c.page_1.field_62", type="money")
    if c_applied is not None and c_month is not None and c_day is not None and c_year is not None:
        if c_year + c_month + c_day <= due_key:
            total = total + c_applied

    d_month = field(context, "va.source_documents.2025_form_760c.page_1.field_63", type="text")
    d_day = field(context, "va.source_documents.2025_form_760c.page_1.field_64", type="text")
    d_year = field(context, "va.source_documents.2025_form_760c.page_1.field_65", type="text")
    d_applied = field(context, "va.source_documents.2025_form_760c.page_1.field_70", type="money")
    if d_applied is not None and d_month is not None and d_day is not None and d_year is not None:
        if d_year + d_month + d_day <= due_key:
            total = total + d_applied

    return value(total, evidence=[form_text, due_text, inst])

@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_75",
    type="money",
    mode="calculated",
    provides="installment_underpayment_period_1",
)
def installment_underpayment_line_14_col_a(context):
    line_7 = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_15",
        type="money",
    )
    line_13 = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_71",
        type="money",
        blank="zero",
    )
    form_text = embedded("14. Subtract Line 13 From Line 7")
    inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "Line 14 - Subtract Line 13 from Line 7.",
    )
    if line_7 is None:
        return no_value(evidence=[form_text, inst])
    return value(line_7 - line_13, evidence=[form_text, inst])


@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_76",
    type="money",
    mode="calculated",
    provides="installment_underpayment_period_2",
)
def installment_underpayment_line_14_col_b(context):
    line_7 = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_16",
        type="money",
    )
    line_13 = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_72",
        type="money",
        blank="zero",
    )
    form_text = embedded("14. Subtract Line 13 From Line 7")
    inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "Line 14 - Subtract Line 13 from Line 7.",
    )
    if line_7 is None:
        return no_value(evidence=[form_text, inst])
    return value(line_7 - line_13, evidence=[form_text, inst])


@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_77",
    type="money",
    mode="calculated",
    provides="installment_underpayment_period_3",
)
def installment_underpayment_line_14_col_c(context):
    line_7 = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_17",
        type="money",
    )
    line_13 = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_73",
        type="money",
        blank="zero",
    )
    form_text = embedded("14. Subtract Line 13 From Line 7")
    inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "Line 14 - Subtract Line 13 from Line 7.",
    )
    if line_7 is None:
        return no_value(evidence=[form_text, inst])
    return value(line_7 - line_13, evidence=[form_text, inst])


@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_78",
    type="money",
    mode="calculated",
    provides="installment_underpayment_period_4",
)
def installment_underpayment_line_14_col_d(context):
    line_7 = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_18",
        type="money",
    )
    line_13 = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_74",
        type="money",
        blank="zero",
    )
    form_text = embedded("14. Subtract Line 13 From Line 7")
    inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "Line 14 - Subtract Line 13 from Line 7.",
    )
    if line_7 is None:
        return no_value(evidence=[form_text, inst])
    return value(line_7 - line_13, evidence=[form_text, inst])


@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_79",
    type="date",
    mode="calculated",
    provides="late_payment_or_overpayment_date.payment_1",
)
def late_payment_or_overpayment_date_slot_1(context):
    line_11_a = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_31",
        type="money",
    )
    line_11_b = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_32",
        type="money",
    )
    line_11_c = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_33",
        type="money",
    )
    line_11_d = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_34",
        type="money",
    )

    lp_d1 = record(
        context,
        "late_payment_date.payment_1",
        type="date",
        label="Date of 1st late estimated tax payment",
        description="Date of your first late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_a1 = record(
        context,
        "late_payment_amount.payment_1",
        type="money",
        label="Amount of 1st late estimated tax payment",
        description="Amount of your first late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_d2 = record(
        context,
        "late_payment_date.payment_2",
        type="date",
        label="Date of 2nd late estimated tax payment",
        description="Date of your second late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_a2 = record(
        context,
        "late_payment_amount.payment_2",
        type="money",
        label="Amount of 2nd late estimated tax payment",
        description="Amount of your second late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_d3 = record(
        context,
        "late_payment_date.payment_3",
        type="date",
        label="Date of 3rd late estimated tax payment",
        description="Date of your third late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_a3 = record(
        context,
        "late_payment_amount.payment_3",
        type="money",
        label="Amount of 3rd late estimated tax payment",
        description="Amount of your third late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_d4 = record(
        context,
        "late_payment_date.payment_4",
        type="date",
        label="Date of 4th late estimated tax payment",
        description="Date of your fourth late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_a4 = record(
        context,
        "late_payment_amount.payment_4",
        type="money",
        label="Amount of 4th late estimated tax payment",
        description="Amount of your fourth late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )

    table_text = embedded(
        "Late Payment/Overpayment Table (See Instructions for Lines 11 and 12.)"
    )
    date_text = embedded("Date of Payment")
    due_a_text = embedded("May 1, 2025")
    due_b_text = embedded("June 15, 2025")
    due_c_text = embedded("Sept. 15, 2025")
    due_d_text = embedded("Jan. 15, 2026")
    inst_ov = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "For\npurposes of applying an overpayment on Form 760C, the overpayment\nis considered a payment made on the installment date for which the\noverpayment is reported. Enter each overpayment amount on the Late\nPayment/Overpayment Table located below Line 14.",
    )
    inst_late = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "If you made any late payments, these\namounts will be taken into consideration on Line 12.",
    )

    v1 = line_11_a is not None and line_11_a < dollars(0)
    d1 = date("2025-05-01")
    v2 = line_11_b is not None and line_11_b < dollars(0)
    d2 = date("2025-06-15")
    v3 = line_11_c is not None and line_11_c < dollars(0)
    d3 = date("2025-09-15")
    v4 = line_11_d is not None and line_11_d < dollars(0)
    d4 = date("2026-01-15")
    v5 = lp_d1 is not None and lp_a1 is not None and lp_a1 > dollars(0)
    v6 = lp_d2 is not None and lp_a2 is not None and lp_a2 > dollars(0)
    v7 = lp_d3 is not None and lp_a3 is not None and lp_a3 > dollars(0)
    v8 = lp_d4 is not None and lp_a4 is not None and lp_a4 > dollars(0)

    best_date = None
    if v1 and (best_date is None or d1 < best_date):
        best_date = d1
    if v2 and (best_date is None or d2 < best_date):
        best_date = d2
    if v3 and (best_date is None or d3 < best_date):
        best_date = d3
    if v4 and (best_date is None or d4 < best_date):
        best_date = d4
    if v5 and (best_date is None or lp_d1 < best_date):
        best_date = lp_d1
    if v6 and (best_date is None or lp_d2 < best_date):
        best_date = lp_d2
    if v7 and (best_date is None or lp_d3 < best_date):
        best_date = lp_d3
    if v8 and (best_date is None or lp_d4 < best_date):
        best_date = lp_d4

    if best_date is None:
        return no_value(evidence=[table_text, date_text, inst_ov, inst_late])
    return value(
        best_date,
        evidence=[
            table_text,
            date_text,
            due_a_text,
            due_b_text,
            due_c_text,
            due_d_text,
            inst_ov,
            inst_late,
        ],
    )

@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_80",
    type="date",
    mode="calculated",
    provides="late_payment_or_overpayment_date.payment_2",
)
def late_payment_or_overpayment_date_slot_2(context):
    line_11_a = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_31",
        type="money",
    )
    line_11_b = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_32",
        type="money",
    )
    line_11_c = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_33",
        type="money",
    )
    line_11_d = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_34",
        type="money",
    )

    lp_d1 = record(
        context,
        "late_payment_date.payment_1",
        type="date",
        label="Date of 1st late estimated tax payment",
        description="Date of your first late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_a1 = record(
        context,
        "late_payment_amount.payment_1",
        type="money",
        label="Amount of 1st late estimated tax payment",
        description="Amount of your first late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_d2 = record(
        context,
        "late_payment_date.payment_2",
        type="date",
        label="Date of 2nd late estimated tax payment",
        description="Date of your second late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_a2 = record(
        context,
        "late_payment_amount.payment_2",
        type="money",
        label="Amount of 2nd late estimated tax payment",
        description="Amount of your second late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_d3 = record(
        context,
        "late_payment_date.payment_3",
        type="date",
        label="Date of 3rd late estimated tax payment",
        description="Date of your third late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_a3 = record(
        context,
        "late_payment_amount.payment_3",
        type="money",
        label="Amount of 3rd late estimated tax payment",
        description="Amount of your third late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_d4 = record(
        context,
        "late_payment_date.payment_4",
        type="date",
        label="Date of 4th late estimated tax payment",
        description="Date of your fourth late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_a4 = record(
        context,
        "late_payment_amount.payment_4",
        type="money",
        label="Amount of 4th late estimated tax payment",
        description="Amount of your fourth late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )

    table_text = embedded(
        "Late Payment/Overpayment Table (See Instructions for Lines 11 and 12.)"
    )
    date_text = embedded("Date of Payment")
    due_a_text = embedded("May 1, 2025")
    due_b_text = embedded("June 15, 2025")
    due_c_text = embedded("Sept. 15, 2025")
    due_d_text = embedded("Jan. 15, 2026")
    inst_ov = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "For\npurposes of applying an overpayment on Form 760C, the overpayment\nis considered a payment made on the installment date for which the\noverpayment is reported. Enter each overpayment amount on the Late\nPayment/Overpayment Table located below Line 14.",
    )
    inst_late = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "If you made any late payments, these\namounts will be taken into consideration on Line 12.",
    )

    avail_1 = line_11_a is not None and line_11_a < dollars(0)
    d1 = date("2025-05-01")
    avail_2 = line_11_b is not None and line_11_b < dollars(0)
    d2 = date("2025-06-15")
    avail_3 = line_11_c is not None and line_11_c < dollars(0)
    d3 = date("2025-09-15")
    avail_4 = line_11_d is not None and line_11_d < dollars(0)
    d4 = date("2026-01-15")
    avail_5 = lp_d1 is not None and lp_a1 is not None and lp_a1 > dollars(0)
    avail_6 = lp_d2 is not None and lp_a2 is not None and lp_a2 > dollars(0)
    avail_7 = lp_d3 is not None and lp_a3 is not None and lp_a3 > dollars(0)
    avail_8 = lp_d4 is not None and lp_a4 is not None and lp_a4 > dollars(0)

    selected_date = None
    for _step in ("first", "second"):
        pick = None
        pick_d = None
        if avail_1 and (pick_d is None or d1 < pick_d):
            pick = "p1"
            pick_d = d1
        if avail_2 and (pick_d is None or d2 < pick_d):
            pick = "p2"
            pick_d = d2
        if avail_3 and (pick_d is None or d3 < pick_d):
            pick = "p3"
            pick_d = d3
        if avail_4 and (pick_d is None or d4 < pick_d):
            pick = "p4"
            pick_d = d4
        if avail_5 and (pick_d is None or lp_d1 < pick_d):
            pick = "p5"
            pick_d = lp_d1
        if avail_6 and (pick_d is None or lp_d2 < pick_d):
            pick = "p6"
            pick_d = lp_d2
        if avail_7 and (pick_d is None or lp_d3 < pick_d):
            pick = "p7"
            pick_d = lp_d3
        if avail_8 and (pick_d is None or lp_d4 < pick_d):
            pick = "p8"
            pick_d = lp_d4
        selected_date = pick_d
        if pick == "p1":
            avail_1 = False
        elif pick == "p2":
            avail_2 = False
        elif pick == "p3":
            avail_3 = False
        elif pick == "p4":
            avail_4 = False
        elif pick == "p5":
            avail_5 = False
        elif pick == "p6":
            avail_6 = False
        elif pick == "p7":
            avail_7 = False
        elif pick == "p8":
            avail_8 = False

    if selected_date is None:
        return no_value(
            evidence=[
                table_text,
                date_text,
                due_a_text,
                due_b_text,
                due_c_text,
                due_d_text,
                inst_ov,
                inst_late,
            ]
        )
    return value(
        selected_date,
        evidence=[
            table_text,
            date_text,
            due_a_text,
            due_b_text,
            due_c_text,
            due_d_text,
            inst_ov,
            inst_late,
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_81",
    type="date",
    mode="calculated",
    provides="late_payment_or_overpayment_date.payment_3",
)
def late_payment_or_overpayment_date_slot_3(context):
    line_11_a = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_31",
        type="money",
    )
    line_11_b = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_32",
        type="money",
    )
    line_11_c = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_33",
        type="money",
    )
    line_11_d = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_34",
        type="money",
    )

    lp_d1 = record(
        context,
        "late_payment_date.payment_1",
        type="date",
        label="Date of 1st late estimated tax payment",
        description="Date of your first late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_a1 = record(
        context,
        "late_payment_amount.payment_1",
        type="money",
        label="Amount of 1st late estimated tax payment",
        description="Amount of your first late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_d2 = record(
        context,
        "late_payment_date.payment_2",
        type="date",
        label="Date of 2nd late estimated tax payment",
        description="Date of your second late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_a2 = record(
        context,
        "late_payment_amount.payment_2",
        type="money",
        label="Amount of 2nd late estimated tax payment",
        description="Amount of your second late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_d3 = record(
        context,
        "late_payment_date.payment_3",
        type="date",
        label="Date of 3rd late estimated tax payment",
        description="Date of your third late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_a3 = record(
        context,
        "late_payment_amount.payment_3",
        type="money",
        label="Amount of 3rd late estimated tax payment",
        description="Amount of your third late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_d4 = record(
        context,
        "late_payment_date.payment_4",
        type="date",
        label="Date of 4th late estimated tax payment",
        description="Date of your fourth late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_a4 = record(
        context,
        "late_payment_amount.payment_4",
        type="money",
        label="Amount of 4th late estimated tax payment",
        description="Amount of your fourth late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )

    table_text = embedded(
        "Late Payment/Overpayment Table (See Instructions for Lines 11 and 12.)"
    )
    date_text = embedded("Date of Payment")
    due_a_text = embedded("May 1, 2025")
    due_b_text = embedded("June 15, 2025")
    due_c_text = embedded("Sept. 15, 2025")
    due_d_text = embedded("Jan. 15, 2026")
    inst_ov = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "For\npurposes of applying an overpayment on Form 760C, the overpayment\nis considered a payment made on the installment date for which the\noverpayment is reported. Enter each overpayment amount on the Late\nPayment/Overpayment Table located below Line 14.",
    )
    inst_late = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "If you made any late payments, these\namounts will be taken into consideration on Line 12.",
    )

    avail_1 = line_11_a is not None and line_11_a < dollars(0)
    d1 = date("2025-05-01")
    avail_2 = line_11_b is not None and line_11_b < dollars(0)
    d2 = date("2025-06-15")
    avail_3 = line_11_c is not None and line_11_c < dollars(0)
    d3 = date("2025-09-15")
    avail_4 = line_11_d is not None and line_11_d < dollars(0)
    d4 = date("2026-01-15")
    avail_5 = lp_d1 is not None and lp_a1 is not None and lp_a1 > dollars(0)
    avail_6 = lp_d2 is not None and lp_a2 is not None and lp_a2 > dollars(0)
    avail_7 = lp_d3 is not None and lp_a3 is not None and lp_a3 > dollars(0)
    avail_8 = lp_d4 is not None and lp_a4 is not None and lp_a4 > dollars(0)

    selected_date = None
    for _step in ("first", "second", "third"):
        pick = None
        pick_d = None
        if avail_1 and (pick_d is None or d1 < pick_d):
            pick = "p1"
            pick_d = d1
        if avail_2 and (pick_d is None or d2 < pick_d):
            pick = "p2"
            pick_d = d2
        if avail_3 and (pick_d is None or d3 < pick_d):
            pick = "p3"
            pick_d = d3
        if avail_4 and (pick_d is None or d4 < pick_d):
            pick = "p4"
            pick_d = d4
        if avail_5 and (pick_d is None or lp_d1 < pick_d):
            pick = "p5"
            pick_d = lp_d1
        if avail_6 and (pick_d is None or lp_d2 < pick_d):
            pick = "p6"
            pick_d = lp_d2
        if avail_7 and (pick_d is None or lp_d3 < pick_d):
            pick = "p7"
            pick_d = lp_d3
        if avail_8 and (pick_d is None or lp_d4 < pick_d):
            pick = "p8"
            pick_d = lp_d4
        selected_date = pick_d
        if pick == "p1":
            avail_1 = False
        elif pick == "p2":
            avail_2 = False
        elif pick == "p3":
            avail_3 = False
        elif pick == "p4":
            avail_4 = False
        elif pick == "p5":
            avail_5 = False
        elif pick == "p6":
            avail_6 = False
        elif pick == "p7":
            avail_7 = False
        elif pick == "p8":
            avail_8 = False

    if selected_date is None:
        return no_value(
            evidence=[
                table_text,
                date_text,
                due_a_text,
                due_b_text,
                due_c_text,
                due_d_text,
                inst_ov,
                inst_late,
            ]
        )
    return value(
        selected_date,
        evidence=[
            table_text,
            date_text,
            due_a_text,
            due_b_text,
            due_c_text,
            due_d_text,
            inst_ov,
            inst_late,
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_82",
    type="date",
    mode="calculated",
    provides="late_payment_or_overpayment_date.payment_4",
)
def late_payment_or_overpayment_date_slot_4(context):
    line_11_a = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_31",
        type="money",
    )
    line_11_b = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_32",
        type="money",
    )
    line_11_c = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_33",
        type="money",
    )
    line_11_d = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_34",
        type="money",
    )

    lp_d1 = record(
        context,
        "late_payment_date.payment_1",
        type="date",
        label="Date of 1st late estimated tax payment",
        description="Date of your first late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_a1 = record(
        context,
        "late_payment_amount.payment_1",
        type="money",
        label="Amount of 1st late estimated tax payment",
        description="Amount of your first late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_d2 = record(
        context,
        "late_payment_date.payment_2",
        type="date",
        label="Date of 2nd late estimated tax payment",
        description="Date of your second late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_a2 = record(
        context,
        "late_payment_amount.payment_2",
        type="money",
        label="Amount of 2nd late estimated tax payment",
        description="Amount of your second late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_d3 = record(
        context,
        "late_payment_date.payment_3",
        type="date",
        label="Date of 3rd late estimated tax payment",
        description="Date of your third late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_a3 = record(
        context,
        "late_payment_amount.payment_3",
        type="money",
        label="Amount of 3rd late estimated tax payment",
        description="Amount of your third late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_d4 = record(
        context,
        "late_payment_date.payment_4",
        type="date",
        label="Date of 4th late estimated tax payment",
        description="Date of your fourth late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_a4 = record(
        context,
        "late_payment_amount.payment_4",
        type="money",
        label="Amount of 4th late estimated tax payment",
        description="Amount of your fourth late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )

    table_text = embedded(
        "Late Payment/Overpayment Table (See Instructions for Lines 11 and 12.)"
    )
    date_text = embedded("Date of Payment")
    due_a_text = embedded("May 1, 2025")
    due_b_text = embedded("June 15, 2025")
    due_c_text = embedded("Sept. 15, 2025")
    due_d_text = embedded("Jan. 15, 2026")
    inst_ov = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "For\npurposes of applying an overpayment on Form 760C, the overpayment\nis considered a payment made on the installment date for which the\noverpayment is reported. Enter each overpayment amount on the Late\nPayment/Overpayment Table located below Line 14.",
    )
    inst_late = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "If you made any late payments, these\namounts will be taken into consideration on Line 12.",
    )

    avail_1 = line_11_a is not None and line_11_a < dollars(0)
    d1 = date("2025-05-01")
    avail_2 = line_11_b is not None and line_11_b < dollars(0)
    d2 = date("2025-06-15")
    avail_3 = line_11_c is not None and line_11_c < dollars(0)
    d3 = date("2025-09-15")
    avail_4 = line_11_d is not None and line_11_d < dollars(0)
    d4 = date("2026-01-15")
    avail_5 = lp_d1 is not None and lp_a1 is not None and lp_a1 > dollars(0)
    avail_6 = lp_d2 is not None and lp_a2 is not None and lp_a2 > dollars(0)
    avail_7 = lp_d3 is not None and lp_a3 is not None and lp_a3 > dollars(0)
    avail_8 = lp_d4 is not None and lp_a4 is not None and lp_a4 > dollars(0)

    selected_date = None
    for _step in ("first", "second", "third", "fourth"):
        pick = None
        pick_d = None
        if avail_1 and (pick_d is None or d1 < pick_d):
            pick = "p1"
            pick_d = d1
        if avail_2 and (pick_d is None or d2 < pick_d):
            pick = "p2"
            pick_d = d2
        if avail_3 and (pick_d is None or d3 < pick_d):
            pick = "p3"
            pick_d = d3
        if avail_4 and (pick_d is None or d4 < pick_d):
            pick = "p4"
            pick_d = d4
        if avail_5 and (pick_d is None or lp_d1 < pick_d):
            pick = "p5"
            pick_d = lp_d1
        if avail_6 and (pick_d is None or lp_d2 < pick_d):
            pick = "p6"
            pick_d = lp_d2
        if avail_7 and (pick_d is None or lp_d3 < pick_d):
            pick = "p7"
            pick_d = lp_d3
        if avail_8 and (pick_d is None or lp_d4 < pick_d):
            pick = "p8"
            pick_d = lp_d4
        selected_date = pick_d
        if pick == "p1":
            avail_1 = False
        elif pick == "p2":
            avail_2 = False
        elif pick == "p3":
            avail_3 = False
        elif pick == "p4":
            avail_4 = False
        elif pick == "p5":
            avail_5 = False
        elif pick == "p6":
            avail_6 = False
        elif pick == "p7":
            avail_7 = False
        elif pick == "p8":
            avail_8 = False

    if selected_date is None:
        return no_value(
            evidence=[
                table_text,
                date_text,
                due_a_text,
                due_b_text,
                due_c_text,
                due_d_text,
                inst_ov,
                inst_late,
            ]
        )
    return value(
        selected_date,
        evidence=[
            table_text,
            date_text,
            due_a_text,
            due_b_text,
            due_c_text,
            due_d_text,
            inst_ov,
            inst_late,
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_83",
    type="money",
    mode="calculated",
    provides="late_payment_or_overpayment_amount.payment_1",
)
def late_payment_or_overpayment_amount_slot_1(context):
    line_11_a = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_31",
        type="money",
    )
    line_11_b = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_32",
        type="money",
    )
    line_11_c = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_33",
        type="money",
    )
    line_11_d = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_34",
        type="money",
    )

    lp_d1 = record(
        context,
        "late_payment_date.payment_1",
        type="date",
        label="Date of 1st late estimated tax payment",
        description="Date of your first late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_a1 = record(
        context,
        "late_payment_amount.payment_1",
        type="money",
        label="Amount of 1st late estimated tax payment",
        description="Amount of your first late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_d2 = record(
        context,
        "late_payment_date.payment_2",
        type="date",
        label="Date of 2nd late estimated tax payment",
        description="Date of your second late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_a2 = record(
        context,
        "late_payment_amount.payment_2",
        type="money",
        label="Amount of 2nd late estimated tax payment",
        description="Amount of your second late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_d3 = record(
        context,
        "late_payment_date.payment_3",
        type="date",
        label="Date of 3rd late estimated tax payment",
        description="Date of your third late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_a3 = record(
        context,
        "late_payment_amount.payment_3",
        type="money",
        label="Amount of 3rd late estimated tax payment",
        description="Amount of your third late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_d4 = record(
        context,
        "late_payment_date.payment_4",
        type="date",
        label="Date of 4th late estimated tax payment",
        description="Date of your fourth late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_a4 = record(
        context,
        "late_payment_amount.payment_4",
        type="money",
        label="Amount of 4th late estimated tax payment",
        description="Amount of your fourth late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )

    table_text = embedded(
        "Late Payment/Overpayment Table (See Instructions for Lines 11 and 12.)"
    )
    amount_text = embedded("Payment Amount")
    due_a_text = embedded("May 1, 2025")
    due_b_text = embedded("June 15, 2025")
    due_c_text = embedded("Sept. 15, 2025")
    due_d_text = embedded("Jan. 15, 2026")
    inst_ov = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "For\npurposes of applying an overpayment on Form 760C, the overpayment\nis considered a payment made on the installment date for which the\noverpayment is reported. Enter each overpayment amount on the Late\nPayment/Overpayment Table located below Line 14.",
    )
    inst_late = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "If you made any late payments, these\namounts will be taken into consideration on Line 12.",
    )

    v1 = line_11_a is not None and line_11_a < dollars(0)
    d1 = date("2025-05-01")
    a1 = abs(line_11_a) if v1 else dollars(0)
    v2 = line_11_b is not None and line_11_b < dollars(0)
    d2 = date("2025-06-15")
    a2 = abs(line_11_b) if v2 else dollars(0)
    v3 = line_11_c is not None and line_11_c < dollars(0)
    d3 = date("2025-09-15")
    a3 = abs(line_11_c) if v3 else dollars(0)
    v4 = line_11_d is not None and line_11_d < dollars(0)
    d4 = date("2026-01-15")
    a4 = abs(line_11_d) if v4 else dollars(0)
    v5 = lp_d1 is not None and lp_a1 is not None and lp_a1 > dollars(0)
    v6 = lp_d2 is not None and lp_a2 is not None and lp_a2 > dollars(0)
    v7 = lp_d3 is not None and lp_a3 is not None and lp_a3 > dollars(0)
    v8 = lp_d4 is not None and lp_a4 is not None and lp_a4 > dollars(0)

    best_date = None
    best_amount = None
    if v1 and (best_date is None or d1 < best_date):
        best_date = d1
        best_amount = a1
    if v2 and (best_date is None or d2 < best_date):
        best_date = d2
        best_amount = a2
    if v3 and (best_date is None or d3 < best_date):
        best_date = d3
        best_amount = a3
    if v4 and (best_date is None or d4 < best_date):
        best_date = d4
        best_amount = a4
    if v5 and (best_date is None or lp_d1 < best_date):
        best_date = lp_d1
        best_amount = lp_a1
    if v6 and (best_date is None or lp_d2 < best_date):
        best_date = lp_d2
        best_amount = lp_a2
    if v7 and (best_date is None or lp_d3 < best_date):
        best_date = lp_d3
        best_amount = lp_a3
    if v8 and (best_date is None or lp_d4 < best_date):
        best_date = lp_d4
        best_amount = lp_a4

    if best_amount is None:
        return no_value(
            evidence=[
                table_text,
                amount_text,
                due_a_text,
                due_b_text,
                due_c_text,
                due_d_text,
                inst_ov,
                inst_late,
            ]
        )
    return value(
        best_amount,
        evidence=[
            table_text,
            amount_text,
            due_a_text,
            due_b_text,
            due_c_text,
            due_d_text,
            inst_ov,
            inst_late,
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_84",
    type="money",
    mode="calculated",
    provides="late_payment_or_overpayment_amount.payment_2",
)
def late_payment_or_overpayment_amount_slot_2(context):
    line_11_a = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_31",
        type="money",
    )
    line_11_b = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_32",
        type="money",
    )
    line_11_c = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_33",
        type="money",
    )
    line_11_d = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_34",
        type="money",
    )

    lp_d1 = record(
        context,
        "late_payment_date.payment_1",
        type="date",
        label="Date of 1st late estimated tax payment",
        description="Date of your first late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_a1 = record(
        context,
        "late_payment_amount.payment_1",
        type="money",
        label="Amount of 1st late estimated tax payment",
        description="Amount of your first late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_d2 = record(
        context,
        "late_payment_date.payment_2",
        type="date",
        label="Date of 2nd late estimated tax payment",
        description="Date of your second late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_a2 = record(
        context,
        "late_payment_amount.payment_2",
        type="money",
        label="Amount of 2nd late estimated tax payment",
        description="Amount of your second late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_d3 = record(
        context,
        "late_payment_date.payment_3",
        type="date",
        label="Date of 3rd late estimated tax payment",
        description="Date of your third late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_a3 = record(
        context,
        "late_payment_amount.payment_3",
        type="money",
        label="Amount of 3rd late estimated tax payment",
        description="Amount of your third late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_d4 = record(
        context,
        "late_payment_date.payment_4",
        type="date",
        label="Date of 4th late estimated tax payment",
        description="Date of your fourth late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_a4 = record(
        context,
        "late_payment_amount.payment_4",
        type="money",
        label="Amount of 4th late estimated tax payment",
        description="Amount of your fourth late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )

    table_text = embedded(
        "Late Payment/Overpayment Table (See Instructions for Lines 11 and 12.)"
    )
    amount_text = embedded("Payment Amount")
    due_a_text = embedded("May 1, 2025")
    due_b_text = embedded("June 15, 2025")
    due_c_text = embedded("Sept. 15, 2025")
    due_d_text = embedded("Jan. 15, 2026")
    inst_ov = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "For\npurposes of applying an overpayment on Form 760C, the overpayment\nis considered a payment made on the installment date for which the\noverpayment is reported. Enter each overpayment amount on the Late\nPayment/Overpayment Table located below Line 14.",
    )
    inst_late = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "If you made any late payments, these\namounts will be taken into consideration on Line 12.",
    )

    avail_1 = line_11_a is not None and line_11_a < dollars(0)
    d1 = date("2025-05-01")
    a1 = abs(line_11_a) if avail_1 else dollars(0)
    avail_2 = line_11_b is not None and line_11_b < dollars(0)
    d2 = date("2025-06-15")
    a2 = abs(line_11_b) if avail_2 else dollars(0)
    avail_3 = line_11_c is not None and line_11_c < dollars(0)
    d3 = date("2025-09-15")
    a3 = abs(line_11_c) if avail_3 else dollars(0)
    avail_4 = line_11_d is not None and line_11_d < dollars(0)
    d4 = date("2026-01-15")
    a4 = abs(line_11_d) if avail_4 else dollars(0)
    avail_5 = lp_d1 is not None and lp_a1 is not None and lp_a1 > dollars(0)
    avail_6 = lp_d2 is not None and lp_a2 is not None and lp_a2 > dollars(0)
    avail_7 = lp_d3 is not None and lp_a3 is not None and lp_a3 > dollars(0)
    avail_8 = lp_d4 is not None and lp_a4 is not None and lp_a4 > dollars(0)

    selected_amount = None
    for _step in ("first", "second"):
        pick = None
        pick_d = None
        pick_a = None
        if avail_1 and (pick_d is None or d1 < pick_d):
            pick = "p1"
            pick_d = d1
            pick_a = a1
        if avail_2 and (pick_d is None or d2 < pick_d):
            pick = "p2"
            pick_d = d2
            pick_a = a2
        if avail_3 and (pick_d is None or d3 < pick_d):
            pick = "p3"
            pick_d = d3
            pick_a = a3
        if avail_4 and (pick_d is None or d4 < pick_d):
            pick = "p4"
            pick_d = d4
            pick_a = a4
        if avail_5 and (pick_d is None or lp_d1 < pick_d):
            pick = "p5"
            pick_d = lp_d1
            pick_a = lp_a1
        if avail_6 and (pick_d is None or lp_d2 < pick_d):
            pick = "p6"
            pick_d = lp_d2
            pick_a = lp_a2
        if avail_7 and (pick_d is None or lp_d3 < pick_d):
            pick = "p7"
            pick_d = lp_d3
            pick_a = lp_a3
        if avail_8 and (pick_d is None or lp_d4 < pick_d):
            pick = "p8"
            pick_d = lp_d4
            pick_a = lp_a4
        selected_amount = pick_a
        if pick == "p1":
            avail_1 = False
        elif pick == "p2":
            avail_2 = False
        elif pick == "p3":
            avail_3 = False
        elif pick == "p4":
            avail_4 = False
        elif pick == "p5":
            avail_5 = False
        elif pick == "p6":
            avail_6 = False
        elif pick == "p7":
            avail_7 = False
        elif pick == "p8":
            avail_8 = False

    if selected_amount is None:
        return no_value(
            evidence=[
                table_text,
                amount_text,
                due_a_text,
                due_b_text,
                due_c_text,
                due_d_text,
                inst_ov,
                inst_late,
            ]
        )
    return value(
        selected_amount,
        evidence=[
            table_text,
            amount_text,
            due_a_text,
            due_b_text,
            due_c_text,
            due_d_text,
            inst_ov,
            inst_late,
        ],
    )

@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_85",
    type="money",
    mode="calculated",
    provides="late_payment_or_overpayment_amount.payment_3",
)
def late_payment_or_overpayment_amount_slot_3(context):
    line_11_a = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_31",
        type="money",
    )
    line_11_b = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_32",
        type="money",
    )
    line_11_c = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_33",
        type="money",
    )
    line_11_d = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_34",
        type="money",
    )

    lp_d1 = record(
        context,
        "late_payment_date.payment_1",
        type="date",
        label="Date of 1st late estimated tax payment",
        description="Date of your first late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_a1 = record(
        context,
        "late_payment_amount.payment_1",
        type="money",
        label="Amount of 1st late estimated tax payment",
        description="Amount of your first late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_d2 = record(
        context,
        "late_payment_date.payment_2",
        type="date",
        label="Date of 2nd late estimated tax payment",
        description="Date of your second late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_a2 = record(
        context,
        "late_payment_amount.payment_2",
        type="money",
        label="Amount of 2nd late estimated tax payment",
        description="Amount of your second late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_d3 = record(
        context,
        "late_payment_date.payment_3",
        type="date",
        label="Date of 3rd late estimated tax payment",
        description="Date of your third late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_a3 = record(
        context,
        "late_payment_amount.payment_3",
        type="money",
        label="Amount of 3rd late estimated tax payment",
        description="Amount of your third late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_d4 = record(
        context,
        "late_payment_date.payment_4",
        type="date",
        label="Date of 4th late estimated tax payment",
        description="Date of your fourth late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_a4 = record(
        context,
        "late_payment_amount.payment_4",
        type="money",
        label="Amount of 4th late estimated tax payment",
        description="Amount of your fourth late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )

    table_text = embedded(
        "Late Payment/Overpayment Table (See Instructions for Lines 11 and 12.)"
    )
    amount_text = embedded("Payment Amount")
    due_a_text = embedded("May 1, 2025")
    due_b_text = embedded("June 15, 2025")
    due_c_text = embedded("Sept. 15, 2025")
    due_d_text = embedded("Jan. 15, 2026")
    inst_ov = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "For\npurposes of applying an overpayment on Form 760C, the overpayment\nis considered a payment made on the installment date for which the\noverpayment is reported. Enter each overpayment amount on the Late\nPayment/Overpayment Table located below Line 14.",
    )
    inst_late = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "If you made any late payments, these\namounts will be taken into consideration on Line 12.",
    )

    avail_1 = line_11_a is not None and line_11_a < dollars(0)
    d1 = date("2025-05-01")
    a1 = abs(line_11_a) if avail_1 else dollars(0)
    avail_2 = line_11_b is not None and line_11_b < dollars(0)
    d2 = date("2025-06-15")
    a2 = abs(line_11_b) if avail_2 else dollars(0)
    avail_3 = line_11_c is not None and line_11_c < dollars(0)
    d3 = date("2025-09-15")
    a3 = abs(line_11_c) if avail_3 else dollars(0)
    avail_4 = line_11_d is not None and line_11_d < dollars(0)
    d4 = date("2026-01-15")
    a4 = abs(line_11_d) if avail_4 else dollars(0)
    avail_5 = lp_d1 is not None and lp_a1 is not None and lp_a1 > dollars(0)
    avail_6 = lp_d2 is not None and lp_a2 is not None and lp_a2 > dollars(0)
    avail_7 = lp_d3 is not None and lp_a3 is not None and lp_a3 > dollars(0)
    avail_8 = lp_d4 is not None and lp_a4 is not None and lp_a4 > dollars(0)

    selected_amount = None
    for _step in ("first", "second", "third"):
        pick = None
        pick_d = None
        pick_a = None
        if avail_1 and (pick_d is None or d1 < pick_d):
            pick = "p1"
            pick_d = d1
            pick_a = a1
        if avail_2 and (pick_d is None or d2 < pick_d):
            pick = "p2"
            pick_d = d2
            pick_a = a2
        if avail_3 and (pick_d is None or d3 < pick_d):
            pick = "p3"
            pick_d = d3
            pick_a = a3
        if avail_4 and (pick_d is None or d4 < pick_d):
            pick = "p4"
            pick_d = d4
            pick_a = a4
        if avail_5 and (pick_d is None or lp_d1 < pick_d):
            pick = "p5"
            pick_d = lp_d1
            pick_a = lp_a1
        if avail_6 and (pick_d is None or lp_d2 < pick_d):
            pick = "p6"
            pick_d = lp_d2
            pick_a = lp_a2
        if avail_7 and (pick_d is None or lp_d3 < pick_d):
            pick = "p7"
            pick_d = lp_d3
            pick_a = lp_a3
        if avail_8 and (pick_d is None or lp_d4 < pick_d):
            pick = "p8"
            pick_d = lp_d4
            pick_a = lp_a4
        selected_amount = pick_a
        if pick == "p1":
            avail_1 = False
        elif pick == "p2":
            avail_2 = False
        elif pick == "p3":
            avail_3 = False
        elif pick == "p4":
            avail_4 = False
        elif pick == "p5":
            avail_5 = False
        elif pick == "p6":
            avail_6 = False
        elif pick == "p7":
            avail_7 = False
        elif pick == "p8":
            avail_8 = False

    if selected_amount is None:
        return no_value(
            evidence=[
                table_text,
                amount_text,
                due_a_text,
                due_b_text,
                due_c_text,
                due_d_text,
                inst_ov,
                inst_late,
            ]
        )
    return value(
        selected_amount,
        evidence=[
            table_text,
            amount_text,
            due_a_text,
            due_b_text,
            due_c_text,
            due_d_text,
            inst_ov,
            inst_late,
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760c.page_1.field_86",
    type="money",
    mode="calculated",
    provides="late_payment_or_overpayment_amount.payment_4",
)
def late_payment_or_overpayment_amount_slot_4(context):
    line_11_a = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_31",
        type="money",
    )
    line_11_b = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_32",
        type="money",
    )
    line_11_c = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_33",
        type="money",
    )
    line_11_d = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_34",
        type="money",
    )

    lp_d1 = record(
        context,
        "late_payment_date.payment_1",
        type="date",
        label="Date of 1st late estimated tax payment",
        description="Date of your first late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_a1 = record(
        context,
        "late_payment_amount.payment_1",
        type="money",
        label="Amount of 1st late estimated tax payment",
        description="Amount of your first late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_d2 = record(
        context,
        "late_payment_date.payment_2",
        type="date",
        label="Date of 2nd late estimated tax payment",
        description="Date of your second late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_a2 = record(
        context,
        "late_payment_amount.payment_2",
        type="money",
        label="Amount of 2nd late estimated tax payment",
        description="Amount of your second late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_d3 = record(
        context,
        "late_payment_date.payment_3",
        type="date",
        label="Date of 3rd late estimated tax payment",
        description="Date of your third late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_a3 = record(
        context,
        "late_payment_amount.payment_3",
        type="money",
        label="Amount of 3rd late estimated tax payment",
        description="Amount of your third late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_d4 = record(
        context,
        "late_payment_date.payment_4",
        type="date",
        label="Date of 4th late estimated tax payment",
        description="Date of your fourth late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_a4 = record(
        context,
        "late_payment_amount.payment_4",
        type="money",
        label="Amount of 4th late estimated tax payment",
        description="Amount of your fourth late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )

    table_text = embedded(
        "Late Payment/Overpayment Table (See Instructions for Lines 11 and 12.)"
    )
    amount_text = embedded("Payment Amount")
    due_a_text = embedded("May 1, 2025")
    due_b_text = embedded("June 15, 2025")
    due_c_text = embedded("Sept. 15, 2025")
    due_d_text = embedded("Jan. 15, 2026")
    inst_ov = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "For\npurposes of applying an overpayment on Form 760C, the overpayment\nis considered a payment made on the installment date for which the\noverpayment is reported. Enter each overpayment amount on the Late\nPayment/Overpayment Table located below Line 14.",
    )
    inst_late = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "If you made any late payments, these\namounts will be taken into consideration on Line 12.",
    )

    avail_1 = line_11_a is not None and line_11_a < dollars(0)
    d1 = date("2025-05-01")
    a1 = abs(line_11_a) if avail_1 else dollars(0)
    avail_2 = line_11_b is not None and line_11_b < dollars(0)
    d2 = date("2025-06-15")
    a2 = abs(line_11_b) if avail_2 else dollars(0)
    avail_3 = line_11_c is not None and line_11_c < dollars(0)
    d3 = date("2025-09-15")
    a3 = abs(line_11_c) if avail_3 else dollars(0)
    avail_4 = line_11_d is not None and line_11_d < dollars(0)
    d4 = date("2026-01-15")
    a4 = abs(line_11_d) if avail_4 else dollars(0)
    avail_5 = lp_d1 is not None and lp_a1 is not None and lp_a1 > dollars(0)
    avail_6 = lp_d2 is not None and lp_a2 is not None and lp_a2 > dollars(0)
    avail_7 = lp_d3 is not None and lp_a3 is not None and lp_a3 > dollars(0)
    avail_8 = lp_d4 is not None and lp_a4 is not None and lp_a4 > dollars(0)

    selected_amount = None
    for _step in ("first", "second", "third", "fourth"):
        pick = None
        pick_d = None
        pick_a = None
        if avail_1 and (pick_d is None or d1 < pick_d):
            pick = "p1"
            pick_d = d1
            pick_a = a1
        if avail_2 and (pick_d is None or d2 < pick_d):
            pick = "p2"
            pick_d = d2
            pick_a = a2
        if avail_3 and (pick_d is None or d3 < pick_d):
            pick = "p3"
            pick_d = d3
            pick_a = a3
        if avail_4 and (pick_d is None or d4 < pick_d):
            pick = "p4"
            pick_d = d4
            pick_a = a4
        if avail_5 and (pick_d is None or lp_d1 < pick_d):
            pick = "p5"
            pick_d = lp_d1
            pick_a = lp_a1
        if avail_6 and (pick_d is None or lp_d2 < pick_d):
            pick = "p6"
            pick_d = lp_d2
            pick_a = lp_a2
        if avail_7 and (pick_d is None or lp_d3 < pick_d):
            pick = "p7"
            pick_d = lp_d3
            pick_a = lp_a3
        if avail_8 and (pick_d is None or lp_d4 < pick_d):
            pick = "p8"
            pick_d = lp_d4
            pick_a = lp_a4
        selected_amount = pick_a
        if pick == "p1":
            avail_1 = False
        elif pick == "p2":
            avail_2 = False
        elif pick == "p3":
            avail_3 = False
        elif pick == "p4":
            avail_4 = False
        elif pick == "p5":
            avail_5 = False
        elif pick == "p6":
            avail_6 = False
        elif pick == "p7":
            avail_7 = False
        elif pick == "p8":
            avail_8 = False

    if selected_amount is None:
        return no_value(
            evidence=[
                table_text,
                amount_text,
                due_a_text,
                due_b_text,
                due_c_text,
                due_d_text,
                inst_ov,
                inst_late,
            ]
        )
    return value(
        selected_amount,
        evidence=[
            table_text,
            amount_text,
            due_a_text,
            due_b_text,
            due_c_text,
            due_d_text,
            inst_ov,
            inst_late,
        ],
    )

@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_1",
    type="money",
    mode="calculated",
    provides="total_amount_paid_and_withheld_through_installment_date_period_1",
)
def total_paid_and_withheld_line_15_col_a(context):
    form_line = embedded(
        "15.\tTotal Amount Paid and Withheld From January 1, 2025 Through the"
    )
    form_cont = embedded("Installment Date Indicated")
    col_date = embedded("May 1, 2025")
    inst_gate = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "Line 14 - Subtract Line 13 from Line 7. If the total of the underpayments\n\non Line 14, Columns A through D, is $150 or less, stop here. You do\nnot owe the addition to tax.",
    )
    inst_line_15 = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0008",
        "Line 15 - Enter the total amount paid and/or withheld as of each installment\n\ndate. Estimated payments should be applied as follows:\nIf Payment Is Made\nApply to Installment Date\nOn or before May 1...............................................May 1",
    )

    l14_a = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_75",
        type="money",
        blank="zero",
    )
    l14_b = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_76",
        type="money",
        blank="zero",
    )
    l14_c = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_77",
        type="money",
        blank="zero",
    )
    l14_d = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_78",
        type="money",
        blank="zero",
    )
    total_underpayment = (
        max(l14_a, dollars(0))
        + max(l14_b, dollars(0))
        + max(l14_c, dollars(0))
        + max(l14_d, dollars(0))
    )
    if total_underpayment <= dollars(150):
        return no_value(evidence=[form_line, form_cont, col_date, inst_gate])

    line_8_a = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_19",
        type="money",
        blank="zero",
    )
    line_9_a = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_23",
        type="money",
        blank="zero",
    )
    line_10_a = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_27",
        type="money",
        blank="zero",
    )

    lp_d1 = record(
        context,
        "late_payment_date.payment_1",
        type="date",
        label="Date of 1st late estimated tax payment",
        description="Date of your first late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_a1 = record(
        context,
        "late_payment_amount.payment_1",
        type="money",
        label="Amount of 1st late estimated tax payment",
        description="Amount of your first late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_d2 = record(
        context,
        "late_payment_date.payment_2",
        type="date",
        label="Date of 2nd late estimated tax payment",
        description="Date of your second late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_a2 = record(
        context,
        "late_payment_amount.payment_2",
        type="money",
        label="Amount of 2nd late estimated tax payment",
        description="Amount of your second late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_d3 = record(
        context,
        "late_payment_date.payment_3",
        type="date",
        label="Date of 3rd late estimated tax payment",
        description="Date of your third late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_a3 = record(
        context,
        "late_payment_amount.payment_3",
        type="money",
        label="Amount of 3rd late estimated tax payment",
        description="Amount of your third late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_d4 = record(
        context,
        "late_payment_date.payment_4",
        type="date",
        label="Date of 4th late estimated tax payment",
        description="Date of your fourth late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_a4 = record(
        context,
        "late_payment_amount.payment_4",
        type="money",
        label="Amount of 4th late estimated tax payment",
        description="Amount of your fourth late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )

    due_date = date("2025-05-01")
    total = line_8_a + line_9_a + line_10_a
    if lp_d1 is not None and lp_a1 is not None and lp_a1 > dollars(0) and lp_d1 <= due_date:
        total = total + lp_a1
    if lp_d2 is not None and lp_a2 is not None and lp_a2 > dollars(0) and lp_d2 <= due_date:
        total = total + lp_a2
    if lp_d3 is not None and lp_a3 is not None and lp_a3 > dollars(0) and lp_d3 <= due_date:
        total = total + lp_a3
    if lp_d4 is not None and lp_a4 is not None and lp_a4 > dollars(0) and lp_d4 <= due_date:
        total = total + lp_a4

    return value(
        total,
        evidence=[form_line, form_cont, col_date, inst_gate, inst_line_15],
    )


@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_2",
    type="money",
    mode="calculated",
    provides="total_amount_paid_and_withheld_through_installment_date_period_2",
)
def total_paid_and_withheld_line_15_col_b(context):
    form_line = embedded(
        "15.\tTotal Amount Paid and Withheld From January 1, 2025 Through the"
    )
    form_cont = embedded("Installment Date Indicated")
    col_date = embedded("June 15, 2025")
    inst_gate = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "Line 14 - Subtract Line 13 from Line 7. If the total of the underpayments\n\non Line 14, Columns A through D, is $150 or less, stop here. You do\nnot owe the addition to tax.",
    )
    inst_line_15 = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0008",
        "Line 15 - Enter the total amount paid and/or withheld as of each installment\n\ndate. Estimated payments should be applied as follows:\nIf Payment Is Made\nApply to Installment Date\nOn or before May 1...............................................May 1\nBetween May 2 and June 15................................June 15",
    )

    l14_a = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_75",
        type="money",
        blank="zero",
    )
    l14_b = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_76",
        type="money",
        blank="zero",
    )
    l14_c = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_77",
        type="money",
        blank="zero",
    )
    l14_d = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_78",
        type="money",
        blank="zero",
    )
    total_underpayment = (
        max(l14_a, dollars(0))
        + max(l14_b, dollars(0))
        + max(l14_c, dollars(0))
        + max(l14_d, dollars(0))
    )
    if total_underpayment <= dollars(150):
        return no_value(evidence=[form_line, form_cont, col_date, inst_gate])

    line_8_a = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_19",
        type="money",
        blank="zero",
    )
    line_8_b = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_20",
        type="money",
        blank="zero",
    )
    line_9_a = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_23",
        type="money",
        blank="zero",
    )
    line_9_b = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_24",
        type="money",
        blank="zero",
    )
    line_10_a = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_27",
        type="money",
        blank="zero",
    )
    line_10_b = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_28",
        type="money",
        blank="zero",
    )

    lp_d1 = record(
        context,
        "late_payment_date.payment_1",
        type="date",
        label="Date of 1st late estimated tax payment",
        description="Date of your first late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_a1 = record(
        context,
        "late_payment_amount.payment_1",
        type="money",
        label="Amount of 1st late estimated tax payment",
        description="Amount of your first late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_d2 = record(
        context,
        "late_payment_date.payment_2",
        type="date",
        label="Date of 2nd late estimated tax payment",
        description="Date of your second late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_a2 = record(
        context,
        "late_payment_amount.payment_2",
        type="money",
        label="Amount of 2nd late estimated tax payment",
        description="Amount of your second late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_d3 = record(
        context,
        "late_payment_date.payment_3",
        type="date",
        label="Date of 3rd late estimated tax payment",
        description="Date of your third late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_a3 = record(
        context,
        "late_payment_amount.payment_3",
        type="money",
        label="Amount of 3rd late estimated tax payment",
        description="Amount of your third late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_d4 = record(
        context,
        "late_payment_date.payment_4",
        type="date",
        label="Date of 4th late estimated tax payment",
        description="Date of your fourth late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_a4 = record(
        context,
        "late_payment_amount.payment_4",
        type="money",
        label="Amount of 4th late estimated tax payment",
        description="Amount of your fourth late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )

    due_date = date("2025-06-15")
    total = line_8_a + line_8_b + line_9_a + line_9_b + line_10_a + line_10_b
    if lp_d1 is not None and lp_a1 is not None and lp_a1 > dollars(0) and lp_d1 <= due_date:
        total = total + lp_a1
    if lp_d2 is not None and lp_a2 is not None and lp_a2 > dollars(0) and lp_d2 <= due_date:
        total = total + lp_a2
    if lp_d3 is not None and lp_a3 is not None and lp_a3 > dollars(0) and lp_d3 <= due_date:
        total = total + lp_a3
    if lp_d4 is not None and lp_a4 is not None and lp_a4 > dollars(0) and lp_d4 <= due_date:
        total = total + lp_a4

    return value(
        total,
        evidence=[form_line, form_cont, col_date, inst_gate, inst_line_15],
    )


@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_3",
    type="money",
    mode="calculated",
    provides="total_amount_paid_and_withheld_through_installment_date_period_3",
)
def total_paid_and_withheld_line_15_col_c(context):
    form_line = embedded(
        "15.\tTotal Amount Paid and Withheld From January 1, 2025 Through the"
    )
    form_cont = embedded("Installment Date Indicated")
    col_date = embedded("Sept. 15, 2025")
    inst_gate = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "Line 14 - Subtract Line 13 from Line 7. If the total of the underpayments\n\non Line 14, Columns A through D, is $150 or less, stop here. You do\nnot owe the addition to tax.",
    )
    inst_line_15 = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0008",
        "Line 15 - Enter the total amount paid and/or withheld as of each installment\n\ndate. Estimated payments should be applied as follows:\nIf Payment Is Made\nApply to Installment Date\nOn or before May 1...............................................May 1\nBetween May 2 and June 15................................June 15\nBetween June 16 and September 15..........September 15",
    )

    l14_a = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_75",
        type="money",
        blank="zero",
    )
    l14_b = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_76",
        type="money",
        blank="zero",
    )
    l14_c = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_77",
        type="money",
        blank="zero",
    )
    l14_d = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_78",
        type="money",
        blank="zero",
    )
    total_underpayment = (
        max(l14_a, dollars(0))
        + max(l14_b, dollars(0))
        + max(l14_c, dollars(0))
        + max(l14_d, dollars(0))
    )
    if total_underpayment <= dollars(150):
        return no_value(evidence=[form_line, form_cont, col_date, inst_gate])

    line_8_a = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_19",
        type="money",
        blank="zero",
    )
    line_8_b = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_20",
        type="money",
        blank="zero",
    )
    line_8_c = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_21",
        type="money",
        blank="zero",
    )
    line_9_a = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_23",
        type="money",
        blank="zero",
    )
    line_9_b = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_24",
        type="money",
        blank="zero",
    )
    line_9_c = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_25",
        type="money",
        blank="zero",
    )
    line_10_a = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_27",
        type="money",
        blank="zero",
    )
    line_10_b = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_28",
        type="money",
        blank="zero",
    )
    line_10_c = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_29",
        type="money",
        blank="zero",
    )

    lp_d1 = record(
        context,
        "late_payment_date.payment_1",
        type="date",
        label="Date of 1st late estimated tax payment",
        description="Date of your first late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_a1 = record(
        context,
        "late_payment_amount.payment_1",
        type="money",
        label="Amount of 1st late estimated tax payment",
        description="Amount of your first late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_d2 = record(
        context,
        "late_payment_date.payment_2",
        type="date",
        label="Date of 2nd late estimated tax payment",
        description="Date of your second late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_a2 = record(
        context,
        "late_payment_amount.payment_2",
        type="money",
        label="Amount of 2nd late estimated tax payment",
        description="Amount of your second late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_d3 = record(
        context,
        "late_payment_date.payment_3",
        type="date",
        label="Date of 3rd late estimated tax payment",
        description="Date of your third late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_a3 = record(
        context,
        "late_payment_amount.payment_3",
        type="money",
        label="Amount of 3rd late estimated tax payment",
        description="Amount of your third late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_d4 = record(
        context,
        "late_payment_date.payment_4",
        type="date",
        label="Date of 4th late estimated tax payment",
        description="Date of your fourth late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_a4 = record(
        context,
        "late_payment_amount.payment_4",
        type="money",
        label="Amount of 4th late estimated tax payment",
        description="Amount of your fourth late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )

    due_date = date("2025-09-15")
    total = (
        line_8_a
        + line_8_b
        + line_8_c
        + line_9_a
        + line_9_b
        + line_9_c
        + line_10_a
        + line_10_b
        + line_10_c
    )
    if lp_d1 is not None and lp_a1 is not None and lp_a1 > dollars(0) and lp_d1 <= due_date:
        total = total + lp_a1
    if lp_d2 is not None and lp_a2 is not None and lp_a2 > dollars(0) and lp_d2 <= due_date:
        total = total + lp_a2
    if lp_d3 is not None and lp_a3 is not None and lp_a3 > dollars(0) and lp_d3 <= due_date:
        total = total + lp_a3
    if lp_d4 is not None and lp_a4 is not None and lp_a4 > dollars(0) and lp_d4 <= due_date:
        total = total + lp_a4

    return value(
        total,
        evidence=[form_line, form_cont, col_date, inst_gate, inst_line_15],
    )


@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_4",
    type="money",
    mode="calculated",
    provides="total_amount_paid_and_withheld_through_installment_date_period_4",
)
def total_paid_and_withheld_line_15_col_d(context):
    form_line = embedded(
        "15.\tTotal Amount Paid and Withheld From January 1, 2025 Through the"
    )
    form_cont = embedded("Installment Date Indicated")
    col_date = embedded("Jan. 15, 2026")
    inst_gate = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "Line 14 - Subtract Line 13 from Line 7. If the total of the underpayments\n\non Line 14, Columns A through D, is $150 or less, stop here. You do\nnot owe the addition to tax.",
    )
    inst_line_15 = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0008",
        "Line 15 - Enter the total amount paid and/or withheld as of each installment\n\ndate. Estimated payments should be applied as follows:\nIf Payment Is Made\nApply to Installment Date\nOn or before May 1...............................................May 1\nBetween May 2 and June 15................................June 15\nBetween June 16 and September 15..........September 15\nBetween September 16 and January 15..........January 15",
    )

    l14_a = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_75",
        type="money",
        blank="zero",
    )
    l14_b = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_76",
        type="money",
        blank="zero",
    )
    l14_c = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_77",
        type="money",
        blank="zero",
    )
    l14_d = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_78",
        type="money",
        blank="zero",
    )
    total_underpayment = (
        max(l14_a, dollars(0))
        + max(l14_b, dollars(0))
        + max(l14_c, dollars(0))
        + max(l14_d, dollars(0))
    )
    if total_underpayment <= dollars(150):
        return no_value(evidence=[form_line, form_cont, col_date, inst_gate])

    line_8_a = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_19",
        type="money",
        blank="zero",
    )
    line_8_b = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_20",
        type="money",
        blank="zero",
    )
    line_8_c = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_21",
        type="money",
        blank="zero",
    )
    line_8_d = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_22",
        type="money",
        blank="zero",
    )
    line_9_a = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_23",
        type="money",
        blank="zero",
    )
    line_9_b = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_24",
        type="money",
        blank="zero",
    )
    line_9_c = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_25",
        type="money",
        blank="zero",
    )
    line_9_d = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_26",
        type="money",
        blank="zero",
    )
    line_10_a = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_27",
        type="money",
        blank="zero",
    )
    line_10_b = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_28",
        type="money",
        blank="zero",
    )
    line_10_c = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_29",
        type="money",
        blank="zero",
    )
    line_10_d = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_30",
        type="money",
        blank="zero",
    )

    lp_d1 = record(
        context,
        "late_payment_date.payment_1",
        type="date",
        label="Date of 1st late estimated tax payment",
        description="Date of your first late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_a1 = record(
        context,
        "late_payment_amount.payment_1",
        type="money",
        label="Amount of 1st late estimated tax payment",
        description="Amount of your first late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_d2 = record(
        context,
        "late_payment_date.payment_2",
        type="date",
        label="Date of 2nd late estimated tax payment",
        description="Date of your second late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_a2 = record(
        context,
        "late_payment_amount.payment_2",
        type="money",
        label="Amount of 2nd late estimated tax payment",
        description="Amount of your second late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_d3 = record(
        context,
        "late_payment_date.payment_3",
        type="date",
        label="Date of 3rd late estimated tax payment",
        description="Date of your third late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_a3 = record(
        context,
        "late_payment_amount.payment_3",
        type="money",
        label="Amount of 3rd late estimated tax payment",
        description="Amount of your third late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_d4 = record(
        context,
        "late_payment_date.payment_4",
        type="date",
        label="Date of 4th late estimated tax payment",
        description="Date of your fourth late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )
    lp_a4 = record(
        context,
        "late_payment_amount.payment_4",
        type="money",
        label="Amount of 4th late estimated tax payment",
        description="Amount of your fourth late estimated tax payment from your payment records (do not include timely payments reported on Line 10 or overpayments computed on Line 11).",
    )

    due_date = date("2026-01-15")
    total = (
        line_8_a
        + line_8_b
        + line_8_c
        + line_8_d
        + line_9_a
        + line_9_b
        + line_9_c
        + line_9_d
        + line_10_a
        + line_10_b
        + line_10_c
        + line_10_d
    )
    if lp_d1 is not None and lp_a1 is not None and lp_a1 > dollars(0) and lp_d1 <= due_date:
        total = total + lp_a1
    if lp_d2 is not None and lp_a2 is not None and lp_a2 > dollars(0) and lp_d2 <= due_date:
        total = total + lp_a2
    if lp_d3 is not None and lp_a3 is not None and lp_a3 > dollars(0) and lp_d3 <= due_date:
        total = total + lp_a3
    if lp_d4 is not None and lp_a4 is not None and lp_a4 > dollars(0) and lp_d4 <= due_date:
        total = total + lp_a4

    return value(
        total,
        evidence=[form_line, form_cont, col_date, inst_gate, inst_line_15],
    )

@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_5",
    type="money",
    mode="calculated",
    provides="form_760c_exception_1_prior_year_tax",
)
def exception_1_prior_year_tax_line_16(context):
    form_label = embedded("Exception 1: Prior Year's Tax")
    col_label = embedded("100% of 2024 Tax")
    stop_inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "Line 14 - Subtract Line 13 from Line 7. If the total of the underpayments\n\non Line 14, Columns A through D, is $150 or less, stop here. You do\nnot owe the addition to tax. Enclose Form 760C with your return.",
    )
    elig_inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0008",
        "Line 16 - Exception 1: Prior Year’s Tax - This exception applies if your\n\n2025 payments on Line 15 equal or exceed your 2024 income tax\nliability for each installment period. Your 2024 Virginia income tax\nreturn must have covered a full (twelve month) taxable year, and must\nhave reflected an income tax liability.",
    )
    worksheet_inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0009",
        "3. 2024 Tax Liability: Subtract Line 2 from Line 1.\nEnter here and on Form 760C, Line 16...........",
    )

    line_14_a = field(context, "va.source_documents.2025_form_760c.page_1.field_75", type="money", blank="zero")
    line_14_b = field(context, "va.source_documents.2025_form_760c.page_1.field_76", type="money", blank="zero")
    line_14_c = field(context, "va.source_documents.2025_form_760c.page_1.field_77", type="money", blank="zero")
    line_14_d = field(context, "va.source_documents.2025_form_760c.page_1.field_78", type="money", blank="zero")
    total_underpayments = (
        max(line_14_a, dollars(0))
        + max(line_14_b, dollars(0))
        + max(line_14_c, dollars(0))
        + max(line_14_d, dollars(0))
    )
    if total_underpayments <= dollars(150):
        return no_value(evidence=[form_label, col_label, stop_inst])

    line_3 = field(context, "va.source_documents.2025_form_760c.page_1.field_12", type="money")
    if line_3 is None or line_3 <= dollars(0):
        return no_value(evidence=[form_label, col_label, stop_inst, elig_inst, worksheet_inst])

    covered_full_year = fact(
        context,
        "prior_year_return_covered_full_12_month_year",
        type="boolean",
        label="Did your 2024 Virginia income tax return cover a full 12-month taxable year?",
        description="Exception 1 applies only if your 2024 Virginia income tax return covered a full twelve-month taxable year and reflected an income tax liability.",
    )
    if covered_full_year is True:
        return value(line_3, evidence=[form_label, col_label, stop_inst, elig_inst, worksheet_inst])
    return no_value(evidence=[form_label, col_label, stop_inst, elig_inst, worksheet_inst])


@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_6",
    type="money",
    mode="calculated",
    provides="exception_1_installment_amount_period_1",
)
def exception_1_installment_amount_line_16_column_a(context):
    prior_year_tax = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_5",
        type="money",
    )
    form_label = embedded("16.\tException 1: Prior Year's Tax")
    mult_label = embedded("(Multiply the 2024 tax by the percentage in each col.)")
    pct_label = embedded("25%")
    inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0010",
        "After completing the Exception 1 worksheet, enter the results in the\nappropriate columns on Line 16.",
    )
    if prior_year_tax is None:
        return no_value(evidence=[form_label, mult_label, pct_label, inst])
    return value(round_cents(prior_year_tax * 0.25), evidence=[form_label, mult_label, pct_label, inst])


@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_7",
    type="money",
    mode="calculated",
    provides="exception_1_installment_amount_period_2",
)
def exception_1_installment_amount_line_16_column_b(context):
    prior_year_tax = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_5",
        type="money",
    )
    form_label = embedded("16.\tException 1: Prior Year's Tax")
    mult_label = embedded("(Multiply the 2024 tax by the percentage in each col.)")
    pct_label = embedded("50%")
    inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0010",
        "After completing the Exception 1 worksheet, enter the results in the\nappropriate columns on Line 16.",
    )
    if prior_year_tax is None:
        return no_value(evidence=[form_label, mult_label, pct_label, inst])
    return value(round_cents(prior_year_tax * 0.50), evidence=[form_label, mult_label, pct_label, inst])


@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_8",
    type="money",
    mode="calculated",
    provides="exception_1_installment_amount_period_3",
)
def exception_1_installment_amount_line_16_column_c(context):
    prior_year_tax = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_5",
        type="money",
    )
    form_label = embedded("16.\tException 1: Prior Year's Tax")
    mult_label = embedded("(Multiply the 2024 tax by the percentage in each col.)")
    pct_label = embedded("75%")
    inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0010",
        "After completing the Exception 1 worksheet, enter the results in the\nappropriate columns on Line 16.",
    )
    if prior_year_tax is None:
        return no_value(evidence=[form_label, mult_label, pct_label, inst])
    return value(round_cents(prior_year_tax * 0.75), evidence=[form_label, mult_label, pct_label, inst])


@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_9",
    type="money",
    mode="calculated",
    provides="exception_1_installment_amount_period_4",
)
def exception_1_installment_amount_line_16_column_d(context):
    prior_year_tax = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_5",
        type="money",
    )
    form_label = embedded("16.\tException 1: Prior Year's Tax")
    mult_label = embedded("(Multiply the 2024 tax by the percentage in each col.)")
    pct_label = embedded("100%")
    inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0010",
        "After completing the Exception 1 worksheet, enter the results in the\nappropriate columns on Line 16.",
    )
    if prior_year_tax is None:
        return no_value(evidence=[form_label, mult_label, pct_label, inst])
    return value(prior_year_tax, evidence=[form_label, mult_label, pct_label, inst])

@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_10",
    type="money",
    mode="calculated",
    provides="exception_2_tax_on_prior_year_income",
)
def exception_2_tax_on_prior_year_income_line_17(context):
    form_label = embedded("Exception 2: Tax on Prior Year's Income Using the")
    rates_label = embedded("2025 Rates and Exemptions")
    col_label = embedded("100% of Tax")
    stop_inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "Line 14 - Subtract Line 13 from Line 7. If the total of the underpayments\n\non Line 14, Columns A through D, is $150 or less, stop here. You do\nnot owe the addition to tax. Enclose Form 760C with your return.",
    )
    proceed_inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0010",
        "If you did not meet the exception for every period in which\nyou reported an underpayment, proceed to Exception 2, Line 17.",
    )
    elig_inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0010",
        "Line 17 - Exception 2: Tax on Prior Year’s Income Using 2025 Rates\n\nand Exemptions - This exception applies if your withholding and/\nor timely estimated tax payments for the 2025 taxable year equal or\nexceed an amount that would have been due by recomputing your tax\nfor the 2024 taxable year based on the facts shown on your return for,\nand the law applicable to, that taxable year, but using 2025 rates and\npersonal exemptions.",
    )
    worksheet_inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0011",
        "1. 2024 Virginia adjusted gross income...............\n2. 2024 deductions (Form 760, Lines 10 or 11 and\n13, 760PY, Lines 11 or 12 and 14 or 763, Lines\n10 or 11 and 13; or Form 770, enter 0)............\n\n3. 2025 personal exemptions (Form 760, Line 12;\nForm 760PY, Line 13; Form 763, Line 12; or\nForm 770, enter 0)...........................................\n4. Taxable Income - Subtract Lines 2 and 3 from\nLine 1...............................................................\n\n5. Virginia Tax - Enter the tax computed on Line 4.\n6. Total 2024 Spouse Tax Adjustment and credits\nallowed............................................................\n7. Exception 2 Tax - Subtract Line 6 from Line 5.\nEnter here and on Form 760C, Line 17...........",
    )

    line_14_a = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_75",
        type="money",
        blank="zero",
    )
    line_14_b = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_76",
        type="money",
        blank="zero",
    )
    line_14_c = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_77",
        type="money",
        blank="zero",
    )
    line_14_d = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_78",
        type="money",
        blank="zero",
    )
    total_underpayments = (
        max(line_14_a, dollars(0))
        + max(line_14_b, dollars(0))
        + max(line_14_c, dollars(0))
        + max(line_14_d, dollars(0))
    )
    if total_underpayments <= dollars(150):
        return no_value(evidence=[form_label, rates_label, col_label, stop_inst])

    line_15_a = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_1",
        type="money",
    )
    line_15_b = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_2",
        type="money",
    )
    line_15_c = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_3",
        type="money",
    )
    line_15_d = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_4",
        type="money",
    )
    line_16_a = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_6",
        type="money",
    )
    line_16_b = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_7",
        type="money",
    )
    line_16_c = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_8",
        type="money",
    )
    line_16_d = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_9",
        type="money",
    )

    met_exc1_a = (line_14_a <= dollars(0)) or (
        line_15_a is not None and line_16_a is not None and line_15_a >= line_16_a
    )
    met_exc1_b = (line_14_b <= dollars(0)) or (
        line_15_b is not None and line_16_b is not None and line_15_b >= line_16_b
    )
    met_exc1_c = (line_14_c <= dollars(0)) or (
        line_15_c is not None and line_16_c is not None and line_15_c >= line_16_c
    )
    met_exc1_d = (line_14_d <= dollars(0)) or (
        line_15_d is not None and line_16_d is not None and line_15_d >= line_16_d
    )
    if met_exc1_a and met_exc1_b and met_exc1_c and met_exc1_d:
        return no_value(
            evidence=[form_label, rates_label, col_label, stop_inst, proceed_inst]
        )

    prior_year_vagi = fact(
        context,
        "prior_year_virginia_adjusted_gross_income",
        type="money",
        label="2024 Virginia adjusted gross income",
        description="Your 2024 Virginia adjusted gross income (VAGI) for the Form 760C Exception 2 Worksheet, Line 1.",
    )
    if prior_year_vagi is None:
        return no_value(
            evidence=[
                form_label,
                rates_label,
                col_label,
                stop_inst,
                proceed_inst,
                elig_inst,
                worksheet_inst,
            ]
        )

    prior_year_deductions_input = fact(
        context,
        "prior_year_deductions",
        type="money",
        label="2024 Virginia deductions",
        description="2024 deductions from 2024 Form 760 Lines 10 or 11 and 13, Form 760PY Lines 11 or 12 and 14, or Form 763 Lines 10 or 11 and 13 (enter 0 for Form 770).",
    )
    prior_year_deductions = (
        prior_year_deductions_input
        if prior_year_deductions_input is not None
        else dollars(0)
    )

    exemptions_760 = semantic_value(context, "exemptions_total_amount", type="money")
    exemptions_760py_primary = semantic_value(
        context,
        "prorated_exemptions.prorated_exemption_amount",
        type="money",
        blank="zero",
    )
    exemptions_760py_spouse = semantic_value(
        context,
        "spouse.prorated_exemptions.prorated_exemption_amount",
        type="money",
        blank="zero",
    )
    exemptions_763 = semantic_value(
        context, "personal_exemptions_total_amount", type="money"
    )
    part_year_tax = semantic_value(context, "total_tax", type="money")
    if exemptions_760 is not None:
        personal_exemptions_2025 = exemptions_760
    elif part_year_tax is not None:
        personal_exemptions_2025 = exemptions_760py_primary + exemptions_760py_spouse
    elif exemptions_763 is not None:
        personal_exemptions_2025 = exemptions_763
    else:
        personal_exemptions_2025 = exemptions_760py_primary + exemptions_760py_spouse

    taxable_income = max(
        prior_year_vagi - prior_year_deductions - personal_exemptions_2025,
        dollars(0),
    )

    filing_status = choice(
        context,
        "filing_status",
        label="Virginia filing status",
        description="Filing status used to determine the 2025 Virginia filing threshold ($11,950 or $23,900 per 2025 Form 760 Instructions).",
        options={
            "single": "Single",
            "married_filing_jointly": "Married Filing Jointly",
            "married_filing_separately": "Married Filing Separately",
            "married_filing_combined": "Married Filing Separately on a Combined Return",
            "married_spouse_no_income": "Married, spouse has no income (Form 763 Filing Status 3)",
        },
    )
    nonresident_tax = semantic_value(context, "nonresident_income_tax", type="money")
    is_joint_or_combined = filing_status in ("married_filing_jointly", "2") or (
        filing_status in ("married_filing_combined", "4")
        and nonresident_tax is None
    )
    filing_threshold = dollars(23900) if is_joint_or_combined else dollars(11950)

    if prior_year_vagi < filing_threshold or taxable_income <= dollars(0):
        virginia_tax = dollars(0)
    elif taxable_income <= dollars(3000):
        virginia_tax = taxable_income * 0.02
    elif taxable_income <= dollars(5000):
        virginia_tax = dollars(60) + (taxable_income - dollars(3000)) * 0.03
    elif taxable_income <= dollars(17000):
        virginia_tax = dollars(120) + (taxable_income - dollars(5000)) * 0.05
    else:
        virginia_tax = dollars(720) + (taxable_income - dollars(17000)) * 0.0575

    prior_year_sta_and_credits_input = fact(
        context,
        "prior_year_spouse_tax_adjustment_and_credits",
        type="money",
        label="Total 2024 Spouse Tax Adjustment and credits allowed",
        description="Total 2024 Spouse Tax Adjustment and tax credits allowed on your 2024 Virginia return (Form 760C Exception 2 Worksheet, Line 6).",
    )
    prior_year_sta_and_credits = (
        prior_year_sta_and_credits_input
        if prior_year_sta_and_credits_input is not None
        else dollars(0)
    )

    exception_2_tax = max(virginia_tax - prior_year_sta_and_credits, dollars(0))
    return value(
        round_cents(exception_2_tax),
        evidence=[
            form_label,
            rates_label,
            col_label,
            stop_inst,
            proceed_inst,
            elig_inst,
            worksheet_inst,
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_11",
    type="money",
    mode="calculated",
    provides="exception_2_installment_amount_period_1",
)
def exception_2_installment_amount_line_17_column_a(context):
    exception_2_tax = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_10",
        type="money",
    )
    form_label = embedded(
        "17.\tException 2: Tax on Prior Year's Income Using the 100% of Tax\t25%\t50%\t75%\t100%"
    )
    rates_label = embedded("2025 Rates and Exemptions")
    mult_label = embedded("(Multiply the 2024 tax by the percentage in each col.)")
    pct_label = embedded("25%")
    inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0012",
        "After completing the Exception 2 Worksheet, enter the results in\nthe appropriate columns on Line 17.",
    )
    if exception_2_tax is None:
        return no_value(
            evidence=[form_label, rates_label, mult_label, pct_label, inst]
        )
    return value(
        round_cents(exception_2_tax * 0.25),
        evidence=[form_label, rates_label, mult_label, pct_label, inst],
    )


@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_12",
    type="money",
    mode="calculated",
    provides="exception_2_installment_amount_period_2",
)
def exception_2_installment_amount_line_17_column_b(context):
    exception_2_tax = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_10",
        type="money",
    )
    form_label = embedded(
        "17.\tException 2: Tax on Prior Year's Income Using the 100% of Tax\t25%\t50%\t75%\t100%"
    )
    rates_label = embedded("2025 Rates and Exemptions")
    mult_label = embedded("(Multiply the 2024 tax by the percentage in each col.)")
    pct_label = embedded("50%")
    inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0012",
        "After completing the Exception 2 Worksheet, enter the results in\nthe appropriate columns on Line 17.",
    )
    if exception_2_tax is None:
        return no_value(
            evidence=[form_label, rates_label, mult_label, pct_label, inst]
        )
    return value(
        round_cents(exception_2_tax * 0.50),
        evidence=[form_label, rates_label, mult_label, pct_label, inst],
    )


@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_13",
    type="money",
    mode="calculated",
    provides="exception_2_installment_amount_period_3",
)
def exception_2_installment_amount_line_17_column_c(context):
    exception_2_tax = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_10",
        type="money",
    )
    form_label = embedded(
        "17.\tException 2: Tax on Prior Year's Income Using the 100% of Tax\t25%\t50%\t75%\t100%"
    )
    rates_label = embedded("2025 Rates and Exemptions")
    mult_label = embedded("(Multiply the 2024 tax by the percentage in each col.)")
    pct_label = embedded("75%")
    inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0012",
        "After completing the Exception 2 Worksheet, enter the results in\nthe appropriate columns on Line 17.",
    )
    if exception_2_tax is None:
        return no_value(
            evidence=[form_label, rates_label, mult_label, pct_label, inst]
        )
    return value(
        round_cents(exception_2_tax * 0.75),
        evidence=[form_label, rates_label, mult_label, pct_label, inst],
    )


@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_14",
    type="money",
    mode="calculated",
    provides="exception_2_installment_amount_period_4",
)
def exception_2_installment_amount_line_17_column_d(context):
    exception_2_tax = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_10",
        type="money",
    )
    form_label = embedded(
        "17.\tException 2: Tax on Prior Year's Income Using the 100% of Tax\t25%\t50%\t75%\t100%"
    )
    rates_label = embedded("2025 Rates and Exemptions")
    mult_label = embedded("(Multiply the 2024 tax by the percentage in each col.)")
    pct_label = embedded("100%")
    inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0012",
        "After completing the Exception 2 Worksheet, enter the results in\nthe appropriate columns on Line 17.",
    )
    if exception_2_tax is None:
        return no_value(
            evidence=[form_label, rates_label, mult_label, pct_label, inst]
        )
    return value(
        exception_2_tax,
        evidence=[form_label, rates_label, mult_label, pct_label, inst],
    )

@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_15",
    type="money",
    mode="calculated",
    provides="annualized_virginia_adjusted_gross_income_period_1",
)
def annualized_vagi_line_18a_column_a(context):
    vagi_period = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_36",
        type="money",
    )
    line_label = embedded(
        "a. Annualized Virginia Adjusted Gross Income (VAGI) for Each Period"
    )
    factor_label = embedded(
        "Lines 18a, b and c: April 30 column: Multiply the actual\tamount for the\tperiod ended April 30,\t2025, by 3."
    )
    inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0012",
        "\"Annualized income\" means the actual income received for the first\nfour, five and eight months of the taxable year (three, four and seven\nmonths for estates and trusts), multiplied by the factors shown above\nLine 18 to arrive at the amount that would have been your taxable\nincome if your income had remained constant during the year.",
    )
    if vagi_period is None:
        return no_value(evidence=[line_label, factor_label, inst])
    return value(vagi_period * 3, evidence=[line_label, factor_label, inst])


@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_16",
    type="money",
    mode="calculated",
    provides="annualized_virginia_adjusted_gross_income_period_2",
)
def annualized_vagi_line_18a_column_b(context):
    vagi_period = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_37",
        type="money",
    )
    line_label = embedded(
        "a. Annualized Virginia Adjusted Gross Income (VAGI) for Each Period"
    )
    factor_label = embedded(
        "May 31 column: Multiply the actual\tamount for the\tperiod ended May 31,\t2025, by 2.4."
    )
    inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0012",
        "\"Annualized income\" means the actual income received for the first\nfour, five and eight months of the taxable year (three, four and seven\nmonths for estates and trusts), multiplied by the factors shown above\nLine 18 to arrive at the amount that would have been your taxable\nincome if your income had remained constant during the year.",
    )
    if vagi_period is None:
        return no_value(evidence=[line_label, factor_label, inst])
    return value(round_cents(vagi_period * 2.4), evidence=[line_label, factor_label, inst])


@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_17",
    type="money",
    mode="calculated",
    provides="annualized_virginia_adjusted_gross_income_period_3",
)
def annualized_vagi_line_18a_column_c(context):
    vagi_period = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_38",
        type="money",
    )
    line_label = embedded(
        "a. Annualized Virginia Adjusted Gross Income (VAGI) for Each Period"
    )
    factor_label = embedded(
        "August 31 column: Multiply the actual\tamount for the\tperiod ended August\t31, 2025, by 1.5."
    )
    inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0012",
        "\"Annualized income\" means the actual income received for the first\nfour, five and eight months of the taxable year (three, four and seven\nmonths for estates and trusts), multiplied by the factors shown above\nLine 18 to arrive at the amount that would have been your taxable\nincome if your income had remained constant during the year.",
    )
    if vagi_period is None:
        return no_value(evidence=[line_label, factor_label, inst])
    return value(round_cents(vagi_period * 1.5), evidence=[line_label, factor_label, inst])


@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_18",
    type="money",
    mode="calculated",
    provides="annualized_itemized_or_standard_deduction_period_1",
)
def annualized_itemized_or_standard_deduction_line_18b_column_a(context):
    line_18a = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_15",
        type="money",
    )
    line_label = embedded(
        "b. Compute the Annualized Itemized Deductions Using the Formula"
    )
    std_label_1 = embedded(
        "Above OR Enter the Full Standard Deduction in Each Column If You"
    )
    std_label_2 = embedded("Did Not Claim Itemized Deductions")
    factor_label = embedded(
        "Lines 18a, b and c: April 30 column: Multiply the actual\tamount for the\tperiod ended April 30,\t2025, by 3."
    )
    if line_18a is None:
        return no_value(
            evidence=[line_label, std_label_1, std_label_2, factor_label]
        )

    std_760 = semantic_value(context, "standard_deduction", type="money")
    if std_760 is not None:
        return value(
            std_760,
            evidence=[line_label, std_label_1, std_label_2, factor_label],
        )

    std_py_a = semantic_value(
        context, "part_year_standard_deduction", type="money"
    )
    std_py_b = semantic_value(
        context, "spouse_standard_deduction", type="money"
    )
    if std_py_a is not None or std_py_b is not None:
        std_py_total = (std_py_a if std_py_a is not None else dollars(0)) + (
            std_py_b if std_py_b is not None else dollars(0)
        )
        return value(
            std_py_total,
            evidence=[line_label, std_label_1, std_label_2, factor_label],
        )

    std_763 = semantic_value(
        context, "nonresident_standard_deduction", type="money"
    )
    if std_763 is not None:
        return value(
            std_763,
            evidence=[line_label, std_label_1, std_label_2, factor_label],
        )

    itemized = fact(
        context,
        "period_itemized_deductions.col_a",
        type="money",
        label="Itemized deductions for period ended April 30, 2025",
        description="Actual Virginia itemized deductions for the period from January 1 to April 30, 2025 (or March 31, 2025 for estates and trusts).",
    )
    if itemized is None:
        return no_value(
            evidence=[line_label, std_label_1, std_label_2, factor_label]
        )
    return value(
        itemized * 3,
        evidence=[line_label, std_label_1, std_label_2, factor_label],
    )


@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_19",
    type="money",
    mode="calculated",
    provides="annualized_itemized_or_standard_deduction_period_2",
)
def annualized_itemized_or_standard_deduction_line_18b_column_b(context):
    line_18a = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_16",
        type="money",
    )
    line_label = embedded(
        "b. Compute the Annualized Itemized Deductions Using the Formula"
    )
    std_label_1 = embedded(
        "Above OR Enter the Full Standard Deduction in Each Column If You"
    )
    std_label_2 = embedded("Did Not Claim Itemized Deductions")
    factor_label = embedded(
        "May 31 column: Multiply the actual\tamount for the\tperiod ended May 31,\t2025, by 2.4."
    )
    if line_18a is None:
        return no_value(
            evidence=[line_label, std_label_1, std_label_2, factor_label]
        )

    std_760 = semantic_value(context, "standard_deduction", type="money")
    if std_760 is not None:
        return value(
            round_cents(std_760),
            evidence=[line_label, std_label_1, std_label_2, factor_label],
        )

    std_py_a = semantic_value(
        context, "part_year_standard_deduction", type="money"
    )
    std_py_b = semantic_value(
        context, "spouse_standard_deduction", type="money"
    )
    if std_py_a is not None or std_py_b is not None:
        std_py_total = (std_py_a if std_py_a is not None else dollars(0)) + (
            std_py_b if std_py_b is not None else dollars(0)
        )
        return value(
            round_cents(std_py_total),
            evidence=[line_label, std_label_1, std_label_2, factor_label],
        )

    std_763 = semantic_value(
        context, "nonresident_standard_deduction", type="money"
    )
    if std_763 is not None:
        return value(
            round_cents(std_763),
            evidence=[line_label, std_label_1, std_label_2, factor_label],
        )

    itemized = fact(
        context,
        "period_itemized_deductions.col_b",
        type="money",
        label="Itemized deductions for period ended May 31, 2025",
        description="Actual Virginia itemized deductions for the period from January 1 to May 31, 2025 (or April 30, 2025 for estates and trusts).",
    )
    if itemized is None:
        return no_value(
            evidence=[line_label, std_label_1, std_label_2, factor_label]
        )
    return value(
        round_cents(itemized * 2.4),
        evidence=[line_label, std_label_1, std_label_2, factor_label],
    )


@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_20",
    type="money",
    mode="calculated",
    provides="annualized_itemized_or_standard_deduction_period_3",
)
def annualized_itemized_or_standard_deduction_line_18b_column_c(context):
    line_18a = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_17",
        type="money",
    )
    line_label = embedded(
        "b. Compute the Annualized Itemized Deductions Using the Formula"
    )
    std_label_1 = embedded(
        "Above OR Enter the Full Standard Deduction in Each Column If You"
    )
    std_label_2 = embedded("Did Not Claim Itemized Deductions")
    factor_label = embedded(
        "August 31 column: Multiply the actual\tamount for the\tperiod ended August\t31, 2025, by 1.5."
    )
    if line_18a is None:
        return no_value(
            evidence=[line_label, std_label_1, std_label_2, factor_label]
        )

    std_760 = semantic_value(context, "standard_deduction", type="money")
    if std_760 is not None:
        return value(
            round_cents(std_760),
            evidence=[line_label, std_label_1, std_label_2, factor_label],
        )

    std_py_a = semantic_value(
        context, "part_year_standard_deduction", type="money"
    )
    std_py_b = semantic_value(
        context, "spouse_standard_deduction", type="money"
    )
    if std_py_a is not None or std_py_b is not None:
        std_py_total = (std_py_a if std_py_a is not None else dollars(0)) + (
            std_py_b if std_py_b is not None else dollars(0)
        )
        return value(
            round_cents(std_py_total),
            evidence=[line_label, std_label_1, std_label_2, factor_label],
        )

    std_763 = semantic_value(
        context, "nonresident_standard_deduction", type="money"
    )
    if std_763 is not None:
        return value(
            round_cents(std_763),
            evidence=[line_label, std_label_1, std_label_2, factor_label],
        )

    itemized = fact(
        context,
        "period_itemized_deductions.col_c",
        type="money",
        label="Itemized deductions for period ended August 31, 2025",
        description="Actual Virginia itemized deductions for the period from January 1 to August 31, 2025 (or July 31, 2025 for estates and trusts).",
    )
    if itemized is None:
        return no_value(
            evidence=[line_label, std_label_1, std_label_2, factor_label]
        )
    return value(
        round_cents(itemized * 1.5),
        evidence=[line_label, std_label_1, std_label_2, factor_label],
    )


@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_21",
    type="money",
    mode="calculated",
    provides="annualized_child_and_dependent_care_expenses_and_other_deductions_period_1",
)
def annualized_child_care_and_other_deductions_line_18c_column_a(context):
    deductions_period = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_42",
        type="money",
    )
    line_label = embedded(
        "c. Compute the Annualized Child and Dependent Care Expenses and"
    )
    line_cont = embedded("other deductions for Each Period")
    factor_label = embedded(
        "Lines 18a, b and c: April 30 column: Multiply the actual\tamount for the\tperiod ended April 30,\t2025, by 3."
    )
    if deductions_period is None:
        return no_value(evidence=[line_label, line_cont, factor_label])
    return value(
        deductions_period * 3, evidence=[line_label, line_cont, factor_label]
    )


@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_22",
    type="money",
    mode="calculated",
    provides="annualized_child_and_dependent_care_expenses_and_other_deductions_period_2",
)
def annualized_child_care_and_other_deductions_line_18c_column_b(context):
    deductions_period = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_43",
        type="money",
    )
    line_label = embedded(
        "c. Compute the Annualized Child and Dependent Care Expenses and"
    )
    line_cont = embedded("other deductions for Each Period")
    factor_label = embedded(
        "May 31 column: Multiply the actual\tamount for the\tperiod ended May 31,\t2025, by 2.4."
    )
    if deductions_period is None:
        return no_value(evidence=[line_label, line_cont, factor_label])
    return value(
        round_cents(deductions_period * 2.4), evidence=[line_label, line_cont, factor_label]
    )


@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_23",
    type="money",
    mode="calculated",
    provides="annualized_child_and_dependent_care_expenses_and_other_deductions_period_3",
)
def annualized_child_care_and_other_deductions_line_18c_column_c(context):
    deductions_period = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_44",
        type="money",
    )
    line_label = embedded(
        "c. Compute the Annualized Child and Dependent Care Expenses and"
    )
    line_cont = embedded("other deductions for Each Period")
    factor_label = embedded(
        "August 31 column: Multiply the actual\tamount for the\tperiod ended August\t31, 2025, by 1.5."
    )
    if deductions_period is None:
        return no_value(evidence=[line_label, line_cont, factor_label])
    return value(
        round_cents(deductions_period * 1.5), evidence=[line_label, line_cont, factor_label]
    )


@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_24",
    type="money",
    mode="copied",
)
def exemptions_claimed_line_18d_column_a(context):
    form_label = embedded(
        "d. Total Dollar Amount of Exemptions Claimed on Your Return"
    )
    stop_inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "Line 14 - Subtract Line 13 from Line 7. If the total of the underpayments\n\non Line 14, Columns A through D, is $150 or less, stop here. You do\nnot owe the addition to tax. Enclose Form 760C with your return.",
    )
    proceed_inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0012",
        "If you did not meet an exception\nfor every period in which you computed an underpayment, proceed to\nException 3.",
    )
    exc3_inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0012",
        "Complete Lines 18a through 18g - Since Exception 3 cannot be applied to\n\nthe final installment period, enter amounts for the first three installment\nperiods only.",
    )

    line_14_a = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_75",
        type="money",
        blank="zero",
    )
    line_14_b = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_76",
        type="money",
        blank="zero",
    )
    line_14_c = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_77",
        type="money",
        blank="zero",
    )
    line_14_d = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_78",
        type="money",
        blank="zero",
    )
    total_underpayments = (
        max(line_14_a, dollars(0))
        + max(line_14_b, dollars(0))
        + max(line_14_c, dollars(0))
        + max(line_14_d, dollars(0))
    )
    if total_underpayments <= dollars(150):
        return no_value(evidence=[form_label, stop_inst])

    line_15_a = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_1",
        type="money",
    )
    line_15_b = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_2",
        type="money",
    )
    line_15_c = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_3",
        type="money",
    )
    line_16_a = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_6",
        type="money",
    )
    line_16_b = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_7",
        type="money",
    )
    line_16_c = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_8",
        type="money",
    )
    line_17_a = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_11",
        type="money",
    )
    line_17_b = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_12",
        type="money",
    )
    line_17_c = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_13",
        type="money",
    )

    met_a = (line_14_a <= dollars(0)) or (
        line_15_a is not None
        and (
            (line_16_a is not None and line_15_a >= line_16_a)
            or (line_17_a is not None and line_15_a >= line_17_a)
        )
    )
    met_b = (line_14_b <= dollars(0)) or (
        line_15_b is not None
        and (
            (line_16_b is not None and line_15_b >= line_16_b)
            or (line_17_b is not None and line_15_b >= line_17_b)
        )
    )
    met_c = (line_14_c <= dollars(0)) or (
        line_15_c is not None
        and (
            (line_16_c is not None and line_15_c >= line_16_c)
            or (line_17_c is not None and line_15_c >= line_17_c)
        )
    )
    if met_a and met_b and met_c:
        return no_value(
            evidence=[form_label, stop_inst, proceed_inst, exc3_inst]
        )

    exemptions_760 = semantic_value(
        context, "exemptions_total_amount", type="money"
    )
    if exemptions_760 is not None:
        return value(
            exemptions_760,
            evidence=[form_label, stop_inst, proceed_inst, exc3_inst],
        )

    exemptions_760py_primary = semantic_value(
        context, "prorated_exemptions.prorated_exemption_amount", type="money"
    )
    if exemptions_760py_primary is not None:
        exemptions_760py_spouse = semantic_value(
            context,
            "spouse.prorated_exemptions.prorated_exemption_amount",
            type="money",
            blank="zero",
        )
        return value(
            exemptions_760py_primary + exemptions_760py_spouse,
            evidence=[form_label, stop_inst, proceed_inst, exc3_inst],
        )

    exemptions_763 = semantic_value(
        context, "personal_exemptions_total_amount", type="money"
    )
    if exemptions_763 is not None:
        return value(
            exemptions_763,
            evidence=[form_label, stop_inst, proceed_inst, exc3_inst],
        )

    return no_value(evidence=[form_label, stop_inst, proceed_inst, exc3_inst])


@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_25",
    type="money",
    mode="copied",
)
def exemptions_claimed_line_18d_column_b(context):
    form_label = embedded(
        "d. Total Dollar Amount of Exemptions Claimed on Your Return"
    )
    stop_inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "Line 14 - Subtract Line 13 from Line 7. If the total of the underpayments\n\non Line 14, Columns A through D, is $150 or less, stop here. You do\nnot owe the addition to tax. Enclose Form 760C with your return.",
    )
    proceed_inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0012",
        "If you did not meet an exception\nfor every period in which you computed an underpayment, proceed to\nException 3.",
    )
    exc3_inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0012",
        "Complete Lines 18a through 18g - Since Exception 3 cannot be applied to\n\nthe final installment period, enter amounts for the first three installment\nperiods only.",
    )

    line_14_a = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_75",
        type="money",
        blank="zero",
    )
    line_14_b = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_76",
        type="money",
        blank="zero",
    )
    line_14_c = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_77",
        type="money",
        blank="zero",
    )
    line_14_d = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_78",
        type="money",
        blank="zero",
    )
    total_underpayments = (
        max(line_14_a, dollars(0))
        + max(line_14_b, dollars(0))
        + max(line_14_c, dollars(0))
        + max(line_14_d, dollars(0))
    )
    if total_underpayments <= dollars(150):
        return no_value(evidence=[form_label, stop_inst])

    line_15_a = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_1",
        type="money",
    )
    line_15_b = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_2",
        type="money",
    )
    line_15_c = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_3",
        type="money",
    )
    line_16_a = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_6",
        type="money",
    )
    line_16_b = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_7",
        type="money",
    )
    line_16_c = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_8",
        type="money",
    )
    line_17_a = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_11",
        type="money",
    )
    line_17_b = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_12",
        type="money",
    )
    line_17_c = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_13",
        type="money",
    )

    met_a = (line_14_a <= dollars(0)) or (
        line_15_a is not None
        and (
            (line_16_a is not None and line_15_a >= line_16_a)
            or (line_17_a is not None and line_15_a >= line_17_a)
        )
    )
    met_b = (line_14_b <= dollars(0)) or (
        line_15_b is not None
        and (
            (line_16_b is not None and line_15_b >= line_16_b)
            or (line_17_b is not None and line_15_b >= line_17_b)
        )
    )
    met_c = (line_14_c <= dollars(0)) or (
        line_15_c is not None
        and (
            (line_16_c is not None and line_15_c >= line_16_c)
            or (line_17_c is not None and line_15_c >= line_17_c)
        )
    )
    if met_a and met_b and met_c:
        return no_value(
            evidence=[form_label, stop_inst, proceed_inst, exc3_inst]
        )

    exemptions_760 = semantic_value(
        context, "exemptions_total_amount", type="money"
    )
    if exemptions_760 is not None:
        return value(
            exemptions_760,
            evidence=[form_label, stop_inst, proceed_inst, exc3_inst],
        )

    exemptions_760py_primary = semantic_value(
        context, "prorated_exemptions.prorated_exemption_amount", type="money"
    )
    if exemptions_760py_primary is not None:
        exemptions_760py_spouse = semantic_value(
            context,
            "spouse.prorated_exemptions.prorated_exemption_amount",
            type="money",
            blank="zero",
        )
        return value(
            exemptions_760py_primary + exemptions_760py_spouse,
            evidence=[form_label, stop_inst, proceed_inst, exc3_inst],
        )

    exemptions_763 = semantic_value(
        context, "personal_exemptions_total_amount", type="money"
    )
    if exemptions_763 is not None:
        return value(
            exemptions_763,
            evidence=[form_label, stop_inst, proceed_inst, exc3_inst],
        )

    return no_value(evidence=[form_label, stop_inst, proceed_inst, exc3_inst])


@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_26",
    type="money",
    mode="copied",
)
def exemptions_claimed_line_18d_column_c(context):
    form_label = embedded(
        "d. Total Dollar Amount of Exemptions Claimed on Your Return"
    )
    stop_inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "Line 14 - Subtract Line 13 from Line 7. If the total of the underpayments\n\non Line 14, Columns A through D, is $150 or less, stop here. You do\nnot owe the addition to tax. Enclose Form 760C with your return.",
    )
    proceed_inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0012",
        "If you did not meet an exception\nfor every period in which you computed an underpayment, proceed to\nException 3.",
    )
    exc3_inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0012",
        "Complete Lines 18a through 18g - Since Exception 3 cannot be applied to\n\nthe final installment period, enter amounts for the first three installment\nperiods only.",
    )

    line_14_a = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_75",
        type="money",
        blank="zero",
    )
    line_14_b = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_76",
        type="money",
        blank="zero",
    )
    line_14_c = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_77",
        type="money",
        blank="zero",
    )
    line_14_d = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_78",
        type="money",
        blank="zero",
    )
    total_underpayments = (
        max(line_14_a, dollars(0))
        + max(line_14_b, dollars(0))
        + max(line_14_c, dollars(0))
        + max(line_14_d, dollars(0))
    )
    if total_underpayments <= dollars(150):
        return no_value(evidence=[form_label, stop_inst])

    line_15_a = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_1",
        type="money",
    )
    line_15_b = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_2",
        type="money",
    )
    line_15_c = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_3",
        type="money",
    )
    line_16_a = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_6",
        type="money",
    )
    line_16_b = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_7",
        type="money",
    )
    line_16_c = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_8",
        type="money",
    )
    line_17_a = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_11",
        type="money",
    )
    line_17_b = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_12",
        type="money",
    )
    line_17_c = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_13",
        type="money",
    )

    met_a = (line_14_a <= dollars(0)) or (
        line_15_a is not None
        and (
            (line_16_a is not None and line_15_a >= line_16_a)
            or (line_17_a is not None and line_15_a >= line_17_a)
        )
    )
    met_b = (line_14_b <= dollars(0)) or (
        line_15_b is not None
        and (
            (line_16_b is not None and line_15_b >= line_16_b)
            or (line_17_b is not None and line_15_b >= line_17_b)
        )
    )
    met_c = (line_14_c <= dollars(0)) or (
        line_15_c is not None
        and (
            (line_16_c is not None and line_15_c >= line_16_c)
            or (line_17_c is not None and line_15_c >= line_17_c)
        )
    )
    if met_a and met_b and met_c:
        return no_value(
            evidence=[form_label, stop_inst, proceed_inst, exc3_inst]
        )

    exemptions_760 = semantic_value(
        context, "exemptions_total_amount", type="money"
    )
    if exemptions_760 is not None:
        return value(
            exemptions_760,
            evidence=[form_label, stop_inst, proceed_inst, exc3_inst],
        )

    exemptions_760py_primary = semantic_value(
        context, "prorated_exemptions.prorated_exemption_amount", type="money"
    )
    if exemptions_760py_primary is not None:
        exemptions_760py_spouse = semantic_value(
            context,
            "spouse.prorated_exemptions.prorated_exemption_amount",
            type="money",
            blank="zero",
        )
        return value(
            exemptions_760py_primary + exemptions_760py_spouse,
            evidence=[form_label, stop_inst, proceed_inst, exc3_inst],
        )

    exemptions_763 = semantic_value(
        context, "personal_exemptions_total_amount", type="money"
    )
    if exemptions_763 is not None:
        return value(
            exemptions_763,
            evidence=[form_label, stop_inst, proceed_inst, exc3_inst],
        )

    return no_value(evidence=[form_label, stop_inst, proceed_inst, exc3_inst])


@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_27",
    type="money",
    mode="calculated",
    provides="annualized_virginia_taxable_income_period_1",
)
def annualized_virginia_taxable_income_line_18e_column_a(context):
    line_18a = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_15",
        type="money",
    )
    line_18b = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_18",
        type="money",
        blank="zero",
    )
    line_18c = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_21",
        type="money",
        blank="zero",
    )
    line_18d = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_24",
        type="money",
        blank="zero",
    )
    line_label = embedded("e. Virginia Taxable Income")
    formula_label = embedded("(Subtract Lines 18b, 18c, and 18d from Line 18a.)")
    if line_18a is None:
        return no_value(evidence=[line_label, formula_label])
    taxable_income = max(line_18a - line_18b - line_18c - line_18d, dollars(0))
    return value(taxable_income, evidence=[line_label, formula_label])


@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_28",
    type="money",
    mode="calculated",
    provides="annualized_virginia_taxable_income_period_2",
)
def annualized_virginia_taxable_income_line_18e_column_b(context):
    line_18a = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_16",
        type="money",
    )
    line_18b = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_19",
        type="money",
        blank="zero",
    )
    line_18c = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_22",
        type="money",
        blank="zero",
    )
    line_18d = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_25",
        type="money",
        blank="zero",
    )
    line_label = embedded("e. Virginia Taxable Income")
    formula_label = embedded("(Subtract Lines 18b, 18c, and 18d from Line 18a.)")
    if line_18a is None:
        return no_value(evidence=[line_label, formula_label])
    taxable_income = max(line_18a - line_18b - line_18c - line_18d, dollars(0))
    return value(taxable_income, evidence=[line_label, formula_label])


@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_29",
    type="money",
    mode="calculated",
    provides="annualized_virginia_taxable_income_period_3",
)
def annualized_virginia_taxable_income_line_18e_column_c(context):
    line_18a = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_17",
        type="money",
    )
    line_18b = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_20",
        type="money",
        blank="zero",
    )
    line_18c = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_23",
        type="money",
        blank="zero",
    )
    line_18d = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_26",
        type="money",
        blank="zero",
    )
    line_label = embedded("e. Virginia Taxable Income")
    formula_label = embedded("(Subtract Lines 18b, 18c, and 18d from Line 18a.)")
    if line_18a is None:
        return no_value(evidence=[line_label, formula_label])
    taxable_income = max(line_18a - line_18b - line_18c - line_18d, dollars(0))
    return value(taxable_income, evidence=[line_label, formula_label])

@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_30",
    type="money",
    mode="calculated",
    provides="annualized_virginia_tax_period_1",
)
def annualized_virginia_tax_line_18f_column_a(context):
    line_18a = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_15",
        type="money",
    )
    line_18e = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_27",
        type="money",
    )
    vagi_label = embedded(
        "a. Annualized Virginia Adjusted Gross Income (VAGI) for Each Period"
    )
    col_label = embedded("April 30")
    line_label = embedded("f. Virginia Tax")
    note_label = embedded(
        "(Enter the VA income tax on the amount(s) shown on line 18e above.)"
    )
    inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0012",
        "Complete Lines 18a through 18g - Since Exception 3 cannot be applied to\n\nthe final installment period, enter amounts for the first three installment\nperiods only.",
    )
    if line_18a is None or line_18e is None:
        return no_value(
            evidence=[vagi_label, col_label, line_label, note_label, inst]
        )

    filing_status = choice(
        context,
        "filing_status",
        label="Virginia filing status",
        description="Filing status used to determine the 2025 Virginia filing threshold ($11,950 or $23,900 per 2025 Form 760 Instructions).",
        options={
            "single": "Single",
            "married_filing_jointly": "Married Filing Jointly",
            "married_filing_separately": "Married Filing Separately",
            "married_filing_combined": "Married Filing Separately on a Combined Return",
            "married_spouse_no_income": "Married, spouse has no income (Form 763 Filing Status 3)",
        },
    )
    nonresident_tax = semantic_value(
        context, "nonresident_income_tax", type="money"
    )
    is_joint_or_combined = filing_status in ("married_filing_jointly", "2") or (
        filing_status in ("married_filing_combined", "4")
        and nonresident_tax is None
    )
    filing_threshold = dollars(23900) if is_joint_or_combined else dollars(11950)

    if line_18a < filing_threshold or line_18e <= dollars(0):
        tax = dollars(0)
    elif line_18e <= dollars(3000):
        tax = line_18e * 0.02
    elif line_18e <= dollars(5000):
        tax = dollars(60) + (line_18e - dollars(3000)) * 0.03
    elif line_18e <= dollars(17000):
        tax = dollars(120) + (line_18e - dollars(5000)) * 0.05
    else:
        tax = dollars(720) + (line_18e - dollars(17000)) * 0.0575

    return value(
        round_cents(tax),
        evidence=[vagi_label, col_label, line_label, note_label, inst],
    )


@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_31",
    type="money",
    mode="calculated",
    provides="annualized_virginia_tax_period_2",
)
def annualized_virginia_tax_line_18f_column_b(context):
    line_18a = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_16",
        type="money",
    )
    line_18e = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_28",
        type="money",
    )
    vagi_label = embedded(
        "a. Annualized Virginia Adjusted Gross Income (VAGI) for Each Period"
    )
    col_label = embedded("May 31")
    line_label = embedded("f. Virginia Tax")
    note_label = embedded(
        "(Enter the VA income tax on the amount(s) shown on line 18e above.)"
    )
    inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0012",
        "Complete Lines 18a through 18g - Since Exception 3 cannot be applied to\n\nthe final installment period, enter amounts for the first three installment\nperiods only.",
    )
    if line_18a is None or line_18e is None:
        return no_value(
            evidence=[vagi_label, col_label, line_label, note_label, inst]
        )

    filing_status = choice(
        context,
        "filing_status",
        label="Virginia filing status",
        description="Filing status used to determine the 2025 Virginia filing threshold ($11,950 or $23,900 per 2025 Form 760 Instructions).",
        options={
            "single": "Single",
            "married_filing_jointly": "Married Filing Jointly",
            "married_filing_separately": "Married Filing Separately",
            "married_filing_combined": "Married Filing Separately on a Combined Return",
            "married_spouse_no_income": "Married, spouse has no income (Form 763 Filing Status 3)",
        },
    )
    nonresident_tax = semantic_value(
        context, "nonresident_income_tax", type="money"
    )
    is_joint_or_combined = filing_status in ("married_filing_jointly", "2") or (
        filing_status in ("married_filing_combined", "4")
        and nonresident_tax is None
    )
    filing_threshold = dollars(23900) if is_joint_or_combined else dollars(11950)

    if line_18a < filing_threshold or line_18e <= dollars(0):
        tax = dollars(0)
    elif line_18e <= dollars(3000):
        tax = line_18e * 0.02
    elif line_18e <= dollars(5000):
        tax = dollars(60) + (line_18e - dollars(3000)) * 0.03
    elif line_18e <= dollars(17000):
        tax = dollars(120) + (line_18e - dollars(5000)) * 0.05
    else:
        tax = dollars(720) + (line_18e - dollars(17000)) * 0.0575

    return value(
        round_cents(tax),
        evidence=[vagi_label, col_label, line_label, note_label, inst],
    )


@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_32",
    type="money",
    mode="calculated",
    provides="annualized_virginia_tax_period_3",
)
def annualized_virginia_tax_line_18f_column_c(context):
    line_18a = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_17",
        type="money",
    )
    line_18e = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_29",
        type="money",
    )
    vagi_label = embedded(
        "a. Annualized Virginia Adjusted Gross Income (VAGI) for Each Period"
    )
    col_label = embedded("August 31")
    line_label = embedded("f. Virginia Tax")
    note_label = embedded(
        "(Enter the VA income tax on the amount(s) shown on line 18e above.)"
    )
    inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0012",
        "Complete Lines 18a through 18g - Since Exception 3 cannot be applied to\n\nthe final installment period, enter amounts for the first three installment\nperiods only.",
    )
    if line_18a is None or line_18e is None:
        return no_value(
            evidence=[vagi_label, col_label, line_label, note_label, inst]
        )

    filing_status = choice(
        context,
        "filing_status",
        label="Virginia filing status",
        description="Filing status used to determine the 2025 Virginia filing threshold ($11,950 or $23,900 per 2025 Form 760 Instructions).",
        options={
            "single": "Single",
            "married_filing_jointly": "Married Filing Jointly",
            "married_filing_separately": "Married Filing Separately",
            "married_filing_combined": "Married Filing Separately on a Combined Return",
            "married_spouse_no_income": "Married, spouse has no income (Form 763 Filing Status 3)",
        },
    )
    nonresident_tax = semantic_value(
        context, "nonresident_income_tax", type="money"
    )
    is_joint_or_combined = filing_status in ("married_filing_jointly", "2") or (
        filing_status in ("married_filing_combined", "4")
        and nonresident_tax is None
    )
    filing_threshold = dollars(23900) if is_joint_or_combined else dollars(11950)

    if line_18a < filing_threshold or line_18e <= dollars(0):
        tax = dollars(0)
    elif line_18e <= dollars(3000):
        tax = line_18e * 0.02
    elif line_18e <= dollars(5000):
        tax = dollars(60) + (line_18e - dollars(3000)) * 0.03
    elif line_18e <= dollars(17000):
        tax = dollars(120) + (line_18e - dollars(5000)) * 0.05
    else:
        tax = dollars(720) + (line_18e - dollars(17000)) * 0.0575

    return value(
        round_cents(tax),
        evidence=[vagi_label, col_label, line_label, note_label, inst],
    )


@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_33",
    type="money",
    mode="calculated",
    provides="exception_3_installment_amount_period_1",
)
def exception_3_installment_amount_line_18g_column_a(context):
    line_18f = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_30",
        type="money",
    )
    line_label = embedded(
        "g. Multiply Line 18f by the Percentage Shown for Each Period"
    )
    pct_label = embedded("22.5%")
    inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0012",
        "Compare the amount on Line 18g in each column to\nthe amount reported in the corresponding column on Line 15.",
    )
    if line_18f is None:
        return no_value(evidence=[line_label, pct_label, inst])
    return value(round_cents(line_18f * 0.225), evidence=[line_label, pct_label, inst])


@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_34",
    type="money",
    mode="calculated",
    provides="exception_3_installment_amount_period_2",
)
def exception_3_installment_amount_line_18g_column_b(context):
    line_18f = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_31",
        type="money",
    )
    line_label = embedded(
        "g. Multiply Line 18f by the Percentage Shown for Each Period"
    )
    pct_label = embedded("45%")
    inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0012",
        "Compare the amount on Line 18g in each column to\nthe amount reported in the corresponding column on Line 15.",
    )
    if line_18f is None:
        return no_value(evidence=[line_label, pct_label, inst])
    return value(round_cents(line_18f * 0.45), evidence=[line_label, pct_label, inst])


@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_35",
    type="money",
    mode="calculated",
    provides="exception_3_installment_amount_period_3",
)
def exception_3_installment_amount_line_18g_column_c(context):
    line_18f = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_32",
        type="money",
    )
    line_label = embedded(
        "g. Multiply Line 18f by the Percentage Shown for Each Period"
    )
    pct_label = embedded("67.5%")
    inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0012",
        "Compare the amount on Line 18g in each column to\nthe amount reported in the corresponding column on Line 15.",
    )
    if line_18f is None:
        return no_value(evidence=[line_label, pct_label, inst])
    return value(round_cents(line_18f * 0.675), evidence=[line_label, pct_label, inst])

@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_36",
    type="money",
    mode="user_entry",
)
def exception_4_vagi_line_19a_column_a(context):
    col_label = embedded("April 30")
    form_label = embedded(
        "a. Enter Your Virginia Adjusted Gross Income (VAGI) for Each Period"
    )
    stop_inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "Line 14 - Subtract Line 13 from Line 7. If the total of the underpayments\n\non Line 14, Columns A through D, is $150 or less, stop here. You do\nnot owe the addition to tax. Enclose Form 760C with your return.",
    )
    proceed_inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0012",
        "If you did not meet an exception\nfor every period in which you computed an underpayment, proceed to\nException 3.",
    )
    exc4_inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0012",
        "Complete Lines 19a through 19g - Since Exception 4 cannot be applied to\n\nthe final installment period, enter amounts for the first three installment\nperiods only.",
    )

    line_14_a = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_75",
        type="money",
        blank="zero",
    )
    line_14_b = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_76",
        type="money",
        blank="zero",
    )
    line_14_c = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_77",
        type="money",
        blank="zero",
    )
    line_14_d = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_78",
        type="money",
        blank="zero",
    )
    total_underpayments = (
        max(line_14_a, dollars(0))
        + max(line_14_b, dollars(0))
        + max(line_14_c, dollars(0))
        + max(line_14_d, dollars(0))
    )
    if total_underpayments <= dollars(150):
        return no_value(evidence=[col_label, form_label, stop_inst])

    line_15_a = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_1",
        type="money",
    )
    line_15_b = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_2",
        type="money",
    )
    line_15_c = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_3",
        type="money",
    )
    line_16_a = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_6",
        type="money",
    )
    line_16_b = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_7",
        type="money",
    )
    line_16_c = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_8",
        type="money",
    )
    line_17_a = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_11",
        type="money",
    )
    line_17_b = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_12",
        type="money",
    )
    line_17_c = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_13",
        type="money",
    )

    met_a = (line_14_a <= dollars(0)) or (
        line_15_a is not None
        and (
            (line_16_a is not None and line_15_a >= line_16_a)
            or (line_17_a is not None and line_15_a >= line_17_a)
        )
    )
    met_b = (line_14_b <= dollars(0)) or (
        line_15_b is not None
        and (
            (line_16_b is not None and line_15_b >= line_16_b)
            or (line_17_b is not None and line_15_b >= line_17_b)
        )
    )
    met_c = (line_14_c <= dollars(0)) or (
        line_15_c is not None
        and (
            (line_16_c is not None and line_15_c >= line_16_c)
            or (line_17_c is not None and line_15_c >= line_17_c)
        )
    )
    if met_a and met_b and met_c:
        return no_value(
            evidence=[col_label, form_label, stop_inst, proceed_inst, exc4_inst]
        )

    vagi = fact(
        context,
        "exception_4_virginia_adjusted_gross_income.col_a",
        type="money",
        label="Virginia Adjusted Gross Income (VAGI) for period ended April 30, 2025",
        description="Actual Virginia Adjusted Gross Income (VAGI) from January 1 to April 30, 2025 (or March 31, 2025 for estates and trusts).",
    )
    if vagi is None:
        return no_value(
            evidence=[col_label, form_label, stop_inst, proceed_inst, exc4_inst]
        )
    return value(
        vagi,
        evidence=[col_label, form_label, stop_inst, proceed_inst, exc4_inst],
    )


@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_37",
    type="money",
    mode="user_entry",
)
def exception_4_vagi_line_19a_column_b(context):
    col_label = embedded("May 31")
    form_label = embedded(
        "a. Enter Your Virginia Adjusted Gross Income (VAGI) for Each Period"
    )
    stop_inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "Line 14 - Subtract Line 13 from Line 7. If the total of the underpayments\n\non Line 14, Columns A through D, is $150 or less, stop here. You do\nnot owe the addition to tax. Enclose Form 760C with your return.",
    )
    proceed_inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0012",
        "If you did not meet an exception\nfor every period in which you computed an underpayment, proceed to\nException 3.",
    )
    exc4_inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0012",
        "Complete Lines 19a through 19g - Since Exception 4 cannot be applied to\n\nthe final installment period, enter amounts for the first three installment\nperiods only.",
    )

    line_14_a = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_75",
        type="money",
        blank="zero",
    )
    line_14_b = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_76",
        type="money",
        blank="zero",
    )
    line_14_c = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_77",
        type="money",
        blank="zero",
    )
    line_14_d = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_78",
        type="money",
        blank="zero",
    )
    total_underpayments = (
        max(line_14_a, dollars(0))
        + max(line_14_b, dollars(0))
        + max(line_14_c, dollars(0))
        + max(line_14_d, dollars(0))
    )
    if total_underpayments <= dollars(150):
        return no_value(evidence=[col_label, form_label, stop_inst])

    line_15_a = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_1",
        type="money",
    )
    line_15_b = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_2",
        type="money",
    )
    line_15_c = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_3",
        type="money",
    )
    line_16_a = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_6",
        type="money",
    )
    line_16_b = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_7",
        type="money",
    )
    line_16_c = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_8",
        type="money",
    )
    line_17_a = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_11",
        type="money",
    )
    line_17_b = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_12",
        type="money",
    )
    line_17_c = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_13",
        type="money",
    )

    met_a = (line_14_a <= dollars(0)) or (
        line_15_a is not None
        and (
            (line_16_a is not None and line_15_a >= line_16_a)
            or (line_17_a is not None and line_15_a >= line_17_a)
        )
    )
    met_b = (line_14_b <= dollars(0)) or (
        line_15_b is not None
        and (
            (line_16_b is not None and line_15_b >= line_16_b)
            or (line_17_b is not None and line_15_b >= line_17_b)
        )
    )
    met_c = (line_14_c <= dollars(0)) or (
        line_15_c is not None
        and (
            (line_16_c is not None and line_15_c >= line_16_c)
            or (line_17_c is not None and line_15_c >= line_17_c)
        )
    )
    if met_a and met_b and met_c:
        return no_value(
            evidence=[col_label, form_label, stop_inst, proceed_inst, exc4_inst]
        )

    vagi = fact(
        context,
        "exception_4_virginia_adjusted_gross_income.col_b",
        type="money",
        label="Virginia Adjusted Gross Income (VAGI) for period ended May 31, 2025",
        description="Actual Virginia Adjusted Gross Income (VAGI) from January 1 to May 31, 2025 (or April 30, 2025 for estates and trusts).",
    )
    if vagi is None:
        return no_value(
            evidence=[col_label, form_label, stop_inst, proceed_inst, exc4_inst]
        )
    return value(
        vagi,
        evidence=[col_label, form_label, stop_inst, proceed_inst, exc4_inst],
    )


@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_38",
    type="money",
    mode="user_entry",
)
def exception_4_vagi_line_19a_column_c(context):
    col_label = embedded("August 31")
    form_label = embedded(
        "a. Enter Your Virginia Adjusted Gross Income (VAGI) for Each Period"
    )
    stop_inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "Line 14 - Subtract Line 13 from Line 7. If the total of the underpayments\n\non Line 14, Columns A through D, is $150 or less, stop here. You do\nnot owe the addition to tax. Enclose Form 760C with your return.",
    )
    proceed_inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0012",
        "If you did not meet an exception\nfor every period in which you computed an underpayment, proceed to\nException 3.",
    )
    exc4_inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0012",
        "Complete Lines 19a through 19g - Since Exception 4 cannot be applied to\n\nthe final installment period, enter amounts for the first three installment\nperiods only.",
    )

    line_14_a = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_75",
        type="money",
        blank="zero",
    )
    line_14_b = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_76",
        type="money",
        blank="zero",
    )
    line_14_c = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_77",
        type="money",
        blank="zero",
    )
    line_14_d = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_78",
        type="money",
        blank="zero",
    )
    total_underpayments = (
        max(line_14_a, dollars(0))
        + max(line_14_b, dollars(0))
        + max(line_14_c, dollars(0))
        + max(line_14_d, dollars(0))
    )
    if total_underpayments <= dollars(150):
        return no_value(evidence=[col_label, form_label, stop_inst])

    line_15_a = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_1",
        type="money",
    )
    line_15_b = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_2",
        type="money",
    )
    line_15_c = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_3",
        type="money",
    )
    line_16_a = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_6",
        type="money",
    )
    line_16_b = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_7",
        type="money",
    )
    line_16_c = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_8",
        type="money",
    )
    line_17_a = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_11",
        type="money",
    )
    line_17_b = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_12",
        type="money",
    )
    line_17_c = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_13",
        type="money",
    )

    met_a = (line_14_a <= dollars(0)) or (
        line_15_a is not None
        and (
            (line_16_a is not None and line_15_a >= line_16_a)
            or (line_17_a is not None and line_15_a >= line_17_a)
        )
    )
    met_b = (line_14_b <= dollars(0)) or (
        line_15_b is not None
        and (
            (line_16_b is not None and line_15_b >= line_16_b)
            or (line_17_b is not None and line_15_b >= line_17_b)
        )
    )
    met_c = (line_14_c <= dollars(0)) or (
        line_15_c is not None
        and (
            (line_16_c is not None and line_15_c >= line_16_c)
            or (line_17_c is not None and line_15_c >= line_17_c)
        )
    )
    if met_a and met_b and met_c:
        return no_value(
            evidence=[col_label, form_label, stop_inst, proceed_inst, exc4_inst]
        )

    vagi = fact(
        context,
        "exception_4_virginia_adjusted_gross_income.col_c",
        type="money",
        label="Virginia Adjusted Gross Income (VAGI) for period ended August 31, 2025",
        description="Actual Virginia Adjusted Gross Income (VAGI) from January 1 to August 31, 2025 (or July 31, 2025 for estates and trusts).",
    )
    if vagi is None:
        return no_value(
            evidence=[col_label, form_label, stop_inst, proceed_inst, exc4_inst]
        )
    return value(
        vagi,
        evidence=[col_label, form_label, stop_inst, proceed_inst, exc4_inst],
    )


@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_39",
    type="money",
    mode="calculated",
    provides="exception_4_itemized_or_standard_deduction_period_1",
)
def exception_4_itemized_or_standard_deduction_line_19b_column_a(context):
    line_19a = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_36",
        type="money",
    )
    col_label = embedded("April 30")
    line_label = embedded(
        "b. Enter the Itemized Deductions Claimed for Each Period OR (If"
    )
    line_cont = embedded("Greater) the Full Standard Deduction")
    exc4_inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0012",
        "Complete Lines 19a through 19g - Since Exception 4 cannot be applied to\n\nthe final installment period, enter amounts for the first three installment\nperiods only.",
    )
    if line_19a is None:
        return no_value(evidence=[col_label, line_label, line_cont, exc4_inst])

    std_760 = semantic_value(context, "standard_deduction", type="money")
    if std_760 is not None:
        return value(
            std_760,
            evidence=[col_label, line_label, line_cont, exc4_inst],
        )

    std_py_a = semantic_value(
        context, "part_year_standard_deduction", type="money"
    )
    std_py_b = semantic_value(
        context, "spouse_standard_deduction", type="money"
    )
    if std_py_a is not None or std_py_b is not None:
        std_py_total = (std_py_a if std_py_a is not None else dollars(0)) + (
            std_py_b if std_py_b is not None else dollars(0)
        )
        return value(
            std_py_total,
            evidence=[col_label, line_label, line_cont, exc4_inst],
        )

    std_763 = semantic_value(
        context, "nonresident_standard_deduction", type="money"
    )
    if std_763 is not None:
        return value(
            std_763,
            evidence=[col_label, line_label, line_cont, exc4_inst],
        )

    filing_status = choice(
        context,
        "filing_status",
        label="Virginia filing status",
        description="Filing status used to determine the 2025 Virginia full standard deduction ($17,500 for Filing Status 2 or Form 760PY Filing Status 4, $8,750 for Filing Status 1, 3, or Form 763 Filing Status 3 or 4 per 2025 Form 760 Instructions, page 17).",
        options={
            "single": "Single",
            "married_filing_jointly": "Married Filing Jointly",
            "married_filing_separately": "Married Filing Separately",
            "married_filing_combined": "Married Filing Separately on a Combined Return",
            "married_spouse_no_income": "Married, spouse has no income (Form 763 Filing Status 3)",
        },
    )
    nonresident_tax = semantic_value(
        context, "nonresident_income_tax", type="money"
    )
    is_joint_or_combined = filing_status in (
        "married_filing_jointly",
        "joint",
        "2",
    ) or (
        filing_status in ("married_filing_combined", "4")
        and nonresident_tax is None
    )
    full_standard_deduction = (
        dollars(17500) if is_joint_or_combined else dollars(8750)
    )

    itemized = fact(
        context,
        "period_itemized_deductions.col_a",
        type="money",
        label="Itemized deductions for period ended April 30, 2025",
        description="Actual Virginia itemized deductions for the period from January 1 to April 30, 2025 (or March 31, 2025 for estates and trusts).",
    )
    if itemized is None:
        return value(
            full_standard_deduction,
            evidence=[col_label, line_label, line_cont, exc4_inst],
        )
    return value(
        max(itemized, full_standard_deduction),
        evidence=[col_label, line_label, line_cont, exc4_inst],
    )


@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_40",
    type="money",
    mode="calculated",
    provides="exception_4_itemized_or_standard_deduction_period_2",
)
def exception_4_itemized_or_standard_deduction_line_19b_column_b(context):
    line_19a = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_37",
        type="money",
    )
    col_label = embedded("May 31")
    line_label = embedded(
        "b. Enter the Itemized Deductions Claimed for Each Period OR (If"
    )
    line_cont = embedded("Greater) the Full Standard Deduction")
    exc4_inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0012",
        "Complete Lines 19a through 19g - Since Exception 4 cannot be applied to\n\nthe final installment period, enter amounts for the first three installment\nperiods only.",
    )
    if line_19a is None:
        return no_value(evidence=[col_label, line_label, line_cont, exc4_inst])

    std_760 = semantic_value(context, "standard_deduction", type="money")
    if std_760 is not None:
        return value(
            std_760,
            evidence=[col_label, line_label, line_cont, exc4_inst],
        )

    std_py_a = semantic_value(
        context, "part_year_standard_deduction", type="money"
    )
    std_py_b = semantic_value(
        context, "spouse_standard_deduction", type="money"
    )
    if std_py_a is not None or std_py_b is not None:
        std_py_total = (std_py_a if std_py_a is not None else dollars(0)) + (
            std_py_b if std_py_b is not None else dollars(0)
        )
        return value(
            std_py_total,
            evidence=[col_label, line_label, line_cont, exc4_inst],
        )

    std_763 = semantic_value(
        context, "nonresident_standard_deduction", type="money"
    )
    if std_763 is not None:
        return value(
            std_763,
            evidence=[col_label, line_label, line_cont, exc4_inst],
        )

    filing_status = choice(
        context,
        "filing_status",
        label="Virginia filing status",
        description="Filing status used to determine the 2025 Virginia full standard deduction ($17,500 for Filing Status 2 or Form 760PY Filing Status 4, $8,750 for Filing Status 1, 3, or Form 763 Filing Status 3 or 4 per 2025 Form 760 Instructions, page 17).",
        options={
            "single": "Single",
            "married_filing_jointly": "Married Filing Jointly",
            "married_filing_separately": "Married Filing Separately",
            "married_filing_combined": "Married Filing Separately on a Combined Return",
            "married_spouse_no_income": "Married, spouse has no income (Form 763 Filing Status 3)",
        },
    )
    nonresident_tax = semantic_value(
        context, "nonresident_income_tax", type="money"
    )
    is_joint_or_combined = filing_status in (
        "married_filing_jointly",
        "joint",
        "2",
    ) or (
        filing_status in ("married_filing_combined", "4")
        and nonresident_tax is None
    )
    full_standard_deduction = (
        dollars(17500) if is_joint_or_combined else dollars(8750)
    )

    itemized = fact(
        context,
        "period_itemized_deductions.col_b",
        type="money",
        label="Itemized deductions for period ended May 31, 2025",
        description="Actual Virginia itemized deductions for the period from January 1 to May 31, 2025 (or April 30, 2025 for estates and trusts).",
    )
    if itemized is None:
        return value(
            full_standard_deduction,
            evidence=[col_label, line_label, line_cont, exc4_inst],
        )
    return value(
        max(itemized, full_standard_deduction),
        evidence=[col_label, line_label, line_cont, exc4_inst],
    )


@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_41",
    type="money",
    mode="calculated",
    provides="exception_4_itemized_or_standard_deduction_period_3",
)
def exception_4_itemized_or_standard_deduction_line_19b_column_c(context):
    line_19a = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_38",
        type="money",
    )
    col_label = embedded("August 31")
    line_label = embedded(
        "b. Enter the Itemized Deductions Claimed for Each Period OR (If"
    )
    line_cont = embedded("Greater) the Full Standard Deduction")
    exc4_inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0012",
        "Complete Lines 19a through 19g - Since Exception 4 cannot be applied to\n\nthe final installment period, enter amounts for the first three installment\nperiods only.",
    )
    if line_19a is None:
        return no_value(evidence=[col_label, line_label, line_cont, exc4_inst])

    std_760 = semantic_value(context, "standard_deduction", type="money")
    if std_760 is not None:
        return value(
            std_760,
            evidence=[col_label, line_label, line_cont, exc4_inst],
        )

    std_py_a = semantic_value(
        context, "part_year_standard_deduction", type="money"
    )
    std_py_b = semantic_value(
        context, "spouse_standard_deduction", type="money"
    )
    if std_py_a is not None or std_py_b is not None:
        std_py_total = (std_py_a if std_py_a is not None else dollars(0)) + (
            std_py_b if std_py_b is not None else dollars(0)
        )
        return value(
            std_py_total,
            evidence=[col_label, line_label, line_cont, exc4_inst],
        )

    std_763 = semantic_value(
        context, "nonresident_standard_deduction", type="money"
    )
    if std_763 is not None:
        return value(
            std_763,
            evidence=[col_label, line_label, line_cont, exc4_inst],
        )

    filing_status = choice(
        context,
        "filing_status",
        label="Virginia filing status",
        description="Filing status used to determine the 2025 Virginia full standard deduction ($17,500 for Filing Status 2 or Form 760PY Filing Status 4, $8,750 for Filing Status 1, 3, or Form 763 Filing Status 3 or 4 per 2025 Form 760 Instructions, page 17).",
        options={
            "single": "Single",
            "married_filing_jointly": "Married Filing Jointly",
            "married_filing_separately": "Married Filing Separately",
            "married_filing_combined": "Married Filing Separately on a Combined Return",
            "married_spouse_no_income": "Married, spouse has no income (Form 763 Filing Status 3)",
        },
    )
    nonresident_tax = semantic_value(
        context, "nonresident_income_tax", type="money"
    )
    is_joint_or_combined = filing_status in (
        "married_filing_jointly",
        "joint",
        "2",
    ) or (
        filing_status in ("married_filing_combined", "4")
        and nonresident_tax is None
    )
    full_standard_deduction = (
        dollars(17500) if is_joint_or_combined else dollars(8750)
    )

    itemized = fact(
        context,
        "period_itemized_deductions.col_c",
        type="money",
        label="Itemized deductions for period ended August 31, 2025",
        description="Actual Virginia itemized deductions for the period from January 1 to August 31, 2025 (or July 31, 2025 for estates and trusts).",
    )
    if itemized is None:
        return value(
            full_standard_deduction,
            evidence=[col_label, line_label, line_cont, exc4_inst],
        )
    return value(
        max(itemized, full_standard_deduction),
        evidence=[col_label, line_label, line_cont, exc4_inst],
    )


@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_42",
    type="money",
    mode="user_entry",
)
def exception_4_child_care_and_other_deductions_line_19c_column_a(context):
    col_label = embedded("April 30")
    line_label = embedded(
        "c. Enter the Child and Dependent Care Expenses and other"
    )
    line_cont = embedded("deductions for Each Period")
    stop_inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "Line 14 - Subtract Line 13 from Line 7. If the total of the underpayments\n\non Line 14, Columns A through D, is $150 or less, stop here. You do\nnot owe the addition to tax. Enclose Form 760C with your return.",
    )
    proceed_inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0012",
        "If you did not meet an exception\nfor every period in which you computed an underpayment, proceed to\nException 3.",
    )
    exc4_inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0012",
        "Complete Lines 19a through 19g - Since Exception 4 cannot be applied to\n\nthe final installment period, enter amounts for the first three installment\nperiods only.",
    )

    line_14_a = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_75",
        type="money",
        blank="zero",
    )
    line_14_b = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_76",
        type="money",
        blank="zero",
    )
    line_14_c = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_77",
        type="money",
        blank="zero",
    )
    line_14_d = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_78",
        type="money",
        blank="zero",
    )
    total_underpayments = (
        max(line_14_a, dollars(0))
        + max(line_14_b, dollars(0))
        + max(line_14_c, dollars(0))
        + max(line_14_d, dollars(0))
    )
    if total_underpayments <= dollars(150):
        return no_value(evidence=[col_label, line_label, line_cont, stop_inst])

    line_15_a = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_1",
        type="money",
    )
    line_15_b = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_2",
        type="money",
    )
    line_15_c = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_3",
        type="money",
    )
    line_16_a = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_6",
        type="money",
    )
    line_16_b = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_7",
        type="money",
    )
    line_16_c = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_8",
        type="money",
    )
    line_17_a = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_11",
        type="money",
    )
    line_17_b = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_12",
        type="money",
    )
    line_17_c = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_13",
        type="money",
    )

    met_a = (line_14_a <= dollars(0)) or (
        line_15_a is not None
        and (
            (line_16_a is not None and line_15_a >= line_16_a)
            or (line_17_a is not None and line_15_a >= line_17_a)
        )
    )
    met_b = (line_14_b <= dollars(0)) or (
        line_15_b is not None
        and (
            (line_16_b is not None and line_15_b >= line_16_b)
            or (line_17_b is not None and line_15_b >= line_17_b)
        )
    )
    met_c = (line_14_c <= dollars(0)) or (
        line_15_c is not None
        and (
            (line_16_c is not None and line_15_c >= line_16_c)
            or (line_17_c is not None and line_15_c >= line_17_c)
        )
    )
    if met_a and met_b and met_c:
        return no_value(
            evidence=[
                col_label,
                line_label,
                line_cont,
                stop_inst,
                proceed_inst,
                exc4_inst,
            ]
        )

    deductions = fact(
        context,
        "exception_4_child_and_dependent_care_expenses_and_other_deductions.col_a",
        type="money",
        label="Child and dependent care expenses and other deductions for period ended April 30, 2025",
        description="Actual child and dependent care expenses and other deductions from January 1 to April 30, 2025 (or March 31, 2025 for estates and trusts).",
    )
    if deductions is None:
        return no_value(
            evidence=[
                col_label,
                line_label,
                line_cont,
                stop_inst,
                proceed_inst,
                exc4_inst,
            ]
        )
    return value(
        deductions,
        evidence=[
            col_label,
            line_label,
            line_cont,
            stop_inst,
            proceed_inst,
            exc4_inst,
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_43",
    type="money",
    mode="user_entry",
)
def exception_4_child_care_and_other_deductions_line_19c_column_b(context):
    col_label = embedded("May 31")
    line_label = embedded(
        "c. Enter the Child and Dependent Care Expenses and other"
    )
    line_cont = embedded("deductions for Each Period")
    stop_inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "Line 14 - Subtract Line 13 from Line 7. If the total of the underpayments\n\non Line 14, Columns A through D, is $150 or less, stop here. You do\nnot owe the addition to tax. Enclose Form 760C with your return.",
    )
    proceed_inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0012",
        "If you did not meet an exception\nfor every period in which you computed an underpayment, proceed to\nException 3.",
    )
    exc4_inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0012",
        "Complete Lines 19a through 19g - Since Exception 4 cannot be applied to\n\nthe final installment period, enter amounts for the first three installment\nperiods only.",
    )

    line_14_a = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_75",
        type="money",
        blank="zero",
    )
    line_14_b = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_76",
        type="money",
        blank="zero",
    )
    line_14_c = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_77",
        type="money",
        blank="zero",
    )
    line_14_d = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_78",
        type="money",
        blank="zero",
    )
    total_underpayments = (
        max(line_14_a, dollars(0))
        + max(line_14_b, dollars(0))
        + max(line_14_c, dollars(0))
        + max(line_14_d, dollars(0))
    )
    if total_underpayments <= dollars(150):
        return no_value(evidence=[col_label, line_label, line_cont, stop_inst])

    line_15_a = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_1",
        type="money",
    )
    line_15_b = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_2",
        type="money",
    )
    line_15_c = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_3",
        type="money",
    )
    line_16_a = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_6",
        type="money",
    )
    line_16_b = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_7",
        type="money",
    )
    line_16_c = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_8",
        type="money",
    )
    line_17_a = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_11",
        type="money",
    )
    line_17_b = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_12",
        type="money",
    )
    line_17_c = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_13",
        type="money",
    )

    met_a = (line_14_a <= dollars(0)) or (
        line_15_a is not None
        and (
            (line_16_a is not None and line_15_a >= line_16_a)
            or (line_17_a is not None and line_15_a >= line_17_a)
        )
    )
    met_b = (line_14_b <= dollars(0)) or (
        line_15_b is not None
        and (
            (line_16_b is not None and line_15_b >= line_16_b)
            or (line_17_b is not None and line_15_b >= line_17_b)
        )
    )
    met_c = (line_14_c <= dollars(0)) or (
        line_15_c is not None
        and (
            (line_16_c is not None and line_15_c >= line_16_c)
            or (line_17_c is not None and line_15_c >= line_17_c)
        )
    )
    if met_a and met_b and met_c:
        return no_value(
            evidence=[
                col_label,
                line_label,
                line_cont,
                stop_inst,
                proceed_inst,
                exc4_inst,
            ]
        )

    deductions = fact(
        context,
        "exception_4_child_and_dependent_care_expenses_and_other_deductions.col_b",
        type="money",
        label="Child and dependent care expenses and other deductions for period ended May 31, 2025",
        description="Actual child and dependent care expenses and other deductions from January 1 to May 31, 2025 (or April 30, 2025 for estates and trusts).",
    )
    if deductions is None:
        return no_value(
            evidence=[
                col_label,
                line_label,
                line_cont,
                stop_inst,
                proceed_inst,
                exc4_inst,
            ]
        )
    return value(
        deductions,
        evidence=[
            col_label,
            line_label,
            line_cont,
            stop_inst,
            proceed_inst,
            exc4_inst,
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_44",
    type="money",
    mode="user_entry",
)
def exception_4_child_care_and_other_deductions_line_19c_column_c(context):
    col_label = embedded("August 31")
    line_label = embedded(
        "c. Enter the Child and Dependent Care Expenses and other"
    )
    line_cont = embedded("deductions for Each Period")
    stop_inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "Line 14 - Subtract Line 13 from Line 7. If the total of the underpayments\n\non Line 14, Columns A through D, is $150 or less, stop here. You do\nnot owe the addition to tax. Enclose Form 760C with your return.",
    )
    proceed_inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0012",
        "If you did not meet an exception\nfor every period in which you computed an underpayment, proceed to\nException 3.",
    )
    exc4_inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0012",
        "Complete Lines 19a through 19g - Since Exception 4 cannot be applied to\n\nthe final installment period, enter amounts for the first three installment\nperiods only.",
    )

    line_14_a = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_75",
        type="money",
        blank="zero",
    )
    line_14_b = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_76",
        type="money",
        blank="zero",
    )
    line_14_c = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_77",
        type="money",
        blank="zero",
    )
    line_14_d = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_78",
        type="money",
        blank="zero",
    )
    total_underpayments = (
        max(line_14_a, dollars(0))
        + max(line_14_b, dollars(0))
        + max(line_14_c, dollars(0))
        + max(line_14_d, dollars(0))
    )
    if total_underpayments <= dollars(150):
        return no_value(evidence=[col_label, line_label, line_cont, stop_inst])

    line_15_a = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_1",
        type="money",
    )
    line_15_b = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_2",
        type="money",
    )
    line_15_c = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_3",
        type="money",
    )
    line_16_a = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_6",
        type="money",
    )
    line_16_b = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_7",
        type="money",
    )
    line_16_c = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_8",
        type="money",
    )
    line_17_a = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_11",
        type="money",
    )
    line_17_b = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_12",
        type="money",
    )
    line_17_c = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_13",
        type="money",
    )

    met_a = (line_14_a <= dollars(0)) or (
        line_15_a is not None
        and (
            (line_16_a is not None and line_15_a >= line_16_a)
            or (line_17_a is not None and line_15_a >= line_17_a)
        )
    )
    met_b = (line_14_b <= dollars(0)) or (
        line_15_b is not None
        and (
            (line_16_b is not None and line_15_b >= line_16_b)
            or (line_17_b is not None and line_15_b >= line_17_b)
        )
    )
    met_c = (line_14_c <= dollars(0)) or (
        line_15_c is not None
        and (
            (line_16_c is not None and line_15_c >= line_16_c)
            or (line_17_c is not None and line_15_c >= line_17_c)
        )
    )
    if met_a and met_b and met_c:
        return no_value(
            evidence=[
                col_label,
                line_label,
                line_cont,
                stop_inst,
                proceed_inst,
                exc4_inst,
            ]
        )

    deductions = fact(
        context,
        "exception_4_child_and_dependent_care_expenses_and_other_deductions.col_c",
        type="money",
        label="Child and dependent care expenses and other deductions for period ended August 31, 2025",
        description="Actual child and dependent care expenses and other deductions from January 1 to August 31, 2025 (or July 31, 2025 for estates and trusts).",
    )
    if deductions is None:
        return no_value(
            evidence=[
                col_label,
                line_label,
                line_cont,
                stop_inst,
                proceed_inst,
                exc4_inst,
            ]
        )
    return value(
        deductions,
        evidence=[
            col_label,
            line_label,
            line_cont,
            stop_inst,
            proceed_inst,
            exc4_inst,
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_45",
    type="money",
    mode="copied",
)
def exemptions_claimed_line_19d_column_a(context):
    form_label = embedded(
        "d. Enter the Total Dollar Amount of Exemptions Claimed on Your"
    )
    return_label = embedded("Return")
    stop_inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "Line 14 - Subtract Line 13 from Line 7. If the total of the underpayments\n\non Line 14, Columns A through D, is $150 or less, stop here. You do\nnot owe the addition to tax. Enclose Form 760C with your return.",
    )
    proceed_inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0012",
        "If you did not meet an exception\nfor every period in which you computed an underpayment, proceed to\nException 3.",
    )
    exc4_inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0012",
        "Complete Lines 19a through 19g - Since Exception 4 cannot be applied to\n\nthe final installment period, enter amounts for the first three installment\nperiods only.",
    )

    line_14_a = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_75",
        type="money",
        blank="zero",
    )
    line_14_b = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_76",
        type="money",
        blank="zero",
    )
    line_14_c = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_77",
        type="money",
        blank="zero",
    )
    line_14_d = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_78",
        type="money",
        blank="zero",
    )
    total_underpayments = (
        max(line_14_a, dollars(0))
        + max(line_14_b, dollars(0))
        + max(line_14_c, dollars(0))
        + max(line_14_d, dollars(0))
    )
    if total_underpayments <= dollars(150):
        return no_value(evidence=[form_label, return_label, stop_inst])

    line_15_a = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_1",
        type="money",
    )
    line_15_b = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_2",
        type="money",
    )
    line_15_c = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_3",
        type="money",
    )
    line_16_a = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_6",
        type="money",
    )
    line_16_b = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_7",
        type="money",
    )
    line_16_c = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_8",
        type="money",
    )
    line_17_a = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_11",
        type="money",
    )
    line_17_b = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_12",
        type="money",
    )
    line_17_c = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_13",
        type="money",
    )

    met_a = (line_14_a <= dollars(0)) or (
        line_15_a is not None
        and (
            (line_16_a is not None and line_15_a >= line_16_a)
            or (line_17_a is not None and line_15_a >= line_17_a)
        )
    )
    met_b = (line_14_b <= dollars(0)) or (
        line_15_b is not None
        and (
            (line_16_b is not None and line_15_b >= line_16_b)
            or (line_17_b is not None and line_15_b >= line_17_b)
        )
    )
    met_c = (line_14_c <= dollars(0)) or (
        line_15_c is not None
        and (
            (line_16_c is not None and line_15_c >= line_16_c)
            or (line_17_c is not None and line_15_c >= line_17_c)
        )
    )
    if met_a and met_b and met_c:
        return no_value(
            evidence=[
                form_label,
                return_label,
                stop_inst,
                proceed_inst,
                exc4_inst,
            ]
        )

    exemptions_760 = semantic_value(
        context, "exemptions_total_amount", type="money"
    )
    if exemptions_760 is not None:
        return value(
            exemptions_760,
            evidence=[
                form_label,
                return_label,
                stop_inst,
                proceed_inst,
                exc4_inst,
            ],
        )

    exemptions_760py_primary = semantic_value(
        context, "prorated_exemptions.prorated_exemption_amount", type="money"
    )
    if exemptions_760py_primary is not None:
        exemptions_760py_spouse = semantic_value(
            context,
            "spouse.prorated_exemptions.prorated_exemption_amount",
            type="money",
            blank="zero",
        )
        return value(
            exemptions_760py_primary + exemptions_760py_spouse,
            evidence=[
                form_label,
                return_label,
                stop_inst,
                proceed_inst,
                exc4_inst,
            ],
        )

    exemptions_763 = semantic_value(
        context, "personal_exemptions_total_amount", type="money"
    )
    if exemptions_763 is not None:
        return value(
            exemptions_763,
            evidence=[
                form_label,
                return_label,
                stop_inst,
                proceed_inst,
                exc4_inst,
            ],
        )

    return no_value(
        evidence=[
            form_label,
            return_label,
            stop_inst,
            proceed_inst,
            exc4_inst,
        ]
    )


@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_46",
    type="money",
    mode="copied",
)
def exemptions_claimed_line_19d_column_b(context):
    form_label = embedded(
        "d. Enter the Total Dollar Amount of Exemptions Claimed on Your"
    )
    return_label = embedded("Return")
    stop_inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "Line 14 - Subtract Line 13 from Line 7. If the total of the underpayments\n\non Line 14, Columns A through D, is $150 or less, stop here. You do\nnot owe the addition to tax. Enclose Form 760C with your return.",
    )
    proceed_inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0012",
        "If you did not meet an exception\nfor every period in which you computed an underpayment, proceed to\nException 3.",
    )
    exc4_inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0012",
        "Complete Lines 19a through 19g - Since Exception 4 cannot be applied to\n\nthe final installment period, enter amounts for the first three installment\nperiods only.",
    )

    line_14_a = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_75",
        type="money",
        blank="zero",
    )
    line_14_b = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_76",
        type="money",
        blank="zero",
    )
    line_14_c = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_77",
        type="money",
        blank="zero",
    )
    line_14_d = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_78",
        type="money",
        blank="zero",
    )
    total_underpayments = (
        max(line_14_a, dollars(0))
        + max(line_14_b, dollars(0))
        + max(line_14_c, dollars(0))
        + max(line_14_d, dollars(0))
    )
    if total_underpayments <= dollars(150):
        return no_value(evidence=[form_label, return_label, stop_inst])

    line_15_a = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_1",
        type="money",
    )
    line_15_b = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_2",
        type="money",
    )
    line_15_c = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_3",
        type="money",
    )
    line_16_a = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_6",
        type="money",
    )
    line_16_b = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_7",
        type="money",
    )
    line_16_c = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_8",
        type="money",
    )
    line_17_a = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_11",
        type="money",
    )
    line_17_b = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_12",
        type="money",
    )
    line_17_c = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_13",
        type="money",
    )

    met_a = (line_14_a <= dollars(0)) or (
        line_15_a is not None
        and (
            (line_16_a is not None and line_15_a >= line_16_a)
            or (line_17_a is not None and line_15_a >= line_17_a)
        )
    )
    met_b = (line_14_b <= dollars(0)) or (
        line_15_b is not None
        and (
            (line_16_b is not None and line_15_b >= line_16_b)
            or (line_17_b is not None and line_15_b >= line_17_b)
        )
    )
    met_c = (line_14_c <= dollars(0)) or (
        line_15_c is not None
        and (
            (line_16_c is not None and line_15_c >= line_16_c)
            or (line_17_c is not None and line_15_c >= line_17_c)
        )
    )
    if met_a and met_b and met_c:
        return no_value(
            evidence=[
                form_label,
                return_label,
                stop_inst,
                proceed_inst,
                exc4_inst,
            ]
        )

    exemptions_760 = semantic_value(
        context, "exemptions_total_amount", type="money"
    )
    if exemptions_760 is not None:
        return value(
            exemptions_760,
            evidence=[
                form_label,
                return_label,
                stop_inst,
                proceed_inst,
                exc4_inst,
            ],
        )

    exemptions_760py_primary = semantic_value(
        context, "prorated_exemptions.prorated_exemption_amount", type="money"
    )
    if exemptions_760py_primary is not None:
        exemptions_760py_spouse = semantic_value(
            context,
            "spouse.prorated_exemptions.prorated_exemption_amount",
            type="money",
            blank="zero",
        )
        return value(
            exemptions_760py_primary + exemptions_760py_spouse,
            evidence=[
                form_label,
                return_label,
                stop_inst,
                proceed_inst,
                exc4_inst,
            ],
        )

    exemptions_763 = semantic_value(
        context, "personal_exemptions_total_amount", type="money"
    )
    if exemptions_763 is not None:
        return value(
            exemptions_763,
            evidence=[
                form_label,
                return_label,
                stop_inst,
                proceed_inst,
                exc4_inst,
            ],
        )

    return no_value(
        evidence=[
            form_label,
            return_label,
            stop_inst,
            proceed_inst,
            exc4_inst,
        ]
    )


@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_47",
    type="money",
    mode="copied",
)
def exemptions_claimed_line_19d_column_c(context):
    form_label = embedded(
        "d. Enter the Total Dollar Amount of Exemptions Claimed on Your"
    )
    return_label = embedded("Return")
    stop_inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "Line 14 - Subtract Line 13 from Line 7. If the total of the underpayments\n\non Line 14, Columns A through D, is $150 or less, stop here. You do\nnot owe the addition to tax. Enclose Form 760C with your return.",
    )
    proceed_inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0012",
        "If you did not meet an exception\nfor every period in which you computed an underpayment, proceed to\nException 3.",
    )
    exc4_inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0012",
        "Complete Lines 19a through 19g - Since Exception 4 cannot be applied to\n\nthe final installment period, enter amounts for the first three installment\nperiods only.",
    )

    line_14_a = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_75",
        type="money",
        blank="zero",
    )
    line_14_b = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_76",
        type="money",
        blank="zero",
    )
    line_14_c = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_77",
        type="money",
        blank="zero",
    )
    line_14_d = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_78",
        type="money",
        blank="zero",
    )
    total_underpayments = (
        max(line_14_a, dollars(0))
        + max(line_14_b, dollars(0))
        + max(line_14_c, dollars(0))
        + max(line_14_d, dollars(0))
    )
    if total_underpayments <= dollars(150):
        return no_value(evidence=[form_label, return_label, stop_inst])

    line_15_a = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_1",
        type="money",
    )
    line_15_b = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_2",
        type="money",
    )
    line_15_c = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_3",
        type="money",
    )
    line_16_a = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_6",
        type="money",
    )
    line_16_b = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_7",
        type="money",
    )
    line_16_c = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_8",
        type="money",
    )
    line_17_a = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_11",
        type="money",
    )
    line_17_b = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_12",
        type="money",
    )
    line_17_c = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_13",
        type="money",
    )

    met_a = (line_14_a <= dollars(0)) or (
        line_15_a is not None
        and (
            (line_16_a is not None and line_15_a >= line_16_a)
            or (line_17_a is not None and line_15_a >= line_17_a)
        )
    )
    met_b = (line_14_b <= dollars(0)) or (
        line_15_b is not None
        and (
            (line_16_b is not None and line_15_b >= line_16_b)
            or (line_17_b is not None and line_15_b >= line_17_b)
        )
    )
    met_c = (line_14_c <= dollars(0)) or (
        line_15_c is not None
        and (
            (line_16_c is not None and line_15_c >= line_16_c)
            or (line_17_c is not None and line_15_c >= line_17_c)
        )
    )
    if met_a and met_b and met_c:
        return no_value(
            evidence=[
                form_label,
                return_label,
                stop_inst,
                proceed_inst,
                exc4_inst,
            ]
        )

    exemptions_760 = semantic_value(
        context, "exemptions_total_amount", type="money"
    )
    if exemptions_760 is not None:
        return value(
            exemptions_760,
            evidence=[
                form_label,
                return_label,
                stop_inst,
                proceed_inst,
                exc4_inst,
            ],
        )

    exemptions_760py_primary = semantic_value(
        context, "prorated_exemptions.prorated_exemption_amount", type="money"
    )
    if exemptions_760py_primary is not None:
        exemptions_760py_spouse = semantic_value(
            context,
            "spouse.prorated_exemptions.prorated_exemption_amount",
            type="money",
            blank="zero",
        )
        return value(
            exemptions_760py_primary + exemptions_760py_spouse,
            evidence=[
                form_label,
                return_label,
                stop_inst,
                proceed_inst,
                exc4_inst,
            ],
        )

    exemptions_763 = semantic_value(
        context, "personal_exemptions_total_amount", type="money"
    )
    if exemptions_763 is not None:
        return value(
            exemptions_763,
            evidence=[
                form_label,
                return_label,
                stop_inst,
                proceed_inst,
                exc4_inst,
            ],
        )

    return no_value(
        evidence=[
            form_label,
            return_label,
            stop_inst,
            proceed_inst,
            exc4_inst,
        ]
    )


@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_48",
    type="money",
    mode="calculated",
    provides="exception_4_virginia_taxable_income_period_1",
)
def exception_4_virginia_taxable_income_line_19e_column_a(context):
    line_19a = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_36",
        type="money",
    )
    line_19b = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_39",
        type="money",
        blank="zero",
    )
    line_19c = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_42",
        type="money",
        blank="zero",
    )
    line_19d = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_45",
        type="money",
        blank="zero",
    )
    line_label = embedded("e. Virginia Taxable Income")
    formula_label = embedded("(Subtract Lines 19b, c and d from Line 19a.)")
    if line_19a is None:
        return no_value(evidence=[line_label, formula_label])
    taxable_income = max(line_19a - line_19b - line_19c - line_19d, dollars(0))
    return value(taxable_income, evidence=[line_label, formula_label])


@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_49",
    type="money",
    mode="calculated",
    provides="exception_4_virginia_taxable_income_period_2",
)
def exception_4_virginia_taxable_income_line_19e_column_b(context):
    line_19a = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_37",
        type="money",
    )
    line_19b = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_40",
        type="money",
        blank="zero",
    )
    line_19c = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_43",
        type="money",
        blank="zero",
    )
    line_19d = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_46",
        type="money",
        blank="zero",
    )
    line_label = embedded("e. Virginia Taxable Income")
    formula_label = embedded("(Subtract Lines 19b, c and d from Line 19a.)")
    if line_19a is None:
        return no_value(evidence=[line_label, formula_label])
    taxable_income = max(line_19a - line_19b - line_19c - line_19d, dollars(0))
    return value(taxable_income, evidence=[line_label, formula_label])


@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_50",
    type="money",
    mode="calculated",
    provides="exception_4_virginia_taxable_income_period_3",
)
def exception_4_virginia_taxable_income_line_19e_column_c(context):
    line_19a = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_38",
        type="money",
    )
    line_19b = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_41",
        type="money",
        blank="zero",
    )
    line_19c = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_44",
        type="money",
        blank="zero",
    )
    line_19d = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_47",
        type="money",
        blank="zero",
    )
    line_label = embedded("e. Virginia Taxable Income")
    formula_label = embedded("(Subtract Lines 19b, c and d from Line 19a.)")
    if line_19a is None:
        return no_value(evidence=[line_label, formula_label])
    taxable_income = max(line_19a - line_19b - line_19c - line_19d, dollars(0))
    return value(taxable_income, evidence=[line_label, formula_label])

@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_51",
    type="money",
    mode="calculated",
    provides="exception_4_virginia_tax_period_1",
)
def exception_4_virginia_tax_line_19f_column_a(context):
    line_19e = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_48",
        type="money",
    )
    col_label = embedded("April 30")
    line_label = embedded("f. Virginia Tax")
    note_label = embedded(
        "(Enter the Va. income tax on the amount(s) shown on Line 19e above.)"
    )
    inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0012",
        "Complete Lines 19a through 19g - Since Exception 4 cannot be applied to\n\nthe final installment period, enter amounts for the first three installment\nperiods only.",
    )
    if line_19e is None:
        return no_value(evidence=[col_label, line_label, note_label, inst])

    if line_19e <= dollars(0):
        tax = dollars(0)
    elif line_19e <= dollars(3000):
        tax = line_19e * 0.02
    elif line_19e <= dollars(5000):
        tax = dollars(60) + (line_19e - dollars(3000)) * 0.03
    elif line_19e <= dollars(17000):
        tax = dollars(120) + (line_19e - dollars(5000)) * 0.05
    else:
        tax = dollars(720) + (line_19e - dollars(17000)) * 0.0575

    return value(round_cents(tax), evidence=[col_label, line_label, note_label, inst])


@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_52",
    type="money",
    mode="calculated",
    provides="exception_4_virginia_tax_period_2",
)
def exception_4_virginia_tax_line_19f_column_b(context):
    line_19e = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_49",
        type="money",
    )
    col_label = embedded("May 31")
    line_label = embedded("f. Virginia Tax")
    note_label = embedded(
        "(Enter the Va. income tax on the amount(s) shown on Line 19e above.)"
    )
    inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0012",
        "Complete Lines 19a through 19g - Since Exception 4 cannot be applied to\n\nthe final installment period, enter amounts for the first three installment\nperiods only.",
    )
    if line_19e is None:
        return no_value(evidence=[col_label, line_label, note_label, inst])

    if line_19e <= dollars(0):
        tax = dollars(0)
    elif line_19e <= dollars(3000):
        tax = line_19e * 0.02
    elif line_19e <= dollars(5000):
        tax = dollars(60) + (line_19e - dollars(3000)) * 0.03
    elif line_19e <= dollars(17000):
        tax = dollars(120) + (line_19e - dollars(5000)) * 0.05
    else:
        tax = dollars(720) + (line_19e - dollars(17000)) * 0.0575

    return value(round_cents(tax), evidence=[col_label, line_label, note_label, inst])


@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_53",
    type="money",
    mode="calculated",
    provides="exception_4_virginia_tax_period_3",
)
def exception_4_virginia_tax_line_19f_column_c(context):
    line_19e = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_50",
        type="money",
    )
    col_label = embedded("August 31")
    line_label = embedded("f. Virginia Tax")
    note_label = embedded(
        "(Enter the Va. income tax on the amount(s) shown on Line 19e above.)"
    )
    inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0012",
        "Complete Lines 19a through 19g - Since Exception 4 cannot be applied to\n\nthe final installment period, enter amounts for the first three installment\nperiods only.",
    )
    if line_19e is None:
        return no_value(evidence=[col_label, line_label, note_label, inst])

    if line_19e <= dollars(0):
        tax = dollars(0)
    elif line_19e <= dollars(3000):
        tax = line_19e * 0.02
    elif line_19e <= dollars(5000):
        tax = dollars(60) + (line_19e - dollars(3000)) * 0.03
    elif line_19e <= dollars(17000):
        tax = dollars(120) + (line_19e - dollars(5000)) * 0.05
    else:
        tax = dollars(720) + (line_19e - dollars(17000)) * 0.0575

    return value(round_cents(tax), evidence=[col_label, line_label, note_label, inst])


@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_54",
    type="money",
    mode="calculated",
    provides="exception_4_installment_amount_period_1",
)
def exception_4_installment_amount_line_19g_column_a(context):
    line_19f = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_51",
        type="money",
    )
    col_label = embedded("April 30")
    line_label = embedded("g. Multiply Line 19f by 90% (.90) for Each Period")
    inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0012",
        "Compare the amount on Line 19g in each column with\nthe amount reported in the corresponding column on Line 15. If the\namount in any column on Line 15 equals or exceeds the amount reported\nin the corresponding column on Line 19g, you met the exception for\nthat period.",
    )
    if line_19f is None:
        return no_value(evidence=[col_label, line_label, inst])
    return value(round_cents(line_19f * 0.90), evidence=[col_label, line_label, inst])


@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_55",
    type="money",
    mode="calculated",
    provides="exception_4_installment_amount_period_2",
)
def exception_4_installment_amount_line_19g_column_b(context):
    line_19f = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_52",
        type="money",
    )
    col_label = embedded("May 31")
    line_label = embedded("g. Multiply Line 19f by 90% (.90) for Each Period")
    inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0012",
        "Compare the amount on Line 19g in each column with\nthe amount reported in the corresponding column on Line 15. If the\namount in any column on Line 15 equals or exceeds the amount reported\nin the corresponding column on Line 19g, you met the exception for\nthat period.",
    )
    if line_19f is None:
        return no_value(evidence=[col_label, line_label, inst])
    return value(round_cents(line_19f * 0.90), evidence=[col_label, line_label, inst])


@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_56",
    type="money",
    mode="calculated",
    provides="exception_4_installment_amount_period_3",
)
def exception_4_installment_amount_line_19g_column_c(context):
    line_19f = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_53",
        type="money",
    )
    col_label = embedded("August 31")
    line_label = embedded("g. Multiply Line 19f by 90% (.90) for Each Period")
    inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0012",
        "Compare the amount on Line 19g in each column with\nthe amount reported in the corresponding column on Line 15. If the\namount in any column on Line 15 equals or exceeds the amount reported\nin the corresponding column on Line 19g, you met the exception for\nthat period.",
    )
    if line_19f is None:
        return no_value(evidence=[col_label, line_label, inst])
    return value(round_cents(line_19f * 0.90), evidence=[col_label, line_label, inst])

@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_57",
    type="text",
    mode="calculated",
    provides="installment_underpayment_or_exception_period_1",
)
def installment_underpayment_or_exception_line_20_col_a(context):
    line_label = embedded("20. Amount of Underpayment From Line 14, Part I")
    line_14_inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "Line 14 - Subtract Line 13 from Line 7. If the total of the underpayments\n\non Line 14, Columns A through D, is $150 or less, stop here. You do\nnot owe the addition to tax. Enclose Form 760C with your return.",
    )
    line_14_a = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_75",
        type="money",
    )
    if line_14_a is None or line_14_a <= dollars(0):
        return no_value(evidence=[line_label, line_14_inst])

    line_14_b = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_76",
        type="money",
        blank="zero",
    )
    line_14_c = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_77",
        type="money",
        blank="zero",
    )
    line_14_d = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_78",
        type="money",
        blank="zero",
    )
    total_underpayments = (
        max(line_14_a, dollars(0))
        + max(line_14_b, dollars(0))
        + max(line_14_c, dollars(0))
        + max(line_14_d, dollars(0))
    )
    if total_underpayments <= dollars(150):
        return no_value(evidence=[line_label, line_14_inst])

    line_15 = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_1",
        type="money",
    )
    line_16 = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_6",
        type="money",
    )
    line_17 = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_11",
        type="money",
    )
    line_18g = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_33",
        type="money",
    )
    line_19g = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_54",
        type="money",
    )
    if line_15 is not None:
        if line_16 is not None and line_15 >= line_16:
            return value(text("Exception 1"), evidence=[line_label, line_14_inst])
        if line_17 is not None and line_15 >= line_17:
            return value(text("Exception 2"), evidence=[line_label, line_14_inst])
        if line_18g is not None and line_15 >= line_18g:
            return value(text("Exception 3"), evidence=[line_label, line_14_inst])
        if line_19g is not None and line_15 >= line_19g:
            return value(text("Exception 4"), evidence=[line_label, line_14_inst])

    return value(text(line_14_a), evidence=[line_label, line_14_inst])


@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_58",
    type="text",
    mode="calculated",
    provides="installment_underpayment_or_exception_period_2",
)
def installment_underpayment_or_exception_line_20_col_b(context):
    line_label = embedded("20. Amount of Underpayment From Line 14, Part I")
    line_14_inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "Line 14 - Subtract Line 13 from Line 7. If the total of the underpayments\n\non Line 14, Columns A through D, is $150 or less, stop here. You do\nnot owe the addition to tax. Enclose Form 760C with your return.",
    )
    line_14_b = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_76",
        type="money",
    )
    if line_14_b is None or line_14_b <= dollars(0):
        return no_value(evidence=[line_label, line_14_inst])

    line_14_a = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_75",
        type="money",
        blank="zero",
    )
    line_14_c = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_77",
        type="money",
        blank="zero",
    )
    line_14_d = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_78",
        type="money",
        blank="zero",
    )
    total_underpayments = (
        max(line_14_a, dollars(0))
        + max(line_14_b, dollars(0))
        + max(line_14_c, dollars(0))
        + max(line_14_d, dollars(0))
    )
    if total_underpayments <= dollars(150):
        return no_value(evidence=[line_label, line_14_inst])

    line_15 = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_2",
        type="money",
    )
    line_16 = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_7",
        type="money",
    )
    line_17 = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_12",
        type="money",
    )
    line_18g = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_34",
        type="money",
    )
    line_19g = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_55",
        type="money",
    )
    if line_15 is not None:
        if line_16 is not None and line_15 >= line_16:
            return value(text("Exception 1"), evidence=[line_label, line_14_inst])
        if line_17 is not None and line_15 >= line_17:
            return value(text("Exception 2"), evidence=[line_label, line_14_inst])
        if line_18g is not None and line_15 >= line_18g:
            return value(text("Exception 3"), evidence=[line_label, line_14_inst])
        if line_19g is not None and line_15 >= line_19g:
            return value(text("Exception 4"), evidence=[line_label, line_14_inst])

    return value(text(line_14_b), evidence=[line_label, line_14_inst])


@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_59",
    type="text",
    mode="calculated",
    provides="installment_underpayment_or_exception_period_3",
)
def installment_underpayment_or_exception_line_20_col_c(context):
    line_label = embedded("20. Amount of Underpayment From Line 14, Part I")
    line_14_inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "Line 14 - Subtract Line 13 from Line 7. If the total of the underpayments\n\non Line 14, Columns A through D, is $150 or less, stop here. You do\nnot owe the addition to tax. Enclose Form 760C with your return.",
    )
    line_14_c = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_77",
        type="money",
    )
    if line_14_c is None or line_14_c <= dollars(0):
        return no_value(evidence=[line_label, line_14_inst])

    line_14_a = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_75",
        type="money",
        blank="zero",
    )
    line_14_b = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_76",
        type="money",
        blank="zero",
    )
    line_14_d = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_78",
        type="money",
        blank="zero",
    )
    total_underpayments = (
        max(line_14_a, dollars(0))
        + max(line_14_b, dollars(0))
        + max(line_14_c, dollars(0))
        + max(line_14_d, dollars(0))
    )
    if total_underpayments <= dollars(150):
        return no_value(evidence=[line_label, line_14_inst])

    line_15 = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_3",
        type="money",
    )
    line_16 = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_8",
        type="money",
    )
    line_17 = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_13",
        type="money",
    )
    line_18g = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_35",
        type="money",
    )
    line_19g = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_56",
        type="money",
    )
    if line_15 is not None:
        if line_16 is not None and line_15 >= line_16:
            return value(text("Exception 1"), evidence=[line_label, line_14_inst])
        if line_17 is not None and line_15 >= line_17:
            return value(text("Exception 2"), evidence=[line_label, line_14_inst])
        if line_18g is not None and line_15 >= line_18g:
            return value(text("Exception 3"), evidence=[line_label, line_14_inst])
        if line_19g is not None and line_15 >= line_19g:
            return value(text("Exception 4"), evidence=[line_label, line_14_inst])

    return value(text(line_14_c), evidence=[line_label, line_14_inst])


@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_60",
    type="text",
    mode="calculated",
    provides="installment_underpayment_or_exception_period_4",
)
def installment_underpayment_or_exception_line_20_col_d(context):
    line_label = embedded("20. Amount of Underpayment From Line 14, Part I")
    line_14_inst = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "Line 14 - Subtract Line 13 from Line 7. If the total of the underpayments\n\non Line 14, Columns A through D, is $150 or less, stop here. You do\nnot owe the addition to tax. Enclose Form 760C with your return.",
    )
    line_14_d = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_78",
        type="money",
    )
    if line_14_d is None or line_14_d <= dollars(0):
        return no_value(evidence=[line_label, line_14_inst])

    line_14_a = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_75",
        type="money",
        blank="zero",
    )
    line_14_b = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_76",
        type="money",
        blank="zero",
    )
    line_14_c = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_77",
        type="money",
        blank="zero",
    )
    total_underpayments = (
        max(line_14_a, dollars(0))
        + max(line_14_b, dollars(0))
        + max(line_14_c, dollars(0))
        + max(line_14_d, dollars(0))
    )
    if total_underpayments <= dollars(150):
        return no_value(evidence=[line_label, line_14_inst])

    line_15 = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_4",
        type="money",
    )
    line_16 = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_9",
        type="money",
    )
    line_17 = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_14",
        type="money",
    )
    if line_15 is not None:
        if line_16 is not None and line_15 >= line_16:
            return value(text("Exception 1"), evidence=[line_label, line_14_inst])
        if line_17 is not None and line_15 >= line_17:
            return value(text("Exception 2"), evidence=[line_label, line_14_inst])

    return value(text(line_14_d), evidence=[line_label, line_14_inst])

@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_61",
    type="date",
    mode="calculated",
    provides="installment_payment_date_period_1",
)
def installment_payment_date_line_21_col_a(context):
    line_label = embedded("21. Date of Payment From Line 12, Part I")
    detail_label = embedded("payment or May 1, 2026, whichever is earlier.")
    due_label = embedded("May 1, 2025")
    inst_21 = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0013",
        "Line 21 - If you applied any payments on Part I, Line 12, to offset the\n\nunderpayments entered on Line 20, use the same date of payment used\non Line 12. Otherwise, use the actual date the tax was paid in full or\nMay 1, 2026, whichever is earlier.",
    )
    inst_13 = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "Line 13 - Enter the total timely payments reported on Lines 8, 9, 10, and 12.\n\nIn considering amounts from Line 12, compare the date of payment\nwith the installment due date.",
    )
    inst_exc = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0008",
        "If you meet an exception, the addition to tax is voided for that period.",
    )

    line_20 = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_57",
        type="text",
    )
    if line_20 is None or line_20 in (
        "Exception 1",
        "Exception 2",
        "Exception 3",
        "Exception 4",
    ):
        return no_value(evidence=[line_label, detail_label, inst_21, inst_exc])

    line_14 = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_75",
        type="money",
    )
    if line_14 is None or line_14 <= dollars(0):
        return no_value(evidence=[line_label, detail_label, inst_21])

    due_date = date("2025-05-01")
    may_1_2026 = date("2026-05-01")
    late_applied_total = dollars(0)
    selected_date = None

    a_month = field(
        context, "va.source_documents.2025_form_760c.page_1.field_39", type="text"
    )
    a_day = field(
        context, "va.source_documents.2025_form_760c.page_1.field_40", type="text"
    )
    a_year = field(
        context, "va.source_documents.2025_form_760c.page_1.field_41", type="text"
    )
    a_applied = field(
        context, "va.source_documents.2025_form_760c.page_1.field_43", type="money"
    )
    if (
        a_applied is not None
        and a_applied > dollars(0)
        and a_year is not None
        and a_month is not None
        and a_day is not None
    ):
        a_date = date(a_year + "-" + a_month + "-" + a_day)
        if a_date > due_date:
            late_applied_total = late_applied_total + a_applied
            if selected_date is None or a_date > selected_date:
                selected_date = a_date

    b_month = field(
        context, "va.source_documents.2025_form_760c.page_1.field_47", type="text"
    )
    b_day = field(
        context, "va.source_documents.2025_form_760c.page_1.field_48", type="text"
    )
    b_year = field(
        context, "va.source_documents.2025_form_760c.page_1.field_49", type="text"
    )
    b_applied = field(
        context, "va.source_documents.2025_form_760c.page_1.field_51", type="money"
    )
    if (
        b_applied is not None
        and b_applied > dollars(0)
        and b_year is not None
        and b_month is not None
        and b_day is not None
    ):
        b_date = date(b_year + "-" + b_month + "-" + b_day)
        if b_date > due_date:
            late_applied_total = late_applied_total + b_applied
            if selected_date is None or b_date > selected_date:
                selected_date = b_date

    c_month = field(
        context, "va.source_documents.2025_form_760c.page_1.field_55", type="text"
    )
    c_day = field(
        context, "va.source_documents.2025_form_760c.page_1.field_56", type="text"
    )
    c_year = field(
        context, "va.source_documents.2025_form_760c.page_1.field_57", type="text"
    )
    c_applied = field(
        context, "va.source_documents.2025_form_760c.page_1.field_59", type="money"
    )
    if (
        c_applied is not None
        and c_applied > dollars(0)
        and c_year is not None
        and c_month is not None
        and c_day is not None
    ):
        c_date = date(c_year + "-" + c_month + "-" + c_day)
        if c_date > due_date:
            late_applied_total = late_applied_total + c_applied
            if selected_date is None or c_date > selected_date:
                selected_date = c_date

    d_month = field(
        context, "va.source_documents.2025_form_760c.page_1.field_63", type="text"
    )
    d_day = field(
        context, "va.source_documents.2025_form_760c.page_1.field_64", type="text"
    )
    d_year = field(
        context, "va.source_documents.2025_form_760c.page_1.field_65", type="text"
    )
    d_applied = field(
        context, "va.source_documents.2025_form_760c.page_1.field_67", type="money"
    )
    if (
        d_applied is not None
        and d_applied > dollars(0)
        and d_year is not None
        and d_month is not None
        and d_day is not None
    ):
        d_date = date(d_year + "-" + d_month + "-" + d_day)
        if d_date > due_date:
            late_applied_total = late_applied_total + d_applied
            if selected_date is None or d_date > selected_date:
                selected_date = d_date

    if selected_date is not None and late_applied_total >= line_14:
        return value(
            min(selected_date, may_1_2026),
            evidence=[line_label, detail_label, due_label, inst_21, inst_13],
        )

    tax_paid_in_full_date = fact(
        context,
        "tax_paid_in_full_date",
        type="date",
        label="Date 2025 income tax was paid in full",
        description="Actual date your 2025 Virginia income tax was paid in full.",
    )
    if tax_paid_in_full_date is None:
        return value(
            may_1_2026,
            evidence=[line_label, detail_label, due_label, inst_21, inst_13],
        )
    return value(
        min(tax_paid_in_full_date, may_1_2026),
        evidence=[line_label, detail_label, due_label, inst_21, inst_13],
    )


@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_62",
    type="date",
    mode="calculated",
    provides="installment_payment_date_period_2",
)
def installment_payment_date_line_21_col_b(context):
    line_label = embedded("21. Date of Payment From Line 12, Part I")
    detail_label = embedded("payment or May 1, 2026, whichever is earlier.")
    due_label = embedded("June 15, 2025")
    inst_21 = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0013",
        "Line 21 - If you applied any payments on Part I, Line 12, to offset the\n\nunderpayments entered on Line 20, use the same date of payment used\non Line 12. Otherwise, use the actual date the tax was paid in full or\nMay 1, 2026, whichever is earlier.",
    )
    inst_13 = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "Line 13 - Enter the total timely payments reported on Lines 8, 9, 10, and 12.\n\nIn considering amounts from Line 12, compare the date of payment\nwith the installment due date.",
    )
    inst_exc = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0008",
        "If you meet an exception, the addition to tax is voided for that period.",
    )

    line_20 = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_58",
        type="text",
    )
    if line_20 is None or line_20 in (
        "Exception 1",
        "Exception 2",
        "Exception 3",
        "Exception 4",
    ):
        return no_value(evidence=[line_label, detail_label, inst_21, inst_exc])

    line_14 = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_76",
        type="money",
    )
    if line_14 is None or line_14 <= dollars(0):
        return no_value(evidence=[line_label, detail_label, inst_21])

    due_date = date("2025-06-15")
    may_1_2026 = date("2026-05-01")
    late_applied_total = dollars(0)
    selected_date = None

    a_month = field(
        context, "va.source_documents.2025_form_760c.page_1.field_39", type="text"
    )
    a_day = field(
        context, "va.source_documents.2025_form_760c.page_1.field_40", type="text"
    )
    a_year = field(
        context, "va.source_documents.2025_form_760c.page_1.field_41", type="text"
    )
    a_applied = field(
        context, "va.source_documents.2025_form_760c.page_1.field_44", type="money"
    )
    if (
        a_applied is not None
        and a_applied > dollars(0)
        and a_year is not None
        and a_month is not None
        and a_day is not None
    ):
        a_date = date(a_year + "-" + a_month + "-" + a_day)
        if a_date > due_date:
            late_applied_total = late_applied_total + a_applied
            if selected_date is None or a_date > selected_date:
                selected_date = a_date

    b_month = field(
        context, "va.source_documents.2025_form_760c.page_1.field_47", type="text"
    )
    b_day = field(
        context, "va.source_documents.2025_form_760c.page_1.field_48", type="text"
    )
    b_year = field(
        context, "va.source_documents.2025_form_760c.page_1.field_49", type="text"
    )
    b_applied = field(
        context, "va.source_documents.2025_form_760c.page_1.field_52", type="money"
    )
    if (
        b_applied is not None
        and b_applied > dollars(0)
        and b_year is not None
        and b_month is not None
        and b_day is not None
    ):
        b_date = date(b_year + "-" + b_month + "-" + b_day)
        if b_date > due_date:
            late_applied_total = late_applied_total + b_applied
            if selected_date is None or b_date > selected_date:
                selected_date = b_date

    c_month = field(
        context, "va.source_documents.2025_form_760c.page_1.field_55", type="text"
    )
    c_day = field(
        context, "va.source_documents.2025_form_760c.page_1.field_56", type="text"
    )
    c_year = field(
        context, "va.source_documents.2025_form_760c.page_1.field_57", type="text"
    )
    c_applied = field(
        context, "va.source_documents.2025_form_760c.page_1.field_60", type="money"
    )
    if (
        c_applied is not None
        and c_applied > dollars(0)
        and c_year is not None
        and c_month is not None
        and c_day is not None
    ):
        c_date = date(c_year + "-" + c_month + "-" + c_day)
        if c_date > due_date:
            late_applied_total = late_applied_total + c_applied
            if selected_date is None or c_date > selected_date:
                selected_date = c_date

    d_month = field(
        context, "va.source_documents.2025_form_760c.page_1.field_63", type="text"
    )
    d_day = field(
        context, "va.source_documents.2025_form_760c.page_1.field_64", type="text"
    )
    d_year = field(
        context, "va.source_documents.2025_form_760c.page_1.field_65", type="text"
    )
    d_applied = field(
        context, "va.source_documents.2025_form_760c.page_1.field_68", type="money"
    )
    if (
        d_applied is not None
        and d_applied > dollars(0)
        and d_year is not None
        and d_month is not None
        and d_day is not None
    ):
        d_date = date(d_year + "-" + d_month + "-" + d_day)
        if d_date > due_date:
            late_applied_total = late_applied_total + d_applied
            if selected_date is None or d_date > selected_date:
                selected_date = d_date

    if selected_date is not None and late_applied_total >= line_14:
        return value(
            min(selected_date, may_1_2026),
            evidence=[line_label, detail_label, due_label, inst_21, inst_13],
        )

    tax_paid_in_full_date = fact(
        context,
        "tax_paid_in_full_date",
        type="date",
        label="Date 2025 income tax was paid in full",
        description="Actual date your 2025 Virginia income tax was paid in full.",
    )
    if tax_paid_in_full_date is None:
        return value(
            may_1_2026,
            evidence=[line_label, detail_label, due_label, inst_21, inst_13],
        )
    return value(
        min(tax_paid_in_full_date, may_1_2026),
        evidence=[line_label, detail_label, due_label, inst_21, inst_13],
    )


@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_63",
    type="date",
    mode="calculated",
    provides="installment_payment_date_period_3",
)
def installment_payment_date_line_21_col_c(context):
    line_label = embedded("21. Date of Payment From Line 12, Part I")
    detail_label = embedded("payment or May 1, 2026, whichever is earlier.")
    due_label = embedded("Sept. 15, 2025")
    inst_21 = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0013",
        "Line 21 - If you applied any payments on Part I, Line 12, to offset the\n\nunderpayments entered on Line 20, use the same date of payment used\non Line 12. Otherwise, use the actual date the tax was paid in full or\nMay 1, 2026, whichever is earlier.",
    )
    inst_13 = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "Line 13 - Enter the total timely payments reported on Lines 8, 9, 10, and 12.\n\nIn considering amounts from Line 12, compare the date of payment\nwith the installment due date.",
    )
    inst_exc = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0008",
        "If you meet an exception, the addition to tax is voided for that period.",
    )

    line_20 = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_59",
        type="text",
    )
    if line_20 is None or line_20 in (
        "Exception 1",
        "Exception 2",
        "Exception 3",
        "Exception 4",
    ):
        return no_value(evidence=[line_label, detail_label, inst_21, inst_exc])

    line_14 = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_77",
        type="money",
    )
    if line_14 is None or line_14 <= dollars(0):
        return no_value(evidence=[line_label, detail_label, inst_21])

    due_date = date("2025-09-15")
    may_1_2026 = date("2026-05-01")
    late_applied_total = dollars(0)
    selected_date = None

    a_month = field(
        context, "va.source_documents.2025_form_760c.page_1.field_39", type="text"
    )
    a_day = field(
        context, "va.source_documents.2025_form_760c.page_1.field_40", type="text"
    )
    a_year = field(
        context, "va.source_documents.2025_form_760c.page_1.field_41", type="text"
    )
    a_applied = field(
        context, "va.source_documents.2025_form_760c.page_1.field_45", type="money"
    )
    if (
        a_applied is not None
        and a_applied > dollars(0)
        and a_year is not None
        and a_month is not None
        and a_day is not None
    ):
        a_date = date(a_year + "-" + a_month + "-" + a_day)
        if a_date > due_date:
            late_applied_total = late_applied_total + a_applied
            if selected_date is None or a_date > selected_date:
                selected_date = a_date

    b_month = field(
        context, "va.source_documents.2025_form_760c.page_1.field_47", type="text"
    )
    b_day = field(
        context, "va.source_documents.2025_form_760c.page_1.field_48", type="text"
    )
    b_year = field(
        context, "va.source_documents.2025_form_760c.page_1.field_49", type="text"
    )
    b_applied = field(
        context, "va.source_documents.2025_form_760c.page_1.field_53", type="money"
    )
    if (
        b_applied is not None
        and b_applied > dollars(0)
        and b_year is not None
        and b_month is not None
        and b_day is not None
    ):
        b_date = date(b_year + "-" + b_month + "-" + b_day)
        if b_date > due_date:
            late_applied_total = late_applied_total + b_applied
            if selected_date is None or b_date > selected_date:
                selected_date = b_date

    c_month = field(
        context, "va.source_documents.2025_form_760c.page_1.field_55", type="text"
    )
    c_day = field(
        context, "va.source_documents.2025_form_760c.page_1.field_56", type="text"
    )
    c_year = field(
        context, "va.source_documents.2025_form_760c.page_1.field_57", type="text"
    )
    c_applied = field(
        context, "va.source_documents.2025_form_760c.page_1.field_61", type="money"
    )
    if (
        c_applied is not None
        and c_applied > dollars(0)
        and c_year is not None
        and c_month is not None
        and c_day is not None
    ):
        c_date = date(c_year + "-" + c_month + "-" + c_day)
        if c_date > due_date:
            late_applied_total = late_applied_total + c_applied
            if selected_date is None or c_date > selected_date:
                selected_date = c_date

    d_month = field(
        context, "va.source_documents.2025_form_760c.page_1.field_63", type="text"
    )
    d_day = field(
        context, "va.source_documents.2025_form_760c.page_1.field_64", type="text"
    )
    d_year = field(
        context, "va.source_documents.2025_form_760c.page_1.field_65", type="text"
    )
    d_applied = field(
        context, "va.source_documents.2025_form_760c.page_1.field_69", type="money"
    )
    if (
        d_applied is not None
        and d_applied > dollars(0)
        and d_year is not None
        and d_month is not None
        and d_day is not None
    ):
        d_date = date(d_year + "-" + d_month + "-" + d_day)
        if d_date > due_date:
            late_applied_total = late_applied_total + d_applied
            if selected_date is None or d_date > selected_date:
                selected_date = d_date

    if selected_date is not None and late_applied_total >= line_14:
        return value(
            min(selected_date, may_1_2026),
            evidence=[line_label, detail_label, due_label, inst_21, inst_13],
        )

    tax_paid_in_full_date = fact(
        context,
        "tax_paid_in_full_date",
        type="date",
        label="Date 2025 income tax was paid in full",
        description="Actual date your 2025 Virginia income tax was paid in full.",
    )
    if tax_paid_in_full_date is None:
        return value(
            may_1_2026,
            evidence=[line_label, detail_label, due_label, inst_21, inst_13],
        )
    return value(
        min(tax_paid_in_full_date, may_1_2026),
        evidence=[line_label, detail_label, due_label, inst_21, inst_13],
    )


@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_64",
    type="date",
    mode="calculated",
    provides="installment_payment_date_period_4",
)
def installment_payment_date_line_21_col_d(context):
    line_label = embedded("21. Date of Payment From Line 12, Part I")
    detail_label = embedded("payment or May 1, 2026, whichever is earlier.")
    due_label = embedded("Jan. 15, 2026")
    inst_21 = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0013",
        "Line 21 - If you applied any payments on Part I, Line 12, to offset the\n\nunderpayments entered on Line 20, use the same date of payment used\non Line 12. Otherwise, use the actual date the tax was paid in full or\nMay 1, 2026, whichever is earlier.",
    )
    inst_13 = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0007",
        "Line 13 - Enter the total timely payments reported on Lines 8, 9, 10, and 12.\n\nIn considering amounts from Line 12, compare the date of payment\nwith the installment due date.",
    )
    inst_exc = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0008",
        "If you meet an exception, the addition to tax is voided for that period.",
    )

    line_20 = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_60",
        type="text",
    )
    if line_20 is None or line_20 in (
        "Exception 1",
        "Exception 2",
        "Exception 3",
        "Exception 4",
    ):
        return no_value(evidence=[line_label, detail_label, inst_21, inst_exc])

    line_14 = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_78",
        type="money",
    )
    if line_14 is None or line_14 <= dollars(0):
        return no_value(evidence=[line_label, detail_label, inst_21])

    due_date = date("2026-01-15")
    may_1_2026 = date("2026-05-01")
    late_applied_total = dollars(0)
    selected_date = None

    a_month = field(
        context, "va.source_documents.2025_form_760c.page_1.field_39", type="text"
    )
    a_day = field(
        context, "va.source_documents.2025_form_760c.page_1.field_40", type="text"
    )
    a_year = field(
        context, "va.source_documents.2025_form_760c.page_1.field_41", type="text"
    )
    a_applied = field(
        context, "va.source_documents.2025_form_760c.page_1.field_46", type="money"
    )
    if (
        a_applied is not None
        and a_applied > dollars(0)
        and a_year is not None
        and a_month is not None
        and a_day is not None
    ):
        a_date = date(a_year + "-" + a_month + "-" + a_day)
        if a_date > due_date:
            late_applied_total = late_applied_total + a_applied
            if selected_date is None or a_date > selected_date:
                selected_date = a_date

    b_month = field(
        context, "va.source_documents.2025_form_760c.page_1.field_47", type="text"
    )
    b_day = field(
        context, "va.source_documents.2025_form_760c.page_1.field_48", type="text"
    )
    b_year = field(
        context, "va.source_documents.2025_form_760c.page_1.field_49", type="text"
    )
    b_applied = field(
        context, "va.source_documents.2025_form_760c.page_1.field_54", type="money"
    )
    if (
        b_applied is not None
        and b_applied > dollars(0)
        and b_year is not None
        and b_month is not None
        and b_day is not None
    ):
        b_date = date(b_year + "-" + b_month + "-" + b_day)
        if b_date > due_date:
            late_applied_total = late_applied_total + b_applied
            if selected_date is None or b_date > selected_date:
                selected_date = b_date

    c_month = field(
        context, "va.source_documents.2025_form_760c.page_1.field_55", type="text"
    )
    c_day = field(
        context, "va.source_documents.2025_form_760c.page_1.field_56", type="text"
    )
    c_year = field(
        context, "va.source_documents.2025_form_760c.page_1.field_57", type="text"
    )
    c_applied = field(
        context, "va.source_documents.2025_form_760c.page_1.field_62", type="money"
    )
    if (
        c_applied is not None
        and c_applied > dollars(0)
        and c_year is not None
        and c_month is not None
        and c_day is not None
    ):
        c_date = date(c_year + "-" + c_month + "-" + c_day)
        if c_date > due_date:
            late_applied_total = late_applied_total + c_applied
            if selected_date is None or c_date > selected_date:
                selected_date = c_date

    d_month = field(
        context, "va.source_documents.2025_form_760c.page_1.field_63", type="text"
    )
    d_day = field(
        context, "va.source_documents.2025_form_760c.page_1.field_64", type="text"
    )
    d_year = field(
        context, "va.source_documents.2025_form_760c.page_1.field_65", type="text"
    )
    d_applied = field(
        context, "va.source_documents.2025_form_760c.page_1.field_70", type="money"
    )
    if (
        d_applied is not None
        and d_applied > dollars(0)
        and d_year is not None
        and d_month is not None
        and d_day is not None
    ):
        d_date = date(d_year + "-" + d_month + "-" + d_day)
        if d_date > due_date:
            late_applied_total = late_applied_total + d_applied
            if selected_date is None or d_date > selected_date:
                selected_date = d_date

    if selected_date is not None and late_applied_total >= line_14:
        return value(
            min(selected_date, may_1_2026),
            evidence=[line_label, detail_label, due_label, inst_21, inst_13],
        )

    tax_paid_in_full_date = fact(
        context,
        "tax_paid_in_full_date",
        type="date",
        label="Date 2025 income tax was paid in full",
        description="Actual date your 2025 Virginia income tax was paid in full.",
    )
    if tax_paid_in_full_date is None:
        return value(
            may_1_2026,
            evidence=[line_label, detail_label, due_label, inst_21, inst_13],
        )
    return value(
        min(tax_paid_in_full_date, may_1_2026),
        evidence=[line_label, detail_label, due_label, inst_21, inst_13],
    )

@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_65",
    type="whole_number",
    mode="calculated",
    provides="number_of_days_after_installment_due_date_period_1",
)
def number_of_days_after_due_date_line_22_column_a(context):
    label = embedded("22. Number of Days After Installment Due Date Through Date Paid or May")
    cap_text = embedded("1, 2026, Whichever Is Earlier (if May 1, 2026, is earlier, enter 365, 320,")
    cap_text_2 = embedded("228, and 106, respectively)")
    due_text = embedded("A May 1, 2025_20. Amount of Underpayment From Line 14, Part I")
    line_21 = field(context, "va.source_documents.2025_form_760c.page_2.field_61", type="date")
    if line_21 is None:
        return no_value(evidence=[label, due_text])
    if line_21 >= date("2026-05-01"):
        return value(whole_number(365), evidence=[label, cap_text, cap_text_2])
    due = date("2025-05-01")
    if line_21 <= due:
        return value(whole_number(0), evidence=[label, due_text])
    days = whole_number(0)
    for ym in (
        "2025-05", "2025-06", "2025-07", "2025-08", "2025-09", "2025-10",
        "2025-11", "2025-12", "2026-01", "2026-02", "2026-03", "2026-04",
    ):
        for dd in (
            "01", "02", "03", "04", "05", "06", "07", "08", "09", "10",
            "11", "12", "13", "14", "15", "16", "17", "18", "19", "20",
            "21", "22", "23", "24", "25", "26", "27", "28", "29", "30",
            "31",
        ):
            valid = True
            if ym == "2026-02" and dd in ("29", "30", "31"):
                valid = False
            if ym in ("2025-06", "2025-09", "2025-11", "2026-04") and dd == "31":
                valid = False
            if valid:
                d = date(ym + "-" + dd)
                if d > due and d <= line_21:
                    days = days + whole_number(1)
    return value(days, evidence=[label, due_text])


@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_66",
    type="whole_number",
    mode="calculated",
    provides="number_of_days_after_installment_due_date_period_2",
)
def number_of_days_after_due_date_line_22_column_b(context):
    label = embedded("22. Number of Days After Installment Due Date Through Date Paid or May")
    cap_text = embedded("1, 2026, Whichever Is Earlier (if May 1, 2026, is earlier, enter 365, 320,")
    cap_text_2 = embedded("228, and 106, respectively)")
    due_text = embedded("B June 15, 2025_20. Amount of Underpayment From Line 14, Part I")
    line_21 = field(context, "va.source_documents.2025_form_760c.page_2.field_62", type="date")
    if line_21 is None:
        return no_value(evidence=[label, due_text])
    if line_21 >= date("2026-05-01"):
        return value(whole_number(320), evidence=[label, cap_text, cap_text_2])
    due = date("2025-06-15")
    if line_21 <= due:
        return value(whole_number(0), evidence=[label, due_text])
    days = whole_number(0)
    for ym in (
        "2025-05", "2025-06", "2025-07", "2025-08", "2025-09", "2025-10",
        "2025-11", "2025-12", "2026-01", "2026-02", "2026-03", "2026-04",
    ):
        for dd in (
            "01", "02", "03", "04", "05", "06", "07", "08", "09", "10",
            "11", "12", "13", "14", "15", "16", "17", "18", "19", "20",
            "21", "22", "23", "24", "25", "26", "27", "28", "29", "30",
            "31",
        ):
            valid = True
            if ym == "2026-02" and dd in ("29", "30", "31"):
                valid = False
            if ym in ("2025-06", "2025-09", "2025-11", "2026-04") and dd == "31":
                valid = False
            if valid:
                d = date(ym + "-" + dd)
                if d > due and d <= line_21:
                    days = days + whole_number(1)
    return value(days, evidence=[label, due_text])


@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_67",
    type="whole_number",
    mode="calculated",
    provides="number_of_days_after_installment_due_date_period_3",
)
def number_of_days_after_due_date_line_22_column_c(context):
    label = embedded("22. Number of Days After Installment Due Date Through Date Paid or May")
    cap_text = embedded("1, 2026, Whichever Is Earlier (if May 1, 2026, is earlier, enter 365, 320,")
    cap_text_2 = embedded("228, and 106, respectively)")
    due_text = embedded("C Sept. 15, 2025_20. Amount of Underpayment From Line 14, Part I")
    line_21 = field(context, "va.source_documents.2025_form_760c.page_2.field_63", type="date")
    if line_21 is None:
        return no_value(evidence=[label, due_text])
    if line_21 >= date("2026-05-01"):
        return value(whole_number(228), evidence=[label, cap_text, cap_text_2])
    due = date("2025-09-15")
    if line_21 <= due:
        return value(whole_number(0), evidence=[label, due_text])
    days = whole_number(0)
    for ym in (
        "2025-05", "2025-06", "2025-07", "2025-08", "2025-09", "2025-10",
        "2025-11", "2025-12", "2026-01", "2026-02", "2026-03", "2026-04",
    ):
        for dd in (
            "01", "02", "03", "04", "05", "06", "07", "08", "09", "10",
            "11", "12", "13", "14", "15", "16", "17", "18", "19", "20",
            "21", "22", "23", "24", "25", "26", "27", "28", "29", "30",
            "31",
        ):
            valid = True
            if ym == "2026-02" and dd in ("29", "30", "31"):
                valid = False
            if ym in ("2025-06", "2025-09", "2025-11", "2026-04") and dd == "31":
                valid = False
            if valid:
                d = date(ym + "-" + dd)
                if d > due and d <= line_21:
                    days = days + whole_number(1)
    return value(days, evidence=[label, due_text])


@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_68",
    type="whole_number",
    mode="calculated",
    provides="number_of_days_after_installment_due_date_period_4",
)
def number_of_days_after_due_date_line_22_column_d(context):
    label = embedded("22. Number of Days After Installment Due Date Through Date Paid or May")
    cap_text = embedded("1, 2026, Whichever Is Earlier (if May 1, 2026, is earlier, enter 365, 320,")
    cap_text_2 = embedded("228, and 106, respectively)")
    due_text = embedded("D Jan. 15, 2026_20. Amount of Underpayment From Line 14, Part I")
    line_21 = field(context, "va.source_documents.2025_form_760c.page_2.field_64", type="date")
    if line_21 is None:
        return no_value(evidence=[label, due_text])
    if line_21 >= date("2026-05-01"):
        return value(whole_number(106), evidence=[label, cap_text, cap_text_2])
    due = date("2026-01-15")
    if line_21 <= due:
        return value(whole_number(0), evidence=[label, due_text])
    days = whole_number(0)
    for ym in (
        "2025-05", "2025-06", "2025-07", "2025-08", "2025-09", "2025-10",
        "2025-11", "2025-12", "2026-01", "2026-02", "2026-03", "2026-04",
    ):
        for dd in (
            "01", "02", "03", "04", "05", "06", "07", "08", "09", "10",
            "11", "12", "13", "14", "15", "16", "17", "18", "19", "20",
            "21", "22", "23", "24", "25", "26", "27", "28", "29", "30",
            "31",
        ):
            valid = True
            if ym == "2026-02" and dd in ("29", "30", "31"):
                valid = False
            if ym in ("2025-06", "2025-09", "2025-11", "2026-04") and dd == "31":
                valid = False
            if valid:
                d = date(ym + "-" + dd)
                if d > due and d <= line_21:
                    days = days + whole_number(1)
    return value(days, evidence=[label, due_text])

@field_rule(target='va.source_documents.2025_form_760c.page_2.field_69', type='rate', mode='calculated', provides='installment_underpayment_rate_period_1')
def installment_underpayment_rate_period_1(context):
    line_22 = field(context, 'va.source_documents.2025_form_760c.page_2.field_65', type='whole_number')
    evidence = [embedded('23. Multiply the Number of Days in Each Column on Line 22 by the Daily'), embedded('Rate .00025 (9% Per Annum)')]
    if line_22 is None:
        return no_value(evidence=[embedded('23. Multiply the Number of Days in Each Column on Line 22 by the Daily'), embedded('Rate .00025 (9% Per Annum)')])
    return value(line_22 * 0.00025, evidence=[embedded('23. Multiply the Number of Days in Each Column on Line 22 by the Daily'), embedded('Rate .00025 (9% Per Annum)')])

@field_rule(target='va.source_documents.2025_form_760c.page_2.field_70', type='rate', mode='calculated', provides='installment_underpayment_rate_period_2')
def installment_underpayment_rate_period_2(context):
    line_22 = field(context, 'va.source_documents.2025_form_760c.page_2.field_66', type='whole_number')
    evidence = [embedded('23. Multiply the Number of Days in Each Column on Line 22 by the Daily'), embedded('Rate .00025 (9% Per Annum)')]
    if line_22 is None:
        return no_value(evidence=[embedded('23. Multiply the Number of Days in Each Column on Line 22 by the Daily'), embedded('Rate .00025 (9% Per Annum)')])
    return value(line_22 * 0.00025, evidence=[embedded('23. Multiply the Number of Days in Each Column on Line 22 by the Daily'), embedded('Rate .00025 (9% Per Annum)')])

@field_rule(target='va.source_documents.2025_form_760c.page_2.field_71', type='rate', mode='calculated', provides='installment_underpayment_rate_period_3')
def installment_underpayment_rate_period_3(context):
    line_22 = field(context, 'va.source_documents.2025_form_760c.page_2.field_67', type='whole_number')
    evidence = [embedded('23. Multiply the Number of Days in Each Column on Line 22 by the Daily'), embedded('Rate .00025 (9% Per Annum)')]
    if line_22 is None:
        return no_value(evidence=[embedded('23. Multiply the Number of Days in Each Column on Line 22 by the Daily'), embedded('Rate .00025 (9% Per Annum)')])
    return value(line_22 * 0.00025, evidence=[embedded('23. Multiply the Number of Days in Each Column on Line 22 by the Daily'), embedded('Rate .00025 (9% Per Annum)')])

@field_rule(target='va.source_documents.2025_form_760c.page_2.field_72', type='rate', mode='calculated', provides='installment_underpayment_rate_period_4')
def installment_underpayment_rate_period_4(context):
    line_22 = field(context, 'va.source_documents.2025_form_760c.page_2.field_68', type='whole_number')
    evidence = [embedded('23. Multiply the Number of Days in Each Column on Line 22 by the Daily'), embedded('Rate .00025 (9% Per Annum)')]
    if line_22 is None:
        return no_value(evidence=[embedded('23. Multiply the Number of Days in Each Column on Line 22 by the Daily'), embedded('Rate .00025 (9% Per Annum)')])
    return value(line_22 * 0.00025, evidence=[embedded('23. Multiply the Number of Days in Each Column on Line 22 by the Daily'), embedded('Rate .00025 (9% Per Annum)')])

@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_73",
    type="money",
    mode="calculated",
    provides="installment_addition_to_tax_period_1",
)
def installment_addition_to_tax_line_24_col_a(context):
    line_label = embedded("24. Multiply the Amount on Line 20 by Line 23 for Each Column")
    due_label = embedded("A May 1, 2025_20. Amount of Underpayment From Line 14, Part I")
    days_label = embedded(
        "22. Number of Days After Installment Due Date Through Date Paid or May 1, 2026, Whichever Is Earlier (if May 1, 2026, is earlier, enter 365, 320, 228, and 106, respectively)"
    )
    rate_label = embedded(
        "23. Multiply the Number of Days in Each Column on Line 22 by the Daily Rate .00025 (9% Per Annum)"
    )
    inst_exc = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0008",
        "If you meet an exception, the addition to tax is voided for that period.",
    )
    inst_21 = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0013",
        "Otherwise, use the actual date the tax was paid in full or\nMay 1, 2026, whichever is earlier.",
    )
    inst_multi = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0013",
        "If you applied more than one payment\nper installment period to offset an underpayment, you must compute\nthe addition to tax separately for each payment applied.",
    )

    line_20 = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_57",
        type="text",
    )
    if line_20 is None:
        return no_value(evidence=[line_label, due_label])
    if line_20 in ("Exception 1", "Exception 2", "Exception 3", "Exception 4"):
        return value(dollars(0), evidence=[line_label, due_label, inst_exc])

    line_14 = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_75",
        type="money",
    )
    if line_14 is None or line_14 <= dollars(0):
        return no_value(evidence=[line_label, due_label])

    due = date("2025-05-01")
    may_1_2026 = date("2026-05-01")
    cap_days = whole_number(365)
    remaining = line_14

    a_month = field(
        context, "va.source_documents.2025_form_760c.page_1.field_39", type="text"
    )
    a_day = field(
        context, "va.source_documents.2025_form_760c.page_1.field_40", type="text"
    )
    a_year = field(
        context, "va.source_documents.2025_form_760c.page_1.field_41", type="text"
    )
    a_applied = field(
        context, "va.source_documents.2025_form_760c.page_1.field_43", type="money"
    )
    a_portion = dollars(0)
    a_end = None
    if (
        a_applied is not None
        and a_applied > dollars(0)
        and a_year is not None
        and a_month is not None
        and a_day is not None
    ):
        a_date = date(a_year + "-" + a_month + "-" + a_day)
        if a_date > due and remaining > dollars(0):
            a_portion = min(a_applied, remaining)
            remaining = remaining - a_portion
            a_end = min(a_date, may_1_2026)

    b_month = field(
        context, "va.source_documents.2025_form_760c.page_1.field_47", type="text"
    )
    b_day = field(
        context, "va.source_documents.2025_form_760c.page_1.field_48", type="text"
    )
    b_year = field(
        context, "va.source_documents.2025_form_760c.page_1.field_49", type="text"
    )
    b_applied = field(
        context, "va.source_documents.2025_form_760c.page_1.field_51", type="money"
    )
    b_portion = dollars(0)
    b_end = None
    if (
        b_applied is not None
        and b_applied > dollars(0)
        and b_year is not None
        and b_month is not None
        and b_day is not None
    ):
        b_date = date(b_year + "-" + b_month + "-" + b_day)
        if b_date > due and remaining > dollars(0):
            b_portion = min(b_applied, remaining)
            remaining = remaining - b_portion
            b_end = min(b_date, may_1_2026)

    c_month = field(
        context, "va.source_documents.2025_form_760c.page_1.field_55", type="text"
    )
    c_day = field(
        context, "va.source_documents.2025_form_760c.page_1.field_56", type="text"
    )
    c_year = field(
        context, "va.source_documents.2025_form_760c.page_1.field_57", type="text"
    )
    c_applied = field(
        context, "va.source_documents.2025_form_760c.page_1.field_59", type="money"
    )
    c_portion = dollars(0)
    c_end = None
    if (
        c_applied is not None
        and c_applied > dollars(0)
        and c_year is not None
        and c_month is not None
        and c_day is not None
    ):
        c_date = date(c_year + "-" + c_month + "-" + c_day)
        if c_date > due and remaining > dollars(0):
            c_portion = min(c_applied, remaining)
            remaining = remaining - c_portion
            c_end = min(c_date, may_1_2026)

    d_month = field(
        context, "va.source_documents.2025_form_760c.page_1.field_63", type="text"
    )
    d_day = field(
        context, "va.source_documents.2025_form_760c.page_1.field_64", type="text"
    )
    d_year = field(
        context, "va.source_documents.2025_form_760c.page_1.field_65", type="text"
    )
    d_applied = field(
        context, "va.source_documents.2025_form_760c.page_1.field_67", type="money"
    )
    d_portion = dollars(0)
    d_end = None
    if (
        d_applied is not None
        and d_applied > dollars(0)
        and d_year is not None
        and d_month is not None
        and d_day is not None
    ):
        d_date = date(d_year + "-" + d_month + "-" + d_day)
        if d_date > due and remaining > dollars(0):
            d_portion = min(d_applied, remaining)
            remaining = remaining - d_portion
            d_end = min(d_date, may_1_2026)

    rem_end = None
    if remaining > dollars(0):
        tax_paid_in_full_date = fact(
            context,
            "tax_paid_in_full_date",
            type="date",
            label="Date 2025 income tax was paid in full",
            description="Actual date your 2025 Virginia income tax was paid in full.",
        )
        if tax_paid_in_full_date is None:
            rem_end = may_1_2026
        else:
            rem_end = min(tax_paid_in_full_date, may_1_2026)

    a_days = cap_days if a_end is not None and a_end >= may_1_2026 else whole_number(0)
    b_days = cap_days if b_end is not None and b_end >= may_1_2026 else whole_number(0)
    c_days = cap_days if c_end is not None and c_end >= may_1_2026 else whole_number(0)
    d_days = cap_days if d_end is not None and d_end >= may_1_2026 else whole_number(0)
    rem_days = (
        cap_days if rem_end is not None and rem_end >= may_1_2026 else whole_number(0)
    )

    need_a = a_end is not None and a_end > due and a_end < may_1_2026
    need_b = b_end is not None and b_end > due and b_end < may_1_2026
    need_c = c_end is not None and c_end > due and c_end < may_1_2026
    need_d = d_end is not None and d_end > due and d_end < may_1_2026
    need_rem = rem_end is not None and rem_end > due and rem_end < may_1_2026

    if need_a or need_b or need_c or need_d or need_rem:
        for ym in (
            "2025-05",
            "2025-06",
            "2025-07",
            "2025-08",
            "2025-09",
            "2025-10",
            "2025-11",
            "2025-12",
            "2026-01",
            "2026-02",
            "2026-03",
            "2026-04",
        ):
            for dd in (
                "01", "02", "03", "04", "05", "06", "07", "08", "09", "10",
                "11", "12", "13", "14", "15", "16", "17", "18", "19", "20",
                "21", "22", "23", "24", "25", "26", "27", "28", "29", "30",
                "31",
            ):
                valid = True
                if ym == "2026-02" and dd in ("29", "30", "31"):
                    valid = False
                if ym in ("2025-06", "2025-09", "2025-11", "2026-04") and dd == "31":
                    valid = False
                if valid:
                    cur = date(ym + "-" + dd)
                    if cur > due:
                        if need_a and cur <= a_end:
                            a_days = a_days + whole_number(1)
                        if need_b and cur <= b_end:
                            b_days = b_days + whole_number(1)
                        if need_c and cur <= c_end:
                            c_days = c_days + whole_number(1)
                        if need_d and cur <= d_end:
                            d_days = d_days + whole_number(1)
                        if need_rem and cur <= rem_end:
                            rem_days = rem_days + whole_number(1)

    total = dollars(0)
    if a_portion > dollars(0):
        total = total + a_portion * a_days * 0.00025
    if b_portion > dollars(0):
        total = total + b_portion * b_days * 0.00025
    if c_portion > dollars(0):
        total = total + c_portion * c_days * 0.00025
    if d_portion > dollars(0):
        total = total + d_portion * d_days * 0.00025
    if remaining > dollars(0):
        total = total + remaining * rem_days * 0.00025

    return value(
        round_cents(total),
        evidence=[line_label, due_label, days_label, rate_label, inst_21, inst_multi],
    )


@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_74",
    type="money",
    mode="calculated",
    provides="installment_addition_to_tax_period_2",
)
def installment_addition_to_tax_line_24_col_b(context):
    line_label = embedded("24. Multiply the Amount on Line 20 by Line 23 for Each Column")
    due_label = embedded("B June 15, 2025_20. Amount of Underpayment From Line 14, Part I")
    days_label = embedded(
        "22. Number of Days After Installment Due Date Through Date Paid or May 1, 2026, Whichever Is Earlier (if May 1, 2026, is earlier, enter 365, 320, 228, and 106, respectively)"
    )
    rate_label = embedded(
        "23. Multiply the Number of Days in Each Column on Line 22 by the Daily Rate .00025 (9% Per Annum)"
    )
    inst_exc = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0008",
        "If you meet an exception, the addition to tax is voided for that period.",
    )
    inst_21 = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0013",
        "Otherwise, use the actual date the tax was paid in full or\nMay 1, 2026, whichever is earlier.",
    )
    inst_multi = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0013",
        "If you applied more than one payment\nper installment period to offset an underpayment, you must compute\nthe addition to tax separately for each payment applied.",
    )

    line_20 = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_58",
        type="text",
    )
    if line_20 is None:
        return no_value(evidence=[line_label, due_label])
    if line_20 in ("Exception 1", "Exception 2", "Exception 3", "Exception 4"):
        return value(dollars(0), evidence=[line_label, due_label, inst_exc])

    line_14 = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_76",
        type="money",
    )
    if line_14 is None or line_14 <= dollars(0):
        return no_value(evidence=[line_label, due_label])

    due = date("2025-06-15")
    may_1_2026 = date("2026-05-01")
    cap_days = whole_number(320)
    remaining = line_14

    a_month = field(
        context, "va.source_documents.2025_form_760c.page_1.field_39", type="text"
    )
    a_day = field(
        context, "va.source_documents.2025_form_760c.page_1.field_40", type="text"
    )
    a_year = field(
        context, "va.source_documents.2025_form_760c.page_1.field_41", type="text"
    )
    a_applied = field(
        context, "va.source_documents.2025_form_760c.page_1.field_44", type="money"
    )
    a_portion = dollars(0)
    a_end = None
    if (
        a_applied is not None
        and a_applied > dollars(0)
        and a_year is not None
        and a_month is not None
        and a_day is not None
    ):
        a_date = date(a_year + "-" + a_month + "-" + a_day)
        if a_date > due and remaining > dollars(0):
            a_portion = min(a_applied, remaining)
            remaining = remaining - a_portion
            a_end = min(a_date, may_1_2026)

    b_month = field(
        context, "va.source_documents.2025_form_760c.page_1.field_47", type="text"
    )
    b_day = field(
        context, "va.source_documents.2025_form_760c.page_1.field_48", type="text"
    )
    b_year = field(
        context, "va.source_documents.2025_form_760c.page_1.field_49", type="text"
    )
    b_applied = field(
        context, "va.source_documents.2025_form_760c.page_1.field_52", type="money"
    )
    b_portion = dollars(0)
    b_end = None
    if (
        b_applied is not None
        and b_applied > dollars(0)
        and b_year is not None
        and b_month is not None
        and b_day is not None
    ):
        b_date = date(b_year + "-" + b_month + "-" + b_day)
        if b_date > due and remaining > dollars(0):
            b_portion = min(b_applied, remaining)
            remaining = remaining - b_portion
            b_end = min(b_date, may_1_2026)

    c_month = field(
        context, "va.source_documents.2025_form_760c.page_1.field_55", type="text"
    )
    c_day = field(
        context, "va.source_documents.2025_form_760c.page_1.field_56", type="text"
    )
    c_year = field(
        context, "va.source_documents.2025_form_760c.page_1.field_57", type="text"
    )
    c_applied = field(
        context, "va.source_documents.2025_form_760c.page_1.field_60", type="money"
    )
    c_portion = dollars(0)
    c_end = None
    if (
        c_applied is not None
        and c_applied > dollars(0)
        and c_year is not None
        and c_month is not None
        and c_day is not None
    ):
        c_date = date(c_year + "-" + c_month + "-" + c_day)
        if c_date > due and remaining > dollars(0):
            c_portion = min(c_applied, remaining)
            remaining = remaining - c_portion
            c_end = min(c_date, may_1_2026)

    d_month = field(
        context, "va.source_documents.2025_form_760c.page_1.field_63", type="text"
    )
    d_day = field(
        context, "va.source_documents.2025_form_760c.page_1.field_64", type="text"
    )
    d_year = field(
        context, "va.source_documents.2025_form_760c.page_1.field_65", type="text"
    )
    d_applied = field(
        context, "va.source_documents.2025_form_760c.page_1.field_68", type="money"
    )
    d_portion = dollars(0)
    d_end = None
    if (
        d_applied is not None
        and d_applied > dollars(0)
        and d_year is not None
        and d_month is not None
        and d_day is not None
    ):
        d_date = date(d_year + "-" + d_month + "-" + d_day)
        if d_date > due and remaining > dollars(0):
            d_portion = min(d_applied, remaining)
            remaining = remaining - d_portion
            d_end = min(d_date, may_1_2026)

    rem_end = None
    if remaining > dollars(0):
        tax_paid_in_full_date = fact(
            context,
            "tax_paid_in_full_date",
            type="date",
            label="Date 2025 income tax was paid in full",
            description="Actual date your 2025 Virginia income tax was paid in full.",
        )
        if tax_paid_in_full_date is None:
            rem_end = may_1_2026
        else:
            rem_end = min(tax_paid_in_full_date, may_1_2026)

    a_days = cap_days if a_end is not None and a_end >= may_1_2026 else whole_number(0)
    b_days = cap_days if b_end is not None and b_end >= may_1_2026 else whole_number(0)
    c_days = cap_days if c_end is not None and c_end >= may_1_2026 else whole_number(0)
    d_days = cap_days if d_end is not None and d_end >= may_1_2026 else whole_number(0)
    rem_days = (
        cap_days if rem_end is not None and rem_end >= may_1_2026 else whole_number(0)
    )

    need_a = a_end is not None and a_end > due and a_end < may_1_2026
    need_b = b_end is not None and b_end > due and b_end < may_1_2026
    need_c = c_end is not None and c_end > due and c_end < may_1_2026
    need_d = d_end is not None and d_end > due and d_end < may_1_2026
    need_rem = rem_end is not None and rem_end > due and rem_end < may_1_2026

    if need_a or need_b or need_c or need_d or need_rem:
        for ym in (
            "2025-06",
            "2025-07",
            "2025-08",
            "2025-09",
            "2025-10",
            "2025-11",
            "2025-12",
            "2026-01",
            "2026-02",
            "2026-03",
            "2026-04",
        ):
            for dd in (
                "01", "02", "03", "04", "05", "06", "07", "08", "09", "10",
                "11", "12", "13", "14", "15", "16", "17", "18", "19", "20",
                "21", "22", "23", "24", "25", "26", "27", "28", "29", "30",
                "31",
            ):
                valid = True
                if ym == "2026-02" and dd in ("29", "30", "31"):
                    valid = False
                if ym in ("2025-06", "2025-09", "2025-11", "2026-04") and dd == "31":
                    valid = False
                if valid:
                    cur = date(ym + "-" + dd)
                    if cur > due:
                        if need_a and cur <= a_end:
                            a_days = a_days + whole_number(1)
                        if need_b and cur <= b_end:
                            b_days = b_days + whole_number(1)
                        if need_c and cur <= c_end:
                            c_days = c_days + whole_number(1)
                        if need_d and cur <= d_end:
                            d_days = d_days + whole_number(1)
                        if need_rem and cur <= rem_end:
                            rem_days = rem_days + whole_number(1)

    total = dollars(0)
    if a_portion > dollars(0):
        total = total + a_portion * a_days * 0.00025
    if b_portion > dollars(0):
        total = total + b_portion * b_days * 0.00025
    if c_portion > dollars(0):
        total = total + c_portion * c_days * 0.00025
    if d_portion > dollars(0):
        total = total + d_portion * d_days * 0.00025
    if remaining > dollars(0):
        total = total + remaining * rem_days * 0.00025

    return value(
        round_cents(total),
        evidence=[line_label, due_label, days_label, rate_label, inst_21, inst_multi],
    )


@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_75",
    type="money",
    mode="calculated",
    provides="installment_addition_to_tax_period_3",
)
def installment_addition_to_tax_line_24_col_c(context):
    line_label = embedded("24. Multiply the Amount on Line 20 by Line 23 for Each Column")
    due_label = embedded("C Sept. 15, 2025_20. Amount of Underpayment From Line 14, Part I")
    days_label = embedded(
        "22. Number of Days After Installment Due Date Through Date Paid or May 1, 2026, Whichever Is Earlier (if May 1, 2026, is earlier, enter 365, 320, 228, and 106, respectively)"
    )
    rate_label = embedded(
        "23. Multiply the Number of Days in Each Column on Line 22 by the Daily Rate .00025 (9% Per Annum)"
    )
    inst_exc = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0008",
        "If you meet an exception, the addition to tax is voided for that period.",
    )
    inst_21 = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0013",
        "Otherwise, use the actual date the tax was paid in full or\nMay 1, 2026, whichever is earlier.",
    )
    inst_multi = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0013",
        "If you applied more than one payment\nper installment period to offset an underpayment, you must compute\nthe addition to tax separately for each payment applied.",
    )

    line_20 = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_59",
        type="text",
    )
    if line_20 is None:
        return no_value(evidence=[line_label, due_label])
    if line_20 in ("Exception 1", "Exception 2", "Exception 3", "Exception 4"):
        return value(dollars(0), evidence=[line_label, due_label, inst_exc])

    line_14 = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_77",
        type="money",
    )
    if line_14 is None or line_14 <= dollars(0):
        return no_value(evidence=[line_label, due_label])

    due = date("2025-09-15")
    may_1_2026 = date("2026-05-01")
    cap_days = whole_number(228)
    remaining = line_14

    a_month = field(
        context, "va.source_documents.2025_form_760c.page_1.field_39", type="text"
    )
    a_day = field(
        context, "va.source_documents.2025_form_760c.page_1.field_40", type="text"
    )
    a_year = field(
        context, "va.source_documents.2025_form_760c.page_1.field_41", type="text"
    )
    a_applied = field(
        context, "va.source_documents.2025_form_760c.page_1.field_45", type="money"
    )
    a_portion = dollars(0)
    a_end = None
    if (
        a_applied is not None
        and a_applied > dollars(0)
        and a_year is not None
        and a_month is not None
        and a_day is not None
    ):
        a_date = date(a_year + "-" + a_month + "-" + a_day)
        if a_date > due and remaining > dollars(0):
            a_portion = min(a_applied, remaining)
            remaining = remaining - a_portion
            a_end = min(a_date, may_1_2026)

    b_month = field(
        context, "va.source_documents.2025_form_760c.page_1.field_47", type="text"
    )
    b_day = field(
        context, "va.source_documents.2025_form_760c.page_1.field_48", type="text"
    )
    b_year = field(
        context, "va.source_documents.2025_form_760c.page_1.field_49", type="text"
    )
    b_applied = field(
        context, "va.source_documents.2025_form_760c.page_1.field_53", type="money"
    )
    b_portion = dollars(0)
    b_end = None
    if (
        b_applied is not None
        and b_applied > dollars(0)
        and b_year is not None
        and b_month is not None
        and b_day is not None
    ):
        b_date = date(b_year + "-" + b_month + "-" + b_day)
        if b_date > due and remaining > dollars(0):
            b_portion = min(b_applied, remaining)
            remaining = remaining - b_portion
            b_end = min(b_date, may_1_2026)

    c_month = field(
        context, "va.source_documents.2025_form_760c.page_1.field_55", type="text"
    )
    c_day = field(
        context, "va.source_documents.2025_form_760c.page_1.field_56", type="text"
    )
    c_year = field(
        context, "va.source_documents.2025_form_760c.page_1.field_57", type="text"
    )
    c_applied = field(
        context, "va.source_documents.2025_form_760c.page_1.field_61", type="money"
    )
    c_portion = dollars(0)
    c_end = None
    if (
        c_applied is not None
        and c_applied > dollars(0)
        and c_year is not None
        and c_month is not None
        and c_day is not None
    ):
        c_date = date(c_year + "-" + c_month + "-" + c_day)
        if c_date > due and remaining > dollars(0):
            c_portion = min(c_applied, remaining)
            remaining = remaining - c_portion
            c_end = min(c_date, may_1_2026)

    d_month = field(
        context, "va.source_documents.2025_form_760c.page_1.field_63", type="text"
    )
    d_day = field(
        context, "va.source_documents.2025_form_760c.page_1.field_64", type="text"
    )
    d_year = field(
        context, "va.source_documents.2025_form_760c.page_1.field_65", type="text"
    )
    d_applied = field(
        context, "va.source_documents.2025_form_760c.page_1.field_69", type="money"
    )
    d_portion = dollars(0)
    d_end = None
    if (
        d_applied is not None
        and d_applied > dollars(0)
        and d_year is not None
        and d_month is not None
        and d_day is not None
    ):
        d_date = date(d_year + "-" + d_month + "-" + d_day)
        if d_date > due and remaining > dollars(0):
            d_portion = min(d_applied, remaining)
            remaining = remaining - d_portion
            d_end = min(d_date, may_1_2026)

    rem_end = None
    if remaining > dollars(0):
        tax_paid_in_full_date = fact(
            context,
            "tax_paid_in_full_date",
            type="date",
            label="Date 2025 income tax was paid in full",
            description="Actual date your 2025 Virginia income tax was paid in full.",
        )
        if tax_paid_in_full_date is None:
            rem_end = may_1_2026
        else:
            rem_end = min(tax_paid_in_full_date, may_1_2026)

    a_days = cap_days if a_end is not None and a_end >= may_1_2026 else whole_number(0)
    b_days = cap_days if b_end is not None and b_end >= may_1_2026 else whole_number(0)
    c_days = cap_days if c_end is not None and c_end >= may_1_2026 else whole_number(0)
    d_days = cap_days if d_end is not None and d_end >= may_1_2026 else whole_number(0)
    rem_days = (
        cap_days if rem_end is not None and rem_end >= may_1_2026 else whole_number(0)
    )

    need_a = a_end is not None and a_end > due and a_end < may_1_2026
    need_b = b_end is not None and b_end > due and b_end < may_1_2026
    need_c = c_end is not None and c_end > due and c_end < may_1_2026
    need_d = d_end is not None and d_end > due and d_end < may_1_2026
    need_rem = rem_end is not None and rem_end > due and rem_end < may_1_2026

    if need_a or need_b or need_c or need_d or need_rem:
        for ym in (
            "2025-09",
            "2025-10",
            "2025-11",
            "2025-12",
            "2026-01",
            "2026-02",
            "2026-03",
            "2026-04",
        ):
            for dd in (
                "01", "02", "03", "04", "05", "06", "07", "08", "09", "10",
                "11", "12", "13", "14", "15", "16", "17", "18", "19", "20",
                "21", "22", "23", "24", "25", "26", "27", "28", "29", "30",
                "31",
            ):
                valid = True
                if ym == "2026-02" and dd in ("29", "30", "31"):
                    valid = False
                if ym in ("2025-09", "2025-11", "2026-04") and dd == "31":
                    valid = False
                if valid:
                    cur = date(ym + "-" + dd)
                    if cur > due:
                        if need_a and cur <= a_end:
                            a_days = a_days + whole_number(1)
                        if need_b and cur <= b_end:
                            b_days = b_days + whole_number(1)
                        if need_c and cur <= c_end:
                            c_days = c_days + whole_number(1)
                        if need_d and cur <= d_end:
                            d_days = d_days + whole_number(1)
                        if need_rem and cur <= rem_end:
                            rem_days = rem_days + whole_number(1)

    total = dollars(0)
    if a_portion > dollars(0):
        total = total + a_portion * a_days * 0.00025
    if b_portion > dollars(0):
        total = total + b_portion * b_days * 0.00025
    if c_portion > dollars(0):
        total = total + c_portion * c_days * 0.00025
    if d_portion > dollars(0):
        total = total + d_portion * d_days * 0.00025
    if remaining > dollars(0):
        total = total + remaining * rem_days * 0.00025

    return value(
        round_cents(total),
        evidence=[line_label, due_label, days_label, rate_label, inst_21, inst_multi],
    )


@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_76",
    type="money",
    mode="calculated",
    provides="installment_addition_to_tax_period_4",
)
def installment_addition_to_tax_line_24_col_d(context):
    line_label = embedded("24. Multiply the Amount on Line 20 by Line 23 for Each Column")
    due_label = embedded("D Jan. 15, 2026_20. Amount of Underpayment From Line 14, Part I")
    days_label = embedded(
        "22. Number of Days After Installment Due Date Through Date Paid or May 1, 2026, Whichever Is Earlier (if May 1, 2026, is earlier, enter 365, 320, 228, and 106, respectively)"
    )
    rate_label = embedded(
        "23. Multiply the Number of Days in Each Column on Line 22 by the Daily Rate .00025 (9% Per Annum)"
    )
    inst_exc = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0008",
        "If you meet an exception, the addition to tax is voided for that period.",
    )
    inst_21 = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0013",
        "Otherwise, use the actual date the tax was paid in full or\nMay 1, 2026, whichever is earlier.",
    )
    inst_multi = instruction(
        "va.source_documents.2025_form_760c_instructions.section_0013",
        "If you applied more than one payment\nper installment period to offset an underpayment, you must compute\nthe addition to tax separately for each payment applied.",
    )

    line_20 = field(
        context,
        "va.source_documents.2025_form_760c.page_2.field_60",
        type="text",
    )
    if line_20 is None:
        return no_value(evidence=[line_label, due_label])
    if line_20 in ("Exception 1", "Exception 2", "Exception 3", "Exception 4"):
        return value(dollars(0), evidence=[line_label, due_label, inst_exc])

    line_14 = field(
        context,
        "va.source_documents.2025_form_760c.page_1.field_78",
        type="money",
    )
    if line_14 is None or line_14 <= dollars(0):
        return no_value(evidence=[line_label, due_label])

    due = date("2026-01-15")
    may_1_2026 = date("2026-05-01")
    cap_days = whole_number(106)
    remaining = line_14

    a_month = field(
        context, "va.source_documents.2025_form_760c.page_1.field_39", type="text"
    )
    a_day = field(
        context, "va.source_documents.2025_form_760c.page_1.field_40", type="text"
    )
    a_year = field(
        context, "va.source_documents.2025_form_760c.page_1.field_41", type="text"
    )
    a_applied = field(
        context, "va.source_documents.2025_form_760c.page_1.field_46", type="money"
    )
    a_portion = dollars(0)
    a_end = None
    if (
        a_applied is not None
        and a_applied > dollars(0)
        and a_year is not None
        and a_month is not None
        and a_day is not None
    ):
        a_date = date(a_year + "-" + a_month + "-" + a_day)
        if a_date > due and remaining > dollars(0):
            a_portion = min(a_applied, remaining)
            remaining = remaining - a_portion
            a_end = min(a_date, may_1_2026)

    b_month = field(
        context, "va.source_documents.2025_form_760c.page_1.field_47", type="text"
    )
    b_day = field(
        context, "va.source_documents.2025_form_760c.page_1.field_48", type="text"
    )
    b_year = field(
        context, "va.source_documents.2025_form_760c.page_1.field_49", type="text"
    )
    b_applied = field(
        context, "va.source_documents.2025_form_760c.page_1.field_54", type="money"
    )
    b_portion = dollars(0)
    b_end = None
    if (
        b_applied is not None
        and b_applied > dollars(0)
        and b_year is not None
        and b_month is not None
        and b_day is not None
    ):
        b_date = date(b_year + "-" + b_month + "-" + b_day)
        if b_date > due and remaining > dollars(0):
            b_portion = min(b_applied, remaining)
            remaining = remaining - b_portion
            b_end = min(b_date, may_1_2026)

    c_month = field(
        context, "va.source_documents.2025_form_760c.page_1.field_55", type="text"
    )
    c_day = field(
        context, "va.source_documents.2025_form_760c.page_1.field_56", type="text"
    )
    c_year = field(
        context, "va.source_documents.2025_form_760c.page_1.field_57", type="text"
    )
    c_applied = field(
        context, "va.source_documents.2025_form_760c.page_1.field_62", type="money"
    )
    c_portion = dollars(0)
    c_end = None
    if (
        c_applied is not None
        and c_applied > dollars(0)
        and c_year is not None
        and c_month is not None
        and c_day is not None
    ):
        c_date = date(c_year + "-" + c_month + "-" + c_day)
        if c_date > due and remaining > dollars(0):
            c_portion = min(c_applied, remaining)
            remaining = remaining - c_portion
            c_end = min(c_date, may_1_2026)

    d_month = field(
        context, "va.source_documents.2025_form_760c.page_1.field_63", type="text"
    )
    d_day = field(
        context, "va.source_documents.2025_form_760c.page_1.field_64", type="text"
    )
    d_year = field(
        context, "va.source_documents.2025_form_760c.page_1.field_65", type="text"
    )
    d_applied = field(
        context, "va.source_documents.2025_form_760c.page_1.field_70", type="money"
    )
    d_portion = dollars(0)
    d_end = None
    if (
        d_applied is not None
        and d_applied > dollars(0)
        and d_year is not None
        and d_month is not None
        and d_day is not None
    ):
        d_date = date(d_year + "-" + d_month + "-" + d_day)
        if d_date > due and remaining > dollars(0):
            d_portion = min(d_applied, remaining)
            remaining = remaining - d_portion
            d_end = min(d_date, may_1_2026)

    rem_end = None
    if remaining > dollars(0):
        tax_paid_in_full_date = fact(
            context,
            "tax_paid_in_full_date",
            type="date",
            label="Date 2025 income tax was paid in full",
            description="Actual date your 2025 Virginia income tax was paid in full.",
        )
        if tax_paid_in_full_date is None:
            rem_end = may_1_2026
        else:
            rem_end = min(tax_paid_in_full_date, may_1_2026)

    a_days = cap_days if a_end is not None and a_end >= may_1_2026 else whole_number(0)
    b_days = cap_days if b_end is not None and b_end >= may_1_2026 else whole_number(0)
    c_days = cap_days if c_end is not None and c_end >= may_1_2026 else whole_number(0)
    d_days = cap_days if d_end is not None and d_end >= may_1_2026 else whole_number(0)
    rem_days = (
        cap_days if rem_end is not None and rem_end >= may_1_2026 else whole_number(0)
    )

    need_a = a_end is not None and a_end > due and a_end < may_1_2026
    need_b = b_end is not None and b_end > due and b_end < may_1_2026
    need_c = c_end is not None and c_end > due and c_end < may_1_2026
    need_d = d_end is not None and d_end > due and d_end < may_1_2026
    need_rem = rem_end is not None and rem_end > due and rem_end < may_1_2026

    if need_a or need_b or need_c or need_d or need_rem:
        for ym in (
            "2026-01",
            "2026-02",
            "2026-03",
            "2026-04",
        ):
            for dd in (
                "01", "02", "03", "04", "05", "06", "07", "08", "09", "10",
                "11", "12", "13", "14", "15", "16", "17", "18", "19", "20",
                "21", "22", "23", "24", "25", "26", "27", "28", "29", "30",
                "31",
            ):
                valid = True
                if ym == "2026-02" and dd in ("29", "30", "31"):
                    valid = False
                if ym == "2026-04" and dd == "31":
                    valid = False
                if valid:
                    cur = date(ym + "-" + dd)
                    if cur > due:
                        if need_a and cur <= a_end:
                            a_days = a_days + whole_number(1)
                        if need_b and cur <= b_end:
                            b_days = b_days + whole_number(1)
                        if need_c and cur <= c_end:
                            c_days = c_days + whole_number(1)
                        if need_d and cur <= d_end:
                            d_days = d_days + whole_number(1)
                        if need_rem and cur <= rem_end:
                            rem_days = rem_days + whole_number(1)

    total = dollars(0)
    if a_portion > dollars(0):
        total = total + a_portion * a_days * 0.00025
    if b_portion > dollars(0):
        total = total + b_portion * b_days * 0.00025
    if c_portion > dollars(0):
        total = total + c_portion * c_days * 0.00025
    if d_portion > dollars(0):
        total = total + d_portion * d_days * 0.00025
    if remaining > dollars(0):
        total = total + remaining * rem_days * 0.00025

    return value(
        round_cents(total),
        evidence=[line_label, due_label, days_label, rate_label, inst_21, inst_multi],
    )

@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_77",
    type="money",
    mode="calculated",
    provides="addition_to_tax",
)
def addition_to_tax_line_25_total(context):
    line_24_a = field(context, "va.source_documents.2025_form_760c.page_2.field_73", type="money")
    line_24_b = field(context, "va.source_documents.2025_form_760c.page_2.field_74", type="money")
    line_24_c = field(context, "va.source_documents.2025_form_760c.page_2.field_75", type="money")
    line_24_d = field(context, "va.source_documents.2025_form_760c.page_2.field_76", type="money")
    label = embedded("25. Addition to Tax")
    source = embedded(
        "Total the amounts on Line 24. Enter here and on the \"Addition to Tax\" line on your income"
    )
    if line_24_a is None and line_24_b is None and line_24_c is None and line_24_d is None:
        return no_value(evidence=[label, source])
    total = dollars(0)
    if line_24_a is not None:
        total = total + line_24_a
    if line_24_b is not None:
        total = total + line_24_b
    if line_24_c is not None:
        total = total + line_24_c
    if line_24_d is not None:
        total = total + line_24_d
    return value(round_dollars(total), evidence=[label, source])


@field_rule(
    target="va.source_documents.2025_form_760c.page_2.field_78",
    type="whole_number",
    mode="informational",
)
def addition_to_tax_line_25_cents_box(context):
    return None
