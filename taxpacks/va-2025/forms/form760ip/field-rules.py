@field_rule(
    target="va.source_documents.2025_form_760ip.page_1.field_1",
    type="boolean",
    mode="user_entry",
)
def new_filer_or_address_changed(context):
    flag = fact(
        context,
        "is_new_filer_or_address_changed",
        type="boolean",
        label="New Filer or Address Has Changed",
    )
    return value(flag, evidence=[embedded("New Filer or Address Has Changed")])


@field_rule(
    target="va.source_documents.2025_form_760ip.page_1.field_2",
    type="text",
    mode="user_entry",
)
def taxpayer_social_security_number(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your Social Security Number",
    )
    return value(ssn, evidence=[embedded("Your Social Security Number")])


@field_rule(
    target="va.source_documents.2025_form_760ip.page_1.field_3",
    type="text",
    mode="user_entry",
)
def spouse_social_security_number(context):
    ssn = fact(
        context,
        "spouse_ssn",
        type="text",
        label="Spouse’s Social Security Number",
    )
    return value(ssn, evidence=[embedded("Spouse’s Social Security Number")])


@field_rule(
    target="va.source_documents.2025_form_760ip.page_1.field_4",
    type="text",
    mode="user_entry",
)
def taxpayer_first_name(context):
    first_name = fact(
        context,
        "taxpayer_first_name",
        type="text",
        label="First Name",
    )
    return value(first_name, evidence=[embedded("First Name")])


@field_rule(
    target="va.source_documents.2025_form_760ip.page_1.field_5",
    type="text",
    mode="user_entry",
)
def taxpayer_middle_initial(context):
    middle_initial = fact(
        context,
        "taxpayer_middle_initial",
        type="text",
        label="MI",
    )
    return value(middle_initial, evidence=[embedded("MI")])

@field_rule(
    target="va.source_documents.2025_form_760ip.page_1.field_6",
    type="text",
    mode="user_entry",
)
def taxpayer_last_name(context):
    last_name = fact(
        context,
        "taxpayer_last_name",
        type="text",
        label="Last Name",
    )
    return value(last_name, evidence=[embedded("Last Name")])


@field_rule(
    target="va.source_documents.2025_form_760ip.page_1.field_7",
    type="text",
    mode="user_entry",
)
def spouse_first_name(context):
    first_name = fact(
        context,
        "spouse_first_name",
        type="text",
        label="Spouse's First Name",
    )
    return value(first_name, evidence=[embedded("Spouse First Name")])


@field_rule(
    target="va.source_documents.2025_form_760ip.page_1.field_8",
    type="text",
    mode="user_entry",
)
def spouse_middle_initial(context):
    middle_initial = fact(
        context,
        "spouse_middle_initial",
        type="text",
        label="MI",
    )
    return value(middle_initial, evidence=[embedded("MI")])


@field_rule(
    target="va.source_documents.2025_form_760ip.page_1.field_9",
    type="text",
    mode="user_entry",
)
def spouse_last_name(context):
    last_name = fact(
        context,
        "spouse_last_name",
        type="text",
        label="Spouse's Last Name",
    )
    return value(last_name, evidence=[embedded("Spouse Last Name")])


@field_rule(
    target="va.source_documents.2025_form_760ip.page_1.field_10",
    type="text",
    mode="user_entry",
)
def taxpayer_street_address(context):
    address = fact(
        context,
        "taxpayer_street_address",
        type="text",
        label="Address (Number and Street) of Taxpayer",
    )
    return value(
        address,
        evidence=[embedded("Address (Number and Street) of Taxpayer")],
    )

