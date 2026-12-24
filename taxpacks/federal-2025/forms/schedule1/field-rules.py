@field_rule(target='federal.source_documents.f1040s1.page_1.field_1', type='text', mode='copied')
def schedule1_taxpayer_name(context):
    name = fact(context, 'taxpayer_name', type='text', label='Name(s) shown on Form 1040, 1040-SR, or 1040-NR')
    evidence = embedded('Name(s) shown on Form 1040, 1040-SR, or 1040-NR')
    if name is None:
        return no_value(evidence=[evidence])
    return value(name, evidence=[evidence])

@field_rule(target='federal.source_documents.f1040s1.page_1.field_2', type='text', mode='copied')
def schedule1_taxpayer_ssn(context):
    ssn = fact(context, 'taxpayer_ssn', type='text', label='Your social security number')
    evidence = embedded('Your social security number')
    if ssn is None:
        return no_value(evidence=[evidence])
    return value(ssn, evidence=[evidence])

@field_rule(target='federal.source_documents.f1040s1.page_1.field_3', type='money', mode='user_entry')
def schedule1_form_1099_k_error_or_loss_amount(context):
    amount = fact(context, 'form_1099_k_error_or_loss_amount', type='money', label='For 2025, enter the amount reported to you on Form(s) 1099-K that was included in error or for personal items sold at a loss')
    evidence = [embedded('For 2025, enter the amount reported to you on Form(s) 1099-K that was included in error or for personal items'), embedded('sold at a loss')]
    if amount is None:
        return no_value(evidence=[embedded('For 2025, enter the amount reported to you on Form(s) 1099-K that was included in error or for personal items'), embedded('sold at a loss')])
    return value(amount, evidence=[embedded('For 2025, enter the amount reported to you on Form(s) 1099-K that was included in error or for personal items'), embedded('sold at a loss')])

@field_rule(
    target="federal.source_documents.f1040s1.page_1.field_4",
    type="money",
    mode="calculated",
    provides="taxable_refunds_credits_offsets_state_local_income_taxes",
)
def schedule1_taxable_refunds(context):
    form_text = embedded("Taxable refunds, credits, or offsets of state and local income taxes")
    refund_1099_g = fact(
        context,
        "state_and_local_income_tax_refund_1099_g",
        type="money",
        label="State and local income tax refund from Form(s) 1099-G or similar statement",
    )
    sec_0003_general = instruction(
        "federal.source_documents.i1040gi.section_0003",
        "If you received a refund, credit, or\n"
        "offset of state or local income taxes in\n"
        "2025, you may be required to report this\n"
        "amount.",
    )
    if refund_1099_g is None or refund_1099_g <= dollars(0):
        return no_value(evidence=[form_text, sec_0003_general])

    sec_0003_tip = instruction(
        "federal.source_documents.i1040gi.section_0003",
        "None of your refund is taxable\n"
        "if, in the year you paid the tax,\n"
        "you either (a) didn’t itemize de-\n"
        "ductions, or (b) elected to deduct state\n"
        "and local general sales taxes instead of\n"
        "state and local income taxes.",
    )
    itemized_2024 = fact(
        context,
        "taxpayer_itemized_in_2024",
        type="boolean",
        label="Did you itemize deductions on your 2024 Schedule A?",
    )
    if not itemized_2024:
        return no_value(evidence=[form_text, sec_0003_tip])

    elected_sales_tax_2024 = fact(
        context,
        "taxpayer_elected_general_sales_tax_in_2024",
        type="boolean",
        label="Did you elect to deduct state and local general sales taxes instead of state and local income taxes in 2024?",
    )
    if elected_sales_tax_2024:
        return no_value(evidence=[form_text, sec_0003_tip])

    sec_0003_exc = instruction(
        "federal.source_documents.i1040gi.section_0003",
        "See Itemized Deduction Re-\n"
        "coveries in Pub. 525 instead of using the\n"
        "State and Local Income Tax Refund\n"
        "Worksheet in these instructions if any of\n"
        "the following applies.",
    )
    use_pub_525 = fact(
        context,
        "state_and_local_refund_use_pub_525",
        type="boolean",
        label="Do any of the exceptions apply requiring you to use Pub. 525 instead of the worksheet?",
    )
    if use_pub_525:
        pub_525_amount = fact(
            context,
            "taxable_state_and_local_refund_pub_525",
            type="money",
            label="Taxable part of refund from Pub. 525",
        )
        if pub_525_amount is None or pub_525_amount <= dollars(0):
            return no_value(evidence=[form_text, sec_0003_exc])
        return value(pub_525_amount, evidence=[form_text, sec_0003_exc])

    sec_ws_line1 = instruction(
        "federal.source_documents.i1040gi.section_0004",
        "Enter the income tax refund from Form(s) 1099-G (or similar statement). But don’t enter more than the amount\n"
        "of your state and local income taxes shown on your 2024 Schedule A, line 5d",
    )
    prior_year_schedule_a_line_5d = fact(
        context,
        "prior_year_schedule_a_line_5d",
        type="money",
        label="2024 Schedule A, line 5d (state and local taxes)",
    )
    if prior_year_schedule_a_line_5d is None:
        return no_value(evidence=[form_text, sec_ws_line1])

    ws_line_1 = min(refund_1099_g, prior_year_schedule_a_line_5d)

    prior_year_schedule_a_line_5e = fact(
        context,
        "prior_year_schedule_a_line_5e",
        type="money",
        label="2024 Schedule A, line 5e",
    )
    if prior_year_schedule_a_line_5e is None:
        return no_value(evidence=[form_text, sec_ws_line1])

    sec_ws_none = instruction(
        "federal.source_documents.i1040gi.section_0004",
        "None of your refund is taxable.",
    )

    if prior_year_schedule_a_line_5d > prior_year_schedule_a_line_5e:
        ws_line_2 = prior_year_schedule_a_line_5d - prior_year_schedule_a_line_5e
        if ws_line_1 <= ws_line_2:
            return no_value(evidence=[form_text, sec_ws_none])
        ws_line_3 = ws_line_1 - ws_line_2
    else:
        ws_line_3 = ws_line_1

    sec_ws_line4 = instruction(
        "federal.source_documents.i1040gi.section_0004",
        "Enter your total itemized deductions from your 2024 Schedule A, line 17.",
    )
    prior_year_schedule_a_line_17 = fact(
        context,
        "prior_year_schedule_a_line_17",
        type="money",
        label="2024 Schedule A, line 17 (total itemized deductions)",
    )
    if prior_year_schedule_a_line_17 is None:
        return no_value(evidence=[form_text, sec_ws_line4])
    ws_line_4 = prior_year_schedule_a_line_17

    prior_year_status = choice(
        context,
        "prior_year_filing_status",
        label="Filing status on your 2024 Form 1040 or 1040-SR",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
        },
    )
    sec_ws_note = instruction(
        "federal.source_documents.i1040gi.section_0004",
        "Note. If the filing status on your 2024 Form 1040 or 1040-SR was married filing separately and\n"
        "your spouse itemized deductions in 2024, skip lines 5 through 7, enter the amount from line 4\n"
        "on line 8, and go to line 9.",
    )
    sec_ws_line9 = instruction(
        "federal.source_documents.i1040gi.section_0004",
        "Taxable part of your refund. Enter the smaller of line 3 or line 8 here and on Schedule 1, line 1",
    )

    if prior_year_status == "married_filing_separately":
        mfs_spouse_itemized = fact(
            context,
            "prior_year_mfs_spouse_itemized",
            type="boolean",
            label="Did your spouse itemize deductions on their 2024 return?",
        )
        if mfs_spouse_itemized:
            ws_line_8 = ws_line_4
            taxable_part = min(ws_line_3, ws_line_8)
            if taxable_part <= dollars(0):
                return no_value(evidence=[form_text, sec_ws_note, sec_ws_line9])
            return value(taxable_part, evidence=[form_text, sec_ws_note, sec_ws_line9])

    sec_ws_line5 = instruction(
        "federal.source_documents.i1040gi.section_0004",
        "• Single or married filing separately—$14,600\n"
        "• Married filing jointly or qualifying surviving spouse—$29,200\n"
        "• Head of household—$21,900",
    )
    if prior_year_status in ("single", "married_filing_separately"):
        ws_line_5 = dollars(14600)
    elif prior_year_status in ("married_filing_jointly", "qualifying_surviving_spouse"):
        ws_line_5 = dollars(29200)
    else:
        ws_line_5 = dollars(21900)

    sec_ws_line6 = instruction(
        "federal.source_documents.i1040gi.section_0004",
        "Multiply the number of boxes checked by $1,550 ($1,950\n"
        "if your 2024 filing status was single or head of household).",
    )
    prior_year_age_blind_boxes = fact(
        context,
        "prior_year_age_blindness_boxes_count",
        type="whole_number",
        label="Number of 2024 age/blindness boxes checked",
    )
    num_boxes = 0 if prior_year_age_blind_boxes is None else prior_year_age_blind_boxes
    if prior_year_status in ("single", "head_of_household"):
        ws_line_6 = dollars(1950) * num_boxes
    else:
        ws_line_6 = dollars(1550) * num_boxes

    ws_line_7 = ws_line_5 + ws_line_6

    if ws_line_7 >= ws_line_4:
        return no_value(evidence=[form_text, sec_ws_line5, sec_ws_line6, sec_ws_none])

    ws_line_8 = ws_line_4 - ws_line_7
    taxable_part = min(ws_line_3, ws_line_8)
    if taxable_part <= dollars(0):
        return no_value(evidence=[form_text, sec_ws_line5, sec_ws_line6, sec_ws_line9])
    return value(taxable_part, evidence=[form_text, sec_ws_line5, sec_ws_line6, sec_ws_line9])

@field_rule(target="federal.source_documents.f1040s1.page_1.field_5", type="money", mode="user_entry")
def schedule1_alimony_received(context):
    alimony = fact(
        context,
        "alimony_received",
        type="money",
        label="Alimony received",
    )
    evidence = embedded("Alimony received")
    if alimony is None:
        return no_value(evidence=[evidence])
    return value(alimony, evidence=[evidence])

@field_rule(target="federal.source_documents.f1040s1.page_1.field_6", type="date", mode="user_entry")
def schedule1_divorce_or_separation_agreement_date(context):
    agreement_date = fact(
        context,
        "divorce_or_separation_agreement_date",
        type="date",
        label="Date of original divorce or separation agreement (see instructions):",
    )
    evidence = embedded("Date of original divorce or separation agreement (see instructions):")
    if agreement_date is None:
        return no_value(evidence=[evidence])
    return value(agreement_date, evidence=[evidence])

@field_rule(target="federal.source_documents.f1040s1.page_1.field_7", type="money", mode="copied")
def schedule1_business_income_or_loss(context):
    net_profit = semantic_value(context, "net_profit_or_loss", type="money")
    evidence = embedded("Business income or (loss). Attach Schedule C")
    if net_profit is None:
        return no_value(evidence=[evidence])
    return value(net_profit, evidence=[evidence])

