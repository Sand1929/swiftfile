@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_1.field_1",
    type="text",
    mode="copied",
)
def taxpayer_name_page_1(context):
    name = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name(s) as shown on page 1 of return",
    )
    return value(name, evidence=[embedded("Name(s) as shown on page 1 of return")])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_1.field_2",
    type="text",
    mode="copied",
)
def taxpayer_identification_number_page_1(context):
    tin = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Social Security or Federal Identification number",
    )
    return value(
        tin,
        evidence=[embedded("Social Security or Federal Identification number")],
    )


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_1.field_3",
    type="boolean",
    mode="user_entry",
)
def exception_qualified_farmer_or_fisherman(context):
    qualifies = fact(
        context,
        "exception_qualified_farmer_or_fisherman",
        type="boolean",
        label="You are a qualified farmer or fisherman filing and paying your full amount due on or before March 1, 2026",
    )
    return value(
        qualifies,
        evidence=[
            embedded(
                "You are a qualified farmer or fisherman filing and paying your full amount due on or before March 1, 2026"
            )
        ],
    )


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_1.field_4",
    type="boolean",
    mode="user_entry",
)
def exception_resident_twelve_months_no_tax_liability_prior_year(context):
    qualifies = fact(
        context,
        "exception_resident_twelve_months_no_tax_liability_prior_year",
        type="boolean",
        label="You were a resident of Massachusetts for 12 months and not liable for taxes during 2024",
    )
    return value(
        qualifies,
        evidence=[
            embedded(
                "You were a resident of Massachusetts for 12 months and not liable for taxes during 2024"
            )
        ],
    )


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_1.field_5",
    type="boolean",
    mode="user_entry",
)
def exception_payments_and_withholding_equal_or_exceed_prior_year_tax(context):
    qualifies = fact(
        context,
        "exception_payments_and_withholding_equal_or_exceed_prior_year_tax",
        type="boolean",
        label="Your estimated payments and withholding equal or exceed your 2024 tax (where taxable year was 12 months and a return was filed)",
    )
    return value(
        qualifies,
        evidence=[
            embedded(
                "Your estimated payments and withholding equal or exceed your 2024 tax (where taxable year was 12 months and a return was filed)."
            )
        ],
    )

@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_1.field_6",
    type="boolean",
    mode="user_entry",
)
def annualized_income_installment_method_elected(context):
    elected = fact(
        context,
        "annualized_income_installment_method_elected",
        type="boolean",
        label="Elect annualized income installment method (Part 3)",
        description="Fill in if your income varied throughout the year and your penalty is reduced or eliminated using the annualized income installment method on Part 3.",
    )
    return value(
        elected,
        evidence=[
            embedded(
                "If your income varied throughout the year and your penalty is reduced or eliminated when calculated using the annualized income installment method on Part 3, fill in the oval. Note: You must figure the penalty using Part 3 of this form as well as Parts 1 and 2."
            )
        ],
    )


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_1.field_7",
    type="money",
    mode="calculated",
    provides="tax_amount_current_year",
)
def tax_amount_current_year(context):
    form_ev = embedded("1 Enter 2025 tax. See instructions")
    instr_ev = instruction(
        "ma.source_documents.2025_form_m_2210.section_0004",
        "Enter total tax for 2025. Based on what return has been filed, refer to\nForm 1, line 28; Form 1-NR/PY, lines 32a and 32b; Form 3M, line 9;\nForm 63D-ELT, Calculation line 2; or Form MA NRCR, line 14.",
    )
    form1_total_tax = semantic_value(context, "return.total_tax", type="money")
    if form1_total_tax is not None:
        return value(form1_total_tax, evidence=[form_ev, instr_ev])
    nrpy_income_tax = semantic_value(context, "income_tax_before_surtax", type="money")
    if nrpy_income_tax is None:
        return no_value(evidence=[form_ev, instr_ev])
    surtax = semantic_value(context, "surtax_amount", type="money", blank="zero")
    return value(nrpy_income_tax + surtax, evidence=[form_ev, instr_ev])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_1.field_8",
    type="money",
    mode="calculated",
    provides="m2210_total_credits",
)
def m2210_total_credits(context):
    form_ev = embedded("2 Total credits. See instructions")
    instr_ev = instruction(
        "ma.source_documents.2025_form_m_2210.section_0004",
        "Enter total credits for 2025. Based on what return has been filed, refer to\nForm 1, lines 29 through 31 and line 48; Form 1-NR/PY, line 32c, lines\n33 through 35 and line 52; or Form NRCR, line 22.",
    )
    form1_total_tax = semantic_value(context, "return.total_tax", type="money")
    if form1_total_tax is not None:
        form1_tax_after_credits = semantic_value(
            context, "return.income_tax_after_credits", type="money", blank="zero"
        )
        form1_refundable_credits = semantic_value(
            context, "return.total_refundable_credits", type="money", blank="zero"
        )
        total_credits = (
            form1_total_tax - form1_tax_after_credits + form1_refundable_credits
        )
        return value(total_credits, evidence=[form_ev, instr_ev])
    nrpy_income_tax = semantic_value(context, "income_tax_before_surtax", type="money")
    if nrpy_income_tax is None:
        return no_value(evidence=[form_ev, instr_ev])
    surtax = semantic_value(context, "surtax_amount", type="money", blank="zero")
    nrpy_tax_after_credits = semantic_value(
        context, "income_tax_after_credits", type="money", blank="zero"
    )
    nrpy_refundable_credits = semantic_value(
        context, "total_refundable_credits", type="money", blank="zero"
    )
    total_credits = (
        nrpy_income_tax + surtax - nrpy_tax_after_credits + nrpy_refundable_credits
    )
    return value(total_credits, evidence=[form_ev, instr_ev])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_1.field_9",
    type="money",
    mode="calculated",
    provides="tax_less_credits_balance",
)
def tax_less_credits_balance(context):
    form_ev = embedded("3 Balance. Subtract line 2 from line 1. Not less than 0")
    line_1 = field(
        context, "ma.source_documents.2025_form_m_2210.page_1.field_7", type="money"
    )
    if line_1 is None:
        return no_value(evidence=[form_ev])
    line_2 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_8",
        type="money",
        blank="zero",
    )
    balance = max(dollars(0), line_1 - line_2)
    return value(balance, evidence=[form_ev])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_1.field_10",
    type="money",
    mode="calculated",
    provides="required_annual_payment_percentage_of_current_year_tax",
)
def required_annual_payment_percentage_of_current_year_tax(context):
    form_ev = embedded(
        "4 Enter 80% of line 3 or 66.67% of line 3 if you are a qualified farmer or fisherman"
    )
    line_3 = field(
        context, "ma.source_documents.2025_form_m_2210.page_1.field_9", type="money"
    )
    if line_3 is None:
        return no_value(evidence=[form_ev])
    farmer_exception = field(
        context, "ma.source_documents.2025_form_m_2210.page_1.field_3", type="boolean"
    )
    if farmer_exception is True:
        return value(round_cents(line_3 * 0.6667), evidence=[form_ev])
    farmer_def_ev = instruction(
        "ma.source_documents.2025_form_m_2210.section_0002",
        "To qualify, your gross income from farm-\ning or fishing must be at least two-thirds of the annual gross income\nshown on your 2024 or 2025 return.",
    )
    qualified_farmer_or_fisherman = fact(
        context,
        "is_qualified_farmer_or_fisherman",
        type="boolean",
        label="Are you a qualified farmer or fisherman?",
        description="Whether your gross income from farming or fishing is at least two-thirds of the annual gross income shown on your 2024 or 2025 return.",
    )
    if qualified_farmer_or_fisherman:
        return value(round_cents(line_3 * 0.6667), evidence=[form_ev, farmer_def_ev])
    return value(round_cents(line_3 * 0.8), evidence=[form_ev, farmer_def_ev])

@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_1.field_11",
    type="money",
    mode="user_entry",
)
def tax_liability_prior_year_after_credits(context):
    form_ev = embedded(
        "5 Enter 2024 tax liability after credits (from 2024 return). See instructions"
    )
    no_tax_2024 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_4",
        type="boolean",
    )
    if no_tax_2024 is True:
        zero_ev = instruction(
            "ma.source_documents.2025_form_m_2210.section_0004",
            "• If you were a resident of Massachusetts for 12 months in 2024 and you\nwere not liable for taxes, enter 0.",
        )
        return value(dollars(0), evidence=[form_ev, zero_ev])
    prior_year_tax = fact(
        context,
        "tax_liability_prior_year_after_credits",
        type="money",
        label="2024 tax liability after credits",
        description="2024 tax liability after credits from your 2024 return if it covered a full 12 months. Leave blank if you did not file a 2024 return or your 2024 tax year was less than 12 months.",
    )
    if prior_year_tax is None:
        skip_ev = instruction(
            "ma.source_documents.2025_form_m_2210.section_0004",
            "• If you did not file a return for 2024, or if your 2024 tax year was less\nthan 12 months, do not complete line 5. Instead, enter the amount from\nline 4 in line 6.",
        )
        return no_value(evidence=[form_ev, skip_ev])
    filed_ev = instruction(
        "ma.source_documents.2025_form_m_2210.section_0004",
        "• If you filed a return for 2024 and it was for a full 12 months, enter your\n2024 tax liability after credits.",
    )
    return value(prior_year_tax, evidence=[form_ev, filed_ev])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_1.field_12",
    type="money",
    mode="calculated",
    provides="smaller_of_required_annual_payment_or_prior_year_tax",
)
def smaller_of_required_annual_payment_or_prior_year_tax(context):
    form_ev = embedded("6 Enter the smaller of line 4 or line 5")
    line_4 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_10",
        type="money",
    )
    if line_4 is None:
        return no_value(evidence=[form_ev])
    line_5 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_11",
        type="money",
    )
    if line_5 is None:
        no_line_5_ev = instruction(
            "ma.source_documents.2025_form_m_2210.section_0004",
            "• If you did not file a return for 2024, or if your 2024 tax year was less\nthan 12 months, do not complete line 5. Instead, enter the amount from\nline 4 in line 6.",
        )
        return value(line_4, evidence=[form_ev, no_line_5_ev])
    return value(min(line_4, line_5), evidence=[form_ev])

@field_rule(target='ma.source_documents.2025_form_m_2210.page_1.field_13', type='money', mode='calculated', provides='required_installment_amount_installment_1')
def required_installment_amount_installment_1(context):
    is_annualized = field(context, 'ma.source_documents.2025_form_m_2210.page_1.field_6', type='boolean')
    evidence_annualized = [embedded('enter the amounts from Part 3, line 31. Otherwise, enter the amount'), instruction('ma.source_documents.2025_form_m_2210.section_0006', 'Enter any adjusted installment amount in the appropriate column in line\n8 and calculate any underpayment penalty from those figures.')]
    if is_annualized:
        part_3_amt = field(context, 'ma.source_documents.2025_form_m_2210.page_3.field_97', type='money')
        if part_3_amt is None:
            return no_value(evidence=[embedded('enter the amounts from Part 3, line 31. Otherwise, enter the amount'), instruction('ma.source_documents.2025_form_m_2210.section_0006', 'Enter any adjusted installment amount in the appropriate column in line\n8 and calculate any underpayment penalty from those figures.')])
        return value(part_3_amt, evidence=[embedded('enter the amounts from Part 3, line 31. Otherwise, enter the amount'), instruction('ma.source_documents.2025_form_m_2210.section_0006', 'Enter any adjusted installment amount in the appropriate column in line\n8 and calculate any underpayment penalty from those figures.')])
    line_6 = field(context, 'ma.source_documents.2025_form_m_2210.page_1.field_12', type='money')
    evidence_regular = [embedded('8 Required installments. If you are annualizing your income on Part 3,'), embedded('enter the amounts from Part 3, line 31. Otherwise, enter the amount'), embedded('in Part 1, line 6 divided by the number of'), embedded('installments required for the year in'), embedded('the appropriate column . . . . . . . . . . 8'), embedded('Enter the smaller of line 4 or line 5')]
    if line_6 is None:
        return no_value(evidence=[embedded('8 Required installments. If you are annualizing your income on Part 3,'), embedded('enter the amounts from Part 3, line 31. Otherwise, enter the amount'), embedded('in Part 1, line 6 divided by the number of'), embedded('installments required for the year in'), embedded('the appropriate column . . . . . . . . . . 8'), embedded('Enter the smaller of line 4 or line 5')])
    return value(round_cents(line_6 / 4), evidence=[embedded('8 Required installments. If you are annualizing your income on Part 3,'), embedded('enter the amounts from Part 3, line 31. Otherwise, enter the amount'), embedded('in Part 1, line 6 divided by the number of'), embedded('installments required for the year in'), embedded('the appropriate column . . . . . . . . . . 8'), embedded('Enter the smaller of line 4 or line 5')])

@field_rule(target='ma.source_documents.2025_form_m_2210.page_1.field_14', type='money', mode='calculated', provides='required_installment_amount_installment_2')
def required_installment_amount_installment_2(context):
    is_annualized = field(context, 'ma.source_documents.2025_form_m_2210.page_1.field_6', type='boolean')
    evidence_annualized = [embedded('enter the amounts from Part 3, line 31. Otherwise, enter the amount'), instruction('ma.source_documents.2025_form_m_2210.section_0006', 'Enter any adjusted installment amount in the appropriate column in line\n8 and calculate any underpayment penalty from those figures.')]
    if is_annualized:
        part_3_amt = field(context, 'ma.source_documents.2025_form_m_2210.page_3.field_98', type='money')
        if part_3_amt is None:
            return no_value(evidence=[embedded('enter the amounts from Part 3, line 31. Otherwise, enter the amount'), instruction('ma.source_documents.2025_form_m_2210.section_0006', 'Enter any adjusted installment amount in the appropriate column in line\n8 and calculate any underpayment penalty from those figures.')])
        return value(part_3_amt, evidence=[embedded('enter the amounts from Part 3, line 31. Otherwise, enter the amount'), instruction('ma.source_documents.2025_form_m_2210.section_0006', 'Enter any adjusted installment amount in the appropriate column in line\n8 and calculate any underpayment penalty from those figures.')])
    line_6 = field(context, 'ma.source_documents.2025_form_m_2210.page_1.field_12', type='money')
    evidence_regular = [embedded('8 Required installments. If you are annualizing your income on Part 3,'), embedded('enter the amounts from Part 3, line 31. Otherwise, enter the amount'), embedded('in Part 1, line 6 divided by the number of'), embedded('installments required for the year in'), embedded('the appropriate column . . . . . . . . . . 8'), embedded('Enter the smaller of line 4 or line 5')]
    if line_6 is None:
        return no_value(evidence=[embedded('8 Required installments. If you are annualizing your income on Part 3,'), embedded('enter the amounts from Part 3, line 31. Otherwise, enter the amount'), embedded('in Part 1, line 6 divided by the number of'), embedded('installments required for the year in'), embedded('the appropriate column . . . . . . . . . . 8'), embedded('Enter the smaller of line 4 or line 5')])
    return value(round_cents(line_6 / 4), evidence=[embedded('8 Required installments. If you are annualizing your income on Part 3,'), embedded('enter the amounts from Part 3, line 31. Otherwise, enter the amount'), embedded('in Part 1, line 6 divided by the number of'), embedded('installments required for the year in'), embedded('the appropriate column . . . . . . . . . . 8'), embedded('Enter the smaller of line 4 or line 5')])

@field_rule(target='ma.source_documents.2025_form_m_2210.page_1.field_15', type='money', mode='calculated', provides='required_installment_amount_installment_3')
def required_installment_amount_installment_3(context):
    is_annualized = field(context, 'ma.source_documents.2025_form_m_2210.page_1.field_6', type='boolean')
    evidence_annualized = [embedded('enter the amounts from Part 3, line 31. Otherwise, enter the amount'), instruction('ma.source_documents.2025_form_m_2210.section_0006', 'Enter any adjusted installment amount in the appropriate column in line\n8 and calculate any underpayment penalty from those figures.')]
    if is_annualized:
        part_3_amt = field(context, 'ma.source_documents.2025_form_m_2210.page_3.field_99', type='money')
        if part_3_amt is None:
            return no_value(evidence=[embedded('enter the amounts from Part 3, line 31. Otherwise, enter the amount'), instruction('ma.source_documents.2025_form_m_2210.section_0006', 'Enter any adjusted installment amount in the appropriate column in line\n8 and calculate any underpayment penalty from those figures.')])
        return value(part_3_amt, evidence=[embedded('enter the amounts from Part 3, line 31. Otherwise, enter the amount'), instruction('ma.source_documents.2025_form_m_2210.section_0006', 'Enter any adjusted installment amount in the appropriate column in line\n8 and calculate any underpayment penalty from those figures.')])
    line_6 = field(context, 'ma.source_documents.2025_form_m_2210.page_1.field_12', type='money')
    evidence_regular = [embedded('8 Required installments. If you are annualizing your income on Part 3,'), embedded('enter the amounts from Part 3, line 31. Otherwise, enter the amount'), embedded('in Part 1, line 6 divided by the number of'), embedded('installments required for the year in'), embedded('the appropriate column . . . . . . . . . . 8'), embedded('Enter the smaller of line 4 or line 5')]
    if line_6 is None:
        return no_value(evidence=[embedded('8 Required installments. If you are annualizing your income on Part 3,'), embedded('enter the amounts from Part 3, line 31. Otherwise, enter the amount'), embedded('in Part 1, line 6 divided by the number of'), embedded('installments required for the year in'), embedded('the appropriate column . . . . . . . . . . 8'), embedded('Enter the smaller of line 4 or line 5')])
    return value(round_cents(line_6 / 4), evidence=[embedded('8 Required installments. If you are annualizing your income on Part 3,'), embedded('enter the amounts from Part 3, line 31. Otherwise, enter the amount'), embedded('in Part 1, line 6 divided by the number of'), embedded('installments required for the year in'), embedded('the appropriate column . . . . . . . . . . 8'), embedded('Enter the smaller of line 4 or line 5')])

