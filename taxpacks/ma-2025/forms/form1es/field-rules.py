@field_rule(target='ma.source_documents.2025_form_1_es.page_4.field_1', type='text', mode='user_entry')
def voucher_1_taxpayer_ssn(context):
    ssn = fact(context, 'taxpayer_ssn', type='text', label='Social Security number', description="Taxpayer's Social Security number to print on the estimated tax payment vouchers.")
    evidence = [embedded('Social Security number'), instruction('ma.source_documents.2025_form_1_es.section_0002', 'If you are mailing a paper check, enter your name, address, Zip code and Social Security number on the payment voucher.')]
    if ssn is None:
        return no_value(evidence=[embedded('Social Security number'), instruction('ma.source_documents.2025_form_1_es.section_0002', 'If you are mailing a paper check, enter your name, address, Zip code and Social Security number on the payment voucher.')])
    return value(ssn, evidence=[embedded('Social Security number'), instruction('ma.source_documents.2025_form_1_es.section_0002', 'If you are mailing a paper check, enter your name, address, Zip code and Social Security number on the payment voucher.')])

@field_rule(target='ma.source_documents.2025_form_1_es.page_4.field_2', type='date', mode='calculated', provides='due_date.voucher_1')
def voucher_1_due_date(context):
    voucher_label = embedded('Due date')
    due_date_instr = instruction('ma.source_documents.2025_form_1_es.section_0002', 'Enter the correct due dates.')
    payment_only_instr = instruction('ma.source_documents.2025_form_1_es.section_0001', 'Send a payment voucher to the Department only when you are making a payment.')
    installment_amount = field(context, 'ma.source_documents.2025_form_1_es.page_4.field_11', type='money')
    if installment_amount is None or installment_amount <= dollars(0):
        return no_value(evidence=[voucher_label, due_date_instr, payment_only_instr])
    fiscal_year_instr = instruction('ma.source_documents.2025_form_1_es.section_0001', 'Your due dates will be the 15th day of the fourth, sixth and ninth months of your fiscal year and the 15th day of your next fiscal year.')
    is_fiscal_year = fact(context, 'estimated_tax.is_fiscal_year', type='boolean', label='Fiscal-year taxpayer', description='Indicate whether your tax year is on a fiscal-year basis rather than a calendar-year basis.')
    if is_fiscal_year:
        fy_start_month = choice(
            context,
            "estimated_tax.fiscal_year_start_month",
            label="First month of your 2025 fiscal year",
            description="Month in 2025 in which your fiscal year begins (used to compute the 15th day of the 4th, 6th, and 9th months and 1st month of next fiscal year).",
            options={
                "february": "February 2025",
                "march": "March 2025",
                "april": "April 2025",
                "may": "May 2025",
                "june": "June 2025",
                "july": "July 2025",
                "august": "August 2025",
                "september": "September 2025",
                "october": "October 2025",
                "november": "November 2025",
                "december": "December 2025",
            },
        )
        first_inst = choice(
            context,
            "estimated_tax.first_voucher_due_date",
            label="First voucher due date",
            description="Select which installment is your first 2025 estimated tax payment voucher.",
            options={
                "april_15_2025": "April 15, 2025",
                "june_15_2025": "June 15, 2025",
                "september_15_2025": "September 15, 2025",
                "january_15_2026": "January 15, 2026",
            },
        )
        if first_inst == "april_15_2025":
            if fy_start_month == "february":
                return value(date("2025-05-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "march":
                return value(date("2025-06-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "april":
                return value(date("2025-07-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "may":
                return value(date("2025-08-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "june":
                return value(date("2025-09-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "july":
                return value(date("2025-10-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "august":
                return value(date("2025-11-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "september":
                return value(date("2025-12-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "october":
                return value(date("2026-01-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "november":
                return value(date("2026-02-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "december":
                return value(date("2026-03-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            return no_value(evidence=[voucher_label, due_date_instr, fiscal_year_instr])
        if first_inst == "june_15_2025":
            if fy_start_month == "february":
                return value(date("2025-07-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "march":
                return value(date("2025-08-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "april":
                return value(date("2025-09-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "may":
                return value(date("2025-10-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "june":
                return value(date("2025-11-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "july":
                return value(date("2025-12-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "august":
                return value(date("2026-01-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "september":
                return value(date("2026-02-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "october":
                return value(date("2026-03-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "november":
                return value(date("2026-04-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "december":
                return value(date("2026-05-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            return no_value(evidence=[voucher_label, due_date_instr, fiscal_year_instr])
        if first_inst == "september_15_2025":
            if fy_start_month == "february":
                return value(date("2025-10-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "march":
                return value(date("2025-11-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "april":
                return value(date("2025-12-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "may":
                return value(date("2026-01-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "june":
                return value(date("2026-02-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "july":
                return value(date("2026-03-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "august":
                return value(date("2026-04-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "september":
                return value(date("2026-05-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "october":
                return value(date("2026-06-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "november":
                return value(date("2026-07-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "december":
                return value(date("2026-08-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            return no_value(evidence=[voucher_label, due_date_instr, fiscal_year_instr])
        if first_inst == "january_15_2026":
            if fy_start_month == "february":
                return value(date("2026-02-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "march":
                return value(date("2026-03-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "april":
                return value(date("2026-04-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "may":
                return value(date("2026-05-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "june":
                return value(date("2026-06-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "july":
                return value(date("2026-07-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "august":
                return value(date("2026-08-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "september":
                return value(date("2026-09-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "october":
                return value(date("2026-10-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "november":
                return value(date("2026-11-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "december":
                return value(date("2026-12-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            return no_value(evidence=[voucher_label, due_date_instr, fiscal_year_instr])
        return no_value(evidence=[voucher_label, due_date_instr, fiscal_year_instr])
    schedule_instr = instruction('ma.source_documents.2025_form_1_es.section_0001', 'Generally, your estimated tax must be paid in full on or before April 15, 2025, or in equal installments on or before April 15, 2025; June 15, 2025; September 15, 2025; and January 15, 2026.')
    worksheet_note_instr = instruction('ma.source_documents.2025_form_1_es.section_0005', 'Note: If first voucher is due on April 15, 2025, June 15, 2025, September 15, 2025, or January 15, 2026')
    first_voucher_due_date = choice(context, 'estimated_tax.first_voucher_due_date', label='First voucher due date', description='Select the due date of your first 2025 estimated tax payment voucher.', options={'april_15_2025': 'April 15, 2025', 'june_15_2025': 'June 15, 2025', 'september_15_2025': 'September 15, 2025', 'january_15_2026': 'January 15, 2026'})
    calendar_evidence = [voucher_label, due_date_instr, schedule_instr, worksheet_note_instr]
    if first_voucher_due_date == 'april_15_2025':
        return value(date('2025-04-15'), evidence=[voucher_label, due_date_instr, schedule_instr, worksheet_note_instr])
    if first_voucher_due_date == 'june_15_2025':
        return value(date('2025-06-15'), evidence=[voucher_label, due_date_instr, schedule_instr, worksheet_note_instr])
    if first_voucher_due_date == 'september_15_2025':
        return value(date('2025-09-15'), evidence=[voucher_label, due_date_instr, schedule_instr, worksheet_note_instr])
    if first_voucher_due_date == 'january_15_2026':
        return value(date('2026-01-15'), evidence=[voucher_label, due_date_instr, schedule_instr, worksheet_note_instr])
    return no_value(evidence=[voucher_label, due_date_instr, schedule_instr, worksheet_note_instr])

@field_rule(target='ma.source_documents.2025_form_1_es.page_4.field_3', type='text', mode='user_entry')
def voucher_1_taxpayer_last_name(context):
    last_name = fact(context, 'taxpayer_last_name', type='text', label='Last name', description="Taxpayer's last name to print on the estimated tax payment vouchers.")
    evidence = [embedded('Last name (print)'), instruction('ma.source_documents.2025_form_1_es.section_0002', 'If you are mailing a paper check, enter your name, address, Zip code and Social Security number on the payment voucher.')]
    if last_name is None:
        return no_value(evidence=[embedded('Last name (print)'), instruction('ma.source_documents.2025_form_1_es.section_0002', 'If you are mailing a paper check, enter your name, address, Zip code and Social Security number on the payment voucher.')])
    return value(last_name, evidence=[embedded('Last name (print)'), instruction('ma.source_documents.2025_form_1_es.section_0002', 'If you are mailing a paper check, enter your name, address, Zip code and Social Security number on the payment voucher.')])

@field_rule(target='ma.source_documents.2025_form_1_es.page_4.field_4', type='text', mode='user_entry')
def voucher_1_taxpayer_first_name_initial(context):
    first_name_initial = fact(context, 'taxpayer_first_name', type='text', label="First name and initial (and spouse's, if joint return)", description="Taxpayer's first name and middle initial (and spouse's, if making joint estimated tax payments).")
    evidence = [embedded('First name and initial (and spouse’s, if joint return)'), instruction('ma.source_documents.2025_form_1_es.section_0002', 'If you are mailing a paper check, enter your name, address, Zip code and Social Security number on the payment voucher.')]
    if first_name_initial is None:
        return no_value(evidence=[embedded('First name and initial (and spouse’s, if joint return)'), instruction('ma.source_documents.2025_form_1_es.section_0002', 'If you are mailing a paper check, enter your name, address, Zip code and Social Security number on the payment voucher.')])
    return value(first_name_initial, evidence=[embedded('First name and initial (and spouse’s, if joint return)'), instruction('ma.source_documents.2025_form_1_es.section_0002', 'If you are mailing a paper check, enter your name, address, Zip code and Social Security number on the payment voucher.')])

@field_rule(target='ma.source_documents.2025_form_1_es.page_4.field_5', type='text', mode='user_entry')
def voucher_1_street_address(context):
    street = fact(context, 'street_address', type='text', label='Street address', description="Taxpayer's street address to print on the estimated tax payment vouchers.")
    evidence = [embedded('Street address'), instruction('ma.source_documents.2025_form_1_es.section_0002', 'If you are mailing a paper check, enter your name, address, Zip code and Social Security number on the payment voucher.')]
    if street is None:
        return no_value(evidence=[embedded('Street address'), instruction('ma.source_documents.2025_form_1_es.section_0002', 'If you are mailing a paper check, enter your name, address, Zip code and Social Security number on the payment voucher.')])
    return value(street, evidence=[embedded('Street address'), instruction('ma.source_documents.2025_form_1_es.section_0002', 'If you are mailing a paper check, enter your name, address, Zip code and Social Security number on the payment voucher.')])

@field_rule(
    target="ma.source_documents.2025_form_1_es.page_4.field_6",
    type="text",
    mode="user_entry",
)
def voucher_1_city(context):
    city = fact(
        context,
        "city",
        type="text",
        label="City or town",
        description="Taxpayer's city or town for the Form 1-ES payment voucher.",
    )
    return value(
        city,
        evidence=[
            embedded("City/Town"),
            instruction(
                "ma.source_documents.2025_form_1_es.section_0002",
                "If you are mailing a paper check, enter your name, address, Zip code\nand Social Security number on the payment voucher.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_form_1_es.page_4.field_7",
    type="text",
    mode="user_entry",
)
def voucher_1_state(context):
    state = fact(
        context,
        "state",
        type="text",
        label="State",
        description="Taxpayer's state abbreviation for the Form 1-ES payment voucher.",
    )
    return value(
        state,
        evidence=[
            embedded("State"),
            instruction(
                "ma.source_documents.2025_form_1_es.section_0002",
                "If you are mailing a paper check, enter your name, address, Zip code\nand Social Security number on the payment voucher.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_form_1_es.page_4.field_8",
    type="text",
    mode="user_entry",
)
def voucher_1_zip_code(context):
    zip_code = fact(
        context,
        "zip_code",
        type="text",
        label="ZIP code",
        description="Taxpayer's ZIP code for the Form 1-ES payment voucher.",
    )
    return value(
        zip_code,
        evidence=[
            embedded("Zip"),
            instruction(
                "ma.source_documents.2025_form_1_es.section_0002",
                "If you are mailing a paper check, enter your name, address, Zip code\nand Social Security number on the payment voucher.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_form_1_es.page_4.field_9",
    type="text",
    mode="user_entry",
)
def voucher_1_taxpayer_email(context):
    email = fact(
        context,
        "taxpayer_email",
        type="text",
        label="E-mail address",
        description="Taxpayer's e-mail address for the Form 1-ES payment voucher.",
    )
    return value(
        email,
        evidence=[
            embedded("E-mail address"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_form_1_es.page_4.field_10",
    type="text",
    mode="user_entry",
)
def voucher_1_taxpayer_phone_number(context):
    phone = fact(
        context,
        "taxpayer_phone_number",
        type="text",
        label="Phone number",
        description="Taxpayer's phone number for the Form 1-ES payment voucher.",
    )
    return value(
        phone,
        evidence=[
            embedded("Phone number"),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_form_1_es.page_4.field_11",
    type="money",
    mode="calculated",
    provides="installment_amount_due_voucher_1",
)
def voucher_1_installment_amount_due(context):
    voucher_line_1 = embedded("1. Amount due with this installment (from line 12 of worksheet)")
    specific_instr = instruction(
        "ma.source_documents.2025_form_1_es.section_0002",
        "Enter in line 1 of the voucher the amount due from line 12",
    )
    payment_only_instr = instruction(
        "ma.source_documents.2025_form_1_es.section_0001",
        "Send a payment voucher to the Department only when you are making a payment.",
    )
    surtax_threshold_instr = instruction(
        "ma.source_documents.2025_form_1_es.section_0001",
        "The surtax threshold for tax year 2025 is $1,083,150.",
    )
    surtax_rate_instr = instruction(
        "ma.source_documents.2025_form_1_es.section_0001",
        "additional 4% tax",
    )
    ws_note_instr = instruction(
        "ma.source_documents.2025_form_1_es.section_0005",
        "Note: If first voucher is due on April 15, 2025, June 15, 2025, September 15, 2025, or January 15, 2026, enter 25%, 33%, 50% or 100%, respectively,\nof line 11 (less any overpayment that you are applying to this installment) on line 12 of the worksheet and on line 1 of your payment voucher.",
    )
    ws_line_1_instr = instruction(
        "ma.source_documents.2025_form_1_es.section_0005",
        "x .05\n\n1 Taxable 5% income* (after deductions and exemptions)",
    )
    ws_line_2a_instr = instruction(
        "ma.source_documents.2025_form_1_es.section_0005",
        "2a Taxable 8.5% income (after exemptions, if any).",
    )
    ws_line_2b_instr = instruction(
        "ma.source_documents.2025_form_1_es.section_0005",
        "2b Taxable 12% long term gains on collectibles or pre-1996\ninstallment sales.",
    )
    ws_line_3_instr = instruction(
        "ma.source_documents.2025_form_1_es.section_0005",
        "3 Taxable income over Surtax threshold. Add column A of lines 1 through\n2c and subtract the Surtax threshold.",
    )
    ws_line_4_instr = instruction(
        "ma.source_documents.2025_form_1_es.section_0005",
        "4 Total tax. Add column B of lines 1 through 3",
    )
    ws_line_7_instr = instruction(
        "ma.source_documents.2025_form_1_es.section_0005",
        "7 Total credits. Add lines 5 and 6",
    )
    ws_line_8_instr = instruction(
        "ma.source_documents.2025_form_1_es.section_0005",
        "8 Your estimate of 2025 income tax. Subtract line 7 from line 4",
    )
    ws_line_11_instr = instruction(
        "ma.source_documents.2025_form_1_es.section_0005",
        "11 Estimated tax for 2025. Subtract the total of lines 9 and 10 from line 8. If less than $400 you are not required to",
    )
    ws_line_12_instr = instruction(
        "ma.source_documents.2025_form_1_es.section_0005",
        "12 Amount of payment. See note above. Using the amount from line 11, make appropriate calculation and enter\nresult here and on line 1 of your payment voucher.",
    )

    taxable_5_pct = fact(
        context,
        "estimated_tax.taxable_5_percent_income",
        type="money",
        label="Estimated taxable 5% income",
        description="Estimated 2025 taxable 5% income after deductions and exemptions (Estimated Tax Worksheet, line 1, col. A).",
    )
    taxable_8_5_pct = fact(
        context,
        "estimated_tax.taxable_8_5_percent_income",
        type="money",
        label="Estimated taxable 8.5% income",
        description="Estimated 2025 taxable 8.5% income after exemptions, including short-term capital gains excluding collectibles or pre-1996 installment sales (Estimated Tax Worksheet, line 2a, col. A).",
    )
    taxable_12_pct = fact(
        context,
        "estimated_tax.taxable_12_percent_income",
        type="money",
        label="Estimated taxable 12% long-term gains",
        description="Estimated 2025 taxable 12% long-term capital gains on collectibles or pre-1996 installment sales (Estimated Tax Worksheet, line 2b, col. A).",
    )
    taxable_ltcg = fact(
        context,
        "estimated_tax.taxable_long_term_capital_gains",
        type="money",
        label="Estimated taxable long-term capital gains",
        description="Estimated 2025 taxable long-term capital gains after deductions and exemptions, excluding collectibles or pre-1996 installment sales (Estimated Tax Worksheet, line 2c, col. A).",
    )
    limited_income_credit = fact(
        context,
        "estimated_tax.limited_income_credit",
        type="money",
        label="Estimated Limited Income Credit",
        description="Estimated 2025 Limited Income Credit, if any (Estimated Tax Worksheet, line 5).",
    )
    other_credits = fact(
        context,
        "estimated_tax.other_credits",
        type="money",
        label="Estimated other credits",
        description="Estimated 2025 other tax credits (Estimated Tax Worksheet, line 6).",
    )
    expected_withholding = fact(
        context,
        "estimated_tax.expected_withholding",
        type="money",
        label="Expected 2025 Massachusetts tax withholding",
        description="Amount of 2025 Massachusetts income tax expected to be withheld during 2025, including pass-through entity withholding (Estimated Tax Worksheet, line 9).",
    )
    prior_overpayment = fact(
        context,
        "estimated_tax.prior_year_overpayment_applied",
        type="money",
        label="2024 overpayment applied to 2025 estimated tax",
        description="2024 Massachusetts income tax overpayment applied to 2025 estimated tax (Estimated Tax Worksheet, line 10).",
    )

    line_1_a = taxable_5_pct if taxable_5_pct is not None else dollars(0)
    line_2a_a = taxable_8_5_pct if taxable_8_5_pct is not None else dollars(0)
    line_2b_a = taxable_12_pct if taxable_12_pct is not None else dollars(0)
    line_2c_a = taxable_ltcg if taxable_ltcg is not None else dollars(0)

    line_1_b = line_1_a * 0.05
    line_2a_b = line_2a_a * 0.085
    line_2b_b = line_2b_a * 0.12
    line_2c_b = line_2c_a * 0.05
    line_3_a = max(
        dollars(0),
        (line_1_a + line_2a_a + line_2b_a + line_2c_a) - dollars(1083150),
    )
    line_3_b = line_3_a * 0.04
    line_4_total_tax = line_1_b + line_2a_b + line_2b_b + line_2c_b + line_3_b

    line_5 = limited_income_credit if limited_income_credit is not None else dollars(0)
    line_6 = other_credits if other_credits is not None else dollars(0)
    line_7_total_credits = line_5 + line_6
    line_8_estimated_income_tax = line_4_total_tax - line_7_total_credits

    line_9 = expected_withholding if expected_withholding is not None else dollars(0)
    line_10 = prior_overpayment if prior_overpayment is not None else dollars(0)
    line_11_estimated_tax = line_8_estimated_income_tax - (line_9 + line_10)

    if line_11_estimated_tax <= dollars(0):
        return no_value(
            evidence=[
                voucher_line_1,
                specific_instr,
                payment_only_instr,
                surtax_threshold_instr,
                surtax_rate_instr,
                ws_line_1_instr,
                ws_line_2a_instr,
                ws_line_2b_instr,
                ws_line_3_instr,
                ws_line_4_instr,
                ws_line_7_instr,
                ws_line_8_instr,
                ws_line_11_instr,
            ]
        )

    if line_11_estimated_tax < dollars(400):
        make_voluntary_payments = fact(
            context,
            "estimated_tax.make_voluntary_payments",
            type="boolean",
            label="Make voluntary estimated tax payments",
            description="Indicate whether you choose to make voluntary 2025 estimated tax payments even though your estimated tax is less than $400.",
        )
        if not make_voluntary_payments:
            return no_value(
                evidence=[
                    voucher_line_1,
                    specific_instr,
                    payment_only_instr,
                    surtax_threshold_instr,
                    surtax_rate_instr,
                    ws_line_1_instr,
                    ws_line_2a_instr,
                    ws_line_2b_instr,
                    ws_line_3_instr,
                    ws_line_4_instr,
                    ws_line_7_instr,
                    ws_line_8_instr,
                    ws_line_11_instr,
                ]
            )

    first_voucher_due_date = choice(
        context,
        "estimated_tax.first_voucher_due_date",
        label="First voucher due date",
        description="Select the due date of your first 2025 estimated tax payment voucher.",
        options={
            "april_15_2025": "April 15, 2025",
            "june_15_2025": "June 15, 2025",
            "september_15_2025": "September 15, 2025",
            "january_15_2026": "January 15, 2026",
        },
    )

    if first_voucher_due_date == "april_15_2025":
        line_12_payment = line_11_estimated_tax * 0.25
    elif first_voucher_due_date == "june_15_2025":
        line_12_payment = line_11_estimated_tax * 0.33
    elif first_voucher_due_date == "september_15_2025":
        line_12_payment = line_11_estimated_tax * 0.50
    elif first_voucher_due_date == "january_15_2026":
        line_12_payment = line_11_estimated_tax
    else:
        return no_value(
            evidence=[
                voucher_line_1,
                specific_instr,
                ws_note_instr,
                ws_line_11_instr,
                ws_line_12_instr,
            ]
        )

    return value(
        line_12_payment,
        evidence=[
            voucher_line_1,
            specific_instr,
            surtax_threshold_instr,
            surtax_rate_instr,
            ws_note_instr,
            ws_line_1_instr,
            ws_line_2a_instr,
            ws_line_2b_instr,
            ws_line_3_instr,
            ws_line_4_instr,
            ws_line_7_instr,
            ws_line_8_instr,
            ws_line_11_instr,
            ws_line_12_instr,
        ],
    )


@field_rule(
    target="ma.source_documents.2025_form_1_es.page_4.field_12",
    type="choice",
    mode="choice",
)
def voucher_1_form_planned_to_file_form_1(context):
    form_choice = choice(
        context,
        "form_planned_to_file",
        label="Form you plan to file",
        description="Select whether you plan to file Massachusetts Form 1 (Full-Year Resident) or Form 1-NR/PY (Nonresident/Part-Year Resident).",
        options={
            "form_1": "Form 1, Full-Year Resident",
            "form_1_nr_py": "Form 1-NR/PY, Nonresident/Part-Year Resident",
        },
    )
    form_label = embedded("Form 1, Full-Year Resident")
    if form_choice == "form_1":
        return value("form_1", evidence=[form_label])
    return no_value(evidence=[form_label])


@field_rule(
    target="ma.source_documents.2025_form_1_es.page_4.field_13",
    type="choice",
    mode="choice",
)
def voucher_1_form_planned_to_file_form_1_nr_py(context):
    form_choice = choice(
        context,
        "form_planned_to_file",
        label="Form you plan to file",
        description="Select whether you plan to file Massachusetts Form 1 (Full-Year Resident) or Form 1-NR/PY (Nonresident/Part-Year Resident).",
        options={
            "form_1": "Form 1, Full-Year Resident",
            "form_1_nr_py": "Form 1-NR/PY, Nonresident/Part-Year Resident",
        },
    )
    form_label = embedded("Form 1-NR/PY, Nonresident/Part-Year Resident")
    if form_choice == "form_1_nr_py":
        return value("form_1_nr_py", evidence=[form_label])
    return no_value(evidence=[form_label])


@field_rule(
    target="ma.source_documents.2025_form_1_es.page_5.field_1",
    type="text",
    mode="user_entry",
)
def voucher_2_taxpayer_ssn(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Social Security number",
        description="Taxpayer's Social Security number to print on the estimated tax payment vouchers.",
    )
    ssn_label = embedded("Social Security number")
    ssn_instr = instruction(
        "ma.source_documents.2025_form_1_es.section_0002",
        "If you are mailing a paper check, enter your name, address, Zip code\nand Social Security number on the payment voucher.",
    )
    if ssn is None:
        return no_value(evidence=[ssn_label, ssn_instr])
    return value(ssn, evidence=[ssn_label, ssn_instr])


@field_rule(
    target="ma.source_documents.2025_form_1_es.page_5.field_2",
    type="date",
    mode="calculated",
    provides="due_date.voucher_2",
)
def voucher_2_due_date(context):
    voucher_label = embedded("Due date")
    due_date_instr = instruction(
        "ma.source_documents.2025_form_1_es.section_0002",
        "Enter the correct due dates.",
    )
    payment_only_instr = instruction(
        "ma.source_documents.2025_form_1_es.section_0001",
        "Send a payment voucher to the Department only when you are making a payment.",
    )
    installment_amount = field(
        context,
        "ma.source_documents.2025_form_1_es.page_5.field_11",
        type="money",
    )
    if installment_amount is None or installment_amount <= dollars(0):
        return no_value(evidence=[voucher_label, due_date_instr, payment_only_instr])

    fiscal_year_instr = instruction(
        "ma.source_documents.2025_form_1_es.section_0001",
        "Your due dates will be the 15th day of the\nfourth, sixth and ninth months of your fiscal year and the 15th day of\nyour next fiscal year.",
    )
    is_fiscal_year = fact(
        context,
        "estimated_tax.is_fiscal_year",
        type="boolean",
        label="Fiscal-year taxpayer",
        description="Indicate whether your tax year is on a fiscal-year basis rather than a calendar-year basis.",
    )
    if is_fiscal_year:
        fy_start_month = choice(
            context,
            "estimated_tax.fiscal_year_start_month",
            label="First month of your 2025 fiscal year",
            description="Month in 2025 in which your fiscal year begins (used to compute the 15th day of the 4th, 6th, and 9th months and 1st month of next fiscal year).",
            options={
                "february": "February 2025",
                "march": "March 2025",
                "april": "April 2025",
                "may": "May 2025",
                "june": "June 2025",
                "july": "July 2025",
                "august": "August 2025",
                "september": "September 2025",
                "october": "October 2025",
                "november": "November 2025",
                "december": "December 2025",
            },
        )
        first_inst = choice(
            context,
            "estimated_tax.first_voucher_due_date",
            label="First voucher due date",
            description="Select which installment is your first 2025 estimated tax payment voucher.",
            options={
                "april_15_2025": "April 15, 2025",
                "june_15_2025": "June 15, 2025",
                "september_15_2025": "September 15, 2025",
                "january_15_2026": "January 15, 2026",
            },
        )
        if first_inst == "april_15_2025":
            if fy_start_month == "february":
                return value(date("2025-07-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "march":
                return value(date("2025-08-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "april":
                return value(date("2025-09-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "may":
                return value(date("2025-10-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "june":
                return value(date("2025-11-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "july":
                return value(date("2025-12-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "august":
                return value(date("2026-01-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "september":
                return value(date("2026-02-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "october":
                return value(date("2026-03-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "november":
                return value(date("2026-04-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "december":
                return value(date("2026-05-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            return no_value(evidence=[voucher_label, due_date_instr, fiscal_year_instr])
        if first_inst == "june_15_2025":
            if fy_start_month == "february":
                return value(date("2025-10-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "march":
                return value(date("2025-11-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "april":
                return value(date("2025-12-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "may":
                return value(date("2026-01-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "june":
                return value(date("2026-02-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "july":
                return value(date("2026-03-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "august":
                return value(date("2026-04-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "september":
                return value(date("2026-05-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "october":
                return value(date("2026-06-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "november":
                return value(date("2026-07-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "december":
                return value(date("2026-08-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            return no_value(evidence=[voucher_label, due_date_instr, fiscal_year_instr])
        if first_inst == "september_15_2025":
            if fy_start_month == "february":
                return value(date("2026-02-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "march":
                return value(date("2026-03-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "april":
                return value(date("2026-04-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "may":
                return value(date("2026-05-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "june":
                return value(date("2026-06-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "july":
                return value(date("2026-07-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "august":
                return value(date("2026-08-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "september":
                return value(date("2026-09-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "october":
                return value(date("2026-10-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "november":
                return value(date("2026-11-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "december":
                return value(date("2026-12-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            return no_value(evidence=[voucher_label, due_date_instr, fiscal_year_instr])
        return no_value(evidence=[voucher_label, due_date_instr, fiscal_year_instr])

    schedule_instr = instruction(
        "ma.source_documents.2025_form_1_es.section_0001",
        "Generally, your estimated tax must be paid in full on or before April 15, 2025,\nor in equal installments on or before April 15, 2025; June 15, 2025;\nSeptember 15, 2025; and January 15, 2026.",
    )
    worksheet_note_instr = instruction(
        "ma.source_documents.2025_form_1_es.section_0005",
        "Note: If first voucher is due on April 15, 2025, June 15, 2025, September 15, 2025, or January 15, 2026",
    )
    first_voucher_due_date = choice(
        context,
        "estimated_tax.first_voucher_due_date",
        label="First voucher due date",
        description="Select the due date of your first 2025 estimated tax payment voucher.",
        options={
            "april_15_2025": "April 15, 2025",
            "june_15_2025": "June 15, 2025",
            "september_15_2025": "September 15, 2025",
            "january_15_2026": "January 15, 2026",
        },
    )
    if first_voucher_due_date == "april_15_2025":
        return value(
            date("2025-06-15"),
            evidence=[voucher_label, due_date_instr, schedule_instr, worksheet_note_instr],
        )
    if first_voucher_due_date == "june_15_2025":
        return value(
            date("2025-09-15"),
            evidence=[voucher_label, due_date_instr, schedule_instr, worksheet_note_instr],
        )
    if first_voucher_due_date == "september_15_2025":
        return value(
            date("2026-01-15"),
            evidence=[voucher_label, due_date_instr, schedule_instr, worksheet_note_instr],
        )
    return no_value(
        evidence=[voucher_label, due_date_instr, schedule_instr, worksheet_note_instr]
    )

@field_rule(
    target="ma.source_documents.2025_form_1_es.page_5.field_3",
    type="text",
    mode="user_entry",
)
def voucher_2_taxpayer_last_name(context):
    last_name = fact(
        context,
        "taxpayer_last_name",
        type="text",
        label="Last name",
        description="Taxpayer's last name for the Form 1-ES payment voucher.",
    )
    return value(
        last_name,
        evidence=[
            embedded("Last name (print)"),
            instruction(
                "ma.source_documents.2025_form_1_es.section_0002",
                "If you are mailing a paper check, enter your name, address, Zip code\nand Social Security number on the payment voucher.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_form_1_es.page_5.field_4",
    type="text",
    mode="user_entry",
)
def voucher_2_taxpayer_first_name_initial(context):
    first_name_initial = fact(
        context,
        "taxpayer_first_name",
        type="text",
        label="First name and initial (and spouse's, if joint return)",
        description="Taxpayer's first name and middle initial, and spouse's if filing a joint return.",
    )
    return value(
        first_name_initial,
        evidence=[
            embedded("First name and initial (and spouse’s, if joint return)"),
            instruction(
                "ma.source_documents.2025_form_1_es.section_0002",
                "If you are mailing a paper check, enter your name, address, Zip code\nand Social Security number on the payment voucher.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_form_1_es.page_5.field_5",
    type="text",
    mode="user_entry",
)
def voucher_2_street_address(context):
    address = fact(
        context,
        "street_address",
        type="text",
        label="Street address",
        description="Taxpayer's street address for the Form 1-ES payment voucher.",
    )
    return value(
        address,
        evidence=[
            embedded("Street address"),
            instruction(
                "ma.source_documents.2025_form_1_es.section_0002",
                "If you are mailing a paper check, enter your name, address, Zip code\nand Social Security number on the payment voucher.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_form_1_es.page_5.field_6",
    type="text",
    mode="user_entry",
)
def voucher_2_city(context):
    city = fact(
        context,
        "city",
        type="text",
        label="City or town",
        description="Taxpayer's city or town for the Form 1-ES payment voucher.",
    )
    return value(
        city,
        evidence=[
            embedded("City/Town"),
            instruction(
                "ma.source_documents.2025_form_1_es.section_0002",
                "If you are mailing a paper check, enter your name, address, Zip code\nand Social Security number on the payment voucher.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_form_1_es.page_5.field_7",
    type="text",
    mode="user_entry",
)
def voucher_2_state(context):
    state = fact(
        context,
        "state",
        type="text",
        label="State",
        description="Taxpayer's state abbreviation for the Form 1-ES payment voucher.",
    )
    return value(
        state,
        evidence=[
            embedded("State"),
            instruction(
                "ma.source_documents.2025_form_1_es.section_0002",
                "If you are mailing a paper check, enter your name, address, Zip code\nand Social Security number on the payment voucher.",
            ),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_form_1_es.page_5.field_8",
    type="text",
    mode="user_entry",
)
def voucher_2_zip_code(context):
    zip_code = fact(
        context,
        "zip_code",
        type="text",
        label="ZIP code",
        description="Taxpayer's ZIP code for the Form 1-ES payment voucher.",
    )
    return value(
        zip_code,
        evidence=[
            embedded("Zip"),
            instruction(
                "ma.source_documents.2025_form_1_es.section_0002",
                "If you are mailing a paper check, enter your name, address, Zip code\nand Social Security number on the payment voucher.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_form_1_es.page_5.field_9",
    type="text",
    mode="user_entry",
)
def voucher_2_taxpayer_email(context):
    email = fact(
        context,
        "taxpayer_email",
        type="text",
        label="E-mail address",
        description="Taxpayer's e-mail address for the Form 1-ES payment voucher.",
    )
    return value(
        email,
        evidence=[
            embedded("E-mail address"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_form_1_es.page_5.field_10",
    type="text",
    mode="user_entry",
)
def voucher_2_taxpayer_phone_number(context):
    phone = fact(
        context,
        "taxpayer_phone_number",
        type="text",
        label="Phone number",
        description="Taxpayer's phone number for the Form 1-ES payment voucher.",
    )
    return value(
        phone,
        evidence=[
            embedded("Phone number"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_form_1_es.page_5.field_11",
    type="money",
    mode="calculated",
    provides="installment_amount_due_voucher_2",
)
def voucher_2_installment_amount_due(context):
    voucher_1_amount = field(
        context,
        "ma.source_documents.2025_form_1_es.page_4.field_11",
        type="money",
    )
    ev_form = embedded("1. Amount due with this installment (from line 12 of worksheet)")
    ev_installments = instruction(
        "ma.source_documents.2025_form_1_es.section_0001",
        "Generally,\nyour estimated tax must be paid in full on or before April 15, 2025,\nor in equal installments on or before April 15, 2025; June 15, 2025;\nSeptember 15, 2025; and January 15, 2026.",
    )
    ev_note = instruction(
        "ma.source_documents.2025_form_1_es.section_0005",
        "Note: If first voucher is due on April 15, 2025, June 15, 2025, September 15, 2025, or January 15, 2026, enter 25%, 33%, 50% or 100%, respectively,\nof line 11 (less any overpayment that you are applying to this installment) on line 12 of the worksheet and on line 1 of your payment voucher.",
    )

    if voucher_1_amount is None or voucher_1_amount <= dollars(0):
        return no_value(evidence=[ev_form, ev_installments, ev_note])

    first_voucher_due = choice(
        context,
        "estimated_tax.first_voucher_due_date",
        label="First voucher due date",
        description="Installment due date when your first 2025 estimated tax payment voucher is due.",
        options={
            "april_15_2025": "April 15, 2025 (25%)",
            "june_15_2025": "June 15, 2025 (33%)",
            "september_15_2025": "September 15, 2025 (50%)",
            "january_15_2026": "January 15, 2026 (100%)",
        },
    )

    if first_voucher_due in ("april_15_2025", "june_15_2025", "september_15_2025"):
        return value(
            voucher_1_amount,
            evidence=[ev_form, ev_installments, ev_note],
        )

    return no_value(evidence=[ev_form, ev_installments, ev_note])

@field_rule(
    target="ma.source_documents.2025_form_1_es.page_5.field_12",
    type="choice",
    mode="choice",
)
def voucher_2_form_planned_to_file_form_1(context):
    form_choice = choice(
        context,
        "form_planned_to_file",
        label="Form you plan to file",
        description="Select whether you plan to file Massachusetts Form 1 (Full-Year Resident) or Form 1-NR/PY (Nonresident/Part-Year Resident).",
        options={
            "form_1": "Form 1, Full-Year Resident",
            "form_1_nr_py": "Form 1-NR/PY, Nonresident/Part-Year Resident",
        },
    )
    form_label = embedded("Form 1, Full-Year Resident")
    if form_choice == "form_1":
        return value("form_1", evidence=[form_label])
    return no_value(evidence=[form_label])


@field_rule(
    target="ma.source_documents.2025_form_1_es.page_5.field_13",
    type="choice",
    mode="choice",
)
def voucher_2_form_planned_to_file_form_1_nr_py(context):
    form_choice = choice(
        context,
        "form_planned_to_file",
        label="Form you plan to file",
        description="Select whether you plan to file Massachusetts Form 1 (Full-Year Resident) or Form 1-NR/PY (Nonresident/Part-Year Resident).",
        options={
            "form_1": "Form 1, Full-Year Resident",
            "form_1_nr_py": "Form 1-NR/PY, Nonresident/Part-Year Resident",
        },
    )
    form_label = embedded("Form 1-NR/PY, Nonresident/Part-Year Resident")
    if form_choice == "form_1_nr_py":
        return value("form_1_nr_py", evidence=[form_label])
    return no_value(evidence=[form_label])


@field_rule(
    target="ma.source_documents.2025_form_1_es.page_6.field_1",
    type="text",
    mode="user_entry",
)
def voucher_3_taxpayer_ssn(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Social Security number",
        description="Taxpayer's Social Security number to print on the estimated tax payment vouchers.",
    )
    ssn_label = embedded("Social Security number")
    ssn_instr = instruction(
        "ma.source_documents.2025_form_1_es.section_0002",
        "If you are mailing a paper check, enter your name, address, Zip code\nand Social Security number on the payment voucher.",
    )
    if ssn is None:
        return no_value(evidence=[ssn_label, ssn_instr])
    return value(ssn, evidence=[ssn_label, ssn_instr])


@field_rule(
    target="ma.source_documents.2025_form_1_es.page_6.field_2",
    type="date",
    mode="calculated",
    provides="due_date.voucher_3",
)
def voucher_3_due_date(context):
    voucher_label = embedded("Due date")
    due_date_instr = instruction(
        "ma.source_documents.2025_form_1_es.section_0002",
        "Enter the correct due dates.",
    )
    payment_only_instr = instruction(
        "ma.source_documents.2025_form_1_es.section_0001",
        "Send a payment voucher to the Department only when you are making a payment.",
    )
    installment_amount = field(
        context,
        "ma.source_documents.2025_form_1_es.page_6.field_11",
        type="money",
    )
    if installment_amount is None or installment_amount <= dollars(0):
        return no_value(evidence=[voucher_label, due_date_instr, payment_only_instr])

    fiscal_year_instr = instruction(
        "ma.source_documents.2025_form_1_es.section_0001",
        "Your due dates will be the 15th day of the\nfourth, sixth and ninth months of your fiscal year and the 15th day of\nyour next fiscal year.",
    )
    is_fiscal_year = fact(
        context,
        "estimated_tax.is_fiscal_year",
        type="boolean",
        label="Fiscal-year taxpayer",
        description="Indicate whether your tax year is on a fiscal-year basis rather than a calendar-year basis.",
    )
    if is_fiscal_year:
        fy_start_month = choice(
            context,
            "estimated_tax.fiscal_year_start_month",
            label="First month of your 2025 fiscal year",
            description="Month in 2025 in which your fiscal year begins (used to compute the 15th day of the 4th, 6th, and 9th months and 1st month of next fiscal year).",
            options={
                "february": "February 2025",
                "march": "March 2025",
                "april": "April 2025",
                "may": "May 2025",
                "june": "June 2025",
                "july": "July 2025",
                "august": "August 2025",
                "september": "September 2025",
                "october": "October 2025",
                "november": "November 2025",
                "december": "December 2025",
            },
        )
        first_inst = choice(
            context,
            "estimated_tax.first_voucher_due_date",
            label="First voucher due date",
            description="Select which installment is your first 2025 estimated tax payment voucher.",
            options={
                "april_15_2025": "April 15, 2025",
                "june_15_2025": "June 15, 2025",
                "september_15_2025": "September 15, 2025",
                "january_15_2026": "January 15, 2026",
            },
        )
        # Voucher 3 is the 3rd installment (9th month of fiscal year) if starting at installment 1,
        # or the 4th installment (1st month of next fiscal year) if starting at installment 2.
        if first_inst == "april_15_2025":
            if fy_start_month == "february":
                return value(date("2025-10-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "march":
                return value(date("2025-11-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "april":
                return value(date("2025-12-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "may":
                return value(date("2026-01-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "june":
                return value(date("2026-02-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "july":
                return value(date("2026-03-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "august":
                return value(date("2026-04-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "september":
                return value(date("2026-05-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "october":
                return value(date("2026-06-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "november":
                return value(date("2026-07-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "december":
                return value(date("2026-08-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            return no_value(evidence=[voucher_label, due_date_instr, fiscal_year_instr])
        if first_inst == "june_15_2025":
            if fy_start_month == "february":
                return value(date("2026-02-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "march":
                return value(date("2026-03-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "april":
                return value(date("2026-04-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "may":
                return value(date("2026-05-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "june":
                return value(date("2026-06-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "july":
                return value(date("2026-07-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "august":
                return value(date("2026-08-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "september":
                return value(date("2026-09-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "october":
                return value(date("2026-10-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "november":
                return value(date("2026-11-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "december":
                return value(date("2026-12-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            return no_value(evidence=[voucher_label, due_date_instr, fiscal_year_instr])
        return no_value(evidence=[voucher_label, due_date_instr, fiscal_year_instr])

    schedule_instr = instruction(
        "ma.source_documents.2025_form_1_es.section_0001",
        "Generally,\nyour estimated tax must be paid in full on or before April 15, 2025,\nor in equal installments on or before April 15, 2025; June 15, 2025;\nSeptember 15, 2025; and January 15, 2026.",
    )
    worksheet_note_instr = instruction(
        "ma.source_documents.2025_form_1_es.section_0005",
        "Note: If first voucher is due on April 15, 2025, June 15, 2025, September 15, 2025, or January 15, 2026",
    )
    first_voucher_due_date = choice(
        context,
        "estimated_tax.first_voucher_due_date",
        label="First voucher due date",
        description="Select the due date of your first 2025 estimated tax payment voucher.",
        options={
            "april_15_2025": "April 15, 2025",
            "june_15_2025": "June 15, 2025",
            "september_15_2025": "September 15, 2025",
            "january_15_2026": "January 15, 2026",
        },
    )
    if first_voucher_due_date == "april_15_2025":
        return value(
            date("2025-09-15"),
            evidence=[voucher_label, due_date_instr, schedule_instr, worksheet_note_instr],
        )
    if first_voucher_due_date == "june_15_2025":
        return value(
            date("2026-01-15"),
            evidence=[voucher_label, due_date_instr, schedule_instr, worksheet_note_instr],
        )
    return no_value(
        evidence=[voucher_label, due_date_instr, schedule_instr, worksheet_note_instr]
    )


@field_rule(
    target="ma.source_documents.2025_form_1_es.page_6.field_3",
    type="text",
    mode="user_entry",
)
def voucher_3_taxpayer_last_name(context):
    last_name = fact(
        context,
        "taxpayer_last_name",
        type="text",
        label="Last name",
        description="Taxpayer's last name for the Form 1-ES payment voucher.",
    )
    last_name_label = embedded("Last name (print)")
    last_name_instr = instruction(
        "ma.source_documents.2025_form_1_es.section_0002",
        "If you are mailing a paper check, enter your name, address, Zip code\nand Social Security number on the payment voucher.",
    )
    if last_name is None:
        return no_value(evidence=[last_name_label, last_name_instr])
    return value(last_name, evidence=[last_name_label, last_name_instr])

@field_rule(
    target="ma.source_documents.2025_form_1_es.page_6.field_4",
    type="text",
    mode="user_entry",
)
def voucher_3_taxpayer_first_name_initial(context):
    first_name_initial = fact(
        context,
        "taxpayer_first_name",
        type="text",
        label="First name and initial (and spouse's, if joint return)",
        description="Taxpayer's first name and middle initial, and spouse's if filing a joint return.",
    )
    return value(
        first_name_initial,
        evidence=[
            embedded("First name and initial (and spouse’s, if joint return)"),
            instruction(
                "ma.source_documents.2025_form_1_es.section_0002",
                "If you are mailing a paper check, enter your name, address, Zip code\nand Social Security number on the payment voucher.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_form_1_es.page_6.field_5",
    type="text",
    mode="user_entry",
)
def voucher_3_street_address(context):
    address = fact(
        context,
        "street_address",
        type="text",
        label="Street address",
        description="Taxpayer's street address for the Form 1-ES payment voucher.",
    )
    return value(
        address,
        evidence=[
            embedded("Street address"),
            instruction(
                "ma.source_documents.2025_form_1_es.section_0002",
                "If you are mailing a paper check, enter your name, address, Zip code\nand Social Security number on the payment voucher.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_form_1_es.page_6.field_6",
    type="text",
    mode="user_entry",
)
def voucher_3_city(context):
    city = fact(
        context,
        "city",
        type="text",
        label="City or town",
        description="Taxpayer's city or town for the Form 1-ES payment voucher.",
    )
    return value(
        city,
        evidence=[
            embedded("City/Town"),
            instruction(
                "ma.source_documents.2025_form_1_es.section_0002",
                "If you are mailing a paper check, enter your name, address, Zip code\nand Social Security number on the payment voucher.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_form_1_es.page_6.field_7",
    type="text",
    mode="user_entry",
)
def voucher_3_state(context):
    state = fact(
        context,
        "state",
        type="text",
        label="State",
        description="Taxpayer's state abbreviation for the Form 1-ES payment voucher.",
    )
    return value(
        state,
        evidence=[
            embedded("State"),
            instruction(
                "ma.source_documents.2025_form_1_es.section_0002",
                "If you are mailing a paper check, enter your name, address, Zip code\nand Social Security number on the payment voucher.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_form_1_es.page_6.field_8",
    type="text",
    mode="user_entry",
)
def voucher_3_zip_code(context):
    zip_code = fact(
        context,
        "zip_code",
        type="text",
        label="ZIP code",
        description="Taxpayer's ZIP code for the Form 1-ES payment voucher.",
    )
    return value(
        zip_code,
        evidence=[
            embedded("Zip"),
            instruction(
                "ma.source_documents.2025_form_1_es.section_0002",
                "If you are mailing a paper check, enter your name, address, Zip code\nand Social Security number on the payment voucher.",
            ),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_form_1_es.page_6.field_9",
    type="text",
    mode="user_entry",
)
def voucher_3_taxpayer_email(context):
    email = fact(
        context,
        "taxpayer_email",
        type="text",
        label="E-mail address",
        description="Taxpayer's e-mail address for the Form 1-ES payment voucher.",
    )
    return value(
        email,
        evidence=[
            embedded("E-mail address"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_form_1_es.page_6.field_10",
    type="text",
    mode="user_entry",
)
def voucher_3_taxpayer_phone_number(context):
    phone = fact(
        context,
        "taxpayer_phone_number",
        type="text",
        label="Phone number",
        description="Taxpayer's phone number for the Form 1-ES payment voucher.",
    )
    return value(
        phone,
        evidence=[
            embedded("Phone number"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_form_1_es.page_6.field_11",
    type="money",
    mode="calculated",
    provides="installment_amount_due_voucher_3",
)
def voucher_3_installment_amount_due(context):
    voucher_1_amount = field(
        context,
        "ma.source_documents.2025_form_1_es.page_4.field_11",
        type="money",
    )
    ev_form = embedded("1. Amount due with this installment (from line 12 of worksheet)")
    ev_installments = instruction(
        "ma.source_documents.2025_form_1_es.section_0001",
        "Generally,\nyour estimated tax must be paid in full on or before April 15, 2025,\nor in equal installments on or before April 15, 2025; June 15, 2025;\nSeptember 15, 2025; and January 15, 2026.",
    )
    ev_note = instruction(
        "ma.source_documents.2025_form_1_es.section_0005",
        "Note: If first voucher is due on April 15, 2025, June 15, 2025, September 15, 2025, or January 15, 2026, enter 25%, 33%, 50% or 100%, respectively,\nof line 11 (less any overpayment that you are applying to this installment) on line 12 of the worksheet and on line 1 of your payment voucher.",
    )

    if voucher_1_amount is None or voucher_1_amount <= dollars(0):
        return no_value(evidence=[ev_form, ev_installments, ev_note])

    first_voucher_due = choice(
        context,
        "estimated_tax.first_voucher_due_date",
        label="First voucher due date",
        description="Installment due date when your first 2025 estimated tax payment voucher is due.",
        options={
            "april_15_2025": "April 15, 2025 (25%)",
            "june_15_2025": "June 15, 2025 (33%)",
            "september_15_2025": "September 15, 2025 (50%)",
            "january_15_2026": "January 15, 2026 (100%)",
        },
    )

    if first_voucher_due in ("april_15_2025", "june_15_2025"):
        return value(
            voucher_1_amount,
            evidence=[ev_form, ev_installments, ev_note],
        )

    return no_value(evidence=[ev_form, ev_installments, ev_note])


@field_rule(
    target="ma.source_documents.2025_form_1_es.page_6.field_12",
    type="choice",
    mode="choice",
)
def voucher_3_form_planned_to_file_form_1(context):
    selected = choice(
        context,
        "form_planned_to_file",
        label="Form you plan to file",
        description="Massachusetts income tax return you plan to file for 2025.",
        options={
            "form_1": "Form 1, Full-Year Resident",
            "form_1_nr_py": "Form 1-NR/PY, Nonresident/Part-Year Resident",
        },
    )
    source = embedded("Form 1, Full-Year Resident")
    if selected == "form_1":
        return value("form_1", evidence=[source])
    return no_value(evidence=[source])


@field_rule(
    target="ma.source_documents.2025_form_1_es.page_6.field_13",
    type="choice",
    mode="choice",
)
def voucher_3_form_planned_to_file_form_1_nr_py(context):
    selected = choice(
        context,
        "form_planned_to_file",
        label="Form you plan to file",
        description="Massachusetts income tax return you plan to file for 2025.",
        options={
            "form_1": "Form 1, Full-Year Resident",
            "form_1_nr_py": "Form 1-NR/PY, Nonresident/Part-Year Resident",
        },
    )
    source = embedded("Form 1-NR/PY, Nonresident/Part-Year Resident")
    if selected == "form_1_nr_py":
        return value("form_1_nr_py", evidence=[source])
    return no_value(evidence=[source])

@field_rule(
    target="ma.source_documents.2025_form_1_es.page_7.field_1",
    type="text",
    mode="user_entry",
)
def voucher_4_taxpayer_ssn(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Social Security number",
        description="Taxpayer's Social Security number to print on the estimated tax payment vouchers.",
    )
    ssn_label = embedded("Social Security number")
    ssn_instr = instruction(
        "ma.source_documents.2025_form_1_es.section_0002",
        "If you are mailing a paper check, enter your name, address, Zip code\nand Social Security number on the payment voucher.",
    )
    if ssn is None:
        return no_value(evidence=[ssn_label, ssn_instr])
    return value(ssn, evidence=[ssn_label, ssn_instr])


@field_rule(
    target="ma.source_documents.2025_form_1_es.page_7.field_2",
    type="date",
    mode="calculated",
    provides="due_date.voucher_4",
)
def voucher_4_due_date(context):
    voucher_label = embedded("Due date")
    due_date_instr = instruction(
        "ma.source_documents.2025_form_1_es.section_0002",
        "Enter the correct due dates.",
    )
    payment_only_instr = instruction(
        "ma.source_documents.2025_form_1_es.section_0001",
        "Send a payment voucher to the Department only when you are making a payment.",
    )
    installment_amount = field(
        context,
        "ma.source_documents.2025_form_1_es.page_7.field_11",
        type="money",
    )
    if installment_amount is None or installment_amount <= dollars(0):
        return no_value(evidence=[voucher_label, due_date_instr, payment_only_instr])

    fiscal_year_instr = instruction(
        "ma.source_documents.2025_form_1_es.section_0001",
        "Your due dates will be the 15th day of the\nfourth, sixth and ninth months of your fiscal year and the 15th day of\nyour next fiscal year.",
    )
    is_fiscal_year = fact(
        context,
        "estimated_tax.is_fiscal_year",
        type="boolean",
        label="Fiscal-year taxpayer",
        description="Indicate whether your tax year is on a fiscal-year basis rather than a calendar-year basis.",
    )
    if is_fiscal_year:
        fy_start_month = choice(
            context,
            "estimated_tax.fiscal_year_start_month",
            label="First month of your 2025 fiscal year",
            description="Month in 2025 in which your fiscal year begins (used to compute the 15th day of the 4th, 6th, and 9th months and 1st month of next fiscal year).",
            options={
                "february": "February 2025",
                "march": "March 2025",
                "april": "April 2025",
                "may": "May 2025",
                "june": "June 2025",
                "july": "July 2025",
                "august": "August 2025",
                "september": "September 2025",
                "october": "October 2025",
                "november": "November 2025",
                "december": "December 2025",
            },
        )
        first_inst = choice(
            context,
            "estimated_tax.first_voucher_due_date",
            label="First voucher due date",
            description="Select which installment is your first 2025 estimated tax payment voucher.",
            options={
                "april_15_2025": "April 15, 2025",
                "june_15_2025": "June 15, 2025",
                "september_15_2025": "September 15, 2025",
                "january_15_2026": "January 15, 2026",
            },
        )
        if first_inst == "april_15_2025":
            if fy_start_month == "february":
                return value(date("2026-02-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "march":
                return value(date("2026-03-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "april":
                return value(date("2026-04-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "may":
                return value(date("2026-05-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "june":
                return value(date("2026-06-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "july":
                return value(date("2026-07-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "august":
                return value(date("2026-08-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "september":
                return value(date("2026-09-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "october":
                return value(date("2026-10-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "november":
                return value(date("2026-11-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            if fy_start_month == "december":
                return value(date("2026-12-15"), evidence=[voucher_label, due_date_instr, fiscal_year_instr])
            return no_value(evidence=[voucher_label, due_date_instr, fiscal_year_instr])
        return no_value(evidence=[voucher_label, due_date_instr, fiscal_year_instr])

    schedule_instr = instruction(
        "ma.source_documents.2025_form_1_es.section_0001",
        "Generally,\nyour estimated tax must be paid in full on or before April 15, 2025,\nor in equal installments on or before April 15, 2025; June 15, 2025;\nSeptember 15, 2025; and January 15, 2026.",
    )
    worksheet_note_instr = instruction(
        "ma.source_documents.2025_form_1_es.section_0005",
        "Note: If first voucher is due on April 15, 2025, June 15, 2025, September 15, 2025, or January 15, 2026",
    )
    first_voucher_due_date = choice(
        context,
        "estimated_tax.first_voucher_due_date",
        label="First voucher due date",
        description="Select the due date of your first 2025 estimated tax payment voucher.",
        options={
            "april_15_2025": "April 15, 2025",
            "june_15_2025": "June 15, 2025",
            "september_15_2025": "September 15, 2025",
            "january_15_2026": "January 15, 2026",
        },
    )
    if first_voucher_due_date == "april_15_2025":
        return value(
            date("2026-01-15"),
            evidence=[voucher_label, due_date_instr, schedule_instr, worksheet_note_instr],
        )
    return no_value(
        evidence=[voucher_label, due_date_instr, schedule_instr, worksheet_note_instr]
    )


@field_rule(
    target="ma.source_documents.2025_form_1_es.page_7.field_3",
    type="text",
    mode="user_entry",
)
def voucher_4_taxpayer_last_name(context):
    last_name = fact(
        context,
        "taxpayer_last_name",
        type="text",
        label="Last name",
        description="Taxpayer's last name for the Form 1-ES payment voucher.",
    )
    last_name_label = embedded("Last name (print)")
    last_name_instr = instruction(
        "ma.source_documents.2025_form_1_es.section_0002",
        "If you are mailing a paper check, enter your name, address, Zip code\nand Social Security number on the payment voucher.",
    )
    if last_name is None:
        return no_value(evidence=[last_name_label, last_name_instr])
    return value(last_name, evidence=[last_name_label, last_name_instr])


@field_rule(
    target="ma.source_documents.2025_form_1_es.page_7.field_4",
    type="text",
    mode="user_entry",
)
def voucher_4_taxpayer_first_name_initial(context):
    first_name_initial = fact(
        context,
        "taxpayer_first_name",
        type="text",
        label="First name and initial (and spouse's, if joint return)",
        description="Taxpayer's first name and middle initial, and spouse's if filing a joint return.",
    )
    first_name_label = embedded("First name and initial (and spouse’s, if joint return)")
    first_name_instr = instruction(
        "ma.source_documents.2025_form_1_es.section_0002",
        "If you are mailing a paper check, enter your name, address, Zip code\nand Social Security number on the payment voucher.",
    )
    if first_name_initial is None:
        return no_value(evidence=[first_name_label, first_name_instr])
    return value(first_name_initial, evidence=[first_name_label, first_name_instr])


@field_rule(
    target="ma.source_documents.2025_form_1_es.page_7.field_5",
    type="text",
    mode="user_entry",
)
def voucher_4_street_address(context):
    address = fact(
        context,
        "street_address",
        type="text",
        label="Street address",
        description="Taxpayer's street address for the Form 1-ES payment voucher.",
    )
    address_label = embedded("Street address")
    address_instr = instruction(
        "ma.source_documents.2025_form_1_es.section_0002",
        "If you are mailing a paper check, enter your name, address, Zip code\nand Social Security number on the payment voucher.",
    )
    if address is None:
        return no_value(evidence=[address_label, address_instr])
    return value(address, evidence=[address_label, address_instr])

@field_rule(
    target="ma.source_documents.2025_form_1_es.page_7.field_6",
    type="text",
    mode="user_entry",
)
def voucher_4_city(context):
    city = fact(
        context,
        "city",
        type="text",
        label="City or town",
        description="Taxpayer's city or town for the Form 1-ES payment voucher.",
    )
    return value(
        city,
        evidence=[
            embedded("City/Town"),
            instruction(
                "ma.source_documents.2025_form_1_es.section_0002",
                "If you are mailing a paper check, enter your name, address, Zip code\nand Social Security number on the payment voucher.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_form_1_es.page_7.field_7",
    type="text",
    mode="user_entry",
)
def voucher_4_state(context):
    state = fact(
        context,
        "state",
        type="text",
        label="State",
        description="Taxpayer's state abbreviation for the Form 1-ES payment voucher.",
    )
    return value(
        state,
        evidence=[
            embedded("State"),
            instruction(
                "ma.source_documents.2025_form_1_es.section_0002",
                "If you are mailing a paper check, enter your name, address, Zip code\nand Social Security number on the payment voucher.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_form_1_es.page_7.field_8",
    type="text",
    mode="user_entry",
)
def voucher_4_zip_code(context):
    zip_code = fact(
        context,
        "zip_code",
        type="text",
        label="ZIP code",
        description="Taxpayer's ZIP code for the Form 1-ES payment voucher.",
    )
    return value(
        zip_code,
        evidence=[
            embedded("Zip"),
            instruction(
                "ma.source_documents.2025_form_1_es.section_0002",
                "If you are mailing a paper check, enter your name, address, Zip code\nand Social Security number on the payment voucher.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_form_1_es.page_7.field_9",
    type="text",
    mode="user_entry",
)
def voucher_4_taxpayer_email(context):
    email = fact(
        context,
        "taxpayer_email",
        type="text",
        label="E-mail address",
        description="Taxpayer's e-mail address for the Form 1-ES payment voucher.",
    )
    return value(
        email,
        evidence=[
            embedded("E-mail address"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_form_1_es.page_7.field_10",
    type="text",
    mode="user_entry",
)
def voucher_4_taxpayer_phone_number(context):
    phone = fact(
        context,
        "taxpayer_phone_number",
        type="text",
        label="Phone number",
        description="Taxpayer's phone number for the Form 1-ES payment voucher.",
    )
    return value(
        phone,
        evidence=[
            embedded("Phone number"),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_form_1_es.page_7.field_11",
    type="money",
    mode="calculated",
    provides="installment_amount_due_voucher_4",
)
def voucher_4_installment_amount_due(context):
    voucher_1_amount = field(
        context,
        "ma.source_documents.2025_form_1_es.page_4.field_11",
        type="money",
    )
    ev_form = embedded("1. Amount due with this installment (from line 12 of worksheet)")
    ev_installments = instruction(
        "ma.source_documents.2025_form_1_es.section_0001",
        "Generally,\nyour estimated tax must be paid in full on or before April 15, 2025,\nor in equal installments on or before April 15, 2025; June 15, 2025;\nSeptember 15, 2025; and January 15, 2026.",
    )
    ev_note = instruction(
        "ma.source_documents.2025_form_1_es.section_0005",
        "Note: If first voucher is due on April 15, 2025, June 15, 2025, September 15, 2025, or January 15, 2026, enter 25%, 33%, 50% or 100%, respectively,\nof line 11 (less any overpayment that you are applying to this installment) on line 12 of the worksheet and on line 1 of your payment voucher.",
    )

    if voucher_1_amount is None or voucher_1_amount <= dollars(0):
        return no_value(evidence=[ev_form, ev_installments, ev_note])

    first_voucher_due = choice(
        context,
        "estimated_tax.first_voucher_due_date",
        label="First voucher due date",
        description="Installment due date when your first 2025 estimated tax payment voucher is due.",
        options={
            "april_15_2025": "April 15, 2025 (25%)",
            "june_15_2025": "June 15, 2025 (33%)",
            "september_15_2025": "September 15, 2025 (50%)",
            "january_15_2026": "January 15, 2026 (100%)",
        },
    )

    if first_voucher_due == "april_15_2025":
        return value(
            voucher_1_amount,
            evidence=[ev_form, ev_installments, ev_note],
        )

    return no_value(evidence=[ev_form, ev_installments, ev_note])


@field_rule(
    target="ma.source_documents.2025_form_1_es.page_7.field_12",
    type="choice",
    mode="choice",
)
def voucher_4_form_planned_to_file_form_1(context):
    selected = choice(
        context,
        "form_planned_to_file",
        label="Form you plan to file",
        description="Massachusetts income tax return you plan to file for 2025.",
        options={
            "form_1": "Form 1, Full-Year Resident",
            "form_1_nr_py": "Form 1-NR/PY, Nonresident/Part-Year Resident",
        },
    )
    source = embedded("Form 1, Full-Year Resident")
    if selected == "form_1":
        return value("form_1", evidence=[source])
    return no_value(evidence=[source])


@field_rule(
    target="ma.source_documents.2025_form_1_es.page_7.field_13",
    type="choice",
    mode="choice",
)
def voucher_4_form_planned_to_file_form_1_nr_py(context):
    selected = choice(
        context,
        "form_planned_to_file",
        label="Form you plan to file",
        description="Massachusetts income tax return you plan to file for 2025.",
        options={
            "form_1": "Form 1, Full-Year Resident",
            "form_1_nr_py": "Form 1-NR/PY, Nonresident/Part-Year Resident",
        },
    )
    source = embedded("Form 1-NR/PY, Nonresident/Part-Year Resident")
    if selected == "form_1_nr_py":
        return value("form_1_nr_py", evidence=[source])
    return no_value(evidence=[source])