@field_rule(target='federal.source_documents.f1040s1.page_1.field_8', type='boolean', mode='user_entry')
def schedule1_other_gains_losses_form_4797_checked(context):
    checked = fact(context, 'other_gains_losses_form_4797_checked', type='boolean', label='Other gains or (losses). Check if any from Form(s): 4797')
    evidence = [embedded('Other gains or (losses). Check if any from Form(s):'), embedded('4797')]
    if checked is None:
        return no_value(evidence=[embedded('Other gains or (losses). Check if any from Form(s):'), embedded('4797')])
    return value(checked, evidence=[embedded('Other gains or (losses). Check if any from Form(s):'), embedded('4797')])

@field_rule(target='federal.source_documents.f1040s1.page_1.field_9', type='boolean', mode='user_entry')
def schedule1_other_gains_losses_form_4684_checked(context):
    checked = fact(context, 'other_gains_losses_form_4684_checked', type='boolean', label='Other gains or (losses). Check if any from Form(s): 4684')
    evidence = [embedded('Other gains or (losses). Check if any from Form(s):'), embedded('4684')]
    if checked is None:
        return no_value(evidence=[embedded('Other gains or (losses). Check if any from Form(s):'), embedded('4684')])
    return value(checked, evidence=[embedded('Other gains or (losses). Check if any from Form(s):'), embedded('4684')])

@field_rule(target='federal.source_documents.f1040s1.page_1.field_10', type='money', mode='user_entry')
def schedule1_other_gains_or_losses(context):
    amount = fact(context, 'other_gains_or_losses', type='money', label='Other gains or (losses)')
    evidence = [embedded('Other gains or (losses). Check if any from Form(s):')]
    if amount is None:
        return no_value(evidence=[embedded('Other gains or (losses). Check if any from Form(s):')])
    return value(amount, evidence=[embedded('Other gains or (losses). Check if any from Form(s):')])

@field_rule(target='federal.source_documents.f1040s1.page_1.field_11', type='money', mode='copied')
def schedule1_rental_real_estate_royalties_partnerships_s_corps_trusts(context):
    supplemental_income = semantic_value(context, 'total_supplemental_income_or_loss', type='money')
    evidence = embedded('Rental real estate, royalties, partnerships, S corporations, trusts, etc. Attach Schedule E')
    if supplemental_income is None:
        return no_value(evidence=[evidence])
    return value(supplemental_income, evidence=[evidence])

@field_rule(target='federal.source_documents.f1040s1.page_1.field_12', type='money', mode='copied')
def schedule1_farm_income_or_loss(context):
    farm_income = semantic_value(context, 'net_farm_profit_or_loss', type='money')
    evidence = embedded('Farm income or (loss). Attach Schedule F')
    if farm_income is None:
        return no_value(evidence=[evidence])
    return value(farm_income, evidence=[evidence])

@field_rule(target="federal.source_documents.f1040s1.page_1.field_13", type="boolean", mode="user_entry")
def schedule1_unemployment_repaid_overpayment_checked(context):
    checked = fact(
        context,
        "unemployment_compensation_repaid_overpayment_checked",
        type="boolean",
        label="Unemployment compensation. If you repaid a 2025 overpayment (see instructions), check here",
        description="Check if you repaid an overpayment of 2025 unemployment compensation.",
    )
    form_text = embedded("Unemployment compensation. If you repaid a 2025 overpayment (see instructions), check here")
    source = instruction(
        "federal.source_documents.i1040gi.section_0003",
        "Also, check the box on\nline 7 and enter the amount you repaid\nin the entry space.",
    )
    if checked is None:
        return no_value(evidence=[form_text, source])
    return value(checked, evidence=[form_text, source])


@field_rule(target="federal.source_documents.f1040s1.page_1.field_14", type="money", mode="user_entry")
def schedule1_unemployment_repaid_overpayment_amount(context):
    amount = fact(
        context,
        "unemployment_compensation_repaid_overpayment_amount",
        type="money",
        label="enter amount repaid:",
        description="Amount of 2025 unemployment compensation overpayment you repaid.",
    )
    form_text = embedded("enter amount repaid:")
    source = instruction(
        "federal.source_documents.i1040gi.section_0003",
        "Also, check the box on\nline 7 and enter the amount you repaid\nin the entry space.",
    )
    if amount is None:
        return no_value(evidence=[form_text, source])
    return value(amount, evidence=[form_text, source])


@field_rule(target="federal.source_documents.f1040s1.page_1.field_15", type="money", mode="user_entry")
def schedule1_unemployment_compensation(context):
    received = fact(
        context,
        "unemployment_compensation",
        type="money",
        label="Unemployment compensation",
        description="Total unemployment compensation paid to you in 2025 (Form 1099-G, box 1).",
    )
    checked = field(context, "federal.source_documents.f1040s1.page_1.field_13", type="boolean")
    repaid = field(context, "federal.source_documents.f1040s1.page_1.field_14", type="money", blank="zero")
    form_text = embedded("Unemployment compensation.")
    report = instruction(
        "federal.source_documents.i1040gi.section_0003",
        "You should receive a Form 1099-G\nshowing in box 1 the total unemploy-\nment compensation paid to you in 2025.\nReport this amount on line 7.",
    )
    subtract = instruction(
        "federal.source_documents.i1040gi.section_0003",
        "If you received an overpayment of\nunemployment compensation in 2025,\nsubtract the amount you repaid from the\ntotal amount you received. Enter the re-\nsult on line 7.",
    )
    repaid_amount = dollars(0)
    if checked and repaid is not None:
        repaid_amount = repaid
    if received is None and repaid_amount == dollars(0):
        return no_value(evidence=[form_text, report])
    received_amount = dollars(0) if received is None else received
    if repaid_amount != dollars(0):
        return value(received_amount - repaid_amount, evidence=[form_text, report, subtract])
    return value(received_amount, evidence=[form_text, report])

@field_rule(target="federal.source_documents.f1040s1.page_1.field_16", type="money", mode="user_entry", provides="net_operating_loss_deduction")
def schedule1_net_operating_loss(context):
    amount = fact(
        context,
        "net_operating_loss",
        type="money",
        label="Net operating loss deduction",
        description="Deduction for a net operating loss carried from an earlier year. Enter it as a positive amount; the form shows it in parentheses and subtracts it.",
    )
    form_text = embedded("Net operating loss .")
    source = instruction(
        "federal.source_documents.i1040gi.section_0005",
        "Enter any deduction for an NOL from an\nearlier year. Enter the amount in the pre-\nprinted parentheses (as a negative num-\nber).",
    )
    if amount is None:
        return no_value(evidence=[form_text, source])
    return value(amount, evidence=[form_text, source])


@field_rule(target="federal.source_documents.f1040s1.page_1.field_17", type="money", mode="user_entry")
def schedule1_gambling_income(context):
    amount = fact(
        context,
        "gambling_income",
        type="money",
        label="Gambling winnings",
        description="Gambling winnings not attributable to a trade or business, such as lotteries and raffles.",
    )
    form_text = embedded("Gambling .")
    source = instruction(
        "federal.source_documents.i1040gi.section_0005",
        "Gambling. Enter gambling winnings\nnot attributable to a trade or business.",
    )
    if amount is None:
        return no_value(evidence=[form_text, source])
    return value(amount, evidence=[form_text, source])


@field_rule(target="federal.source_documents.f1040s1.page_1.field_18", type="money", mode="user_entry")
def schedule1_cancellation_of_debt(context):
    amount = fact(
        context,
        "cancellation_of_debt",
        type="money",
        label="Cancellation of debt",
        description="Taxable canceled debt. This may be shown in box 2 of Form 1099-C.",
    )
    form_text = embedded("Cancellation of debt")
    source = instruction(
        "federal.source_documents.i1040gi.section_0005",
        "Cancellation of debt. Enter any can-\nceled debt. Canceled debt may be shown\nin box 2 of Form 1099-C.",
    )
    if amount is None:
        return no_value(evidence=[form_text, source])
    return value(amount, evidence=[form_text, source])


@field_rule(target="federal.source_documents.f1040s1.page_1.field_19", type="money", mode="user_entry")
def schedule1_foreign_earned_income_exclusion(context):
    amount = fact(
        context,
        "foreign_earned_income_exclusion",
        type="money",
        label="Foreign earned income and housing exclusion (Form 2555, line 45)",
        description="Amount from external Form 2555, line 45. Enter it as a positive amount; the form shows it in parentheses and subtracts it.",
    )
    form_text = embedded("Foreign earned income exclusion from Form 2555")
    source = instruction(
        "federal.source_documents.i1040gi.section_0005",
        "Enter the amount of your foreign earned\nincome and housing exclusion from\nForm 2555, line 45. Enter the amount in\nthe preprinted parentheses (as a negative\nnumber).",
    )
    if amount is None:
        return no_value(evidence=[form_text, source])
    return value(amount, evidence=[form_text, source])


@field_rule(target="federal.source_documents.f1040s1.page_1.field_20", type="money", mode="user_entry")
def schedule1_income_from_form_8853(context):
    amount = fact(
        context,
        "income_from_form_8853",
        type="money",
        label="Income from Form 8853",
        description="Total of the amounts on lines 8, 12, and 26 of external Form 8853.",
    )
    form_text = embedded("Income from Form 8853 .")
    source = instruction(
        "federal.source_documents.i1040gi.section_0005",
        "Income from Form 8853. Enter the to-\ntal of the amounts from Form 8853,\nlines 8, 12, and 26.",
    )
    if amount is None:
        return no_value(evidence=[form_text, source])
    return value(amount, evidence=[form_text, source])


@field_rule(
    target="federal.source_documents.f1040s1.page_1.field_21",
    type="money",
    mode="calculated",
    provides="income_from_form_8889",
)
def schedule1_income_from_form_8889(context):
    line_16 = semantic_value(context, "hsa_taxable_distributions", type="money")
    line_20 = semantic_value(context, "failure_to_maintain_hdhp_total_income", type="money")
    form_text = embedded("Income from Form 8889 .")
    source = instruction(
        "federal.source_documents.i1040gi.section_0005",
        "Income from Form 8889. Enter the to-\ntal of the amounts from Form 8889,\nlines 16 and 20.",
    )
    if line_16 is None and line_20 is None:
        return no_value(evidence=[form_text, source])
    total = dollars(0)
    if line_16 is not None:
        total = total + line_16
    if line_20 is not None:
        total = total + line_20
    return value(total, evidence=[form_text, source])


@field_rule(target="federal.source_documents.f1040s1.page_1.field_22", type="money", mode="user_entry")
def schedule1_alaska_permanent_fund_dividends(context):
    amount = fact(
        context,
        "alaska_permanent_fund_dividends",
        type="money",
        label="Alaska Permanent Fund dividends",
    )
    form_text = embedded("Alaska Permanent Fund dividends")
    if amount is None:
        return no_value(evidence=[form_text])
    return value(amount, evidence=[form_text])


