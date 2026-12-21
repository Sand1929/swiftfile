@field_rule(target="ca.source_documents.2025_3519.page_1.field_1", type="date", mode="user_entry")
def form_3519_fiscal_year_begin_date(context):
    begin_date = fact(
        context,
        "fiscal_year_begin_date",
        type="date",
        label="For calendar year 2025 or fiscal year beginning (mm/dd/yyyy)",
    )
    return value(
        begin_date,
        evidence=[embedded("For calendar year 2025 or fiscal year beginning (mm/dd/yyyy)")],
    )


@field_rule(target="ca.source_documents.2025_3519.page_1.field_2", type="date", mode="user_entry")
def form_3519_fiscal_year_end_date(context):
    end_date = fact(
        context,
        "fiscal_year_end_date",
        type="date",
        label=", and ending (mm/dd/yyyy)",
    )
    return value(
        end_date,
        evidence=[embedded(", and ending (mm/dd/yyyy)")],
    )


@field_rule(target="ca.source_documents.2025_3519.page_1.field_3", type="text", mode="user_entry")
def form_3519_taxpayer_first_name(context):
    first_name = fact(
        context,
        "taxpayer_first_name",
        type="text",
        label="Your first name",
    )
    return value(
        first_name,
        evidence=[embedded("Your first name")],
    )


@field_rule(target="ca.source_documents.2025_3519.page_1.field_4", type="text", mode="user_entry")
def form_3519_taxpayer_middle_initial(context):
    middle_initial = fact(
        context,
        "taxpayer.middle_initial",
        type="text",
        label="Initial",
    )
    return value(
        middle_initial,
        evidence=[embedded("Initial")],
    )


@field_rule(target="ca.source_documents.2025_3519.page_1.field_5", type="text", mode="user_entry")
def form_3519_taxpayer_last_name(context):
    last_name = fact(
        context,
        "taxpayer_last_name",
        type="text",
        label="Last name",
    )
    return value(
        last_name,
        evidence=[embedded("Last name")],
    )

@field_rule(target="ca.source_documents.2025_3519.page_1.field_6", type="text", mode="user_entry")
def form_3519_taxpayer_ssn_or_itin(context):
    ssn_or_itin = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your SSN or ITIN",
    )
    return value(
        ssn_or_itin,
        evidence=[embedded("Your SSN or ITIN")],
    )


@field_rule(target="ca.source_documents.2025_3519.page_1.field_7", type="text", mode="user_entry")
def form_3519_spouse_first_name(context):
    first_name = fact(
        context,
        "spouse_first_name",
        type="text",
        label="If joint payment, spouse’s/RDP’s first name",
    )
    return value(
        first_name,
        evidence=[embedded("If joint payment, spouse’s/RDP’s first name")],
    )


@field_rule(target="ca.source_documents.2025_3519.page_1.field_8", type="text", mode="user_entry")
def form_3519_spouse_middle_initial(context):
    middle_initial = fact(
        context,
        "spouse.middle_initial",
        type="text",
        label="Initial",
    )
    return value(
        middle_initial,
        evidence=[embedded("Initial")],
    )


@field_rule(target="ca.source_documents.2025_3519.page_1.field_9", type="text", mode="user_entry")
def form_3519_spouse_last_name(context):
    last_name = fact(
        context,
        "spouse_last_name",
        type="text",
        label="Last name",
    )
    return value(
        last_name,
        evidence=[embedded("Last name")],
    )


@field_rule(target="ca.source_documents.2025_3519.page_1.field_10", type="text", mode="user_entry")
def form_3519_spouse_ssn_or_itin(context):
    ssn_or_itin = fact(
        context,
        "spouse_ssn",
        type="text",
        label="Spouse’s/RDP’s SSN or ITIN",
    )
    return value(
        ssn_or_itin,
        evidence=[embedded("Spouse’s/RDP’s SSN or ITIN")],
    )

@field_rule(target="ca.source_documents.2025_3519.page_1.field_11", type="text", mode="user_entry")
def form_3519_taxpayer_address_street(context):
    street = fact(
        context,
        "address.street_address",
        type="text",
        label="Address (number and street, PO box, or PMB no.)",
    )
    return value(
        street,
        evidence=[embedded("Address (number and street, PO box, or PMB\tno.)")],
    )


