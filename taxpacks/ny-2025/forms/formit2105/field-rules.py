@field_rule(
    target="ny.source_documents.it2105_2025_fill_in.page_1.field_1",
    type="text",
    mode="user_entry",
)
def voucher_taxpayer_ssn(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Full SSN or taxpayer ID number",
        description="Your entire Social Security number or taxpayer identification number",
    )
    return value(ssn, evidence=[embedded("Full SSN or taxpayer ID number")])


@field_rule(
    target="ny.source_documents.it2105_2025_fill_in.page_1.field_2",
    type="text",
    mode="user_entry",
)
def voucher_taxpayer_first_name_and_middle_initial(context):
    first_name_mi = fact(
        context,
        "taxpayer_first_name",
        type="text",
        label="Taxpayer’s first name and middle initial",
        description="Your first name and middle initial",
    )
    return value(
        first_name_mi,
        evidence=[embedded("Taxpayer’s first name and middle initial")],
    )


@field_rule(
    target="ny.source_documents.it2105_2025_fill_in.page_1.field_3",
    type="text",
    mode="user_entry",
)
def voucher_taxpayer_last_name(context):
    last_name = fact(
        context,
        "taxpayer_last_name",
        type="text",
        label="Taxpayer’s last name",
        description="Your last name",
    )
    return value(last_name, evidence=[embedded("Taxpayer’s last name")])


@field_rule(
    target="ny.source_documents.it2105_2025_fill_in.page_1.field_4",
    type="text",
    mode="user_entry",
)
def voucher_taxpayer_street_address(context):
    street_address = fact(
        context,
        "taxpayer_street_address",
        type="text",
        label="Mailing address (number and street or PO Box; see instructions)",
        description="Mailing address (number and street or PO Box)",
    )
    return value(
        street_address,
        evidence=[
            embedded(
                "Mailing address (number and street or PO Box; see instructions)"
            )
        ],
    )


@field_rule(
    target="ny.source_documents.it2105_2025_fill_in.page_1.field_5",
    type="text",
    mode="user_entry",
)
def voucher_taxpayer_apartment_number(context):
    apartment_number = fact(
        context,
        "taxpayer_apartment_number",
        type="text",
        label="Apartment number",
        description="Apartment number",
    )
    return value(apartment_number, evidence=[embedded("Apartment number")])

@field_rule(
    target="ny.source_documents.it2105_2025_fill_in.page_1.field_6",
    type="text",
    mode="user_entry",
)
def voucher_taxpayer_city(context):
    city = fact(
        context,
        "taxpayer_city",
        type="text",
        label="City, village, or post office",
        description="City, village, or post office",
    )
    return value(city, evidence=[embedded("City, village, or post office")])


@field_rule(
    target="ny.source_documents.it2105_2025_fill_in.page_1.field_7",
    type="text",
    mode="user_entry",
)
def voucher_taxpayer_state(context):
    state = fact(
        context,
        "taxpayer_state",
        type="text",
        label="State",
        description="State",
    )
    return value(state, evidence=[embedded("State")])


@field_rule(
    target="ny.source_documents.it2105_2025_fill_in.page_1.field_8",
    type="text",
    mode="user_entry",
)
def voucher_taxpayer_zip_code(context):
    zip_code = fact(
        context,
        "taxpayer_zip_code",
        type="text",
        label="ZIP code",
        description="ZIP code",
    )
    return value(zip_code, evidence=[embedded("ZIP code")])


@field_rule(
    target="ny.source_documents.it2105_2025_fill_in.page_1.field_9",
    type="text",
    mode="user_entry",
)
def voucher_taxpayer_email(context):
    email = fact(
        context,
        "taxpayer_email",
        type="text",
        label="Taxpayer’s email address",
        description="Taxpayer’s email address",
    )
    return value(email, evidence=[embedded("Taxpayer’s email address")])


