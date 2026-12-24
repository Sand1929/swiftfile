@field_rule(
    target="ny.source_documents.it370_2025_fill_in.page_1.field_1",
    type="boolean",
    mode="user_entry",
)
def paid_preparer_checkbox(context):
    is_paid_preparer = fact(
        context,
        "paid_preparer_indicator",
        type="boolean",
        label="Paid preparer? Mark an X in the box and complete the back..............",
    )
    return value(
        is_paid_preparer,
        evidence=[
            embedded("Paid preparer? Mark an X in the box and complete the back..............")
        ],
    )


@field_rule(
    target="ny.source_documents.it370_2025_fill_in.page_1.field_2",
    type="text",
    mode="user_entry",
)
def taxpayer_social_security_number(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your full Social Security number (SSN)",
    )
    return value(
        ssn,
        evidence=[
            embedded("Your full Social Security number (SSN)")
        ],
    )


@field_rule(
    target="ny.source_documents.it370_2025_fill_in.page_1.field_3",
    type="text",
    mode="user_entry",
)
def spouse_social_security_number(context):
    ssn = fact(
        context,
        "spouse_ssn",
        type="text",
        label="Spouse’s full SSN (only if filing a joint return)",
    )
    return value(
        ssn,
        evidence=[
            embedded("Spouse’s full SSN (only if filing a joint return)")
        ],
    )


@field_rule(
    target="ny.source_documents.it370_2025_fill_in.page_1.field_4",
    type="text",
    mode="user_entry",
)
def taxpayer_first_name_and_mi(context):
    name = fact(
        context,
        "taxpayer_first_name",
        type="text",
        label="Your first name and middle initial",
    )
    return value(
        name,
        evidence=[
            embedded("Your first name and middle initial")
        ],
    )


@field_rule(
    target="ny.source_documents.it370_2025_fill_in.page_1.field_5",
    type="text",
    mode="user_entry",
)
def taxpayer_last_name_field(context):
    last_name = fact(
        context,
        "taxpayer_last_name",
        type="text",
        label="Your last name",
    )
    return value(
        last_name,
        evidence=[
            embedded("Your last name")
        ],
    )

@field_rule(
    target="ny.source_documents.it370_2025_fill_in.page_1.field_6",
    type="text",
    mode="user_entry",
)
def spouse_first_name_and_mi(context):
    name = fact(
        context,
        "spouse_first_name_and_middle_initial",
        type="text",
        label="Spouse’s first name and middle initial",
    )
    return value(
        name,
        evidence=[
            embedded("Spouse’s first name and middle initial")
        ],
    )


@field_rule(
    target="ny.source_documents.it370_2025_fill_in.page_1.field_7",
    type="text",
    mode="user_entry",
)
def spouse_last_name_field(context):
    last_name = fact(
        context,
        "spouse_last_name",
        type="text",
        label="Spouse’s last name",
    )
    return value(
        last_name,
        evidence=[
            embedded("Spouse’s last name")
        ],
    )


@field_rule(
    target="ny.source_documents.it370_2025_fill_in.page_1.field_8",
    type="text",
    mode="user_entry",
)
def taxpayer_mailing_address(context):
    address = fact(
        context,
        "taxpayer_street_address",
        type="text",
        label="Mailing address (number and street or PO Box)",
    )
    return value(
        address,
        evidence=[
            embedded("Mailing address (number and street or PO Box)")
        ],
    )


@field_rule(
    target="ny.source_documents.it370_2025_fill_in.page_1.field_9",
    type="text",
    mode="user_entry",
)
def taxpayer_apt_number(context):
    apt = fact(
        context,
        "taxpayer_apartment_number",
        type="text",
        label="Apartment number",
    )
    return value(
        apt,
        evidence=[
            embedded("Apartment number")
        ],
    )


@field_rule(
    target="ny.source_documents.it370_2025_fill_in.page_1.field_10",
    type="text",
    mode="user_entry",
)
def taxpayer_city_village_post_office(context):
    city = fact(
        context,
        "taxpayer_city_village_or_post_office",
        type="text",
        label="City, village, or post office (see instructions)",
    )
    return value(
        city,
        evidence=[
            embedded("City, village, or post office (see instructions)")
        ],
    )

@field_rule(
    target="ny.source_documents.it370_2025_fill_in.page_1.field_11",
    type="text",
    mode="user_entry",
)
def taxpayer_state_field(context):
    state = fact(
        context,
        "taxpayer_state",
        type="text",
        label="State",
    )
    return value(
        state,
        evidence=[
            embedded("State")
        ],
    )


