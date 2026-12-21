@field_rule(
    target="ca.source_documents.2025_540_es.page_1.field_1",
    type="text",
    mode="user_entry",
)
def voucher_1_fiscal_year_end_month(context):
    month = fact(
        context,
        "fiscal_year_end_month",
        type="text",
        label="Fiscal year filers, enter year ending month:",
    )
    return value(month, evidence=[embedded("Fiscal year filers, enter year ending month:")])


@field_rule(
    target="ca.source_documents.2025_540_es.page_1.field_2",
    type="text",
    mode="user_entry",
)
def voucher_1_taxpayer_first_name(context):
    first_name = fact(
        context,
        "taxpayer_first_name",
        type="text",
        label="Your first name",
    )
    return value(first_name, evidence=[embedded("Your first name")])


@field_rule(
    target="ca.source_documents.2025_540_es.page_1.field_3",
    type="text",
    mode="user_entry",
)
def voucher_1_taxpayer_middle_initial(context):
    middle_initial = fact(
        context,
        "taxpayer.middle_initial",
        type="text",
        label="Initial",
    )
    return value(middle_initial, evidence=[embedded("Initial")])


@field_rule(
    target="ca.source_documents.2025_540_es.page_1.field_4",
    type="text",
    mode="user_entry",
)
def voucher_1_taxpayer_last_name(context):
    last_name = fact(
        context,
        "taxpayer_last_name",
        type="text",
        label="Last name",
    )
    return value(last_name, evidence=[embedded("Last name")])


@field_rule(
    target="ca.source_documents.2025_540_es.page_1.field_5",
    type="text",
    mode="user_entry",
)
def voucher_1_taxpayer_ssn_or_itin(context):
    ssn_or_itin = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your SSN or ITIN",
    )
    return value(ssn_or_itin, evidence=[embedded("Your SSN or ITIN")])

@field_rule(
    target="ca.source_documents.2025_540_es.page_1.field_6",
    type="text",
    mode="user_entry",
)
def voucher_1_spouse_first_name(context):
    first_name = fact(
        context,
        "spouse_first_name.voucher_1",
        type="text",
        label="If joint payment, spouse’s/RDP’s first name",
    )
    return value(
        first_name, evidence=[embedded("If joint payment, spouse’s/RDP’s first name")]
    )


@field_rule(
    target="ca.source_documents.2025_540_es.page_1.field_7",
    type="text",
    mode="user_entry",
)
def voucher_1_spouse_middle_initial(context):
    middle_initial = fact(
        context,
        "spouse_middle_initial.voucher_1",
        type="text",
        label="Initial",
    )
    return value(middle_initial, evidence=[embedded("Initial")])


@field_rule(
    target="ca.source_documents.2025_540_es.page_1.field_8",
    type="text",
    mode="user_entry",
)
def voucher_1_spouse_last_name(context):
    last_name = fact(
        context,
        "spouse_last_name.voucher_1",
        type="text",
        label="Last name",
    )
    return value(last_name, evidence=[embedded("Last name")])


@field_rule(
    target="ca.source_documents.2025_540_es.page_1.field_9",
    type="text",
    mode="user_entry",
)
def voucher_1_spouse_ssn_or_itin(context):
    ssn_or_itin = fact(
        context,
        "spouse_ssn",
        type="text",
        label="Spouse’s/RDP’s SSN or ITIN",
    )
    return value(
        ssn_or_itin,
        evidence=[embedded("Spouse’s/RDP’s SSN"), embedded("or ITIN")],
    )


