@field_rule(target="ca.source_documents.2025_3537.page_1.field_1", type="date", mode="user_entry")
def fiscal_year_begin_date(context):
    begin_date = fact(
        context,
        "fiscal_year_begin",
        type="date",
        label="Fiscal year beginning date",
        description="Beginning date of the LLC's fiscal year (leave blank for calendar year 2025).",
    )
    source = embedded("For calendar year 2025 or fiscal year beginning (mm/dd/yyyy)")
    if begin_date is None:
        return no_value(evidence=[source])
    return value(begin_date, evidence=[source])


@field_rule(target="ca.source_documents.2025_3537.page_1.field_2", type="date", mode="user_entry")
def fiscal_year_end_date(context):
    end_date = fact(
        context,
        "fiscal_year_end",
        type="date",
        label="Fiscal year ending date",
        description="Ending date of the LLC's fiscal year (leave blank for calendar year 2025).",
    )
    source = embedded(", and ending (mm/dd/yyyy)")
    if end_date is None:
        return no_value(evidence=[source])
    return value(end_date, evidence=[source])


@field_rule(target="ca.source_documents.2025_3537.page_1.field_3", type="text", mode="user_entry")
def limited_liability_company_name(context):
    name = fact(
        context,
        "llc_name",
        type="text",
        label="Limited liability company name",
        description="Legal name of the limited liability company.",
    )
    source = embedded("Limited liability company name")
    if name is None:
        return no_value(evidence=[source])
    return value(name, evidence=[source])


@field_rule(target="ca.source_documents.2025_3537.page_1.field_4", type="text", mode="user_entry")
def california_sos_file_number(context):
    sos_file_number = fact(
        context,
        "ca_sos_file_number",
        type="text",
        label="California Secretary of State (SOS) file number",
        description="California Secretary of State (SOS) file number assigned upon registration with the SOS.",
    )
    form_source = embedded("California Secretary of State (SOS) file number")
    instr_source = instruction(
        "ca.source_documents.2025_3537.section_0006",
        "enter the California Secretary of State (SOS) file number (assigned upon\nregistration with the SOS)",
    )
    if sos_file_number is None:
        return no_value(evidence=[form_source, instr_source])
    return value(sos_file_number, evidence=[form_source, instr_source])


@field_rule(target="ca.source_documents.2025_3537.page_1.field_5", type="text", mode="user_entry")
def doing_business_as_name(context):
    dba_name = fact(
        context,
        "doing_business_as_name",
        type="text",
        label="DBA",
        description="Doing Business As (DBA) name of the limited liability company, if any.",
    )
    source = embedded("DBA")
    if dba_name is None:
        return no_value(evidence=[source])
    return value(dba_name, evidence=[source])

@field_rule(target="ca.source_documents.2025_3537.page_1.field_6", type="text", mode="user_entry")
def fein_identification_number(context):
    val = fact(
        context,
        "fein",
        type="text",
        label="FEIN",
    )
    if val is None:
        return no_value(evidence=[embedded("FEIN")])
    return value(val, evidence=[embedded("FEIN")])

@field_rule(target="ca.source_documents.2025_3537.page_1.field_7", type="text", mode="user_entry")
def llc_street_address(context):
    val = fact(
        context,
        "street_address",
        type="text",
        label="Address (suite, room, PO Box, or PMB no.)",
    )
    if val is None:
        return no_value(evidence=[embedded("Address (suite, room, PO Box, or PMB no.)")])
    return value(val, evidence=[embedded("Address (suite, room, PO Box, or PMB no.)")])

@field_rule(target="ca.source_documents.2025_3537.page_1.field_8", type="text", mode="user_entry")
def llc_city(context):
    val = fact(
        context,
        "city",
        type="text",
        label="City",
    )
    if val is None:
        return no_value(evidence=[embedded("City")])
    return value(val, evidence=[embedded("City")])

@field_rule(target="ca.source_documents.2025_3537.page_1.field_9", type="text", mode="user_entry")
def llc_state(context):
    val = fact(
        context,
        "state",
        type="text",
        label="State",
    )
    if val is None:
        return no_value(evidence=[embedded("State")])
    return value(val, evidence=[embedded("State")])

@field_rule(target="ca.source_documents.2025_3537.page_1.field_10", type="text", mode="user_entry")
def llc_zip_code(context):
    val = fact(
        context,
        "zip_code",
        type="text",
        label="ZIP Code",
    )
    if val is None:
        return no_value(evidence=[embedded("ZIP Code")])
    return value(val, evidence=[embedded("ZIP Code")])

@field_rule(target="ca.source_documents.2025_3537.page_1.field_11", type="text", mode="user_entry")
def llc_telephone_number(context):
    val = fact(
        context,
        "telephone_number",
        type="text",
        label="Telephone",
    )
    if val is None:
        return no_value(evidence=[embedded("Telephone")])
    return value(val, evidence=[embedded("Telephone")])

@field_rule(target="ca.source_documents.2025_3537.page_1.field_12", type="money", mode="copied")
def nonconsenting_member_tax_payment_amount(context):
    source = instruction("ca.source_documents.2025_3537.section_0006", "Amount of payment – Get Form 568 Tax Booklet,\n(Specific Instructions – Schedule T) for the proper calculation of this tax.")
    label = embedded("Amount of payment")
    amount = semantic_value(context, "schedule_t_total_tax_due", type="money", blank="zero")
    if amount is None:
        return no_value(evidence=[label, source])
    if amount <= dollars(0):
        return no_value(evidence=[label, source])
    return value(amount, evidence=[label, source])