@field_rule(
    target="ny.source_documents.it370_2025_fill_in.page_1.field_12",
    type="text",
    mode="user_entry",
)
def taxpayer_zip_code_field(context):
    zip_code = fact(
        context,
        "taxpayer_zip_code",
        type="text",
        label="ZIP code",
    )
    return value(
        zip_code,
        evidence=[
            embedded("ZIP code")
        ],
    )


@field_rule(
    target="ny.source_documents.it370_2025_fill_in.page_1.field_13",
    type="text",
    mode="user_entry",
)
def taxpayer_email_field(context):
    email = fact(
        context,
        "taxpayer_email_address",
        type="text",
        label="Email:",
    )
    return value(
        email,
        evidence=[
            embedded("Email:")
        ],
    )


@field_rule(
    target="ny.source_documents.it370_2025_fill_in.page_1.field_14",
    type="text",
    mode="user_entry",
)
def special_condition_code_field(context):
    code = fact(
        context,
        "special_condition_code",
        type="text",
        label="Enter your 2‑character special condition code if applicable (see instructions)",
    )
    return value(
        code,
        evidence=[
            embedded("Enter your 2‑character special condition code"),
            embedded("if applicable (see instructions)"),
        ],
    )


@field_rule(
    target="ny.source_documents.it370_2025_fill_in.page_1.field_15",
    type="boolean",
    mode="user_entry",
)
def subject_to_nys_tax_checkbox(context):
    is_subject = fact(
        context,
        "subject_to_nys_tax_indicator",
        type="boolean",
        label="Mark an X in the box for each tax that you are subject to: NYS tax",
    )
    return value(
        is_subject,
        evidence=[
            embedded("Mark an X in the box for each tax that you are subject to:"),
            embedded("NYS tax"),
        ],
    )

@field_rule(
    target="ny.source_documents.it370_2025_fill_in.page_1.field_16",
    type="boolean",
    mode="user_entry",
)
def subject_to_nyc_tax_checkbox(context):
    is_subject = fact(
        context,
        "subject_to_nyc_tax_indicator",
        type="boolean",
        label="Mark an X in the box for each tax that you are subject to: NYC tax",
    )
    return value(
        is_subject,
        evidence=[
            embedded("Mark an X in the box for each tax that you are subject to:"),
            embedded("NYC tax"),
        ],
    )


@field_rule(
    target="ny.source_documents.it370_2025_fill_in.page_1.field_17",
    type="boolean",
    mode="user_entry",
)
def subject_to_yonkers_tax_checkbox(context):
    is_subject = fact(
        context,
        "subject_to_yonkers_tax_indicator",
        type="boolean",
        label="Mark an X in the box for each tax that you are subject to: Yonkers tax",
    )
    return value(
        is_subject,
        evidence=[
            embedded("Mark an X in the box for each tax that you are subject to:"),
            embedded("Yonkers tax"),
        ],
    )


@field_rule(
    target="ny.source_documents.it370_2025_fill_in.page_1.field_18",
    type="boolean",
    mode="user_entry",
)
def subject_to_mctmt_checkbox(context):
    is_subject = fact(
        context,
        "subject_to_mctmt_indicator",
        type="boolean",
        label="Mark an X in the box for each tax that you are subject to: MCTMT",
    )
    return value(
        is_subject,
        evidence=[
            embedded("Mark an X in the box for each tax that you are subject to:"),
            embedded("MCTMT"),
        ],
    )


@field_rule(
    target="ny.source_documents.it370_2025_fill_in.page_1.field_19",
    type="money",
    mode="user_entry",
)
def sales_and_use_tax_line_1(context):
    tax = fact(
        context,
        "sales_and_use_tax",
        type="money",
        label="Sales and use tax",
    )
    return value(
        tax,
        evidence=[
            embedded("1 Sales and use tax ....."),
        ],
    )


@field_rule(
    target="ny.source_documents.it370_2025_fill_in.page_1.field_20",
    type="money",
    mode="user_entry",
)
def total_payment_line_2(context):
    payment = fact(
        context,
        "total_payment",
        type="money",
        label="Total payment",
    )
    return value(
        payment,
        evidence=[
            embedded("2 Total payment ............"),
        ],
    )

@field_rule(
    target="ny.source_documents.it370_2025_fill_in.page_2.field_1",
    type="date",
    mode="user_entry",
)
def preparer_date(context):
    sig_date = fact(
        context,
        "preparer_signature_date",
        type="date",
        label="Date",
    )
    return value(
        sig_date,
        evidence=[
            embedded("Date:"),
        ],
    )