@field_rule(target='ma.source_documents.2025_form_m_2210.page_1.field_16', type='money', mode='calculated', provides='required_installment_amount_installment_4')
def required_installment_amount_installment_4(context):
    is_annualized = field(context, 'ma.source_documents.2025_form_m_2210.page_1.field_6', type='boolean')
    evidence_annualized = [embedded('enter the amounts from Part 3, line 31. Otherwise, enter the amount'), instruction('ma.source_documents.2025_form_m_2210.section_0006', 'Enter any adjusted installment amount in the appropriate column in line\n8 and calculate any underpayment penalty from those figures.')]
    if is_annualized:
        part_3_amt = field(context, 'ma.source_documents.2025_form_m_2210.page_3.field_100', type='money')
        if part_3_amt is None:
            return no_value(evidence=[embedded('enter the amounts from Part 3, line 31. Otherwise, enter the amount'), instruction('ma.source_documents.2025_form_m_2210.section_0006', 'Enter any adjusted installment amount in the appropriate column in line\n8 and calculate any underpayment penalty from those figures.')])
        return value(part_3_amt, evidence=[embedded('enter the amounts from Part 3, line 31. Otherwise, enter the amount'), instruction('ma.source_documents.2025_form_m_2210.section_0006', 'Enter any adjusted installment amount in the appropriate column in line\n8 and calculate any underpayment penalty from those figures.')])
    line_6 = field(context, 'ma.source_documents.2025_form_m_2210.page_1.field_12', type='money')
    evidence_regular = [embedded('8 Required installments. If you are annualizing your income on Part 3,'), embedded('enter the amounts from Part 3, line 31. Otherwise, enter the amount'), embedded('in Part 1, line 6 divided by the number of'), embedded('installments required for the year in'), embedded('the appropriate column . . . . . . . . . . 8'), embedded('Enter the smaller of line 4 or line 5')]
    if line_6 is None:
        return no_value(evidence=[embedded('8 Required installments. If you are annualizing your income on Part 3,'), embedded('enter the amounts from Part 3, line 31. Otherwise, enter the amount'), embedded('in Part 1, line 6 divided by the number of'), embedded('installments required for the year in'), embedded('the appropriate column . . . . . . . . . . 8'), embedded('Enter the smaller of line 4 or line 5')])
    return value(round_cents(line_6 / 4), evidence=[embedded('8 Required installments. If you are annualizing your income on Part 3,'), embedded('enter the amounts from Part 3, line 31. Otherwise, enter the amount'), embedded('in Part 1, line 6 divided by the number of'), embedded('installments required for the year in'), embedded('the appropriate column . . . . . . . . . . 8'), embedded('Enter the smaller of line 4 or line 5')])

@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_1.field_17",
    type="money",
    mode="calculated",
)
def estimated_tax_paid_and_tax_withheld_installment_a(context):
    amt = fact(
        context,
        "estimated_tax_paid_and_tax_withheld.installment_a",
        type="money",
        label="Estimated taxes paid and taxes withheld (April 15, 2025)",
        description="Estimated taxes paid and taxes withheld for each installment (Column a - April 15, 2025).",
    )
    source = embedded("9 Estimated taxes paid and taxes withheld")
    if amt is not None:
        return value(amt, evidence=[source])
    wh_total = semantic_value(context, "return.withholding.total", type="money")
    if wh_total is None:
        wh_total = semantic_value(context, "total_massachusetts_income_tax_withheld", type="money")
    if wh_total is not None and wh_total > dollars(0):
        return value(round_cents(wh_total * 0.25), evidence=[source])
    return no_value(evidence=[source])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_1.field_18",
    type="money",
    mode="calculated",
)
def estimated_tax_paid_and_tax_withheld_installment_b(context):
    amt = fact(
        context,
        "estimated_tax_paid_and_tax_withheld.installment_b",
        type="money",
        label="Estimated taxes paid and taxes withheld (June 15, 2025)",
        description="Estimated taxes paid and taxes withheld for each installment (Column b - June 15, 2025).",
    )
    source = embedded("9 Estimated taxes paid and taxes withheld")
    if amt is not None:
        return value(amt, evidence=[source])
    wh_total = semantic_value(context, "return.withholding.total", type="money")
    if wh_total is None:
        wh_total = semantic_value(context, "total_massachusetts_income_tax_withheld", type="money")
    if wh_total is not None and wh_total > dollars(0):
        return value(round_cents(wh_total * 0.25), evidence=[source])
    return no_value(evidence=[source])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_1.field_19",
    type="money",
    mode="calculated",
)
def estimated_tax_paid_and_tax_withheld_installment_c(context):
    amt = fact(
        context,
        "estimated_tax_paid_and_tax_withheld.installment_c",
        type="money",
        label="Estimated taxes paid and taxes withheld (September 15, 2025)",
        description="Estimated taxes paid and taxes withheld for each installment (Column c - September 15, 2025).",
    )
    source = embedded("9 Estimated taxes paid and taxes withheld")
    if amt is not None:
        return value(amt, evidence=[source])
    wh_total = semantic_value(context, "return.withholding.total", type="money")
    if wh_total is None:
        wh_total = semantic_value(context, "total_massachusetts_income_tax_withheld", type="money")
    if wh_total is not None and wh_total > dollars(0):
        return value(round_cents(wh_total * 0.25), evidence=[source])
    return no_value(evidence=[source])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_1.field_20",
    type="money",
    mode="calculated",
)
def estimated_tax_paid_and_tax_withheld_installment_d(context):
    amt = fact(
        context,
        "estimated_tax_paid_and_tax_withheld.installment_d",
        type="money",
        label="Estimated taxes paid and taxes withheld (January 15, 2026)",
        description="Estimated taxes paid and taxes withheld for each installment (Column d - January 15, 2026).",
    )
    source = embedded("9 Estimated taxes paid and taxes withheld")
    if amt is not None:
        return value(amt, evidence=[source])
    wh_total = semantic_value(context, "return.withholding.total", type="money")
    if wh_total is None:
        wh_total = semantic_value(context, "total_massachusetts_income_tax_withheld", type="money")
    if wh_total is not None and wh_total > dollars(0):
        return value(round_cents(wh_total * 0.25), evidence=[source])
    return no_value(evidence=[source])

@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_1.field_21",
    type="money",
    mode="calculated",
    provides="overpayment_of_previous_installment_installment_2",
)
def overpayment_of_previous_installment_installment_2(context):
    line_8a = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_13",
        type="money",
    )
    line_9a = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_17",
        type="money",
        blank="zero",
    )
    source = embedded("10 Overpayment of previous installment. . . . . . . . . . . . . . . 10")
    inst = instruction(
        "ma.source_documents.2025_form_m_2210.section_0004",
        "If there are no existing underpayment amounts,\nthe overpayment is applied as a credit against the next installment.",
    )
    if line_8a is None:
        return no_value(evidence=[source, inst])
    if line_9a > line_8a:
        return value(line_9a - line_8a, evidence=[source, inst])
    return no_value(evidence=[source, inst])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_1.field_22",
    type="money",
    mode="calculated",
    provides="overpayment_of_previous_installment_installment_3",
)
def overpayment_of_previous_installment_installment_3(context):
    line_8a = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_13",
        type="money",
    )
    line_9a = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_17",
        type="money",
        blank="zero",
    )
    line_8b = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_14",
        type="money",
    )
    line_9b = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_18",
        type="money",
        blank="zero",
    )
    line_10b = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_21",
        type="money",
        blank="zero",
    )
    source = embedded("10 Overpayment of previous installment. . . . . . . . . . . . . . . 10")
    inst = instruction(
        "ma.source_documents.2025_form_m_2210.section_0004",
        "If there are no existing underpayment amounts,\nthe overpayment is applied as a credit against the next installment.",
    )
    inst_prior = instruction(
        "ma.source_documents.2025_form_m_2210.section_0004",
        "If line 12 shows an overpayment, that overpayment may be used as\npayment of any existing underpayment amount.",
    )
    if line_8a is None or line_8b is None:
        return no_value(evidence=[source, inst, inst_prior])
    underpayment_a = max(dollars(0), line_8a - line_9a)
    line_11b = line_9b + line_10b
    overpayment_b = max(dollars(0), line_11b - line_8b)
    used_for_prior_a = min(overpayment_b, underpayment_a)
    remaining_overpayment_b = overpayment_b - used_for_prior_a
    if remaining_overpayment_b > 0:
        return value(remaining_overpayment_b, evidence=[source, inst, inst_prior])
    return no_value(evidence=[source, inst, inst_prior])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_1.field_23",
    type="money",
    mode="calculated",
    provides="overpayment_of_previous_installment_installment_4",
)
def overpayment_of_previous_installment_installment_4(context):
    line_8a = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_13",
        type="money",
    )
    line_9a = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_17",
        type="money",
        blank="zero",
    )
    line_8b = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_14",
        type="money",
    )
    line_9b = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_18",
        type="money",
        blank="zero",
    )
    line_10b = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_21",
        type="money",
        blank="zero",
    )
    line_8c = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_15",
        type="money",
    )
    line_9c = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_19",
        type="money",
        blank="zero",
    )
    line_10c = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_22",
        type="money",
        blank="zero",
    )
    source = embedded("10 Overpayment of previous installment. . . . . . . . . . . . . . . 10")
    inst = instruction(
        "ma.source_documents.2025_form_m_2210.section_0004",
        "If there are no existing underpayment amounts,\nthe overpayment is applied as a credit against the next installment.",
    )
    inst_prior = instruction(
        "ma.source_documents.2025_form_m_2210.section_0004",
        "If line 12 shows an overpayment, that overpayment may be used as\npayment of any existing underpayment amount.",
    )
    if line_8a is None or line_8b is None or line_8c is None:
        return no_value(evidence=[source, inst, inst_prior])
    underpayment_a = max(dollars(0), line_8a - line_9a)
    line_11b = line_9b + line_10b
    overpayment_b = max(dollars(0), line_11b - line_8b)
    underpayment_b = max(dollars(0), line_8b - line_11b)
    used_for_prior_a = min(overpayment_b, underpayment_a)
    remaining_underpayment_a = underpayment_a - used_for_prior_a
    total_prior_underpayments_c = remaining_underpayment_a + underpayment_b
    line_11c = line_9c + line_10c
    overpayment_c = max(dollars(0), line_11c - line_8c)
    used_for_prior_c = min(overpayment_c, total_prior_underpayments_c)
    remaining_overpayment_c = overpayment_c - used_for_prior_c
    if remaining_overpayment_c > 0:
        return value(remaining_overpayment_c, evidence=[source, inst, inst_prior])
    return no_value(evidence=[source, inst, inst_prior])

@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_1.field_24",
    type="money",
    mode="calculated",
    provides="total_installment_payments_installment_1",
)
def total_installment_payments_installment_1(context):
    line_8a = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_13",
        type="money",
    )
    line_9a = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_17",
        type="money",
        blank="zero",
    )
    source = embedded("11 Total. Add lines 9 and 10 . . . . . . . . . 11")
    if line_8a is None:
        return no_value(evidence=[source])
    return value(line_9a, evidence=[source])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_1.field_25",
    type="money",
    mode="calculated",
    provides="total_installment_payments_installment_2",
)
def total_installment_payments_installment_2(context):
    line_8b = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_14",
        type="money",
    )
    line_9b = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_18",
        type="money",
        blank="zero",
    )
    line_10b = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_21",
        type="money",
        blank="zero",
    )
    source = embedded("11 Total. Add lines 9 and 10 . . . . . . . . . 11")
    if line_8b is None:
        return no_value(evidence=[source])
    return value(line_9b + line_10b, evidence=[source])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_1.field_26",
    type="money",
    mode="calculated",
    provides="total_installment_payments_installment_3",
)
def total_installment_payments_installment_3(context):
    line_8c = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_15",
        type="money",
    )
    line_9c = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_19",
        type="money",
        blank="zero",
    )
    line_10c = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_22",
        type="money",
        blank="zero",
    )
    source = embedded("11 Total. Add lines 9 and 10 . . . . . . . . . 11")
    if line_8c is None:
        return no_value(evidence=[source])
    return value(line_9c + line_10c, evidence=[source])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_1.field_27",
    type="money",
    mode="calculated",
    provides="total_installment_payments_installment_4",
)
def total_installment_payments_installment_4(context):
    line_8d = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_16",
        type="money",
    )
    line_9d = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_20",
        type="money",
        blank="zero",
    )
    line_10d = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_23",
        type="money",
        blank="zero",
    )
    source = embedded("11 Total. Add lines 9 and 10 . . . . . . . . . 11")
    if line_8d is None:
        return no_value(evidence=[source])
    return value(line_9d + line_10d, evidence=[source])

@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_1.field_28",
    type="money",
    mode="calculated",
    provides="installment_overpayment_installment_1",
)
def installment_overpayment_installment_1(context):
    line_8a = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_13",
        type="money",
    )
    line_11a = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_24",
        type="money",
    )
    source = embedded("12 Overpayment. Subtract line 8 from line 11.")
    inst = instruction(
        "ma.source_documents.2025_form_m_2210.section_0004",
        "If line 12 shows an overpayment, that overpayment may be used as\npayment of any existing underpayment amount.",
    )
    if line_8a is None or line_11a is None:
        return no_value(evidence=[source, inst])
    if line_11a > line_8a:
        return value(line_11a - line_8a, evidence=[source, inst])
    return no_value(evidence=[source, inst])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_1.field_29",
    type="money",
    mode="calculated",
    provides="installment_overpayment_installment_2",
)
def installment_overpayment_installment_2(context):
    line_8b = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_14",
        type="money",
    )
    line_11b = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_25",
        type="money",
    )
    source = embedded("12 Overpayment. Subtract line 8 from line 11.")
    inst = instruction(
        "ma.source_documents.2025_form_m_2210.section_0004",
        "If line 12 shows an overpayment, that overpayment may be used as\npayment of any existing underpayment amount.",
    )
    if line_8b is None or line_11b is None:
        return no_value(evidence=[source, inst])
    if line_11b > line_8b:
        return value(line_11b - line_8b, evidence=[source, inst])
    return no_value(evidence=[source, inst])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_1.field_30",
    type="money",
    mode="calculated",
    provides="installment_overpayment_installment_3",
)
def installment_overpayment_installment_3(context):
    line_8c = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_15",
        type="money",
    )
    line_11c = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_26",
        type="money",
    )
    source = embedded("12 Overpayment. Subtract line 8 from line 11.")
    inst = instruction(
        "ma.source_documents.2025_form_m_2210.section_0004",
        "If line 12 shows an overpayment, that overpayment may be used as\npayment of any existing underpayment amount.",
    )
    if line_8c is None or line_11c is None:
        return no_value(evidence=[source, inst])
    if line_11c > line_8c:
        return value(line_11c - line_8c, evidence=[source, inst])
    return no_value(evidence=[source, inst])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_1.field_31",
    type="money",
    mode="calculated",
    provides="installment_overpayment_installment_4",
)
def installment_overpayment_installment_4(context):
    line_8d = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_16",
        type="money",
    )
    line_11d = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_27",
        type="money",
    )
    source = embedded("12 Overpayment. Subtract line 8 from line 11.")
    inst = instruction(
        "ma.source_documents.2025_form_m_2210.section_0004",
        "If line 12 shows an overpayment, that overpayment may be used as\npayment of any existing underpayment amount.",
    )
    if line_8d is None or line_11d is None:
        return no_value(evidence=[source, inst])
    if line_11d > line_8d:
        return value(line_11d - line_8d, evidence=[source, inst])
    return no_value(evidence=[source, inst])

@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_1.field_32",
    type="money",
    mode="calculated",
    provides="installment_underpayment_installment_1",
)
def installment_underpayment_installment_1(context):
    line_8a = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_13",
        type="money",
    )
    line_11a = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_24",
        type="money",
    )
    source = embedded("Underpayment. Subtract line 11 from line 8.")
    inst = instruction(
        "ma.source_documents.2025_form_m_2210.section_0004",
        "If line 13 shows an underpayment, see the General Information section\nto determine whether you qualify for an exception to, or waiver of, the\nunderpayment penalty. If you do not qualify, continue on through line 24\nto determine your underpayment penalty.",
    )
    if line_8a is None or line_11a is None:
        return no_value(evidence=[source, inst])
    if line_8a > line_11a:
        return value(line_8a - line_11a, evidence=[source, inst])
    return no_value(evidence=[source, inst])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_1.field_33",
    type="money",
    mode="calculated",
    provides="installment_underpayment_installment_2",
)
def installment_underpayment_installment_2(context):
    line_8b = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_14",
        type="money",
    )
    line_11b = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_25",
        type="money",
    )
    source = embedded("Underpayment. Subtract line 11 from line 8.")
    inst = instruction(
        "ma.source_documents.2025_form_m_2210.section_0004",
        "If line 13 shows an underpayment, see the General Information section\nto determine whether you qualify for an exception to, or waiver of, the\nunderpayment penalty. If you do not qualify, continue on through line 24\nto determine your underpayment penalty.",
    )
    if line_8b is None or line_11b is None:
        return no_value(evidence=[source, inst])
    if line_8b > line_11b:
        return value(line_8b - line_11b, evidence=[source, inst])
    return no_value(evidence=[source, inst])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_1.field_34",
    type="money",
    mode="calculated",
    provides="installment_underpayment_installment_3",
)
def installment_underpayment_installment_3(context):
    line_8c = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_15",
        type="money",
    )
    line_11c = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_26",
        type="money",
    )
    source = embedded("Underpayment. Subtract line 11 from line 8.")
    inst = instruction(
        "ma.source_documents.2025_form_m_2210.section_0004",
        "If line 13 shows an underpayment, see the General Information section\nto determine whether you qualify for an exception to, or waiver of, the\nunderpayment penalty. If you do not qualify, continue on through line 24\nto determine your underpayment penalty.",
    )
    if line_8c is None or line_11c is None:
        return no_value(evidence=[source, inst])
    if line_8c > line_11c:
        return value(line_8c - line_11c, evidence=[source, inst])
    return no_value(evidence=[source, inst])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_1.field_35",
    type="money",
    mode="calculated",
    provides="installment_underpayment_installment_4",
)
def installment_underpayment_installment_4(context):
    line_8d = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_16",
        type="money",
    )
    line_11d = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_27",
        type="money",
    )
    source = embedded("Underpayment. Subtract line 11 from line 8.")
    inst = instruction(
        "ma.source_documents.2025_form_m_2210.section_0004",
        "If line 13 shows an underpayment, see the General Information section\nto determine whether you qualify for an exception to, or waiver of, the\nunderpayment penalty. If you do not qualify, continue on through line 24\nto determine your underpayment penalty.",
    )
    if line_8d is None or line_11d is None:
        return no_value(evidence=[source, inst])
    if line_8d > line_11d:
        return value(line_8d - line_11d, evidence=[source, inst])
    return no_value(evidence=[source, inst])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_2.field_1",
    type="text",
    mode="copied",
)
def taxpayer_name_page_2(context):
    name = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name(s) as shown on page 1 of return",
    )
    return value(name, evidence=[embedded("Name(s) as shown on page 1 of return")])