@field_rule(target="ca.source_documents.2025_3519.page_1.field_12", type="text", mode="user_entry")
def form_3519_taxpayer_address_apt(context):
    apt = fact(
        context,
        "address.apartment_number",
        type="text",
        label="Apt. no./ste. no.",
    )
    return value(
        apt,
        evidence=[embedded("Apt. no./ste. no.")],
    )


@field_rule(target="ca.source_documents.2025_3519.page_1.field_13", type="text", mode="user_entry")
def form_3519_taxpayer_address_city(context):
    city_name = fact(
        context,
        "address.city",
        type="text",
        label="City",
    )
    return value(
        city_name,
        evidence=[embedded("City")],
    )


@field_rule(target="ca.source_documents.2025_3519.page_1.field_14", type="text", mode="user_entry")
def form_3519_taxpayer_address_state(context):
    state_code = fact(
        context,
        "address.state",
        type="text",
        label="State",
    )
    return value(
        state_code,
        evidence=[embedded("State")],
    )


@field_rule(target="ca.source_documents.2025_3519.page_1.field_15", type="text", mode="user_entry")
def form_3519_taxpayer_address_zip(context):
    zip_code = fact(
        context,
        "address.zip_code",
        type="text",
        label="ZIP code",
    )
    return value(
        zip_code,
        evidence=[embedded("ZIP code")],
    )