@field_rule(
    target="ca.source_documents.2025_540_es.page_1.field_10",
    type="text",
    mode="user_entry",
)
def voucher_1_taxpayer_street_address(context):
    address = fact(
        context,
        "taxpayer_street_address.voucher_1",
        type="text",
        label="Address (number and street, PO box or PMB no.)",
    )
    return value(
        address,
        evidence=[
            embedded(
                "Address (number and street) Post Office box or Private mailbox number."
            )
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540_es.page_1.field_11",
    type="text",
    mode="user_entry",
)
def voucher_1_taxpayer_apartment_number(context):
    apt = fact(
        context,
        "taxpayer_apartment_number.voucher_1",
        type="text",
        label="Apt no./ste. no.",
    )
    return value(apt, evidence=[embedded("Apt no./ste. no.")])


@field_rule(
    target="ca.source_documents.2025_540_es.page_1.field_12",
    type="text",
    mode="user_entry",
)
def voucher_1_taxpayer_city(context):
    city = fact(
        context,
        "taxpayer_city.voucher_1",
        type="text",
        label="City (If you have a foreign address, see instructions)",
    )
    return value(
        city,
        evidence=[
            embedded("City (If you have a foreign address, see instructions)."),
            instruction(
                "ca.source_documents.2025_instructions_for_form_540_es_ftb_ca_gov.section_0008",
                "If you have a foreign address, enter the information in the\n"
                "following order: City, Country, Province/Region, and Postal Code. Follow\n"
                "the country’s practice for entering the postal code. Do not abbreviate the\n"
                "country name.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_es.page_1.field_13",
    type="text",
    mode="user_entry",
)
def voucher_1_taxpayer_state(context):
    state = fact(
        context,
        "taxpayer_state.voucher_1",
        type="text",
        label="State",
    )
    return value(state, evidence=[embedded("State. Enter 2 letter abbreviation.")])


@field_rule(
    target="ca.source_documents.2025_540_es.page_1.field_14",
    type="text",
    mode="user_entry",
)
def voucher_1_taxpayer_zip_code(context):
    zip_code = fact(
        context,
        "taxpayer_zip_code.voucher_1",
        type="text",
        label="ZIP code",
    )
    return value(
        zip_code,
        evidence=[embedded("Zip code. Enter first 5 digits - last 4 digits.")],
    )


@field_rule(
    target="ca.source_documents.2025_540_es.page_1.field_15",
    type="money",
    mode="calculated",
    provides="payment_amount.voucher_1",
)
def voucher_1_payment_amount(context):
    payment_amount_embedded = embedded("Amount of payment")
    cents_embedded = embedded(". 00")
    no_payment_due_source = embedded("If no payment is due, do not mail this form.")
    purpose_source = instruction(
        "ca.source_documents.2025_instructions_for_form_540_es_ftb_ca_gov.section_0003",
        "Use Form 540-ES, Estimated Tax for Individuals, and the 2025 California Estimated\n"
        "Tax Worksheet, to determine if you owe estimated tax for 2025",
    )
    annualization_source = instruction(
        "ca.source_documents.2025_instructions_for_form_540_es_ftb_ca_gov.section_0006",
        "Annualization Option – If you do not receive your taxable income evenly during the\n"
        "year, it may be to your advantage to annualize your income. This method allows you\n"
        "to match your estimated tax payments to the actual period when you earned the\n"
        "income. You may use the annualization schedule included with the 2024 form FTB\n"
        "5805, Underpayment of Estimated Tax by Individuals and Fiduciaries.",
    )
    farmer_source = instruction(
        "ca.source_documents.2025_instructions_for_form_540_es_ftb_ca_gov.section_0006",
        "Farmers and Fishermen – If at least two-thirds of your 2024 or 2025 gross income\n"
        "is from farming or ﬁshing, you may do either of the following:\n\n"
        "Pay all of your estimated tax by January 15, 2026.\n"
        "File your tax return for 2025 on or before March 2, 2026, and pay the total tax\n"
        "due. In this case, you do not need to make estimated tax payments for 2025.",
    )
    bhst_source = instruction(
        "ca.source_documents.2025_instructions_for_form_540_es_ftb_ca_gov.section_0007",
        "If your\n"
        "taxable income or nonresident California source taxable income is more than\n"
        "$1,000,000, complete the worksheet below.\n\n"
        "A. Taxable income from Form 540, line 19, or Form 540NR, line 35\n"
        "B. Less: $(1,000,000)\n"
        "C. Subtotal\n"
        "D. Tax rate – 1%: × .01\n\n"
        "E. Behavioral Health Services Tax – Multiply line C by line D.",
    )
    section_e_overpayment_source = instruction(
        "ca.source_documents.2025_instructions_for_form_540_es_ftb_ca_gov.section_0008",
        "Be sure that the amount\n"
        "shown on line 21 of the California Estimated Tax Worksheet has been reduced by\n"
        "any overpaid tax on your 2024 tax return which you chose to apply toward your\n"
        "2025 estimated tax payment.",
    )
    worksheet_line_1_source = instruction(
        "ca.source_documents.2025_instructions_for_form_540_es_ftb_ca_gov.section_0011",
        "1. Residents: Enter your estimated 2025 California AGI. Nonresidents and part-\n"
        "year residents: Enter your estimated 2025 total AGI from all sources.",
    )
    worksheet_line_2b_source = instruction(
        "ca.source_documents.2025_instructions_for_form_540_es_ftb_ca_gov.section_0011",
        "b. If you do not plan to itemize deductions, enter the standard deduction for",
    )
    worksheet_line_3_to_8_source = instruction(
        "ca.source_documents.2025_instructions_for_form_540_es_ftb_ca_gov.section_0011",
        "3. Subtract line 2c from line 1.\n"
        "4. Tax. Figure your tax on the amount on line 3 using the 2024 tax table for Form\n"
        "540 or Form 540NR. Also, include any tax from form FTB 3800 and form FTB\n"
        "3803.\n"
        "5. Residents: Skip to line 6a. Nonresidents and part-year residents:\n"
        "a. Enter your estimated 2025 California taxable income from Schedule CA\n\n"
        "(540NR), Part IV, line 5.\n"
        "b. Compute the California Tax Rate: Tax on total taxable income from line 4\n\n"
        "÷ Total taxable income from line 3\n"
        "c. Multiply the amount on line 5a by the California Tax Rate on line 5b.\n"
        "a.\n"
        "6.\n"
        "Residents: Enter the exemption credit amount from the 2024\n"
        "instructions for Form 540.\n"
        "b. Nonresidents or part-year residents: Enter the California credit\n\n"
        "proration percentage. Divide line 5a by line 3. If more than 1, enter 1.0000.\n"
        "7. Nonresidents: California prorated exemption credits. Multiply the total\n"
        "exemption credit amount by line 6b.\n"
        "8. Residents: Subtract line 6a from line 4. Nonresidents or part-year residents:\n"
        "Subtract line 7 from line 5c.",
    )
    worksheet_line_9_to_18_source = instruction(
        "ca.source_documents.2025_instructions_for_form_540_es_ftb_ca_gov.section_0011",
        "9. Tax on accumulation distribution of trusts. See instructions for form FTB\n"
        "5870A.\n"
        "10. Add line 8 and line 9.\n"
        "11. Credits for joint custody head of household, dependent parent, senior head of\n"
        "household, and child and dependent care expenses.\n"
        "Nonresidents and part-year residents: For the child and dependent care\n"
        "expenses credit, use the amount from your 2024 Form 540NR, line 50. For the\n"
        "other credits listed on line 11, multiply the total 2024 credit amount by the\n"
        "ratio on line 6b.\n"
        "12. Subtract line 11 from line 10.\n"
        "13. Other credits (such as other state tax credit). See the 2024 instructions for\n\n"
        "Form 540 or Form 540NR.\n"
        "14. Subtract line 13 from line 12.\n"
        "15. Interest on deferred tax from installment obligations under IRC Section 453 or\n"
        "453A.\n"
        "16. Alternative Minimum Tax. See Schedule P (540 or 540NR).\n"
        "17. Behavioral Health Services Tax Worksheet, line E (in Section D of these\n"
        "instructions).\n"
        "18. 2025 Estimated Tax. Add line 14 through line 17. Enter the result, but not less\n"
        "than zero.",
    )
    worksheet_line_19_source = instruction(
        "ca.source_documents.2025_instructions_for_form_540_es_ftb_ca_gov.section_0011",
        "a.\n"
        "19.\n"
        "Multiply line 18 by 90% (.90). Farmers and ﬁshermen, multiply line 18 by\n"
        "66 2/3% (.6667).\n"
        "b. Enter the sum of line 48, line 61, and line 62 from your 2024 Form 540 or\n\n"
        "the sum of line 63, line 71, and line 72 from your 2024 Form 540NR.\n"
        "c. Enter the amount from your 2024 Form 540, line 17; or Form 540NR, line\n\n"
        "32.\n"
        "d. Is the amount on line 19c more than $150,000 ($75,000 if married/RDP\n\n"
        "ﬁling separately)?\n\n"
        "Yes. Go to line 19e.\n"
        "No. Enter the lesser of line 19a or line 19b. Skip line 19e and line 19f\n"
        "and go to line 20.\n"
        "e. Multiply 110% (1.10) by line 19b.\n\n"
        "f. Enter the lesser of line 19a or line 19e and go to line 20. (If your California\n\n"
        "AGI is equal to or greater than $1,000,000/$500,000 for married/RDP\n"
        "ﬁling separately, use line 19a.)\n"
        "Caution: Generally, if you do not prepay at least the amount on line 19d (or line\n"
        "19f if no amount on line 19d), you may owe a penalty for not paying enough\n"
        "estimated tax. To avoid a penalty, make sure your estimated tax on line 18 is as\n"
        "accurate as possible. If you prefer, you may pay 100% of your 2025 estimated\n"
        "tax (line 18).",
    )
    worksheet_line_21_source = instruction(
        "ca.source_documents.2025_instructions_for_form_540_es_ftb_ca_gov.section_0011",
        "21. Balance. Subtract line 20 from line 19d (or line 19f if no amount on line 19d). If\n"
        "less than $500 (or less than $250, if married/RDP ﬁling separately), you do not\n"
        "have to make a payment at this time.",
    )
    worksheet_line_22_source = instruction(
        "ca.source_documents.2025_instructions_for_form_540_es_ftb_ca_gov.section_0011",
        "22. Installment amount. Multiply the amount on line 21 by 30%. Enter the results\n"
        "on the 1st and 4th installments of your Forms 540-ES.",
    )

    return_form_type = choice(
        context,
        "california_return_form_type",
        label="California tax return form",
        options={
            "form_540": "Form 540",
            "form_540nr": "Form 540NR",
            "form_540_2ez": "Form 540 2EZ",
        },
    )
    if return_form_type is None:
        return no_value(evidence=[purpose_source])

    is_nonresident_or_part_year = return_form_type == "form_540nr"
    if is_nonresident_or_part_year:
        raw_filing_status = choice(
            context,
            "filing_status",
            label="Filing status",
            options={
                "single": "Single",
                "married_filing_jointly": "Married/RDP filing jointly",
                "married_filing_separately": "Married/RDP filing separately",
                "head_of_household": "Head of household",
                "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
            },
        )
    else:
        raw_filing_status = choice(
            context,
            "filing_status",
            label="Filing status",
            options={
                "single": "Single",
                "married_filing_jointly": "Married/RDP filing jointly",
                "married_filing_separately": "Married/RDP filing separately",
                "head_of_household": "Head of household",
                "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
            },
        )
    if raw_filing_status is None:
        return no_value(evidence=[worksheet_line_2b_source])

    if raw_filing_status == "single":
        lookup_status = "single"
    elif raw_filing_status == "married_filing_jointly":
        lookup_status = "married_rdp_filing_jointly"
    elif raw_filing_status == "married_filing_separately":
        lookup_status = "married_rdp_filing_separately"
    elif raw_filing_status == "head_of_household":
        lookup_status = "head_of_household"
    elif raw_filing_status == "qualifying_surviving_spouse":
        lookup_status = "qualifying_surviving_spouse_rdp"
    else:
        return no_value(evidence=[worksheet_line_2b_source])

    is_mfs = raw_filing_status == "married_filing_separately"

    nonresident_or_new_resident_no_prior_tax = fact(
        context,
        "form540es.nonresident_or_new_resident_no_2024_ca_tax",
        type="boolean",
        label="Nonresident or new California resident in 2025 with no 2024 California tax liability",
        description="Were you a nonresident or new resident of California in 2025 with no 2024 California tax liability?",
    )
    if nonresident_or_new_resident_no_prior_tax:
        return no_value(evidence=[purpose_source, no_payment_due_source])

    is_farmer_or_fisherman = fact(
        context,
        "is_farmer_or_fisherman",
        type="boolean",
        label="Qualifying farmer or fisherman",
        description="Is at least two-thirds of your 2024 or 2025 gross income from farming or fishing?",
    )
    if is_farmer_or_fisherman:
        file_by_march_2 = election(
            context,
            "form540es.farmer_fisherman_file_by_march_2_2026",
            label="File 2025 tax return and pay total tax due on or before March 2, 2026?",
            description="Qualifying farmers and fishermen who file their 2025 tax return and pay total tax due on or before March 2, 2026 do not need to make 2025 estimated tax payments.",
        )
        if file_by_march_2:
            return no_value(evidence=[farmer_source, no_payment_due_source])

    if is_nonresident_or_part_year:
        line_1 = fact(
            context,
            "form540es.estimated_2025_total_agi",
            type="money",
            label="Estimated 2025 total AGI from all sources",
        )
    else:
        line_1 = fact(
            context,
            "form540es.estimated_2025_ca_agi",
            type="money",
            label="Estimated 2025 California AGI",
        )
    if line_1 is None:
        return no_value(evidence=[worksheet_line_1_source, no_payment_due_source])

    plan_to_itemize = election(
        context,
        "form540es.plan_to_itemize_deductions",
        label="Plan to itemize deductions for 2025?",
    )
    if plan_to_itemize:
        line_2c = fact(
            context,
            "form540es.estimated_2025_itemized_deductions",
            type="money",
            label="Estimated 2025 itemized deductions",
        )
        if line_2c is None:
            line_2c = dollars(0)
    else:
        line_2c = lookup(
            context,
            "ca.form540es.standard_deduction",
            keys=[lookup_status],
            type="money",
            column="standard_deduction",
        )
        if line_2c is None:
            return no_value(evidence=[worksheet_line_2b_source])

    line_3 = max(dollars(0), line_1 - line_2c)

    line_4 = fact(
        context,
        "form540es.estimated_tax_on_line_3",
        type="money",
        label="Tax on estimated taxable income (from 2024 Form 540/540NR tax table plus form FTB 3800 and form FTB 3803)",
        description="Tax figured on worksheet line 3 using the 2024 tax table for Form 540 or Form 540NR, plus any tax from form FTB 3800 and form FTB 3803.",
    )
    if line_4 is None:
        line_4 = dollars(0)

    total_exemption_credits = fact(
        context,
        "form540es.estimated_exemption_credits",
        type="money",
        label="Total exemption credits (from 2024 Form 540 or Form 540NR instructions)",
    )
    if total_exemption_credits is None:
        total_exemption_credits = dollars(0)

    if is_nonresident_or_part_year:
        line_5a = fact(
            context,
            "form540es.estimated_2025_ca_taxable_income",
            type="money",
            label="Estimated 2025 California taxable income (Schedule CA (540NR), Part IV, line 5)",
        )
        if line_5a is None:
            line_5a = dollars(0)
        if line_3 > dollars(0):
            line_5b = round_rate(line_4 / line_3, 4)
            line_6b = min(1, round_rate(line_5a / line_3, 4))
        else:
            line_5b = 0
            line_6b = 0
        line_5c = line_5a * line_5b
        line_7 = total_exemption_credits * line_6b
        line_8 = max(dollars(0), line_5c - line_7)
        bhst_taxable_income = line_5a
    else:
        line_6b = 1
        line_8 = max(dollars(0), line_4 - total_exemption_credits)
        bhst_taxable_income = line_3

    line_9 = fact(
        context,
        "form540es.estimated_ftb_5870a_tax",
        type="money",
        label="Tax on accumulation distribution of trusts (form FTB 5870A)",
    )
    if line_9 is None:
        line_9 = dollars(0)
    line_10 = line_8 + line_9

    child_care_credit = fact(
        context,
        "form540es.estimated_child_and_dependent_care_credit",
        type="money",
        label="Child and dependent care expenses credit (2024 Form 540NR, line 50 for nonresidents/part-year)",
    )
    if child_care_credit is None:
        child_care_credit = dollars(0)
    other_line_11_credits = fact(
        context,
        "form540es.estimated_jchoh_dependent_parent_senior_hoh_credits",
        type="money",
        label="Credits for joint custody head of household, dependent parent, and senior head of household",
    )
    if other_line_11_credits is None:
        other_line_11_credits = dollars(0)
    if is_nonresident_or_part_year:
        line_11 = child_care_credit + other_line_11_credits * line_6b
    else:
        line_11 = child_care_credit + other_line_11_credits

    line_12 = max(dollars(0), line_10 - line_11)

    line_13 = fact(
        context,
        "form540es.estimated_other_credits",
        type="money",
        label="Other credits (from 2024 Form 540 or Form 540NR instructions)",
    )
    if line_13 is None:
        line_13 = dollars(0)
    line_14 = max(dollars(0), line_12 - line_13)

    line_15 = fact(
        context,
        "form540es.estimated_installment_interest",
        type="money",
        label="Interest on deferred tax from installment obligations (IRC Section 453 or 453A)",
    )
    if line_15 is None:
        line_15 = dollars(0)

    line_16 = fact(
        context,
        "form540es.estimated_alternative_minimum_tax",
        type="money",
        label="Estimated 2025 Alternative Minimum Tax (Schedule P (540 or 540NR))",
    )
    if line_16 is None:
        line_16 = dollars(0)

    if bhst_taxable_income > dollars(1000000):
        line_17 = (bhst_taxable_income - dollars(1000000)) * 0.01
    else:
        line_17 = dollars(0)

    line_18 = max(dollars(0), line_14 + line_15 + line_16 + line_17)

    if is_farmer_or_fisherman:
        line_19a = line_18 * 0.6667
    else:
        line_19a = line_18 * 0.90

    if is_nonresident_or_part_year:
        estimated_2025_ca_agi = fact(
            context,
            "form540es.estimated_2025_ca_agi",
            type="money",
            label="Estimated 2025 California AGI",
        )
        if estimated_2025_ca_agi is None:
            estimated_2025_ca_agi = dollars(0)
    else:
        estimated_2025_ca_agi = line_1

    pay_100_percent = election(
        context,
        "form540es.elect_pay_100_percent_estimated_tax",
        label="Pay 100% of 2025 estimated tax instead of the required annual payment?",
    )
    if pay_100_percent:
        required_annual_payment = line_18
    else:
        high_agi_limit = dollars(500000) if is_mfs else dollars(1000000)
        if estimated_2025_ca_agi >= high_agi_limit:
            required_annual_payment = line_19a
        else:
            line_19b = fact(
                context,
                "form540es.prior_year_2024_tax",
                type="money",
                label="2024 tax (2024 Form 540, lines 48, 61, and 62; or Form 540NR, lines 63, 71, and 72)",
            )
            if line_19b is None:
                required_annual_payment = line_19a
            elif is_farmer_or_fisherman:
                required_annual_payment = min(line_19a, line_19b)
            else:
                line_19c = fact(
                    context,
                    "form540es.prior_year_2024_ca_agi",
                    type="money",
                    label="2024 California AGI (2024 Form 540, line 17; or Form 540NR, line 32)",
                )
                if line_19c is None:
                    line_19c = dollars(0)
                prior_agi_threshold = dollars(75000) if is_mfs else dollars(150000)
                if line_19c > prior_agi_threshold:
                    line_19e = line_19b * 1.10
                    required_annual_payment = min(line_19a, line_19e)
                else:
                    required_annual_payment = min(line_19a, line_19b)

    line_20 = fact(
        context,
        "form540es.estimated_2025_ca_withholding",
        type="money",
        label="California income tax withheld and estimated to be withheld during 2025",
    )
    if line_20 is None:
        line_20 = dollars(0)

    line_21 = required_annual_payment - line_20
    min_balance_threshold = dollars(250) if is_mfs else dollars(500)
    if line_21 < min_balance_threshold:
        return no_value(evidence=[worksheet_line_21_source, no_payment_due_source])

    prior_overpayment_applied = fact(
        context,
        "form540es.prior_year_2024_overpayment_applied",
        type="money",
        label="2024 overpaid tax applied to 2025 estimated tax",
        description="Overpaid tax on your 2024 California tax return that you chose to apply toward your 2025 estimated tax payment.",
    )
    if prior_overpayment_applied is None:
        prior_overpayment_applied = dollars(0)

    net_balance = max(dollars(0), line_21 - prior_overpayment_applied)
    if net_balance <= dollars(0):
        return no_value(evidence=[section_e_overpayment_source, no_payment_due_source])

    elect_annualization = election(
        context,
        "form540es.elect_annualization_option",
        label="Use the Annualization Option for 2025 estimated tax payments?",
        description="Elect the annualization option under Section D if you do not receive your taxable income evenly during the year.",
    )
    if elect_annualization:
        annualized_payment = fact(
            context,
            "form540es.annualized_payment.voucher_1",
            type="money",
            label="1st installment annualized estimated tax payment (from 2024 form FTB 5805)",
            description="1st installment estimated tax payment figured using the annualization schedule included with the 2024 form FTB 5805, Underpayment of Estimated Tax by Individuals and Fiduciaries, reduced by any 2024 overpayment applied.",
        )
        if annualized_payment is None or annualized_payment <= dollars(0):
            return no_value(evidence=[annualization_source, no_payment_due_source])
        payment = round_dollars(annualized_payment)
        if payment <= dollars(0):
            return no_value(evidence=[annualization_source, no_payment_due_source])
        return value(
            payment,
            evidence=[annualization_source, payment_amount_embedded, cents_embedded],
        )

    if is_farmer_or_fisherman:
        return no_value(evidence=[farmer_source, no_payment_due_source])

    installment_1 = round_dollars(net_balance * 0.30)
    if installment_1 <= dollars(0):
        return no_value(evidence=[worksheet_line_22_source, no_payment_due_source])

    return value(
        installment_1,
        evidence=[
            worksheet_line_1_source,
            worksheet_line_2b_source,
            worksheet_line_3_to_8_source,
            worksheet_line_9_to_18_source,
            bhst_source,
            worksheet_line_19_source,
            worksheet_line_21_source,
            section_e_overpayment_source,
            worksheet_line_22_source,
            payment_amount_embedded,
            cents_embedded,
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540_es.page_2.field_1",
    type="text",
    mode="calculated",
    provides="fiscal_year_end_month.voucher_2",
)
def voucher_2_fiscal_year_end_month(context):
    month = field(
        context,
        "ca.source_documents.2025_540_es.page_1.field_1",
        type="text",
    )
    ev = [
        embedded("Fiscal year filers, enter year ending month:"),
        instruction(
            "ca.source_documents.2025_instructions_for_form_540_es_ftb_ca_gov.section_0008",
            "Fiscal year ﬁlers: Enter the month of your ﬁscal year end (located directly",
        ),
    ]
    if month is None:
        return no_value(evidence=ev)
    return value(month, evidence=ev)


@field_rule(
    target="ca.source_documents.2025_540_es.page_2.field_2",
    type="text",
    mode="calculated",
    provides="taxpayer_first_name.voucher_2",
)
def voucher_2_taxpayer_first_name(context):
    first_name = field(
        context, "ca.source_documents.2025_540_es.page_1.field_2", type="text"
    )
    source = embedded("Your first name")
    if first_name is None:
        return no_value(evidence=[source])
    return value(first_name, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540_es.page_2.field_3",
    type="text",
    mode="calculated",
    provides="taxpayer_middle_initial.voucher_2",
)
def voucher_2_taxpayer_middle_initial(context):
    initial = field(
        context, "ca.source_documents.2025_540_es.page_1.field_3", type="text"
    )
    source = embedded("Initial")
    if initial is None:
        return no_value(evidence=[source])
    return value(initial, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540_es.page_2.field_4",
    type="text",
    mode="calculated",
    provides="taxpayer_last_name.voucher_2",
)
def voucher_2_taxpayer_last_name(context):
    last_name = field(
        context, "ca.source_documents.2025_540_es.page_1.field_4", type="text"
    )
    source = embedded("Last name")
    if last_name is None:
        return no_value(evidence=[source])
    return value(last_name, evidence=[source])

@field_rule(
    target="ca.source_documents.2025_540_es.page_2.field_5",
    type="text",
    mode="calculated",
    provides="taxpayer_ssn_or_itin.voucher_2",
)
def voucher_2_taxpayer_ssn_or_itin(context):
    ssn = field(context, "ca.source_documents.2025_540_es.page_1.field_5", type="text")
    source = embedded("Your SSN or ITIN")
    if ssn is None:
        return no_value(evidence=[source])
    return value(ssn, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540_es.page_2.field_6",
    type="text",
    mode="calculated",
    provides="spouse_first_name.voucher_2",
)
def voucher_2_spouse_first_name(context):
    name = field(context, "ca.source_documents.2025_540_es.page_1.field_6", type="text")
    source = embedded("If joint payment, spouse’s or Registered Domestic Partner’s first name.")
    if name is None:
        return no_value(evidence=[source])
    return value(name, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540_es.page_2.field_7",
    type="text",
    mode="calculated",
    provides="spouse_middle_initial.voucher_2",
)
def voucher_2_spouse_middle_initial(context):
    initial = field(context, "ca.source_documents.2025_540_es.page_1.field_7", type="text")
    source = embedded("Middle initial.")
    if initial is None:
        return no_value(evidence=[source])
    return value(initial, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540_es.page_2.field_8",
    type="text",
    mode="calculated",
    provides="spouse_last_name.voucher_2",
)
def voucher_2_spouse_last_name(context):
    last_name = field(context, "ca.source_documents.2025_540_es.page_1.field_8", type="text")
    source = embedded("Last name.")
    if last_name is None:
        return no_value(evidence=[source])
    return value(last_name, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540_es.page_2.field_9",
    type="text",
    mode="calculated",
    provides="spouse_ssn_or_itin.voucher_2",
)
def voucher_2_spouse_ssn_or_itin(context):
    ssn = field(context, "ca.source_documents.2025_540_es.page_1.field_9", type="text")
    source = embedded("Spouse’s/RDP’s SSN or ITIN")
    if ssn is None:
        return no_value(evidence=[source])
    return value(ssn, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540_es.page_2.field_10",
    type="text",
    mode="calculated",
    provides="taxpayer_street_address.voucher_2",
)
def voucher_2_taxpayer_street_address(context):
    address = field(context, "ca.source_documents.2025_540_es.page_1.field_10", type="text")
    source = embedded("Address (number and street, PO box or PMB no.)")
    if address is None:
        return no_value(evidence=[source])
    return value(address, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540_es.page_2.field_11",
    type="text",
    mode="calculated",
    provides="taxpayer_apartment_number.voucher_2",
)
def voucher_2_taxpayer_apartment_number(context):
    apt = field(context, "ca.source_documents.2025_540_es.page_1.field_11", type="text")
    source = embedded("Apartment number or suite number.")
    if apt is None:
        return no_value(evidence=[source])
    return value(apt, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540_es.page_2.field_12",
    type="text",
    mode="calculated",
    provides="taxpayer_city.voucher_2",
)
def voucher_2_taxpayer_city(context):
    city = field(context, "ca.source_documents.2025_540_es.page_1.field_12", type="text")
    source = embedded("City (If you have a foreign address, see instructions).")
    if city is None:
        return no_value(evidence=[source])
    return value(city, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540_es.page_2.field_13",
    type="text",
    mode="calculated",
    provides="taxpayer_state.voucher_2",
)
def voucher_2_taxpayer_state(context):
    state = field(context, "ca.source_documents.2025_540_es.page_1.field_13", type="text")
    source = embedded("State. Enter 2 letter abbreviation.")
    if state is None:
        return no_value(evidence=[source])
    return value(state, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540_es.page_2.field_14",
    type="text",
    mode="calculated",
    provides="taxpayer_zip_code.voucher_2",
)
def voucher_2_taxpayer_zip_code(context):
    zip_code = field(context, "ca.source_documents.2025_540_es.page_1.field_14", type="text")
    source = embedded("Zip code. Enter first 5 digits - last 4 digits.")
    if zip_code is None:
        return no_value(evidence=[source])
    return value(zip_code, evidence=[source])

@field_rule(
    target="ca.source_documents.2025_540_es.page_2.field_15",
    type="money",
    mode="calculated",
    provides="payment_amount.voucher_2",
)
def voucher_2_payment_amount(context):
    payment_amount_embedded = embedded("Amount of payment")
    cents_embedded = embedded(". 00")
    no_payment_due_source = embedded("If no payment is due, do not mail this form.")
    purpose_source = instruction(
        "ca.source_documents.2025_instructions_for_form_540_es_ftb_ca_gov.section_0003",
        "Use Form 540-ES, Estimated Tax for Individuals, and the 2025 California Estimated\n"
        "Tax Worksheet, to determine if you owe estimated tax for 2025",
    )
    annualization_source = instruction(
        "ca.source_documents.2025_instructions_for_form_540_es_ftb_ca_gov.section_0006",
        "Annualization Option – If you do not receive your taxable income evenly during the\n"
        "year, it may be to your advantage to annualize your income. This method allows you\n"
        "to match your estimated tax payments to the actual period when you earned the\n"
        "income. You may use the annualization schedule included with the 2024 form FTB\n"
        "5805, Underpayment of Estimated Tax by Individuals and Fiduciaries.",
    )
    farmer_source = instruction(
        "ca.source_documents.2025_instructions_for_form_540_es_ftb_ca_gov.section_0006",
        "Farmers and Fishermen – If at least two-thirds of your 2024 or 2025 gross income\n"
        "is from farming or ﬁshing, you may do either of the following:\n\n"
        "Pay all of your estimated tax by January 15, 2026.\n"
        "File your tax return for 2025 on or before March 2, 2026, and pay the total tax\n"
        "due. In this case, you do not need to make estimated tax payments for 2025.",
    )
    bhst_source = instruction(
        "ca.source_documents.2025_instructions_for_form_540_es_ftb_ca_gov.section_0007",
        "If your\n"
        "taxable income or nonresident California source taxable income is more than\n"
        "$1,000,000, complete the worksheet below.\n\n"
        "A. Taxable income from Form 540, line 19, or Form 540NR, line 35\n"
        "B. Less: $(1,000,000)\n"
        "C. Subtotal\n"
        "D. Tax rate – 1%: × .01\n\n"
        "E. Behavioral Health Services Tax – Multiply line C by line D.",
    )
    section_e_overpayment_source = instruction(
        "ca.source_documents.2025_instructions_for_form_540_es_ftb_ca_gov.section_0008",
        "Be sure that the amount\n"
        "shown on line 21 of the California Estimated Tax Worksheet has been reduced by\n"
        "any overpaid tax on your 2024 tax return which you chose to apply toward your\n"
        "2025 estimated tax payment.",
    )
    worksheet_line_1_source = instruction(
        "ca.source_documents.2025_instructions_for_form_540_es_ftb_ca_gov.section_0011",
        "1. Residents: Enter your estimated 2025 California AGI. Nonresidents and part-\n"
        "year residents: Enter your estimated 2025 total AGI from all sources.",
    )
    worksheet_line_2b_source = instruction(
        "ca.source_documents.2025_instructions_for_form_540_es_ftb_ca_gov.section_0011",
        "b. If you do not plan to itemize deductions, enter the standard deduction for",
    )
    worksheet_line_3_to_8_source = instruction(
        "ca.source_documents.2025_instructions_for_form_540_es_ftb_ca_gov.section_0011",
        "3. Subtract line 2c from line 1.\n"
        "4. Tax. Figure your tax on the amount on line 3 using the 2024 tax table for Form\n"
        "540 or Form 540NR. Also, include any tax from form FTB 3800 and form FTB\n"
        "3803.\n"
        "5. Residents: Skip to line 6a. Nonresidents and part-year residents:\n"
        "a. Enter your estimated 2025 California taxable income from Schedule CA\n\n"
        "(540NR), Part IV, line 5.\n"
        "b. Compute the California Tax Rate: Tax on total taxable income from line 4\n\n"
        "÷ Total taxable income from line 3\n"
        "c. Multiply the amount on line 5a by the California Tax Rate on line 5b.\n"
        "a.\n"
        "6.\n"
        "Residents: Enter the exemption credit amount from the 2024\n"
        "instructions for Form 540.\n"
        "b. Nonresidents or part-year residents: Enter the California credit\n\n"
        "proration percentage. Divide line 5a by line 3. If more than 1, enter 1.0000.\n"
        "7. Nonresidents: California prorated exemption credits. Multiply the total\n"
        "exemption credit amount by line 6b.\n"
        "8. Residents: Subtract line 6a from line 4. Nonresidents or part-year residents:\n"
        "Subtract line 7 from line 5c.",
    )
    worksheet_line_9_to_18_source = instruction(
        "ca.source_documents.2025_instructions_for_form_540_es_ftb_ca_gov.section_0011",
        "9. Tax on accumulation distribution of trusts. See instructions for form FTB\n"
        "5870A.\n"
        "10. Add line 8 and line 9.\n"
        "11. Credits for joint custody head of household, dependent parent, senior head of\n"
        "household, and child and dependent care expenses.\n"
        "Nonresidents and part-year residents: For the child and dependent care\n"
        "expenses credit, use the amount from your 2024 Form 540NR, line 50. For the\n"
        "other credits listed on line 11, multiply the total 2024 credit amount by the\n"
        "ratio on line 6b.\n"
        "12. Subtract line 11 from line 10.\n"
        "13. Other credits (such as other state tax credit). See the 2024 instructions for\n\n"
        "Form 540 or Form 540NR.\n"
        "14. Subtract line 13 from line 12.\n"
        "15. Interest on deferred tax from installment obligations under IRC Section 453 or\n"
        "453A.\n"
        "16. Alternative Minimum Tax. See Schedule P (540 or 540NR).\n"
        "17. Behavioral Health Services Tax Worksheet, line E (in Section D of these\n"
        "instructions).\n"
        "18. 2025 Estimated Tax. Add line 14 through line 17. Enter the result, but not less\n"
        "than zero.",
    )
    worksheet_line_19_source = instruction(
        "ca.source_documents.2025_instructions_for_form_540_es_ftb_ca_gov.section_0011",
        "a.\n"
        "19.\n"
        "Multiply line 18 by 90% (.90). Farmers and ﬁshermen, multiply line 18 by\n"
        "66 2/3% (.6667).\n"
        "b. Enter the sum of line 48, line 61, and line 62 from your 2024 Form 540 or\n\n"
        "the sum of line 63, line 71, and line 72 from your 2024 Form 540NR.\n"
        "c. Enter the amount from your 2024 Form 540, line 17; or Form 540NR, line\n\n"
        "32.\n"
        "d. Is the amount on line 19c more than $150,000 ($75,000 if married/RDP\n\n"
        "ﬁling separately)?\n\n"
        "Yes. Go to line 19e.\n"
        "No. Enter the lesser of line 19a or line 19b. Skip line 19e and line 19f\n"
        "and go to line 20.\n"
        "e. Multiply 110% (1.10) by line 19b.\n\n"
        "f. Enter the lesser of line 19a or line 19e and go to line 20. (If your California\n\n"
        "AGI is equal to or greater than $1,000,000/$500,000 for married/RDP\n"
        "ﬁling separately, use line 19a.)\n"
        "Caution: Generally, if you do not prepay at least the amount on line 19d (or line\n"
        "19f if no amount on line 19d), you may owe a penalty for not paying enough\n"
        "estimated tax. To avoid a penalty, make sure your estimated tax on line 18 is as\n"
        "accurate as possible. If you prefer, you may pay 100% of your 2025 estimated\n"
        "tax (line 18).",
    )
    worksheet_line_21_source = instruction(
        "ca.source_documents.2025_instructions_for_form_540_es_ftb_ca_gov.section_0011",
        "21. Balance. Subtract line 20 from line 19d (or line 19f if no amount on line 19d). If\n"
        "less than $500 (or less than $250, if married/RDP ﬁling separately), you do not\n"
        "have to make a payment at this time.",
    )
    worksheet_line_22_source = instruction(
        "ca.source_documents.2025_instructions_for_form_540_es_ftb_ca_gov.section_0011",
        "22. Installment amount. Multiply the amount on line 21 by 30%. Enter the results\n"
        "on the 1st and 4th installments of your Forms 540-ES. Multiply the amount on\n"
        "line 21 by 40%. Enter the result on the 2nd installment of your Form 540-ES.",
    )

    return_form_type = choice(
        context,
        "california_return_form_type",
        label="California tax return form",
        options={
            "form_540": "Form 540",
            "form_540nr": "Form 540NR",
            "form_540_2ez": "Form 540 2EZ",
        },
    )
    if return_form_type is None:
        return no_value(evidence=[purpose_source])

    is_nonresident_or_part_year = return_form_type == "form_540nr"
    if is_nonresident_or_part_year:
        raw_filing_status = choice(
            context,
            "filing_status",
            label="Filing status",
            options={
                "single": "Single",
                "married_filing_jointly": "Married/RDP filing jointly",
                "married_filing_separately": "Married/RDP filing separately",
                "head_of_household": "Head of household",
                "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
            },
        )
    else:
        raw_filing_status = choice(
            context,
            "filing_status",
            label="Filing status",
            options={
                "single": "Single",
                "married_filing_jointly": "Married/RDP filing jointly",
                "married_filing_separately": "Married/RDP filing separately",
                "head_of_household": "Head of household",
                "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
            },
        )
    if raw_filing_status is None:
        return no_value(evidence=[worksheet_line_2b_source])

    if raw_filing_status == "single":
        lookup_status = "single"
    elif raw_filing_status == "married_filing_jointly":
        lookup_status = "married_rdp_filing_jointly"
    elif raw_filing_status == "married_filing_separately":
        lookup_status = "married_rdp_filing_separately"
    elif raw_filing_status == "head_of_household":
        lookup_status = "head_of_household"
    elif raw_filing_status == "qualifying_surviving_spouse":
        lookup_status = "qualifying_surviving_spouse_rdp"
    else:
        return no_value(evidence=[worksheet_line_2b_source])

    is_mfs = raw_filing_status == "married_filing_separately"

    nonresident_or_new_resident_no_prior_tax = fact(
        context,
        "form540es.nonresident_or_new_resident_no_2024_ca_tax",
        type="boolean",
        label="Nonresident or new California resident in 2025 with no 2024 California tax liability",
        description="Were you a nonresident or new resident of California in 2025 with no 2024 California tax liability?",
    )
    if nonresident_or_new_resident_no_prior_tax:
        return no_value(evidence=[purpose_source, no_payment_due_source])

    is_farmer_or_fisherman = fact(
        context,
        "is_farmer_or_fisherman",
        type="boolean",
        label="Qualifying farmer or fisherman",
        description="Is at least two-thirds of your 2024 or 2025 gross income from farming or fishing?",
    )
    if is_farmer_or_fisherman:
        file_by_march_2 = election(
            context,
            "form540es.farmer_fisherman_file_by_march_2_2026",
            label="File 2025 tax return and pay total tax due on or before March 2, 2026?",
            description="Qualifying farmers and fishermen who file their 2025 tax return and pay total tax due on or before March 2, 2026 do not need to make 2025 estimated tax payments.",
        )
        if file_by_march_2:
            return no_value(evidence=[farmer_source, no_payment_due_source])

    if is_nonresident_or_part_year:
        line_1 = fact(
            context,
            "form540es.estimated_2025_total_agi",
            type="money",
            label="Estimated 2025 total AGI from all sources",
        )
    else:
        line_1 = fact(
            context,
            "form540es.estimated_2025_ca_agi",
            type="money",
            label="Estimated 2025 California AGI",
        )
    if line_1 is None:
        return no_value(evidence=[worksheet_line_1_source, no_payment_due_source])

    plan_to_itemize = election(
        context,
        "form540es.plan_to_itemize_deductions",
        label="Plan to itemize deductions for 2025?",
    )
    if plan_to_itemize:
        line_2c = fact(
            context,
            "form540es.estimated_2025_itemized_deductions",
            type="money",
            label="Estimated 2025 itemized deductions",
        )
        if line_2c is None:
            line_2c = dollars(0)
    else:
        line_2c = lookup(
            context,
            "ca.form540es.standard_deduction",
            keys=[lookup_status],
            type="money",
            column="standard_deduction",
        )
        if line_2c is None:
            return no_value(evidence=[worksheet_line_2b_source])

    line_3 = max(dollars(0), line_1 - line_2c)

    line_4 = fact(
        context,
        "form540es.estimated_tax_on_line_3",
        type="money",
        label="Tax on estimated taxable income (from 2024 Form 540/540NR tax table plus form FTB 3800 and form FTB 3803)",
        description="Tax figured on worksheet line 3 using the 2024 tax table for Form 540 or Form 540NR, plus any tax from form FTB 3800 and form FTB 3803.",
    )
    if line_4 is None:
        line_4 = dollars(0)

    total_exemption_credits = fact(
        context,
        "form540es.estimated_exemption_credits",
        type="money",
        label="Total exemption credits (from 2024 Form 540 or Form 540NR instructions)",
    )
    if total_exemption_credits is None:
        total_exemption_credits = dollars(0)

    if is_nonresident_or_part_year:
        line_5a = fact(
            context,
            "form540es.estimated_2025_ca_taxable_income",
            type="money",
            label="Estimated 2025 California taxable income (Schedule CA (540NR), Part IV, line 5)",
        )
        if line_5a is None:
            line_5a = dollars(0)
        if line_3 > dollars(0):
            line_5b = round_rate(line_4 / line_3, 4)
            line_6b = min(1, round_rate(line_5a / line_3, 4))
        else:
            line_5b = 0
            line_6b = 0
        line_5c = line_5a * line_5b
        line_7 = total_exemption_credits * line_6b
        line_8 = max(dollars(0), line_5c - line_7)
        bhst_taxable_income = line_5a
    else:
        line_6b = 1
        line_8 = max(dollars(0), line_4 - total_exemption_credits)
        bhst_taxable_income = line_3

    line_9 = fact(
        context,
        "form540es.estimated_ftb_5870a_tax",
        type="money",
        label="Tax on accumulation distribution of trusts (form FTB 5870A)",
    )
    if line_9 is None:
        line_9 = dollars(0)
    line_10 = line_8 + line_9

    child_care_credit = fact(
        context,
        "form540es.estimated_child_and_dependent_care_credit",
        type="money",
        label="Child and dependent care expenses credit (2024 Form 540NR, line 50 for nonresidents/part-year)",
    )
    if child_care_credit is None:
        child_care_credit = dollars(0)
    other_line_11_credits = fact(
        context,
        "form540es.estimated_jchoh_dependent_parent_senior_hoh_credits",
        type="money",
        label="Credits for joint custody head of household, dependent parent, and senior head of household",
    )
    if other_line_11_credits is None:
        other_line_11_credits = dollars(0)
    if is_nonresident_or_part_year:
        line_11 = child_care_credit + other_line_11_credits * line_6b
    else:
        line_11 = child_care_credit + other_line_11_credits

    line_12 = max(dollars(0), line_10 - line_11)

    line_13 = fact(
        context,
        "form540es.estimated_other_credits",
        type="money",
        label="Other credits (from 2024 Form 540 or Form 540NR instructions)",
    )
    if line_13 is None:
        line_13 = dollars(0)
    line_14 = max(dollars(0), line_12 - line_13)

    line_15 = fact(
        context,
        "form540es.estimated_installment_interest",
        type="money",
        label="Interest on deferred tax from installment obligations (IRC Section 453 or 453A)",
    )
    if line_15 is None:
        line_15 = dollars(0)

    line_16 = fact(
        context,
        "form540es.estimated_alternative_minimum_tax",
        type="money",
        label="Estimated 2025 Alternative Minimum Tax (Schedule P (540 or 540NR))",
    )
    if line_16 is None:
        line_16 = dollars(0)

    if bhst_taxable_income > dollars(1000000):
        line_17 = (bhst_taxable_income - dollars(1000000)) * 0.01
    else:
        line_17 = dollars(0)

    line_18 = max(dollars(0), line_14 + line_15 + line_16 + line_17)

    if is_farmer_or_fisherman:
        line_19a = line_18 * 0.6667
    else:
        line_19a = line_18 * 0.90

    if is_nonresident_or_part_year:
        estimated_2025_ca_agi = fact(
            context,
            "form540es.estimated_2025_ca_agi",
            type="money",
            label="Estimated 2025 California AGI",
        )
        if estimated_2025_ca_agi is None:
            estimated_2025_ca_agi = dollars(0)
    else:
        estimated_2025_ca_agi = line_1

    pay_100_percent = election(
        context,
        "form540es.elect_pay_100_percent_estimated_tax",
        label="Pay 100% of 2025 estimated tax instead of the required annual payment?",
    )
    if pay_100_percent:
        required_annual_payment = line_18
    else:
        high_agi_limit = dollars(500000) if is_mfs else dollars(1000000)
        if estimated_2025_ca_agi >= high_agi_limit:
            required_annual_payment = line_19a
        else:
            line_19b = fact(
                context,
                "form540es.prior_year_2024_tax",
                type="money",
                label="2024 tax (2024 Form 540, lines 48, 61, and 62; or Form 540NR, lines 63, 71, and 72)",
            )
            if line_19b is None:
                required_annual_payment = line_19a
            elif is_farmer_or_fisherman:
                required_annual_payment = min(line_19a, line_19b)
            else:
                line_19c = fact(
                    context,
                    "form540es.prior_year_2024_ca_agi",
                    type="money",
                    label="2024 California AGI (2024 Form 540, line 17; or Form 540NR, line 32)",
                )
                if line_19c is None:
                    line_19c = dollars(0)
                prior_agi_threshold = dollars(75000) if is_mfs else dollars(150000)
                if line_19c > prior_agi_threshold:
                    line_19e = line_19b * 1.10
                    required_annual_payment = min(line_19a, line_19e)
                else:
                    required_annual_payment = min(line_19a, line_19b)

    line_20 = fact(
        context,
        "form540es.estimated_2025_ca_withholding",
        type="money",
        label="California income tax withheld and estimated to be withheld during 2025",
    )
    if line_20 is None:
        line_20 = dollars(0)

    line_21 = required_annual_payment - line_20
    min_balance_threshold = dollars(250) if is_mfs else dollars(500)
    if line_21 < min_balance_threshold:
        return no_value(evidence=[worksheet_line_21_source, no_payment_due_source])

    prior_overpayment_applied = fact(
        context,
        "form540es.prior_year_2024_overpayment_applied",
        type="money",
        label="2024 overpaid tax applied to 2025 estimated tax",
        description="Overpaid tax on your 2024 California tax return that you chose to apply toward your 2025 estimated tax payment.",
    )
    if prior_overpayment_applied is None:
        prior_overpayment_applied = dollars(0)

    net_balance = max(dollars(0), line_21 - prior_overpayment_applied)
    if net_balance <= dollars(0):
        return no_value(evidence=[section_e_overpayment_source, no_payment_due_source])

    elect_annualization = election(
        context,
        "form540es.elect_annualization_option",
        label="Use the Annualization Option for 2025 estimated tax payments?",
        description="Elect the annualization option under Section D if you do not receive your taxable income evenly during the year.",
    )
    if elect_annualization:
        annualized_payment = fact(
            context,
            "form540es.annualized_payment.voucher_2",
            type="money",
            label="2nd installment annualized estimated tax payment (from 2024 form FTB 5805)",
            description="2nd installment estimated tax payment figured using the annualization schedule included with the 2024 form FTB 5805, Underpayment of Estimated Tax by Individuals and Fiduciaries, reduced by any 2024 overpayment applied.",
        )
        if annualized_payment is None or annualized_payment <= dollars(0):
            return no_value(evidence=[annualization_source, no_payment_due_source])
        payment = round_dollars(annualized_payment)
        if payment <= dollars(0):
            return no_value(evidence=[annualization_source, no_payment_due_source])
        return value(
            payment,
            evidence=[annualization_source, payment_amount_embedded, cents_embedded],
        )

    if is_farmer_or_fisherman:
        return no_value(evidence=[farmer_source, no_payment_due_source])

    installment_2 = round_dollars(net_balance * 0.40)
    if installment_2 <= dollars(0):
        return no_value(evidence=[worksheet_line_22_source, no_payment_due_source])

    return value(
        installment_2,
        evidence=[
            worksheet_line_1_source,
            worksheet_line_2b_source,
            worksheet_line_3_to_8_source,
            worksheet_line_9_to_18_source,
            bhst_source,
            worksheet_line_19_source,
            worksheet_line_21_source,
            section_e_overpayment_source,
            worksheet_line_22_source,
            payment_amount_embedded,
            cents_embedded,
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_es.page_2.field_16",
    type="text",
    mode="calculated",
    provides="fiscal_year_end_month.voucher_3",
)
def voucher_3_fiscal_year_end_month(context):
    month = field(
        context, "ca.source_documents.2025_540_es.page_1.field_1", type="text"
    )
    form_source = embedded("Fiscal year filers, enter year ending month:")
    instr_source = instruction(
        "ca.source_documents.2025_instructions_for_form_540_es_ftb_ca_gov.section_0008",
        "Fiscal year ﬁlers: Enter the month of your ﬁscal year end (located directly\n"
        "below the form’s title).",
    )
    if month is None:
        return no_value(evidence=[form_source, instr_source])
    return value(month, evidence=[form_source, instr_source])


@field_rule(
    target="ca.source_documents.2025_540_es.page_2.field_17",
    type="text",
    mode="calculated",
    provides="taxpayer_first_name.voucher_3",
)
def voucher_3_taxpayer_first_name(context):
    first_name = field(
        context, "ca.source_documents.2025_540_es.page_1.field_2", type="text"
    )
    source = embedded("Your first name")
    if first_name is None:
        return no_value(evidence=[source])
    return value(first_name, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540_es.page_2.field_18",
    type="text",
    mode="calculated",
    provides="taxpayer_middle_initial.voucher_3",
)
def voucher_3_taxpayer_middle_initial(context):
    initial = field(
        context, "ca.source_documents.2025_540_es.page_1.field_3", type="text"
    )
    source = embedded("Initial")
    if initial is None:
        return no_value(evidence=[source])
    return value(initial, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540_es.page_2.field_19",
    type="text",
    mode="calculated",
    provides="taxpayer_last_name.voucher_3",
)
def voucher_3_taxpayer_last_name(context):
    last_name = field(
        context, "ca.source_documents.2025_540_es.page_1.field_4", type="text"
    )
    source = embedded("Last name")
    if last_name is None:
        return no_value(evidence=[source])
    return value(last_name, evidence=[source])

@field_rule(
    target="ca.source_documents.2025_540_es.page_2.field_20",
    type="text",
    mode="calculated",
    provides="taxpayer_ssn_or_itin.voucher_3",
)
def voucher_3_taxpayer_ssn_or_itin(context):
    ssn = field(context, "ca.source_documents.2025_540_es.page_1.field_5", type="text")
    source = embedded("Your SSN or ITIN")
    if ssn is None:
        return no_value(evidence=[source])
    return value(ssn, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540_es.page_2.field_21",
    type="text",
    mode="calculated",
    provides="spouse_first_name.voucher_3",
)
def voucher_3_spouse_first_name(context):
    name = field(context, "ca.source_documents.2025_540_es.page_1.field_6", type="text")
    source = embedded("If joint payment, spouse’s/RDP’s first name")
    if name is None:
        return no_value(evidence=[source])
    return value(name, evidence=[source])

@field_rule(target='ca.source_documents.2025_540_es.page_2.field_22', type='text', mode='calculated', provides='spouse_middle_initial.voucher_3')
def voucher_3_spouse_middle_initial(context):
    initial = field(context, 'ca.source_documents.2025_540_es.page_1.field_7', type='text')
    source = embedded('Middle initial.')
    if initial is None:
        return no_value(evidence=[source])
    return value(initial, evidence=[source])

@field_rule(target='ca.source_documents.2025_540_es.page_2.field_23', type='text', mode='calculated', provides='spouse_last_name.voucher_3')
def voucher_3_spouse_last_name(context):
    last_name = field(context, 'ca.source_documents.2025_540_es.page_1.field_8', type='text')
    source = embedded('Last name.')
    if last_name is None:
        return no_value(evidence=[source])
    return value(last_name, evidence=[source])

@field_rule(target='ca.source_documents.2025_540_es.page_2.field_24', type='text', mode='calculated', provides='spouse_ssn_or_itin.voucher_3')
def voucher_3_spouse_ssn_or_itin(context):
    ssn = field(context, 'ca.source_documents.2025_540_es.page_1.field_9', type='text')
    source = embedded('Spouse’s/RDP’s SSN or ITIN')
    if ssn is None:
        return no_value(evidence=[source])
    return value(ssn, evidence=[source])

@field_rule(target='ca.source_documents.2025_540_es.page_2.field_25', type='text', mode='calculated', provides='taxpayer_street_address.voucher_3')
def voucher_3_taxpayer_street_address(context):
    address = field(context, 'ca.source_documents.2025_540_es.page_1.field_10', type='text')
    source = embedded('Address (number and street, PO box or PMB no.)')
    if address is None:
        return no_value(evidence=[source])
    return value(address, evidence=[source])

@field_rule(target='ca.source_documents.2025_540_es.page_2.field_26', type='text', mode='calculated', provides='taxpayer_apartment_number.voucher_3')
def voucher_3_taxpayer_apartment_number(context):
    apt = field(context, 'ca.source_documents.2025_540_es.page_1.field_11', type='text')
    source = embedded('Apartment number/suite number.')
    if apt is None:
        return no_value(evidence=[source])
    return value(apt, evidence=[source])

@field_rule(target='ca.source_documents.2025_540_es.page_2.field_27', type='text', mode='calculated', provides='taxpayer_city.voucher_3')
def voucher_3_taxpayer_city(context):
    city = field(context, 'ca.source_documents.2025_540_es.page_1.field_12', type='text')
    evidence = [embedded('City (If you have a foreign address, see instructions).'), instruction('ca.source_documents.2025_instructions_for_form_540_es_ftb_ca_gov.section_0008', 'If you have a foreign address, enter the information in the\nfollowing order: City, Country, Province/Region, and Postal Code.')]
    if city is None:
        return no_value(evidence=[embedded('City (If you have a foreign address, see instructions).'), instruction('ca.source_documents.2025_instructions_for_form_540_es_ftb_ca_gov.section_0008', 'If you have a foreign address, enter the information in the\nfollowing order: City, Country, Province/Region, and Postal Code.')])
    return value(city, evidence=[embedded('City (If you have a foreign address, see instructions).'), instruction('ca.source_documents.2025_instructions_for_form_540_es_ftb_ca_gov.section_0008', 'If you have a foreign address, enter the information in the\nfollowing order: City, Country, Province/Region, and Postal Code.')])

@field_rule(target='ca.source_documents.2025_540_es.page_2.field_28', type='text', mode='calculated', provides='taxpayer_state.voucher_3')
def voucher_3_taxpayer_state(context):
    state = field(context, 'ca.source_documents.2025_540_es.page_1.field_13', type='text')
    source = embedded('State. Enter 2 letter abbreviation.')
    if state is None:
        return no_value(evidence=[source])
    return value(state, evidence=[source])

@field_rule(target='ca.source_documents.2025_540_es.page_2.field_29', type='text', mode='calculated', provides='taxpayer_zip_code.voucher_3')
def voucher_3_taxpayer_zip_code(context):
    zip_code = field(context, 'ca.source_documents.2025_540_es.page_1.field_14', type='text')
    source = embedded('Zip code. Enter first 5 digits - last 4 digits.')
    if zip_code is None:
        return no_value(evidence=[source])
    return value(zip_code, evidence=[source])

@field_rule(
    target="ca.source_documents.2025_540_es.page_2.field_30",
    type="money",
    mode="calculated",
    provides="payment_amount.voucher_3",
)
def voucher_3_payment_amount(context):
    payment_amount_embedded = embedded("Amount of payment")
    cents_embedded = embedded(". 00")
    no_payment_due_source = embedded("If no payment is due, do not mail this form.")
    purpose_source = instruction(
        "ca.source_documents.2025_instructions_for_form_540_es_ftb_ca_gov.section_0003",
        "Use Form 540-ES, Estimated Tax for Individuals, and the 2025 California Estimated\n"
        "Tax Worksheet, to determine if you owe estimated tax for 2025",
    )
    annualization_source = instruction(
        "ca.source_documents.2025_instructions_for_form_540_es_ftb_ca_gov.section_0006",
        "Annualization Option – If you do not receive your taxable income evenly during the\n"
        "year, it may be to your advantage to annualize your income. This method allows you\n"
        "to match your estimated tax payments to the actual period when you earned the\n"
        "income. You may use the annualization schedule included with the 2024 form FTB\n"
        "5805, Underpayment of Estimated Tax by Individuals and Fiduciaries.",
    )
    farmer_source = instruction(
        "ca.source_documents.2025_instructions_for_form_540_es_ftb_ca_gov.section_0006",
        "Farmers and Fishermen – If at least two-thirds of your 2024 or 2025 gross income\n"
        "is from farming or ﬁshing, you may do either of the following:\n\n"
        "Pay all of your estimated tax by January 15, 2026.\n"
        "File your tax return for 2025 on or before March 2, 2026, and pay the total tax\n"
        "due. In this case, you do not need to make estimated tax payments for 2025.",
    )
    bhst_source = instruction(
        "ca.source_documents.2025_instructions_for_form_540_es_ftb_ca_gov.section_0007",
        "If your\n"
        "taxable income or nonresident California source taxable income is more than\n"
        "$1,000,000, complete the worksheet below.\n\n"
        "A. Taxable income from Form 540, line 19, or Form 540NR, line 35\n"
        "B. Less: $(1,000,000)\n"
        "C. Subtotal\n"
        "D. Tax rate – 1%: × .01\n\n"
        "E. Behavioral Health Services Tax – Multiply line C by line D.",
    )
    section_e_overpayment_source = instruction(
        "ca.source_documents.2025_instructions_for_form_540_es_ftb_ca_gov.section_0008",
        "Be sure that the amount\n"
        "shown on line 21 of the California Estimated Tax Worksheet has been reduced by\n"
        "any overpaid tax on your 2024 tax return which you chose to apply toward your\n"
        "2025 estimated tax payment.",
    )
    worksheet_line_1_source = instruction(
        "ca.source_documents.2025_instructions_for_form_540_es_ftb_ca_gov.section_0011",
        "1. Residents: Enter your estimated 2025 California AGI. Nonresidents and part-\n"
        "year residents: Enter your estimated 2025 total AGI from all sources.",
    )
    worksheet_line_2b_source = instruction(
        "ca.source_documents.2025_instructions_for_form_540_es_ftb_ca_gov.section_0011",
        "b. If you do not plan to itemize deductions, enter the standard deduction for",
    )
    worksheet_line_3_to_8_source = instruction(
        "ca.source_documents.2025_instructions_for_form_540_es_ftb_ca_gov.section_0011",
        "3. Subtract line 2c from line 1.\n"
        "4. Tax. Figure your tax on the amount on line 3 using the 2024 tax table for Form\n"
        "540 or Form 540NR. Also, include any tax from form FTB 3800 and form FTB\n"
        "3803.\n"
        "5. Residents: Skip to line 6a. Nonresidents and part-year residents:\n"
        "a. Enter your estimated 2025 California taxable income from Schedule CA\n\n"
        "(540NR), Part IV, line 5.\n"
        "b. Compute the California Tax Rate: Tax on total taxable income from line 4\n\n"
        "÷ Total taxable income from line 3\n"
        "c. Multiply the amount on line 5a by the California Tax Rate on line 5b.\n"
        "a.\n"
        "6.\n"
        "Residents: Enter the exemption credit amount from the 2024\n"
        "instructions for Form 540.\n"
        "b. Nonresidents or part-year residents: Enter the California credit\n\n"
        "proration percentage. Divide line 5a by line 3. If more than 1, enter 1.0000.\n"
        "7. Nonresidents: California prorated exemption credits. Multiply the total\n"
        "exemption credit amount by line 6b.\n"
        "8. Residents: Subtract line 6a from line 4. Nonresidents or part-year residents:\n"
        "Subtract line 7 from line 5c.",
    )
    worksheet_line_9_to_18_source = instruction(
        "ca.source_documents.2025_instructions_for_form_540_es_ftb_ca_gov.section_0011",
        "9. Tax on accumulation distribution of trusts. See instructions for form FTB\n"
        "5870A.\n"
        "10. Add line 8 and line 9.\n"
        "11. Credits for joint custody head of household, dependent parent, senior head of\n"
        "household, and child and dependent care expenses.\n"
        "Nonresidents and part-year residents: For the child and dependent care\n"
        "expenses credit, use the amount from your 2024 Form 540NR, line 50. For the\n"
        "other credits listed on line 11, multiply the total 2024 credit amount by the\n"
        "ratio on line 6b.\n"
        "12. Subtract line 11 from line 10.\n"
        "13. Other credits (such as other state tax credit). See the 2024 instructions for\n\n"
        "Form 540 or Form 540NR.\n"
        "14. Subtract line 13 from line 12.\n"
        "15. Interest on deferred tax from installment obligations under IRC Section 453 or\n"
        "453A.\n"
        "16. Alternative Minimum Tax. See Schedule P (540 or 540NR).\n"
        "17. Behavioral Health Services Tax Worksheet, line E (in Section D of these\n"
        "instructions).\n"
        "18. 2025 Estimated Tax. Add line 14 through line 17. Enter the result, but not less\n"
        "than zero.",
    )
    worksheet_line_19_source = instruction(
        "ca.source_documents.2025_instructions_for_form_540_es_ftb_ca_gov.section_0011",
        "a.\n"
        "19.\n"
        "Multiply line 18 by 90% (.90). Farmers and ﬁshermen, multiply line 18 by\n"
        "66 2/3% (.6667).\n"
        "b. Enter the sum of line 48, line 61, and line 62 from your 2024 Form 540 or\n\n"
        "the sum of line 63, line 71, and line 72 from your 2024 Form 540NR.\n"
        "c. Enter the amount from your 2024 Form 540, line 17; or Form 540NR, line\n\n"
        "32.\n"
        "d. Is the amount on line 19c more than $150,000 ($75,000 if married/RDP\n\n"
        "ﬁling separately)?\n\n"
        "Yes. Go to line 19e.\n"
        "No. Enter the lesser of line 19a or line 19b. Skip line 19e and line 19f\n"
        "and go to line 20.\n"
        "e. Multiply 110% (1.10) by line 19b.\n\n"
        "f. Enter the lesser of line 19a or line 19e and go to line 20. (If your California\n\n"
        "AGI is equal to or greater than $1,000,000/$500,000 for married/RDP\n"
        "ﬁling separately, use line 19a.)\n"
        "Caution: Generally, if you do not prepay at least the amount on line 19d (or line\n"
        "19f if no amount on line 19d), you may owe a penalty for not paying enough\n"
        "estimated tax. To avoid a penalty, make sure your estimated tax on line 18 is as\n"
        "accurate as possible. If you prefer, you may pay 100% of your 2025 estimated\n"
        "tax (line 18).",
    )
    worksheet_line_21_source = instruction(
        "ca.source_documents.2025_instructions_for_form_540_es_ftb_ca_gov.section_0011",
        "21. Balance. Subtract line 20 from line 19d (or line 19f if no amount on line 19d). If\n"
        "less than $500 (or less than $250, if married/RDP ﬁling separately), you do not\n"
        "have to make a payment at this time.",
    )
    worksheet_line_22_source = instruction(
        "ca.source_documents.2025_instructions_for_form_540_es_ftb_ca_gov.section_0011",
        "22. Installment amount. Multiply the amount on line 21 by 30%. Enter the results\n"
        "on the 1st and 4th installments of your Forms 540-ES. Multiply the amount on\n"
        "line 21 by 40%. Enter the result on the 2nd installment of your Form 540-ES.\n"
        "There is not a required 3rd installment payment. If you will earn your income\n"
        "at an uneven rate during the year, see Annualization Option in the instructions\n"
        "under Section D.",
    )

    return_form_type = choice(
        context,
        "california_return_form_type",
        label="California tax return form",
        options={
            "form_540": "Form 540",
            "form_540nr": "Form 540NR",
            "form_540_2ez": "Form 540 2EZ",
        },
    )
    if return_form_type is None:
        return no_value(evidence=[purpose_source])

    is_nonresident_or_part_year = return_form_type == "form_540nr"
    if is_nonresident_or_part_year:
        raw_filing_status = choice(
            context,
            "filing_status",
            label="Filing status",
            options={
                "single": "Single",
                "married_filing_jointly": "Married/RDP filing jointly",
                "married_filing_separately": "Married/RDP filing separately",
                "head_of_household": "Head of household",
                "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
            },
        )
    else:
        raw_filing_status = choice(
            context,
            "filing_status",
            label="Filing status",
            options={
                "single": "Single",
                "married_filing_jointly": "Married/RDP filing jointly",
                "married_filing_separately": "Married/RDP filing separately",
                "head_of_household": "Head of household",
                "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
            },
        )
    if raw_filing_status is None:
        return no_value(evidence=[worksheet_line_2b_source])

    if raw_filing_status == "single":
        lookup_status = "single"
    elif raw_filing_status == "married_filing_jointly":
        lookup_status = "married_rdp_filing_jointly"
    elif raw_filing_status == "married_filing_separately":
        lookup_status = "married_rdp_filing_separately"
    elif raw_filing_status == "head_of_household":
        lookup_status = "head_of_household"
    elif raw_filing_status == "qualifying_surviving_spouse":
        lookup_status = "qualifying_surviving_spouse_rdp"
    else:
        return no_value(evidence=[worksheet_line_2b_source])

    is_mfs = raw_filing_status == "married_filing_separately"

    nonresident_or_new_resident_no_prior_tax = fact(
        context,
        "form540es.nonresident_or_new_resident_no_2024_ca_tax",
        type="boolean",
        label="Nonresident or new California resident in 2025 with no 2024 California tax liability",
        description="Were you a nonresident or new resident of California in 2025 with no 2024 California tax liability?",
    )
    if nonresident_or_new_resident_no_prior_tax:
        return no_value(evidence=[purpose_source, no_payment_due_source])

    is_farmer_or_fisherman = fact(
        context,
        "is_farmer_or_fisherman",
        type="boolean",
        label="Qualifying farmer or fisherman",
        description="Is at least two-thirds of your 2024 or 2025 gross income from farming or fishing?",
    )
    if is_farmer_or_fisherman:
        file_by_march_2 = election(
            context,
            "form540es.farmer_fisherman_file_by_march_2_2026",
            label="File 2025 tax return and pay total tax due on or before March 2, 2026?",
            description="Qualifying farmers and fishermen who file their 2025 tax return and pay total tax due on or before March 2, 2026 do not need to make 2025 estimated tax payments.",
        )
        if file_by_march_2:
            return no_value(evidence=[farmer_source, no_payment_due_source])

    if is_nonresident_or_part_year:
        line_1 = fact(
            context,
            "form540es.estimated_2025_total_agi",
            type="money",
            label="Estimated 2025 total AGI from all sources",
        )
    else:
        line_1 = fact(
            context,
            "form540es.estimated_2025_ca_agi",
            type="money",
            label="Estimated 2025 California AGI",
        )
    if line_1 is None:
        return no_value(evidence=[worksheet_line_1_source, no_payment_due_source])

    plan_to_itemize = election(
        context,
        "form540es.plan_to_itemize_deductions",
        label="Plan to itemize deductions for 2025?",
    )
    if plan_to_itemize:
        line_2c = fact(
            context,
            "form540es.estimated_2025_itemized_deductions",
            type="money",
            label="Estimated 2025 itemized deductions",
        )
        if line_2c is None:
            line_2c = dollars(0)
    else:
        line_2c = lookup(
            context,
            "ca.form540es.standard_deduction",
            keys=[lookup_status],
            type="money",
            column="standard_deduction",
        )
        if line_2c is None:
            return no_value(evidence=[worksheet_line_2b_source])

    line_3 = max(dollars(0), line_1 - line_2c)

    line_4 = fact(
        context,
        "form540es.estimated_tax_on_line_3",
        type="money",
        label="Tax on estimated taxable income (from 2024 Form 540/540NR tax table plus form FTB 3800 and form FTB 3803)",
        description="Tax figured on worksheet line 3 using the 2024 tax table for Form 540 or Form 540NR, plus any tax from form FTB 3800 and form FTB 3803.",
    )
    if line_4 is None:
        line_4 = dollars(0)

    total_exemption_credits = fact(
        context,
        "form540es.estimated_exemption_credits",
        type="money",
        label="Total exemption credits (from 2024 Form 540 or Form 540NR instructions)",
    )
    if total_exemption_credits is None:
        total_exemption_credits = dollars(0)

    if is_nonresident_or_part_year:
        line_5a = fact(
            context,
            "form540es.estimated_2025_ca_taxable_income",
            type="money",
            label="Estimated 2025 California taxable income (Schedule CA (540NR), Part IV, line 5)",
        )
        if line_5a is None:
            line_5a = dollars(0)
        if line_3 > dollars(0):
            line_5b = round_rate(line_4 / line_3, 4)
            line_6b = min(1, round_rate(line_5a / line_3, 4))
        else:
            line_5b = 0
            line_6b = 0
        line_5c = line_5a * line_5b
        line_7 = total_exemption_credits * line_6b
        line_8 = max(dollars(0), line_5c - line_7)
        bhst_taxable_income = line_5a
    else:
        line_6b = 1
        line_8 = max(dollars(0), line_4 - total_exemption_credits)
        bhst_taxable_income = line_3

    line_9 = fact(
        context,
        "form540es.estimated_ftb_5870a_tax",
        type="money",
        label="Tax on accumulation distribution of trusts (form FTB 5870A)",
    )
    if line_9 is None:
        line_9 = dollars(0)
    line_10 = line_8 + line_9

    child_care_credit = fact(
        context,
        "form540es.estimated_child_and_dependent_care_credit",
        type="money",
        label="Child and dependent care expenses credit (2024 Form 540NR, line 50 for nonresidents/part-year)",
    )
    if child_care_credit is None:
        child_care_credit = dollars(0)
    other_line_11_credits = fact(
        context,
        "form540es.estimated_jchoh_dependent_parent_senior_hoh_credits",
        type="money",
        label="Credits for joint custody head of household, dependent parent, and senior head of household",
    )
    if other_line_11_credits is None:
        other_line_11_credits = dollars(0)
    if is_nonresident_or_part_year:
        line_11 = child_care_credit + other_line_11_credits * line_6b
    else:
        line_11 = child_care_credit + other_line_11_credits

    line_12 = max(dollars(0), line_10 - line_11)

    line_13 = fact(
        context,
        "form540es.estimated_other_credits",
        type="money",
        label="Other credits (from 2024 Form 540 or Form 540NR instructions)",
    )
    if line_13 is None:
        line_13 = dollars(0)
    line_14 = max(dollars(0), line_12 - line_13)

    line_15 = fact(
        context,
        "form540es.estimated_installment_interest",
        type="money",
        label="Interest on deferred tax from installment obligations (IRC Section 453 or 453A)",
    )
    if line_15 is None:
        line_15 = dollars(0)

    line_16 = fact(
        context,
        "form540es.estimated_alternative_minimum_tax",
        type="money",
        label="Estimated 2025 Alternative Minimum Tax (Schedule P (540 or 540NR))",
    )
    if line_16 is None:
        line_16 = dollars(0)

    if bhst_taxable_income > dollars(1000000):
        line_17 = (bhst_taxable_income - dollars(1000000)) * 0.01
    else:
        line_17 = dollars(0)

    line_18 = max(dollars(0), line_14 + line_15 + line_16 + line_17)

    if is_farmer_or_fisherman:
        line_19a = line_18 * 0.6667
    else:
        line_19a = line_18 * 0.90

    if is_nonresident_or_part_year:
        estimated_2025_ca_agi = fact(
            context,
            "form540es.estimated_2025_ca_agi",
            type="money",
            label="Estimated 2025 California AGI",
        )
        if estimated_2025_ca_agi is None:
            estimated_2025_ca_agi = dollars(0)
    else:
        estimated_2025_ca_agi = line_1

    pay_100_percent = election(
        context,
        "form540es.elect_pay_100_percent_estimated_tax",
        label="Pay 100% of 2025 estimated tax instead of the required annual payment?",
    )
    if pay_100_percent:
        required_annual_payment = line_18
    else:
        high_agi_limit = dollars(500000) if is_mfs else dollars(1000000)
        if estimated_2025_ca_agi >= high_agi_limit:
            required_annual_payment = line_19a
        else:
            line_19b = fact(
                context,
                "form540es.prior_year_2024_tax",
                type="money",
                label="2024 tax (2024 Form 540, lines 48, 61, and 62; or Form 540NR, lines 63, 71, and 72)",
            )
            if line_19b is None:
                required_annual_payment = line_19a
            elif is_farmer_or_fisherman:
                required_annual_payment = min(line_19a, line_19b)
            else:
                line_19c = fact(
                    context,
                    "form540es.prior_year_2024_ca_agi",
                    type="money",
                    label="2024 California AGI (2024 Form 540, line 17; or Form 540NR, line 32)",
                )
                if line_19c is None:
                    line_19c = dollars(0)
                prior_agi_threshold = dollars(75000) if is_mfs else dollars(150000)
                if line_19c > prior_agi_threshold:
                    line_19e = line_19b * 1.10
                    required_annual_payment = min(line_19a, line_19e)
                else:
                    required_annual_payment = min(line_19a, line_19b)

    line_20 = fact(
        context,
        "form540es.estimated_2025_ca_withholding",
        type="money",
        label="California income tax withheld and estimated to be withheld during 2025",
    )
    if line_20 is None:
        line_20 = dollars(0)

    line_21 = required_annual_payment - line_20
    min_balance_threshold = dollars(250) if is_mfs else dollars(500)
    if line_21 < min_balance_threshold:
        return no_value(
            evidence=[
                worksheet_line_1_source,
                worksheet_line_2b_source,
                worksheet_line_3_to_8_source,
                worksheet_line_9_to_18_source,
                bhst_source,
                worksheet_line_19_source,
                worksheet_line_21_source,
                no_payment_due_source,
            ]
        )

    prior_overpayment_applied = fact(
        context,
        "form540es.prior_year_2024_overpayment_applied",
        type="money",
        label="2024 overpaid tax applied to 2025 estimated tax",
        description="Overpaid tax on your 2024 California tax return that you chose to apply toward your 2025 estimated tax payment.",
    )
    if prior_overpayment_applied is None:
        prior_overpayment_applied = dollars(0)

    net_balance = max(dollars(0), line_21 - prior_overpayment_applied)
    if net_balance <= dollars(0):
        return no_value(
            evidence=[
                worksheet_line_1_source,
                worksheet_line_2b_source,
                worksheet_line_3_to_8_source,
                worksheet_line_9_to_18_source,
                bhst_source,
                worksheet_line_19_source,
                worksheet_line_21_source,
                section_e_overpayment_source,
                no_payment_due_source,
            ]
        )

    elect_annualization = election(
        context,
        "form540es.elect_annualization_option",
        label="Use the Annualization Option for 2025 estimated tax payments?",
        description="Elect the annualization option under Section D if you do not receive your taxable income evenly during the year.",
    )
    if elect_annualization:
        annualized_payment = fact(
            context,
            "form540es.annualized_payment.voucher_3",
            type="money",
            label="3rd installment annualized estimated tax payment (from 2024 form FTB 5805)",
            description="3rd installment estimated tax payment figured using the annualization schedule included with the 2024 form FTB 5805, Underpayment of Estimated Tax by Individuals and Fiduciaries, reduced by any 2024 overpayment applied.",
        )
        if annualized_payment is None or annualized_payment <= dollars(0):
            return no_value(
                evidence=[
                    worksheet_line_1_source,
                    worksheet_line_2b_source,
                    worksheet_line_3_to_8_source,
                    worksheet_line_9_to_18_source,
                    bhst_source,
                    worksheet_line_19_source,
                    worksheet_line_21_source,
                    section_e_overpayment_source,
                    worksheet_line_22_source,
                    annualization_source,
                    no_payment_due_source,
                ]
            )
        payment = round_dollars(annualized_payment)
        if payment <= dollars(0):
            return no_value(
                evidence=[
                    worksheet_line_1_source,
                    worksheet_line_2b_source,
                    worksheet_line_3_to_8_source,
                    worksheet_line_9_to_18_source,
                    bhst_source,
                    worksheet_line_19_source,
                    worksheet_line_21_source,
                    section_e_overpayment_source,
                    worksheet_line_22_source,
                    annualization_source,
                    no_payment_due_source,
                ]
            )
        return value(
            payment,
            evidence=[
                worksheet_line_1_source,
                worksheet_line_2b_source,
                worksheet_line_3_to_8_source,
                worksheet_line_9_to_18_source,
                bhst_source,
                worksheet_line_19_source,
                worksheet_line_21_source,
                section_e_overpayment_source,
                worksheet_line_22_source,
                annualization_source,
                payment_amount_embedded,
                cents_embedded,
            ],
        )

    if is_farmer_or_fisherman:
        return no_value(
            evidence=[
                worksheet_line_1_source,
                worksheet_line_2b_source,
                worksheet_line_3_to_8_source,
                worksheet_line_9_to_18_source,
                bhst_source,
                worksheet_line_19_source,
                worksheet_line_21_source,
                section_e_overpayment_source,
                farmer_source,
                no_payment_due_source,
            ]
        )

    return no_value(
        evidence=[
            worksheet_line_1_source,
            worksheet_line_2b_source,
            worksheet_line_3_to_8_source,
            worksheet_line_9_to_18_source,
            bhst_source,
            worksheet_line_19_source,
            worksheet_line_21_source,
            section_e_overpayment_source,
            worksheet_line_22_source,
            no_payment_due_source,
        ]
    )


@field_rule(
    target="ca.source_documents.2025_540_es.page_2.field_31",
    type="text",
    mode="calculated",
    provides="fiscal_year_end_month.voucher_4",
)
def voucher_4_fiscal_year_end_month(context):
    month = field(
        context, "ca.source_documents.2025_540_es.page_1.field_1", type="text"
    )
    form_source = embedded("Fiscal year filers, enter year ending month:")
    instr_source = instruction(
        "ca.source_documents.2025_instructions_for_form_540_es_ftb_ca_gov.section_0008",
        "Fiscal year ﬁlers: Enter the month of your ﬁscal year end (located directly\n"
        "below the form’s title).",
    )
    if month is None:
        return no_value(evidence=[form_source, instr_source])
    return value(month, evidence=[form_source, instr_source])


@field_rule(
    target="ca.source_documents.2025_540_es.page_2.field_32",
    type="text",
    mode="calculated",
    provides="taxpayer_first_name.voucher_4",
)
def voucher_4_taxpayer_first_name(context):
    first_name = field(
        context, "ca.source_documents.2025_540_es.page_1.field_2", type="text"
    )
    source = embedded("Your first name")
    if first_name is None:
        return no_value(evidence=[source])
    return value(first_name, evidence=[source])

@field_rule(
    target="ca.source_documents.2025_540_es.page_2.field_33",
    type="text",
    mode="calculated",
    provides="taxpayer_middle_initial.voucher_4",
)
def voucher_4_taxpayer_middle_initial(context):
    initial = field(context, "ca.source_documents.2025_540_es.page_1.field_3", type="text")
    source = embedded("Middle Initial.")
    if initial is None:
        return no_value(evidence=[source])
    return value(initial, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540_es.page_2.field_34",
    type="text",
    mode="calculated",
    provides="taxpayer_last_name.voucher_4",
)
def voucher_4_taxpayer_last_name(context):
    last_name = field(context, "ca.source_documents.2025_540_es.page_1.field_4", type="text")
    source = embedded("Last name.")
    if last_name is None:
        return no_value(evidence=[source])
    return value(last_name, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540_es.page_2.field_35",
    type="text",
    mode="calculated",
    provides="taxpayer_ssn_or_itin.voucher_4",
)
def voucher_4_taxpayer_ssn_or_itin(context):
    ssn = field(context, "ca.source_documents.2025_540_es.page_1.field_5", type="text")
    source = embedded("Your SSN or ITIN")
    if ssn is None:
        return no_value(evidence=[source])
    return value(ssn, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540_es.page_2.field_36",
    type="text",
    mode="calculated",
    provides="spouse_first_name.voucher_4",
)
def voucher_4_spouse_first_name(context):
    name = field(context, "ca.source_documents.2025_540_es.page_1.field_6", type="text")
    source = embedded("If joint payment, spouse’s or Registered Domestic Partner’s first name.")
    if name is None:
        return no_value(evidence=[source])
    return value(name, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540_es.page_2.field_37",
    type="text",
    mode="calculated",
    provides="spouse_middle_initial.voucher_4",
)
def voucher_4_spouse_middle_initial(context):
    initial = field(context, "ca.source_documents.2025_540_es.page_1.field_7", type="text")
    source = embedded("Middle initial.")
    if initial is None:
        return no_value(evidence=[source])
    return value(initial, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540_es.page_2.field_38",
    type="text",
    mode="calculated",
    provides="spouse_last_name.voucher_4",
)
def voucher_4_spouse_last_name(context):
    last_name = field(context, "ca.source_documents.2025_540_es.page_1.field_8", type="text")
    source = embedded("Last name.")
    if last_name is None:
        return no_value(evidence=[source])
    return value(last_name, evidence=[source])

@field_rule(
    target="ca.source_documents.2025_540_es.page_2.field_39",
    type="text",
    mode="calculated",
    provides="spouse_ssn_or_itin.voucher_4",
)
def voucher_4_spouse_ssn_or_itin(context):
    ssn = field(context, "ca.source_documents.2025_540_es.page_1.field_9", type="text")
    source = embedded("Spouse’s/RDP’s SSN or ITIN")
    if ssn is None:
        return no_value(evidence=[source])
    return value(ssn, evidence=[source])

@field_rule(
    target="ca.source_documents.2025_540_es.page_2.field_40",
    type="text",
    mode="calculated",
    provides="taxpayer_street_address.voucher_4",
)
def voucher_4_taxpayer_street_address(context):
    address = field(context, "ca.source_documents.2025_540_es.page_1.field_10", type="text")
    source = embedded("Address (number and street) Post Office box or Private mailbox number.")
    if address is None:
        return no_value(evidence=[source])
    return value(address, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540_es.page_2.field_41",
    type="text",
    mode="calculated",
    provides="taxpayer_apartment_number.voucher_4",
)
def voucher_4_taxpayer_apartment_number(context):
    apt = field(context, "ca.source_documents.2025_540_es.page_1.field_11", type="text")
    source = embedded("Apartment number/suite number.")
    if apt is None:
        return no_value(evidence=[source])
    return value(apt, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540_es.page_2.field_42",
    type="text",
    mode="calculated",
    provides="taxpayer_city.voucher_4",
)
def voucher_4_taxpayer_city(context):
    city = field(context, "ca.source_documents.2025_540_es.page_1.field_12", type="text")
    source = embedded("City (If you have a foreign address, see instructions).")
    guidance = instruction(
        "ca.source_documents.2025_instructions_for_form_540_es_ftb_ca_gov.section_0008",
        "If you have a foreign address, enter the information in the\nfollowing order: City, Country, Province/Region, and Postal Code.",
    )
    if city is None:
        return no_value(evidence=[source, guidance])
    return value(city, evidence=[source, guidance])


@field_rule(
    target="ca.source_documents.2025_540_es.page_2.field_43",
    type="text",
    mode="calculated",
    provides="taxpayer_state.voucher_4",
)
def voucher_4_taxpayer_state(context):
    state = field(context, "ca.source_documents.2025_540_es.page_1.field_13", type="text")
    source = embedded("State. Enter 2 letter abbreviation.")
    if state is None:
        return no_value(evidence=[source])
    return value(state, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540_es.page_2.field_44",
    type="text",
    mode="calculated",
    provides="taxpayer_zip_code.voucher_4",
)
def voucher_4_taxpayer_zip_code(context):
    zip_code = field(context, "ca.source_documents.2025_540_es.page_1.field_14", type="text")
    source = embedded("Zip code. Enter first 5 digits - last 4 digits.")
    if zip_code is None:
        return no_value(evidence=[source])
    return value(zip_code, evidence=[source])

@field_rule(
    target="ca.source_documents.2025_540_es.page_2.field_45",
    type="money",
    mode="calculated",
    provides="payment_amount.voucher_4",
)
def voucher_4_payment_amount(context):
    payment_amount_embedded = embedded("Amount of payment")
    cents_embedded = embedded(". 00")
    no_payment_due_source = embedded("If no payment is due, do not mail this form.")
    purpose_source = instruction(
        "ca.source_documents.2025_instructions_for_form_540_es_ftb_ca_gov.section_0003",
        "Use Form 540-ES, Estimated Tax for Individuals, and the 2025 California Estimated\n"
        "Tax Worksheet, to determine if you owe estimated tax for 2025",
    )
    early_return_source = instruction(
        "ca.source_documents.2025_instructions_for_form_540_es_ftb_ca_gov.section_0006",
        "Filing an Early Tax Return In Place of the 4th Installment – If you ﬁle your 2025\n"
        "tax return by January 31, 2026, and pay the entire balance due, you do not have to\n"
        "make your last estimated tax payment. In addition, you will not owe a penalty for\n"
        "the fourth installment.",
    )
    annualization_source = instruction(
        "ca.source_documents.2025_instructions_for_form_540_es_ftb_ca_gov.section_0006",
        "Annualization Option – If you do not receive your taxable income evenly during the\n"
        "year, it may be to your advantage to annualize your income. This method allows you\n"
        "to match your estimated tax payments to the actual period when you earned the\n"
        "income. You may use the annualization schedule included with the 2024 form FTB\n"
        "5805, Underpayment of Estimated Tax by Individuals and Fiduciaries.",
    )
    farmer_source = instruction(
        "ca.source_documents.2025_instructions_for_form_540_es_ftb_ca_gov.section_0006",
        "Farmers and Fishermen – If at least two-thirds of your 2024 or 2025 gross income\n"
        "is from farming or ﬁshing, you may do either of the following:\n\n"
        "Pay all of your estimated tax by January 15, 2026.\n"
        "File your tax return for 2025 on or before March 2, 2026, and pay the total tax\n"
        "due. In this case, you do not need to make estimated tax payments for 2025.",
    )
    bhst_source = instruction(
        "ca.source_documents.2025_instructions_for_form_540_es_ftb_ca_gov.section_0007",
        "If your\n"
        "taxable income or nonresident California source taxable income is more than\n"
        "$1,000,000, complete the worksheet below.\n\n"
        "A. Taxable income from Form 540, line 19, or Form 540NR, line 35\n"
        "B. Less: $(1,000,000)\n"
        "C. Subtotal\n"
        "D. Tax rate – 1%: × .01\n\n"
        "E. Behavioral Health Services Tax – Multiply line C by line D.",
    )
    section_e_overpayment_source = instruction(
        "ca.source_documents.2025_instructions_for_form_540_es_ftb_ca_gov.section_0008",
        "Be sure that the amount\n"
        "shown on line 21 of the California Estimated Tax Worksheet has been reduced by\n"
        "any overpaid tax on your 2024 tax return which you chose to apply toward your\n"
        "2025 estimated tax payment.",
    )
    worksheet_line_1_source = instruction(
        "ca.source_documents.2025_instructions_for_form_540_es_ftb_ca_gov.section_0011",
        "1. Residents: Enter your estimated 2025 California AGI. Nonresidents and part-\n"
        "year residents: Enter your estimated 2025 total AGI from all sources.",
    )
    worksheet_line_2b_source = instruction(
        "ca.source_documents.2025_instructions_for_form_540_es_ftb_ca_gov.section_0011",
        "b. If you do not plan to itemize deductions, enter the standard deduction for",
    )
    worksheet_line_3_to_8_source = instruction(
        "ca.source_documents.2025_instructions_for_form_540_es_ftb_ca_gov.section_0011",
        "3. Subtract line 2c from line 1.\n"
        "4. Tax. Figure your tax on the amount on line 3 using the 2024 tax table for Form\n"
        "540 or Form 540NR. Also, include any tax from form FTB 3800 and form FTB\n"
        "3803.\n"
        "5. Residents: Skip to line 6a. Nonresidents and part-year residents:\n"
        "a. Enter your estimated 2025 California taxable income from Schedule CA\n\n"
        "(540NR), Part IV, line 5.\n"
        "b. Compute the California Tax Rate: Tax on total taxable income from line 4\n\n"
        "÷ Total taxable income from line 3\n"
        "c. Multiply the amount on line 5a by the California Tax Rate on line 5b.\n"
        "a.\n"
        "6.\n"
        "Residents: Enter the exemption credit amount from the 2024\n"
        "instructions for Form 540.\n"
        "b. Nonresidents or part-year residents: Enter the California credit\n\n"
        "proration percentage. Divide line 5a by line 3. If more than 1, enter 1.0000.\n"
        "7. Nonresidents: California prorated exemption credits. Multiply the total\n"
        "exemption credit amount by line 6b.\n"
        "8. Residents: Subtract line 6a from line 4. Nonresidents or part-year residents:\n"
        "Subtract line 7 from line 5c.",
    )
    worksheet_line_9_to_18_source = instruction(
        "ca.source_documents.2025_instructions_for_form_540_es_ftb_ca_gov.section_0011",
        "9. Tax on accumulation distribution of trusts. See instructions for form FTB\n"
        "5870A.\n"
        "10. Add line 8 and line 9.\n"
        "11. Credits for joint custody head of household, dependent parent, senior head of\n"
        "household, and child and dependent care expenses.\n"
        "Nonresidents and part-year residents: For the child and dependent care\n"
        "expenses credit, use the amount from your 2024 Form 540NR, line 50. For the\n"
        "other credits listed on line 11, multiply the total 2024 credit amount by the\n"
        "ratio on line 6b.\n"
        "12. Subtract line 11 from line 10.\n"
        "13. Other credits (such as other state tax credit). See the 2024 instructions for\n\n"
        "Form 540 or Form 540NR.\n"
        "14. Subtract line 13 from line 12.\n"
        "15. Interest on deferred tax from installment obligations under IRC Section 453 or\n"
        "453A.\n"
        "16. Alternative Minimum Tax. See Schedule P (540 or 540NR).\n"
        "17. Behavioral Health Services Tax Worksheet, line E (in Section D of these\n"
        "instructions).\n"
        "18. 2025 Estimated Tax. Add line 14 through line 17. Enter the result, but not less\n"
        "than zero.",
    )
    worksheet_line_19_source = instruction(
        "ca.source_documents.2025_instructions_for_form_540_es_ftb_ca_gov.section_0011",
        "a.\n"
        "19.\n"
        "Multiply line 18 by 90% (.90). Farmers and ﬁshermen, multiply line 18 by\n"
        "66 2/3% (.6667).\n"
        "b. Enter the sum of line 48, line 61, and line 62 from your 2024 Form 540 or\n\n"
        "the sum of line 63, line 71, and line 72 from your 2024 Form 540NR.\n"
        "c. Enter the amount from your 2024 Form 540, line 17; or Form 540NR, line\n\n"
        "32.\n"
        "d. Is the amount on line 19c more than $150,000 ($75,000 if married/RDP\n\n"
        "ﬁling separately)?\n\n"
        "Yes. Go to line 19e.\n"
        "No. Enter the lesser of line 19a or line 19b. Skip line 19e and line 19f\n"
        "and go to line 20.\n"
        "e. Multiply 110% (1.10) by line 19b.\n\n"
        "f. Enter the lesser of line 19a or line 19e and go to line 20. (If your California\n\n"
        "AGI is equal to or greater than $1,000,000/$500,000 for married/RDP\n"
        "ﬁling separately, use line 19a.)\n"
        "Caution: Generally, if you do not prepay at least the amount on line 19d (or line\n"
        "19f if no amount on line 19d), you may owe a penalty for not paying enough\n"
        "estimated tax. To avoid a penalty, make sure your estimated tax on line 18 is as\n"
        "accurate as possible. If you prefer, you may pay 100% of your 2025 estimated\n"
        "tax (line 18).",
    )
    worksheet_line_21_source = instruction(
        "ca.source_documents.2025_instructions_for_form_540_es_ftb_ca_gov.section_0011",
        "21. Balance. Subtract line 20 from line 19d (or line 19f if no amount on line 19d). If\n"
        "less than $500 (or less than $250, if married/RDP ﬁling separately), you do not\n"
        "have to make a payment at this time.",
    )
    worksheet_line_22_source = instruction(
        "ca.source_documents.2025_instructions_for_form_540_es_ftb_ca_gov.section_0011",
        "22. Installment amount. Multiply the amount on line 21 by 30%. Enter the results\n"
        "on the 1st and 4th installments of your Forms 540-ES.",
    )

    return_form_type = choice(
        context,
        "california_return_form_type",
        label="California tax return form",
        options={
            "form_540": "Form 540",
            "form_540nr": "Form 540NR",
            "form_540_2ez": "Form 540 2EZ",
        },
    )
    if return_form_type is None:
        return no_value(evidence=[purpose_source])

    is_nonresident_or_part_year = return_form_type == "form_540nr"
    if is_nonresident_or_part_year:
        raw_filing_status = choice(
            context,
            "filing_status",
            label="Filing status",
            options={
                "single": "Single",
                "married_filing_jointly": "Married/RDP filing jointly",
                "married_filing_separately": "Married/RDP filing separately",
                "head_of_household": "Head of household",
                "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
            },
        )
    else:
        raw_filing_status = choice(
            context,
            "filing_status",
            label="Filing status",
            options={
                "single": "Single",
                "married_filing_jointly": "Married/RDP filing jointly",
                "married_filing_separately": "Married/RDP filing separately",
                "head_of_household": "Head of household",
                "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
            },
        )
    if raw_filing_status is None:
        return no_value(evidence=[worksheet_line_2b_source])

    if raw_filing_status == "single":
        lookup_status = "single"
    elif raw_filing_status == "married_filing_jointly":
        lookup_status = "married_rdp_filing_jointly"
    elif raw_filing_status == "married_filing_separately":
        lookup_status = "married_rdp_filing_separately"
    elif raw_filing_status == "head_of_household":
        lookup_status = "head_of_household"
    elif raw_filing_status == "qualifying_surviving_spouse":
        lookup_status = "qualifying_surviving_spouse_rdp"
    else:
        return no_value(evidence=[worksheet_line_2b_source])

    is_mfs = raw_filing_status == "married_filing_separately"

    nonresident_or_new_resident_no_prior_tax = fact(
        context,
        "form540es.nonresident_or_new_resident_no_2024_ca_tax",
        type="boolean",
        label="Nonresident or new California resident in 2025 with no 2024 California tax liability",
        description="Were you a nonresident or new resident of California in 2025 with no 2024 California tax liability?",
    )
    if nonresident_or_new_resident_no_prior_tax:
        return no_value(evidence=[purpose_source, no_payment_due_source])

    is_farmer_or_fisherman = fact(
        context,
        "is_farmer_or_fisherman",
        type="boolean",
        label="Qualifying farmer or fisherman",
        description="Is at least two-thirds of your 2024 or 2025 gross income from farming or fishing?",
    )
    if is_farmer_or_fisherman:
        file_by_march_2 = election(
            context,
            "form540es.farmer_fisherman_file_by_march_2_2026",
            label="File 2025 tax return and pay total tax due on or before March 2, 2026?",
            description="Qualifying farmers and fishermen who file their 2025 tax return and pay total tax due on or before March 2, 2026 do not need to make 2025 estimated tax payments.",
        )
        if file_by_march_2:
            return no_value(evidence=[farmer_source, no_payment_due_source])

    if is_nonresident_or_part_year:
        line_1 = fact(
            context,
            "form540es.estimated_2025_total_agi",
            type="money",
            label="Estimated 2025 total AGI from all sources",
        )
    else:
        line_1 = fact(
            context,
            "form540es.estimated_2025_ca_agi",
            type="money",
            label="Estimated 2025 California AGI",
        )
    if line_1 is None:
        return no_value(evidence=[worksheet_line_1_source, no_payment_due_source])

    plan_to_itemize = election(
        context,
        "form540es.plan_to_itemize_deductions",
        label="Plan to itemize deductions for 2025?",
    )
    if plan_to_itemize:
        line_2c = fact(
            context,
            "form540es.estimated_2025_itemized_deductions",
            type="money",
            label="Estimated 2025 itemized deductions",
        )
        if line_2c is None:
            line_2c = dollars(0)
    else:
        line_2c = lookup(
            context,
            "ca.form540es.standard_deduction",
            keys=[lookup_status],
            type="money",
            column="standard_deduction",
        )
        if line_2c is None:
            return no_value(evidence=[worksheet_line_2b_source])

    line_3 = max(dollars(0), line_1 - line_2c)

    line_4 = fact(
        context,
        "form540es.estimated_tax_on_line_3",
        type="money",
        label="Tax on estimated taxable income (from 2024 Form 540/540NR tax table plus form FTB 3800 and form FTB 3803)",
        description="Tax figured on worksheet line 3 using the 2024 tax table for Form 540 or Form 540NR, plus any tax from form FTB 3800 and form FTB 3803.",
    )
    if line_4 is None:
        line_4 = dollars(0)

    total_exemption_credits = fact(
        context,
        "form540es.estimated_exemption_credits",
        type="money",
        label="Total exemption credits (from 2024 Form 540 or Form 540NR instructions)",
    )
    if total_exemption_credits is None:
        total_exemption_credits = dollars(0)

    if is_nonresident_or_part_year:
        line_5a = fact(
            context,
            "form540es.estimated_2025_ca_taxable_income",
            type="money",
            label="Estimated 2025 California taxable income (Schedule CA (540NR), Part IV, line 5)",
        )
        if line_5a is None:
            line_5a = dollars(0)
        if line_3 > dollars(0):
            line_5b = round_rate(line_4 / line_3, 4)
            line_6b = min(1, round_rate(line_5a / line_3, 4))
        else:
            line_5b = 0
            line_6b = 0
        line_5c = line_5a * line_5b
        line_7 = total_exemption_credits * line_6b
        line_8 = max(dollars(0), line_5c - line_7)
        bhst_taxable_income = line_5a
    else:
        line_6b = 1
        line_8 = max(dollars(0), line_4 - total_exemption_credits)
        bhst_taxable_income = line_3

    line_9 = fact(
        context,
        "form540es.estimated_ftb_5870a_tax",
        type="money",
        label="Tax on accumulation distribution of trusts (form FTB 5870A)",
    )
    if line_9 is None:
        line_9 = dollars(0)
    line_10 = line_8 + line_9

    child_care_credit = fact(
        context,
        "form540es.estimated_child_and_dependent_care_credit",
        type="money",
        label="Child and dependent care expenses credit (2024 Form 540NR, line 50 for nonresidents/part-year)",
    )
    if child_care_credit is None:
        child_care_credit = dollars(0)
    other_line_11_credits = fact(
        context,
        "form540es.estimated_jchoh_dependent_parent_senior_hoh_credits",
        type="money",
        label="Credits for joint custody head of household, dependent parent, and senior head of household",
    )
    if other_line_11_credits is None:
        other_line_11_credits = dollars(0)
    if is_nonresident_or_part_year:
        line_11 = child_care_credit + other_line_11_credits * line_6b
    else:
        line_11 = child_care_credit + other_line_11_credits

    line_12 = max(dollars(0), line_10 - line_11)

    line_13 = fact(
        context,
        "form540es.estimated_other_credits",
        type="money",
        label="Other credits (from 2024 Form 540 or Form 540NR instructions)",
    )
    if line_13 is None:
        line_13 = dollars(0)
    line_14 = max(dollars(0), line_12 - line_13)

    line_15 = fact(
        context,
        "form540es.estimated_installment_interest",
        type="money",
        label="Interest on deferred tax from installment obligations (IRC Section 453 or 453A)",
    )
    if line_15 is None:
        line_15 = dollars(0)

    line_16 = fact(
        context,
        "form540es.estimated_alternative_minimum_tax",
        type="money",
        label="Estimated 2025 Alternative Minimum Tax (Schedule P (540 or 540NR))",
    )
    if line_16 is None:
        line_16 = dollars(0)

    if bhst_taxable_income > dollars(1000000):
        line_17 = (bhst_taxable_income - dollars(1000000)) * 0.01
    else:
        line_17 = dollars(0)

    line_18 = max(dollars(0), line_14 + line_15 + line_16 + line_17)

    if is_farmer_or_fisherman:
        line_19a = line_18 * 0.6667
    else:
        line_19a = line_18 * 0.90

    if is_nonresident_or_part_year:
        estimated_2025_ca_agi = fact(
            context,
            "form540es.estimated_2025_ca_agi",
            type="money",
            label="Estimated 2025 California AGI",
        )
        if estimated_2025_ca_agi is None:
            estimated_2025_ca_agi = dollars(0)
    else:
        estimated_2025_ca_agi = line_1

    pay_100_percent = election(
        context,
        "form540es.elect_pay_100_percent_estimated_tax",
        label="Pay 100% of 2025 estimated tax instead of the required annual payment?",
    )
    if pay_100_percent:
        required_annual_payment = line_18
    else:
        high_agi_limit = dollars(500000) if is_mfs else dollars(1000000)
        if estimated_2025_ca_agi >= high_agi_limit:
            required_annual_payment = line_19a
        else:
            line_19b = fact(
                context,
                "form540es.prior_year_2024_tax",
                type="money",
                label="2024 tax (2024 Form 540, lines 48, 61, and 62; or Form 540NR, lines 63, 71, and 72)",
            )
            if line_19b is None:
                required_annual_payment = line_19a
            elif is_farmer_or_fisherman:
                required_annual_payment = min(line_19a, line_19b)
            else:
                line_19c = fact(
                    context,
                    "form540es.prior_year_2024_ca_agi",
                    type="money",
                    label="2024 California AGI (2024 Form 540, line 17; or Form 540NR, line 32)",
                )
                if line_19c is None:
                    line_19c = dollars(0)
                prior_agi_threshold = dollars(75000) if is_mfs else dollars(150000)
                if line_19c > prior_agi_threshold:
                    line_19e = line_19b * 1.10
                    required_annual_payment = min(line_19a, line_19e)
                else:
                    required_annual_payment = min(line_19a, line_19b)

    line_20 = fact(
        context,
        "form540es.estimated_2025_ca_withholding",
        type="money",
        label="California income tax withheld and estimated to be withheld during 2025",
    )
    if line_20 is None:
        line_20 = dollars(0)

    line_21 = required_annual_payment - line_20
    min_balance_threshold = dollars(250) if is_mfs else dollars(500)
    if line_21 < min_balance_threshold:
        return no_value(
            evidence=[
                worksheet_line_1_source,
                worksheet_line_2b_source,
                worksheet_line_3_to_8_source,
                worksheet_line_9_to_18_source,
                bhst_source,
                worksheet_line_19_source,
                worksheet_line_21_source,
                no_payment_due_source,
            ]
        )

    prior_overpayment_applied = fact(
        context,
        "form540es.prior_year_2024_overpayment_applied",
        type="money",
        label="2024 overpaid tax applied to 2025 estimated tax",
        description="Overpaid tax on your 2024 California tax return that you chose to apply toward your 2025 estimated tax payment.",
    )
    if prior_overpayment_applied is None:
        prior_overpayment_applied = dollars(0)

    net_balance = max(dollars(0), line_21 - prior_overpayment_applied)
    if net_balance <= dollars(0):
        return no_value(
            evidence=[
                worksheet_line_1_source,
                worksheet_line_2b_source,
                worksheet_line_3_to_8_source,
                worksheet_line_9_to_18_source,
                bhst_source,
                worksheet_line_19_source,
                worksheet_line_21_source,
                section_e_overpayment_source,
                no_payment_due_source,
            ]
        )

    if not is_farmer_or_fisherman:
        file_by_jan_31 = election(
            context,
            "form540es.file_2025_return_by_jan_31_2026",
            label="File 2025 tax return and pay entire balance due by January 31, 2026?",
            description="If you file your 2025 California tax return by January 31, 2026, and pay the entire balance due, you do not have to make your 4th estimated tax payment.",
        )
        if file_by_jan_31:
            return no_value(
                evidence=[
                    worksheet_line_1_source,
                    worksheet_line_2b_source,
                    worksheet_line_3_to_8_source,
                    worksheet_line_9_to_18_source,
                    bhst_source,
                    worksheet_line_19_source,
                    worksheet_line_21_source,
                    section_e_overpayment_source,
                    early_return_source,
                    no_payment_due_source,
                ]
            )

    elect_annualization = election(
        context,
        "form540es.elect_annualization_option",
        label="Use the Annualization Option for 2025 estimated tax payments?",
        description="Elect the annualization option under Section D if you do not receive your taxable income evenly during the year.",
    )
    if elect_annualization:
        annualized_payment = fact(
            context,
            "form540es.annualized_payment.voucher_4",
            type="money",
            label="4th installment annualized estimated tax payment (from 2024 form FTB 5805)",
            description="4th installment estimated tax payment figured using the annualization schedule included with the 2024 form FTB 5805, Underpayment of Estimated Tax by Individuals and Fiduciaries, reduced by any 2024 overpayment applied.",
        )
        if annualized_payment is None or annualized_payment <= dollars(0):
            return no_value(
                evidence=[
                    worksheet_line_1_source,
                    worksheet_line_2b_source,
                    worksheet_line_3_to_8_source,
                    worksheet_line_9_to_18_source,
                    bhst_source,
                    worksheet_line_19_source,
                    worksheet_line_21_source,
                    section_e_overpayment_source,
                    annualization_source,
                    no_payment_due_source,
                ]
            )
        payment = round_dollars(annualized_payment)
        if payment <= dollars(0):
            return no_value(
                evidence=[
                    worksheet_line_1_source,
                    worksheet_line_2b_source,
                    worksheet_line_3_to_8_source,
                    worksheet_line_9_to_18_source,
                    bhst_source,
                    worksheet_line_19_source,
                    worksheet_line_21_source,
                    section_e_overpayment_source,
                    annualization_source,
                    no_payment_due_source,
                ]
            )
        return value(
            payment,
            evidence=[
                worksheet_line_1_source,
                worksheet_line_2b_source,
                worksheet_line_3_to_8_source,
                worksheet_line_9_to_18_source,
                bhst_source,
                worksheet_line_19_source,
                worksheet_line_21_source,
                section_e_overpayment_source,
                annualization_source,
                payment_amount_embedded,
                cents_embedded,
            ],
        )

    if is_farmer_or_fisherman:
        farmer_payment = round_dollars(net_balance)
        if farmer_payment <= dollars(0):
            return no_value(
                evidence=[
                    worksheet_line_1_source,
                    worksheet_line_2b_source,
                    worksheet_line_3_to_8_source,
                    worksheet_line_9_to_18_source,
                    bhst_source,
                    worksheet_line_19_source,
                    worksheet_line_21_source,
                    section_e_overpayment_source,
                    farmer_source,
                    no_payment_due_source,
                ]
            )
        return value(
            farmer_payment,
            evidence=[
                worksheet_line_1_source,
                worksheet_line_2b_source,
                worksheet_line_3_to_8_source,
                worksheet_line_9_to_18_source,
                bhst_source,
                worksheet_line_19_source,
                worksheet_line_21_source,
                section_e_overpayment_source,
                farmer_source,
                payment_amount_embedded,
                cents_embedded,
            ],
        )

    installment_4 = round_dollars(net_balance * 0.30)
    if installment_4 <= dollars(0):
        return no_value(
            evidence=[
                worksheet_line_1_source,
                worksheet_line_2b_source,
                worksheet_line_3_to_8_source,
                worksheet_line_9_to_18_source,
                bhst_source,
                worksheet_line_19_source,
                worksheet_line_21_source,
                section_e_overpayment_source,
                worksheet_line_22_source,
                no_payment_due_source,
            ]
        )

    return value(
        installment_4,
        evidence=[
            worksheet_line_1_source,
            worksheet_line_2b_source,
            worksheet_line_3_to_8_source,
            worksheet_line_9_to_18_source,
            bhst_source,
            worksheet_line_19_source,
            worksheet_line_21_source,
            section_e_overpayment_source,
            worksheet_line_22_source,
            payment_amount_embedded,
            cents_embedded,
        ],
    )