@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_2.field_2",
    type="text",
    mode="copied",
)
def taxpayer_identification_number_page_2(context):
    tin = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Social Security or Federal Identification number",
    )
    return value(
        tin,
        evidence=[embedded("Social Security or Federal Identification number")],
    )


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_2.field_3",
    type="date",
    mode="user_entry",
)
def payment_date_or_tax_due_date_installment_a(context):
    form_ev = embedded(
        "14a Enter the date you paid the amount in line 13 or the 15th day of the fourth month after the close of the taxable year, whichever is earlier. See instructions"
    )
    exc_ev = instruction(
        "ma.source_documents.2025_form_m_2210.section_0002",
        "If you qualify for an exception, do not complete lines 14 through 24.",
    )
    line_13_ev = instruction(
        "ma.source_documents.2025_form_m_2210.section_0004",
        "If line 13 shows an underpayment, see the General Information section\nto determine whether you qualify for an exception to, or waiver of, the\nunderpayment penalty. If you do not qualify, continue on through line 24\nto determine your underpayment penalty.",
    )
    due_date_ev = instruction(
        "ma.source_documents.2025_form_m_2210.section_0005",
        "For tax year 2025 calendar year filers the 15th day of the fourth month\nafter the close of the taxable year is April 15, 2026.",
    )
    exc_farmer = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_3",
        type="boolean",
    )
    exc_no_tax = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_4",
        type="boolean",
    )
    exc_prior_tax = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_5",
        type="boolean",
    )
    if exc_farmer is True or exc_no_tax is True or exc_prior_tax is True:
        return no_value(evidence=[form_ev, exc_ev])
    underpayment = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_32",
        type="money",
    )
    if underpayment is None or underpayment <= dollars(0):
        return no_value(evidence=[form_ev, line_13_ev])
    paid_date = fact(
        context,
        "payment_date_or_tax_due_date.installment_a",
        type="date",
        label="Date underpayment paid (Column a - April 15, 2025)",
        description="Date you paid the amount in line 13 for Column a, or April 15, 2026, whichever is earlier.",
    )
    if paid_date is None:
        return value(date("2026-04-15"), evidence=[form_ev, due_date_ev])
    effective_date = min(paid_date, date("2026-04-15"))
    return value(effective_date, evidence=[form_ev, due_date_ev])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_2.field_4",
    type="date",
    mode="user_entry",
)
def payment_date_or_tax_due_date_installment_b(context):
    form_ev = embedded(
        "14b Enter the date you paid the amount in line 13 or the 15th day of the fourth month after the close of the taxable year, whichever is earlier. See instructions"
    )
    exc_ev = instruction(
        "ma.source_documents.2025_form_m_2210.section_0002",
        "If you qualify for an exception, do not complete lines 14 through 24.",
    )
    line_13_ev = instruction(
        "ma.source_documents.2025_form_m_2210.section_0004",
        "If line 13 shows an underpayment, see the General Information section\nto determine whether you qualify for an exception to, or waiver of, the\nunderpayment penalty. If you do not qualify, continue on through line 24\nto determine your underpayment penalty.",
    )
    due_date_ev = instruction(
        "ma.source_documents.2025_form_m_2210.section_0005",
        "For tax year 2025 calendar year filers the 15th day of the fourth month\nafter the close of the taxable year is April 15, 2026.",
    )
    exc_farmer = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_3",
        type="boolean",
    )
    exc_no_tax = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_4",
        type="boolean",
    )
    exc_prior_tax = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_5",
        type="boolean",
    )
    if exc_farmer is True or exc_no_tax is True or exc_prior_tax is True:
        return no_value(evidence=[form_ev, exc_ev])
    underpayment = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_33",
        type="money",
    )
    if underpayment is None or underpayment <= dollars(0):
        return no_value(evidence=[form_ev, line_13_ev])
    paid_date = fact(
        context,
        "payment_date_or_tax_due_date.installment_b",
        type="date",
        label="Date underpayment paid (Column b - June 15, 2025)",
        description="Date you paid the amount in line 13 for Column b, or April 15, 2026, whichever is earlier.",
    )
    if paid_date is None:
        return value(date("2026-04-15"), evidence=[form_ev, due_date_ev])
    effective_date = min(paid_date, date("2026-04-15"))
    return value(effective_date, evidence=[form_ev, due_date_ev])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_2.field_5",
    type="date",
    mode="user_entry",
)
def payment_date_or_tax_due_date_installment_c(context):
    form_ev = embedded(
        "14c Enter the date you paid the amount in line 13 or the 15th day of the fourth month after the close of the taxable year, whichever is earlier. See instructions"
    )
    exc_ev = instruction(
        "ma.source_documents.2025_form_m_2210.section_0002",
        "If you qualify for an exception, do not complete lines 14 through 24.",
    )
    line_13_ev = instruction(
        "ma.source_documents.2025_form_m_2210.section_0004",
        "If line 13 shows an underpayment, see the General Information section\nto determine whether you qualify for an exception to, or waiver of, the\nunderpayment penalty. If you do not qualify, continue on through line 24\nto determine your underpayment penalty.",
    )
    due_date_ev = instruction(
        "ma.source_documents.2025_form_m_2210.section_0005",
        "For tax year 2025 calendar year filers the 15th day of the fourth month\nafter the close of the taxable year is April 15, 2026.",
    )
    exc_farmer = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_3",
        type="boolean",
    )
    exc_no_tax = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_4",
        type="boolean",
    )
    exc_prior_tax = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_5",
        type="boolean",
    )
    if exc_farmer is True or exc_no_tax is True or exc_prior_tax is True:
        return no_value(evidence=[form_ev, exc_ev])
    underpayment = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_34",
        type="money",
    )
    if underpayment is None or underpayment <= dollars(0):
        return no_value(evidence=[form_ev, line_13_ev])
    paid_date = fact(
        context,
        "payment_date_or_tax_due_date.installment_c",
        type="date",
        label="Date underpayment paid (Column c - September 15, 2025)",
        description="Date you paid the amount in line 13 for Column c, or April 15, 2026, whichever is earlier.",
    )
    if paid_date is None:
        return value(date("2026-04-15"), evidence=[form_ev, due_date_ev])
    effective_date = min(paid_date, date("2026-04-15"))
    return value(effective_date, evidence=[form_ev, due_date_ev])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_2.field_6",
    type="date",
    mode="user_entry",
)
def payment_date_or_tax_due_date_installment_d(context):
    form_ev = embedded(
        "14d Enter the date you paid the amount in line 13 or the 15th day of the fourth month after the close of the taxable year, whichever is earlier. See instructions"
    )
    exc_ev = instruction(
        "ma.source_documents.2025_form_m_2210.section_0002",
        "If you qualify for an exception, do not complete lines 14 through 24.",
    )
    line_13_ev = instruction(
        "ma.source_documents.2025_form_m_2210.section_0004",
        "If line 13 shows an underpayment, see the General Information section\nto determine whether you qualify for an exception to, or waiver of, the\nunderpayment penalty. If you do not qualify, continue on through line 24\nto determine your underpayment penalty.",
    )
    due_date_ev = instruction(
        "ma.source_documents.2025_form_m_2210.section_0005",
        "For tax year 2025 calendar year filers the 15th day of the fourth month\nafter the close of the taxable year is April 15, 2026.",
    )
    exc_farmer = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_3",
        type="boolean",
    )
    exc_no_tax = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_4",
        type="boolean",
    )
    exc_prior_tax = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_5",
        type="boolean",
    )
    if exc_farmer is True or exc_no_tax is True or exc_prior_tax is True:
        return no_value(evidence=[form_ev, exc_ev])
    underpayment = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_35",
        type="money",
    )
    if underpayment is None or underpayment <= dollars(0):
        return no_value(evidence=[form_ev, line_13_ev])
    paid_date = fact(
        context,
        "payment_date_or_tax_due_date.installment_d",
        type="date",
        label="Date underpayment paid (Column d - January 15, 2026)",
        description="Date you paid the amount in line 13 for Column d, or April 15, 2026, whichever is earlier.",
    )
    if paid_date is None:
        return value(date("2026-04-15"), evidence=[form_ev, due_date_ev])
    effective_date = min(paid_date, date("2026-04-15"))
    return value(effective_date, evidence=[form_ev, due_date_ev])

@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_2.field_7",
    type="whole_number",
    mode="calculated",
    provides="days_from_installment_due_date_to_payment_date_installment_1",
)
def days_from_due_date_to_payment_installment_1(context):
    source = embedded("15 Number of days from the due date of")
    source_2 = embedded("installment to the date shown in line 14. . . 15")
    due_ref = embedded("Number of days in line 15 after 4/15/25")
    line_13 = field(context, "ma.source_documents.2025_form_m_2210.page_1.field_32", type="money")
    line_14 = field(context, "ma.source_documents.2025_form_m_2210.page_2.field_3", type="date")
    if line_13 is None or line_14 is None:
        return no_value(evidence=[source, source_2])
    due_date = date("2025-04-15")
    days = whole_number((line_14 - due_date).days)
    days = max(days, whole_number(0))
    return value(days, evidence=[source, source_2, due_ref])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_2.field_8",
    type="whole_number",
    mode="calculated",
    provides="days_from_installment_due_date_to_payment_date_installment_2",
)
def days_from_due_date_to_payment_installment_2(context):
    source = embedded("15 Number of days from the due date of")
    source_2 = embedded("installment to the date shown in line 14. . . 15")
    line_13 = field(context, "ma.source_documents.2025_form_m_2210.page_1.field_33", type="money")
    line_14 = field(context, "ma.source_documents.2025_form_m_2210.page_2.field_4", type="date")
    if line_13 is None or line_14 is None:
        return no_value(evidence=[source, source_2])
    due_date = date("2025-06-15")
    days = whole_number((line_14 - due_date).days)
    days = max(days, whole_number(0))
    return value(days, evidence=[source, source_2])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_2.field_9",
    type="whole_number",
    mode="calculated",
    provides="days_from_installment_due_date_to_payment_date_installment_3",
)
def days_from_due_date_to_payment_installment_3(context):
    source = embedded("15 Number of days from the due date of")
    source_2 = embedded("installment to the date shown in line 14. . . 15")
    line_13 = field(context, "ma.source_documents.2025_form_m_2210.page_1.field_34", type="money")
    line_14 = field(context, "ma.source_documents.2025_form_m_2210.page_2.field_5", type="date")
    if line_13 is None or line_14 is None:
        return no_value(evidence=[source, source_2])
    due_date = date("2025-09-15")
    days = whole_number((line_14 - due_date).days)
    days = max(days, whole_number(0))
    return value(days, evidence=[source, source_2])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_2.field_10",
    type="whole_number",
    mode="calculated",
    provides="days_from_installment_due_date_to_payment_date_installment_4",
)
def days_from_due_date_to_payment_installment_4(context):
    source = embedded("15 Number of days from the due date of")
    source_2 = embedded("installment to the date shown in line 14. . . 15")
    line_13 = field(context, "ma.source_documents.2025_form_m_2210.page_1.field_35", type="money")
    line_14 = field(context, "ma.source_documents.2025_form_m_2210.page_2.field_6", type="date")
    if line_13 is None or line_14 is None:
        return no_value(evidence=[source, source_2])
    due_date = date("2026-01-15")
    days = whole_number((line_14 - due_date).days)
    days = max(days, whole_number(0))
    return value(days, evidence=[source, source_2])

@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_2.field_11",
    type="whole_number",
    mode="calculated",
    provides="days_after_april_15_before_july_1_installment_1",
)
def days_after_april_15_before_july_1_column_a(context):
    source = embedded("16 Number of days in line 15 after 4/15/25")
    source_2 = embedded("and before 7/1/25.. . . . . . . . . . . 16")
    next_period = embedded("Number of days in line 15 after 6/30/25")
    due_ref = instruction(
        "ma.source_documents.2025_form_m_2210.section_0001",
        "April 15; June 15; September 15; and January 15 of the\nnext year.",
    )
    line_15 = field(context, "ma.source_documents.2025_form_m_2210.page_2.field_7", type="whole_number")
    line_14 = field(context, "ma.source_documents.2025_form_m_2210.page_2.field_3", type="date")
    if line_15 is None or line_14 is None:
        return no_value(evidence=[source, source_2])
    if line_15 == 0:
        return value(whole_number(0), evidence=[source, source_2])
    due_date = date("2025-04-15")
    window_start = date("2025-04-15")
    window_end = date("2025-06-30")
    period_start = max(due_date, window_start)
    period_end = min(line_14, window_end)
    days = whole_number((period_end - period_start).days)
    days = max(days, whole_number(0))
    return value(days, evidence=[source, source_2, next_period, due_ref])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_2.field_12",
    type="whole_number",
    mode="calculated",
    provides="days_after_april_15_before_july_1_installment_2",
)
def days_after_april_15_before_july_1_column_b(context):
    source = embedded("16 Number of days in line 15 after 4/15/25")
    source_2 = embedded("and before 7/1/25.. . . . . . . . . . . 16")
    next_period = embedded("Number of days in line 15 after 6/30/25")
    due_ref = instruction(
        "ma.source_documents.2025_form_m_2210.section_0001",
        "April 15; June 15; September 15; and January 15 of the\nnext year.",
    )
    line_15 = field(context, "ma.source_documents.2025_form_m_2210.page_2.field_8", type="whole_number")
    line_14 = field(context, "ma.source_documents.2025_form_m_2210.page_2.field_4", type="date")
    if line_15 is None or line_14 is None:
        return no_value(evidence=[source, source_2])
    if line_15 == 0:
        return value(whole_number(0), evidence=[source, source_2])
    due_date = date("2025-06-15")
    window_start = date("2025-04-15")
    window_end = date("2025-06-30")
    period_start = max(due_date, window_start)
    period_end = min(line_14, window_end)
    days = whole_number((period_end - period_start).days)
    days = max(days, whole_number(0))
    return value(days, evidence=[source, source_2, next_period, due_ref])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_2.field_13",
    type="whole_number",
    mode="calculated",
    provides="days_after_april_15_before_july_1_installment_3",
)
def days_after_april_15_before_july_1_column_c(context):
    source = embedded("16 Number of days in line 15 after 4/15/25")
    source_2 = embedded("and before 7/1/25.. . . . . . . . . . . 16")
    next_period = embedded("Number of days in line 15 after 6/30/25")
    due_ref = instruction(
        "ma.source_documents.2025_form_m_2210.section_0001",
        "April 15; June 15; September 15; and January 15 of the\nnext year.",
    )
    line_15 = field(context, "ma.source_documents.2025_form_m_2210.page_2.field_9", type="whole_number")
    line_14 = field(context, "ma.source_documents.2025_form_m_2210.page_2.field_5", type="date")
    if line_15 is None or line_14 is None:
        return no_value(evidence=[source, source_2])
    if line_15 == 0:
        return value(whole_number(0), evidence=[source, source_2])
    due_date = date("2025-09-15")
    window_start = date("2025-04-15")
    window_end = date("2025-06-30")
    period_start = max(due_date, window_start)
    period_end = min(line_14, window_end)
    days = whole_number((period_end - period_start).days)
    days = max(days, whole_number(0))
    return value(days, evidence=[source, source_2, next_period, due_ref])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_2.field_14",
    type="whole_number",
    mode="calculated",
    provides="days_after_april_15_before_july_1_installment_4",
)
def days_after_april_15_before_july_1_column_d(context):
    source = embedded("16 Number of days in line 15 after 4/15/25")
    source_2 = embedded("and before 7/1/25.. . . . . . . . . . . 16")
    next_period = embedded("Number of days in line 15 after 6/30/25")
    due_ref = instruction(
        "ma.source_documents.2025_form_m_2210.section_0001",
        "April 15; June 15; September 15; and January 15 of the\nnext year.",
    )
    line_15 = field(context, "ma.source_documents.2025_form_m_2210.page_2.field_10", type="whole_number")
    line_14 = field(context, "ma.source_documents.2025_form_m_2210.page_2.field_6", type="date")
    if line_15 is None or line_14 is None:
        return no_value(evidence=[source, source_2])
    if line_15 == 0:
        return value(whole_number(0), evidence=[source, source_2])
    due_date = date("2026-01-15")
    window_start = date("2025-04-15")
    window_end = date("2025-06-30")
    period_start = max(due_date, window_start)
    period_end = min(line_14, window_end)
    days = whole_number((period_end - period_start).days)
    days = max(days, whole_number(0))
    return value(days, evidence=[source, source_2, next_period, due_ref])

