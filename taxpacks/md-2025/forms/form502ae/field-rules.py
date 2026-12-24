@field_rule(target="md.source_documents.2025_form_502ae.page_1.field_1", type="text", mode="user_entry")
def form_502ae_taxpayer_first_name(context):
    first_name = fact(context, "taxpayer_first_name", type="text", label="First name")
    if first_name is None:
        return no_value(evidence=[embedded("First name")])
    return value(first_name, evidence=[embedded("First name")])

@field_rule(target="md.source_documents.2025_form_502ae.page_1.field_2", type="text", mode="user_entry")
def form_502ae_taxpayer_middle_initial(context):
    middle_initial = fact(context, "taxpayer_middle_initial", type="text", label="Middle initial")
    if middle_initial is None:
        return no_value(evidence=[embedded("MI")])
    return value(middle_initial, evidence=[embedded("MI")])

@field_rule(target="md.source_documents.2025_form_502ae.page_1.field_3", type="text", mode="user_entry")
def form_502ae_taxpayer_last_name(context):
    last_name = fact(context, "taxpayer_last_name", type="text", label="Last name")
    if last_name is None:
        return no_value(evidence=[embedded("Last name")])
    return value(last_name, evidence=[embedded("Last name")])

@field_rule(target="md.source_documents.2025_form_502ae.page_1.field_4", type="text", mode="user_entry")
def form_502ae_taxpayer_ssn(context):
    ssn = fact(context, "taxpayer_ssn", type="text", label="Social Security Number")
    if ssn is None:
        return no_value(evidence=[embedded("Social Security Number")])
    return value(ssn, evidence=[embedded("Social Security Number")])

@field_rule(target="md.source_documents.2025_form_502ae.page_1.field_5", type="text", mode="user_entry")
def form_502ae_spouse_first_name(context):
    first_name = fact(context, "spouse_first_name", type="text", label="Spouse's first name")
    if first_name is None:
        return no_value(evidence=[embedded("Spouse’s first name")])
    return value(first_name, evidence=[embedded("Spouse’s first name")])

@field_rule(target="md.source_documents.2025_form_502ae.page_1.field_6", type="text", mode="user_entry")
def form_502ae_spouse_middle_initial(context):
    middle_initial = fact(context, "spouse_middle_initial", type="text", label="Spouse's middle initial")
    if middle_initial is None:
        return no_value(evidence=[embedded("MI")])
    return value(middle_initial, evidence=[embedded("MI")])

@field_rule(target="md.source_documents.2025_form_502ae.page_1.field_7", type="text", mode="user_entry")
def form_502ae_spouse_last_name(context):
    last_name = fact(context, "spouse_last_name", type="text", label="Spouse's last name")
    if last_name is None:
        return no_value(evidence=[embedded("Last name")])
    return value(last_name, evidence=[embedded("Last name")])

@field_rule(target="md.source_documents.2025_form_502ae.page_1.field_8", type="text", mode="user_entry")
def form_502ae_spouse_ssn(context):
    ssn = fact(context, "spouse_ssn", type="text", label="Spouse's Social Security Number")
    if ssn is None:
        return no_value(evidence=[embedded("Social Security Number")])
    return value(ssn, evidence=[embedded("Social Security Number")])

@field_rule(target="md.source_documents.2025_form_502ae.page_1.field_9", type="text", mode="user_entry")
def form_502ae_street_address(context):
    street_address = fact(context, "mailing_address_line_1", type="text", label="Street address")
    if street_address is None:
        return no_value(evidence=[embedded("Street address")])
    return value(street_address, evidence=[embedded("Street address")])

@field_rule(target="md.source_documents.2025_form_502ae.page_1.field_10", type="text", mode="user_entry")
def form_502ae_city_or_town(context):
    city = fact(context, "mailing_address_city", type="text", label="City or Town")
    if city is None:
        return no_value(evidence=[embedded("City or Town")])
    return value(city, evidence=[embedded("City or Town")])

@field_rule(target="md.source_documents.2025_form_502ae.page_1.field_11", type="text", mode="user_entry")
def form_502ae_state(context):
    st = fact(context, "mailing_address_state", type="text", label="State")
    if st is None:
        return no_value(evidence=[embedded("State")])
    return value(st, evidence=[embedded("State")])