@field_rule(
    target="ny.source_documents.it2105_2025_fill_in.page_1.field_10",
    type="text",
    mode="user_entry",
)
def voucher_special_condition_code(context):
    code = fact(
        context,
        "special_condition_code",
        type="text",
        label="Enter your 2-character special condition code if applicable (see instr.)",
        description="Enter your 2-character special condition code if applicable",
    )
    return value(code, evidence=[embedded("Enter your 2-character special")])

@field_rule(
    target="ny.source_documents.it2105_2025_fill_in.page_1.field_11",
    type="money",
    mode="user_entry",
)
def voucher_estimated_tax_payment_nys(context):
    amount = fact(
        context,
        "estimated_tax_payment_nys",
        type="money",
        label="New York State",
        description="Estimated New York State tax payment",
    )
    return value(amount, evidence=[embedded("New York State")])


@field_rule(
    target="ny.source_documents.it2105_2025_fill_in.page_1.field_12",
    type="money",
    mode="user_entry",
)
def voucher_estimated_tax_payment_nyc(context):
    amount = fact(
        context,
        "estimated_tax_payment_nyc",
        type="money",
        label="New York City",
        description="Estimated New York City tax payment",
    )
    return value(amount, evidence=[embedded("New York City")])


@field_rule(
    target="ny.source_documents.it2105_2025_fill_in.page_1.field_13",
    type="money",
    mode="user_entry",
)
def voucher_estimated_tax_payment_yonkers(context):
    amount = fact(
        context,
        "estimated_tax_payment_yonkers",
        type="money",
        label="Yonkers",
        description="Estimated Yonkers tax payment",
    )
    return value(amount, evidence=[embedded("Yonkers")])


@field_rule(
    target="ny.source_documents.it2105_2025_fill_in.page_1.field_14",
    type="money",
    mode="user_entry",
)
def voucher_estimated_tax_payment_mctmt(context):
    amount = fact(
        context,
        "estimated_tax_payment_mctmt",
        type="money",
        label="MCTMT",
        description="Estimated MCTMT payment",
    )
    return value(amount, evidence=[embedded("MCTMT")])


@field_rule(
    target="ny.source_documents.it2105_2025_fill_in.page_1.field_15",
    type="money",
    mode="calculated",
    provides="total_estimated_tax_payment",
)
def voucher_total_estimated_tax_payment(context):
    nys = field(
        context,
        "ny.source_documents.it2105_2025_fill_in.page_1.field_11",
        type="money",
    )
    nyc = field(
        context,
        "ny.source_documents.it2105_2025_fill_in.page_1.field_12",
        type="money",
    )
    yonkers = field(
        context,
        "ny.source_documents.it2105_2025_fill_in.page_1.field_13",
        type="money",
    )
    mctmt = field(
        context,
        "ny.source_documents.it2105_2025_fill_in.page_1.field_14",
        type="money",
    )
    if nys is None and nyc is None and yonkers is None and mctmt is None:
        return no_value(
            evidence=[
                embedded("Total payment"),
                instruction(
                    "ny.source_documents.it2105i_2025.section_0015",
                    "If there is no amount to be entered,\nleave blank.",
                ),
            ]
        )

    nys_amt = field(
        context,
        "ny.source_documents.it2105_2025_fill_in.page_1.field_11",
        type="money",
        blank="zero",
    )
    nyc_amt = field(
        context,
        "ny.source_documents.it2105_2025_fill_in.page_1.field_12",
        type="money",
        blank="zero",
    )
    yonkers_amt = field(
        context,
        "ny.source_documents.it2105_2025_fill_in.page_1.field_13",
        type="money",
        blank="zero",
    )
    mctmt_amt = field(
        context,
        "ny.source_documents.it2105_2025_fill_in.page_1.field_14",
        type="money",
        blank="zero",
    )
    total = nys_amt + nyc_amt + yonkers_amt + mctmt_amt
    return value(
        total,
        evidence=[
            embedded("Total payment"),
            instruction(
                "ny.source_documents.it2105i_2025.section_0015",
                "Be sure to separately enter the amounts for\nNew York State, New York City, Yonkers, and MCTMT; then enter the\ntotal in the Total payment box.",
            ),
        ],
    )