@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_2.field_15",
    type="whole_number",
    mode="calculated",
    provides="days_after_june_30_before_october_1_installment_1",
)
def days_after_june_30_before_october_1_column_a(context):
    source = embedded("17 Number of days in line 15 after 6/30/25")
    source_2 = embedded("and before 10/1/25. . . . . . . . . . . 17")
    next_period = embedded("Number of days in line 15 after 9/30/25")
    line_15 = field(context, "ma.source_documents.2025_form_m_2210.page_2.field_7", type="whole_number")
    line_14 = field(context, "ma.source_documents.2025_form_m_2210.page_2.field_3", type="date")
    if line_15 is None or line_14 is None:
        return no_value(evidence=[source, source_2])
    if line_15 == 0:
        return value(whole_number(0), evidence=[source, source_2])
    due_date = date("2025-04-15")
    window_start = date("2025-06-30")
    window_end = date("2025-09-30")
    period_start = max(due_date, window_start)
    period_end = min(line_14, window_end)
    if period_end <= period_start:
        return value(whole_number(0), evidence=[source, source_2, next_period])
    days = whole_number((period_end - period_start).days)
    return value(days, evidence=[source, source_2, next_period])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_2.field_16",
    type="whole_number",
    mode="calculated",
    provides="days_after_june_30_before_october_1_installment_2",
)
def days_after_june_30_before_october_1_column_b(context):
    source = embedded("17 Number of days in line 15 after 6/30/25")
    source_2 = embedded("and before 10/1/25. . . . . . . . . . . 17")
    next_period = embedded("Number of days in line 15 after 9/30/25")
    line_15 = field(context, "ma.source_documents.2025_form_m_2210.page_2.field_8", type="whole_number")
    line_14 = field(context, "ma.source_documents.2025_form_m_2210.page_2.field_4", type="date")
    if line_15 is None or line_14 is None:
        return no_value(evidence=[source, source_2])
    if line_15 == 0:
        return value(whole_number(0), evidence=[source, source_2])
    due_date = date("2025-06-15")
    window_start = date("2025-06-30")
    window_end = date("2025-09-30")
    period_start = max(due_date, window_start)
    period_end = min(line_14, window_end)
    if period_end <= period_start:
        return value(whole_number(0), evidence=[source, source_2, next_period])
    days = whole_number((period_end - period_start).days)
    return value(days, evidence=[source, source_2, next_period])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_2.field_17",
    type="whole_number",
    mode="calculated",
    provides="days_after_june_30_before_october_1_installment_3",
)
def days_after_june_30_before_october_1_column_c(context):
    source = embedded("17 Number of days in line 15 after 6/30/25")
    source_2 = embedded("and before 10/1/25. . . . . . . . . . . 17")
    next_period = embedded("Number of days in line 15 after 9/30/25")
    line_15 = field(context, "ma.source_documents.2025_form_m_2210.page_2.field_9", type="whole_number")
    line_14 = field(context, "ma.source_documents.2025_form_m_2210.page_2.field_5", type="date")
    if line_15 is None or line_14 is None:
        return no_value(evidence=[source, source_2])
    if line_15 == 0:
        return value(whole_number(0), evidence=[source, source_2])
    due_date = date("2025-09-15")
    window_start = date("2025-06-30")
    window_end = date("2025-09-30")
    period_start = max(due_date, window_start)
    period_end = min(line_14, window_end)
    if period_end <= period_start:
        return value(whole_number(0), evidence=[source, source_2, next_period])
    days = whole_number((period_end - period_start).days)
    return value(days, evidence=[source, source_2, next_period])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_2.field_18",
    type="whole_number",
    mode="calculated",
    provides="days_after_june_30_before_october_1_installment_4",
)
def days_after_june_30_before_october_1_column_d(context):
    source = embedded("17 Number of days in line 15 after 6/30/25")
    source_2 = embedded("and before 10/1/25. . . . . . . . . . . 17")
    next_period = embedded("Number of days in line 15 after 9/30/25")
    line_15 = field(context, "ma.source_documents.2025_form_m_2210.page_2.field_10", type="whole_number")
    line_14 = field(context, "ma.source_documents.2025_form_m_2210.page_2.field_6", type="date")
    if line_15 is None or line_14 is None:
        return no_value(evidence=[source, source_2])
    if line_15 == 0:
        return value(whole_number(0), evidence=[source, source_2])
    due_date = date("2026-01-15")
    window_start = date("2025-06-30")
    window_end = date("2025-09-30")
    period_start = max(due_date, window_start)
    period_end = min(line_14, window_end)
    if period_end <= period_start:
        return value(whole_number(0), evidence=[source, source_2, next_period])
    days = whole_number((period_end - period_start).days)
    return value(days, evidence=[source, source_2, next_period])

@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_2.field_19",
    type="whole_number",
    mode="calculated",
    provides="days_after_september_30_before_january_1_installment_1",
)
def days_after_september_30_before_january_1_column_a(context):
    source = embedded("18 Number of days in line 15 after 9/30/25")
    source_2 = embedded("and before 1/1/26. . . . . . . . . . . . 18")
    next_period = embedded("Number of days in line 15 after 12/31/25")
    line_15 = field(context, "ma.source_documents.2025_form_m_2210.page_2.field_7", type="whole_number")
    line_14 = field(context, "ma.source_documents.2025_form_m_2210.page_2.field_3", type="date")
    if line_15 is None or line_14 is None:
        return no_value(evidence=[source, source_2])
    if line_15 == 0:
        return value(whole_number(0), evidence=[source, source_2])
    due_date = date("2025-04-15")
    window_start = date("2025-09-30")
    window_end = date("2025-12-31")
    period_start = max(due_date, window_start)
    period_end = min(line_14, window_end)
    if period_end <= period_start:
        return value(whole_number(0), evidence=[source, source_2, next_period])
    days = whole_number((period_end - period_start).days)
    return value(days, evidence=[source, source_2, next_period])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_2.field_20",
    type="whole_number",
    mode="calculated",
    provides="days_after_september_30_before_january_1_installment_2",
)
def days_after_september_30_before_january_1_column_b(context):
    source = embedded("18 Number of days in line 15 after 9/30/25")
    source_2 = embedded("and before 1/1/26. . . . . . . . . . . . 18")
    next_period = embedded("Number of days in line 15 after 12/31/25")
    line_15 = field(context, "ma.source_documents.2025_form_m_2210.page_2.field_8", type="whole_number")
    line_14 = field(context, "ma.source_documents.2025_form_m_2210.page_2.field_4", type="date")
    if line_15 is None or line_14 is None:
        return no_value(evidence=[source, source_2])
    if line_15 == 0:
        return value(whole_number(0), evidence=[source, source_2])
    due_date = date("2025-06-15")
    window_start = date("2025-09-30")
    window_end = date("2025-12-31")
    period_start = max(due_date, window_start)
    period_end = min(line_14, window_end)
    if period_end <= period_start:
        return value(whole_number(0), evidence=[source, source_2, next_period])
    days = whole_number((period_end - period_start).days)
    return value(days, evidence=[source, source_2, next_period])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_2.field_21",
    type="whole_number",
    mode="calculated",
    provides="days_after_september_30_before_january_1_installment_3",
)
def days_after_september_30_before_january_1_column_c(context):
    source = embedded("18 Number of days in line 15 after 9/30/25")
    source_2 = embedded("and before 1/1/26. . . . . . . . . . . . 18")
    next_period = embedded("Number of days in line 15 after 12/31/25")
    line_15 = field(context, "ma.source_documents.2025_form_m_2210.page_2.field_9", type="whole_number")
    line_14 = field(context, "ma.source_documents.2025_form_m_2210.page_2.field_5", type="date")
    if line_15 is None or line_14 is None:
        return no_value(evidence=[source, source_2])
    if line_15 == 0:
        return value(whole_number(0), evidence=[source, source_2])
    due_date = date("2025-09-15")
    window_start = date("2025-09-30")
    window_end = date("2025-12-31")
    period_start = max(due_date, window_start)
    period_end = min(line_14, window_end)
    if period_end <= period_start:
        return value(whole_number(0), evidence=[source, source_2, next_period])
    days = whole_number((period_end - period_start).days)
    return value(days, evidence=[source, source_2, next_period])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_2.field_22",
    type="whole_number",
    mode="calculated",
    provides="days_after_september_30_before_january_1_installment_4",
)
def days_after_september_30_before_january_1_column_d(context):
    source = embedded("18 Number of days in line 15 after 9/30/25")
    source_2 = embedded("and before 1/1/26. . . . . . . . . . . . 18")
    next_period = embedded("Number of days in line 15 after 12/31/25")
    line_15 = field(context, "ma.source_documents.2025_form_m_2210.page_2.field_10", type="whole_number")
    line_14 = field(context, "ma.source_documents.2025_form_m_2210.page_2.field_6", type="date")
    if line_15 is None or line_14 is None:
        return no_value(evidence=[source, source_2])
    if line_15 == 0:
        return value(whole_number(0), evidence=[source, source_2])
    due_date = date("2026-01-15")
    window_start = date("2025-09-30")
    window_end = date("2025-12-31")
    period_start = max(due_date, window_start)
    period_end = min(line_14, window_end)
    if period_end <= period_start:
        return value(whole_number(0), evidence=[source, source_2, next_period])
    days = whole_number((period_end - period_start).days)
    return value(days, evidence=[source, source_2, next_period])

@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_2.field_23",
    type="whole_number",
    mode="calculated",
    provides="days_after_december_31_before_april_15_installment_1",
)
def days_after_december_31_before_april_15_installment_1(context):
    line_14 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_2.field_3",
        type="date",
    )
    line_15 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_2.field_7",
        type="whole_number",
    )
    source = embedded("19 Number of days in line 15 after 12/31/25")
    source_end = embedded("and before 4/15/26. . . . . . . . . . . 19")
    if line_14 is None or line_15 is None:
        return no_value(evidence=[source, source_end])
    if line_15 == 0:
        return value(0, evidence=[source, source_end])
    start_date = date("2025-12-31")
    cutoff = date("2026-04-15")
    if line_14 <= start_date:
        return value(0, evidence=[source, source_end])
    if line_14 < cutoff:
        return value((line_14 - start_date).days, evidence=[source, source_end])
    return value((cutoff - start_date).days - 1, evidence=[source, source_end])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_2.field_24",
    type="whole_number",
    mode="calculated",
    provides="days_after_december_31_before_april_15_installment_2",
)
def days_after_december_31_before_april_15_installment_2(context):
    line_14 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_2.field_4",
        type="date",
    )
    line_15 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_2.field_8",
        type="whole_number",
    )
    source = embedded("19 Number of days in line 15 after 12/31/25")
    source_end = embedded("and before 4/15/26. . . . . . . . . . . 19")
    if line_14 is None or line_15 is None:
        return no_value(evidence=[source, source_end])
    if line_15 == 0:
        return value(0, evidence=[source, source_end])
    start_date = date("2025-12-31")
    cutoff = date("2026-04-15")
    if line_14 <= start_date:
        return value(0, evidence=[source, source_end])
    if line_14 < cutoff:
        return value((line_14 - start_date).days, evidence=[source, source_end])
    return value((cutoff - start_date).days - 1, evidence=[source, source_end])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_2.field_25",
    type="whole_number",
    mode="calculated",
    provides="days_after_december_31_before_april_15_installment_3",
)
def days_after_december_31_before_april_15_installment_3(context):
    line_14 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_2.field_5",
        type="date",
    )
    line_15 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_2.field_9",
        type="whole_number",
    )
    source = embedded("19 Number of days in line 15 after 12/31/25")
    source_end = embedded("and before 4/15/26. . . . . . . . . . . 19")
    if line_14 is None or line_15 is None:
        return no_value(evidence=[source, source_end])
    if line_15 == 0:
        return value(0, evidence=[source, source_end])
    start_date = date("2025-12-31")
    cutoff = date("2026-04-15")
    if line_14 <= start_date:
        return value(0, evidence=[source, source_end])
    if line_14 < cutoff:
        return value((line_14 - start_date).days, evidence=[source, source_end])
    return value((cutoff - start_date).days - 1, evidence=[source, source_end])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_2.field_26",
    type="whole_number",
    mode="calculated",
    provides="days_after_december_31_before_april_15_installment_4",
)
def days_after_december_31_before_april_15_installment_4(context):
    line_14 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_2.field_6",
        type="date",
    )
    line_15 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_2.field_10",
        type="whole_number",
    )
    source = embedded("19 Number of days in line 15 after 12/31/25")
    source_end = embedded("and before 4/15/26. . . . . . . . . . . 19")
    if line_14 is None or line_15 is None:
        return no_value(evidence=[source, source_end])
    if line_15 == 0:
        return value(0, evidence=[source, source_end])
    due_date = date("2026-01-15")
    cutoff = date("2026-04-15")
    if line_14 < cutoff:
        return value(line_15, evidence=[source, source_end])
    return value((cutoff - due_date).days - 1, evidence=[source, source_end])

@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_2.field_27",
    type="money",
    mode="calculated",
    provides="underpayment_penalty_after_april_15_before_july_1_installment_1",
)
def underpayment_penalty_after_april_15_before_july_1_installment_1(context):
    line_13 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_32",
        type="money",
    )
    line_16 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_2.field_11",
        type="whole_number",
    )
    source_start = embedded("20 Underpayment in line 13 × (number of days")
    source_end = embedded("in line 16 ÷ 365) × 8%. . . . . . . . . . 20")
    if line_13 is None or line_16 is None:
        return no_value(evidence=[source_start, source_end])
    if line_16 == 0:
        return value(dollars(0), evidence=[source_start, source_end])
    return value(
        round_cents(line_13 * line_16 * 0.08 / 365),
        evidence=[source_start, source_end],
    )


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_2.field_28",
    type="money",
    mode="calculated",
    provides="underpayment_penalty_after_april_15_before_july_1_installment_2",
)
def underpayment_penalty_after_april_15_before_july_1_installment_2(context):
    line_13 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_33",
        type="money",
    )
    line_16 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_2.field_12",
        type="whole_number",
    )
    source_start = embedded("20 Underpayment in line 13 × (number of days")
    source_end = embedded("in line 16 ÷ 365) × 8%. . . . . . . . . . 20")
    if line_13 is None or line_16 is None:
        return no_value(evidence=[source_start, source_end])
    if line_16 == 0:
        return value(dollars(0), evidence=[source_start, source_end])
    return value(
        round_cents(line_13 * line_16 * 0.08 / 365),
        evidence=[source_start, source_end],
    )


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_2.field_29",
    type="money",
    mode="calculated",
    provides="underpayment_penalty_after_april_15_before_july_1_installment_3",
)
def underpayment_penalty_after_april_15_before_july_1_installment_3(context):
    line_13 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_34",
        type="money",
    )
    line_16 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_2.field_13",
        type="whole_number",
    )
    source_start = embedded("20 Underpayment in line 13 × (number of days")
    source_end = embedded("in line 16 ÷ 365) × 8%. . . . . . . . . . 20")
    if line_13 is None or line_16 is None:
        return no_value(evidence=[source_start, source_end])
    if line_16 == 0:
        return value(dollars(0), evidence=[source_start, source_end])
    return value(
        round_cents(line_13 * line_16 * 0.08 / 365),
        evidence=[source_start, source_end],
    )


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_2.field_30",
    type="money",
    mode="calculated",
    provides="underpayment_penalty_after_april_15_before_july_1_installment_4",
)
def underpayment_penalty_after_april_15_before_july_1_installment_4(context):
    line_13 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_35",
        type="money",
    )
    line_16 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_2.field_14",
        type="whole_number",
    )
    source_start = embedded("20 Underpayment in line 13 × (number of days")
    source_end = embedded("in line 16 ÷ 365) × 8%. . . . . . . . . . 20")
    if line_13 is None or line_16 is None:
        return no_value(evidence=[source_start, source_end])
    if line_16 == 0:
        return value(dollars(0), evidence=[source_start, source_end])
    return value(
        round_cents(line_13 * line_16 * 0.08 / 365),
        evidence=[source_start, source_end],
    )

@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_2.field_31",
    type="money",
    mode="calculated",
    provides="underpayment_penalty_after_june_30_before_october_1_installment_1",
)
def underpayment_penalty_after_june_30_before_october_1_installment_1(context):
    line_13 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_32",
        type="money",
    )
    line_17 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_2.field_15",
        type="whole_number",
    )
    source_start = embedded("21 Underpayment in line 13 × (number of days")
    source_end = embedded("in line 17 ÷ 365) × 8% . . . . . . . . . . 21")
    if line_13 is None or line_17 is None:
        return no_value(evidence=[source_start, source_end])
    if line_17 == 0:
        return value(dollars(0), evidence=[source_start, source_end])
    return value(
        round_cents(line_13 * line_17 * 0.08 / 365),
        evidence=[source_start, source_end],
    )


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_2.field_32",
    type="money",
    mode="calculated",
    provides="underpayment_penalty_after_june_30_before_october_1_installment_2",
)
def underpayment_penalty_after_june_30_before_october_1_installment_2(context):
    line_13 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_33",
        type="money",
    )
    line_17 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_2.field_16",
        type="whole_number",
    )
    source_start = embedded("21 Underpayment in line 13 × (number of days")
    source_end = embedded("in line 17 ÷ 365) × 8% . . . . . . . . . . 21")
    if line_13 is None or line_17 is None:
        return no_value(evidence=[source_start, source_end])
    if line_17 == 0:
        return value(dollars(0), evidence=[source_start, source_end])
    return value(
        round_cents(line_13 * line_17 * 0.08 / 365),
        evidence=[source_start, source_end],
    )


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_2.field_33",
    type="money",
    mode="calculated",
    provides="underpayment_penalty_after_june_30_before_october_1_installment_3",
)
def underpayment_penalty_after_june_30_before_october_1_installment_3(context):
    line_13 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_34",
        type="money",
    )
    line_17 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_2.field_17",
        type="whole_number",
    )
    source_start = embedded("21 Underpayment in line 13 × (number of days")
    source_end = embedded("in line 17 ÷ 365) × 8% . . . . . . . . . . 21")
    if line_13 is None or line_17 is None:
        return no_value(evidence=[source_start, source_end])
    if line_17 == 0:
        return value(dollars(0), evidence=[source_start, source_end])
    return value(
        round_cents(line_13 * line_17 * 0.08 / 365),
        evidence=[source_start, source_end],
    )


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_2.field_34",
    type="money",
    mode="calculated",
    provides="underpayment_penalty_after_june_30_before_october_1_installment_4",
)
def underpayment_penalty_after_june_30_before_october_1_installment_4(context):
    line_13 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_35",
        type="money",
    )
    line_17 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_2.field_18",
        type="whole_number",
    )
    source_start = embedded("21 Underpayment in line 13 × (number of days")
    source_end = embedded("in line 17 ÷ 365) × 8% . . . . . . . . . . 21")
    if line_13 is None or line_17 is None:
        return no_value(evidence=[source_start, source_end])
    if line_17 == 0:
        return value(dollars(0), evidence=[source_start, source_end])
    return value(
        round_cents(line_13 * line_17 * 0.08 / 365),
        evidence=[source_start, source_end],
    )