@field_rule(target="md.source_documents.2025_form_502ae.page_1.field_12", type="text", mode="user_entry")
def form_502ae_zip(context):
    zip_code = fact(context, "mailing_address_zip", type="text", label="ZIP code + 4")
    if zip_code is None:
        return no_value(evidence=[embedded("ZIP code + 4")])
    return value(zip_code, evidence=[embedded("ZIP code + 4")])

@field_rule(target="md.source_documents.2025_form_502ae.page_1.field_13", type="text", mode="user_entry")
def form_502ae_artist_name(context):
    artist_name = fact(context, "form_502ae.artist_name", type="text", label="1. Name of qualifying residing artist")
    if artist_name is None:
        return no_value(evidence=[embedded("1. Name of qualifying residing artist")])
    return value(artist_name, evidence=[embedded("1. Name of qualifying residing artist")])

@field_rule(target="md.source_documents.2025_form_502ae.page_1.field_14", type="text", mode="user_entry")
def form_502ae_district_name(context):
    district_name = fact(context, "form_502ae.district_name", type="text", label="2. Name of arts and entertainment district(s)")
    if district_name is None:
        return no_value(evidence=[embedded("2. Name of arts and entertainment district(s)")])
    return value(district_name, evidence=[embedded("2. Name of arts and entertainment district(s)")])

@field_rule(target="md.source_documents.2025_form_502ae.page_1.field_15", type="text", mode="user_entry")
def form_502ae_residence_address(context):
    residence_address = fact(
        context,
        "form_502ae.residence_address",
        type="text",
        label="3. Address of residential real property owned or rented in Maryland",
    )
    if residence_address is None:
        return no_value(evidence=[embedded("3. Address of residential real property owned or rented in Maryland")])
    return value(residence_address, evidence=[embedded("3. Address of residential real property owned or rented in Maryland")])

@field_rule(target="md.source_documents.2025_form_502ae.page_1.field_16", type="text", mode="user_entry")
def form_502ae_business_name_and_address(context):
    val = fact(
        context,
        "form_502ae.business_name_and_address",
        type="text",
        label="4. Trade name and business address in arts and entertainment district(s)",
    )
    if val is None:
        return no_value(evidence=[embedded("4. Trade name and business address in arts and entertainment district(s)")])
    return value(val, evidence=[embedded("4. Trade name and business address in arts and entertainment district(s)")])

@field_rule(target="md.source_documents.2025_form_502ae.page_1.field_17", type="text", mode="user_entry")
def form_502ae_business_nature(context):
    val = fact(
        context,
        "form_502ae.business_nature",
        type="text",
        label="5. Nature of business conducted in arts and entertainment district(s)",
    )
    if val is None:
        return no_value(evidence=[embedded("5. Nature of business conducted in arts and entertainment district(s)")])
    return value(val, evidence=[embedded("5. Nature of business conducted in arts and entertainment district(s)")])

@field_rule(target="md.source_documents.2025_form_502ae.page_1.field_18", type="text", mode="user_entry")
def form_502ae_income_source(context):
    val = fact(
        context,
        "form_502ae.income_source",
        type="text",
        label="6. Source of income derived within arts and entertainment district(s) for which subtraction is being claimed",
    )
    if val is None:
        return no_value(evidence=[embedded("6. Source of income derived within arts and entertainment district(s) for which subtraction is being claimed")])
    return value(val, evidence=[embedded("6. Source of income derived within arts and entertainment district(s) for which subtraction is being claimed")])

@field_rule(target="md.source_documents.2025_form_502ae.page_1.field_19", type="money", mode="user_entry")
def form_502ae_subtraction_amount(context):
    val = fact(
        context,
        "form_502ae.subtraction_amount",
        type="money",
        label="7. Amount of subtraction claimed for income derived within arts and entertainment district(s) (Include this amount on line dd of Form 502SU or line dd of Form 505SU.)",
    )
    if val is None:
        return no_value(evidence=[embedded("7. Amount of subtraction claimed for income derived within arts and entertainment district(s)")])
    return value(val, evidence=[embedded("7. Amount of subtraction claimed for income derived within arts and entertainment district(s)")])