@field_rule(target="federal.source_documents.f1040s1.page_1.field_23", type="money", mode="user_entry")
def schedule1_jury_duty_pay(context):
    amount = fact(
        context,
        "jury_duty_pay",
        type="money",
        label="Jury duty pay",
        description="All jury duty pay you received.",
    )
    form_text = embedded("Jury duty pay")
    source = instruction(
        "federal.source_documents.i1040gi.section_0005",
        "Jury duty pay. Enter any jury duty pay\nand see the instructions for line 24a.",
    )
    if amount is None:
        return no_value(evidence=[form_text, source])
    return value(amount, evidence=[form_text, source])


@field_rule(target="federal.source_documents.f1040s1.page_1.field_24", type="money", mode="user_entry")
def schedule1_prizes_and_awards(context):
    amount = fact(
        context,
        "prizes_and_awards",
        type="money",
        label="Prizes and awards",
        description="Prizes and awards, other than Olympic and Paralympic medals and USOC prize money, which go on line 8m.",
    )
    form_text = embedded("Prizes and awards .")
    source = instruction(
        "federal.source_documents.i1040gi.section_0005",
        "Prizes and awards. Enter prizes and\nawards but see the instructions for\nline 8m, Olympic and Paralympic med-\nals and USOC prize money, later.",
    )
    if amount is None:
        return no_value(evidence=[form_text, source])
    return value(amount, evidence=[form_text, source])


@field_rule(target="federal.source_documents.f1040s1.page_1.field_25", type="money", mode="user_entry")
def schedule1_activity_not_for_profit_income(context):
    amount = fact(
        context,
        "activity_not_engaged_in_for_profit_income",
        type="money",
        label="Activity not engaged in for profit income",
        description="Income from an activity not engaged in for profit. See Pub. 525.",
    )
    form_text = embedded("Activity not engaged in for profit income")
    source = instruction(
        "federal.source_documents.i1040gi.section_0005",
        "Activity not engaged in for profit in-\ncome. See Pub. 525.",
    )
    if amount is None:
        return no_value(evidence=[form_text, source])
    return value(amount, evidence=[form_text, source])


@field_rule(target="federal.source_documents.f1040s1.page_1.field_26", type="money", mode="user_entry")
def schedule1_stock_options_income(context):
    amount = fact(
        context,
        "stock_options_income",
        type="money",
        label="Stock options income",
        description="Income from exercising stock options that is not otherwise reported on Form 1040 or 1040-SR, line 1h.",
    )
    form_text = embedded("Stock options")
    source = instruction(
        "federal.source_documents.i1040gi.section_0005",
        "Stock options. Enter any income from\nthe exercise of stock options not other-\nwise reported on Form 1040 or\n1040-SR, line 1h.",
    )
    if amount is None:
        return no_value(evidence=[form_text, source])
    return value(amount, evidence=[form_text, source])


@field_rule(target="federal.source_documents.f1040s1.page_1.field_27", type="money", mode="user_entry")
def schedule1_rental_of_personal_property_income(context):
    amount = fact(
        context,
        "rental_of_personal_property_income",
        type="money",
        label="Income from renting personal property for profit (not as a business)",
        description="Income from renting personal property for profit when you were not in the business of renting such property.",
    )
    form_text = embedded("Income from the rental of personal property if you engaged in the rental for\nprofit but were not in the business of renting such property")
    source = instruction(
        "federal.source_documents.i1040gi.section_0005",
        "Income from the rental of personal\nproperty if you engaged in the rental\nfor profit but were not in the business\nof renting such property.",
    )
    if amount is None:
        return no_value(evidence=[form_text, source])
    return value(amount, evidence=[form_text, source])


@field_rule(target="federal.source_documents.f1040s1.page_1.field_28", type="money", mode="user_entry")
def schedule1_olympic_paralympic_medals_and_prize_money(context):
    amount = fact(
        context,
        "olympic_paralympic_medals_and_usoc_prize_money",
        type="money",
        label="Olympic and Paralympic medals and USOC prize money",
        description="Value of Olympic and Paralympic medals and USOC prize money, generally reported in box 3 of Form 1099-MISC.",
    )
    form_text = embedded("Olympic and Paralympic medals and USOC prize money (see instructions) .")
    source = instruction(
        "federal.source_documents.i1040gi.section_0005",
        "These amounts should be re-\nported to you in box 3 of Form\n1099-MISC.",
    )
    if amount is None:
        return no_value(evidence=[form_text, source])
    return value(amount, evidence=[form_text, source])


@field_rule(target="federal.source_documents.f1040s1.page_1.field_29", type="money", mode="user_entry")
def schedule1_section_951a_inclusion(context):
    amount = fact(
        context,
        "section_951a_inclusion",
        type="money",
        label="Section 951(a) inclusion",
        description="Sum of lines 1a through 1h and line 2 of your Forms 5471, Schedule(s) I (external forms).",
    )
    form_text = embedded("Section 951(a) inclusion (see instructions) .")
    source = instruction(
        "federal.source_documents.i1040gi.section_0005",
        "Enter on line 8n the sum of any amounts\nreported on lines 1a through 1h and\nline 2 of your Forms 5471, Schedule(s)\nI.",
    )
    if amount is None:
        return no_value(evidence=[form_text, source])
    return value(amount, evidence=[form_text, source])


@field_rule(target="federal.source_documents.f1040s1.page_1.field_30", type="money", mode="user_entry")
def schedule1_section_951a_a_inclusion(context):
    amount = fact(
        context,
        "section_951a_a_inclusion",
        type="money",
        label="Section 951A(a) inclusion",
        description="Sum of Part II, line 5, from your Forms 8992 (external forms).",
    )
    form_text = embedded("Section 951A(a) inclusion (see instructions) .")
    source = instruction(
        "federal.source_documents.i1040gi.section_0005",
        "Enter on line 8o from your Forms 8992 the\nsum of any amounts reported on Part II,\nline 5.",
    )
    if amount is None:
        return no_value(evidence=[form_text, source])
    return value(amount, evidence=[form_text, source])

@field_rule(target='federal.source_documents.f1040s1.page_1.field_31', type='money', mode='user_entry')
def schedule1_section_461l_excess_business_loss_adjustment(context):
    amount = fact(context, 'section_461l_excess_business_loss_adjustment', type='money', label='Section 461(l) excess business loss adjustment')
    evidence = [embedded('Section 461(l) excess business loss adjustment .'), embedded('8p')]
    if amount is None:
        return no_value(evidence=[embedded('Section 461(l) excess business loss adjustment .'), embedded('8p')])
    return value(amount, evidence=[embedded('Section 461(l) excess business loss adjustment .'), embedded('8p')])

@field_rule(target='federal.source_documents.f1040s1.page_1.field_32', type='money', mode='user_entry')
def schedule1_taxable_distributions_from_able_account(context):
    amount = fact(context, 'taxable_distributions_from_able_account', type='money', label='Taxable distributions from an ABLE account (see instructions)')
    evidence = [embedded('Taxable distributions from an ABLE account (see instructions)'), embedded('8q')]
    if amount is None:
        return no_value(evidence=[embedded('Taxable distributions from an ABLE account (see instructions)'), embedded('8q')])
    return value(amount, evidence=[embedded('Taxable distributions from an ABLE account (see instructions)'), embedded('8q')])

@field_rule(target='federal.source_documents.f1040s1.page_1.field_33', type='money', mode='user_entry')
def schedule1_scholarship_and_fellowship_grants_not_reported_on_w2(context):
    amount = fact(context, 'scholarship_and_fellowship_grants_not_reported_on_w2', type='money', label='Scholarship and fellowship grants not reported on Form W-2')
    evidence = [embedded('Scholarship and fellowship grants not reported on Form W-2 .'), embedded('8r')]
    if amount is None:
        return no_value(evidence=[embedded('Scholarship and fellowship grants not reported on Form W-2 .'), embedded('8r')])
    return value(amount, evidence=[embedded('Scholarship and fellowship grants not reported on Form W-2 .'), embedded('8r')])

@field_rule(target='federal.source_documents.f1040s1.page_1.field_34', type='money', mode='user_entry')
def schedule1_nontaxable_medicaid_waiver_payments(context):
    amount = fact(context, 'nontaxable_medicaid_waiver_payments', type='money', label='Nontaxable amount of Medicaid waiver payments included on Form 1040, line 1a or 1d (subtracted)')
    evidence = [embedded('Nontaxable amount of Medicaid waiver payments included on Form 1040, line\n\n1a or 1d'), embedded('8s ( )')]
    if amount is None:
        return no_value(evidence=[embedded('Nontaxable amount of Medicaid waiver payments included on Form 1040, line\n\n1a or 1d'), embedded('8s ( )')])
    return value(amount, evidence=[embedded('Nontaxable amount of Medicaid waiver payments included on Form 1040, line\n\n1a or 1d'), embedded('8s ( )')])

@field_rule(target='federal.source_documents.f1040s1.page_1.field_35', type='money', mode='user_entry')
def schedule1_pension_or_annuity_from_nonqualified_deferred_comp_or_section_457_plan(context):
    amount = fact(context, 'pension_or_annuity_from_nonqualified_deferred_comp_or_section_457_plan', type='money', label='Pension or annuity from a nonqualifed deferred compensation plan or a nongovernmental section 457 plan')
    evidence = [embedded('Pension or annuity from a nonqualifed deferred compensation plan or a\nnongovernmental section 457 plan'), embedded('8t')]
    if amount is None:
        return no_value(evidence=[embedded('Pension or annuity from a nonqualifed deferred compensation plan or a\nnongovernmental section 457 plan'), embedded('8t')])
    return value(amount, evidence=[embedded('Pension or annuity from a nonqualifed deferred compensation plan or a\nnongovernmental section 457 plan'), embedded('8t')])

@field_rule(target='federal.source_documents.f1040s1.page_1.field_36', type='money', mode='user_entry')
def schedule1_wages_earned_while_incarcerated(context):
    amount = fact(context, 'wages_earned_while_incarcerated', type='money', label='Wages earned while incarcerated')
    evidence = [embedded('Wages earned while incarcerated'), embedded('8u')]
    if amount is None:
        return no_value(evidence=[embedded('Wages earned while incarcerated'), embedded('8u')])
    return value(amount, evidence=[embedded('Wages earned while incarcerated'), embedded('8u')])