@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_2.field_35",
    type="money",
    mode="calculated",
    provides="underpayment_penalty_after_september_30_before_january_1_installment_1",
)
def underpayment_penalty_after_september_30_before_january_1_installment_1(context):
    line_13 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_32",
        type="money",
    )
    line_18 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_2.field_19",
        type="whole_number",
    )
    source_start = embedded("22 Underpayment in line 13 × (number of days")
    source_end = embedded("in line 18 ÷ 365) × 8% . . . . . . . . . . 22")
    if line_13 is None or line_18 is None:
        return no_value(evidence=[source_start, source_end])
    if line_18 == 0:
        return value(dollars(0), evidence=[source_start, source_end])
    return value(
        round_cents(line_13 * line_18 * 0.08 / 365),
        evidence=[source_start, source_end],
    )


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_2.field_36",
    type="money",
    mode="calculated",
    provides="underpayment_penalty_after_september_30_before_january_1_installment_2",
)
def underpayment_penalty_after_september_30_before_january_1_installment_2(context):
    line_13 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_33",
        type="money",
    )
    line_18 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_2.field_20",
        type="whole_number",
    )
    source_start = embedded("22 Underpayment in line 13 × (number of days")
    source_end = embedded("in line 18 ÷ 365) × 8% . . . . . . . . . . 22")
    if line_13 is None or line_18 is None:
        return no_value(evidence=[source_start, source_end])
    if line_18 == 0:
        return value(dollars(0), evidence=[source_start, source_end])
    return value(
        round_cents(line_13 * line_18 * 0.08 / 365),
        evidence=[source_start, source_end],
    )


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_2.field_37",
    type="money",
    mode="calculated",
    provides="underpayment_penalty_after_september_30_before_january_1_installment_3",
)
def underpayment_penalty_after_september_30_before_january_1_installment_3(context):
    line_13 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_34",
        type="money",
    )
    line_18 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_2.field_21",
        type="whole_number",
    )
    source_start = embedded("22 Underpayment in line 13 × (number of days")
    source_end = embedded("in line 18 ÷ 365) × 8% . . . . . . . . . . 22")
    if line_13 is None or line_18 is None:
        return no_value(evidence=[source_start, source_end])
    if line_18 == 0:
        return value(dollars(0), evidence=[source_start, source_end])
    return value(
        round_cents(line_13 * line_18 * 0.08 / 365),
        evidence=[source_start, source_end],
    )


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_2.field_38",
    type="money",
    mode="calculated",
    provides="underpayment_penalty_after_september_30_before_january_1_installment_4",
)
def underpayment_penalty_after_september_30_before_january_1_installment_4(context):
    line_13 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_35",
        type="money",
    )
    line_18 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_2.field_22",
        type="whole_number",
    )
    source_start = embedded("22 Underpayment in line 13 × (number of days")
    source_end = embedded("in line 18 ÷ 365) × 8% . . . . . . . . . . 22")
    if line_13 is None or line_18 is None:
        return no_value(evidence=[source_start, source_end])
    if line_18 == 0:
        return value(dollars(0), evidence=[source_start, source_end])
    return value(
        round_cents(line_13 * line_18 * 0.08 / 365),
        evidence=[source_start, source_end],
    )

@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_2.field_39",
    type="money",
    mode="calculated",
    provides="underpayment_penalty_after_december_31_before_april_15_installment_1",
)
def underpayment_penalty_after_december_31_before_april_15_installment_1(context):
    line_13 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_32",
        type="money",
    )
    line_19 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_2.field_23",
        type="whole_number",
    )
    source_start = embedded("23 Underpayment in line 13 × (number of days")
    source_end = embedded("in line 19 ÷ 365) × 8% . . . . . . . . . . 23")
    if line_13 is None or line_19 is None:
        return no_value(evidence=[source_start, source_end])
    if line_19 == 0:
        return value(dollars(0), evidence=[source_start, source_end])
    return value(
        round_cents(line_13 * line_19 * 0.08 / 365),
        evidence=[source_start, source_end],
    )


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_2.field_40",
    type="money",
    mode="calculated",
    provides="underpayment_penalty_after_december_31_before_april_15_installment_2",
)
def underpayment_penalty_after_december_31_before_april_15_installment_2(context):
    line_13 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_33",
        type="money",
    )
    line_19 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_2.field_24",
        type="whole_number",
    )
    source_start = embedded("23 Underpayment in line 13 × (number of days")
    source_end = embedded("in line 19 ÷ 365) × 8% . . . . . . . . . . 23")
    if line_13 is None or line_19 is None:
        return no_value(evidence=[source_start, source_end])
    if line_19 == 0:
        return value(dollars(0), evidence=[source_start, source_end])
    return value(
        round_cents(line_13 * line_19 * 0.08 / 365),
        evidence=[source_start, source_end],
    )


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_2.field_41",
    type="money",
    mode="calculated",
    provides="underpayment_penalty_after_december_31_before_april_15_installment_3",
)
def underpayment_penalty_after_december_31_before_april_15_installment_3(context):
    line_13 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_34",
        type="money",
    )
    line_19 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_2.field_25",
        type="whole_number",
    )
    source_start = embedded("23 Underpayment in line 13 × (number of days")
    source_end = embedded("in line 19 ÷ 365) × 8% . . . . . . . . . . 23")
    if line_13 is None or line_19 is None:
        return no_value(evidence=[source_start, source_end])
    if line_19 == 0:
        return value(dollars(0), evidence=[source_start, source_end])
    return value(
        round_cents(line_13 * line_19 * 0.08 / 365),
        evidence=[source_start, source_end],
    )


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_2.field_42",
    type="money",
    mode="calculated",
    provides="underpayment_penalty_after_december_31_before_april_15_installment_4",
)
def underpayment_penalty_after_december_31_before_april_15_installment_4(context):
    line_13 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_35",
        type="money",
    )
    line_19 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_2.field_26",
        type="whole_number",
    )
    source_start = embedded("23 Underpayment in line 13 × (number of days")
    source_end = embedded("in line 19 ÷ 365) × 8% . . . . . . . . . . 23")
    if line_13 is None or line_19 is None:
        return no_value(evidence=[source_start, source_end])
    if line_19 == 0:
        return value(dollars(0), evidence=[source_start, source_end])
    return value(
        round_cents(line_13 * line_19 * 0.08 / 365),
        evidence=[source_start, source_end],
    )


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_2.field_43",
    type="money",
    mode="calculated",
    provides="underpayment_penalty_total",
)
def underpayment_penalty_total(context):
    form_ev = embedded(
        "24 Penalty. Add all amounts shown in lines 20 through 23. See instructions"
    )
    exc_ev = instruction(
        "ma.source_documents.2025_form_m_2210.section_0002",
        "If you qualify for an exception, do not complete lines 14 through 24.",
    )
    instr_ev = instruction(
        "ma.source_documents.2025_form_m_2210.section_0005",
        "Add all amounts shown in lines 20 through 23. Enter this amount on\nForm 1, under line 55; Form 1-NR/PY, under line 59; Form 3M, line 21a;\nForm 63D-ELT, Calculation line 12a; or Form NRCR, line 30.",
    )
    line_13_ev = instruction(
        "ma.source_documents.2025_form_m_2210.section_0004",
        "If line 13 shows an underpayment, see the General Information section\nto determine whether you qualify for an exception to, or waiver of, the\nunderpayment penalty. If you do not qualify, continue on through line 24\nto determine your underpayment penalty.",
    )
    exc_farmer = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_3",
        type="boolean",
    )
    exc_no_tax = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_4",
        type="boolean",
    )
    exc_prior_tax = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_5",
        type="boolean",
    )
    if exc_farmer is True or exc_no_tax is True or exc_prior_tax is True:
        return no_value(evidence=[form_ev, exc_ev])
    line_20a = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_2.field_27",
        type="money",
    )
    line_20b = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_2.field_28",
        type="money",
    )
    line_20c = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_2.field_29",
        type="money",
    )
    line_20d = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_2.field_30",
        type="money",
    )
    line_21a = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_2.field_31",
        type="money",
    )
    line_21b = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_2.field_32",
        type="money",
    )
    line_21c = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_2.field_33",
        type="money",
    )
    line_21d = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_2.field_34",
        type="money",
    )
    line_22a = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_2.field_35",
        type="money",
    )
    line_22b = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_2.field_36",
        type="money",
    )
    line_22c = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_2.field_37",
        type="money",
    )
    line_22d = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_2.field_38",
        type="money",
    )
    line_23a = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_2.field_39",
        type="money",
    )
    line_23b = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_2.field_40",
        type="money",
    )
    line_23c = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_2.field_41",
        type="money",
    )
    line_23d = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_2.field_42",
        type="money",
    )
    total = dollars(0)
    has_any = False
    for amount in (
        line_20a,
        line_20b,
        line_20c,
        line_20d,
        line_21a,
        line_21b,
        line_21c,
        line_21d,
        line_22a,
        line_22b,
        line_22c,
        line_22d,
        line_23a,
        line_23b,
        line_23c,
        line_23d,
    ):
        if amount is not None:
            has_any = True
            total = total + amount
    if not has_any:
        return no_value(evidence=[form_ev, instr_ev, line_13_ev])
    return value(total, evidence=[form_ev, instr_ev])

@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_1",
    type="text",
    mode="copied",
)
def taxpayer_name_page_3(context):
    name = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name(s) as shown on page 1 of return",
    )
    return value(name, evidence=[embedded("Name(s) as shown on page 1 of return")])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_2",
    type="text",
    mode="copied",
)
def taxpayer_identification_number_page_3(context):
    tin = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Social Security or Federal Identification number",
    )
    return value(
        tin,
        evidence=[embedded("Social Security or Federal Identification number")],
    )

@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_3",
    type="money",
    mode="user_entry",
)
def taxable_five_percent_income_period_a(context):
    form_ev = embedded(
        "1a Taxable 5.0% income each period (including long-term capital gain income taxed at 5.0%)"
    )
    period_ev = embedded("Jan. 1–March 31")
    instr_ev = instruction(
        "ma.source_documents.2025_form_m_2210.section_0006",
        "If you do not receive taxable income evenly throughout the year, you may\nwish to annualize your income to adjust your required installment amount.",
    )
    annualized = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_6",
        type="boolean",
    )
    if annualized is not True:
        return no_value(evidence=[form_ev, period_ev, instr_ev])
    amount = fact(
        context,
        "taxable_five_percent_income_period.installment_a",
        type="money",
        label="Taxable 5.0% income (Jan. 1–March 31)",
        description="Taxable 5.0% income (including long-term capital gain income taxed at 5.0%) for the period Jan. 1–March 31.",
    )
    if amount is None:
        return no_value(evidence=[form_ev, period_ev])
    return value(amount, evidence=[form_ev, period_ev])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_4",
    type="money",
    mode="user_entry",
)
def taxable_five_percent_income_period_b(context):
    form_ev = embedded(
        "1b Taxable 5.0% income each period (including long-term capital gain income taxed at 5.0%)"
    )
    period_ev = embedded("Jan. 1–May 31")
    instr_ev = instruction(
        "ma.source_documents.2025_form_m_2210.section_0006",
        "If you do not receive taxable income evenly throughout the year, you may\nwish to annualize your income to adjust your required installment amount.",
    )
    annualized = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_6",
        type="boolean",
    )
    if annualized is not True:
        return no_value(evidence=[form_ev, period_ev, instr_ev])
    amount = fact(
        context,
        "taxable_five_percent_income_period.installment_b",
        type="money",
        label="Taxable 5.0% income (Jan. 1–May 31)",
        description="Taxable 5.0% income (including long-term capital gain income taxed at 5.0%) for the period Jan. 1–May 31.",
    )
    if amount is None:
        return no_value(evidence=[form_ev, period_ev])
    return value(amount, evidence=[form_ev, period_ev])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_5",
    type="money",
    mode="user_entry",
)
def taxable_five_percent_income_period_c(context):
    form_ev = embedded(
        "1c Taxable 5.0% income each period (including long-term capital gain income taxed at 5.0%)"
    )
    period_ev = embedded("Jan. 1–August 31")
    instr_ev = instruction(
        "ma.source_documents.2025_form_m_2210.section_0006",
        "If you do not receive taxable income evenly throughout the year, you may\nwish to annualize your income to adjust your required installment amount.",
    )
    annualized = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_6",
        type="boolean",
    )
    if annualized is not True:
        return no_value(evidence=[form_ev, period_ev, instr_ev])
    amount = fact(
        context,
        "taxable_five_percent_income_period.installment_c",
        type="money",
        label="Taxable 5.0% income (Jan. 1–August 31)",
        description="Taxable 5.0% income (including long-term capital gain income taxed at 5.0%) for the period Jan. 1–August 31.",
    )
    if amount is None:
        return no_value(evidence=[form_ev, period_ev])
    return value(amount, evidence=[form_ev, period_ev])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_6",
    type="money",
    mode="user_entry",
)
def taxable_five_percent_income_period_d(context):
    form_ev = embedded(
        "1d Taxable 5.0% income each period (including long-term capital gain income taxed at 5.0%)"
    )
    period_ev = embedded("Jan. 1–December 31")
    instr_ev = instruction(
        "ma.source_documents.2025_form_m_2210.section_0006",
        "If you do not receive taxable income evenly throughout the year, you may\nwish to annualize your income to adjust your required installment amount.",
    )
    annualized = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_6",
        type="boolean",
    )
    if annualized is not True:
        return no_value(evidence=[form_ev, period_ev, instr_ev])
    amount = fact(
        context,
        "taxable_five_percent_income_period.installment_d",
        type="money",
        label="Taxable 5.0% income (Jan. 1–December 31)",
        description="Taxable 5.0% income (including long-term capital gain income taxed at 5.0%) for the period Jan. 1–December 31.",
    )
    if amount is None:
        return no_value(evidence=[form_ev, period_ev])
    return value(amount, evidence=[form_ev, period_ev])

@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_7",
    type="money",
    mode="calculated",
    provides="annualized_five_percent_income_period_1",
)
def annualized_five_percent_income_period_1(context):
    line_1 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_3",
        type="money",
    )
    source = embedded("3 Multiply line 1 by line 2. . . . . . . . . . 3")
    col = embedded("Jan. 1–March 31")
    factor = embedded("4")
    if line_1 is None:
        return no_value(evidence=[source, col, factor])
    return value(line_1 * 4, evidence=[source, col, factor])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_8",
    type="money",
    mode="calculated",
    provides="annualized_five_percent_income_period_2",
)
def annualized_five_percent_income_period_2(context):
    line_1 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_4",
        type="money",
    )
    source = embedded("3 Multiply line 1 by line 2. . . . . . . . . . 3")
    col = embedded("Jan. 1–May 31")
    months_in_year = embedded("12")
    period_months = embedded("5")
    if line_1 is None:
        return no_value(evidence=[source, col, months_in_year, period_months])
    return value(round_cents(line_1 * 12 / 5), evidence=[source, col, months_in_year, period_months])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_9",
    type="money",
    mode="calculated",
    provides="annualized_five_percent_income_period_3",
)
def annualized_five_percent_income_period_3(context):
    line_1 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_5",
        type="money",
    )
    source = embedded("3 Multiply line 1 by line 2. . . . . . . . . . 3")
    col = embedded("Jan. 1–August 31")
    months_in_year = embedded("12")
    period_months = embedded("8")
    if line_1 is None:
        return no_value(evidence=[source, col, months_in_year, period_months])
    return value(round_cents(line_1 * 12 / 8), evidence=[source, col, months_in_year, period_months])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_10",
    type="money",
    mode="calculated",
    provides="annualized_five_percent_income_period_4",
)
def annualized_five_percent_income_period_4(context):
    line_1 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_6",
        type="money",
    )
    source = embedded("3 Multiply line 1 by line 2. . . . . . . . . . 3")
    col = embedded("Jan. 1–December 31")
    if line_1 is None:
        return no_value(evidence=[source, col])
    return value(line_1, evidence=[source, col])

@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_11",
    type="money",
    mode="calculated",
    provides="tax_on_annualized_five_percent_income_period_1",
)
def tax_on_annualized_five_percent_income_period_1(context):
    line_3 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_7",
        type="money",
    )
    source = embedded("4 Tax on amount in line 3.")
    calc = embedded("Multiply line 3 by .05. . . . . . . . . . . 4")
    col = embedded("Jan. 1–March 31")
    if line_3 is None:
        return no_value(evidence=[source, calc, col])
    return value(round_dollars(line_3 * 0.05), evidence=[source, calc, col])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_12",
    type="money",
    mode="calculated",
    provides="tax_on_annualized_five_percent_income_period_2",
)
def tax_on_annualized_five_percent_income_period_2(context):
    line_3 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_8",
        type="money",
    )
    source = embedded("4 Tax on amount in line 3.")
    calc = embedded("Multiply line 3 by .05. . . . . . . . . . . 4")
    col = embedded("Jan. 1–May 31")
    if line_3 is None:
        return no_value(evidence=[source, calc, col])
    return value(round_dollars(line_3 * 0.05), evidence=[source, calc, col])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_13",
    type="money",
    mode="calculated",
    provides="tax_on_annualized_five_percent_income_period_3",
)
def tax_on_annualized_five_percent_income_period_3(context):
    line_3 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_9",
        type="money",
    )
    source = embedded("4 Tax on amount in line 3.")
    calc = embedded("Multiply line 3 by .05. . . . . . . . . . . 4")
    col = embedded("Jan. 1–August 31")
    if line_3 is None:
        return no_value(evidence=[source, calc, col])
    return value(round_dollars(line_3 * 0.05), evidence=[source, calc, col])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_14",
    type="money",
    mode="calculated",
    provides="tax_on_annualized_five_percent_income_period_4",
)
def tax_on_annualized_five_percent_income_period_4(context):
    line_3 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_10",
        type="money",
    )
    source = embedded("4 Tax on amount in line 3.")
    calc = embedded("Multiply line 3 by .05. . . . . . . . . . . 4")
    col = embedded("Jan. 1–December 31")
    if line_3 is None:
        return no_value(evidence=[source, calc, col])
    return value(round_dollars(line_3 * 0.05), evidence=[source, calc, col])