@field_rule(
    target="ca.source_documents.2025_3519.page_1.field_16",
    type="money",
    mode="calculated",
    provides="form3519_payment_amount",
)
def form_3519_amount_of_payment(context):
    amount_label = embedded("Amount of payment")
    line_1_source = instruction(
        "ca.source_documents.2025_3519.section_0002",
        "1 Total tax you expect to owe. This is the amount you expect to enter on Form 540, line 64; or Form 540NR, line 74.",
    )
    line_2a_source = instruction(
        "ca.source_documents.2025_3519.section_0002",
        "a California income tax withheld (including real estate and nonresident withholding)",
    )
    line_2b_source = instruction(
        "ca.source_documents.2025_3519.section_0002",
        "b California estimated tax payments and amount applied from your 2024 tax return.",
    )
    line_2c_source = instruction(
        "ca.source_documents.2025_3519.section_0002",
        "c Other payments and credits",
    )
    line_3_source = instruction(
        "ca.source_documents.2025_3519.section_0002",
        "Total tax payments and credits. Add line 2a, line 2b, and line 2c",
    )
    line_4_no_source = instruction(
        "ca.source_documents.2025_3519.section_0002",
        "No. Stop here. You have no tax due. Do not mail form FTB 3519.",
    )
    line_4_yes_source = instruction(
        "ca.source_documents.2025_3519.section_0002",
        "Yes. Subtract line 3 from line 1 and enter on line 4. This is your tax due.",
    )
    enter_payment_source = instruction(
        "ca.source_documents.2025_3519.section_0002",
        "Enter the tax due amount from line 4 as the “Amount of payment.”",
    )

    making_ext_payment = election(
        context,
        "form3519.making_extension_payment",
        label="Are you making a 2025 automatic extension tax payment with form FTB 3519?",
    )
    if not making_ext_payment:
        filing_ext = election(
            context,
            "form3519_filing_under_automatic_extension",
            label="Will you be unable to file your 2025 Form 540 or Form 540NR by April 15, 2026 (filing under the automatic extension)?",
        )
        pay_check = election(
            context,
            "form3519_pay_by_check_or_money_order",
            label="Are you paying your 2025 extension tax payment by check or money order (rather than online / Mandatory e-Pay)?",
        )
        making_ext_payment = bool(filing_ext and pay_check)
    if not making_ext_payment:
        return no_value(evidence=[line_1_source, amount_label])
    if (fact(context, "mandatory_epay_prior_payment_over_20000", type="boolean", label="Prior payment exceeded $20,000")
        or fact(context, "mandatory_epay_prior_return_over_80000", type="boolean", label="Prior return exceeded $80,000")):
        if not fact(context, "mandatory_epay_waiver_granted", type="boolean", label="Mandatory e-pay waiver granted"):
            epay = instruction("ca.source_documents.2025_3519.section_0002", "If you meet the requirements of the Mandatory e-Pay program, you must make all payments electronically, regardless of the taxable year or amount.")
            return no_value(evidence=[epay, amount_label])

    nr_total_tax = semantic_value(context, "ca.form540nr.total_tax", type="money")
    if nr_total_tax is not None:
        line_1 = nr_total_tax
        ca_withheld = fact(
            context,
            "ca.form540nr.ca_income_tax_withheld",
            type="money",
            label="California income tax withheld",
        )
        withholding_592b_593 = fact(
            context,
            "ca.form540nr.withholding_form_592b_593",
            type="money",
            label="Withholding (Form 592-B and/or Form 593)",
        )
        motion_picture_credit = fact(
            context,
            "ca.form540nr.refundable_motion_picture_credit",
            type="money",
            label="Refundable Program 4.0 California Motion Picture and Television Production Credit",
        )
        eitc = semantic_value(
            context,
            "part_year_resident_california_earned_income_tax_credit",
            type="money",
            blank="zero",
        )
        yctc = semantic_value(
            context,
            "part_year_resident_young_child_tax_credit",
            type="money",
            blank="zero",
        )
        fytc = semantic_value(
            context,
            "part_year_resident_foster_youth_tax_credit",
            type="money",
            blank="zero",
        )
    else:
        resident_total_tax = semantic_value(context, "total_tax", type="money")
        if resident_total_tax is None:
            return no_value(evidence=[line_1_source, amount_label])
        line_1 = resident_total_tax
        ca_withheld = fact(
            context,
            "ca_income_tax_withheld",
            type="money",
            label="California income tax withheld",
        )
        withholding_592b_593 = fact(
            context,
            "withholding_form_592b_or_593",
            type="money",
            label="Withholding (Form 592-B and/or Form 593)",
        )
        motion_picture_credit = fact(
            context,
            "refundable_motion_picture_credit",
            type="money",
            label="Refundable Program 4.0 California Motion Picture and Television Production Credit",
        )
        eitc = semantic_value(
            context,
            "california_earned_income_tax_credit",
            type="money",
            blank="zero",
        )
        yctc = semantic_value(
            context,
            "young_child_tax_credit",
            type="money",
            blank="zero",
        )
        fytc = semantic_value(
            context,
            "foster_youth_tax_credit",
            type="money",
            blank="zero",
        )

    claim_of_right_credit = fact(
        context,
        "claim_of_right_credit_irc_1341",
        type="money",
        label="Claim of right credit (IRC Section 1341)",
    )
    estimated_payments = fact(
        context,
        "ca_estimated_tax_payments_other",
        type="money",
        label="California estimated tax payments and amount applied from 2024 return",
        description="2025 California estimated tax payments and amount applied from your 2024 tax return.",
    )
    other_payments = fact(
        context,
        "form3519_other_payments_and_credits",
        type="money",
        label="Other payments and credits (excluding EITC, YCTC, FYTC, and return credits)",
        description="Tax payments made with any previous 2025 form FTB 3519 and any other refundable payments or credits not already reported on Form 540 or Form 540NR. Do not include California EITC, YCTC, FYTC, refundable motion picture credit, or IRC Section 1341 claim of right credit.",
    )

    line_2a = (
        (ca_withheld if ca_withheld is not None else dollars(0))
        + (withholding_592b_593 if withholding_592b_593 is not None else dollars(0))
    )
    line_2b = estimated_payments if estimated_payments is not None else dollars(0)
    line_2c_return_credits = (
        (motion_picture_credit if motion_picture_credit is not None else dollars(0))
        + (claim_of_right_credit if claim_of_right_credit is not None else dollars(0))
        + eitc
        + yctc
        + fytc
    )
    line_2c = (
        line_2c_return_credits
        + (other_payments if other_payments is not None else dollars(0))
    )
    line_3 = line_2a + line_2b + line_2c

    if line_1 > line_3:
        return value(
            round_dollars(line_1 - line_3),
            evidence=[
                line_1_source,
                line_2a_source,
                line_2b_source,
                line_2c_source,
                line_3_source,
                line_4_yes_source,
                enter_payment_source,
                amount_label,
            ],
        )

    return no_value(
        evidence=[
            line_1_source,
            line_2a_source,
            line_2b_source,
            line_2c_source,
            line_3_source,
            line_4_no_source,
            amount_label,
        ],
    )