@field_rule(target='federal.source_documents.f1040s1.page_1.field_37', type='money', mode='user_entry')
def schedule1_digital_assets_received_as_ordinary_income(context):
    amount = fact(context, 'digital_assets_received_as_ordinary_income', type='money', label='Digital assets received as ordinary income not reported elsewhere. See instructions')
    evidence = [embedded('Digital assets received as ordinary income not reported elsewhere. See'), embedded('instructions'), embedded('8v')]
    if amount is None:
        return no_value(evidence=[embedded('Digital assets received as ordinary income not reported elsewhere. See'), embedded('instructions'), embedded('8v')])
    return value(amount, evidence=[embedded('Digital assets received as ordinary income not reported elsewhere. See'), embedded('instructions'), embedded('8v')])

@field_rule(target='federal.source_documents.f1040s1.page_1.field_38', type='text', mode='user_entry')
def schedule1_other_income_type(context):
    entry_text = fact(context, 'other_income_type', type='text', label='Other income. List type')
    evidence = [embedded('Other income. List type and amount:')]
    if entry_text is None:
        return no_value(evidence=[embedded('Other income. List type and amount:')])
    return value(entry_text, evidence=[embedded('Other income. List type and amount:')])

@field_rule(target='federal.source_documents.f1040s1.page_1.field_39', type='money', mode='user_entry')
def schedule1_other_income_amount(context):
    amount = fact(context, 'other_income_amount', type='money', label='Other income. List amount')
    evidence = [embedded('Other income. List type and amount:'), embedded('8z')]
    if amount is None:
        return no_value(evidence=[embedded('Other income. List type and amount:'), embedded('8z')])
    return value(amount, evidence=[embedded('Other income. List type and amount:'), embedded('8z')])

@field_rule(
    target="federal.source_documents.f1040s1.page_1.field_40",
    type="money",
    mode="calculated",
    provides="total_other_income",
)
def schedule1_total_other_income(context):
    form_text = embedded("Total other income. Add lines 8a through 8z")
    subtract_note = instruction(
        "federal.source_documents.i1040gi.section_0005",
        "be subtracted from the other amounts of\nincome listed on lines 8b through 8z.",
    )
    line_8a = field(context, "federal.source_documents.f1040s1.page_1.field_16", type="money")
    line_8b = field(context, "federal.source_documents.f1040s1.page_1.field_17", type="money")
    line_8c = field(context, "federal.source_documents.f1040s1.page_1.field_18", type="money")
    line_8d = field(context, "federal.source_documents.f1040s1.page_1.field_19", type="money")
    line_8e = field(context, "federal.source_documents.f1040s1.page_1.field_20", type="money")
    line_8f = field(context, "federal.source_documents.f1040s1.page_1.field_21", type="money")
    line_8g = field(context, "federal.source_documents.f1040s1.page_1.field_22", type="money")
    line_8h = field(context, "federal.source_documents.f1040s1.page_1.field_23", type="money")
    line_8i = field(context, "federal.source_documents.f1040s1.page_1.field_24", type="money")
    line_8j = field(context, "federal.source_documents.f1040s1.page_1.field_25", type="money")
    line_8k = field(context, "federal.source_documents.f1040s1.page_1.field_26", type="money")
    line_8l = field(context, "federal.source_documents.f1040s1.page_1.field_27", type="money")
    line_8m = field(context, "federal.source_documents.f1040s1.page_1.field_28", type="money")
    line_8n = field(context, "federal.source_documents.f1040s1.page_1.field_29", type="money")
    line_8o = field(context, "federal.source_documents.f1040s1.page_1.field_30", type="money")
    line_8p = field(context, "federal.source_documents.f1040s1.page_1.field_31", type="money")
    line_8q = field(context, "federal.source_documents.f1040s1.page_1.field_32", type="money")
    line_8r = field(context, "federal.source_documents.f1040s1.page_1.field_33", type="money")
    line_8s = field(context, "federal.source_documents.f1040s1.page_1.field_34", type="money")
    line_8t = field(context, "federal.source_documents.f1040s1.page_1.field_35", type="money")
    line_8u = field(context, "federal.source_documents.f1040s1.page_1.field_36", type="money")
    line_8v = field(context, "federal.source_documents.f1040s1.page_1.field_37", type="money")
    line_8z = field(context, "federal.source_documents.f1040s1.page_1.field_39", type="money")

    any_entry = False
    positives = dollars(0)
    for amt in (line_8b, line_8c, line_8e, line_8f, line_8g, line_8h, line_8i, line_8j,
                line_8k, line_8l, line_8m, line_8n, line_8o, line_8p, line_8q, line_8r,
                line_8t, line_8u, line_8v, line_8z):
        if amt is not None:
            any_entry = True
            positives = positives + amt
    negatives = dollars(0)
    for amt in (line_8a, line_8d, line_8s):
        if amt is not None:
            any_entry = True
            negatives = negatives + abs(amt)
    if not any_entry:
        return no_value(evidence=[form_text])
    return value(positives - negatives, evidence=[form_text, subtract_note])


@field_rule(
    target="federal.source_documents.f1040s1.page_1.field_41",
    type="money",
    mode="calculated",
    provides="additional_income",
)
def schedule1_additional_income(context):
    form_text = embedded("Combine lines 1 through 7 and 9. This is your additional income. Enter here and on Form 1040,")
    line_1 = field(context, "federal.source_documents.f1040s1.page_1.field_4", type="money")
    line_2a = field(context, "federal.source_documents.f1040s1.page_1.field_5", type="money")
    line_3 = field(context, "federal.source_documents.f1040s1.page_1.field_7", type="money")
    line_4 = field(context, "federal.source_documents.f1040s1.page_1.field_10", type="money")
    line_5 = field(context, "federal.source_documents.f1040s1.page_1.field_11", type="money")
    line_6 = field(context, "federal.source_documents.f1040s1.page_1.field_12", type="money")
    line_7 = field(context, "federal.source_documents.f1040s1.page_1.field_15", type="money")
    line_9 = field(context, "federal.source_documents.f1040s1.page_1.field_40", type="money")
    any_entry = False
    total = dollars(0)
    for amt in (line_1, line_2a, line_3, line_4, line_5, line_6, line_7, line_9):
        if amt is not None:
            any_entry = True
            total = total + amt
    if not any_entry:
        return no_value(evidence=[form_text])
    return value(total, evidence=[form_text])


@field_rule(target="federal.source_documents.f1040s1.page_2.field_1", type="money", mode="user_entry")
def schedule1_educator_expenses(context):
    amount = fact(
        context,
        "educator_expenses",
        type="money",
        label="Educator expenses",
        description="Qualified educator expenses you paid in 2025 (up to $300 per eligible educator; $600 if both spouses filing jointly are eligible educators).",
    )
    form_text = embedded("Educator expenses")
    source = instruction(
        "federal.source_documents.i1040gi.section_0006",
        "If you were an eligible educator in\n2025, you can deduct on line 11 up to\n$300 of qualified expenses you paid in\n2025.",
    )
    if amount is None:
        return no_value(evidence=[form_text, source])
    fs_ed = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
        },
    )
    if fs_ed == "married_filing_jointly":
        spouse_ed = fact(
            context,
            "spouse_educator_expenses",
            type="money",
            label="Spouse's qualified educator expenses (up to $300)",
        )
        if spouse_ed is not None:
            tp_part = min(max(dollars(0), amount), dollars(300))
            sp_part = min(max(dollars(0), spouse_ed), dollars(300))
            return value(tp_part + sp_part, evidence=[form_text, source])
        both_ed = fact(
            context,
            "both_spouses_eligible_educators",
            type="boolean",
            label="Were both you and your spouse eligible educators in 2025?",
        )
        ed_cap = dollars(600) if both_ed else dollars(300)
    else:
        ed_cap = dollars(300)
    return value(min(max(dollars(0), amount), ed_cap), evidence=[form_text, source])


@field_rule(target="federal.source_documents.f1040s1.page_2.field_2", type="money", mode="user_entry")
def schedule1_certain_business_expenses_form_2106(context):
    amount = fact(
        context,
        "certain_business_expenses_reservists_performing_artists_fee_basis_gov_officials",
        type="money",
        label="Business expenses of reservists, performing artists, and fee-basis government officials (Form 2106)",
        description="Deductible amount from external Form 2106.",
    )
    form_text = embedded("Certain business expenses of reservists, performing artists, and fee-basis government officials. Attach")
    source = instruction(
        "federal.source_documents.i1040gi.section_0006",
        "Include the following deductions on\n\nline 12.",
    )
    if amount is None:
        return no_value(evidence=[form_text, source])
    return value(amount, evidence=[form_text, source])


@field_rule(target="federal.source_documents.f1040s1.page_2.field_3", type="money", mode="copied")
def schedule1_hsa_deduction(context):
    amount = semantic_value(context, "hsa_deduction_amount", type="money")
    form_text = embedded("Health savings account deduction. Attach Form 8889")
    if amount is None:
        return no_value(evidence=[form_text])
    return value(amount, evidence=[form_text])

@field_rule(target='federal.source_documents.f1040s1.page_2.field_4', type='boolean', mode='user_entry')
def schedule1_moving_expenses_storage_fees_only_checked(context):
    checked = fact(context, 'moving_expenses_armed_forces_storage_fees_only_checked', type='boolean', label='Moving expenses for members of the Armed Forces. Attach Form 3903. If claiming only storage fees (see instructions), check here')
    evidence = [embedded('Moving expenses for members of the Armed Forces. Attach Form 3903. If claiming only storage fees'), embedded('(see instructions), check here')]
    if checked is None:
        return no_value(evidence=[embedded('Moving expenses for members of the Armed Forces. Attach Form 3903. If claiming only storage fees'), embedded('(see instructions), check here')])
    return value(checked, evidence=[embedded('Moving expenses for members of the Armed Forces. Attach Form 3903. If claiming only storage fees'), embedded('(see instructions), check here')])

@field_rule(target='federal.source_documents.f1040s1.page_2.field_5', type='money', mode='user_entry')
def schedule1_moving_expenses_armed_forces(context):
    amount = fact(context, 'moving_expenses_armed_forces', type='money', label='Moving expenses for members of the Armed Forces. Attach Form 3903')
    evidence = embedded('Moving expenses for members of the Armed Forces. Attach Form 3903.')
    if amount is None:
        return no_value(evidence=[evidence])
    return value(amount, evidence=[evidence])

@field_rule(target='federal.source_documents.f1040s1.page_2.field_6', type='money', mode='copied')
def schedule1_deductible_part_of_self_employment_tax(context):
    deduction = semantic_value(context, 'deductible_part_of_self_employment_tax', type='money')
    evidence = embedded('Deductible part of self-employment tax. Attach Schedule SE')
    if deduction is None:
        return no_value(evidence=[evidence])
    return value(deduction, evidence=[evidence])

@field_rule(target='federal.source_documents.f1040s1.page_2.field_7', type='money', mode='user_entry')
def schedule1_self_employed_sep_simple_and_qualified_plans(context):
    amount = fact(context, 'self_employed_sep_simple_and_qualified_plans', type='money', label='Self-employed SEP, SIMPLE, and qualified plans')
    evidence = embedded('Self-employed SEP, SIMPLE, and qualified plans')
    if amount is None:
        return no_value(evidence=[evidence])
    return value(amount, evidence=[evidence])