@field_rule(
    target="va.source_documents.2025_form_760ip.page_1.field_11",
    type="text",
    mode="user_entry",
)
def taxpayer_city_state_zip(context):
    city_state_zip = fact(
        context,
        "taxpayer_city_state_zip",
        type="text",
        label="City, State, and ZIP Code",
    )
    return value(
        city_state_zip,
        evidence=[
            embedded("City, State, and ZIP Code"),
            instruction(
                "va.source_documents.2025_form_760ip.section_0010",
                "Please clearly print or type your name, address and Social Security\nNumber for which an automatic extension payment is being made.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760ip.page_1.field_12",
    type="money",
    mode="calculated",
    provides="payment_amount",
)
def extension_payment_amount(context):
    line_4 = field(
        context,
        "va.source_documents.2025_form_760ip.page_2.field_6",
        type="money",
    )
    transfer_evidence = instruction(
        "va.source_documents.2025_form_760ip.section_0011",
        "Transfer the information from Line 4 of the Tentative Tax\nComputation Worksheet to Form 760IP.",
    )
    voucher_evidence = embedded("Payment Amount\n. 00")
    no_payment_evidence = embedded("Do not file Form 760IP if no payment is due")
    if line_4 is None:
        return no_value(evidence=[transfer_evidence, no_payment_evidence])
    rounded_payment = round_dollars(line_4)
    if rounded_payment <= dollars(0):
        return no_value(evidence=[transfer_evidence, no_payment_evidence])
    return value(rounded_payment, evidence=[transfer_evidence, voucher_evidence])


@field_rule(
    target="va.source_documents.2025_form_760ip.page_2.field_1",
    type="money",
    mode="user_entry",
)
def tentative_tax_expected_total_tax(context):
    expected_tax = fact(
        context,
        "tentative_tax_expected_total_tax",
        type="money",
        label="Total Virginia income tax expected to owe",
        description="Total Virginia income tax you expect to owe for the taxable year, computed by referring to the income tax return you will file.",
    )
    return value(
        expected_tax,
        evidence=[
            embedded("1. Total Virginia income tax I (we) expect to owe."),
            instruction(
                "va.source_documents.2025_form_760ip.section_0008",
                "You must refer to the income tax return you will file for the tax\nyear to compute your tentative tax on Line 1 of the Tentative Tax\nComputation Worksheet.",
            ),
        ],
    )

@field_rule(
    target="va.source_documents.2025_form_760ip.page_2.field_2",
    type="money",
    mode="user_entry",
)
def tentative_tax_virginia_withheld(context):
    amount = fact(
        context,
        "tentative_tax_virginia_withheld",
        type="money",
        label="a. Virginia income tax withheld",
    )
    return value(amount, evidence=[embedded("a. Virginia income tax withheld")])


@field_rule(
    target="va.source_documents.2025_form_760ip.page_2.field_3",
    type="money",
    mode="user_entry",
)
def tentative_tax_estimated_payments(context):
    amount = fact(
        context,
        "tentative_tax_estimated_payments",
        type="money",
        label="b. Virginia estimated tax payments",
    )
    return value(amount, evidence=[embedded("b. Virginia estimated tax payments")])


@field_rule(
    target="va.source_documents.2025_form_760ip.page_2.field_4",
    type="money",
    mode="user_entry",
)
def tentative_tax_prior_year_overpayment_credit(context):
    amount = fact(
        context,
        "tentative_tax_prior_year_overpayment_credit",
        type="money",
        label="c. Overpayment credit from previous taxable year",
    )
    return value(
        amount, evidence=[embedded("c. Overpayment credit from previous taxable year")]
    )

@field_rule(
    target="va.source_documents.2025_form_760ip.page_2.field_5",
    type="money",
    mode="calculated",
    provides="tentative_tax_total_payments_and_credits",
)
def tentative_tax_total_payments_and_credits(context):
    line_2a = field(
        context,
        "va.source_documents.2025_form_760ip.page_2.field_2",
        type="money",
        blank="zero",
    )
    line_2b = field(
        context,
        "va.source_documents.2025_form_760ip.page_2.field_3",
        type="money",
        blank="zero",
    )
    line_2c = field(
        context,
        "va.source_documents.2025_form_760ip.page_2.field_4",
        type="money",
        blank="zero",
    )
    total = line_2a + line_2b + line_2c
    return value(
        total,
        evidence=[
            instruction(
                "va.source_documents.2025_form_760ip.section_0015",
                "3. Total (add Lines 2a, 2b, and 2c).",
            )
        ],
    )

@field_rule(
    target="va.source_documents.2025_form_760ip.page_2.field_6",
    type="money",
    mode="calculated",
    provides="tentative_tax_balance_due",
)
def tentative_tax_balance_due(context):
    line_1 = field(
        context,
        "va.source_documents.2025_form_760ip.page_2.field_1",
        type="money",
    )
    line_3 = field(
        context,
        "va.source_documents.2025_form_760ip.page_2.field_5",
        type="money",
        blank="zero",
    )
    source = instruction(
        "va.source_documents.2025_form_760ip.section_0015",
        "4. Balance due (subtract Line 3 from Line 1). Transfer to Form 760IP.",
    )
    if line_1 is None:
        return no_value(evidence=[source])
    result = max(dollars(0), line_1 - line_3)
    return value(result, evidence=[source])

@field_rule(
    target="va.source_documents.2025_form_760ip.page_2.field_7",
    type="text",
    mode="user_entry",
)
def preparer_name(context):
    name = fact(
        context,
        "preparer_name",
        type="text",
        label="Tax Preparer’s Name",
    )
    return value(name, evidence=[embedded("Tax Preparer’s Name")])


@field_rule(
    target="va.source_documents.2025_form_760ip.page_2.field_8",
    type="date",
    mode="user_entry",
)
def preparer_date(context):
    doc_date = fact(
        context,
        "preparer_date",
        type="date",
        label="Date",
    )
    return value(doc_date, evidence=[embedded("Date")])


@field_rule(
    target="va.source_documents.2025_form_760ip.page_2.field_9",
    type="text",
    mode="user_entry",
)
def preparer_phone_number(context):
    phone = fact(
        context,
        "preparer_phone_number",
        type="text",
        label="Daytime Phone Number",
    )
    return value(phone, evidence=[embedded("Daytime Phone Number")])


@field_rule(
    target="va.source_documents.2025_form_760ip.page_2.field_10",
    type="text",
    mode="user_entry",
)
def preparer_fein_or_ptin(context):
    fein_ptin = fact(
        context,
        "preparer_fein_or_ptin",
        type="text",
        label="FEIN or PTIN",
    )
    return value(fein_ptin, evidence=[embedded("FEIN or PTIN")])


@field_rule(
    target="va.source_documents.2025_form_760ip.page_2.field_11",
    type="text",
    mode="user_entry",
)
def preparer_address(context):
    address = fact(
        context,
        "preparer_address",
        type="text",
        label="Tax Preparer’s Address",
    )
    return value(address, evidence=[embedded("Tax Preparer’s Address")])

@field_rule(
    target="va.source_documents.2025_form_760ip.page_2.field_12",
    type="text",
    mode="user_entry",
)
def preparer_firm_name(context):
    firm_name = fact(
        context,
        "preparer_firm_name",
        type="text",
        label="Firm Name",
    )
    return value(firm_name, evidence=[embedded("Firm Name")])