@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_15",
    type="money",
    mode="user_entry",
)
def taxable_eight_point_five_percent_income_period_a(context):
    form_ev = embedded("5a Taxable 8.5% income each period")
    period_ev = embedded("Jan. 1–March 31")
    instr_ev = instruction(
        "ma.source_documents.2025_form_m_2210.section_0006",
        "If you do not receive taxable income evenly throughout the year, you may\nwish to annualize your income to adjust your required installment amount.",
    )
    annualized = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_6",
        type="boolean",
    )
    if annualized is not True:
        return no_value(evidence=[form_ev, period_ev, instr_ev])
    amount = fact(
        context,
        "taxable_eight_point_five_percent_income_period.installment_a",
        type="money",
        label="Taxable 8.5% income (Jan. 1–March 31)",
        description="Taxable 8.5% income for the period Jan. 1–March 31.",
    )
    if amount is None:
        return no_value(evidence=[form_ev, period_ev])
    return value(amount, evidence=[form_ev, period_ev])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_16",
    type="money",
    mode="user_entry",
)
def taxable_eight_point_five_percent_income_period_b(context):
    form_ev = embedded("5b Taxable 8.5% income each period")
    period_ev = embedded("Jan. 1–May 31")
    instr_ev = instruction(
        "ma.source_documents.2025_form_m_2210.section_0006",
        "If you do not receive taxable income evenly throughout the year, you may\nwish to annualize your income to adjust your required installment amount.",
    )
    annualized = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_6",
        type="boolean",
    )
    if annualized is not True:
        return no_value(evidence=[form_ev, period_ev, instr_ev])
    amount = fact(
        context,
        "taxable_eight_point_five_percent_income_period.installment_b",
        type="money",
        label="Taxable 8.5% income (Jan. 1–May 31)",
        description="Taxable 8.5% income for the period Jan. 1–May 31.",
    )
    if amount is None:
        return no_value(evidence=[form_ev, period_ev])
    return value(amount, evidence=[form_ev, period_ev])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_17",
    type="money",
    mode="user_entry",
)
def taxable_eight_point_five_percent_income_period_c(context):
    form_ev = embedded("5c Taxable 8.5% income each period")
    period_ev = embedded("Jan. 1–August 31")
    instr_ev = instruction(
        "ma.source_documents.2025_form_m_2210.section_0006",
        "If you do not receive taxable income evenly throughout the year, you may\nwish to annualize your income to adjust your required installment amount.",
    )
    annualized = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_6",
        type="boolean",
    )
    if annualized is not True:
        return no_value(evidence=[form_ev, period_ev, instr_ev])
    amount = fact(
        context,
        "taxable_eight_point_five_percent_income_period.installment_c",
        type="money",
        label="Taxable 8.5% income (Jan. 1–August 31)",
        description="Taxable 8.5% income for the period Jan. 1–August 31.",
    )
    if amount is None:
        return no_value(evidence=[form_ev, period_ev])
    return value(amount, evidence=[form_ev, period_ev])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_18",
    type="money",
    mode="user_entry",
)
def taxable_eight_point_five_percent_income_period_d(context):
    form_ev = embedded("5d Taxable 8.5% income each period")
    period_ev = embedded("Jan. 1–December 31")
    instr_ev = instruction(
        "ma.source_documents.2025_form_m_2210.section_0006",
        "If you do not receive taxable income evenly throughout the year, you may\nwish to annualize your income to adjust your required installment amount.",
    )
    annualized = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_6",
        type="boolean",
    )
    if annualized is not True:
        return no_value(evidence=[form_ev, period_ev, instr_ev])
    amount = fact(
        context,
        "taxable_eight_point_five_percent_income_period.installment_d",
        type="money",
        label="Taxable 8.5% income (Jan. 1–December 31)",
        description="Taxable 8.5% income for the period Jan. 1–December 31.",
    )
    if amount is None:
        return no_value(evidence=[form_ev, period_ev])
    return value(amount, evidence=[form_ev, period_ev])

@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_19",
    type="money",
    mode="calculated",
    provides="annualized_eight_point_five_percent_income_period_1",
)
def annualized_eight_point_five_percent_income_period_1(context):
    line_5 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_15",
        type="money",
    )
    source = embedded("7 Multiply line 5 by line 6.")
    col = embedded("Jan. 1–March 31")
    factor = embedded("4")
    if line_5 is None:
        return no_value(evidence=[source, col, factor])
    return value(line_5 * 4, evidence=[source, col, factor])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_20",
    type="money",
    mode="calculated",
    provides="annualized_eight_point_five_percent_income_period_2",
)
def annualized_eight_point_five_percent_income_period_2(context):
    line_5 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_16",
        type="money",
    )
    source = embedded("7 Multiply line 5 by line 6.")
    col = embedded("Jan. 1–May 31")
    months_in_year = embedded("12")
    period_months = embedded("5")
    if line_5 is None:
        return no_value(evidence=[source, col, months_in_year, period_months])
    return value(round_cents(line_5 * 12 / 5), evidence=[source, col, months_in_year, period_months])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_21",
    type="money",
    mode="calculated",
    provides="annualized_eight_point_five_percent_income_period_3",
)
def annualized_eight_point_five_percent_income_period_3(context):
    line_5 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_17",
        type="money",
    )
    source = embedded("7 Multiply line 5 by line 6.")
    col = embedded("Jan. 1–August 31")
    months_in_year = embedded("12")
    period_months = embedded("8")
    if line_5 is None:
        return no_value(evidence=[source, col, months_in_year, period_months])
    return value(round_cents(line_5 * 12 / 8), evidence=[source, col, months_in_year, period_months])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_22",
    type="money",
    mode="calculated",
    provides="annualized_eight_point_five_percent_income_period_4",
)
def annualized_eight_point_five_percent_income_period_4(context):
    line_5 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_18",
        type="money",
    )
    source = embedded("7 Multiply line 5 by line 6.")
    col = embedded("Jan. 1–December 31")
    if line_5 is None:
        return no_value(evidence=[source, col])
    return value(line_5, evidence=[source, col])

@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_23",
    type="money",
    mode="calculated",
    provides="tax_on_annualized_eight_point_five_percent_income_period_1",
)
def tax_on_annualized_eight_point_five_percent_income_period_1(context):
    line_7 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_19",
        type="money",
    )
    source = embedded("8 Tax on amount in line 7.")
    calc = embedded("Multiply line 7 by .085.")
    col = embedded("Jan. 1–March 31")
    if line_7 is None:
        return no_value(evidence=[source, calc, col])
    return value(round_dollars(line_7 * 0.085), evidence=[source, calc, col])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_24",
    type="money",
    mode="calculated",
    provides="tax_on_annualized_eight_point_five_percent_income_period_2",
)
def tax_on_annualized_eight_point_five_percent_income_period_2(context):
    line_7 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_20",
        type="money",
    )
    source = embedded("8 Tax on amount in line 7.")
    calc = embedded("Multiply line 7 by .085.")
    col = embedded("Jan. 1–May 31")
    if line_7 is None:
        return no_value(evidence=[source, calc, col])
    return value(round_dollars(line_7 * 0.085), evidence=[source, calc, col])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_25",
    type="money",
    mode="calculated",
    provides="tax_on_annualized_eight_point_five_percent_income_period_3",
)
def tax_on_annualized_eight_point_five_percent_income_period_3(context):
    line_7 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_21",
        type="money",
    )
    source = embedded("8 Tax on amount in line 7.")
    calc = embedded("Multiply line 7 by .085.")
    col = embedded("Jan. 1–August 31")
    if line_7 is None:
        return no_value(evidence=[source, calc, col])
    return value(round_dollars(line_7 * 0.085), evidence=[source, calc, col])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_26",
    type="money",
    mode="calculated",
    provides="tax_on_annualized_eight_point_five_percent_income_period_4",
)
def tax_on_annualized_eight_point_five_percent_income_period_4(context):
    line_7 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_22",
        type="money",
    )
    source = embedded("8 Tax on amount in line 7.")
    calc = embedded("Multiply line 7 by .085.")
    col = embedded("Jan. 1–December 31")
    if line_7 is None:
        return no_value(evidence=[source, calc, col])
    return value(round_dollars(line_7 * 0.085), evidence=[source, calc, col])

@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_27",
    type="money",
    mode="user_entry",
)
def taxable_twelve_percent_income_period_a(context):
    form_ev = embedded("9a Taxable 12% income each period")
    period_ev = embedded("Jan. 1–March 31")
    instr_ev = instruction(
        "ma.source_documents.2025_form_m_2210.section_0006",
        "If you do not receive taxable income evenly throughout the year, you may\nwish to annualize your income to adjust your required installment amount.",
    )
    annualized = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_6",
        type="boolean",
    )
    if annualized is not True:
        return no_value(evidence=[form_ev, period_ev, instr_ev])
    amount = fact(
        context,
        "taxable_twelve_percent_income_period.installment_a",
        type="money",
        label="Taxable 12% income (Jan. 1–March 31)",
        description="Taxable 12% income for the period Jan. 1–March 31.",
    )
    if amount is None:
        return no_value(evidence=[form_ev, period_ev])
    return value(amount, evidence=[form_ev, period_ev])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_28",
    type="money",
    mode="user_entry",
)
def taxable_twelve_percent_income_period_b(context):
    form_ev = embedded("9b Taxable 12% income each period")
    period_ev = embedded("Jan. 1–May 31")
    instr_ev = instruction(
        "ma.source_documents.2025_form_m_2210.section_0006",
        "If you do not receive taxable income evenly throughout the year, you may\nwish to annualize your income to adjust your required installment amount.",
    )
    annualized = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_6",
        type="boolean",
    )
    if annualized is not True:
        return no_value(evidence=[form_ev, period_ev, instr_ev])
    amount = fact(
        context,
        "taxable_twelve_percent_income_period.installment_b",
        type="money",
        label="Taxable 12% income (Jan. 1–May 31)",
        description="Taxable 12% income for the period Jan. 1–May 31.",
    )
    if amount is None:
        return no_value(evidence=[form_ev, period_ev])
    return value(amount, evidence=[form_ev, period_ev])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_29",
    type="money",
    mode="user_entry",
)
def taxable_twelve_percent_income_period_c(context):
    form_ev = embedded("9c Taxable 12% income each period")
    period_ev = embedded("Jan. 1–August 31")
    instr_ev = instruction(
        "ma.source_documents.2025_form_m_2210.section_0006",
        "If you do not receive taxable income evenly throughout the year, you may\nwish to annualize your income to adjust your required installment amount.",
    )
    annualized = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_6",
        type="boolean",
    )
    if annualized is not True:
        return no_value(evidence=[form_ev, period_ev, instr_ev])
    amount = fact(
        context,
        "taxable_twelve_percent_income_period.installment_c",
        type="money",
        label="Taxable 12% income (Jan. 1–August 31)",
        description="Taxable 12% income for the period Jan. 1–August 31.",
    )
    if amount is None:
        return no_value(evidence=[form_ev, period_ev])
    return value(amount, evidence=[form_ev, period_ev])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_30",
    type="money",
    mode="user_entry",
)
def taxable_twelve_percent_income_period_d(context):
    form_ev = embedded("9d Taxable 12% income each period")
    period_ev = embedded("Jan. 1–December 31")
    instr_ev = instruction(
        "ma.source_documents.2025_form_m_2210.section_0006",
        "If you do not receive taxable income evenly throughout the year, you may\nwish to annualize your income to adjust your required installment amount.",
    )
    annualized = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_6",
        type="boolean",
    )
    if annualized is not True:
        return no_value(evidence=[form_ev, period_ev, instr_ev])
    amount = fact(
        context,
        "taxable_twelve_percent_income_period.installment_d",
        type="money",
        label="Taxable 12% income (Jan. 1–December 31)",
        description="Taxable 12% income for the period Jan. 1–December 31.",
    )
    if amount is None:
        return no_value(evidence=[form_ev, period_ev])
    return value(amount, evidence=[form_ev, period_ev])

@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_31",
    type="money",
    mode="calculated",
    provides="annualized_twelve_percent_income_period_1",
)
def annualized_twelve_percent_income_period_1(context):
    line_9 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_27",
        type="money",
    )
    source = embedded("11 Multiply line 9 by line 10.")
    col = embedded("Jan. 1–March 31")
    factor = embedded("4")
    if line_9 is None:
        return no_value(evidence=[source, col, factor])
    return value(line_9 * 4, evidence=[source, col, factor])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_32",
    type="money",
    mode="calculated",
    provides="annualized_twelve_percent_income_period_2",
)
def annualized_twelve_percent_income_period_2(context):
    line_9 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_28",
        type="money",
    )
    source = embedded("11 Multiply line 9 by line 10.")
    col = embedded("Jan. 1–May 31")
    months_in_year = embedded("12")
    period_months = embedded("5")
    if line_9 is None:
        return no_value(evidence=[source, col, months_in_year, period_months])
    return value(round_cents(line_9 * 12 / 5), evidence=[source, col, months_in_year, period_months])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_33",
    type="money",
    mode="calculated",
    provides="annualized_twelve_percent_income_period_3",
)
def annualized_twelve_percent_income_period_3(context):
    line_9 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_29",
        type="money",
    )
    source = embedded("11 Multiply line 9 by line 10.")
    col = embedded("Jan. 1–August 31")
    months_in_year = embedded("12")
    period_months = embedded("8")
    if line_9 is None:
        return no_value(evidence=[source, col, months_in_year, period_months])
    return value(round_cents(line_9 * 12 / 8), evidence=[source, col, months_in_year, period_months])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_34",
    type="money",
    mode="calculated",
    provides="annualized_twelve_percent_income_period_4",
)
def annualized_twelve_percent_income_period_4(context):
    line_9 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_30",
        type="money",
    )
    source = embedded("11 Multiply line 9 by line 10.")
    col = embedded("Jan. 1–December 31")
    if line_9 is None:
        return no_value(evidence=[source, col])
    return value(line_9, evidence=[source, col])

@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_35",
    type="money",
    mode="calculated",
    provides="tax_on_annualized_twelve_percent_income_period_1",
)
def tax_on_annualized_twelve_percent_income_period_1(context):
    line_11 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_31",
        type="money",
    )
    source = embedded("12 Tax on amount in line 11.")
    calc = embedded("Multiply line 11 by .12. . . . . . . . . . 12")
    col = embedded("Jan. 1–March 31")
    if line_11 is None:
        return no_value(evidence=[source, calc, col])
    return value(round_dollars(line_11 * 0.12), evidence=[source, calc, col])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_36",
    type="money",
    mode="calculated",
    provides="tax_on_annualized_twelve_percent_income_period_2",
)
def tax_on_annualized_twelve_percent_income_period_2(context):
    line_11 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_32",
        type="money",
    )
    source = embedded("12 Tax on amount in line 11.")
    calc = embedded("Multiply line 11 by .12. . . . . . . . . . 12")
    col = embedded("Jan. 1–May 31")
    if line_11 is None:
        return no_value(evidence=[source, calc, col])
    return value(round_dollars(line_11 * 0.12), evidence=[source, calc, col])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_37",
    type="money",
    mode="calculated",
    provides="tax_on_annualized_twelve_percent_income_period_3",
)
def tax_on_annualized_twelve_percent_income_period_3(context):
    line_11 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_33",
        type="money",
    )
    source = embedded("12 Tax on amount in line 11.")
    calc = embedded("Multiply line 11 by .12. . . . . . . . . . 12")
    col = embedded("Jan. 1–August 31")
    if line_11 is None:
        return no_value(evidence=[source, calc, col])
    return value(round_dollars(line_11 * 0.12), evidence=[source, calc, col])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_38",
    type="money",
    mode="calculated",
    provides="tax_on_annualized_twelve_percent_income_period_4",
)
def tax_on_annualized_twelve_percent_income_period_4(context):
    line_11 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_34",
        type="money",
    )
    source = embedded("12 Tax on amount in line 11.")
    calc = embedded("Multiply line 11 by .12. . . . . . . . . . 12")
    col = embedded("Jan. 1–December 31")
    if line_11 is None:
        return no_value(evidence=[source, calc, col])
    return value(round_dollars(line_11 * 0.12), evidence=[source, calc, col])

@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_39",
    type="money",
    mode="calculated",
    provides="total_taxable_income_period_1",
)
def total_taxable_income_period_1(context):
    elected = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_6",
        type="boolean",
    )
    source = embedded("13 Total taxable income each period.")
    calc = embedded("Add lines 1, 5, and 9. . . . . . . . . . 13")
    col = embedded("Jan. 1–March 31")
    if elected is not True:
        return no_value(evidence=[source, calc, col])
    line_1 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_3",
        type="money",
        blank="zero",
    )
    line_5 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_15",
        type="money",
        blank="zero",
    )
    line_9 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_27",
        type="money",
        blank="zero",
    )
    return value(line_1 + line_5 + line_9, evidence=[source, calc, col])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_40",
    type="money",
    mode="calculated",
    provides="total_taxable_income_period_2",
)
def total_taxable_income_period_2(context):
    elected = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_6",
        type="boolean",
    )
    source = embedded("13 Total taxable income each period.")
    calc = embedded("Add lines 1, 5, and 9. . . . . . . . . . 13")
    col = embedded("Jan. 1–May 31")
    if elected is not True:
        return no_value(evidence=[source, calc, col])
    line_1 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_4",
        type="money",
        blank="zero",
    )
    line_5 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_16",
        type="money",
        blank="zero",
    )
    line_9 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_28",
        type="money",
        blank="zero",
    )
    return value(line_1 + line_5 + line_9, evidence=[source, calc, col])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_41",
    type="money",
    mode="calculated",
    provides="total_taxable_income_period_3",
)
def total_taxable_income_period_3(context):
    elected = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_6",
        type="boolean",
    )
    source = embedded("13 Total taxable income each period.")
    calc = embedded("Add lines 1, 5, and 9. . . . . . . . . . 13")
    col = embedded("Jan. 1–August 31")
    if elected is not True:
        return no_value(evidence=[source, calc, col])
    line_1 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_5",
        type="money",
        blank="zero",
    )
    line_5 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_17",
        type="money",
        blank="zero",
    )
    line_9 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_29",
        type="money",
        blank="zero",
    )
    return value(line_1 + line_5 + line_9, evidence=[source, calc, col])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_42",
    type="money",
    mode="calculated",
    provides="total_taxable_income_period_4",
)
def total_taxable_income_period_4(context):
    elected = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_6",
        type="boolean",
    )
    source = embedded("13 Total taxable income each period.")
    calc = embedded("Add lines 1, 5, and 9. . . . . . . . . . 13")
    col = embedded("Jan. 1–December 31")
    if elected is not True:
        return no_value(evidence=[source, calc, col])
    line_1 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_6",
        type="money",
        blank="zero",
    )
    line_5 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_18",
        type="money",
        blank="zero",
    )
    line_9 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_30",
        type="money",
        blank="zero",
    )
    return value(line_1 + line_5 + line_9, evidence=[source, calc, col])