@field_rule(
    target="federal.source_documents.f1040s1.page_2.field_8",
    type="money",
    mode="calculated",
    provides="self_employed_health_insurance_deduction",
)
def schedule1_self_employed_health_insurance_deduction(context):
    evidence = embedded("Self-employed health insurance deduction")
    use_7206 = fact(
        context,
        "self_employed_health_insurance_use_form_7206_or_pub_974",
        type="boolean",
        label="Do you meet an exception requiring Form 7206 or Pub. 974 for the self-employed health insurance deduction (more than one source of SE income, Form 2555, qualified long-term care insurance, or Marketplace coverage with PTC/APTC)?",
    )
    if use_7206:
        ded_7206 = fact(
            context,
            "self_employed_health_insurance_deduction_form_7206",
            type="money",
            label="Self-employed health insurance deduction figured on Form 7206 or Pub. 974",
        )
        if ded_7206 is None or ded_7206 <= dollars(0):
            return no_value(evidence=[evidence])
        return value(ded_7206, evidence=[evidence])

    line_1 = fact(
        context,
        "self_employed_health_insurance_premiums_paid",
        type="money",
        label="Eligible self-employed health insurance premiums paid in 2025 (excluding months eligible for a subsidized employer plan and nontaxable retired PSO distributions)",
    )
    if line_1 is None or line_1 <= dollars(0):
        return no_value(evidence=[evidence])

    opt_se = semantic_value(context, "self_employment_income_optional_methods_total", type="money")
    if opt_se is not None and opt_se > dollars(0):
        biz_income = opt_se
    else:
        source = choice(
            context,
            "self_employed_health_insurance_business_source",
            label="Business source under which the health insurance plan is established",
            options={
                "schedule_c": "Schedule C",
                "schedule_f": "Schedule F",
                "partner_or_scorp": "Partner or more-than-2% S-corporation shareholder",
            },
        )
        if source == "schedule_c":
            biz_income = semantic_value(context, "net_profit_or_loss", type="money", blank="zero")
        elif source == "schedule_f":
            biz_income = semantic_value(context, "net_farm_profit_or_loss", type="money", blank="zero")
        else:
            biz_income = (
                fact(
                    context,
                    "self_employed_health_insurance_business_earned_income",
                    type="money",
                    label="Net profit, partner SE earnings, or more-than-2% S-corporation shareholder Medicare wages (Form W-2, box 5) from the business under which the plan is established",
                )
                or dollars(0)
            )
    line_15 = field(context, "federal.source_documents.f1040s1.page_2.field_6", type="money", blank="zero")
    line_16 = field(context, "federal.source_documents.f1040s1.page_2.field_7", type="money", blank="zero")
    line_2 = max(dollars(0), biz_income - line_15 - line_16)
    deduction = min(line_1, line_2)
    if deduction <= dollars(0):
        return no_value(evidence=[evidence])
    return value(deduction, evidence=[evidence])

@field_rule(
    target="federal.source_documents.f1040s1.page_2.field_9",
    type="money",
    mode="user_entry",
)
def schedule1_penalty_on_early_withdrawal_of_savings(context):
    amount = fact(
        context,
        "penalty_on_early_withdrawal_of_savings",
        type="money",
        label="Penalty on early withdrawal of savings",
    )
    evidence = embedded("Penalty on early withdrawal of savings")
    if amount is None:
        return no_value(evidence=[evidence])
    return value(amount, evidence=[evidence])

@field_rule(
    target="federal.source_documents.f1040s1.page_2.field_10",
    type="money",
    mode="user_entry",
)
def schedule1_alimony_paid(context):
    amount = fact(
        context,
        "alimony_paid",
        type="money",
        label="Alimony paid",
    )
    evidence = embedded("Alimony paid")
    if amount is None:
        return no_value(evidence=[evidence])
    return value(amount, evidence=[evidence])

@field_rule(
    target="federal.source_documents.f1040s1.page_2.field_11",
    type="text",
    mode="user_entry",
)
def schedule1_alimony_paid_recipient_ssn(context):
    entry_text = fact(
        context,
        "alimony_paid_recipient_ssn",
        type="text",
        label="Recipient’s SSN",
    )
    evidence = embedded("Recipient’s SSN")
    if entry_text is None:
        return no_value(evidence=[evidence])
    return value(entry_text, evidence=[evidence])

@field_rule(
    target="federal.source_documents.f1040s1.page_2.field_12",
    type="date",
    mode="user_entry",
)
def schedule1_alimony_paid_divorce_or_separation_agreement_date(context):
    agreement_date = fact(
        context,
        "alimony_paid_divorce_or_separation_agreement_date",
        type="date",
        label="Date of original divorce or separation agreement (see instructions):",
    )
    evidence = embedded("Date of original divorce or separation agreement (see instructions):")
    if agreement_date is None:
        return no_value(evidence=[evidence])
    return value(agreement_date, evidence=[evidence])

@field_rule(target="federal.source_documents.f1040s1.page_2.field_13", type="boolean", mode="user_entry")
def schedule1_ira_mfs_lived_apart_checkbox(context):
    checked = fact(
        context,
        "ira_deduction_mfs_lived_apart_entire_year_checked",
        type="boolean",
        label="Married filing separately and lived apart from your spouse for all of 2025?",
        description="Check only if your filing status is married filing separately and you lived apart from your spouse for the entire year.",
    )
    form_text = embedded("IRA deduction. If you are married filing separately and lived apart from your spouse for the entire year")
    source = instruction(
        "federal.source_documents.i1040gi.section_0012",
        "If you are married filing separately\nand you lived apart from your spouse for\nall of 2025, check the box on line 20.",
    )
    if checked is None:
        return no_value(evidence=[form_text, source])
    return value(checked, evidence=[form_text, source])


