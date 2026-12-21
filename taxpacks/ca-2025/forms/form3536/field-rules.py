@field_rule(target="ca.source_documents.2025_3536.page_1.field_1", type="date", mode="user_entry")
def fiscal_year_begin_date(context):
    source = embedded("For calendar year 2025 or fiscal year beginning (mm/dd/yyyy)")
    begin_date = fact(
        context,
        "fiscal_year_begin",
        type="date",
        label="Fiscal year beginning date",
        description="Beginning date of the LLC's fiscal year (mm/dd/yyyy), if filing on a fiscal year basis.",
    )
    if begin_date is None:
        return no_value(evidence=[source])
    return value(begin_date, evidence=[source])


@field_rule(target="ca.source_documents.2025_3536.page_1.field_2", type="date", mode="user_entry")
def fiscal_year_end_date(context):
    source = embedded(", and ending (mm/dd/yyyy)")
    end_date = fact(
        context,
        "fiscal_year_end",
        type="date",
        label="Fiscal year ending date",
        description="Ending date of the LLC's fiscal year (mm/dd/yyyy), if filing on a fiscal year basis.",
    )
    if end_date is None:
        return no_value(evidence=[source])
    return value(end_date, evidence=[source])


@field_rule(target="ca.source_documents.2025_3536.page_1.field_3", type="text", mode="user_entry")
def limited_liability_company_name(context):
    source = embedded("Limited liability company name")
    name = fact(
        context,
        "llc_name",
        type="text",
        label="Limited liability company name",
        description="Legal name of the limited liability company.",
    )
    if name is None:
        return no_value(evidence=[source])
    return value(name, evidence=[source])


@field_rule(target="ca.source_documents.2025_3536.page_1.field_4", type="text", mode="user_entry")
def california_sos_file_number(context):
    form_source = embedded("California Secretary of State (SOS) file number")
    instr_source = instruction(
        "ca.source_documents.2025_3536.section_0005",
        "enter the\nCalifornia Secretary of State (SOS) file number (assigned upon registration\nwith the SOS)",
    )
    sos_file_number = fact(
        context,
        "ca_sos_file_number",
        type="text",
        label="California Secretary of State (SOS) file number",
        description="California Secretary of State (SOS) file number assigned to the LLC upon registration with the SOS.",
    )
    if sos_file_number is None:
        return no_value(evidence=[form_source, instr_source])
    return value(sos_file_number, evidence=[form_source, instr_source])


@field_rule(target="ca.source_documents.2025_3536.page_1.field_5", type="text", mode="user_entry")
def doing_business_as_name(context):
    source = embedded("DBA")
    dba = fact(
        context,
        "doing_business_as_name",
        type="text",
        label="DBA",
        description="Doing Business As (DBA) name of the limited liability company, if applicable.",
    )
    if dba is None:
        return no_value(evidence=[source])
    return value(dba, evidence=[source])

@field_rule(target="ca.source_documents.2025_3536.page_1.field_6", type="text", mode="user_entry")
def federal_employer_identification_number(context):
    fein_val = fact(
        context,
        "fein",
        type="text",
        label="FEIN",
    )
    return value(
        fein_val,
        evidence=[
            embedded("FEIN")
        ],
    )

@field_rule(target="ca.source_documents.2025_3536.page_1.field_7", type="text", mode="user_entry")
def street_or_box_address(context):
    addr = fact(
        context,
        "street_address",
        type="text",
        label="Address (suite, room, PO box, or PMB no.)",
    )
    return value(
        addr,
        evidence=[
            embedded("Address (suite, room, PO Box, or PMB no.)")
        ],
    )

@field_rule(target="ca.source_documents.2025_3536.page_1.field_8", type="text", mode="user_entry")
def address_city_name(context):
    city_val = fact(
        context,
        "city",
        type="text",
        label="City",
    )
    return value(
        city_val,
        evidence=[
            embedded("City")
        ],
    )

@field_rule(target="ca.source_documents.2025_3536.page_1.field_9", type="text", mode="user_entry")
def address_state_code(context):
    state_val = fact(
        context,
        "state",
        type="text",
        label="State",
    )
    return value(
        state_val,
        evidence=[
            embedded("State")
        ],
    )

@field_rule(target="ca.source_documents.2025_3536.page_1.field_10", type="text", mode="user_entry")
def address_zip_postal_code(context):
    zip_val = fact(
        context,
        "zip_code",
        type="text",
        label="ZIP code",
    )
    return value(
        zip_val,
        evidence=[
            embedded("ZIP Code")
        ],
    )

@field_rule(target="ca.source_documents.2025_3536.page_1.field_11", type="text", mode="user_entry")
def llc_telephone_number(context):
    phone = fact(
        context,
        "telephone_number",
        type="text",
        label="Telephone",
        description="LLC telephone number (10 digits)",
    )
    return value(
        phone,
        evidence=[embedded("Telephone number. Enter 10 digits")],
    )

@field_rule(target="ca.source_documents.2025_3536.page_1.field_12", type="money", mode="user_entry")
def llc_estimated_fee_payment_amount(context):
    amount = fact(
        context,
        "llc_estimated_fee_payment",
        type="money",
        label="Amount of LLC estimated fee being paid with form FTB 3536",
        description="The estimated 2025 LLC fee you expect to enter on Form 568, Side 1, line 2. You may estimate it using the prior year Schedule IW (LLC Income Worksheet) from the 2024 Form 568 booklet with expected 2025 income. Do not include the annual LLC tax.",
    )
    return value(
        amount,
        evidence=[
            embedded("Amount of payment"),
            instruction(
                "ca.source_documents.2025_3536.section_0007",
                "This is the amount you expect to enter on the LLC’s 2025 Form 568,\nLimited Liability Company Return of Income, Side 1, line 2, Limited Liability\nCompany fee.",
            ),
        ],
    )