@field_rule(
    target="ny.source_documents.it370_2025_fill_in.page_2.field_2",
    type="text",
    mode="user_entry",
)
def preparer_nytprin_field(context):
    nytprin = fact(
        context,
        "preparer_nytprin",
        type="text",
        label="Preparer’s NYTPRIN",
    )
    return value(
        nytprin,
        evidence=[
            embedded("Preparer’s NYTPRIN"),
        ],
    )


@field_rule(
    target="ny.source_documents.it370_2025_fill_in.page_2.field_3",
    type="text",
    mode="user_entry",
)
def preparer_firm_name_field(context):
    firm_name = fact(
        context,
        "preparer_firm_name",
        type="text",
        label="Firm’s name (or yours, if self-employed)",
    )
    return value(
        firm_name,
        evidence=[
            embedded("Firm’s name (or yours, if self-employed)"),
        ],
    )


@field_rule(
    target="ny.source_documents.it370_2025_fill_in.page_2.field_4",
    type="text",
    mode="user_entry",
)
def preparer_address_line_1_field(context):
    address = fact(
        context,
        "preparer_address_line_1",
        type="text",
        label="Address",
    )
    return value(
        address,
        evidence=[
            embedded("Address"),
        ],
    )


@field_rule(
    target="ny.source_documents.it370_2025_fill_in.page_2.field_5",
    type="text",
    mode="user_entry",
)
def preparer_address_line_2_field(context):
    address_line_2 = fact(
        context,
        "preparer_address_line_2",
        type="text",
        label="Address (line 2)",
    )
    return value(
        address_line_2,
        evidence=[
            embedded("Address"),
        ],
    )

@field_rule(target='ny.source_documents.it370_2025_fill_in.page_2.field_6', type='text', mode='user_entry')
def preparer_email_address_field(context):
    email = fact(context, 'preparer_email_address', type='text', label='Email:')
    return value(email, evidence=[embedded('Email:')])

@field_rule(target='ny.source_documents.it370_2025_fill_in.page_2.field_7', type='text', mode='user_entry')
def preparer_ptin_or_ssn_field(context):
    ptin_or_ssn = fact(context, 'preparer_ptin_or_ssn', type='text', label='Preparer’s PTIN or SSN')
    return value(ptin_or_ssn, evidence=[embedded('Preparer’s PTIN or SSN')])

@field_rule(target='ny.source_documents.it370_2025_fill_in.page_2.field_8', type='text', mode='user_entry')
def preparer_ein_field(context):
    ein = fact(context, 'preparer_ein', type='text', label='Employer identification number')
    return value(ein, evidence=[embedded('Employer identification number')])

@field_rule(target='ny.source_documents.it370_2025_fill_in.page_2.field_9', type='text', mode='calculated', provides='it370_preparer_nytprin_exclusion_code')
def preparer_nytprin_exclusion_code_field(context):
    ev = [embedded('NYTPRIN'), embedded('excl. code'), embedded('You must enter a NYTPRIN or an exclusion\ncode.')]
    paid_preparer = field(context, 'ny.source_documents.it370_2025_fill_in.page_1.field_1', type='boolean')
    if not paid_preparer:
        return no_value(evidence=[embedded('NYTPRIN'), embedded('excl. code'), embedded('You must enter a NYTPRIN or an exclusion\ncode.')])
    nytprin = field(context, 'ny.source_documents.it370_2025_fill_in.page_2.field_2', type='text')
    if nytprin is not None:
        return no_value(evidence=[embedded('NYTPRIN'), embedded('excl. code'), embedded('You must enter a NYTPRIN or an exclusion\ncode.')])
    code = choice(context, 'paid_preparer_exemption_code', label='NYTPRIN exclusion code', options={'01': '01 Attorney', '02': '02 Employee of attorney', '03': '03 CPA', '04': '04 Employee of CPA', '05': '05 PA (Public Accountant)', '06': '06 Employee of PA', '07': '07 Enrolled agent', '08': '08 Employee of enrolled agent', '09': '09 Volunteer tax preparer', '10': '10 Employee of business preparing that business’ return'})
    if code is None:
        return no_value(evidence=[embedded('NYTPRIN'), embedded('excl. code'), embedded('You must enter a NYTPRIN or an exclusion\ncode.')])
    return value(code, evidence=[embedded('NYTPRIN'), embedded('excl. code'), embedded('You must enter a NYTPRIN or an exclusion\ncode.')])