@field_rule(
    target="federal.source_documents.f1040s1.page_2.field_14",
    type="money",
    mode="calculated",
    provides="ira_deduction",
)
def schedule1_ira_deduction_worksheet(context):
    form_text = embedded("IRA deduction.")
    total_line = instruction(
        "federal.source_documents.i1040gi.section_0013",
        "amounts on lines 12a and 12b and enter the total on Schedule 1, line 20.",
    )
    joint_total = instruction(
        "federal.source_documents.i1040gi.section_0012",
        "Enter the total IRA deduction for you\nand your spouse on line 20.",
    )
    cite_7000 = instruction("federal.source_documents.i1040gi.section_0013", "• $7,000 if under age 50 at the end of 2025.")
    cite_8000 = instruction("federal.source_documents.i1040gi.section_0013", "• $8,000 if age 50 or older at the end of 2025.")
    cite_89000 = instruction("federal.source_documents.i1040gi.section_0013", "lived apart from your spouse for all of 2025, enter $89,000.")
    cite_146000 = instruction("federal.source_documents.i1040gi.section_0013", "• Qualifying surviving spouse, enter $146,000.")
    cite_246000 = instruction("federal.source_documents.i1040gi.section_0013", "“No” on either line 1a or 1b, enter $246,000 for the person who wasn’t")
    cite_10000_mfs = instruction("federal.source_documents.i1040gi.section_0013", "2025, enter $10,000.")
    cite_line3 = instruction("federal.source_documents.i1040gi.section_0013", "Enter the amount from Form 1040 or 1040-SR,")
    cite_line4 = instruction("federal.source_documents.i1040gi.section_0013", "lines 11 through 19a, plus 23 and 25")
    cite_full_single = instruction("federal.source_documents.i1040gi.section_0013", "and the result is $10,000 or more, enter the applicable")
    cite_full_joint = instruction("federal.source_documents.i1040gi.section_0013", "and the result is $20,000 or more ($10,000 or more in the")
    cite_rate_70 = instruction("federal.source_documents.i1040gi.section_0013", "by 70% (0.70) (or by 80% (0.80) in the column for the IRA of a person who")
    cite_rate_35 = instruction("federal.source_documents.i1040gi.section_0013", "(0.35) (or by 40% (0.40) in the column for the IRA of a person")
    cite_round10 = instruction("federal.source_documents.i1040gi.section_0013", "result isn’t a multiple of $10, increase it to the next multiple of $10 (for")
    cite_min200 = instruction("federal.source_documents.i1040gi.section_0013", "example, increase $490.30 to $500). If the result is $200 or more, enter the")
    cite_caution = instruction("federal.source_documents.i1040gi.section_0013", "If married filing jointly and line 10 is less than $14,000 ($15,000 if")
    cite_caution2 = instruction("federal.source_documents.i1040gi.section_0013", "one spouse is age 50 or older at the end of 2025; $16,000 if both")
    cite_pub_ws = instruction("federal.source_documents.i1040gi.section_0013", "the worksheet in Pub. 590-A to figure your IRA deduction.")
    cite_roth = instruction(
        "federal.source_documents.i1040gi.section_0012",
        "to both a traditional IRA and a Roth IRA\nfor 2025, don’t use the IRA Deduction\nWorksheet in these instructions.",
    )
    cite_excl = instruction(
        "federal.source_documents.i1040gi.section_0012",
        "If you were covered by a retirement\nplan and you file Form 2555 or 8815, or",
    )
    cite_mfs_covered = instruction(
        "federal.source_documents.i1040gi.section_0012",
        "Married persons filing separately. If\nyou weren’t covered by a retirement\nplan but your spouse was",
    )
    cite_none = instruction(
        "federal.source_documents.i1040gi.section_0013",
        "STOP None of your IRA contributions are deductible. For details on",
    )

    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
        },
    )
    mfj = status == "married_filing_jointly"
    mfs = status == "married_filing_separately"

    contrib_tp = record(
        context,
        "traditional_ira_contributions.taxpayer",
        type="money",
        label="Traditional IRA contributions to your IRA for 2025",
        description="Contributions made, or to be made by the unextended due date, for 2025. Do not include rollovers or Roth contributions.",
    )
    contrib_tp = dollars(0) if contrib_tp is None else contrib_tp
    contrib_sp = dollars(0)
    if mfj:
        contrib_sp_in = record(
            context,
            "traditional_ira_contributions.spouse",
            type="money",
            label="Traditional IRA contributions to your spouse's IRA for 2025",
            description="Contributions made, or to be made by the unextended due date, for 2025. Do not include rollovers or Roth contributions.",
        )
        contrib_sp = dollars(0) if contrib_sp_in is None else contrib_sp_in
    if contrib_tp + contrib_sp <= dollars(0):
        return no_value(evidence=[form_text, total_line])

    if mfj:
        both_kinds = fact(
            context,
            "ira_mfj_contributed_to_traditional_and_roth",
            type="boolean",
            label="Did you or your spouse contribute to both a traditional IRA and a Roth IRA for 2025?",
        )
        if both_kinds:
            pub_amount = fact(
                context,
                "ira_deduction_from_pub_590a",
                type="money",
                label="IRA deduction figured using the Pub. 590-A worksheet",
                description="Amount figured using IRS Publication 590-A.",
            )
            if pub_amount is None:
                return no_value(evidence=[form_text, cite_roth])
            return value(round_cents(pub_amount), evidence=[form_text, cite_roth])

    covered_tp = fact(
        context,
        "covered_by_retirement_plan.taxpayer",
        type="boolean",
        label="Were you covered by a retirement plan at work or through self-employment in 2025?",
        description="For example, the 'Retirement plan' box in box 13 of your Form W-2 is checked, or you had a SEP, SIMPLE, or qualified plan.",
    )
    covered_sp = False
    if mfj or mfs:
        covered_sp = fact(
            context,
            "covered_by_retirement_plan.spouse",
            type="boolean",
            label="Was your spouse covered by a retirement plan at work or through self-employment in 2025?",
        )
    lived_apart = field(context, "federal.source_documents.f1040s1.page_2.field_13", type="boolean")
    if mfs and not covered_tp and covered_sp and not lived_apart:
        covered_tp = True
    any_covered = covered_tp or (mfj and covered_sp)

    if any_covered:
        excluded = fact(
            context,
            "ira_covered_and_files_form_2555_8815_or_excludes_adoption_benefits",
            type="boolean",
            label="Do you file Form 2555 or 8815, or exclude employer-provided adoption benefits?",
        )
        if excluded:
            pub_amount = fact(
                context,
                "ira_deduction_from_pub_590a",
                type="money",
                label="IRA deduction figured using the Pub. 590-A worksheet",
                description="Amount figured using IRS Publication 590-A.",
            )
            if pub_amount is None:
                return no_value(evidence=[form_text, cite_excl])
            return value(round_cents(pub_amount), evidence=[form_text, cite_excl])

    age50_tp = fact(
        context,
        "age_50_or_older_at_end_of_year.taxpayer",
        type="boolean",
        label="Were you age 50 or older at the end of 2025?",
    )
    age50_sp = False
    if mfj:
        age50_sp = fact(
            context,
            "age_50_or_older_at_end_of_year.spouse",
            type="boolean",
            label="Was your spouse age 50 or older at the end of 2025?",
        )
    full_tp = dollars(8000) if age50_tp else dollars(7000)
    full_sp = dollars(8000) if age50_sp else dollars(7000)
    limit_tp = full_tp
    limit_sp = full_sp

    if any_covered:
        if status in ("single", "head_of_household") or (mfs and lived_apart):
            l2_tp = dollars(89000)
            l2_sp = dollars(89000)
        elif status == "qualifying_surviving_spouse":
            l2_tp = dollars(146000)
            l2_sp = dollars(146000)
        elif mfj:
            l2_tp = dollars(146000) if covered_tp else dollars(246000)
            l2_sp = dollars(146000) if covered_sp else dollars(246000)
        else:
            l2_tp = dollars(10000)
            l2_sp = dollars(10000)

        adj_11 = field(context, "federal.source_documents.f1040s1.page_2.field_1", type="money", blank="zero")
        adj_12 = field(context, "federal.source_documents.f1040s1.page_2.field_2", type="money", blank="zero")
        adj_13 = field(context, "federal.source_documents.f1040s1.page_2.field_3", type="money", blank="zero")
        adj_14 = field(context, "federal.source_documents.f1040s1.page_2.field_5", type="money", blank="zero")
        adj_15 = field(context, "federal.source_documents.f1040s1.page_2.field_6", type="money", blank="zero")
        adj_16 = field(context, "federal.source_documents.f1040s1.page_2.field_7", type="money", blank="zero")
        adj_17 = field(context, "federal.source_documents.f1040s1.page_2.field_8", type="money", blank="zero")
        adj_18 = field(context, "federal.source_documents.f1040s1.page_2.field_9", type="money", blank="zero")
        adj_19a = field(context, "federal.source_documents.f1040s1.page_2.field_10", type="money", blank="zero")
        adj_23 = field(context, "federal.source_documents.f1040s1.page_2.field_17", type="money", blank="zero")
        adj_25 = field(context, "federal.source_documents.f1040s1.page_2.field_31", type="money", blank="zero")
        adjustments = (adj_11 + adj_12 + adj_13 + adj_14 + adj_15 + adj_16 + adj_17
                       + adj_18 + adj_19a + adj_23 + adj_25)

        earned = semantic_value(context, "total_earned_income", type="money", blank="zero")
        interest = semantic_value(context, "taxable_interest_amount", type="money")
        if interest is None:
            interest = fact(context, "taxable_interest", type="money", label="Taxable interest") or dollars(0)
        dividends = semantic_value(context, "total_ordinary_dividends_amount", type="money")
        if dividends is None:
            dividends = fact(context, "ordinary_dividends", type="money", label="Ordinary dividends") or dollars(0)
        ira_taxable = semantic_value(context, "ira_distributions_taxable_amount", type="money", blank="zero")
        pensions = semantic_value(context, "pensions_and_annuities_taxable_amount", type="money", blank="zero")
        cap_gain = semantic_value(context, "capital_gain_or_loss", type="money", blank="zero")
        sch1_line10 = field(context, "federal.source_documents.f1040s1.page_1.field_41", type="money", blank="zero")
        other_income = earned + interest + dividends + ira_taxable + pensions + cap_gain + sch1_line10

        benefits = fact(context, "social_security_benefits", type="money", label="Social security benefits")
        ss_taxable = dollars(0)
        if benefits is not None and benefits > dollars(0):
            tax_exempt = fact(context, "tax_exempt_interest", type="money", label="Tax-exempt interest")
            tax_exempt = dollars(0) if tax_exempt is None else tax_exempt
            half_benefits = benefits * 0.5
            combined = half_benefits + other_income + tax_exempt - adjustments
            if mfj:
                base = dollars(32000)
                second = dollars(12000)
            elif mfs:
                ss_lived_apart = fact(
                    context,
                    "social_security_mfs_lived_apart_entire_year_indicator",
                    type="boolean",
                    label="If you are married filing separately and lived apart from your spouse the entire year (see inst.), check here",
                )
                if ss_lived_apart:
                    base = dollars(25000)
                    second = dollars(9000)
                else:
                    base = dollars(0)
                    second = dollars(0)
            else:
                base = dollars(25000)
                second = dollars(9000)
            if combined > base:
                excess = combined - base
                over_second = max(excess - second, dollars(0))
                line_12 = min(second, excess)
                line_14 = min(half_benefits, line_12 * 0.5)
                line_16 = line_14 + over_second * 0.85
                ss_taxable = min(line_16, benefits * 0.85)

        line_3 = other_income + ss_taxable
        line_5 = line_3 - adjustments

        d_tp = l2_tp - line_5
        if d_tp <= dollars(0):
            limit_tp = dollars(0)
        else:
            if mfj and not covered_tp:
                thresh = dollars(10000)
                rate = 0.80 if age50_tp else 0.70
            elif mfj or status == "qualifying_surviving_spouse":
                thresh = dollars(20000)
                rate = 0.40 if age50_tp else 0.35
            else:
                thresh = dollars(10000)
                rate = 0.80 if age50_tp else 0.70
            if d_tp >= thresh:
                limit_tp = full_tp
            else:
                r = round_up_dollars(d_tp * rate / 10) * 10
                limit_tp = max(r, dollars(200))

        if mfj:
            d_sp = l2_sp - line_5
            if d_sp <= dollars(0):
                limit_sp = dollars(0)
            else:
                if not covered_sp:
                    thresh_sp = dollars(10000)
                    rate_sp = 0.80 if age50_sp else 0.70
                else:
                    thresh_sp = dollars(20000)
                    rate_sp = 0.40 if age50_sp else 0.35
                if d_sp >= thresh_sp:
                    limit_sp = full_sp
                else:
                    r_sp = round_up_dollars(d_sp * rate_sp / 10) * 10
                    limit_sp = max(r_sp, dollars(200))

    wages = fact(context, "wages_salaries_tips", type="money", label="Total amount from Form(s) W-2, box 1")
    wages = dollars(0) if wages is None else wages
    combat = fact(context, "nontaxable_combat_pay_election", type="money", label="Nontaxable combat pay")
    combat = dollars(0) if combat is None else combat
    alimony = field(context, "federal.source_documents.f1040s1.page_1.field_5", type="money", blank="zero")
    line_8 = wages + alimony + combat
    se_pre = semantic_value(context, "net_earnings_from_self_employment_before_adjustments", type="money")
    se_opt = semantic_value(context, "self_employment_income_optional_methods_total", type="money")
    if se_pre is not None or se_opt is not None:
        se_earnings = (se_pre if se_pre is not None else dollars(0)) + (se_opt if se_opt is not None else dollars(0))
    else:
        sched_c_net = semantic_value(context, "net_profit_or_loss", type="money", blank="zero")
        sched_f_net = semantic_value(context, "net_farm_profit_or_loss", type="money", blank="zero")
        se_earnings = sched_c_net + sched_f_net
    se_tax_ded = field(context, "federal.source_documents.f1040s1.page_2.field_6", type="money", blank="zero")
    sep_ded = field(context, "federal.source_documents.f1040s1.page_2.field_7", type="money", blank="zero")
    line_9 = max(se_earnings - se_tax_ded - sep_ded, dollars(0))
    line_10 = line_8 + line_9

    if mfj:
        if age50_tp and age50_sp:
            floor = dollars(16000)
        elif age50_tp or age50_sp:
            floor = dollars(15000)
        else:
            floor = dollars(14000)
        if line_10 < floor:
            pub_amount = fact(
                context,
                "ira_deduction_from_pub_590a",
                type="money",
                label="IRA deduction figured using the Pub. 590-A worksheet",
                description="Amount figured using IRS Publication 590-A.",
            )
            if pub_amount is None:
                return no_value(evidence=[form_text, cite_caution, cite_caution2, cite_pub_ws])
            return value(round_cents(pub_amount), evidence=[form_text, cite_caution, cite_caution2, cite_pub_ws])

    line_12a = min(limit_tp, line_10, contrib_tp)
    line_12b = dollars(0)
    if mfj:
        line_12b = min(limit_sp, line_10, contrib_sp)
    total = line_12a + line_12b

    if total <= dollars(0):
        return no_value(evidence=[form_text, cite_none, cite_line3, cite_line4])
    return value(round_cents(total), evidence=[
        form_text, total_line, joint_total, cite_7000, cite_8000, cite_89000, cite_146000,
        cite_246000, cite_10000_mfs, cite_line3, cite_line4, cite_full_single, cite_full_joint,
        cite_rate_70, cite_rate_35, cite_round10, cite_min200, cite_mfs_covered,
    ])