@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_43",
    type="money",
    mode="calculated",
    provides="total_tax_on_income_period_1",
)
def total_tax_on_income_period_1(context):
    elected = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_6",
        type="boolean",
    )
    source = embedded("14 Total tax on income each period.")
    calc = embedded("Add lines 4, 8, and 12.")
    col = embedded("Jan. 1–March 31")
    if elected is not True:
        return no_value(evidence=[source, calc, col])
    line_4 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_11",
        type="money",
        blank="zero",
    )
    line_8 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_23",
        type="money",
        blank="zero",
    )
    line_12 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_35",
        type="money",
        blank="zero",
    )
    return value(line_4 + line_8 + line_12, evidence=[source, calc, col])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_44",
    type="money",
    mode="calculated",
    provides="total_tax_on_income_period_2",
)
def total_tax_on_income_period_2(context):
    elected = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_6",
        type="boolean",
    )
    source = embedded("14 Total tax on income each period.")
    calc = embedded("Add lines 4, 8, and 12.")
    col = embedded("Jan. 1–May 31")
    if elected is not True:
        return no_value(evidence=[source, calc, col])
    line_4 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_12",
        type="money",
        blank="zero",
    )
    line_8 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_24",
        type="money",
        blank="zero",
    )
    line_12 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_36",
        type="money",
        blank="zero",
    )
    return value(line_4 + line_8 + line_12, evidence=[source, calc, col])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_45",
    type="money",
    mode="calculated",
    provides="total_tax_on_income_period_3",
)
def total_tax_on_income_period_3(context):
    elected = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_6",
        type="boolean",
    )
    source = embedded("14 Total tax on income each period.")
    calc = embedded("Add lines 4, 8, and 12.")
    col = embedded("Jan. 1–August 31")
    if elected is not True:
        return no_value(evidence=[source, calc, col])
    line_4 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_13",
        type="money",
        blank="zero",
    )
    line_8 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_25",
        type="money",
        blank="zero",
    )
    line_12 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_37",
        type="money",
        blank="zero",
    )
    return value(line_4 + line_8 + line_12, evidence=[source, calc, col])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_46",
    type="money",
    mode="calculated",
    provides="total_tax_on_income_period_4",
)
def total_tax_on_income_period_4(context):
    elected = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_6",
        type="boolean",
    )
    source = embedded("14 Total tax on income each period.")
    calc = embedded("Add lines 4, 8, and 12.")
    col = embedded("Jan. 1–December 31")
    if elected is not True:
        return no_value(evidence=[source, calc, col])
    line_4 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_14",
        type="money",
        blank="zero",
    )
    line_8 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_26",
        type="money",
        blank="zero",
    )
    line_12 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_38",
        type="money",
        blank="zero",
    )
    return value(line_4 + line_8 + line_12, evidence=[source, calc, col])

@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_47",
    type="money",
    mode="calculated",
    provides="excess_taxable_income_over_surtax_threshold_period_1",
)
def excess_taxable_income_over_surtax_threshold_period_1(context):
    line_13 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_39",
        type="money",
    )
    source = embedded("16 Subtract line 15 from line 13.")
    floor_ev = embedded("If less than 0, enter 0..")
    threshold_label_ev = embedded("4% Surtax threshold")
    threshold_ev = embedded("$1,083,150")
    col = embedded("Jan. 1–March 31")
    if line_13 is None:
        return no_value(
            evidence=[source, floor_ev, threshold_label_ev, threshold_ev, col]
        )
    excess = max(dollars(0), line_13 - dollars(1083150))
    return value(
        excess,
        evidence=[source, floor_ev, threshold_label_ev, threshold_ev, col],
    )


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_48",
    type="money",
    mode="calculated",
    provides="excess_taxable_income_over_surtax_threshold_period_2",
)
def excess_taxable_income_over_surtax_threshold_period_2(context):
    line_13 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_40",
        type="money",
    )
    source = embedded("16 Subtract line 15 from line 13.")
    floor_ev = embedded("If less than 0, enter 0..")
    threshold_label_ev = embedded("4% Surtax threshold")
    threshold_ev = embedded("$1,083,150")
    col = embedded("Jan. 1–May 31")
    if line_13 is None:
        return no_value(
            evidence=[source, floor_ev, threshold_label_ev, threshold_ev, col]
        )
    excess = max(dollars(0), line_13 - dollars(1083150))
    return value(
        excess,
        evidence=[source, floor_ev, threshold_label_ev, threshold_ev, col],
    )


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_49",
    type="money",
    mode="calculated",
    provides="excess_taxable_income_over_surtax_threshold_period_3",
)
def excess_taxable_income_over_surtax_threshold_period_3(context):
    line_13 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_41",
        type="money",
    )
    source = embedded("16 Subtract line 15 from line 13.")
    floor_ev = embedded("If less than 0, enter 0..")
    threshold_label_ev = embedded("4% Surtax threshold")
    threshold_ev = embedded("$1,083,150")
    col = embedded("Jan. 1–August 31")
    if line_13 is None:
        return no_value(
            evidence=[source, floor_ev, threshold_label_ev, threshold_ev, col]
        )
    excess = max(dollars(0), line_13 - dollars(1083150))
    return value(
        excess,
        evidence=[source, floor_ev, threshold_label_ev, threshold_ev, col],
    )


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_50",
    type="money",
    mode="calculated",
    provides="excess_taxable_income_over_surtax_threshold_period_4",
)
def excess_taxable_income_over_surtax_threshold_period_4(context):
    line_13 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_42",
        type="money",
    )
    source = embedded("16 Subtract line 15 from line 13.")
    floor_ev = embedded("If less than 0, enter 0..")
    threshold_label_ev = embedded("4% Surtax threshold")
    threshold_ev = embedded("$1,083,150")
    col = embedded("Jan. 1–December 31")
    if line_13 is None:
        return no_value(
            evidence=[source, floor_ev, threshold_label_ev, threshold_ev, col]
        )
    excess = max(dollars(0), line_13 - dollars(1083150))
    return value(
        excess,
        evidence=[source, floor_ev, threshold_label_ev, threshold_ev, col],
    )

@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_51",
    type="money",
    mode="calculated",
    provides="annualized_excess_taxable_income_over_surtax_threshold_period_1",
)
def annualized_excess_taxable_income_over_surtax_threshold_period_1(context):
    line_16 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_47",
        type="money",
    )
    source = embedded("18 Multiply line 16 by line 17. . . . . . . . 18")
    col = embedded("Jan. 1–March 31")
    factor = embedded("4")
    if line_16 is None:
        return no_value(evidence=[source, col, factor])
    return value(line_16 * 4, evidence=[source, col, factor])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_52",
    type="money",
    mode="calculated",
    provides="annualized_excess_taxable_income_over_surtax_threshold_period_2",
)
def annualized_excess_taxable_income_over_surtax_threshold_period_2(context):
    line_16 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_48",
        type="money",
    )
    source = embedded("18 Multiply line 16 by line 17. . . . . . . . 18")
    col = embedded("Jan. 1–May 31")
    months_in_year = embedded("12")
    period_months = embedded("5")
    if line_16 is None:
        return no_value(evidence=[source, col, months_in_year, period_months])
    return value(
        round_cents(line_16 * 12 / 5),
        evidence=[source, col, months_in_year, period_months],
    )


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_53",
    type="money",
    mode="calculated",
    provides="annualized_excess_taxable_income_over_surtax_threshold_period_3",
)
def annualized_excess_taxable_income_over_surtax_threshold_period_3(context):
    line_16 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_49",
        type="money",
    )
    source = embedded("18 Multiply line 16 by line 17. . . . . . . . 18")
    col = embedded("Jan. 1–August 31")
    months_in_year = embedded("12")
    period_months = embedded("8")
    if line_16 is None:
        return no_value(evidence=[source, col, months_in_year, period_months])
    return value(
        round_cents(line_16 * 12 / 8),
        evidence=[source, col, months_in_year, period_months],
    )


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_54",
    type="money",
    mode="calculated",
    provides="annualized_excess_taxable_income_over_surtax_threshold_period_4",
)
def annualized_excess_taxable_income_over_surtax_threshold_period_4(context):
    line_16 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_50",
        type="money",
    )
    source = embedded("18 Multiply line 16 by line 17. . . . . . . . 18")
    col = embedded("Jan. 1–December 31")
    if line_16 is None:
        return no_value(evidence=[source, col])
    return value(line_16, evidence=[source, col])

@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_55",
    type="money",
    mode="calculated",
    provides="surtax_on_annualized_excess_income_period_1",
)
def surtax_on_annualized_excess_income_period_1(context):
    line_18 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_51",
        type="money",
    )
    source = embedded("19 4% Surtax on amount in line 18.")
    calc = embedded("Multiply line 18 by .04. . . . . . . . . . 19")
    col = embedded("Jan. 1–March 31")
    if line_18 is None:
        return no_value(evidence=[source, calc, col])
    return value(round_cents(line_18 * 0.04), evidence=[source, calc, col])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_56",
    type="money",
    mode="calculated",
    provides="surtax_on_annualized_excess_income_period_2",
)
def surtax_on_annualized_excess_income_period_2(context):
    line_18 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_52",
        type="money",
    )
    source = embedded("19 4% Surtax on amount in line 18.")
    calc = embedded("Multiply line 18 by .04. . . . . . . . . . 19")
    col = embedded("Jan. 1–May 31")
    if line_18 is None:
        return no_value(evidence=[source, calc, col])
    return value(round_cents(line_18 * 0.04), evidence=[source, calc, col])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_57",
    type="money",
    mode="calculated",
    provides="surtax_on_annualized_excess_income_period_3",
)
def surtax_on_annualized_excess_income_period_3(context):
    line_18 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_53",
        type="money",
    )
    source = embedded("19 4% Surtax on amount in line 18.")
    calc = embedded("Multiply line 18 by .04. . . . . . . . . . 19")
    col = embedded("Jan. 1–August 31")
    if line_18 is None:
        return no_value(evidence=[source, calc, col])
    return value(round_cents(line_18 * 0.04), evidence=[source, calc, col])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_58",
    type="money",
    mode="calculated",
    provides="surtax_on_annualized_excess_income_period_4",
)
def surtax_on_annualized_excess_income_period_4(context):
    line_18 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_54",
        type="money",
    )
    source = embedded("19 4% Surtax on amount in line 18.")
    calc = embedded("Multiply line 18 by .04. . . . . . . . . . 19")
    col = embedded("Jan. 1–December 31")
    if line_18 is None:
        return no_value(evidence=[source, calc, col])
    return value(round_cents(line_18 * 0.04), evidence=[source, calc, col])

@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_59",
    type="money",
    mode="calculated",
    provides="total_tax_period_1",
)
def total_tax_period_1(context):
    val_14 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_43",
        type="money",
    )
    val_19 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_55",
        type="money",
    )
    source = embedded("20 Total tax. Add lines 14 and 19. . . . . . . 20")
    col = embedded("Jan. 1–March 31")
    if val_14 is None and val_19 is None:
        return no_value(evidence=[source, col])
    line_14 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_43",
        type="money",
        blank="zero",
    )
    line_19 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_55",
        type="money",
        blank="zero",
    )
    return value(line_14 + line_19, evidence=[source, col])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_60",
    type="money",
    mode="calculated",
    provides="total_tax_period_2",
)
def total_tax_period_2(context):
    val_14 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_44",
        type="money",
    )
    val_19 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_56",
        type="money",
    )
    source = embedded("20 Total tax. Add lines 14 and 19. . . . . . . 20")
    col = embedded("Jan. 1–May 31")
    if val_14 is None and val_19 is None:
        return no_value(evidence=[source, col])
    line_14 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_44",
        type="money",
        blank="zero",
    )
    line_19 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_56",
        type="money",
        blank="zero",
    )
    return value(line_14 + line_19, evidence=[source, col])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_61",
    type="money",
    mode="calculated",
    provides="total_tax_period_3",
)
def total_tax_period_3(context):
    val_14 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_45",
        type="money",
    )
    val_19 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_57",
        type="money",
    )
    source = embedded("20 Total tax. Add lines 14 and 19. . . . . . . 20")
    col = embedded("Jan. 1–August 31")
    if val_14 is None and val_19 is None:
        return no_value(evidence=[source, col])
    line_14 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_45",
        type="money",
        blank="zero",
    )
    line_19 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_57",
        type="money",
        blank="zero",
    )
    return value(line_14 + line_19, evidence=[source, col])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_62",
    type="money",
    mode="calculated",
    provides="total_tax_period_4",
)
def total_tax_period_4(context):
    val_14 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_46",
        type="money",
    )
    val_19 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_58",
        type="money",
    )
    source = embedded("20 Total tax. Add lines 14 and 19. . . . . . . 20")
    col = embedded("Jan. 1–December 31")
    if val_14 is None and val_19 is None:
        return no_value(evidence=[source, col])
    line_14 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_46",
        type="money",
        blank="zero",
    )
    line_19 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_58",
        type="money",
        blank="zero",
    )
    return value(line_14 + line_19, evidence=[source, col])

@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_63",
    type="money",
    mode="user_entry",
)
def total_credits_period_a(context):
    form_ev = embedded("21a Total credits")
    period_ev = embedded("Jan. 1–March 31")
    instr_ev = instruction(
        "ma.source_documents.2025_form_m_2210.section_0006",
        "If you do not receive taxable income evenly throughout the year, you may\nwish to annualize your income to adjust your required installment amount.",
    )
    annualized = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_6",
        type="boolean",
    )
    if annualized is not True:
        return no_value(evidence=[form_ev, period_ev, instr_ev])
    amount = fact(
        context,
        "total_credits_period.installment_a",
        type="money",
        label="Total credits (Jan. 1–March 31)",
        description="Total credits for the period Jan. 1–March 31.",
    )
    if amount is None:
        return no_value(evidence=[form_ev, period_ev])
    return value(amount, evidence=[form_ev, period_ev])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_64",
    type="money",
    mode="user_entry",
)
def total_credits_period_b(context):
    form_ev = embedded("21b Total credits")
    period_ev = embedded("Jan. 1–May 31")
    instr_ev = instruction(
        "ma.source_documents.2025_form_m_2210.section_0006",
        "If you do not receive taxable income evenly throughout the year, you may\nwish to annualize your income to adjust your required installment amount.",
    )
    annualized = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_6",
        type="boolean",
    )
    if annualized is not True:
        return no_value(evidence=[form_ev, period_ev, instr_ev])
    amount = fact(
        context,
        "total_credits_period.installment_b",
        type="money",
        label="Total credits (Jan. 1–May 31)",
        description="Total credits for the period Jan. 1–May 31.",
    )
    if amount is None:
        return no_value(evidence=[form_ev, period_ev])
    return value(amount, evidence=[form_ev, period_ev])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_65",
    type="money",
    mode="user_entry",
)
def total_credits_period_c(context):
    form_ev = embedded("21c Total credits")
    period_ev = embedded("Jan. 1–August 31")
    instr_ev = instruction(
        "ma.source_documents.2025_form_m_2210.section_0006",
        "If you do not receive taxable income evenly throughout the year, you may\nwish to annualize your income to adjust your required installment amount.",
    )
    annualized = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_6",
        type="boolean",
    )
    if annualized is not True:
        return no_value(evidence=[form_ev, period_ev, instr_ev])
    amount = fact(
        context,
        "total_credits_period.installment_c",
        type="money",
        label="Total credits (Jan. 1–August 31)",
        description="Total credits for the period Jan. 1–August 31.",
    )
    if amount is None:
        return no_value(evidence=[form_ev, period_ev])
    return value(amount, evidence=[form_ev, period_ev])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_66",
    type="money",
    mode="user_entry",
)
def total_credits_period_d(context):
    form_ev = embedded("21d Total credits")
    period_ev = embedded("Jan. 1–December 31")
    instr_ev = instruction(
        "ma.source_documents.2025_form_m_2210.section_0006",
        "If you do not receive taxable income evenly throughout the year, you may\nwish to annualize your income to adjust your required installment amount.",
    )
    annualized = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_6",
        type="boolean",
    )
    if annualized is not True:
        return no_value(evidence=[form_ev, period_ev, instr_ev])
    amount = fact(
        context,
        "total_credits_period.installment_d",
        type="money",
        label="Total credits (Jan. 1–December 31)",
        description="Total credits for the period Jan. 1–December 31.",
    )
    if amount is None:
        return no_value(evidence=[form_ev, period_ev])
    return value(amount, evidence=[form_ev, period_ev])

@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_67",
    type="money",
    mode="calculated",
    provides="total_tax_after_credits_period_1",
)
def total_tax_after_credits_period_1(context):
    line_20 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_59",
        type="money",
    )
    line_21 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_63",
        type="money",
        blank="zero",
    )
    source_start = embedded("22 Total tax after credits. Subtract line 21")
    source_end = embedded("from line 20. . . . . . . . . . . . . . 22")
    col = embedded("Jan. 1–March 31")
    if line_20 is None:
        return no_value(evidence=[source_start, source_end, col])
    return value(max(dollars(0), line_20 - line_21), evidence=[source_start, source_end, col])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_68",
    type="money",
    mode="calculated",
    provides="total_tax_after_credits_period_2",
)
def total_tax_after_credits_period_2(context):
    line_20 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_60",
        type="money",
    )
    line_21 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_64",
        type="money",
        blank="zero",
    )
    source_start = embedded("22 Total tax after credits. Subtract line 21")
    source_end = embedded("from line 20. . . . . . . . . . . . . . 22")
    col = embedded("Jan. 1–May 31")
    if line_20 is None:
        return no_value(evidence=[source_start, source_end, col])
    return value(max(dollars(0), line_20 - line_21), evidence=[source_start, source_end, col])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_69",
    type="money",
    mode="calculated",
    provides="total_tax_after_credits_period_3",
)
def total_tax_after_credits_period_3(context):
    line_20 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_61",
        type="money",
    )
    line_21 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_65",
        type="money",
        blank="zero",
    )
    source_start = embedded("22 Total tax after credits. Subtract line 21")
    source_end = embedded("from line 20. . . . . . . . . . . . . . 22")
    col = embedded("Jan. 1–August 31")
    if line_20 is None:
        return no_value(evidence=[source_start, source_end, col])
    return value(max(dollars(0), line_20 - line_21), evidence=[source_start, source_end, col])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_70",
    type="money",
    mode="calculated",
    provides="total_tax_after_credits_period_4",
)
def total_tax_after_credits_period_4(context):
    line_20 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_62",
        type="money",
    )
    line_21 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_66",
        type="money",
        blank="zero",
    )
    source_start = embedded("22 Total tax after credits. Subtract line 21")
    source_end = embedded("from line 20. . . . . . . . . . . . . . 22")
    col = embedded("Jan. 1–December 31")
    if line_20 is None:
        return no_value(evidence=[source_start, source_end, col])
    return value(max(dollars(0), line_20 - line_21), evidence=[source_start, source_end, col])

