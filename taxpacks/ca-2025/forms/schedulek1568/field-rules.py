@field_rule(target="ca.source_documents.2025_568_k_1.page_1.field_1", type="date", mode="copied")
def fiscal_year_beginning_date(context):
    source = embedded("For calendar year 2025, or fiscal year beginning (mm/dd/yyyy)")
    begin_date = fact(
        context,
        "fiscal_year_begin",
        type="date",
        label="Fiscal year beginning date",
        description="Beginning date of the LLC's fiscal year (leave blank for calendar year 2025).",
    )
    if begin_date is None:
        return no_value(evidence=[source])
    return value(begin_date, evidence=[source])


@field_rule(target="ca.source_documents.2025_568_k_1.page_1.field_2", type="date", mode="copied")
def fiscal_year_ending_date(context):
    source = embedded("and ending (mm/dd/yyyy)")
    end_date = fact(
        context,
        "fiscal_year_end",
        type="date",
        label="Fiscal year ending date",
        description="Ending date of the LLC's fiscal year (leave blank for calendar year 2025).",
    )
    if end_date is None:
        return no_value(evidence=[source])
    return value(end_date, evidence=[source])


@field_rule(target="ca.source_documents.2025_568_k_1.page_1.field_3", type="text", mode="user_entry")
def member_name(context):
    source = embedded("Member’s name")
    name = fact(
        context,
        "member_name",
        type="text",
        label="Member's name",
        description="Name of the LLC member.",
    )
    if name is None:
        return no_value(evidence=[source])
    return value(name, evidence=[source])


@field_rule(target="ca.source_documents.2025_568_k_1.page_1.field_4", type="text", mode="user_entry")
def member_identifying_number(context):
    source = embedded("Member’s identifying number")
    tin = fact(
        context,
        "member_tin",
        type="text",
        label="Member's identifying number",
        description="SSN, ITIN, FEIN, or other taxpayer identification number of the LLC member.",
    )
    if tin is None:
        return no_value(evidence=[source])
    return value(tin, evidence=[source])


@field_rule(target="ca.source_documents.2025_568_k_1.page_1.field_5", type="text", mode="user_entry")
def member_street_address(context):
    source = embedded("Member's Address")
    address = fact(
        context,
        "member_street_address",
        type="text",
        label="Member's street address",
        description="Street address of the LLC member.",
    )
    if address is None:
        return no_value(evidence=[source])
    return value(address, evidence=[source])

@field_rule(target="ca.source_documents.2025_568_k_1.page_1.field_6", type="text", mode="user_entry")
def member_city(context):
    source = embedded("Member's City")
    city = fact(
        context,
        "member_city",
        type="text",
        label="Member's city",
        description="City of the LLC member's address.",
    )
    if city is None:
        return no_value(evidence=[source])
    return value(city, evidence=[source])


@field_rule(target="ca.source_documents.2025_568_k_1.page_1.field_7", type="text", mode="user_entry")
def member_state(context):
    source = embedded("Member's two-letter state abbreviation")
    state = fact(
        context,
        "member_state",
        type="text",
        label="Member's state",
        description="Two-letter state abbreviation for the LLC member's address.",
    )
    if state is None:
        return no_value(evidence=[source])
    return value(state, evidence=[source])


@field_rule(target="ca.source_documents.2025_568_k_1.page_1.field_8", type="text", mode="user_entry")
def member_zip_code(context):
    source = embedded("Member's Zip code")
    zip_code = fact(
        context,
        "member_zip_code",
        type="text",
        label="Member's ZIP code",
        description="ZIP code of the LLC member's address.",
    )
    if zip_code is None:
        return no_value(evidence=[source])
    return value(zip_code, evidence=[source])


@field_rule(target="ca.source_documents.2025_568_k_1.page_1.field_9", type="text", mode="copied")
def llc_fein(context):
    source = embedded("LLC’s FEIN")
    llc_fein_value = fact(
        context,
        "fein",
        type="text",
        label="LLC's FEIN",
        description="Federal Employer Identification Number (FEIN) of the LLC.",
    )
    if llc_fein_value is None:
        return no_value(evidence=[source])
    return value(llc_fein_value, evidence=[source])


@field_rule(target="ca.source_documents.2025_568_k_1.page_1.field_10", type="text", mode="copied")
def llc_ca_sos_file_number(context):
    source = embedded("California Secretary of State file number")
    sos_file_number = fact(
        context,
        "ca_sos_file_number",
        type="text",
        label="California Secretary of State file number",
        description="California Secretary of State (SOS) file number of the LLC.",
    )
    if sos_file_number is None:
        return no_value(evidence=[source])
    return value(sos_file_number, evidence=[source])

@field_rule(target="ca.source_documents.2025_568_k_1.page_1.field_11", type="text", mode="user_entry")
def llc_name(context):
    source = embedded("LLC’s name")
    name = fact(
        context,
        "llc_name",
        type="text",
        label="LLC's name",
        description="Name of the limited liability company.",
    )
    if name is None:
        return no_value(evidence=[source])
    return value(name, evidence=[source])


@field_rule(target="ca.source_documents.2025_568_k_1.page_1.field_12", type="text", mode="copied")
def llc_street_address(context):
    source = embedded("LLC's Address")
    address = fact(
        context,
        "street_address",
        type="text",
        label="LLC's street address",
        description="Street address of the LLC (suite, room, PO box, or PMB no.).",
    )
    if address is None:
        return no_value(evidence=[source])
    return value(address, evidence=[source])


@field_rule(target="ca.source_documents.2025_568_k_1.page_1.field_13", type="text", mode="copied")
def llc_city(context):
    source = embedded("LLC's City")
    city_name = fact(
        context,
        "city",
        type="text",
        label="LLC's city",
        description="City of the LLC's address.",
    )
    if city_name is None:
        return no_value(evidence=[source])
    return value(city_name, evidence=[source])


@field_rule(target="ca.source_documents.2025_568_k_1.page_1.field_14", type="text", mode="copied")
def llc_state(context):
    source = embedded("LLC's two-letter state abbreviation")
    state_abbrev = fact(
        context,
        "state",
        type="text",
        label="LLC's state",
        description="Two-letter state abbreviation for the LLC's address.",
    )
    if state_abbrev is None:
        return no_value(evidence=[source])
    return value(state_abbrev, evidence=[source])


@field_rule(target="ca.source_documents.2025_568_k_1.page_1.field_15", type="text", mode="copied")
def llc_zip_code(context):
    source = embedded("LLC's Zip code")
    postal_code = fact(
        context,
        "zip_code",
        type="text",
        label="LLC's ZIP code",
        description="ZIP code of the LLC's address.",
    )
    if postal_code is None:
        return no_value(evidence=[source])
    return value(postal_code, evidence=[source])

@field_rule(target="ca.source_documents.2025_568_k_1.page_1.field_16", type="choice", mode="choice")
def schedule_k1_568_member_entity_type_individual(context):
    entity_type = choice(
        context,
        "member_entity_type",
        label="Member's entity type",
        options={
            "individual": "Individual",
            "s_corporation": "S Corporation",
            "estate_trust": "Estate/Trust",
            "c_corporation": "C Corporation",
            "general_partnership": "General Partnership",
            "limited_partnership": "Limited Partnership",
            "llp": "LLP",
            "llc": "LLC",
            "ira_keogh_sep": "IRA/Keogh/SEP",
            "exempt_organization": "Exempt Organization",
            "disregarded_entity": "Disregarded Entity (DE)",
        },
    )
    source = embedded("A What type of entity is this member? \u2022 See instructions.")
    option_text = embedded("(1) \u2022\u2002Individual")
    if entity_type == "individual":
        return value("individual", evidence=[source, option_text])
    return no_value(evidence=[source, option_text])


@field_rule(target="ca.source_documents.2025_568_k_1.page_1.field_17", type="choice", mode="choice")
def schedule_k1_568_member_entity_type_s_corporation(context):
    entity_type = choice(
        context,
        "member_entity_type",
        label="Member's entity type",
        options={
            "individual": "Individual",
            "s_corporation": "S Corporation",
            "estate_trust": "Estate/Trust",
            "c_corporation": "C Corporation",
            "general_partnership": "General Partnership",
            "limited_partnership": "Limited Partnership",
            "llp": "LLP",
            "llc": "LLC",
            "ira_keogh_sep": "IRA/Keogh/SEP",
            "exempt_organization": "Exempt Organization",
            "disregarded_entity": "Disregarded Entity (DE)",
        },
    )
    source = embedded("A What type of entity is this member? \u2022 See instructions.")
    option_text = embedded("(2) \u2022\u2002S Corporation")
    if entity_type == "s_corporation":
        return value("s_corporation", evidence=[source, option_text])
    return no_value(evidence=[source, option_text])


@field_rule(target="ca.source_documents.2025_568_k_1.page_1.field_18", type="choice", mode="choice")
def schedule_k1_568_member_entity_type_estate_trust(context):
    entity_type = choice(
        context,
        "member_entity_type",
        label="Member's entity type",
        options={
            "individual": "Individual",
            "s_corporation": "S Corporation",
            "estate_trust": "Estate/Trust",
            "c_corporation": "C Corporation",
            "general_partnership": "General Partnership",
            "limited_partnership": "Limited Partnership",
            "llp": "LLP",
            "llc": "LLC",
            "ira_keogh_sep": "IRA/Keogh/SEP",
            "exempt_organization": "Exempt Organization",
            "disregarded_entity": "Disregarded Entity (DE)",
        },
    )
    source = embedded("A What type of entity is this member? \u2022 See instructions.")
    option_text = embedded("(3) \u2022\u2002Estate/Trust")
    if entity_type == "estate_trust":
        return value("estate_trust", evidence=[source, option_text])
    return no_value(evidence=[source, option_text])


@field_rule(target="ca.source_documents.2025_568_k_1.page_1.field_19", type="choice", mode="choice")
def schedule_k1_568_member_entity_type_c_corporation(context):
    entity_type = choice(
        context,
        "member_entity_type",
        label="Member's entity type",
        options={
            "individual": "Individual",
            "s_corporation": "S Corporation",
            "estate_trust": "Estate/Trust",
            "c_corporation": "C Corporation",
            "general_partnership": "General Partnership",
            "limited_partnership": "Limited Partnership",
            "llp": "LLP",
            "llc": "LLC",
            "ira_keogh_sep": "IRA/Keogh/SEP",
            "exempt_organization": "Exempt Organization",
            "disregarded_entity": "Disregarded Entity (DE)",
        },
    )
    source = embedded("A What type of entity is this member? \u2022 See instructions.")
    option_text = embedded("(4) \u2022\u2002C Corporation")
    if entity_type == "c_corporation":
        return value("c_corporation", evidence=[source, option_text])
    return no_value(evidence=[source, option_text])


@field_rule(target="ca.source_documents.2025_568_k_1.page_1.field_20", type="choice", mode="choice")
def schedule_k1_568_member_entity_type_general_partnership(context):
    entity_type = choice(
        context,
        "member_entity_type",
        label="Member's entity type",
        options={
            "individual": "Individual",
            "s_corporation": "S Corporation",
            "estate_trust": "Estate/Trust",
            "c_corporation": "C Corporation",
            "general_partnership": "General Partnership",
            "limited_partnership": "Limited Partnership",
            "llp": "LLP",
            "llc": "LLC",
            "ira_keogh_sep": "IRA/Keogh/SEP",
            "exempt_organization": "Exempt Organization",
            "disregarded_entity": "Disregarded Entity (DE)",
        },
    )
    source = embedded("A What type of entity is this member? \u2022 See instructions.")
    option_text = embedded("(5) \u2022\u2002General Partnership")
    if entity_type == "general_partnership":
        return value("general_partnership", evidence=[source, option_text])
    return no_value(evidence=[source, option_text])


@field_rule(target="ca.source_documents.2025_568_k_1.page_1.field_21", type="choice", mode="choice")
def schedule_k1_568_member_entity_type_limited_partnership(context):
    entity_type = choice(
        context,
        "member_entity_type",
        label="Member's entity type",
        options={
            "individual": "Individual",
            "s_corporation": "S Corporation",
            "estate_trust": "Estate/Trust",
            "c_corporation": "C Corporation",
            "general_partnership": "General Partnership",
            "limited_partnership": "Limited Partnership",
            "llp": "LLP",
            "llc": "LLC",
            "ira_keogh_sep": "IRA/Keogh/SEP",
            "exempt_organization": "Exempt Organization",
            "disregarded_entity": "Disregarded Entity (DE)",
        },
    )
    source = embedded("A What type of entity is this member? \u2022 See instructions.")
    option_text = embedded("(6) \u2022\u2002Limited Partnership")
    if entity_type == "limited_partnership":
        return value("limited_partnership", evidence=[source, option_text])
    return no_value(evidence=[source, option_text])


@field_rule(target="ca.source_documents.2025_568_k_1.page_1.field_22", type="choice", mode="choice")
def schedule_k1_568_member_entity_type_llp(context):
    entity_type = choice(
        context,
        "member_entity_type",
        label="Member's entity type",
        options={
            "individual": "Individual",
            "s_corporation": "S Corporation",
            "estate_trust": "Estate/Trust",
            "c_corporation": "C Corporation",
            "general_partnership": "General Partnership",
            "limited_partnership": "Limited Partnership",
            "llp": "LLP",
            "llc": "LLC",
            "ira_keogh_sep": "IRA/Keogh/SEP",
            "exempt_organization": "Exempt Organization",
            "disregarded_entity": "Disregarded Entity (DE)",
        },
    )
    source = embedded("A What type of entity is this member? \u2022 See instructions.")
    option_text = embedded("(7) \u2022\u2002LLP")
    if entity_type == "llp":
        return value("llp", evidence=[source, option_text])
    return no_value(evidence=[source, option_text])


@field_rule(target="ca.source_documents.2025_568_k_1.page_1.field_23", type="choice", mode="choice")
def schedule_k1_568_member_entity_type_llc(context):
    entity_type = choice(
        context,
        "member_entity_type",
        label="Member's entity type",
        options={
            "individual": "Individual",
            "s_corporation": "S Corporation",
            "estate_trust": "Estate/Trust",
            "c_corporation": "C Corporation",
            "general_partnership": "General Partnership",
            "limited_partnership": "Limited Partnership",
            "llp": "LLP",
            "llc": "LLC",
            "ira_keogh_sep": "IRA/Keogh/SEP",
            "exempt_organization": "Exempt Organization",
            "disregarded_entity": "Disregarded Entity (DE)",
        },
    )
    source = embedded("A What type of entity is this member? \u2022 See instructions.")
    option_text = embedded("(8) \u2022\u2002LLC")
    if entity_type == "llc":
        return value("llc", evidence=[source, option_text])
    return no_value(evidence=[source, option_text])


@field_rule(target="ca.source_documents.2025_568_k_1.page_1.field_24", type="choice", mode="choice")
def schedule_k1_568_member_entity_type_ira_keogh_sep(context):
    entity_type = choice(
        context,
        "member_entity_type",
        label="Member's entity type",
        options={
            "individual": "Individual",
            "s_corporation": "S Corporation",
            "estate_trust": "Estate/Trust",
            "c_corporation": "C Corporation",
            "general_partnership": "General Partnership",
            "limited_partnership": "Limited Partnership",
            "llp": "LLP",
            "llc": "LLC",
            "ira_keogh_sep": "IRA/Keogh/SEP",
            "exempt_organization": "Exempt Organization",
            "disregarded_entity": "Disregarded Entity (DE)",
        },
    )
    source = embedded("A What type of entity is this member? \u2022 See instructions.")
    option_text = embedded("(9) \u2022\u2002IRA/Keogh/SEP")
    if entity_type == "ira_keogh_sep":
        return value("ira_keogh_sep", evidence=[source, option_text])
    return no_value(evidence=[source, option_text])


@field_rule(target="ca.source_documents.2025_568_k_1.page_1.field_25", type="choice", mode="choice")
def schedule_k1_568_member_entity_type_exempt_organization(context):
    entity_type = choice(
        context,
        "member_entity_type",
        label="Member's entity type",
        options={
            "individual": "Individual",
            "s_corporation": "S Corporation",
            "estate_trust": "Estate/Trust",
            "c_corporation": "C Corporation",
            "general_partnership": "General Partnership",
            "limited_partnership": "Limited Partnership",
            "llp": "LLP",
            "llc": "LLC",
            "ira_keogh_sep": "IRA/Keogh/SEP",
            "exempt_organization": "Exempt Organization",
            "disregarded_entity": "Disregarded Entity (DE)",
        },
    )
    source = embedded("A What type of entity is this member? \u2022 See instructions.")
    option_text = embedded("(10) \u2022\u2002Exempt Organization")
    if entity_type == "exempt_organization":
        return value("exempt_organization", evidence=[source, option_text])
    return no_value(evidence=[source, option_text])


@field_rule(target="ca.source_documents.2025_568_k_1.page_1.field_26", type="choice", mode="choice")
def schedule_k1_568_member_entity_type_disregarded_entity(context):
    entity_type = choice(
        context,
        "member_entity_type",
        label="Member's entity type",
        options={
            "individual": "Individual",
            "s_corporation": "S Corporation",
            "estate_trust": "Estate/Trust",
            "c_corporation": "C Corporation",
            "general_partnership": "General Partnership",
            "limited_partnership": "Limited Partnership",
            "llp": "LLP",
            "llc": "LLC",
            "ira_keogh_sep": "IRA/Keogh/SEP",
            "exempt_organization": "Exempt Organization",
            "disregarded_entity": "Disregarded Entity (DE)",
        },
    )
    source = embedded("A What type of entity is this member? \u2022 See instructions.")
    option_text = embedded("(11a) \u2022\u2002Disregarded Entity (DE)")
    if entity_type == "disregarded_entity":
        return value("disregarded_entity", evidence=[source, option_text])
    return no_value(evidence=[source, option_text])


@field_rule(target="ca.source_documents.2025_568_k_1.page_1.field_27", type="text", mode="user_entry")
def schedule_k1_568_member_disregarded_entity_owner_name(context):
    de_option = field(
        context,
        "ca.source_documents.2025_568_k_1.page_1.field_26",
        type="choice",
    )
    de_source = embedded("(11a) \u2022\u2002Disregarded Entity (DE)")
    name_source = embedded("(11b) DE owner\u2019s name")
    if de_option != "disregarded_entity":
        return no_value(evidence=[de_source, name_source])
    result = fact(
        context,
        "member_disregarded_entity_owner_name",
        type="text",
        label="Disregarded entity owner's name",
    )
    return value(result, evidence=[de_source, name_source])


@field_rule(target="ca.source_documents.2025_568_k_1.page_1.field_28", type="text", mode="user_entry")
def schedule_k1_568_member_disregarded_entity_owner_tin(context):
    de_option = field(
        context,
        "ca.source_documents.2025_568_k_1.page_1.field_26",
        type="choice",
    )
    de_source = embedded("(11a) \u2022\u2002Disregarded Entity (DE)")
    tin_source = embedded("(11c) DE owner\u2019s TIN")
    if de_option != "disregarded_entity":
        return no_value(evidence=[de_source, tin_source])
    result = fact(
        context,
        "member_disregarded_entity_owner_tin",
        type="text",
        label="Disregarded entity owner's TIN",
    )
    return value(result, evidence=[de_source, tin_source])