@field_rule(target='federal.source_documents.f1040s1.page_2.field_15', type='money', mode='calculated', provides='student_loan_interest_deduction')
def schedule1_student_loan_interest_deduction(context):
    form_text = embedded('Student loan interest deduction')
    eligibility = instruction('federal.source_documents.i1040gi.section_0014', 'You can take this deduction only if\nall of the following apply.')
    mfs_cite = instruction('federal.source_documents.i1040gi.section_0014', 'Your filing status is any status ex-')
    dependent_cite = instruction('federal.source_documents.i1040gi.section_0014', 'You, or your spouse if filing joint-')
    exception_cite = instruction('federal.source_documents.i1040gi.section_0014', 'Exception. Use Pub. 970 instead of the\nworksheet in these instructions to figure\nyour student loan interest deduction if\nyou file Form 2555 or 4563, or you ex-\nclude income from sources within Puer-\nto Rico.')
    line1_cite = instruction('federal.source_documents.i1040gi.section_0015', 'enter more than $2,500')
    line2_cite = instruction('federal.source_documents.i1040gi.section_0015', 'Enter the amount from Form 1040 or 1040-SR, line 9')
    line3_cite = instruction('federal.source_documents.i1040gi.section_0015', 'Enter the total of the amounts from Schedule 1, lines 11 through 20, and 23 and')
    line4_cite = instruction('federal.source_documents.i1040gi.section_0015', 'Subtract line 3 from line 2')
    line5a_cite = instruction('federal.source_documents.i1040gi.section_0015', 'surviving spouse—$85,000')
    line5b_cite = instruction('federal.source_documents.i1040gi.section_0015', '• Married filing jointly—$170,000')
    line6_cite = instruction('federal.source_documents.i1040gi.section_0015', 'Yes. Subtract line 5 from line 4')
    line7_cite = instruction('federal.source_documents.i1040gi.section_0015', 'Divide line 6 by $15,000 ($30,000 if married filing jointly).')
    line8_cite = instruction('federal.source_documents.i1040gi.section_0015', 'Multiply line 1 by line 7')
    line9_cite = instruction('federal.source_documents.i1040gi.section_0015', 'Student loan interest deduction. Subtract line 8 from line 1.')
    status = choice(context, 'filing_status', label='Filing status', options={'single': 'Single', 'married_filing_jointly': 'Married filing jointly', 'married_filing_separately': 'Married filing separately', 'head_of_household': 'Head of household', 'qualifying_surviving_spouse': 'Qualifying surviving spouse'})
    if status is None or status == 'married_filing_separately':
        return no_value(evidence=[form_text, eligibility, mfs_cite])
    interest_paid = record(context, 'student_loan_interest_paid', type='money', label='Interest you paid in 2025 on qualified student loans', description='Total interest paid in 2025 on qualified student loans (for example, Form 1098-E, box 1). Exclude amounts paid from tax-free QTP earnings distributions.')
    if interest_paid is None or interest_paid <= dollars(0):
        return no_value(evidence=[form_text, eligibility, line1_cite])
    claimed_you = fact(context, 'taxpayer_actually_claimed_as_dependent_by_another', type='boolean', label="Are you actually claimed as a dependent on another person's 2025 tax return (for example, your parent's return)?")
    if claimed_you:
        return no_value(evidence=[form_text, eligibility, dependent_cite])
    joint = status == 'married_filing_jointly'
    if joint:
        claimed_sp = fact(context, 'spouse_actually_claimed_as_dependent_by_another', type='boolean', label="Is your spouse actually claimed as a dependent on another person's 2025 tax return?")
        if claimed_sp:
            return no_value(evidence=[form_text, eligibility, dependent_cite])
    needs_pub = fact(context, 'student_loan_interest_requires_pub_970', type='boolean', label='Do you file Form 2555 or 4563, or exclude income from sources within Puerto Rico?')
    if needs_pub:
        pub_amount = fact(context, 'student_loan_interest_deduction_from_pub_970', type='money', label='Student loan interest deduction figured using Pub. 970', description='Deduction figured with the worksheet in external Pub. 970.')
        if pub_amount is None or pub_amount <= dollars(0):
            return no_value(evidence=[form_text, exception_cite])
        return value(pub_amount, evidence=[form_text, exception_cite])
    line1 = min(interest_paid, dollars(2500))
    line2 = semantic_value(context, 'total_income', type='money', blank='zero')
    l11 = field(context, 'federal.source_documents.f1040s1.page_2.field_1', type='money', blank='zero')
    l12 = field(context, 'federal.source_documents.f1040s1.page_2.field_2', type='money', blank='zero')
    l13 = field(context, 'federal.source_documents.f1040s1.page_2.field_3', type='money', blank='zero')
    l14 = field(context, 'federal.source_documents.f1040s1.page_2.field_5', type='money', blank='zero')
    l15 = field(context, 'federal.source_documents.f1040s1.page_2.field_6', type='money', blank='zero')
    l16 = field(context, 'federal.source_documents.f1040s1.page_2.field_7', type='money', blank='zero')
    l17 = field(context, 'federal.source_documents.f1040s1.page_2.field_8', type='money', blank='zero')
    l18 = field(context, 'federal.source_documents.f1040s1.page_2.field_9', type='money', blank='zero')
    l19a = field(context, 'federal.source_documents.f1040s1.page_2.field_10', type='money', blank='zero')
    l20 = field(context, 'federal.source_documents.f1040s1.page_2.field_14', type='money', blank='zero')
    l23 = field(context, 'federal.source_documents.f1040s1.page_2.field_17', type='money', blank='zero')
    l25 = field(context, 'federal.source_documents.f1040s1.page_2.field_31', type='money', blank='zero')
    line3 = l11 + l12 + l13 + l14 + l15 + l16 + l17 + l18 + l19a + l20 + l23 + l25
    line4 = line2 - line3
    if joint:
        line5 = dollars(170000)
        divisor = dollars(30000)
    else:
        line5 = dollars(85000)
        divisor = dollars(15000)
    evidence = [form_text, eligibility, line1_cite, line2_cite, line3_cite, line4_cite, line5a_cite, line5b_cite, line6_cite, line7_cite, line8_cite, line9_cite]
    if line4 > line5:
        line6 = line4 - line5
        line7 = line6 / divisor
        if line7 >= 1:
            line7 = 1
        line8 = round_cents(line1 * line7)
    else:
        line8 = dollars(0)
    line9 = round_cents(line1 - line8)
    if line9 <= dollars(0):
        return no_value(evidence=[form_text, eligibility, line1_cite, line2_cite, line3_cite, line4_cite, line5a_cite, line5b_cite, line6_cite, line7_cite, line8_cite, line9_cite])
    return value(line9, evidence=[form_text, eligibility, line1_cite, line2_cite, line3_cite, line4_cite, line5a_cite, line5b_cite, line6_cite, line7_cite, line8_cite, line9_cite])

@field_rule(
    target="federal.source_documents.f1040s1.page_2.field_16",
    type="text",
    mode="informational",
)
def schedule1_line_22_reserved(context):
    return None

@field_rule(
    target="federal.source_documents.f1040s1.page_2.field_17",
    type="money",
    mode="user_entry",
)
def schedule1_archer_msa_deduction(context):
    amount = fact(
        context,
        "archer_msa_deduction",
        type="money",
        label="Archer MSA deduction",
    )
    evidence = embedded("Archer MSA deduction")
    if amount is None:
        return no_value(evidence=[evidence])
    return value(amount, evidence=[evidence])

@field_rule(target='federal.source_documents.f1040s1.page_2.field_18', type='money', mode='user_entry')
def schedule1_jury_duty_pay_given_to_employer(context):
    amount = fact(context, 'jury_duty_pay_given_to_employer', type='money', label='Jury duty pay (see instructions)')
    evidence = embedded('Jury duty pay (see instructions)')
    if amount is None:
        return no_value(evidence=[evidence])
    return value(amount, evidence=[evidence])

@field_rule(target='federal.source_documents.f1040s1.page_2.field_19', type='money', mode='user_entry')
def schedule1_deductible_expenses_rental_of_personal_property(context):
    amount = fact(context, 'deductible_expenses_rental_of_personal_property_for_profit', type='money', label='Deductible expenses related to income reported on line 8l from the rental of personal property engaged in for profit')
    evidence = [embedded('b Deductible expenses related to income reported on line 8l from the rental of'), embedded('personal property engaged in for profit')]
    if amount is None:
        return no_value(evidence=[embedded('b Deductible expenses related to income reported on line 8l from the rental of'), embedded('personal property engaged in for profit')])
    return value(amount, evidence=[embedded('b Deductible expenses related to income reported on line 8l from the rental of'), embedded('personal property engaged in for profit')])

@field_rule(target='federal.source_documents.f1040s1.page_2.field_20', type='money', mode='user_entry')
def schedule1_nontaxable_olympic_medals_and_usoc_prize_money(context):
    amount = fact(context, 'nontaxable_olympic_paralympic_medals_and_usoc_prize_money', type='money', label='Nontaxable amount of the value of Olympic and Paralympic medals and USOC prize money reported on line 8m')
    evidence = [embedded('c Nontaxable amount of the value of Olympic and Paralympic medals and USOC'), embedded('prize money reported on line 8m')]
    if amount is None:
        return no_value(evidence=[embedded('c Nontaxable amount of the value of Olympic and Paralympic medals and USOC'), embedded('prize money reported on line 8m')])
    return value(amount, evidence=[embedded('c Nontaxable amount of the value of Olympic and Paralympic medals and USOC'), embedded('prize money reported on line 8m')])

@field_rule(target='federal.source_documents.f1040s1.page_2.field_21', type='money', mode='user_entry')
def schedule1_reforestation_amortization_and_expenses(context):
    amount = fact(context, 'reforestation_amortization_and_expenses', type='money', label='Reforestation amortization and expenses')
    evidence = embedded('Reforestation amortization and expenses')
    if amount is None:
        return no_value(evidence=[evidence])
    return value(amount, evidence=[evidence])

@field_rule(target='federal.source_documents.f1040s1.page_2.field_22', type='money', mode='user_entry')
def schedule1_repayment_of_supplemental_unemployment_benefits(context):
    amount = fact(context, 'repayment_of_supplemental_unemployment_benefits_trade_act_1974', type='money', label='Repayment of supplemental unemployment benefits under the Trade Act of 1974')
    evidence = [embedded('e Repayment of supplemental unemployment benefits under the Trade Act of'), embedded('1974')]
    if amount is None:
        return no_value(evidence=[embedded('e Repayment of supplemental unemployment benefits under the Trade Act of'), embedded('1974')])
    return value(amount, evidence=[embedded('e Repayment of supplemental unemployment benefits under the Trade Act of'), embedded('1974')])