@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_71",
    type="money",
    mode="calculated",
    provides="tax_after_credits_multiplied_by_applicable_percentage_period_1",
)
def tax_after_credits_multiplied_by_applicable_percentage_period_1(context):
    line_22 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_67",
        type="money",
    )
    source = embedded("24 Multiply line 22 by line 23. . . . . . . . 24")
    col = embedded("Jan. 1–March 31")
    c2 = embedded("2")
    line_2_quote = embedded("3 Multiply line 1 by line 2. . . . . . . . . . 3")
    c10 = embedded("10")
    line_10_quote = embedded("11 Multiply line 9 by line 10.")
    if line_22 is None:
        return no_value(evidence=[source, col, c2, line_2_quote, c10, line_10_quote])
    return value(
        round_dollars(line_22 * 2 / 10),
        evidence=[source, col, c2, line_2_quote, c10, line_10_quote],
    )


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_72",
    type="money",
    mode="calculated",
    provides="tax_after_credits_multiplied_by_applicable_percentage_period_2",
)
def tax_after_credits_multiplied_by_applicable_percentage_period_2(context):
    line_22 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_68",
        type="money",
    )
    source = embedded("24 Multiply line 22 by line 23. . . . . . . . 24")
    col = embedded("Jan. 1–May 31")
    c4 = embedded("4")
    c10 = embedded("10")
    line_10_quote = embedded("11 Multiply line 9 by line 10.")
    if line_22 is None:
        return no_value(evidence=[source, col, c4, c10, line_10_quote])
    return value(
        round_dollars(line_22 * 4 / 10),
        evidence=[source, col, c4, c10, line_10_quote],
    )


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_73",
    type="money",
    mode="calculated",
    provides="tax_after_credits_multiplied_by_applicable_percentage_period_3",
)
def tax_after_credits_multiplied_by_applicable_percentage_period_3(context):
    line_22 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_69",
        type="money",
    )
    source = embedded("24 Multiply line 22 by line 23. . . . . . . . 24")
    col = embedded("Jan. 1–August 31")
    c6 = embedded("6")
    line_6_quote = embedded("7 Multiply line 5 by line 6.")
    c10 = embedded("10")
    line_10_quote = embedded("11 Multiply line 9 by line 10.")
    if line_22 is None:
        return no_value(evidence=[source, col, c6, line_6_quote, c10, line_10_quote])
    return value(
        round_dollars(line_22 * 6 / 10),
        evidence=[source, col, c6, line_6_quote, c10, line_10_quote],
    )


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_74",
    type="money",
    mode="calculated",
    provides="tax_after_credits_multiplied_by_applicable_percentage_period_4",
)
def tax_after_credits_multiplied_by_applicable_percentage_period_4(context):
    line_22 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_70",
        type="money",
    )
    source = embedded("24 Multiply line 22 by line 23. . . . . . . . 24")
    col = embedded("Jan. 1–December 31")
    c8 = embedded("8")
    c10 = embedded("10")
    line_10_quote = embedded("11 Multiply line 9 by line 10.")
    if line_22 is None:
        return no_value(evidence=[source, col, c8, c10, line_10_quote])
    return value(
        round_dollars(line_22 * 8 / 10),
        evidence=[source, col, c8, c10, line_10_quote],
    )

@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_75",
    type="money",
    mode="calculated",
    provides="annualized_installments_from_preceding_periods_period_2",
)
def annualized_installments_from_preceding_periods_period_2(context):
    elected = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_6",
        type="boolean",
    )
    source_start = embedded("25 Enter the combined amounts of line 31")
    source_end = embedded(
        "from all preceding periods. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 25"
    )
    col = embedded("Jan. 1–May 31")
    if elected is not True:
        return no_value(evidence=[source_start, source_end, col])
    line_31a = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_97",
        type="money",
        blank="zero",
    )
    return value(line_31a, evidence=[source_start, source_end, col])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_76",
    type="money",
    mode="calculated",
    provides="annualized_installments_from_preceding_periods_period_3",
)
def annualized_installments_from_preceding_periods_period_3(context):
    elected = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_6",
        type="boolean",
    )
    source_start = embedded("25 Enter the combined amounts of line 31")
    source_end = embedded(
        "from all preceding periods. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 25"
    )
    col = embedded("Jan. 1–August 31")
    if elected is not True:
        return no_value(evidence=[source_start, source_end, col])
    line_31a = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_97",
        type="money",
        blank="zero",
    )
    line_31b = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_98",
        type="money",
        blank="zero",
    )
    return value(line_31a + line_31b, evidence=[source_start, source_end, col])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_77",
    type="money",
    mode="calculated",
    provides="annualized_installments_from_preceding_periods_period_4",
)
def annualized_installments_from_preceding_periods_period_4(context):
    elected = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_6",
        type="boolean",
    )
    source_start = embedded("25 Enter the combined amounts of line 31")
    source_end = embedded(
        "from all preceding periods. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 25"
    )
    col = embedded("Jan. 1–December 31")
    if elected is not True:
        return no_value(evidence=[source_start, source_end, col])
    line_31a = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_97",
        type="money",
        blank="zero",
    )
    line_31b = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_98",
        type="money",
        blank="zero",
    )
    line_31c = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_99",
        type="money",
        blank="zero",
    )
    return value(
        line_31a + line_31b + line_31c,
        evidence=[source_start, source_end, col],
    )

@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_78",
    type="money",
    mode="calculated",
    provides="annualized_tax_less_prior_installments_period_1",
)
def annualized_tax_less_prior_installments_period_1(context):
    line_24 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_71",
        type="money",
    )
    source = embedded("26 Subtract line 25 from line 24.")
    zero_source = embedded("If less than 0, enter 0 . . . . . . . . . . . . . . . . . . 26")
    col = embedded("Jan. 1–March 31")
    if line_24 is None:
        return no_value(evidence=[source, zero_source, col])
    return value(max(dollars(0), line_24), evidence=[source, zero_source, col])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_79",
    type="money",
    mode="calculated",
    provides="annualized_tax_less_prior_installments_period_2",
)
def annualized_tax_less_prior_installments_period_2(context):
    line_24 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_72",
        type="money",
    )
    line_25 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_75",
        type="money",
        blank="zero",
    )
    source = embedded("26 Subtract line 25 from line 24.")
    zero_source = embedded("If less than 0, enter 0 . . . . . . . . . . . . . . . . . . 26")
    col = embedded("Jan. 1–May 31")
    if line_24 is None:
        return no_value(evidence=[source, zero_source, col])
    return value(max(dollars(0), line_24 - line_25), evidence=[source, zero_source, col])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_80",
    type="money",
    mode="calculated",
    provides="annualized_tax_less_prior_installments_period_3",
)
def annualized_tax_less_prior_installments_period_3(context):
    line_24 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_73",
        type="money",
    )
    line_25 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_76",
        type="money",
        blank="zero",
    )
    source = embedded("26 Subtract line 25 from line 24.")
    zero_source = embedded("If less than 0, enter 0 . . . . . . . . . . . . . . . . . . 26")
    col = embedded("Jan. 1–August 31")
    if line_24 is None:
        return no_value(evidence=[source, zero_source, col])
    return value(max(dollars(0), line_24 - line_25), evidence=[source, zero_source, col])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_81",
    type="money",
    mode="calculated",
    provides="annualized_tax_less_prior_installments_period_4",
)
def annualized_tax_less_prior_installments_period_4(context):
    line_24 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_74",
        type="money",
    )
    line_25 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_77",
        type="money",
        blank="zero",
    )
    source = embedded("26 Subtract line 25 from line 24.")
    zero_source = embedded("If less than 0, enter 0 . . . . . . . . . . . . . . . . . . 26")
    col = embedded("Jan. 1–December 31")
    if line_24 is None:
        return no_value(evidence=[source, zero_source, col])
    return value(max(dollars(0), line_24 - line_25), evidence=[source, zero_source, col])

@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_82",
    type="money",
    mode="calculated",
    provides="one_fourth_of_line_6",
)
def one_fourth_of_line_6_period_1(context):
    source = embedded("27 Divide line 6 of Form M-2210 by 4")
    source_2 = embedded("and enter result in each column. . . . . . 27")
    col = embedded("Jan. 1–March 31")
    instr_ev = instruction(
        "ma.source_documents.2025_form_m_2210.section_0006",
        "If you do not receive taxable income evenly throughout the year, you may\nwish to annualize your income to adjust your required installment amount.",
    )
    annualized = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_6",
        type="boolean",
    )
    if annualized is not True:
        return no_value(evidence=[source, source_2, col, instr_ev])
    line_6 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_1.field_12",
        type="money",
    )
    if line_6 is None:
        return no_value(evidence=[source, source_2, col])
    return value(round_cents(line_6 / 4), evidence=[source, source_2, col])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_83",
    type="money",
    mode="copied",
)
def one_fourth_of_line_6_period_2(context):
    source = embedded("27 Divide line 6 of Form M-2210 by 4")
    source_2 = embedded("and enter result in each column. . . . . . 27")
    col = embedded("Jan. 1–May 31")
    col_1 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_82",
        type="money",
    )
    if col_1 is None:
        return no_value(evidence=[source, source_2, col])
    return value(col_1, evidence=[source, source_2, col])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_84",
    type="money",
    mode="copied",
)
def one_fourth_of_line_6_period_3(context):
    source = embedded("27 Divide line 6 of Form M-2210 by 4")
    source_2 = embedded("and enter result in each column. . . . . . 27")
    col = embedded("Jan. 1–August 31")
    col_1 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_82",
        type="money",
    )
    if col_1 is None:
        return no_value(evidence=[source, source_2, col])
    return value(col_1, evidence=[source, source_2, col])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_85",
    type="money",
    mode="copied",
)
def one_fourth_of_line_6_period_4(context):
    source = embedded("27 Divide line 6 of Form M-2210 by 4")
    source_2 = embedded("and enter result in each column. . . . . . 27")
    col = embedded("Jan. 1–December 31")
    col_1 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_82",
        type="money",
    )
    if col_1 is None:
        return no_value(evidence=[source, source_2, col])
    return value(col_1, evidence=[source, source_2, col])

@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_86",
    type="money",
    mode="calculated",
    provides="excess_installment_from_preceding_period_2",
)
def excess_installment_from_preceding_period_2(context):
    line_30a = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_93",
        type="money",
    )
    source_start = embedded("28 Enter the amount from line 30 of this worksheet")
    source_end = embedded(
        "for the preceding column . . . . . . . . . . . . . . . . . . 28"
    )
    col = embedded("Jan. 1–May 31")
    if line_30a is None:
        return no_value(evidence=[source_start, source_end, col])
    return value(line_30a, evidence=[source_start, source_end, col])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_87",
    type="money",
    mode="calculated",
    provides="excess_installment_from_preceding_period_3",
)
def excess_installment_from_preceding_period_3(context):
    line_30b = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_94",
        type="money",
    )
    source_start = embedded("28 Enter the amount from line 30 of this worksheet")
    source_end = embedded(
        "for the preceding column . . . . . . . . . . . . . . . . . . 28"
    )
    col = embedded("Jan. 1–August 31")
    if line_30b is None:
        return no_value(evidence=[source_start, source_end, col])
    return value(line_30b, evidence=[source_start, source_end, col])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_88",
    type="money",
    mode="calculated",
    provides="excess_installment_from_preceding_period_4",
)
def excess_installment_from_preceding_period_4(context):
    line_30c = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_95",
        type="money",
    )
    source_start = embedded("28 Enter the amount from line 30 of this worksheet")
    source_end = embedded(
        "for the preceding column . . . . . . . . . . . . . . . . . . 28"
    )
    col = embedded("Jan. 1–December 31")
    if line_30c is None:
        return no_value(evidence=[source_start, source_end, col])
    return value(line_30c, evidence=[source_start, source_end, col])

@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_89",
    type="money",
    mode="calculated",
    provides="regular_installment_plus_preceding_excess_period_1",
)
def regular_installment_plus_preceding_excess_period_1(context):
    line_27 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_82",
        type="money",
    )
    source = embedded("29 Add lines 27 and 28. . . . . . . . . . 29")
    col = embedded("Jan. 1–March 31")
    if line_27 is None:
        return no_value(evidence=[source, col])
    return value(line_27, evidence=[source, col])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_90",
    type="money",
    mode="calculated",
    provides="regular_installment_plus_preceding_excess_period_2",
)
def regular_installment_plus_preceding_excess_period_2(context):
    line_27 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_83",
        type="money",
    )
    line_28 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_86",
        type="money",
        blank="zero",
    )
    source = embedded("29 Add lines 27 and 28. . . . . . . . . . 29")
    col = embedded("Jan. 1–May 31")
    if line_27 is None:
        return no_value(evidence=[source, col])
    return value(line_27 + line_28, evidence=[source, col])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_91",
    type="money",
    mode="calculated",
    provides="regular_installment_plus_preceding_excess_period_3",
)
def regular_installment_plus_preceding_excess_period_3(context):
    line_27 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_84",
        type="money",
    )
    line_28 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_87",
        type="money",
        blank="zero",
    )
    source = embedded("29 Add lines 27 and 28. . . . . . . . . . 29")
    col = embedded("Jan. 1–August 31")
    if line_27 is None:
        return no_value(evidence=[source, col])
    return value(line_27 + line_28, evidence=[source, col])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_92",
    type="money",
    mode="calculated",
    provides="regular_installment_plus_preceding_excess_period_4",
)
def regular_installment_plus_preceding_excess_period_4(context):
    line_27 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_85",
        type="money",
    )
    line_28 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_88",
        type="money",
        blank="zero",
    )
    source = embedded("29 Add lines 27 and 28. . . . . . . . . . 29")
    col = embedded("Jan. 1–December 31")
    if line_27 is None:
        return no_value(evidence=[source, col])
    return value(line_27 + line_28, evidence=[source, col])

@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_93",
    type="money",
    mode="calculated",
    provides="excess_installment_over_annualized_amount_period_1",
)
def excess_installment_over_annualized_amount_period_1(context):
    line_26 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_78",
        type="money",
    )
    line_29 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_89",
        type="money",
    )
    source = embedded("30 If line 29 is more than line 26, subtract")
    calc = embedded("line 26 from line 29. Otherwise enter 0. . . 30")
    col = embedded("Jan. 1–March 31")
    if line_26 is None or line_29 is None:
        return no_value(evidence=[source, calc, col])
    if line_29 > line_26:
        return value(line_29 - line_26, evidence=[source, calc, col])
    return value(dollars(0), evidence=[source, calc, col])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_94",
    type="money",
    mode="calculated",
    provides="excess_installment_over_annualized_amount_period_2",
)
def excess_installment_over_annualized_amount_period_2(context):
    line_26 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_79",
        type="money",
    )
    line_29 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_90",
        type="money",
    )
    source = embedded("30 If line 29 is more than line 26, subtract")
    calc = embedded("line 26 from line 29. Otherwise enter 0. . . 30")
    col = embedded("Jan. 1–May 31")
    if line_26 is None or line_29 is None:
        return no_value(evidence=[source, calc, col])
    if line_29 > line_26:
        return value(line_29 - line_26, evidence=[source, calc, col])
    return value(dollars(0), evidence=[source, calc, col])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_95",
    type="money",
    mode="calculated",
    provides="excess_installment_over_annualized_amount_period_3",
)
def excess_installment_over_annualized_amount_period_3(context):
    line_26 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_80",
        type="money",
    )
    line_29 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_91",
        type="money",
    )
    source = embedded("30 If line 29 is more than line 26, subtract")
    calc = embedded("line 26 from line 29. Otherwise enter 0. . . 30")
    col = embedded("Jan. 1–August 31")
    if line_26 is None or line_29 is None:
        return no_value(evidence=[source, calc, col])
    if line_29 > line_26:
        return value(line_29 - line_26, evidence=[source, calc, col])
    return value(dollars(0), evidence=[source, calc, col])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_96",
    type="money",
    mode="calculated",
    provides="excess_installment_over_annualized_amount_period_4",
)
def excess_installment_over_annualized_amount_period_4(context):
    line_26 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_81",
        type="money",
    )
    line_29 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_92",
        type="money",
    )
    source = embedded("30 If line 29 is more than line 26, subtract")
    calc = embedded("line 26 from line 29. Otherwise enter 0. . . 30")
    col = embedded("Jan. 1–December 31")
    if line_26 is None or line_29 is None:
        return no_value(evidence=[source, calc, col])
    if line_29 > line_26:
        return value(line_29 - line_26, evidence=[source, calc, col])
    return value(dollars(0), evidence=[source, calc, col])

@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_97",
    type="money",
    mode="calculated",
    provides="annualized_installment_amount_period_1",
)
def annualized_installment_amount_period_1(context):
    line_26 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_78",
        type="money",
    )
    line_29 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_89",
        type="money",
    )
    source = embedded("31 Enter the smaller of line 26 or line 29")
    source_end = embedded("here and on Form M-2210, line 8. . . . 31")
    col = embedded("Jan. 1–March 31")
    if line_26 is None or line_29 is None:
        return no_value(evidence=[source, source_end, col])
    return value(min(line_26, line_29), evidence=[source, source_end, col])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_98",
    type="money",
    mode="calculated",
    provides="annualized_installment_amount_period_2",
)
def annualized_installment_amount_period_2(context):
    line_26 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_79",
        type="money",
    )
    line_29 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_90",
        type="money",
    )
    source = embedded("31 Enter the smaller of line 26 or line 29")
    source_end = embedded("here and on Form M-2210, line 8. . . . 31")
    col = embedded("Jan. 1–May 31")
    if line_26 is None or line_29 is None:
        return no_value(evidence=[source, source_end, col])
    return value(min(line_26, line_29), evidence=[source, source_end, col])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_99",
    type="money",
    mode="calculated",
    provides="annualized_installment_amount_period_3",
)
def annualized_installment_amount_period_3(context):
    line_26 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_80",
        type="money",
    )
    line_29 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_91",
        type="money",
    )
    source = embedded("31 Enter the smaller of line 26 or line 29")
    source_end = embedded("here and on Form M-2210, line 8. . . . 31")
    col = embedded("Jan. 1–August 31")
    if line_26 is None or line_29 is None:
        return no_value(evidence=[source, source_end, col])
    return value(min(line_26, line_29), evidence=[source, source_end, col])


@field_rule(
    target="ma.source_documents.2025_form_m_2210.page_3.field_100",
    type="money",
    mode="calculated",
    provides="annualized_installment_amount_period_4",
)
def annualized_installment_amount_period_4(context):
    line_26 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_81",
        type="money",
    )
    line_29 = field(
        context,
        "ma.source_documents.2025_form_m_2210.page_3.field_92",
        type="money",
    )
    source = embedded("31 Enter the smaller of line 26 or line 29")
    source_end = embedded("here and on Form M-2210, line 8. . . . 31")
    col = embedded("Jan. 1–December 31")
    if line_26 is None or line_29 is None:
        return no_value(evidence=[source, source_end, col])
    return value(min(line_26, line_29), evidence=[source, source_end, col])