@field_rule(target="ca.source_documents.2025_568_k_1.page_1.field_29", type="choice", mode="choice")
def schedule_k1_568_member_is_foreign_yes(context):
    selected = choice(
        context,
        "member_is_foreign",
        label="Is this member a foreign member?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "yes":
        return value("yes", evidence=[embedded("B Is this member a foreign member?"), embedded("Yes")])
    return no_value(evidence=[embedded("B Is this member a foreign member?"), embedded("Yes")])

@field_rule(target="ca.source_documents.2025_568_k_1.page_1.field_30", type="choice", mode="choice")
def schedule_k1_568_member_is_foreign_no(context):
    selected = choice(
        context,
        "member_is_foreign",
        label="Is this member a foreign member?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "no":
        return value("no", evidence=[embedded("B Is this member a foreign member?"), embedded("No")])
    return no_value(evidence=[embedded("B Is this member a foreign member?"), embedded("No")])

@field_rule(target="ca.source_documents.2025_568_k_1.page_1.field_31", type="text", mode="user_entry")
def schedule_k1_568_member_profit_percentage_beginning_integer(context):
    result = fact(
        context,
        "member_profit_percentage_beginning_integer",
        type="text",
        label="Profit (i) Beginning (digits before decimal)",
    )
    return value(
        result,
        evidence=[
            embedded("C Enter member’s percentage (without regard to special allocations) of:"),
            embedded("Profit"),
            embedded("(i) Beginning"),
        ],
    )

@field_rule(target="ca.source_documents.2025_568_k_1.page_1.field_32", type="text", mode="user_entry")
def schedule_k1_568_member_profit_percentage_beginning_decimal(context):
    result = fact(
        context,
        "member_profit_percentage_beginning_decimal",
        type="text",
        label="Profit (i) Beginning (digits after decimal)",
    )
    return value(
        result,
        evidence=[
            embedded("C Enter member’s percentage (without regard to special allocations) of:"),
            embedded("Profit"),
            embedded("(i) Beginning"),
        ],
    )

@field_rule(target="ca.source_documents.2025_568_k_1.page_1.field_33", type="text", mode="user_entry")
def schedule_k1_568_member_profit_percentage_ending_integer(context):
    result = fact(
        context,
        "member_profit_percentage_ending_integer",
        type="text",
        label="Profit (ii) Ending (digits before decimal)",
    )
    return value(
        result,
        evidence=[
            embedded("C Enter member’s percentage (without regard to special allocations) of:"),
            embedded("Profit"),
            embedded("(ii) Ending"),
        ],
    )

@field_rule(target="ca.source_documents.2025_568_k_1.page_1.field_34", type="text", mode="user_entry")
def schedule_k1_568_member_profit_percentage_ending_decimal(context):
    result = fact(
        context,
        "member_profit_percentage_ending_decimal",
        type="text",
        label="Profit (ii) Ending (digits after decimal)",
    )
    return value(
        result,
        evidence=[
            embedded("C Enter member’s percentage (without regard to special allocations) of:"),
            embedded("Profit"),
            embedded("(ii) Ending"),
        ],
    )

@field_rule(target="ca.source_documents.2025_568_k_1.page_1.field_35", type="text", mode="user_entry")
def schedule_k1_568_member_loss_percentage_beginning_integer(context):
    result = fact(
        context,
        "member_loss_percentage_beginning_integer",
        type="text",
        label="Loss (i) Beginning (digits before decimal)",
    )
    return value(
        result,
        evidence=[
            embedded("Loss"),
            embedded("(i) Beginning"),
        ],
    )

@field_rule(target="ca.source_documents.2025_568_k_1.page_1.field_36", type="text", mode="user_entry")
def schedule_k1_568_member_loss_percentage_beginning_decimal(context):
    result = fact(
        context,
        "member_loss_percentage_beginning_decimal",
        type="text",
        label="Loss (i) Beginning (digits after decimal)",
    )
    return value(
        result,
        evidence=[
            embedded("Loss"),
            embedded("(i) Beginning"),
        ],
    )

@field_rule(target="ca.source_documents.2025_568_k_1.page_1.field_37", type="text", mode="user_entry")
def schedule_k1_568_member_loss_percentage_ending_integer(context):
    result = fact(
        context,
        "member_loss_percentage_ending_integer",
        type="text",
        label="Loss (ii) Ending (digits before decimal)",
    )
    return value(
        result,
        evidence=[
            embedded("Loss"),
            embedded("(ii) Ending"),
        ],
    )

@field_rule(target="ca.source_documents.2025_568_k_1.page_1.field_38", type="text", mode="user_entry")
def schedule_k1_568_member_loss_percentage_ending_decimal(context):
    result = fact(
        context,
        "member_loss_percentage_ending_decimal",
        type="text",
        label="Loss (ii) Ending (digits after decimal)",
    )
    return value(
        result,
        evidence=[
            embedded("Loss"),
            embedded("(ii) Ending"),
        ],
    )

@field_rule(target="ca.source_documents.2025_568_k_1.page_1.field_39", type="text", mode="user_entry")
def schedule_k1_568_member_capital_percentage_beginning_integer(context):
    result = fact(
        context,
        "member_capital_percentage_beginning_integer",
        type="text",
        label="Capital (i) Beginning (digits before decimal)",
    )
    return value(
        result,
        evidence=[
            embedded("Capital"),
            embedded("(i) Beginning"),
        ],
    )

@field_rule(target="ca.source_documents.2025_568_k_1.page_1.field_40", type="text", mode="user_entry")
def schedule_k1_568_member_capital_percentage_beginning_decimal(context):
    result = fact(
        context,
        "member_capital_percentage_beginning_decimal",
        type="text",
        label="Capital (i) Beginning (digits after decimal)",
    )
    return value(
        result,
        evidence=[
            embedded("Capital"),
            embedded("(i) Beginning"),
        ],
    )

@field_rule(target="ca.source_documents.2025_568_k_1.page_1.field_41", type="text", mode="user_entry")
def schedule_k1_568_member_capital_percentage_ending_integer(context):
    result = fact(
        context,
        "member_capital_percentage_ending_integer",
        type="text",
        label="Capital (ii) Ending (digits before decimal)",
    )
    return value(
        result,
        evidence=[
            embedded("Capital"),
            embedded("(ii) Ending"),
        ],
    )

@field_rule(target="ca.source_documents.2025_568_k_1.page_1.field_42", type="text", mode="user_entry")
def schedule_k1_568_member_capital_percentage_ending_decimal(context):
    result = fact(
        context,
        "member_capital_percentage_ending_decimal",
        type="text",
        label="Capital (ii) Ending (digits after decimal)",
    )
    return value(
        result,
        evidence=[
            embedded("Capital"),
            embedded("(ii) Ending"),
        ],
    )

@field_rule(target="ca.source_documents.2025_568_k_1.page_1.field_43", type="choice", mode="choice")
def schedule_k1_568_member_percentage_decrease_reason_sale(context):
    selected = choice(
        context,
        "member_percentage_decrease_reason",
        label="Reason for decrease in percentage",
        options={
            "exchange": "Exchange of LLC interest",
            "sale": "Sale",
        },
    )
    if selected == "sale":
        return value("sale", evidence=[embedded("Check if decrease is due to: •\u2002Sale or •\u2002Exchange of LLC interest.")])
    return no_value(evidence=[embedded("Check if decrease is due to: •\u2002Sale or •\u2002Exchange of LLC interest.")])

@field_rule(target="ca.source_documents.2025_568_k_1.page_1.field_44", type="choice", mode="choice")
def schedule_k1_568_member_percentage_decrease_reason_exchange(context):
    selected = choice(
        context,
        "member_percentage_decrease_reason",
        label="Reason for decrease in percentage",
        options={
            "exchange": "Exchange of LLC interest",
            "sale": "Sale",
        },
    )
    if selected == "exchange":
        return value("exchange", evidence=[embedded("Check if decrease is due to: •\u2002Sale or •\u2002Exchange of LLC interest.")])
    return no_value(evidence=[embedded("Check if decrease is due to: •\u2002Sale or •\u2002Exchange of LLC interest.")])

@field_rule(target="ca.source_documents.2025_568_k_1.page_1.field_45", type="money", mode="user_entry")
def schedule_k1_568_member_share_nonrecourse_liabilities_beginning(context):
    result = fact(
        context,
        "member_share_nonrecourse_liabilities_beginning",
        type="money",
        label="Nonrecourse (i) Beginning",
    )
    return value(
        result,
        evidence=[
            embedded("D Member’s share of liabilities:"),
            embedded("Nonrecourse"),
            embedded("(i) Beginning"),
        ],
    )

@field_rule(target="ca.source_documents.2025_568_k_1.page_1.field_46", type="money", mode="user_entry")
def schedule_k1_568_member_share_nonrecourse_liabilities_ending(context):
    result = fact(
        context,
        "member_share_nonrecourse_liabilities_ending",
        type="money",
        label="Nonrecourse (ii) Ending",
    )
    return value(
        result,
        evidence=[
            embedded("D Member’s share of liabilities:"),
            embedded("Nonrecourse"),
            embedded("(ii) Ending"),
        ],
    )

@field_rule(target="ca.source_documents.2025_568_k_1.page_1.field_47", type="money", mode="user_entry")
def schedule_k1_568_member_share_qualified_nonrecourse_financing_beginning(context):
    result = fact(
        context,
        "member_share_qualified_nonrecourse_financing_beginning",
        type="money",
        label="Qualified nonrecourse financing (i) Beginning",
    )
    return value(
        result,
        evidence=[
            embedded("D Member’s share of liabilities:"),
            embedded("Qualified nonrecourse financing"),
            embedded("(i) Beginning"),
        ],
    )

@field_rule(target="ca.source_documents.2025_568_k_1.page_1.field_48", type="money", mode="user_entry")
def schedule_k1_568_member_share_qualified_nonrecourse_financing_ending(context):
    result = fact(
        context,
        "member_share_qualified_nonrecourse_financing_ending",
        type="money",
        label="Qualified nonrecourse financing (ii) Ending",
    )
    return value(
        result,
        evidence=[
            embedded("D Member’s share of liabilities:"),
            embedded("Qualified nonrecourse financing"),
            embedded("(ii) Ending"),
        ],
    )

@field_rule(target="ca.source_documents.2025_568_k_1.page_1.field_49", type="money", mode="user_entry")
def schedule_k1_568_member_share_recourse_liabilities_beginning(context):
    result = fact(
        context,
        "member_share_recourse_liabilities_beginning",
        type="money",
        label="Recourse (i) Beginning",
    )
    return value(
        result,
        evidence=[
            embedded("D Member’s share of liabilities:"),
            embedded("Recourse"),
            embedded("(i) Beginning"),
        ],
    )

@field_rule(target="ca.source_documents.2025_568_k_1.page_1.field_50", type="money", mode="user_entry")
def schedule_k1_568_member_share_recourse_liabilities_ending(context):
    result = fact(
        context,
        "member_share_recourse_liabilities_ending",
        type="money",
        label="Recourse (ii) Ending",
    )
    return value(
        result,
        evidence=[
            embedded("D Member’s share of liabilities:"),
            embedded("Recourse"),
            embedded("(ii) Ending"),
        ],
    )

@field_rule(target="ca.source_documents.2025_568_k_1.page_1.field_51", type="boolean", mode="user_entry")
def schedule_k1_568_member_share_liabilities_includes_lower_tier(context):
    result = fact(
        context,
        "member_share_liabilities_includes_lower_tier",
        type="boolean",
        label="Check the box if Item D includes liability amounts from lower-tier partnerships or LLCs",
    )
    return value(
        result,
        evidence=[
            embedded("Check the box if Item D includes liability amounts from lower-tier partnerships or LLCs"),
        ],
    )

@field_rule(target="ca.source_documents.2025_568_k_1.page_1.field_52", type="boolean", mode="user_entry")
def schedule_k1_568_member_share_liabilities_subject_to_guarantees(context):
    result = fact(
        context,
        "member_share_liabilities_subject_to_guarantees",
        type="boolean",
        label="Check if any of the above liability is subject to guarantees or other payment obligations by the member",
    )
    return value(
        result,
        evidence=[
            embedded("Check if any of the above liability is subject to guarantees or other payment obligations by the member"),
        ],
    )

@field_rule(target="ca.source_documents.2025_568_k_1.page_1.field_53", type="text", mode="user_entry")
def schedule_k1_568_reportable_transaction_registration_numbers(context):
    source = embedded("E Reportable transaction or tax shelter registration number(s)")
    registration_numbers = fact(
        context,
        "reportable_transaction_or_tax_shelter_registration_numbers",
        type="text",
        label="Reportable transaction or tax shelter registration number(s)",
        description="Reportable transaction or tax shelter registration number(s) applicable to the LLC.",
    )
    if registration_numbers is None:
        return no_value(evidence=[source])
    return value(registration_numbers, evidence=[source])


@field_rule(target="ca.source_documents.2025_568_k_1.page_2.field_1", type="text", mode="copied")
def schedule_k1_568_page_2_member_name(context):
    source = embedded("Member’s name")
    name = fact(
        context,
        "member_name",
        type="text",
        label="Member's name",
        description="Name of the LLC member.",
    )
    if name is None:
        return no_value(evidence=[source])
    return value(name, evidence=[source])


@field_rule(target="ca.source_documents.2025_568_k_1.page_2.field_2", type="text", mode="copied")
def schedule_k1_568_page_2_member_identifying_number(context):
    source = embedded("Member’s identifying number")
    tin = fact(
        context,
        "member_tin",
        type="text",
        label="Member's identifying number",
        description="SSN, ITIN, FEIN, or other taxpayer identification number of the LLC member.",
    )
    if tin is None:
        return no_value(evidence=[source])
    return value(tin, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_568_k_1.page_2.field_3",
    type="boolean",
    mode="calculated",
    provides="is_publicly_traded_partnership",
)
def schedule_k1_568_is_publicly_traded_partnership(context):
    form_source = embedded("F (1) Check here if this is a publicly traded partnership as defined in IRC Section 469(k)(2)")
    instr_source = instruction(
        "ca.source_documents.2025_568_k_1_instructions.section_0015",
        "F(1) – If this box is checked, the LLC is a PTP as deﬁned in IRC Section 469(k)(2).",
    )
    selected = choice(
        context,
        "llc_is_publicly_traded_partnership",
        label="Is this LLC a publicly traded partnership as defined in IRC Section 469(k)(2)?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "yes":
        return value(True, evidence=[form_source, instr_source])
    return no_value(evidence=[form_source, instr_source])


@field_rule(
    target="ca.source_documents.2025_568_k_1.page_2.field_4",
    type="boolean",
    mode="calculated",
    provides="is_investment_partnership",
)
def schedule_k1_568_is_investment_partnership(context):
    form_source = embedded("(2) Check here if this is an investment partnership (R&TC Sections 17955 and 23040.1)")
    instr_source = instruction(
        "ca.source_documents.2025_568_k_1_instructions.section_0015",
        "F(2) – If this box is checked, the LLC qualiﬁes as an investment partnership as deﬁned in R& TC Sections 17955 and\n23040.1.",
    )
    selected = choice(
        context,
        "llc_is_investment_partnership",
        label="Is this LLC an investment partnership?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "yes":
        return value(True, evidence=[form_source, instr_source])
    return no_value(evidence=[form_source, instr_source])

@field_rule(target="ca.source_documents.2025_568_k_1.page_2.field_5", type="choice", mode="choice")
def schedule_k1_568_final_status(context):
    source = embedded("G Check here if this is:")
    option_text = embedded("A final Schedule K-1 (568)")
    return_type = choice(
        context,
        "return_type",
        label="Return type",
        options={
            "initial_return": "Initial return",
            "final_return": "Final return",
            "amended_return": "Amended return",
            "protective_claim": "Protective claim",
        },
    )
    if return_type == "final_return":
        return value("final", evidence=[source, option_text])
    selected = choice(
        context,
        "schedule_k1_status",
        label="Schedule K-1 (568) status",
        options={
            "final": "A final Schedule K-1 (568)",
            "amended": "An amended Schedule K-1 (568)",
        },
    )
    if selected == "final":
        return value("final", evidence=[source, option_text])
    return no_value(evidence=[source, option_text])


@field_rule(target="ca.source_documents.2025_568_k_1.page_2.field_6", type="choice", mode="choice")
def schedule_k1_568_amended_status(context):
    source = embedded("G Check here if this is:")
    option_text = embedded("An amended Schedule K-1 (568)")
    return_type = choice(
        context,
        "return_type",
        label="Return type",
        options={
            "initial_return": "Initial return",
            "final_return": "Final return",
            "amended_return": "Amended return",
            "protective_claim": "Protective claim",
        },
    )
    if return_type == "final_return":
        return no_value(evidence=[source, option_text])
    selected = choice(
        context,
        "schedule_k1_status",
        label="Schedule K-1 (568) status",
        options={
            "final": "A final Schedule K-1 (568)",
            "amended": "An amended Schedule K-1 (568)",
        },
    )
    if selected == "amended":
        return value("amended", evidence=[source, option_text])
    return no_value(evidence=[source, option_text])


@field_rule(target="ca.source_documents.2025_568_k_1.page_2.field_7", type="choice", mode="choice")
def schedule_k1_568_member_is_california_resident_yes(context):
    source = embedded("H Is this member a resident of California?")
    option_text = embedded("Yes")
    selected = choice(
        context,
        "member_is_california_resident",
        label="Is this member a resident of California?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "yes":
        return value("yes", evidence=[source, option_text])
    return no_value(evidence=[source, option_text])


@field_rule(target="ca.source_documents.2025_568_k_1.page_2.field_8", type="choice", mode="choice")
def schedule_k1_568_member_is_california_resident_no(context):
    source = embedded("H Is this member a resident of California?")
    option_text = embedded("No")
    selected = choice(
        context,
        "member_is_california_resident",
        label="Is this member a resident of California?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "no":
        return value("no", evidence=[source, option_text])
    return no_value(evidence=[source, option_text])

@field_rule(target="ca.source_documents.2025_568_k_1.page_2.field_9", type="choice", mode="choice")
def schedule_k1_568_p2_builtin_gain_loss_yes(context):
    selected = choice(
        context,
        "member_contributed_property_with_builtin_gain_or_loss",
        label="Did this member contribute property with a built-in gain or loss?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "yes":
        return value(
            "yes",
            evidence=[
                embedded("I Did this member contribute property with a built-in gain or loss? If “Yes” attach statement. See instructions."),
                embedded("Yes"),
            ],
        )
    return no_value(
        evidence=[
            embedded("I Did this member contribute property with a built-in gain or loss? If “Yes” attach statement. See instructions."),
            embedded("Yes"),
        ],
    )

@field_rule(target="ca.source_documents.2025_568_k_1.page_2.field_10", type="choice", mode="choice")
def schedule_k1_568_p2_builtin_gain_loss_no(context):
    selected = choice(
        context,
        "member_contributed_property_with_builtin_gain_or_loss",
        label="Did this member contribute property with a built-in gain or loss?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "no":
        return value(
            "no",
            evidence=[
                embedded("I Did this member contribute property with a built-in gain or loss? If “Yes” attach statement. See instructions."),
                embedded("No"),
            ],
        )
    return no_value(
        evidence=[
            embedded("I Did this member contribute property with a built-in gain or loss? If “Yes” attach statement. See instructions."),
            embedded("No"),
        ],
    )

@field_rule(target="ca.source_documents.2025_568_k_1.page_2.field_11", type="money", mode="user_entry")
def schedule_k1_568_member_share_unrecognized_704c_gain_or_loss_beginning(context):
    result = fact(
        context,
        "member_share_unrecognized_704c_gain_or_loss_beginning",
        type="money",
        label="Member’s share of net unrecognized IRC Section 704(c) gain or (loss) (i) Beginning",
    )
    return value(
        result,
        evidence=[
            embedded("J Member’s share of net unrecognized IRC Section 704(c) gain or (loss)"),
            embedded("(i) Beginning"),
        ],
    )

@field_rule(target="ca.source_documents.2025_568_k_1.page_2.field_12", type="money", mode="user_entry")
def schedule_k1_568_member_share_unrecognized_704c_gain_or_loss_ending(context):
    result = fact(
        context,
        "member_share_unrecognized_704c_gain_or_loss_ending",
        type="money",
        label="Member’s share of net unrecognized IRC Section 704(c) gain or (loss) (ii) Ending",
    )
    return value(
        result,
        evidence=[
            embedded("J Member’s share of net unrecognized IRC Section 704(c) gain or (loss)"),
            embedded("(ii) Ending"),
        ],
    )

@field_rule(target="ca.source_documents.2025_568_k_1.page_2.field_13", type="money", mode="user_entry")
def schedule_k1_568_member_tax_basis_capital_account_beginning(context):
    result = fact(
        context,
        "member_tax_basis_capital_account_beginning",
        type="money",
        label="Analysis of member’s tax basis capital account: (a) Capital account at beginning of year",
    )
    return value(
        result,
        evidence=[
            embedded("K. Analysis of member’s tax basis capital account: (a) Capital account at beginning of year"),
        ],
    )

@field_rule(target="ca.source_documents.2025_568_k_1.page_2.field_14", type="money", mode="user_entry")
def schedule_k1_568_member_tax_basis_capital_contributed_during_year(context):
    result = fact(
        context,
        "member_tax_basis_capital_contributed_during_year",
        type="money",
        label="Analysis of member’s tax basis capital account: (b) Capital contributed during year",
    )
    return value(
        result,
        evidence=[
            embedded("(b) Capital contributed during year"),
        ],
    )

@field_rule(target="ca.source_documents.2025_568_k_1.page_2.field_15", type="money", mode="user_entry")
def schedule_k1_568_member_tax_basis_capital_current_year_net_income_loss(context):
    result = fact(
        context,
        "member_tax_basis_capital_current_year_net_income_loss",
        type="money",
        label="Analysis of member’s tax basis capital account: (c) Current year net income (loss)",
    )
    return value(
        result,
        evidence=[
            embedded("(c) Current year net income (loss)"),
        ],
    )

@field_rule(target="ca.source_documents.2025_568_k_1.page_2.field_16", type="money", mode="user_entry")
def schedule_k1_568_member_tax_basis_capital_other_increase_decrease(context):
    result = fact(
        context,
        "member_tax_basis_capital_other_increase_decrease",
        type="money",
        label="Analysis of member’s tax basis capital account: (d) Other increase (decrease) (attach explanation)",
    )
    return value(
        result,
        evidence=[
            embedded("(d) Other increase (decrease) (attach explanation)"),
        ],
    )

@field_rule(target="ca.source_documents.2025_568_k_1.page_2.field_17", type="money", mode="user_entry")
def schedule_k1_568_member_tax_basis_capital_withdrawals_and_distributions(context):
    result = fact(
        context,
        "member_tax_basis_capital_withdrawals_and_distributions",
        type="money",
        label="Analysis of member’s tax basis capital account: (e) Withdrawals and distributions (subtracted)",
    )
    return value(
        result,
        evidence=[
            embedded("(e) Withdrawals and distributions"),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_568_k_1.page_2.field_18",
    type="money",
    mode="calculated",
    provides="member_tax_basis_capital_account_ending",
)
def schedule_k1_568_member_tax_basis_capital_account_ending(context):
    col_a = field(context, "ca.source_documents.2025_568_k_1.page_2.field_13", type="money")
    col_b = field(context, "ca.source_documents.2025_568_k_1.page_2.field_14", type="money")
    col_c = field(context, "ca.source_documents.2025_568_k_1.page_2.field_15", type="money")
    col_d = field(context, "ca.source_documents.2025_568_k_1.page_2.field_16", type="money")
    col_e = field(context, "ca.source_documents.2025_568_k_1.page_2.field_17", type="money")

    source = embedded("(f) Capital account at end of year, combine column (a) through column (e)")

    if col_a is None and col_b is None and col_c is None and col_d is None and col_e is None:
        return no_value(evidence=[source])

    a = field(context, "ca.source_documents.2025_568_k_1.page_2.field_13", type="money", blank="zero")
    b = field(context, "ca.source_documents.2025_568_k_1.page_2.field_14", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_568_k_1.page_2.field_15", type="money", blank="zero")
    d = field(context, "ca.source_documents.2025_568_k_1.page_2.field_16", type="money", blank="zero")
    e = field(context, "ca.source_documents.2025_568_k_1.page_2.field_17", type="money", blank="zero")

    return value(a + b + c + d - abs(e), evidence=[source])

@field_rule(target='ca.source_documents.2025_568_k_1.page_2.field_19', type='money', mode='user_entry')
def schedule_k1_568_ordinary_business_income_loss_federal_amount(context):
    result = fact(context, 'ordinary_business_income_loss_federal_amount', type='money', label='Ordinary income (loss) from trade or business activities - (b) Amounts from federal Schedule K-1 (Form 1065)')
    return value(result, evidence=[embedded('1 Ordinary income (loss) from trade or'), embedded('business activities'), embedded('(b)'), embedded('Amounts from'), embedded('federal Schedule K-1'), embedded('(Form 1065)')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_2.field_20', type='money', mode='user_entry')
def schedule_k1_568_ordinary_business_income_loss_california_adjustments(context):
    result = fact(context, 'ordinary_business_income_loss_california_adjustments', type='money', label='Ordinary income (loss) from trade or business activities - (c) California adjustments')
    return value(result, evidence=[embedded('1 Ordinary income (loss) from trade or'), embedded('business activities'), embedded('(c)'), embedded('California adjustments')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_2.field_21', type='money', mode='calculated', provides='ordinary_business_income_loss_total_using_california_law')
def schedule_k1_568_ordinary_business_income_loss_total_using_california_law(context):
    col_b = field(context, 'ca.source_documents.2025_568_k_1.page_2.field_19', type='money')
    col_c = field(context, 'ca.source_documents.2025_568_k_1.page_2.field_20', type='money')
    evidence = [embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')]
    if col_b is None and col_c is None:
        return no_value(evidence=[embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')])
    b = field(context, 'ca.source_documents.2025_568_k_1.page_2.field_19', type='money', blank='zero')
    c = field(context, 'ca.source_documents.2025_568_k_1.page_2.field_20', type='money', blank='zero')
    return value(b + c, evidence=[embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_2.field_22', type='money', mode='user_entry')
def schedule_k1_568_ordinary_business_income_loss_california_source_amount(context):
    result = fact(context, 'ordinary_business_income_loss_california_source_amount', type='money', label='Ordinary income (loss) from trade or business activities - (e) California source amounts and credits')
    return value(result, evidence=[embedded('1 Ordinary income (loss) from trade or'), embedded('business activities'), embedded('(e)'), embedded('California'), embedded('source amounts'), embedded('and credits')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_2.field_23', type='money', mode='user_entry')
def schedule_k1_568_rental_real_estate_net_income_loss_federal_amount(context):
    result = fact(context, 'rental_real_estate_net_income_loss_federal_amount', type='money', label='Net income (loss) from rental real estate activities - (b) Amounts from federal Schedule K-1 (Form 1065)')
    return value(result, evidence=[embedded('2 Net income (loss) from rental real'), embedded('estate activities'), embedded('(b)'), embedded('Amounts from'), embedded('federal Schedule K-1'), embedded('(Form 1065)')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_2.field_24', type='money', mode='user_entry')
def schedule_k1_568_rental_real_estate_net_income_loss_california_adjustments(context):
    result = fact(context, 'rental_real_estate_net_income_loss_california_adjustments', type='money', label='Net income (loss) from rental real estate activities - (c) California adjustments')
    return value(result, evidence=[embedded('2 Net income (loss) from rental real'), embedded('estate activities'), embedded('(c)'), embedded('California adjustments')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_2.field_25', type='money', mode='calculated', provides='rental_real_estate_net_income_loss_total_using_california_law')
def schedule_k1_568_rental_real_estate_net_income_loss_total_using_california_law(context):
    col_b = field(context, 'ca.source_documents.2025_568_k_1.page_2.field_23', type='money')
    col_c = field(context, 'ca.source_documents.2025_568_k_1.page_2.field_24', type='money')
    evidence = [embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')]
    if col_b is None and col_c is None:
        return no_value(evidence=[embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')])
    b = field(context, 'ca.source_documents.2025_568_k_1.page_2.field_23', type='money', blank='zero')
    c = field(context, 'ca.source_documents.2025_568_k_1.page_2.field_24', type='money', blank='zero')
    return value(b + c, evidence=[embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_2.field_26', type='money', mode='user_entry')
def schedule_k1_568_rental_real_estate_net_income_loss_california_source_amount(context):
    result = fact(context, 'rental_real_estate_net_income_loss_california_source_amount', type='money', label='Net income (loss) from rental real estate activities - (e) California source amounts and credits')
    return value(result, evidence=[embedded('2 Net income (loss) from rental real'), embedded('estate activities'), embedded('(e)'), embedded('California'), embedded('source amounts'), embedded('and credits')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_2.field_27', type='money', mode='user_entry')
def schedule_k1_568_other_rental_net_income_loss_federal_amount(context):
    result = fact(context, 'other_rental_net_income_loss_federal_amount', type='money', label='Net income (loss) from other rental activities - (b) Amounts from federal Schedule K-1 (Form 1065)')
    return value(result, evidence=[embedded('3 Net income (loss) from other rental activities . .'), embedded('(b)'), embedded('Amounts from'), embedded('federal Schedule K-1'), embedded('(Form 1065)')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_2.field_28', type='money', mode='user_entry')
def schedule_k1_568_other_rental_net_income_loss_california_adjustments(context):
    result = fact(context, 'other_rental_net_income_loss_california_adjustments', type='money', label='Net income (loss) from other rental activities - (c) California adjustments')
    return value(result, evidence=[embedded('3 Net income (loss) from other rental activities . .'), embedded('(c)'), embedded('California adjustments')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_2.field_29', type='money', mode='calculated', provides='other_rental_net_income_loss_total_using_california_law')
def schedule_k1_568_other_rental_net_income_loss_total_using_california_law(context):
    col_b = field(context, 'ca.source_documents.2025_568_k_1.page_2.field_27', type='money')
    col_c = field(context, 'ca.source_documents.2025_568_k_1.page_2.field_28', type='money')
    evidence = [embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')]
    if col_b is None and col_c is None:
        return no_value(evidence=[embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')])
    b = field(context, 'ca.source_documents.2025_568_k_1.page_2.field_27', type='money', blank='zero')
    c = field(context, 'ca.source_documents.2025_568_k_1.page_2.field_28', type='money', blank='zero')
    return value(b + c, evidence=[embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_2.field_30', type='money', mode='user_entry')
def schedule_k1_568_other_rental_net_income_loss_california_source_amount(context):
    result = fact(context, 'other_rental_net_income_loss_california_source_amount', type='money', label='Net income (loss) from other rental activities - (e) California source amounts and credits')
    return value(result, evidence=[embedded('3 Net income (loss) from other rental activities . .'), embedded('(e)'), embedded('California'), embedded('source amounts'), embedded('and credits')])

@field_rule(target="ca.source_documents.2025_568_k_1.page_2.field_31", type="money", mode="user_entry")
def schedule_k1_568_guaranteed_payments_for_services_federal_amount(context):
    result = fact(context, "guaranteed_payments_for_services_federal_amount", type="money", label="Guaranteed payments for services - (b) Amounts from federal Schedule K-1 (Form 1065)")
    return value(result, evidence=[embedded("4 a Guaranteed payments for services. . . . . . . . ."), embedded("(Form 1065)")])

@field_rule(target="ca.source_documents.2025_568_k_1.page_2.field_32", type="money", mode="user_entry")
def schedule_k1_568_guaranteed_payments_for_services_california_adjustments(context):
    result = fact(context, "guaranteed_payments_for_services_california_adjustments", type="money", label="Guaranteed payments for services - (c) California adjustments")
    return value(result, evidence=[embedded("4 a Guaranteed payments for services. . . . . . . . ."), embedded("California adjustments")])

@field_rule(target="ca.source_documents.2025_568_k_1.page_2.field_33", type="money", mode="calculated", provides="guaranteed_payments_for_services_total_using_california_law")
def schedule_k1_568_guaranteed_payments_for_services_total_using_california_law(context):
    col_b = field(context, "ca.source_documents.2025_568_k_1.page_2.field_31", type="money")
    col_c = field(context, "ca.source_documents.2025_568_k_1.page_2.field_32", type="money")
    src = embedded("col. (b) and col. (c)")
    if col_b is None and col_c is None:
        return no_value(evidence=[src])
    b = field(context, "ca.source_documents.2025_568_k_1.page_2.field_31", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_568_k_1.page_2.field_32", type="money", blank="zero")
    return value(b + c, evidence=[src])

@field_rule(target="ca.source_documents.2025_568_k_1.page_2.field_34", type="money", mode="user_entry")
def schedule_k1_568_guaranteed_payments_for_services_california_source_amount(context):
    result = fact(context, "guaranteed_payments_for_services_california_source_amount", type="money", label="Guaranteed payments for services - (e) California source amounts and credits")
    return value(result, evidence=[embedded("4 a Guaranteed payments for services. . . . . . . . ."), embedded("and credits")])

@field_rule(target="ca.source_documents.2025_568_k_1.page_2.field_35", type="money", mode="user_entry")
def schedule_k1_568_guaranteed_payments_for_capital_federal_amount(context):
    result = fact(context, "guaranteed_payments_for_capital_federal_amount", type="money", label="Guaranteed payments for capital - (b) Amounts from federal Schedule K-1 (Form 1065)")
    return value(result, evidence=[embedded("4 b Guaranteed payments for capital . . . . . . . . . . ."), embedded("(Form 1065)")])

@field_rule(target="ca.source_documents.2025_568_k_1.page_2.field_36", type="money", mode="user_entry")
def schedule_k1_568_guaranteed_payments_for_capital_california_adjustments(context):
    result = fact(context, "guaranteed_payments_for_capital_california_adjustments", type="money", label="Guaranteed payments for capital - (c) California adjustments")
    return value(result, evidence=[embedded("4 b Guaranteed payments for capital . . . . . . . . . . ."), embedded("California adjustments")])

@field_rule(target="ca.source_documents.2025_568_k_1.page_2.field_37", type="money", mode="calculated", provides="guaranteed_payments_for_capital_total_using_california_law")
def schedule_k1_568_guaranteed_payments_for_capital_total_using_california_law(context):
    col_b = field(context, "ca.source_documents.2025_568_k_1.page_2.field_35", type="money")
    col_c = field(context, "ca.source_documents.2025_568_k_1.page_2.field_36", type="money")
    src = embedded("col. (b) and col. (c)")
    if col_b is None and col_c is None:
        return no_value(evidence=[src])
    b = field(context, "ca.source_documents.2025_568_k_1.page_2.field_35", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_568_k_1.page_2.field_36", type="money", blank="zero")
    return value(b + c, evidence=[src])

@field_rule(target="ca.source_documents.2025_568_k_1.page_2.field_38", type="money", mode="user_entry")
def schedule_k1_568_guaranteed_payments_for_capital_california_source_amount(context):
    result = fact(context, "guaranteed_payments_for_capital_california_source_amount", type="money", label="Guaranteed payments for capital - (e) California source amounts and credits")
    return value(result, evidence=[embedded("4 b Guaranteed payments for capital . . . . . . . . . . ."), embedded("and credits")])

@field_rule(target="ca.source_documents.2025_568_k_1.page_2.field_39", type="money", mode="calculated", provides="total_guaranteed_payments_federal_amount")
def schedule_k1_568_total_guaranteed_payments_federal_amount(context):
    a = field(context, "ca.source_documents.2025_568_k_1.page_2.field_31", type="money")
    b = field(context, "ca.source_documents.2025_568_k_1.page_2.field_35", type="money")
    src = embedded("4 c Total guaranteed payments")
    if a is None and b is None:
        return no_value(evidence=[src])
    a0 = field(context, "ca.source_documents.2025_568_k_1.page_2.field_31", type="money", blank="zero")
    b0 = field(context, "ca.source_documents.2025_568_k_1.page_2.field_35", type="money", blank="zero")
    return value(a0 + b0, evidence=[src])

@field_rule(target="ca.source_documents.2025_568_k_1.page_2.field_40", type="money", mode="calculated", provides="total_guaranteed_payments_california_adjustments")
def schedule_k1_568_total_guaranteed_payments_california_adjustments(context):
    a = field(context, "ca.source_documents.2025_568_k_1.page_2.field_32", type="money")
    b = field(context, "ca.source_documents.2025_568_k_1.page_2.field_36", type="money")
    src = embedded("4 c Total guaranteed payments")
    if a is None and b is None:
        return no_value(evidence=[src])
    a0 = field(context, "ca.source_documents.2025_568_k_1.page_2.field_32", type="money", blank="zero")
    b0 = field(context, "ca.source_documents.2025_568_k_1.page_2.field_36", type="money", blank="zero")
    return value(a0 + b0, evidence=[src])

@field_rule(target="ca.source_documents.2025_568_k_1.page_2.field_41", type="money", mode="calculated", provides="total_guaranteed_payments_total_using_california_law")
def schedule_k1_568_total_guaranteed_payments_total_using_california_law(context):
    col_b = field(context, "ca.source_documents.2025_568_k_1.page_2.field_39", type="money")
    col_c = field(context, "ca.source_documents.2025_568_k_1.page_2.field_40", type="money")
    src = embedded("col. (b) and col. (c)")
    if col_b is None and col_c is None:
        return no_value(evidence=[src])
    b = field(context, "ca.source_documents.2025_568_k_1.page_2.field_39", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_568_k_1.page_2.field_40", type="money", blank="zero")
    return value(b + c, evidence=[src])

@field_rule(target="ca.source_documents.2025_568_k_1.page_2.field_42", type="money", mode="calculated", provides="total_guaranteed_payments_california_source_amount")
def schedule_k1_568_total_guaranteed_payments_california_source_amount(context):
    a = field(context, "ca.source_documents.2025_568_k_1.page_2.field_34", type="money")
    b = field(context, "ca.source_documents.2025_568_k_1.page_2.field_38", type="money")
    src = embedded("4 c Total guaranteed payments")
    if a is None and b is None:
        return no_value(evidence=[src])
    a0 = field(context, "ca.source_documents.2025_568_k_1.page_2.field_34", type="money", blank="zero")
    b0 = field(context, "ca.source_documents.2025_568_k_1.page_2.field_38", type="money", blank="zero")
    return value(a0 + b0, evidence=[src])

@field_rule(target='ca.source_documents.2025_568_k_1.page_2.field_43', type='money', mode='user_entry')
def schedule_k1_568_interest_income_federal_amount(context):
    result = fact(context, 'interest_income_federal_amount', type='money', label='Interest income - (b) Amounts from federal Schedule K-1 (Form 1065)')
    return value(result, evidence=[embedded('5 Interest income'), embedded('Amounts from'), embedded('federal Schedule K-1'), embedded('(Form 1065)')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_2.field_44', type='money', mode='user_entry')
def schedule_k1_568_interest_income_california_adjustments(context):
    result = fact(context, 'interest_income_california_adjustments', type='money', label='Interest income - (c) California adjustments')
    return value(result, evidence=[embedded('5 Interest income'), embedded('California adjustments')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_2.field_45', type='money', mode='calculated', provides='interest_income_total_using_california_law')
def schedule_k1_568_interest_income_total_using_california_law(context):
    col_b = field(context, 'ca.source_documents.2025_568_k_1.page_2.field_43', type='money')
    col_c = field(context, 'ca.source_documents.2025_568_k_1.page_2.field_44', type='money')
    evidence = [embedded('5 Interest income'), embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')]
    if col_b is None and col_c is None:
        return no_value(evidence=[embedded('5 Interest income'), embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')])
    b = field(context, 'ca.source_documents.2025_568_k_1.page_2.field_43', type='money', blank='zero')
    c = field(context, 'ca.source_documents.2025_568_k_1.page_2.field_44', type='money', blank='zero')
    return value(b + c, evidence=[embedded('5 Interest income'), embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_2.field_46', type='money', mode='user_entry')
def schedule_k1_568_interest_income_california_source_amount(context):
    result = fact(context, 'interest_income_california_source_amount', type='money', label='Interest income - (e) California source amounts and credits')
    return value(result, evidence=[embedded('5 Interest income'), embedded('California'), embedded('source amounts'), embedded('and credits')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_2.field_47', type='money', mode='user_entry')
def schedule_k1_568_dividends_federal_amount(context):
    result = fact(context, 'dividends_federal_amount', type='money', label='Dividends - (b) Amounts from federal Schedule K-1 (Form 1065)')
    return value(result, evidence=[embedded('6 Dividends'), embedded('Amounts from'), embedded('federal Schedule K-1'), embedded('(Form 1065)')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_2.field_48', type='money', mode='user_entry')
def schedule_k1_568_dividends_california_adjustments(context):
    result = fact(context, 'dividends_california_adjustments', type='money', label='Dividends - (c) California adjustments')
    return value(result, evidence=[embedded('6 Dividends'), embedded('California adjustments')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_2.field_49', type='money', mode='calculated', provides='dividends_total_using_california_law')
def schedule_k1_568_dividends_total_using_california_law(context):
    col_b = field(context, 'ca.source_documents.2025_568_k_1.page_2.field_47', type='money')
    col_c = field(context, 'ca.source_documents.2025_568_k_1.page_2.field_48', type='money')
    evidence = [embedded('6 Dividends'), embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')]
    if col_b is None and col_c is None:
        return no_value(evidence=[embedded('6 Dividends'), embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')])
    b = field(context, 'ca.source_documents.2025_568_k_1.page_2.field_47', type='money', blank='zero')
    c = field(context, 'ca.source_documents.2025_568_k_1.page_2.field_48', type='money', blank='zero')
    return value(b + c, evidence=[embedded('6 Dividends'), embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_2.field_50', type='money', mode='user_entry')
def schedule_k1_568_dividends_california_source_amount(context):
    result = fact(context, 'dividends_california_source_amount', type='money', label='Dividends - (e) California source amounts and credits')
    return value(result, evidence=[embedded('6 Dividends'), embedded('California'), embedded('source amounts'), embedded('and credits')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_2.field_51', type='money', mode='user_entry')
def schedule_k1_568_royalties_federal_amount(context):
    result = fact(context, 'royalties_federal_amount', type='money', label='Royalties - (b) Amounts from federal Schedule K-1 (Form 1065)')
    return value(result, evidence=[embedded('7 Royalties'), embedded('(b)\nAmounts from\nfederal Schedule K-1'), embedded('(Form 1065)')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_2.field_52', type='money', mode='user_entry')
def schedule_k1_568_royalties_california_adjustments(context):
    result = fact(context, 'royalties_california_adjustments', type='money', label='Royalties - (c) California adjustments')
    return value(result, evidence=[embedded('7 Royalties'), embedded('(c)\nCalifornia adjustments')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_2.field_53', type='money', mode='calculated', provides='royalties_total_using_california_law')
def schedule_k1_568_royalties_total_using_california_law(context):
    col_b = field(context, 'ca.source_documents.2025_568_k_1.page_2.field_51', type='money')
    col_c = field(context, 'ca.source_documents.2025_568_k_1.page_2.field_52', type='money')
    evidence = [embedded('7 Royalties'), embedded('(d)\nTotal amounts using\nCalifornia law. Combine'), embedded('col. (b) and col. (c)')]
    if col_b is None and col_c is None:
        return no_value(evidence=[embedded('7 Royalties'), embedded('(d)\nTotal amounts using\nCalifornia law. Combine'), embedded('col. (b) and col. (c)')])
    b = field(context, 'ca.source_documents.2025_568_k_1.page_2.field_51', type='money', blank='zero')
    c = field(context, 'ca.source_documents.2025_568_k_1.page_2.field_52', type='money', blank='zero')
    return value(b + c, evidence=[embedded('7 Royalties'), embedded('(d)\nTotal amounts using\nCalifornia law. Combine'), embedded('col. (b) and col. (c)')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_2.field_54', type='money', mode='user_entry')
def schedule_k1_568_royalties_california_source_amount(context):
    result = fact(context, 'royalties_california_source_amount', type='money', label='Royalties - (e) California source amounts and credits')
    return value(result, evidence=[embedded('7 Royalties'), embedded('(e)\nCalifornia\nsource amounts'), embedded('and credits')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_2.field_55', type='money', mode='user_entry')
def schedule_k1_568_net_short_term_capital_gain_loss_federal_amount(context):
    result = fact(context, 'net_short_term_capital_gain_loss_federal_amount', type='money', label='Net short-term capital gain (loss) - (b) Amounts from federal Schedule K-1 (Form 1065)')
    return value(result, evidence=[embedded('8 Net short-term capital gain (loss)'), embedded('(b)\nAmounts from\nfederal Schedule K-1'), embedded('(Form 1065)')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_2.field_56', type='money', mode='user_entry')
def schedule_k1_568_net_short_term_capital_gain_loss_california_adjustments(context):
    result = fact(context, 'net_short_term_capital_gain_loss_california_adjustments', type='money', label='Net short-term capital gain (loss) - (c) California adjustments')
    return value(result, evidence=[embedded('8 Net short-term capital gain (loss)'), embedded('(c)\nCalifornia adjustments')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_2.field_57', type='money', mode='calculated', provides='net_short_term_capital_gain_loss_total_using_california_law')
def schedule_k1_568_net_short_term_capital_gain_loss_total_using_california_law(context):
    col_b = field(context, 'ca.source_documents.2025_568_k_1.page_2.field_55', type='money')
    col_c = field(context, 'ca.source_documents.2025_568_k_1.page_2.field_56', type='money')
    evidence = [embedded('8 Net short-term capital gain (loss)'), embedded('(d)\nTotal amounts using\nCalifornia law. Combine'), embedded('col. (b) and col. (c)')]
    if col_b is None and col_c is None:
        return no_value(evidence=[embedded('8 Net short-term capital gain (loss)'), embedded('(d)\nTotal amounts using\nCalifornia law. Combine'), embedded('col. (b) and col. (c)')])
    b = field(context, 'ca.source_documents.2025_568_k_1.page_2.field_55', type='money', blank='zero')
    c = field(context, 'ca.source_documents.2025_568_k_1.page_2.field_56', type='money', blank='zero')
    return value(b + c, evidence=[embedded('8 Net short-term capital gain (loss)'), embedded('(d)\nTotal amounts using\nCalifornia law. Combine'), embedded('col. (b) and col. (c)')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_2.field_58', type='money', mode='user_entry')
def schedule_k1_568_net_short_term_capital_gain_loss_california_source_amount(context):
    result = fact(context, 'net_short_term_capital_gain_loss_california_source_amount', type='money', label='Net short-term capital gain (loss) - (e) California source amounts and credits')
    return value(result, evidence=[embedded('8 Net short-term capital gain (loss)'), embedded('(e)\nCalifornia\nsource amounts'), embedded('and credits')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_2.field_59', type='money', mode='user_entry')
def schedule_k1_568_net_long_term_capital_gain_loss_federal_amount(context):
    result = fact(context, 'net_long_term_capital_gain_loss_federal_amount', type='money', label='Net long-term capital gain (loss) - (b) Amounts from federal Schedule K-1 (Form 1065)')
    return value(result, evidence=[embedded('9 Net long-term capital gain (loss)'), embedded('(b)\nAmounts from\nfederal Schedule K-1'), embedded('(Form 1065)')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_2.field_60', type='money', mode='user_entry')
def schedule_k1_568_net_long_term_capital_gain_loss_california_adjustments(context):
    result = fact(context, 'net_long_term_capital_gain_loss_california_adjustments', type='money', label='Net long-term capital gain (loss) - (c) California adjustments')
    return value(result, evidence=[embedded('9 Net long-term capital gain (loss)'), embedded('(c)\nCalifornia adjustments')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_2.field_61', type='money', mode='calculated', provides='net_long_term_capital_gain_loss_total_using_california_law')
def schedule_k1_568_net_long_term_capital_gain_loss_total_using_california_law(context):
    col_b = field(context, 'ca.source_documents.2025_568_k_1.page_2.field_59', type='money')
    col_c = field(context, 'ca.source_documents.2025_568_k_1.page_2.field_60', type='money')
    evidence = [embedded('9 Net long-term capital gain (loss)'), embedded('(d)\nTotal amounts using\nCalifornia law. Combine'), embedded('col. (b) and col. (c)')]
    if col_b is None and col_c is None:
        return no_value(evidence=[embedded('9 Net long-term capital gain (loss)'), embedded('(d)\nTotal amounts using\nCalifornia law. Combine'), embedded('col. (b) and col. (c)')])
    b = field(context, 'ca.source_documents.2025_568_k_1.page_2.field_59', type='money', blank='zero')
    c = field(context, 'ca.source_documents.2025_568_k_1.page_2.field_60', type='money', blank='zero')
    return value(b + c, evidence=[embedded('9 Net long-term capital gain (loss)'), embedded('(d)\nTotal amounts using\nCalifornia law. Combine'), embedded('col. (b) and col. (c)')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_2.field_62', type='money', mode='user_entry')
def schedule_k1_568_net_long_term_capital_gain_loss_california_source_amount(context):
    result = fact(context, 'net_long_term_capital_gain_loss_california_source_amount', type='money', label='Net long-term capital gain (loss) - (e) California source amounts and credits')
    return value(result, evidence=[embedded('9 Net long-term capital gain (loss)'), embedded('(e)\nCalifornia\nsource amounts'), embedded('and credits')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_2.field_63', type='money', mode='user_entry')
def schedule_k1_568_total_gain_under_irc_section_1231_federal_amount(context):
    result = fact(context, 'total_gain_under_irc_section_1231_federal_amount', type='money', label='Total gain under IRC Section 1231 (other than due to casualty or theft) - (b) Amounts from federal Schedule K-1 (Form 1065)')
    return value(result, evidence=[embedded('10 a Total gain under IRC Section 1231'), embedded('(other than due to casualty or theft)'), embedded('(b)\nAmounts from\nfederal Schedule K-1'), embedded('(Form 1065)')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_2.field_64', type='money', mode='user_entry')
def schedule_k1_568_total_gain_under_irc_section_1231_california_adjustments(context):
    result = fact(context, 'total_gain_under_irc_section_1231_california_adjustments', type='money', label='Total gain under IRC Section 1231 (other than due to casualty or theft) - (c) California adjustments')
    return value(result, evidence=[embedded('10 a Total gain under IRC Section 1231'), embedded('(other than due to casualty or theft)'), embedded('(c)\nCalifornia adjustments')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_2.field_65', type='money', mode='calculated', provides='total_gain_under_irc_section_1231_total_using_california_law')
def schedule_k1_568_total_gain_under_irc_section_1231_total_using_california_law(context):
    col_b = field(context, 'ca.source_documents.2025_568_k_1.page_2.field_63', type='money')
    col_c = field(context, 'ca.source_documents.2025_568_k_1.page_2.field_64', type='money')
    evidence = [embedded('10 a Total gain under IRC Section 1231'), embedded('(other than due to casualty or theft)'), embedded('(d)\nTotal amounts using\nCalifornia law. Combine'), embedded('col. (b) and col. (c)')]
    if col_b is None and col_c is None:
        return no_value(evidence=[embedded('10 a Total gain under IRC Section 1231'), embedded('(other than due to casualty or theft)'), embedded('(d)\nTotal amounts using\nCalifornia law. Combine'), embedded('col. (b) and col. (c)')])
    b = field(context, 'ca.source_documents.2025_568_k_1.page_2.field_63', type='money', blank='zero')
    c = field(context, 'ca.source_documents.2025_568_k_1.page_2.field_64', type='money', blank='zero')
    return value(b + c, evidence=[embedded('10 a Total gain under IRC Section 1231'), embedded('(other than due to casualty or theft)'), embedded('(d)\nTotal amounts using\nCalifornia law. Combine'), embedded('col. (b) and col. (c)')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_2.field_66', type='money', mode='user_entry')
def schedule_k1_568_total_gain_under_irc_section_1231_california_source_amount(context):
    result = fact(context, 'total_gain_under_irc_section_1231_california_source_amount', type='money', label='Total gain under IRC Section 1231 (other than due to casualty or theft) - (e) California source amounts and credits')
    return value(result, evidence=[embedded('10 a Total gain under IRC Section 1231'), embedded('(other than due to casualty or theft)'), embedded('(e)\nCalifornia\nsource amounts'), embedded('and credits')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_2.field_67', type='money', mode='user_entry')
def schedule_k1_568_total_loss_under_irc_section_1231_federal_amount(context):
    result = fact(context, 'total_loss_under_irc_section_1231_federal_amount', type='money', label='Total loss under IRC Section 1231 (other than due to casualty or theft) - (b) Amounts from federal Schedule K-1 (Form 1065)')
    return value(result, evidence=[embedded('b Total loss under IRC Section 1231'), embedded('other than due to casualty or theft)'), embedded('(b)\nAmounts from\nfederal Schedule K-1'), embedded('(Form 1065)')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_2.field_68', type='money', mode='user_entry')
def schedule_k1_568_total_loss_under_irc_section_1231_california_adjustments(context):
    result = fact(context, 'total_loss_under_irc_section_1231_california_adjustments', type='money', label='Total loss under IRC Section 1231 (other than due to casualty or theft) - (c) California adjustments')
    return value(result, evidence=[embedded('b Total loss under IRC Section 1231'), embedded('other than due to casualty or theft)'), embedded('(c)\nCalifornia adjustments')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_2.field_69', type='money', mode='calculated', provides='total_loss_under_irc_section_1231_total_using_california_law')
def schedule_k1_568_total_loss_under_irc_section_1231_total_using_california_law(context):
    col_b = field(context, 'ca.source_documents.2025_568_k_1.page_2.field_67', type='money')
    col_c = field(context, 'ca.source_documents.2025_568_k_1.page_2.field_68', type='money')
    evidence = [embedded('b Total loss under IRC Section 1231'), embedded('other than due to casualty or theft)'), embedded('(d)\nTotal amounts using\nCalifornia law. Combine'), embedded('col. (b) and col. (c)')]
    if col_b is None and col_c is None:
        return no_value(evidence=[embedded('b Total loss under IRC Section 1231'), embedded('other than due to casualty or theft)'), embedded('(d)\nTotal amounts using\nCalifornia law. Combine'), embedded('col. (b) and col. (c)')])
    b = field(context, 'ca.source_documents.2025_568_k_1.page_2.field_67', type='money', blank='zero')
    c = field(context, 'ca.source_documents.2025_568_k_1.page_2.field_68', type='money', blank='zero')
    return value(b + c, evidence=[embedded('b Total loss under IRC Section 1231'), embedded('other than due to casualty or theft)'), embedded('(d)\nTotal amounts using\nCalifornia law. Combine'), embedded('col. (b) and col. (c)')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_2.field_70', type='money', mode='user_entry')
def schedule_k1_568_total_loss_under_irc_section_1231_california_source_amount(context):
    result = fact(context, 'total_loss_under_irc_section_1231_california_source_amount', type='money', label='Total loss under IRC Section 1231 (other than due to casualty or theft) - (e) California source amounts and credits')
    return value(result, evidence=[embedded('b Total loss under IRC Section 1231'), embedded('other than due to casualty or theft)'), embedded('(e)\nCalifornia\nsource amounts'), embedded('and credits')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_2.field_71', type='money', mode='user_entry')
def schedule_k1_568_other_portfolio_income_loss_federal_amount(context):
    result = fact(context, 'other_portfolio_income_loss_federal_amount', type='money', label='Other portfolio income (loss). Attach schedule - (b) Amounts from federal Schedule K-1 (Form 1065)')
    return value(result, evidence=[embedded('11 a Other portfolio income (loss). Attach schedule'), embedded('(b)'), embedded('Amounts from'), embedded('federal Schedule K-1'), embedded('(Form 1065)')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_2.field_72', type='money', mode='user_entry')
def schedule_k1_568_other_portfolio_income_loss_california_adjustments(context):
    result = fact(context, 'other_portfolio_income_loss_california_adjustments', type='money', label='Other portfolio income (loss). Attach schedule - (c) California adjustments')
    return value(result, evidence=[embedded('11 a Other portfolio income (loss). Attach schedule'), embedded('(c)'), embedded('California adjustments')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_2.field_73', type='money', mode='calculated', provides='other_portfolio_income_loss_total_using_california_law')
def schedule_k1_568_other_portfolio_income_loss_total_using_california_law(context):
    col_b = field(context, 'ca.source_documents.2025_568_k_1.page_2.field_71', type='money')
    col_c = field(context, 'ca.source_documents.2025_568_k_1.page_2.field_72', type='money')
    evidence = [embedded('11 a Other portfolio income (loss). Attach schedule'), embedded('(d)'), embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')]
    if col_b is None and col_c is None:
        return no_value(evidence=[embedded('11 a Other portfolio income (loss). Attach schedule'), embedded('(d)'), embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')])
    b = field(context, 'ca.source_documents.2025_568_k_1.page_2.field_71', type='money', blank='zero')
    c = field(context, 'ca.source_documents.2025_568_k_1.page_2.field_72', type='money', blank='zero')
    return value(b + c, evidence=[embedded('11 a Other portfolio income (loss). Attach schedule'), embedded('(d)'), embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_2.field_74', type='money', mode='user_entry')
def schedule_k1_568_other_portfolio_income_loss_california_source_amount(context):
    result = fact(context, 'other_portfolio_income_loss_california_source_amount', type='money', label='Other portfolio income (loss). Attach schedule - (e) California source amounts and credits')
    return value(result, evidence=[embedded('11 a Other portfolio income (loss). Attach schedule'), embedded('(e)'), embedded('California'), embedded('source amounts'), embedded('and credits')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_2.field_75', type='money', mode='user_entry')
def schedule_k1_568_total_other_income_federal_amount(context):
    result = fact(context, 'other_income_federal_amount', type='money', label='Total other income. Attach schedule - (b) Amounts from federal Schedule K-1 (Form 1065)')
    return value(result, evidence=[embedded('b Total other income. Attach schedule'), embedded('(b)'), embedded('Amounts from'), embedded('federal Schedule K-1'), embedded('(Form 1065)')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_2.field_76', type='money', mode='user_entry')
def schedule_k1_568_total_other_income_california_adjustments(context):
    result = fact(context, 'total_other_income_california_adjustments', type='money', label='Total other income. Attach schedule - (c) California adjustments')
    return value(result, evidence=[embedded('b Total other income. Attach schedule'), embedded('(c)'), embedded('California adjustments')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_2.field_77', type='money', mode='calculated', provides='total_other_income_total_using_california_law')
def schedule_k1_568_total_other_income_total_using_california_law(context):
    col_b = field(context, 'ca.source_documents.2025_568_k_1.page_2.field_75', type='money')
    col_c = field(context, 'ca.source_documents.2025_568_k_1.page_2.field_76', type='money')
    evidence = [embedded('b Total other income. Attach schedule'), embedded('(d)'), embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')]
    if col_b is None and col_c is None:
        return no_value(evidence=[embedded('b Total other income. Attach schedule'), embedded('(d)'), embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')])
    b = field(context, 'ca.source_documents.2025_568_k_1.page_2.field_75', type='money', blank='zero')
    c = field(context, 'ca.source_documents.2025_568_k_1.page_2.field_76', type='money', blank='zero')
    return value(b + c, evidence=[embedded('b Total other income. Attach schedule'), embedded('(d)'), embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_2.field_78', type='money', mode='user_entry')
def schedule_k1_568_total_other_income_california_source_amount(context):
    result = fact(context, 'total_other_income_california_source_amount', type='money', label='Total other income. Attach schedule - (e) California source amounts and credits')
    return value(result, evidence=[embedded('b Total other income. Attach schedule'), embedded('(e)'), embedded('California'), embedded('source amounts'), embedded('and credits')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_2.field_79', type='money', mode='user_entry')
def schedule_k1_568_total_other_loss_federal_amount(context):
    result = fact(context, 'total_other_loss_federal_amount', type='money', label='Total other loss. Attach schedule - (b) Amounts from federal Schedule K-1 (Form 1065)')
    return value(result, evidence=[embedded('c Total other loss. Attach schedule'), embedded('(b)'), embedded('Amounts from'), embedded('federal Schedule K-1'), embedded('(Form 1065)')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_2.field_80', type='money', mode='user_entry')
def schedule_k1_568_total_other_loss_california_adjustments(context):
    result = fact(context, 'total_other_loss_california_adjustments', type='money', label='Total other loss. Attach schedule - (c) California adjustments')
    return value(result, evidence=[embedded('c Total other loss. Attach schedule'), embedded('(c)'), embedded('California adjustments')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_2.field_81', type='money', mode='calculated', provides='total_other_loss_total_using_california_law')
def schedule_k1_568_total_other_loss_total_using_california_law(context):
    col_b = field(context, 'ca.source_documents.2025_568_k_1.page_2.field_79', type='money')
    col_c = field(context, 'ca.source_documents.2025_568_k_1.page_2.field_80', type='money')
    evidence = [embedded('c Total other loss. Attach schedule'), embedded('(d)'), embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')]
    if col_b is None and col_c is None:
        return no_value(evidence=[embedded('c Total other loss. Attach schedule'), embedded('(d)'), embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')])
    b = field(context, 'ca.source_documents.2025_568_k_1.page_2.field_79', type='money', blank='zero')
    c = field(context, 'ca.source_documents.2025_568_k_1.page_2.field_80', type='money', blank='zero')
    return value(b + c, evidence=[embedded('c Total other loss. Attach schedule'), embedded('(d)'), embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_2.field_82', type='money', mode='user_entry')
def schedule_k1_568_total_other_loss_california_source_amount(context):
    result = fact(context, 'total_other_loss_california_source_amount', type='money', label='Total other loss. Attach schedule - (e) California source amounts and credits')
    return value(result, evidence=[embedded('c Total other loss. Attach schedule'), embedded('(e)'), embedded('California'), embedded('source amounts'), embedded('and credits')])

@field_rule(target="ca.source_documents.2025_568_k_1.page_3.field_1", type="text", mode="copied")
def schedule_k1_568_page_3_member_name(context):
    result = fact(
        context,
        "member_name",
        type="text",
        label="Member’s name",
    )
    return value(result, evidence=[embedded("Member’s name")])

@field_rule(target="ca.source_documents.2025_568_k_1.page_3.field_2", type="text", mode="copied")
def schedule_k1_568_page_3_member_tin(context):
    result = fact(
        context,
        "member_tin",
        type="text",
        label="Member’s identifying number",
    )
    return value(result, evidence=[embedded("Member’s identifying number")])

@field_rule(target='ca.source_documents.2025_568_k_1.page_3.field_3', type='money', mode='user_entry')
def schedule_k1_568_section_179_expense_deduction_federal_amount(context):
    result = fact(context, 'section_179_expense_deduction_federal_amount', type='money', label='Expense deduction for recovery property (IRC Section 179) - (b) Amounts from federal Schedule K-1 (Form 1065)')
    return value(result, evidence=[embedded('12 Expense deduction for recovery property  (IRC Section 179)  . . . . . . . . . . . . . . . . . . . .'), embedded('(b )'), embedded('Amounts from'), embedded('federal Schedule K-1'), embedded('(Form1065)')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_3.field_4', type='money', mode='user_entry')
def schedule_k1_568_section_179_expense_deduction_california_adjustments(context):
    result = fact(context, 'section_179_expense_deduction_california_adjustments', type='money', label='Expense deduction for recovery property (IRC Section 179) - (c) California adjustments')
    return value(result, evidence=[embedded('12 Expense deduction for recovery property  (IRC Section 179)  . . . . . . . . . . . . . . . . . . . .'), embedded('(c)'), embedded('California adjustments')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_3.field_5', type='money', mode='calculated', provides='section_179_expense_deduction_total_using_california_law')
def schedule_k1_568_section_179_expense_deduction_total_using_california_law(context):
    col_b = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_3', type='money')
    col_c = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_4', type='money')
    evidence = [embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')]
    if col_b is None and col_c is None:
        return no_value(evidence=[embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')])
    b = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_3', type='money', blank='zero')
    c = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_4', type='money', blank='zero')
    return value(b + c, evidence=[embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_3.field_6', type='money', mode='user_entry')
def schedule_k1_568_section_179_expense_deduction_california_source_amount(context):
    result = fact(context, 'section_179_expense_deduction_california_source_amount', type='money', label='Expense deduction for recovery property (IRC Section 179) - (e) California source amounts and credits')
    return value(result, evidence=[embedded('12 Expense deduction for recovery property  (IRC Section 179)  . . . . . . . . . . . . . . . . . . . .'), embedded('(e)'), embedded('California'), embedded('source amounts'), embedded('and credits')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_3.field_7', type='money', mode='user_entry')
def schedule_k1_568_cash_contributions_federal_amount(context):
    result = fact(context, 'cash_contributions_federal_amount', type='money', label='Cash contributions - (b) Amounts from federal Schedule K-1 (Form 1065)')
    return value(result, evidence=[embedded('13 a Cash contributions . . . . . . . . . . . . . . . . . . . .'), embedded('(b )'), embedded('Amounts from'), embedded('federal Schedule K-1'), embedded('(Form1065)')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_3.field_8', type='money', mode='user_entry')
def schedule_k1_568_cash_contributions_california_adjustments(context):
    result = fact(context, 'cash_contributions_california_adjustments', type='money', label='Cash contributions - (c) California adjustments')
    return value(result, evidence=[embedded('13 a Cash contributions . . . . . . . . . . . . . . . . . . . .'), embedded('(c)'), embedded('California adjustments')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_3.field_9', type='money', mode='calculated', provides='cash_contributions_total_using_california_law')
def schedule_k1_568_cash_contributions_total_using_california_law(context):
    col_b = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_7', type='money')
    col_c = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_8', type='money')
    evidence = [embedded('13 a Cash contributions . . . . . . . . . . . . . . . . . . . .'), embedded('(d)'), embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')]
    if col_b is None and col_c is None:
        return no_value(evidence=[embedded('13 a Cash contributions . . . . . . . . . . . . . . . . . . . .'), embedded('(d)'), embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')])
    b = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_7', type='money', blank='zero')
    c = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_8', type='money', blank='zero')
    return value(b + c, evidence=[embedded('13 a Cash contributions . . . . . . . . . . . . . . . . . . . .'), embedded('(d)'), embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_3.field_10', type='money', mode='user_entry')
def schedule_k1_568_noncash_contributions_federal_amount(context):
    result = fact(context, 'noncash_contributions_federal_amount', type='money', label='Noncash contributions - (b) Amounts from federal Schedule K-1 (Form 1065)')
    return value(result, evidence=[embedded('b Noncash contributions . . . . . . . . . . . . . . . . .'), embedded('(b )'), embedded('Amounts from'), embedded('federal Schedule K-1'), embedded('(Form1065)')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_3.field_11', type='money', mode='user_entry')
def schedule_k1_568_noncash_contributions_california_adjustments(context):
    result = fact(context, 'noncash_contributions_california_adjustments', type='money', label='Noncash contributions - (c) California adjustments')
    return value(result, evidence=[embedded('b Noncash contributions . . . . . . . . . . . . . . . . .'), embedded('(c)'), embedded('California adjustments')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_3.field_12', type='money', mode='calculated', provides='noncash_contributions_total_using_california_law')
def schedule_k1_568_noncash_contributions_total_using_california_law(context):
    col_b = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_10', type='money')
    col_c = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_11', type='money')
    evidence = [embedded('b Noncash contributions . . . . . . . . . . . . . . . . .'), embedded('(d)'), embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')]
    if col_b is None and col_c is None:
        return no_value(evidence=[embedded('b Noncash contributions . . . . . . . . . . . . . . . . .'), embedded('(d)'), embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')])
    b = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_10', type='money', blank='zero')
    c = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_11', type='money', blank='zero')
    return value(b + c, evidence=[embedded('b Noncash contributions . . . . . . . . . . . . . . . . .'), embedded('(d)'), embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_3.field_13', type='money', mode='user_entry')
def schedule_k1_568_investment_interest_expense_federal_amount(context):
    result = fact(context, 'investment_interest_expense_federal_amount', type='money', label='Investment interest expense - (b) Amounts from federal Schedule K-1 (Form 1065)')
    return value(result, evidence=[embedded('c Investment interest expense . . . . . . . . . . . .'), embedded('(b )'), embedded('Amounts from'), embedded('federal Schedule K-1'), embedded('(Form1065)')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_3.field_14', type='money', mode='user_entry')
def schedule_k1_568_investment_interest_expense_california_adjustments(context):
    result = fact(context, 'investment_interest_expense_california_adjustments', type='money', label='Investment interest expense - (c) California adjustments')
    return value(result, evidence=[embedded('c Investment interest expense . . . . . . . . . . . .'), embedded('(c)'), embedded('California adjustments')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_3.field_15', type='money', mode='calculated', provides='investment_interest_expense_total_using_california_law')
def schedule_k1_568_investment_interest_expense_total_using_california_law(context):
    col_b = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_13', type='money')
    col_c = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_14', type='money')
    evidence = [embedded('c Investment interest expense . . . . . . . . . . . .'), embedded('(d)'), embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')]
    if col_b is None and col_c is None:
        return no_value(evidence=[embedded('c Investment interest expense . . . . . . . . . . . .'), embedded('(d)'), embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')])
    b = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_13', type='money', blank='zero')
    c = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_14', type='money', blank='zero')
    return value(b + c, evidence=[embedded('c Investment interest expense . . . . . . . . . . . .'), embedded('(d)'), embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_3.field_16', type='money', mode='user_entry')
def schedule_k1_568_investment_interest_expense_california_source_amount(context):
    result = fact(context, 'investment_interest_expense_california_source_amount', type='money', label='Investment interest expense - (e) California source amounts and credits')
    return value(result, evidence=[embedded('c Investment interest expense . . . . . . . . . . . .'), embedded('(e)'), embedded('California'), embedded('source amounts'), embedded('and credits')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_3.field_17', type='money', mode='user_entry')
def schedule_k1_568_expenditures_subject_to_section_59e_election_federal_amount(context):
    result = fact(context, 'expenditures_subject_to_section_59e_election_federal_amount', type='money', label='Total expenditures to which an IRC Section 59(e) election may apply - (b) Amounts from federal Schedule K-1 (Form 1065)')
    return value(result, evidence=[embedded('d 1 Total expenditures to which an IRC'), embedded('Section 59(e) election may apply.. . . . . . . .'), embedded('(b )'), embedded('Amounts from'), embedded('federal Schedule K-1'), embedded('(Form1065)')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_3.field_18', type='money', mode='user_entry')
def schedule_k1_568_expenditures_subject_to_section_59e_election_california_adjustments(context):
    result = fact(context, 'expenditures_subject_to_section_59e_election_california_adjustments', type='money', label='Total expenditures to which an IRC Section 59(e) election may apply - (c) California adjustments')
    return value(result, evidence=[embedded('d 1 Total expenditures to which an IRC'), embedded('Section 59(e) election may apply.. . . . . . . .'), embedded('(c)'), embedded('California adjustments')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_3.field_19', type='money', mode='calculated', provides='expenditures_subject_to_section_59e_election_total_using_california_law')
def schedule_k1_568_expenditures_subject_to_section_59e_election_total_using_california_law(context):
    col_b = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_17', type='money')
    col_c = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_18', type='money')
    evidence = [embedded('d 1 Total expenditures to which an IRC'), embedded('Section 59(e) election may apply.. . . . . . . .'), embedded('(d)'), embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')]
    if col_b is None and col_c is None:
        return no_value(evidence=[embedded('d 1 Total expenditures to which an IRC'), embedded('Section 59(e) election may apply.. . . . . . . .'), embedded('(d)'), embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')])
    b = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_17', type='money', blank='zero')
    c = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_18', type='money', blank='zero')
    return value(b + c, evidence=[embedded('d 1 Total expenditures to which an IRC'), embedded('Section 59(e) election may apply.. . . . . . . .'), embedded('(d)'), embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_3.field_20', type='money', mode='user_entry')
def schedule_k1_568_expenditures_subject_to_section_59e_election_california_source_amount(context):
    result = fact(context, 'expenditures_subject_to_section_59e_election_california_source_amount', type='money', label='Total expenditures to which an IRC Section 59(e) election may apply - (e) California source amounts and credits')
    return value(result, evidence=[embedded('d 1 Total expenditures to which an IRC'), embedded('Section 59(e) election may apply.. . . . . . . .'), embedded('(e)'), embedded('California'), embedded('source amounts'), embedded('and credits')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_3.field_21', type='text', mode='user_entry')
def schedule_k1_568_expenditures_subject_to_section_59e_election_type(context):
    result = fact(context, 'expenditures_subject_to_section_59e_election_type', type='text', label='Type of expenditures')
    return value(result, evidence=[embedded('2 Type of expenditures ________________.')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_3.field_22', type='money', mode='user_entry')
def schedule_k1_568_deductions_related_to_portfolio_income_federal_amount(context):
    result = fact(context, 'deductions_related_to_portfolio_income_federal_amount', type='money', label='Deductions related to portfolio income. Attach schedule - (b) Amounts from federal Schedule K-1 (Form 1065)')
    return value(result, evidence=[embedded('e Deductions related to portfolio income.'), embedded('Attach schedule. . . . . . . . . . . . . . . . . . . . . . .'), embedded('(b )'), embedded('Amounts from'), embedded('federal Schedule K-1'), embedded('(Form1065)')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_3.field_23', type='money', mode='user_entry')
def schedule_k1_568_deductions_related_to_portfolio_income_california_adjustments(context):
    result = fact(context, 'deductions_related_to_portfolio_income_california_adjustments', type='money', label='Deductions related to portfolio income. Attach schedule - (c) California adjustments')
    return value(result, evidence=[embedded('e Deductions related to portfolio income.'), embedded('Attach schedule. . . . . . . . . . . . . . . . . . . . . . .'), embedded('(c)'), embedded('California adjustments')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_3.field_24', type='money', mode='calculated', provides='deductions_related_to_portfolio_income_total_using_california_law')
def schedule_k1_568_deductions_related_to_portfolio_income_total_using_california_law(context):
    col_b = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_22', type='money')
    col_c = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_23', type='money')
    evidence = [embedded('e Deductions related to portfolio income.'), embedded('Attach schedule. . . . . . . . . . . . . . . . . . . . . . .'), embedded('(d)'), embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')]
    if col_b is None and col_c is None:
        return no_value(evidence=[embedded('e Deductions related to portfolio income.'), embedded('Attach schedule. . . . . . . . . . . . . . . . . . . . . . .'), embedded('(d)'), embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')])
    b = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_22', type='money', blank='zero')
    c = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_23', type='money', blank='zero')
    return value(b + c, evidence=[embedded('e Deductions related to portfolio income.'), embedded('Attach schedule. . . . . . . . . . . . . . . . . . . . . . .'), embedded('(d)'), embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_3.field_25', type='money', mode='user_entry')
def schedule_k1_568_deductions_related_to_portfolio_income_california_source_amount(context):
    result = fact(context, 'deductions_related_to_portfolio_income_california_source_amount', type='money', label='Deductions related to portfolio income. Attach schedule - (e) California source amounts and credits')
    return value(result, evidence=[embedded('e Deductions related to portfolio income.'), embedded('Attach schedule. . . . . . . . . . . . . . . . . . . . . . .'), embedded('(e)'), embedded('California'), embedded('source amounts'), embedded('and credits')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_3.field_26', type='money', mode='user_entry')
def schedule_k1_568_other_deductions_federal_amount(context):
    result = fact(context, 'other_deductions_federal_amount', type='money', label='Other deductions. Attach schedule - (b) Amounts from federal Schedule K-1 (Form 1065)')
    return value(result, evidence=[embedded('f Other deductions. Attach schedule'), embedded('(b )'), embedded('Amounts from'), embedded('federal Schedule K-1'), embedded('(Form1065)')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_3.field_27', type='money', mode='user_entry')
def schedule_k1_568_other_deductions_california_adjustments(context):
    result = fact(context, 'other_deductions_california_adjustments', type='money', label='Other deductions. Attach schedule - (c) California adjustments')
    return value(result, evidence=[embedded('f Other deductions. Attach schedule'), embedded('(c)'), embedded('California adjustments')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_3.field_28', type='money', mode='calculated', provides='other_deductions_total_using_california_law')
def schedule_k1_568_other_deductions_total_using_california_law(context):
    col_b = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_26', type='money')
    col_c = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_27', type='money')
    evidence = [embedded('f Other deductions. Attach schedule'), embedded('(d)'), embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')]
    if col_b is None and col_c is None:
        return no_value(evidence=[embedded('f Other deductions. Attach schedule'), embedded('(d)'), embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')])
    b = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_26', type='money', blank='zero')
    c = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_27', type='money', blank='zero')
    return value(b + c, evidence=[embedded('f Other deductions. Attach schedule'), embedded('(d)'), embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_3.field_29', type='money', mode='user_entry')
def schedule_k1_568_other_deductions_california_source_amount(context):
    result = fact(context, 'other_deductions_california_source_amount', type='money', label='Other deductions. Attach schedule - (e) California source amounts and credits')
    return value(result, evidence=[embedded('f Other deductions. Attach schedule'), embedded('(e)'), embedded('California'), embedded('source amounts'), embedded('and credits')])

@field_rule(target="ca.source_documents.2025_568_k_1.page_3.field_30", type="money", mode="user_entry")
def schedule_k1_568_total_withholding_total_using_california_law(context):
    result = fact(
        context,
        "total_withholding_total_using_california_law",
        type="money",
        label="Total withholding (equals amount on Form 592-B if calendar year LLC) - (d) Total amounts using California law. Combine col. (b) and col. (c)",
    )
    return value(
        result,
        evidence=[
            embedded("15 a Total withholding (equals amount on"),
            embedded("Form 592-B if calendar year LLC)"),
            embedded("(d)"),
            embedded("Total amounts using"),
            embedded("California law. Combine"),
            embedded("col. (b) and col. (c)"),
        ],
    )

@field_rule(target="ca.source_documents.2025_568_k_1.page_3.field_31", type="money", mode="user_entry")
def schedule_k1_568_total_withholding_california_source_amount(context):
    result = fact(
        context,
        "total_withholding_california_source_amount",
        type="money",
        label="Total withholding (equals amount on Form 592-B if calendar year LLC) - (e) California source amounts and credits",
    )
    return value(
        result,
        evidence=[
            embedded("15 a Total withholding (equals amount on"),
            embedded("Form 592-B if calendar year LLC)"),
            embedded("(e)"),
            embedded("California"),
            embedded("source amounts"),
            embedded("and credits"),
        ],
    )

@field_rule(target="ca.source_documents.2025_568_k_1.page_3.field_32", type="money", mode="user_entry")
def schedule_k1_568_low_income_housing_credit_total_using_california_law(context):
    result = fact(
        context,
        "low_income_housing_credit_total_using_california_law",
        type="money",
        label="Low-income housing credit - (d) Total amounts using California law. Combine col. (b) and col. (c)",
    )
    return value(
        result,
        evidence=[
            embedded("b Low-income housing credit"),
            embedded("(d)"),
            embedded("Total amounts using"),
            embedded("California law. Combine"),
            embedded("col. (b) and col. (c)"),
        ],
    )

@field_rule(target="ca.source_documents.2025_568_k_1.page_3.field_33", type="money", mode="user_entry")
def schedule_k1_568_low_income_housing_credit_california_source_amount(context):
    result = fact(
        context,
        "low_income_housing_credit_california_source_amount",
        type="money",
        label="Low-income housing credit - (e) California source amounts and credits",
    )
    return value(
        result,
        evidence=[
            embedded("b Low-income housing credit"),
            embedded("(e)"),
            embedded("California"),
            embedded("source amounts"),
            embedded("and credits"),
        ],
    )

@field_rule(target="ca.source_documents.2025_568_k_1.page_3.field_34", type="money", mode="user_entry")
def schedule_k1_568_credits_other_than_15b_rental_real_estate_total_using_california_law(context):
    result = fact(
        context,
        "credits_other_than_15b_rental_real_estate_total_using_california_law",
        type="money",
        label="Credits other than line 15b related to rental real estate activities. Attach schedule - (d) Total amounts using California law. Combine col. (b) and col. (c)",
    )
    return value(
        result,
        evidence=[
            embedded("c Credits other than line 15b related to rental"),
            embedded("real estate activities. Attach schedule"),
            embedded("(d)"),
            embedded("Total amounts using"),
            embedded("California law. Combine"),
            embedded("col. (b) and col. (c)"),
        ],
    )

@field_rule(target="ca.source_documents.2025_568_k_1.page_3.field_35", type="money", mode="user_entry")
def schedule_k1_568_credits_other_than_15b_rental_real_estate_california_source_amount(context):
    result = fact(
        context,
        "credits_other_than_15b_rental_real_estate_california_source_amount",
        type="money",
        label="Credits other than line 15b related to rental real estate activities. Attach schedule - (e) California source amounts and credits",
    )
    return value(
        result,
        evidence=[
            embedded("c Credits other than line 15b related to rental"),
            embedded("real estate activities. Attach schedule"),
            embedded("(e)"),
            embedded("California"),
            embedded("source amounts"),
            embedded("and credits"),
        ],
    )

@field_rule(target="ca.source_documents.2025_568_k_1.page_3.field_36", type="money", mode="user_entry")
def schedule_k1_568_credits_related_to_other_rental_activities_total_using_california_law(context):
    result = fact(
        context,
        "credits_related_to_other_rental_activities_total_using_california_law",
        type="money",
        label="Credits related to other rental activities. Attach schedule - (d) Total amounts using California law. Combine col. (b) and col. (c)",
    )
    return value(
        result,
        evidence=[
            embedded("d Credits related to other rental activities."),
            embedded("Attach schedule"),
            embedded("(d)"),
            embedded("Total amounts using"),
            embedded("California law. Combine"),
            embedded("col. (b) and col. (c)"),
        ],
    )

@field_rule(target="ca.source_documents.2025_568_k_1.page_3.field_37", type="money", mode="user_entry")
def schedule_k1_568_credits_related_to_other_rental_activities_california_source_amount(context):
    result = fact(
        context,
        "credits_related_to_other_rental_activities_california_source_amount",
        type="money",
        label="Credits related to other rental activities. Attach schedule - (e) California source amounts and credits",
    )
    return value(
        result,
        evidence=[
            embedded("d Credits related to other rental activities."),
            embedded("Attach schedule"),
            embedded("(e)"),
            embedded("California"),
            embedded("source amounts"),
            embedded("and credits"),
        ],
    )

@field_rule(target="ca.source_documents.2025_568_k_1.page_3.field_38", type="money", mode="user_entry")
def schedule_k1_568_nonconsenting_nonresident_members_tax_paid_by_llc_total_using_california_law(context):
    result = fact(
        context,
        "nonconsenting_nonresident_members_tax_paid_by_llc_total_using_california_law",
        type="money",
        label="Nonconsenting nonresident members’ tax paid by LLC - (d) Total amounts using California law. Combine col. (b) and col. (c)",
    )
    return value(
        result,
        evidence=[
            embedded("e Nonconsenting nonresident members’"),
            embedded("tax paid by LLC"),
            embedded("(d)"),
            embedded("Total amounts using"),
            embedded("California law. Combine"),
            embedded("col. (b) and col. (c)"),
        ],
    )

@field_rule(target="ca.source_documents.2025_568_k_1.page_3.field_39", type="money", mode="user_entry")
def schedule_k1_568_nonconsenting_nonresident_members_tax_paid_by_llc_california_source_amount(context):
    result = fact(
        context,
        "nonconsenting_nonresident_members_tax_paid_by_llc_california_source_amount",
        type="money",
        label="Nonconsenting nonresident members’ tax paid by LLC - (e) California source amounts and credits",
    )
    return value(
        result,
        evidence=[
            embedded("e Nonconsenting nonresident members’"),
            embedded("tax paid by LLC"),
            embedded("(e)"),
            embedded("California"),
            embedded("source amounts"),
            embedded("and credits"),
        ],
    )

@field_rule(target="ca.source_documents.2025_568_k_1.page_3.field_40", type="money", mode="user_entry")
def schedule_k1_568_other_credits_total_using_california_law(context):
    result = fact(
        context,
        "other_credits_total_using_california_law",
        type="money",
        label="Other credits – Attach required schedules or statements - (d) Total amounts using California law. Combine col. (b) and col. (c)",
    )
    return value(
        result,
        evidence=[
            embedded("f Other credits – Attach required schedules"),
            embedded("or statements"),
            embedded("(d)"),
            embedded("Total amounts using"),
            embedded("California law. Combine"),
            embedded("col. (b) and col. (c)"),
        ],
    )

@field_rule(target="ca.source_documents.2025_568_k_1.page_3.field_41", type="money", mode="user_entry")
def schedule_k1_568_other_credits_california_source_amount(context):
    result = fact(
        context,
        "other_credits_california_source_amount",
        type="money",
        label="Other credits – Attach required schedules or statements - (e) California source amounts and credits",
    )
    return value(
        result,
        evidence=[
            embedded("f Other credits – Attach required schedules"),
            embedded("or statements"),
            embedded("(e)"),
            embedded("California"),
            embedded("source amounts"),
            embedded("and credits"),
        ],
    )

@field_rule(target='ca.source_documents.2025_568_k_1.page_3.field_42', type='money', mode='user_entry')
def schedule_k1_568_amt_depreciation_adjustment_federal_amount(context):
    result = fact(context, 'amt_depreciation_adjustment_federal_amount', type='money', label='Depreciation adjustment on property placed in service after 1986 - (b) Amounts from federal Schedule K-1 (Form 1065)')
    return value(result, evidence=[embedded('17 a Depreciation adjustment on property placed'), embedded('in service after 1986'), embedded('Amounts from'), embedded('federal Schedule K-1'), embedded('(Form1065)')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_3.field_43', type='money', mode='user_entry')
def schedule_k1_568_amt_depreciation_adjustment_california_adjustments(context):
    result = fact(context, 'amt_depreciation_adjustment_california_adjustments', type='money', label='Depreciation adjustment on property placed in service after 1986 - (c) California adjustments')
    return value(result, evidence=[embedded('17 a Depreciation adjustment on property placed'), embedded('in service after 1986'), embedded('California adjustments')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_3.field_44', type='money', mode='calculated', provides='amt_depreciation_adjustment_total_using_california_law')
def schedule_k1_568_amt_depreciation_adjustment_total_using_california_law(context):
    col_b = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_42', type='money')
    col_c = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_43', type='money')
    evidence = [embedded('17 a Depreciation adjustment on property placed'), embedded('in service after 1986'), embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')]
    if col_b is None and col_c is None:
        return no_value(evidence=[embedded('17 a Depreciation adjustment on property placed'), embedded('in service after 1986'), embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')])
    b = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_42', type='money', blank='zero')
    c = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_43', type='money', blank='zero')
    return value(b + c, evidence=[embedded('17 a Depreciation adjustment on property placed'), embedded('in service after 1986'), embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_3.field_45', type='money', mode='user_entry')
def schedule_k1_568_amt_depreciation_adjustment_california_source_amount(context):
    result = fact(context, 'amt_depreciation_adjustment_california_source_amount', type='money', label='Depreciation adjustment on property placed in service after 1986 - (e) California source amounts and credits')
    return value(result, evidence=[embedded('17 a Depreciation adjustment on property placed'), embedded('in service after 1986'), embedded('California'), embedded('source amounts'), embedded('and credits')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_3.field_46', type='money', mode='user_entry')
def schedule_k1_568_amt_adjusted_gain_or_loss_federal_amount(context):
    result = fact(context, 'amt_adjusted_gain_or_loss_federal_amount', type='money', label='Adjusted gain or loss - (b) Amounts from federal Schedule K-1 (Form 1065)')
    return value(result, evidence=[embedded('b Adjusted gain or loss'), embedded('Amounts from'), embedded('federal Schedule K-1'), embedded('(Form1065)')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_3.field_47', type='money', mode='user_entry')
def schedule_k1_568_amt_adjusted_gain_or_loss_california_adjustments(context):
    result = fact(context, 'amt_adjusted_gain_or_loss_california_adjustments', type='money', label='Adjusted gain or loss - (c) California adjustments')
    return value(result, evidence=[embedded('b Adjusted gain or loss'), embedded('California adjustments')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_3.field_48', type='money', mode='calculated', provides='amt_adjusted_gain_or_loss_total_using_california_law')
def schedule_k1_568_amt_adjusted_gain_or_loss_total_using_california_law(context):
    col_b = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_46', type='money')
    col_c = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_47', type='money')
    evidence = [embedded('b Adjusted gain or loss'), embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')]
    if col_b is None and col_c is None:
        return no_value(evidence=[embedded('b Adjusted gain or loss'), embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')])
    b = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_46', type='money', blank='zero')
    c = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_47', type='money', blank='zero')
    return value(b + c, evidence=[embedded('b Adjusted gain or loss'), embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_3.field_49', type='money', mode='user_entry')
def schedule_k1_568_amt_adjusted_gain_or_loss_california_source_amount(context):
    result = fact(context, 'amt_adjusted_gain_or_loss_california_source_amount', type='money', label='Adjusted gain or loss - (e) California source amounts and credits')
    return value(result, evidence=[embedded('b Adjusted gain or loss'), embedded('California'), embedded('source amounts'), embedded('and credits')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_3.field_50', type='money', mode='user_entry')
def schedule_k1_568_amt_depletion_other_than_oil_and_gas_federal_amount(context):
    result = fact(context, 'amt_depletion_other_than_oil_and_gas_federal_amount', type='money', label='Depletion (other than oil & gas) - (b) Amounts from federal Schedule K-1 (Form 1065)')
    return value(result, evidence=[embedded('c Depletion (other than oil & gas)'), embedded('Amounts from'), embedded('federal Schedule K-1'), embedded('(Form1065)')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_3.field_51', type='money', mode='user_entry')
def schedule_k1_568_amt_depletion_other_than_oil_and_gas_california_adjustments(context):
    result = fact(context, 'amt_depletion_other_than_oil_and_gas_california_adjustments', type='money', label='Depletion (other than oil & gas) - (c) California adjustments')
    return value(result, evidence=[embedded('c Depletion (other than oil & gas)'), embedded('California adjustments')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_3.field_52', type='money', mode='calculated', provides='amt_depletion_other_than_oil_and_gas_total_using_california_law')
def schedule_k1_568_amt_depletion_other_than_oil_and_gas_total_using_california_law(context):
    col_b = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_50', type='money')
    col_c = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_51', type='money')
    evidence = [embedded('c Depletion (other than oil & gas)'), embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')]
    if col_b is None and col_c is None:
        return no_value(evidence=[embedded('c Depletion (other than oil & gas)'), embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')])
    b = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_50', type='money', blank='zero')
    c = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_51', type='money', blank='zero')
    return value(b + c, evidence=[embedded('c Depletion (other than oil & gas)'), embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_3.field_53', type='money', mode='user_entry')
def schedule_k1_568_amt_depletion_other_than_oil_and_gas_california_source_amount(context):
    result = fact(context, 'amt_depletion_other_than_oil_and_gas_california_source_amount', type='money', label='Depletion (other than oil & gas) - (e) California source amounts and credits')
    return value(result, evidence=[embedded('c Depletion (other than oil & gas)'), embedded('California'), embedded('source amounts'), embedded('and credits')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_3.field_54', type='money', mode='user_entry')
def schedule_k1_568_amt_gross_income_from_oil_gas_geothermal_properties_federal_amount(context):
    result = fact(context, 'amt_gross_income_from_oil_gas_geothermal_properties_federal_amount', type='money', label='Gross income from oil, gas, and geothermal properties - (b) Amounts from federal Schedule K-1 (Form 1065)')
    return value(result, evidence=[embedded('d Gross income from oil, gas, and'), embedded('geothermal properties'), embedded('Amounts from'), embedded('federal Schedule K-1'), embedded('(Form1065)')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_3.field_55', type='money', mode='user_entry')
def schedule_k1_568_amt_gross_income_from_oil_gas_geothermal_properties_california_adjustments(context):
    result = fact(context, 'amt_gross_income_from_oil_gas_geothermal_properties_california_adjustments', type='money', label='Gross income from oil, gas, and geothermal properties - (c) California adjustments')
    return value(result, evidence=[embedded('d Gross income from oil, gas, and'), embedded('geothermal properties'), embedded('California adjustments')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_3.field_56', type='money', mode='calculated', provides='amt_gross_income_from_oil_gas_geothermal_properties_total_using_california_law')
def schedule_k1_568_amt_gross_income_from_oil_gas_geothermal_properties_total_using_california_law(context):
    col_b = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_54', type='money')
    col_c = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_55', type='money')
    evidence = [embedded('d Gross income from oil, gas, and'), embedded('geothermal properties'), embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')]
    if col_b is None and col_c is None:
        return no_value(evidence=[embedded('d Gross income from oil, gas, and'), embedded('geothermal properties'), embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')])
    b = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_54', type='money', blank='zero')
    c = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_55', type='money', blank='zero')
    return value(b + c, evidence=[embedded('d Gross income from oil, gas, and'), embedded('geothermal properties'), embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_3.field_57', type='money', mode='user_entry')
def schedule_k1_568_amt_gross_income_from_oil_gas_geothermal_properties_california_source_amount(context):
    result = fact(context, 'amt_gross_income_from_oil_gas_geothermal_properties_california_source_amount', type='money', label='Gross income from oil, gas, and geothermal properties - (e) California source amounts and credits')
    return value(result, evidence=[embedded('d Gross income from oil, gas, and'), embedded('geothermal properties'), embedded('California'), embedded('source amounts'), embedded('and credits')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_3.field_58', type='money', mode='user_entry')
def schedule_k1_568_amt_deductions_allocable_to_oil_gas_geothermal_properties_federal_amount(context):
    result = fact(context, 'amt_deductions_allocable_to_oil_gas_geothermal_properties_federal_amount', type='money', label='Deductions allocable to oil, gas, and geothermal properties - (b) Amounts from federal Schedule K-1 (Form 1065)')
    return value(result, evidence=[embedded('e Deductions allocable to oil, gas, and'), embedded('geothermal properties'), embedded('Amounts from'), embedded('federal Schedule K-1'), embedded('(Form1065)')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_3.field_59', type='money', mode='user_entry')
def schedule_k1_568_amt_deductions_allocable_to_oil_gas_geothermal_properties_california_adjustments(context):
    result = fact(context, 'amt_deductions_allocable_to_oil_gas_geothermal_properties_california_adjustments', type='money', label='Deductions allocable to oil, gas, and geothermal properties - (c) California adjustments')
    return value(result, evidence=[embedded('e Deductions allocable to oil, gas, and'), embedded('geothermal properties'), embedded('California adjustments')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_3.field_60', type='money', mode='calculated', provides='amt_deductions_allocable_to_oil_gas_geothermal_properties_total_using_california_law')
def schedule_k1_568_amt_deductions_allocable_to_oil_gas_geothermal_properties_total_using_california_law(context):
    col_b = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_58', type='money')
    col_c = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_59', type='money')
    evidence = [embedded('e Deductions allocable to oil, gas, and'), embedded('geothermal properties'), embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')]
    if col_b is None and col_c is None:
        return no_value(evidence=[embedded('e Deductions allocable to oil, gas, and'), embedded('geothermal properties'), embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')])
    b = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_58', type='money', blank='zero')
    c = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_59', type='money', blank='zero')
    return value(b + c, evidence=[embedded('e Deductions allocable to oil, gas, and'), embedded('geothermal properties'), embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_3.field_61', type='money', mode='user_entry')
def schedule_k1_568_amt_deductions_allocable_to_oil_gas_geothermal_properties_california_source_amount(context):
    result = fact(context, 'amt_deductions_allocable_to_oil_gas_geothermal_properties_california_source_amount', type='money', label='Deductions allocable to oil, gas, and geothermal properties - (e) California source amounts and credits')
    return value(result, evidence=[embedded('e Deductions allocable to oil, gas, and'), embedded('geothermal properties'), embedded('California'), embedded('source amounts'), embedded('and credits')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_3.field_62', type='money', mode='user_entry')
def schedule_k1_568_amt_other_alternative_minimum_tax_items_federal_amount(context):
    result = fact(context, 'amt_other_alternative_minimum_tax_items_federal_amount', type='money', label='Other alternative minimum tax items. Attach schedule - (b) Amounts from federal Schedule K-1 (Form 1065)')
    return value(result, evidence=[embedded('f Other alternative minimum tax items.'), embedded('Attach schedule'), embedded('(b )'), embedded('Amounts from'), embedded('federal Schedule K-1'), embedded('(Form1065)')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_3.field_63', type='money', mode='user_entry')
def schedule_k1_568_amt_other_alternative_minimum_tax_items_california_adjustments(context):
    result = fact(context, 'amt_other_alternative_minimum_tax_items_california_adjustments', type='money', label='Other alternative minimum tax items. Attach schedule - (c) California adjustments')
    return value(result, evidence=[embedded('f Other alternative minimum tax items.'), embedded('Attach schedule'), embedded('(c)'), embedded('California adjustments')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_3.field_64', type='money', mode='calculated', provides='amt_other_alternative_minimum_tax_items_total_using_california_law')
def schedule_k1_568_amt_other_alternative_minimum_tax_items_total_using_california_law(context):
    col_b = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_62', type='money')
    col_c = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_63', type='money')
    evidence = [embedded('f Other alternative minimum tax items.'), embedded('Attach schedule'), embedded('(d)'), embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')]
    if col_b is None and col_c is None:
        return no_value(evidence=[embedded('f Other alternative minimum tax items.'), embedded('Attach schedule'), embedded('(d)'), embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')])
    b = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_62', type='money', blank='zero')
    c = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_63', type='money', blank='zero')
    return value(b + c, evidence=[embedded('f Other alternative minimum tax items.'), embedded('Attach schedule'), embedded('(d)'), embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_3.field_65', type='money', mode='user_entry')
def schedule_k1_568_amt_other_alternative_minimum_tax_items_california_source_amount(context):
    result = fact(context, 'amt_other_alternative_minimum_tax_items_california_source_amount', type='money', label='Other alternative minimum tax items. Attach schedule - (e) California source amounts and credits')
    return value(result, evidence=[embedded('f Other alternative minimum tax items.'), embedded('Attach schedule'), embedded('(e)'), embedded('California'), embedded('source amounts'), embedded('and credits')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_3.field_66', type='money', mode='user_entry')
def schedule_k1_568_tax_exempt_interest_income_federal_amount(context):
    result = fact(context, 'tax_exempt_interest_income_federal_amount', type='money', label='Tax-exempt interest income - (b) Amounts from federal Schedule K-1 (Form 1065)')
    return value(result, evidence=[embedded('18 a Tax-exempt interest income'), embedded('(b )'), embedded('Amounts from'), embedded('federal Schedule K-1')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_3.field_67', type='money', mode='user_entry')
def schedule_k1_568_tax_exempt_interest_income_california_adjustments(context):
    result = fact(context, 'tax_exempt_interest_income_california_adjustments', type='money', label='Tax-exempt interest income - (c) California adjustments')
    return value(result, evidence=[embedded('18 a Tax-exempt interest income'), embedded('(c)'), embedded('California adjustments')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_3.field_68', type='money', mode='calculated', provides='tax_exempt_interest_income_total_using_california_law')
def schedule_k1_568_tax_exempt_interest_income_total_using_california_law(context):
    col_b = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_66', type='money')
    col_c = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_67', type='money')
    evidence = [embedded('18 a Tax-exempt interest income'), embedded('(d)'), embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')]
    if col_b is None and col_c is None:
        return no_value(evidence=[embedded('18 a Tax-exempt interest income'), embedded('(d)'), embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')])
    b = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_66', type='money', blank='zero')
    c = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_67', type='money', blank='zero')
    return value(b + c, evidence=[embedded('18 a Tax-exempt interest income'), embedded('(d)'), embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_3.field_69', type='money', mode='user_entry')
def schedule_k1_568_tax_exempt_interest_income_california_source_amount(context):
    result = fact(context, 'tax_exempt_interest_income_california_source_amount', type='money', label='Tax-exempt interest income - (e) California source amounts and credits')
    return value(result, evidence=[embedded('18 a Tax-exempt interest income'), embedded('(e)'), embedded('California'), embedded('source amounts'), embedded('and credits')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_3.field_70', type='money', mode='user_entry')
def schedule_k1_568_other_tax_exempt_income_federal_amount(context):
    result = fact(context, 'other_tax_exempt_income_federal_amount', type='money', label='Other tax-exempt income - (b) Amounts from federal Schedule K-1 (Form 1065)')
    return value(result, evidence=[embedded('b Other tax-exempt income'), embedded('(b )'), embedded('Amounts from'), embedded('federal Schedule K-1')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_3.field_71', type='money', mode='user_entry')
def schedule_k1_568_other_tax_exempt_income_california_adjustments(context):
    result = fact(context, 'other_tax_exempt_income_california_adjustments', type='money', label='Other tax-exempt income - (c) California adjustments')
    return value(result, evidence=[embedded('b Other tax-exempt income'), embedded('(c)'), embedded('California adjustments')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_3.field_72', type='money', mode='calculated', provides='other_tax_exempt_income_total_using_california_law')
def schedule_k1_568_other_tax_exempt_income_total_using_california_law(context):
    col_b = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_70', type='money')
    col_c = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_71', type='money')
    evidence = [embedded('b Other tax-exempt income'), embedded('(d)'), embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')]
    if col_b is None and col_c is None:
        return no_value(evidence=[embedded('b Other tax-exempt income'), embedded('(d)'), embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')])
    b = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_70', type='money', blank='zero')
    c = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_71', type='money', blank='zero')
    return value(b + c, evidence=[embedded('b Other tax-exempt income'), embedded('(d)'), embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_3.field_73', type='money', mode='user_entry')
def schedule_k1_568_other_tax_exempt_income_california_source_amount(context):
    result = fact(context, 'other_tax_exempt_income_california_source_amount', type='money', label='Other tax-exempt income - (e) California source amounts and credits')
    return value(result, evidence=[embedded('b Other tax-exempt income'), embedded('(e)'), embedded('California'), embedded('source amounts'), embedded('and credits')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_3.field_74', type='money', mode='user_entry')
def schedule_k1_568_nondeductible_expenses_federal_amount(context):
    result = fact(context, 'nondeductible_expenses_federal_amount', type='money', label='Nondeductible expenses - (b) Amounts from federal Schedule K-1 (Form 1065)')
    return value(result, evidence=[embedded('c Nondeductible expenses'), embedded('(b )'), embedded('Amounts from'), embedded('federal Schedule K-1')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_3.field_75', type='money', mode='user_entry')
def schedule_k1_568_nondeductible_expenses_california_adjustments(context):
    result = fact(context, 'nondeductible_expenses_california_adjustments', type='money', label='Nondeductible expenses - (c) California adjustments')
    return value(result, evidence=[embedded('c Nondeductible expenses'), embedded('(c)'), embedded('California adjustments')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_3.field_76', type='money', mode='calculated', provides='nondeductible_expenses_total_using_california_law')
def schedule_k1_568_nondeductible_expenses_total_using_california_law(context):
    col_b = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_74', type='money')
    col_c = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_75', type='money')
    evidence = [embedded('c Nondeductible expenses'), embedded('(d)'), embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')]
    if col_b is None and col_c is None:
        return no_value(evidence=[embedded('c Nondeductible expenses'), embedded('(d)'), embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')])
    b = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_74', type='money', blank='zero')
    c = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_75', type='money', blank='zero')
    return value(b + c, evidence=[embedded('c Nondeductible expenses'), embedded('(d)'), embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_3.field_77', type='money', mode='user_entry')
def schedule_k1_568_nondeductible_expenses_california_source_amount(context):
    result = fact(context, 'nondeductible_expenses_california_source_amount', type='money', label='Nondeductible expenses - (e) California source amounts and credits')
    return value(result, evidence=[embedded('c Nondeductible expenses'), embedded('(e)'), embedded('California'), embedded('source amounts'), embedded('and credits')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_3.field_78', type='money', mode='user_entry')
def schedule_k1_568_distributions_of_money_federal_amount(context):
    result = fact(context, 'distributions_of_money_federal_amount', type='money', label='Distributions of money (cash and marketable securities) - (b) Amounts from federal Schedule K-1 (Form 1065)')
    return value(result, evidence=[embedded('19 a Distributions of money (cash and'), embedded('marketable securities) . . . . . . . . . . . . . .'), embedded('(b )'), embedded('Amounts from'), embedded('federal Schedule K-1'), embedded('(Form1065)')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_3.field_79', type='money', mode='user_entry')
def schedule_k1_568_distributions_of_money_california_adjustments(context):
    result = fact(context, 'distributions_of_money_california_adjustments', type='money', label='Distributions of money (cash and marketable securities) - (c) California adjustments')
    return value(result, evidence=[embedded('19 a Distributions of money (cash and'), embedded('marketable securities) . . . . . . . . . . . . . .'), embedded('(c)'), embedded('California adjustments')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_3.field_80', type='money', mode='calculated', provides='distributions_of_money_total_using_california_law')
def schedule_k1_568_distributions_of_money_total_using_california_law(context):
    col_b = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_78', type='money')
    col_c = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_79', type='money')
    evidence = [embedded('19 a Distributions of money (cash and'), embedded('marketable securities) . . . . . . . . . . . . . .'), embedded('(d)'), embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')]
    if col_b is None and col_c is None:
        return no_value(evidence=[embedded('19 a Distributions of money (cash and'), embedded('marketable securities) . . . . . . . . . . . . . .'), embedded('(d)'), embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')])
    b = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_78', type='money', blank='zero')
    c = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_79', type='money', blank='zero')
    return value(b + c, evidence=[embedded('19 a Distributions of money (cash and'), embedded('marketable securities) . . . . . . . . . . . . . .'), embedded('(d)'), embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_3.field_81', type='money', mode='user_entry')
def schedule_k1_568_distributions_of_property_other_than_money_federal_amount(context):
    result = fact(context, 'distributions_of_property_other_than_money_federal_amount', type='money', label='Distributions of property other than money - (b) Amounts from federal Schedule K-1 (Form 1065)')
    return value(result, evidence=[embedded('b Distributions of property other than money . .'), embedded('(b )'), embedded('Amounts from'), embedded('federal Schedule K-1'), embedded('(Form1065)')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_3.field_82', type='money', mode='user_entry')
def schedule_k1_568_distributions_of_property_other_than_money_california_adjustments(context):
    result = fact(context, 'distributions_of_property_other_than_money_california_adjustments', type='money', label='Distributions of property other than money - (c) California adjustments')
    return value(result, evidence=[embedded('b Distributions of property other than money . .'), embedded('(c)'), embedded('California adjustments')])

@field_rule(target='ca.source_documents.2025_568_k_1.page_3.field_83', type='money', mode='calculated', provides='distributions_of_property_other_than_money_total_using_california_law')
def schedule_k1_568_distributions_of_property_other_than_money_total_using_california_law(context):
    col_b = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_81', type='money')
    col_c = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_82', type='money')
    evidence = [embedded('b Distributions of property other than money . .'), embedded('(d)'), embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')]
    if col_b is None and col_c is None:
        return no_value(evidence=[embedded('b Distributions of property other than money . .'), embedded('(d)'), embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')])
    b = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_81', type='money', blank='zero')
    c = field(context, 'ca.source_documents.2025_568_k_1.page_3.field_82', type='money', blank='zero')
    return value(b + c, evidence=[embedded('b Distributions of property other than money . .'), embedded('(d)'), embedded('Total amounts using'), embedded('California law. Combine'), embedded('col. (b) and col. (c)')])

@field_rule(
    target="ca.source_documents.2025_568_k_1.page_3.field_84",
    type="money",
    mode="user_entry",
)
def schedule_k1_568_investment_income_federal_amount(context):
    line_src = embedded("20 a Investment income . . . . . . . . . . . . . . . . . . . .")
    col_src = embedded("(b )")
    hdr_1 = embedded("Amounts from")
    hdr_2 = embedded("federal Schedule K-1")
    hdr_3 = embedded("(Form1065)")
    result = fact(
        context,
        "investment_income_federal_amount",
        type="money",
        label="Investment income - (b) Amounts from federal Schedule K-1 (Form 1065)",
        description="Member's share of investment income from federal Schedule K-1 (Form 1065).",
    )
    if result is None:
        return no_value(evidence=[line_src, col_src, hdr_1, hdr_2, hdr_3])
    return value(result, evidence=[line_src, col_src, hdr_1, hdr_2, hdr_3])


@field_rule(
    target="ca.source_documents.2025_568_k_1.page_3.field_85",
    type="money",
    mode="user_entry",
)
def schedule_k1_568_investment_income_california_adjustments(context):
    line_src = embedded("20 a Investment income . . . . . . . . . . . . . . . . . . . .")
    col_src = embedded("(c)")
    hdr_src = embedded("California adjustments")
    result = fact(
        context,
        "investment_income_california_adjustments",
        type="money",
        label="Investment income - (c) California adjustments",
        description="California adjustments to the member's share of investment income.",
    )
    if result is None:
        return no_value(evidence=[line_src, col_src, hdr_src])
    return value(result, evidence=[line_src, col_src, hdr_src])


@field_rule(
    target="ca.source_documents.2025_568_k_1.page_3.field_86",
    type="money",
    mode="calculated",
    provides="investment_income_total_using_california_law",
)
def schedule_k1_568_investment_income_total_using_california_law(context):
    line_src = embedded("20 a Investment income . . . . . . . . . . . . . . . . . . . .")
    col_src = embedded("(d)")
    hdr_1 = embedded("Total amounts using")
    hdr_2 = embedded("California law. Combine")
    hdr_3 = embedded("col. (b) and col. (c)")
    col_b = field(context, "ca.source_documents.2025_568_k_1.page_3.field_84", type="money")
    col_c = field(context, "ca.source_documents.2025_568_k_1.page_3.field_85", type="money")
    if col_b is None and col_c is None:
        return no_value(evidence=[line_src, col_src, hdr_1, hdr_2, hdr_3])
    b = field(context, "ca.source_documents.2025_568_k_1.page_3.field_84", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_568_k_1.page_3.field_85", type="money", blank="zero")
    return value(b + c, evidence=[line_src, col_src, hdr_1, hdr_2, hdr_3])


@field_rule(
    target="ca.source_documents.2025_568_k_1.page_3.field_87",
    type="money",
    mode="user_entry",
)
def schedule_k1_568_investment_income_california_source_amount(context):
    line_src = embedded("20 a Investment income . . . . . . . . . . . . . . . . . . . .")
    col_src = embedded("(e)")
    hdr_1 = embedded("California")
    hdr_2 = embedded("source amounts")
    hdr_3 = embedded("and credits")
    result = fact(
        context,
        "investment_income_california_source_amount",
        type="money",
        label="Investment income - (e) California source amounts and credits",
        description="California source portion of the member's share of investment income.",
    )
    if result is None:
        return no_value(evidence=[line_src, col_src, hdr_1, hdr_2, hdr_3])
    return value(result, evidence=[line_src, col_src, hdr_1, hdr_2, hdr_3])


@field_rule(
    target="ca.source_documents.2025_568_k_1.page_3.field_88",
    type="money",
    mode="user_entry",
)
def schedule_k1_568_investment_expenses_federal_amount(context):
    line_src = embedded("b Investment expenses . . . . . . . . . . . . . . . . . .")
    col_src = embedded("(b )")
    hdr_1 = embedded("Amounts from")
    hdr_2 = embedded("federal Schedule K-1")
    hdr_3 = embedded("(Form1065)")
    result = fact(
        context,
        "investment_expenses_federal_amount",
        type="money",
        label="Investment expenses - (b) Amounts from federal Schedule K-1 (Form 1065)",
        description="Member's share of investment expenses from federal Schedule K-1 (Form 1065).",
    )
    if result is None:
        return no_value(evidence=[line_src, col_src, hdr_1, hdr_2, hdr_3])
    return value(result, evidence=[line_src, col_src, hdr_1, hdr_2, hdr_3])


@field_rule(
    target="ca.source_documents.2025_568_k_1.page_3.field_89",
    type="money",
    mode="user_entry",
)
def schedule_k1_568_investment_expenses_california_adjustments(context):
    line_src = embedded("b Investment expenses . . . . . . . . . . . . . . . . . .")
    col_src = embedded("(c)")
    hdr_src = embedded("California adjustments")
    result = fact(
        context,
        "investment_expenses_california_adjustments",
        type="money",
        label="Investment expenses - (c) California adjustments",
        description="California adjustments to the member's share of investment expenses.",
    )
    if result is None:
        return no_value(evidence=[line_src, col_src, hdr_src])
    return value(result, evidence=[line_src, col_src, hdr_src])


@field_rule(
    target="ca.source_documents.2025_568_k_1.page_3.field_90",
    type="money",
    mode="calculated",
    provides="investment_expenses_total_using_california_law",
)
def schedule_k1_568_investment_expenses_total_using_california_law(context):
    line_src = embedded("b Investment expenses . . . . . . . . . . . . . . . . . .")
    col_src = embedded("(d)")
    hdr_1 = embedded("Total amounts using")
    hdr_2 = embedded("California law. Combine")
    hdr_3 = embedded("col. (b) and col. (c)")
    col_b = field(context, "ca.source_documents.2025_568_k_1.page_3.field_88", type="money")
    col_c = field(context, "ca.source_documents.2025_568_k_1.page_3.field_89", type="money")
    if col_b is None and col_c is None:
        return no_value(evidence=[line_src, col_src, hdr_1, hdr_2, hdr_3])
    b = field(context, "ca.source_documents.2025_568_k_1.page_3.field_88", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_568_k_1.page_3.field_89", type="money", blank="zero")
    return value(b + c, evidence=[line_src, col_src, hdr_1, hdr_2, hdr_3])


@field_rule(
    target="ca.source_documents.2025_568_k_1.page_3.field_91",
    type="money",
    mode="user_entry",
)
def schedule_k1_568_investment_expenses_california_source_amount(context):
    line_src = embedded("b Investment expenses . . . . . . . . . . . . . . . . . .")
    col_src = embedded("(e)")
    hdr_1 = embedded("California")
    hdr_2 = embedded("source amounts")
    hdr_3 = embedded("and credits")
    result = fact(
        context,
        "investment_expenses_california_source_amount",
        type="money",
        label="Investment expenses - (e) California source amounts and credits",
        description="California source portion of the member's share of investment expenses.",
    )
    if result is None:
        return no_value(evidence=[line_src, col_src, hdr_1, hdr_2, hdr_3])
    return value(result, evidence=[line_src, col_src, hdr_1, hdr_2, hdr_3])


@field_rule(
    target="ca.source_documents.2025_568_k_1.page_3.field_92",
    type="text",
    mode="user_entry",
)
def schedule_k1_568_other_information_federal_amount(context):
    line_src = embedded("c Other information. See instructions . . . . . . .")
    col_src = embedded("(b )")
    hdr_1 = embedded("Amounts from")
    hdr_2 = embedded("federal Schedule K-1")
    hdr_3 = embedded("(Form1065)")
    instr_src = instruction(
        "ca.source_documents.2025_568_k_1_instructions.section_0023",
        "The LLC will provide supplemental information required to be reported to you on this line.",
    )
    result = fact(
        context,
        "other_information_federal_amount",
        type="text",
        label="Other information - (b) Amounts from federal Schedule K-1 (Form 1065)",
        description='Supplemental federal Schedule K-1 (Form 1065) other information, entered as an amount (such as credit recapture or aggregate gross receipts) or "See attached".',
    )
    if result is None:
        return no_value(evidence=[line_src, col_src, hdr_1, hdr_2, hdr_3, instr_src])
    return value(result, evidence=[line_src, col_src, hdr_1, hdr_2, hdr_3, instr_src])


@field_rule(
    target="ca.source_documents.2025_568_k_1.page_3.field_93",
    type="text",
    mode="user_entry",
)
def schedule_k1_568_other_information_total_using_california_law(context):
    line_src = embedded("c Other information. See instructions . . . . . . .")
    col_src = embedded("(d)")
    hdr_1 = embedded("Total amounts using")
    hdr_2 = embedded("California law. Combine")
    hdr_3 = embedded("col. (b) and col. (c)")
    instr_src = instruction(
        "ca.source_documents.2025_568_k_1_instructions.section_0023",
        "The LLC will provide supplemental information required to be reported to you on this line.",
    )
    result = fact(
        context,
        "other_information_total_using_california_law",
        type="text",
        label="Other information - (d) Total amounts using California law",
        description='Supplemental California other information (such as California credit recaptures or aggregate gross receipts), entered as an amount or "See attached".',
    )
    if result is None:
        return no_value(evidence=[line_src, col_src, hdr_1, hdr_2, hdr_3, instr_src])
    return value(result, evidence=[line_src, col_src, hdr_1, hdr_2, hdr_3, instr_src])

@field_rule(target="ca.source_documents.2025_568_k_1.page_3.field_94", type="boolean", mode="user_entry")
def schedule_k1_568_more_than_one_activity_for_at_risk_purposes(context):
    result = fact(
        context,
        "more_than_one_activity_for_at_risk_purposes",
        type="boolean",
        label="More than one activity for at-risk purposes. See instructions.",
    )
    return value(
        result,
        evidence=[
            embedded("21"),
            embedded("More than one activity for at-risk purposes. See instructions."),
        ],
    )

@field_rule(target="ca.source_documents.2025_568_k_1.page_3.field_95", type="boolean", mode="user_entry")
def schedule_k1_568_more_than_one_activity_for_passive_activity_purposes(context):
    result = fact(
        context,
        "more_than_one_activity_for_passive_activity_purposes",
        type="boolean",
        label="More than one activity for passive activity purposes. See instructions.",
    )
    return value(
        result,
        evidence=[
            embedded("22"),
            embedded("More than one activity for passive activity purposes. See instructions."),
        ],
    )

@field_rule(target="ca.source_documents.2025_568_k_1.page_4.field_1", type="text", mode="copied")
def schedule_k1_568_page_4_member_name(context):
    result = fact(
        context,
        "member_name",
        type="text",
        label="Member’s name",
    )
    return value(result, evidence=[embedded("Member’s name")])

@field_rule(target="ca.source_documents.2025_568_k_1.page_4.field_2", type="text", mode="copied")
def schedule_k1_568_page_4_member_tin(context):
    result = fact(
        context,
        "member_tin",
        type="text",
        label="Member’s identifying number",
    )
    return value(result, evidence=[embedded("Member’s identifying number")])

@field_rule(target="ca.source_documents.2025_568_k_1.page_4.field_3", type="money", mode="user_entry")
def schedule_k1_568_nonbusiness_income_intangibles_interest(context):
    result = fact(
        context,
        "nonbusiness_income_intangibles_interest",
        type="money",
        label="Table 1 — Member’s share of nonbusiness income from intangibles: Interest",
    )
    return value(
        result,
        evidence=[
            embedded("Table 1 — Member’s share of nonbusiness income from intangibles (source of income is dependent on residence or commercial domicile of"),
            embedded("the member):"),
            embedded("Interest . . . . . . . $"),
        ],
    )

@field_rule(target="ca.source_documents.2025_568_k_1.page_4.field_4", type="money", mode="user_entry")
def schedule_k1_568_nonbusiness_income_intangibles_sec_1231_gains_losses(context):
    result = fact(
        context,
        "nonbusiness_income_intangibles_sec_1231_gains_losses",
        type="money",
        label="Table 1 — Member’s share of nonbusiness income from intangibles: Sec. 1231 Gains/Losses",
    )
    return value(
        result,
        evidence=[
            embedded("Table 1 — Member’s share of nonbusiness income from intangibles (source of income is dependent on residence or commercial domicile of"),
            embedded("the member):"),
            embedded("Sec. 1231 Gains/Losses . . . . . $"),
        ],
    )

@field_rule(target="ca.source_documents.2025_568_k_1.page_4.field_5", type="money", mode="user_entry")
def schedule_k1_568_nonbusiness_income_intangibles_capital_gains_losses(context):
    result = fact(
        context,
        "nonbusiness_income_intangibles_capital_gains_losses",
        type="money",
        label="Table 1 — Member’s share of nonbusiness income from intangibles: Capital Gains/Losses",
    )
    return value(
        result,
        evidence=[
            embedded("Table 1 — Member’s share of nonbusiness income from intangibles (source of income is dependent on residence or commercial domicile of"),
            embedded("the member):"),
            embedded("Capital Gains/Losses. . .$"),
        ],
    )

@field_rule(target="ca.source_documents.2025_568_k_1.page_4.field_6", type="money", mode="user_entry")
def schedule_k1_568_nonbusiness_income_intangibles_dividends(context):
    result = fact(
        context,
        "nonbusiness_income_intangibles_dividends",
        type="money",
        label="Table 1 — Member’s share of nonbusiness income from intangibles: Dividends",
    )
    return value(
        result,
        evidence=[
            embedded("Table 1 — Member’s share of nonbusiness income from intangibles (source of income is dependent on residence or commercial domicile of"),
            embedded("the member):"),
            embedded("Dividends . . . . . $"),
        ],
    )

@field_rule(target="ca.source_documents.2025_568_k_1.page_4.field_7", type="money", mode="user_entry")
def schedule_k1_568_nonbusiness_income_intangibles_royalties(context):
    result = fact(
        context,
        "nonbusiness_income_intangibles_royalties",
        type="money",
        label="Table 1 — Member’s share of nonbusiness income from intangibles: Royalties",
    )
    return value(
        result,
        evidence=[
            embedded("Table 1 — Member’s share of nonbusiness income from intangibles (source of income is dependent on residence or commercial domicile of"),
            embedded("the member):"),
            embedded("Royalties . . . . . . . . . . . . . . . . . $"),
        ],
    )

@field_rule(target="ca.source_documents.2025_568_k_1.page_4.field_8", type="money", mode="user_entry")
def schedule_k1_568_nonbusiness_income_intangibles_other(context):
    result = fact(
        context,
        "nonbusiness_income_intangibles_other",
        type="money",
        label="Table 1 — Member’s share of nonbusiness income from intangibles: Other",
    )
    return value(
        result,
        evidence=[
            embedded("Table 1 — Member’s share of nonbusiness income from intangibles (source of income is dependent on residence or commercial domicile of"),
            embedded("the member):"),
            embedded("Other . . . . . . . . . . . . . .$"),
        ],
    )

@field_rule(target="ca.source_documents.2025_568_k_1.page_4.field_9", type="money", mode="user_entry")
def schedule_k1_568_member_share_llc_business_income(context):
    result = fact(
        context,
        "member_share_llc_business_income",
        type="money",
        label="Table 2 — Member’s share of distributive items - A. Member’s share of the LLC’s business income. See instructions.",
    )
    return value(
        result,
        evidence=[
            embedded("Table 2 — Member’s share of distributive items."),
            embedded("A. Member’s share of the LLC’s business income. See instructions. $"),
        ],
    )

@field_rule(target="ca.source_documents.2025_568_k_1.page_4.field_10", type="money", mode="user_entry")
def schedule_k1_568_nonbusiness_income_real_tangible_ca_capital_gains_losses(context):
    result = fact(
        context,
        "nonbusiness_income_real_tangible_ca_capital_gains_losses",
        type="money",
        label="Table 2 — Member’s share of distributive items - B. Member’s share of nonbusiness income from real and tangible personal property sourced or allocable to California: Capital Gains/Losses",
    )
    return value(
        result,
        evidence=[
            embedded("Table 2 — Member’s share of distributive items."),
            embedded("Member’s share of nonbusiness income from real and tangible personal property sourced or allocable to California."),
            embedded("Capital Gains/Losses .$"),
        ],
    )

@field_rule(target="ca.source_documents.2025_568_k_1.page_4.field_11", type="money", mode="user_entry")
def schedule_k1_568_nonbusiness_income_real_tangible_ca_rents_royalties(context):
    result = fact(
        context,
        "nonbusiness_income_real_tangible_ca_rents_royalties",
        type="money",
        label="Table 2 — Member’s share of distributive items - B. Member’s share of nonbusiness income from real and tangible personal property sourced or allocable to California: Rents/Royalties",
    )
    return value(
        result,
        evidence=[
            embedded("Table 2 — Member’s share of distributive items."),
            embedded("Member’s share of nonbusiness income from real and tangible personal property sourced or allocable to California."),
            embedded("Rents/Royalties $"),
        ],
    )

@field_rule(target="ca.source_documents.2025_568_k_1.page_4.field_12", type="money", mode="user_entry")
def schedule_k1_568_nonbusiness_income_real_tangible_ca_sec_1231_gains_losses(context):
    result = fact(
        context,
        "nonbusiness_income_real_tangible_ca_sec_1231_gains_losses",
        type="money",
        label="Table 2 — Member’s share of distributive items - B. Member’s share of nonbusiness income from real and tangible personal property sourced or allocable to California: Sec. 1231 Gains/Losses",
    )
    return value(
        result,
        evidence=[
            embedded("Table 2 — Member’s share of distributive items."),
            embedded("Member’s share of nonbusiness income from real and tangible personal property sourced or allocable to California."),
            embedded("Sec. 1231 Gains/Losses .$"),
        ],
    )

@field_rule(target="ca.source_documents.2025_568_k_1.page_4.field_13", type="money", mode="user_entry")
def schedule_k1_568_nonbusiness_income_real_tangible_ca_other(context):
    result = fact(
        context,
        "nonbusiness_income_real_tangible_ca_other",
        type="money",
        label="Table 2 — Member’s share of distributive items - B. Member’s share of nonbusiness income from real and tangible personal property sourced or allocable to California: Other",
    )
    return value(
        result,
        evidence=[
            embedded("Table 2 — Member’s share of distributive items."),
            embedded("Member’s share of nonbusiness income from real and tangible personal property sourced or allocable to California."),
            embedded("Other $"),
        ],
    )

@field_rule(target="ca.source_documents.2025_568_k_1.page_4.field_14", type="money", mode="user_entry")
def schedule_k1_568_distributive_share_property_beginning_within_outside_california(context):
    result = fact(
        context,
        "distributive_share_property_beginning_within_outside_california",
        type="money",
        label="Table 2 — Member’s share of distributive items - C. Member’s distributive share of the LLC’s property, payroll, and sales: Property: Beginning - Total within and outside California",
    )
    return value(
        result,
        evidence=[
            embedded("C."),
            embedded("Member’s distributive share of the LLC’s property, payroll, and sales:"),
            embedded("Property: Beginning . . . . . . . . . . . . . . . . . . . . $"),
            embedded("Total within and outside California"),
        ],
    )

@field_rule(target="ca.source_documents.2025_568_k_1.page_4.field_15", type="money", mode="user_entry")
def schedule_k1_568_distributive_share_property_beginning_within_california(context):
    result = fact(
        context,
        "distributive_share_property_beginning_within_california",
        type="money",
        label="Table 2 — Member’s share of distributive items - C. Member’s distributive share of the LLC’s property, payroll, and sales: Property: Beginning - Total within California",
    )
    return value(
        result,
        evidence=[
            embedded("C."),
            embedded("Member’s distributive share of the LLC’s property, payroll, and sales:"),
            embedded("Property: Beginning . . . . . . . . . . . . . . . . . . . . $"),
            embedded("Total within California"),
        ],
    )

@field_rule(target="ca.source_documents.2025_568_k_1.page_4.field_16", type="money", mode="user_entry")
def schedule_k1_568_distributive_share_property_ending_within_outside_california(context):
    result = fact(
        context,
        "distributive_share_property_ending_within_outside_california",
        type="money",
        label="Table 2 — Member’s share of distributive items - C. Member’s distributive share of the LLC’s property, payroll, and sales: Property: Ending - Total within and outside California",
    )
    return value(
        result,
        evidence=[
            embedded("C."),
            embedded("Member’s distributive share of the LLC’s property, payroll, and sales:"),
            embedded("Property: Ending . . . . . . . . . . . . . . . . . . . . . . . $"),
            embedded("Total within and outside California"),
        ],
    )

@field_rule(target="ca.source_documents.2025_568_k_1.page_4.field_17", type="money", mode="user_entry")
def schedule_k1_568_distributive_share_property_ending_within_california(context):
    result = fact(
        context,
        "distributive_share_property_ending_within_california",
        type="money",
        label="Table 2 — Member’s share of distributive items - C. Member’s distributive share of the LLC’s property, payroll, and sales: Property: Ending - Total within California",
    )
    return value(
        result,
        evidence=[
            embedded("C."),
            embedded("Member’s distributive share of the LLC’s property, payroll, and sales:"),
            embedded("Property: Ending . . . . . . . . . . . . . . . . . . . . . . . $"),
            embedded("Total within California"),
        ],
    )

@field_rule(target="ca.source_documents.2025_568_k_1.page_4.field_18", type="money", mode="user_entry")
def schedule_k1_568_distributive_share_property_annual_rent_expense_within_outside_california(context):
    result = fact(
        context,
        "distributive_share_property_annual_rent_expense_within_outside_california",
        type="money",
        label="Table 2 — Member’s share of distributive items - C. Member’s distributive share of the LLC’s property, payroll, and sales: Property: Annual rent expense - Total within and outside California",
    )
    return value(
        result,
        evidence=[
            embedded("C."),
            embedded("Member’s distributive share of the LLC’s property, payroll, and sales:"),
            embedded("Property: Annual rent expense . . . . . . . . . . . . $"),
            embedded("Total within and outside California"),
        ],
    )

@field_rule(target="ca.source_documents.2025_568_k_1.page_4.field_19", type="money", mode="user_entry")
def schedule_k1_568_distributive_share_property_annual_rent_expense_within_california(context):
    result = fact(
        context,
        "distributive_share_property_annual_rent_expense_within_california",
        type="money",
        label="Table 2 — Member’s share of distributive items - C. Member’s distributive share of the LLC’s property, payroll, and sales: Property: Annual rent expense - Total within California",
    )
    return value(
        result,
        evidence=[
            embedded("C."),
            embedded("Member’s distributive share of the LLC’s property, payroll, and sales:"),
            embedded("Property: Annual rent expense . . . . . . . . . . . . $"),
            embedded("Total within California"),
        ],
    )

@field_rule(target="ca.source_documents.2025_568_k_1.page_4.field_20", type="money", mode="user_entry")
def schedule_k1_568_distributive_share_payroll_within_outside_california(context):
    result = fact(
        context,
        "distributive_share_payroll_within_outside_california",
        type="money",
        label="Table 2 — Member’s share of distributive items - C. Member’s distributive share of the LLC’s property, payroll, and sales: Payroll - Total within and outside California",
    )
    return value(
        result,
        evidence=[
            embedded("C."),
            embedded("Member’s distributive share of the LLC’s property, payroll, and sales:"),
            embedded("Payroll . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . $"),
            embedded("Total within and outside California"),
        ],
    )

@field_rule(target="ca.source_documents.2025_568_k_1.page_4.field_21", type="money", mode="user_entry")
def schedule_k1_568_distributive_share_payroll_within_california(context):
    result = fact(
        context,
        "distributive_share_payroll_within_california",
        type="money",
        label="Table 2 — Member’s share of distributive items - C. Member’s distributive share of the LLC’s property, payroll, and sales: Payroll - Total within California",
    )
    return value(
        result,
        evidence=[
            embedded("C."),
            embedded("Member’s distributive share of the LLC’s property, payroll, and sales:"),
            embedded("Payroll . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . $"),
            embedded("Total within California"),
        ],
    )

@field_rule(target="ca.source_documents.2025_568_k_1.page_4.field_22", type="money", mode="user_entry")
def schedule_k1_568_distributive_share_sales_within_outside_california(context):
    result = fact(
        context,
        "distributive_share_sales_within_outside_california",
        type="money",
        label="Table 2 — Member’s share of distributive items - C. Member’s distributive share of the LLC’s property, payroll, and sales: Sales - Total within and outside California",
    )
    return value(
        result,
        evidence=[
            embedded("C."),
            embedded("Member’s distributive share of the LLC’s property, payroll, and sales:"),
            embedded("Sales . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . $"),
            embedded("Total within and outside California"),
        ],
    )

@field_rule(target="ca.source_documents.2025_568_k_1.page_4.field_23", type="money", mode="user_entry")
def schedule_k1_568_distributive_share_sales_within_california(context):
    result = fact(
        context,
        "distributive_share_sales_within_california",
        type="money",
        label="Table 2 — Member’s share of distributive items - C. Member’s distributive share of the LLC’s property, payroll, and sales: Sales - Total within California",
    )
    return value(
        result,
        evidence=[
            embedded("C."),
            embedded("Member’s distributive share of the LLC’s property, payroll, and sales:"),
            embedded("Sales . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . $"),
            embedded("Total within California"),
        ],
    )