@field_rule(target='federal.source_documents.f1040s1.page_2.field_23', type='money', mode='user_entry')
def schedule1_contributions_to_section_501c18d_pension_plans(context):
    amount = fact(context, 'contributions_to_section_501c18d_pension_plans', type='money', label='Contributions to section 501(c)(18)(D) pension plans')
    evidence = embedded('Contributions to section 501(c)(18)(D) pension plans')
    if amount is None:
        return no_value(evidence=[evidence])
    return value(amount, evidence=[evidence])

@field_rule(target='federal.source_documents.f1040s1.page_2.field_24', type='money', mode='user_entry')
def schedule1_contributions_by_certain_chaplains_to_section_403b_plans(context):
    amount = fact(context, 'contributions_by_certain_chaplains_to_section_403b_plans', type='money', label='Contributions by certain chaplains to section 403(b) plans')
    evidence = embedded('Contributions by certain chaplains to section 403(b) plans')
    if amount is None:
        return no_value(evidence=[evidence])
    return value(amount, evidence=[evidence])

@field_rule(target='federal.source_documents.f1040s1.page_2.field_25', type='money', mode='user_entry')
def schedule1_attorney_fees_and_court_costs_unlawful_discrimination_claims(context):
    amount = fact(context, 'attorney_fees_and_court_costs_unlawful_discrimination_claims', type='money', label='Attorney fees and court costs for actions involving certain unlawful discrimination claims (see instructions)')
    evidence = [embedded('h Attorney fees and court costs for actions involving certain unlawful'), embedded('discrimination claims (see instructions)')]
    if amount is None:
        return no_value(evidence=[embedded('h Attorney fees and court costs for actions involving certain unlawful'), embedded('discrimination claims (see instructions)')])
    return value(amount, evidence=[embedded('h Attorney fees and court costs for actions involving certain unlawful'), embedded('discrimination claims (see instructions)')])

@field_rule(target='federal.source_documents.f1040s1.page_2.field_26', type='money', mode='user_entry')
def schedule1_attorney_fees_and_court_costs_irs_whistleblower_award(context):
    amount = fact(context, 'attorney_fees_and_court_costs_irs_whistleblower_award', type='money', label='Attorney fees and court costs you paid in connection with an award from the IRS for information you provided that helped the IRS detect tax law violations')
    evidence = [embedded('Attorney fees and court costs you paid in connection with an award from the'), embedded('IRS for information you provided that helped the IRS detect tax law violations')]
    if amount is None:
        return no_value(evidence=[embedded('Attorney fees and court costs you paid in connection with an award from the'), embedded('IRS for information you provided that helped the IRS detect tax law violations')])
    return value(amount, evidence=[embedded('Attorney fees and court costs you paid in connection with an award from the'), embedded('IRS for information you provided that helped the IRS detect tax law violations')])

@field_rule(target='federal.source_documents.f1040s1.page_2.field_27', type='money', mode='user_entry')
def schedule1_housing_deduction_form_2555(context):
    amount = fact(context, 'housing_deduction_form_2555', type='money', label='Housing deduction from Form 2555')
    evidence = embedded('Housing deduction from Form 2555')
    if amount is None:
        return no_value(evidence=[evidence])
    return value(amount, evidence=[evidence])

@field_rule(target='federal.source_documents.f1040s1.page_2.field_28', type='money', mode='user_entry')
def schedule1_excess_deductions_section_67e_expenses(context):
    amount = fact(context, 'excess_deductions_section_67e_expenses_schedule_k1_form_1041', type='money', label='Excess deductions of section 67(e) expenses from Schedule K-1 (Form 1041)')
    evidence = embedded('Excess deductions of section 67(e) expenses from Schedule K-1 (Form 1041)')
    if amount is None:
        return no_value(evidence=[evidence])
    return value(amount, evidence=[evidence])

@field_rule(target='federal.source_documents.f1040s1.page_2.field_29', type='text', mode='informational')
def schedule1_other_adjustments_type(context):
    evidence = embedded('Other adjustments. List type and amount:')
    return no_value(evidence=[evidence])

@field_rule(target='federal.source_documents.f1040s1.page_2.field_30', type='money', mode='informational')
def schedule1_other_adjustments_amount(context):
    evidence = embedded('Other adjustments. List type and amount:')
    return no_value(evidence=[evidence])

@field_rule(target='federal.source_documents.f1040s1.page_2.field_31', type='money', mode='calculated', provides='total_other_adjustments')
def schedule1_total_other_adjustments_calc(context):
    evidence = embedded('Total other adjustments. Add lines 24a through 24z')
    f18 = field(context, 'federal.source_documents.f1040s1.page_2.field_18', type='money')
    f19 = field(context, 'federal.source_documents.f1040s1.page_2.field_19', type='money')
    f20 = field(context, 'federal.source_documents.f1040s1.page_2.field_20', type='money')
    f21 = field(context, 'federal.source_documents.f1040s1.page_2.field_21', type='money')
    f22 = field(context, 'federal.source_documents.f1040s1.page_2.field_22', type='money')
    f23 = field(context, 'federal.source_documents.f1040s1.page_2.field_23', type='money')
    f24 = field(context, 'federal.source_documents.f1040s1.page_2.field_24', type='money')
    f25 = field(context, 'federal.source_documents.f1040s1.page_2.field_25', type='money')
    f26 = field(context, 'federal.source_documents.f1040s1.page_2.field_26', type='money')
    f27 = field(context, 'federal.source_documents.f1040s1.page_2.field_27', type='money')
    f28 = field(context, 'federal.source_documents.f1040s1.page_2.field_28', type='money')
    if f18 is None and f19 is None and (f20 is None) and (f21 is None) and (f22 is None) and (f23 is None) and (f24 is None) and (f25 is None) and (f26 is None) and (f27 is None) and (f28 is None):
        return no_value(evidence=[evidence])
    line_24a = field(context, 'federal.source_documents.f1040s1.page_2.field_18', type='money', blank='zero')
    line_24b = field(context, 'federal.source_documents.f1040s1.page_2.field_19', type='money', blank='zero')
    line_24c = field(context, 'federal.source_documents.f1040s1.page_2.field_20', type='money', blank='zero')
    line_24d = field(context, 'federal.source_documents.f1040s1.page_2.field_21', type='money', blank='zero')
    line_24e = field(context, 'federal.source_documents.f1040s1.page_2.field_22', type='money', blank='zero')
    line_24f = field(context, 'federal.source_documents.f1040s1.page_2.field_23', type='money', blank='zero')
    line_24g = field(context, 'federal.source_documents.f1040s1.page_2.field_24', type='money', blank='zero')
    line_24h = field(context, 'federal.source_documents.f1040s1.page_2.field_25', type='money', blank='zero')
    line_24i = field(context, 'federal.source_documents.f1040s1.page_2.field_26', type='money', blank='zero')
    line_24j = field(context, 'federal.source_documents.f1040s1.page_2.field_27', type='money', blank='zero')
    line_24k = field(context, 'federal.source_documents.f1040s1.page_2.field_28', type='money', blank='zero')
    total = line_24a + line_24b + line_24c + line_24d + line_24e + line_24f + line_24g + line_24h + line_24i + line_24j + line_24k
    return value(total, evidence=[evidence])

@field_rule(target='federal.source_documents.f1040s1.page_2.field_32', type='money', mode='calculated', provides='adjustments_to_income')
def schedule1_adjustments_to_income_calc(context):
    evidence = [embedded('Add lines 11 through 23 and 25. These are your adjustments to income. Enter here and on Form'), embedded('1040, 1040-SR, or 1040-NR, line 10')]
    f1 = field(context, 'federal.source_documents.f1040s1.page_2.field_1', type='money')
    f2 = field(context, 'federal.source_documents.f1040s1.page_2.field_2', type='money')
    f3 = field(context, 'federal.source_documents.f1040s1.page_2.field_3', type='money')
    f5 = field(context, 'federal.source_documents.f1040s1.page_2.field_5', type='money')
    f6 = field(context, 'federal.source_documents.f1040s1.page_2.field_6', type='money')
    f7 = field(context, 'federal.source_documents.f1040s1.page_2.field_7', type='money')
    f8 = field(context, 'federal.source_documents.f1040s1.page_2.field_8', type='money')
    f9 = field(context, 'federal.source_documents.f1040s1.page_2.field_9', type='money')
    f10 = field(context, 'federal.source_documents.f1040s1.page_2.field_10', type='money')
    f14 = field(context, 'federal.source_documents.f1040s1.page_2.field_14', type='money')
    f15 = field(context, 'federal.source_documents.f1040s1.page_2.field_15', type='money')
    f17 = field(context, 'federal.source_documents.f1040s1.page_2.field_17', type='money')
    f31 = field(context, 'federal.source_documents.f1040s1.page_2.field_31', type='money')
    if f1 is None and f2 is None and (f3 is None) and (f5 is None) and (f6 is None) and (f7 is None) and (f8 is None) and (f9 is None) and (f10 is None) and (f14 is None) and (f15 is None) and (f17 is None) and (f31 is None):
        return no_value(evidence=[embedded('Add lines 11 through 23 and 25. These are your adjustments to income. Enter here and on Form'), embedded('1040, 1040-SR, or 1040-NR, line 10')])
    line_11 = field(context, 'federal.source_documents.f1040s1.page_2.field_1', type='money', blank='zero')
    line_12 = field(context, 'federal.source_documents.f1040s1.page_2.field_2', type='money', blank='zero')
    line_13 = field(context, 'federal.source_documents.f1040s1.page_2.field_3', type='money', blank='zero')
    line_14 = field(context, 'federal.source_documents.f1040s1.page_2.field_5', type='money', blank='zero')
    line_15 = field(context, 'federal.source_documents.f1040s1.page_2.field_6', type='money', blank='zero')
    line_16 = field(context, 'federal.source_documents.f1040s1.page_2.field_7', type='money', blank='zero')
    line_17 = field(context, 'federal.source_documents.f1040s1.page_2.field_8', type='money', blank='zero')
    line_18 = field(context, 'federal.source_documents.f1040s1.page_2.field_9', type='money', blank='zero')
    line_19a = field(context, 'federal.source_documents.f1040s1.page_2.field_10', type='money', blank='zero')
    line_20 = field(context, 'federal.source_documents.f1040s1.page_2.field_14', type='money', blank='zero')
    line_21 = field(context, 'federal.source_documents.f1040s1.page_2.field_15', type='money', blank='zero')
    line_23 = field(context, 'federal.source_documents.f1040s1.page_2.field_17', type='money', blank='zero')
    line_25 = field(context, 'federal.source_documents.f1040s1.page_2.field_31', type='money', blank='zero')
    total = line_11 + line_12 + line_13 + line_14 + line_15 + line_16 + line_17 + line_18 + line_19a + line_20 + line_21 + line_23 + line_25
    return value(total, evidence=[embedded('Add lines 11 through 23 and 25. These are your adjustments to income. Enter here and on Form'), embedded('1040, 1040-SR, or 1040-NR, line 10')])
