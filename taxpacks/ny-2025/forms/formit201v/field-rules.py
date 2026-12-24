@field_rule(target="ny.source_documents.it201v_2025_fill_in.page_1.field_1", type="text", mode="user_entry")
def tax_year_entry(context):
    year = fact(context, "tax_year", type="text", label="Tax year (yyyy)")
    return value(year, evidence=[embedded("Tax year (yyyy)")])

@field_rule(target="ny.source_documents.it201v_2025_fill_in.page_1.field_2", type="text", mode="user_entry")
def taxpayer_first_name_and_middle_initial_entry(context):
    name = fact(context, "taxpayer_first_name", type="text", label="Your first name and middle initial")
    return value(name, evidence=[embedded("Your first name and middle initial")])

@field_rule(target="ny.source_documents.it201v_2025_fill_in.page_1.field_3", type="text", mode="user_entry")
def taxpayer_last_name_entry(context):
    name = fact(context, "taxpayer_last_name", type="text", label="Your last name (for a joint return, enter spouse’s name on line below)")
    return value(name, evidence=[embedded("Your last name (for a joint return, enter spouse’s name on line below)")])

@field_rule(target="ny.source_documents.it201v_2025_fill_in.page_1.field_4", type="text", mode="user_entry")
def taxpayer_full_ssn_entry(context):
    ssn = fact(context, "taxpayer_ssn", type="text", label="Your full SSN")
    return value(ssn, evidence=[embedded("Your full SSN")])

@field_rule(target="ny.source_documents.it201v_2025_fill_in.page_1.field_5", type="text", mode="user_entry")
def spouse_first_name_and_middle_initial_entry(context):
    name = fact(context, "spouse_first_name_and_middle_initial", type="text", label="Spouse’s first name and middle initial")
    return value(name, evidence=[embedded("Spouse’s first name and middle initial")])

@field_rule(target="ny.source_documents.it201v_2025_fill_in.page_1.field_6", type="text", mode="user_entry")
def spouse_last_name_entry(context):
    name = fact(context, "spouse_last_name", type="text", label="Spouse’s last name")
    return value(name, evidence=[embedded("Spouse’s last name")])

@field_rule(target="ny.source_documents.it201v_2025_fill_in.page_1.field_7", type="text", mode="user_entry")
def spouse_ssn_entry(context):
    ssn = fact(context, "spouse_ssn", type="text", label="Spouse’s full SSN (only if filing a joint return)")
    return value(ssn, evidence=[embedded("Spouse’s full SSN (only if filing a joint return)")])

@field_rule(target="ny.source_documents.it201v_2025_fill_in.page_1.field_8", type="text", mode="user_entry")
def mailing_address_street_entry(context):
    address = fact(context, "mailing_address_street", type="text", label="Mailing address")
    return value(address, evidence=[embedded("Mailing address")])

@field_rule(target="ny.source_documents.it201v_2025_fill_in.page_1.field_9", type="text", mode="user_entry")
def mailing_address_apartment_number_entry(context):
    apt = fact(context, "mailing_address_apartment_number", type="text", label="Apartment number")
    return value(apt, evidence=[embedded("Apartment number")])

@field_rule(target="ny.source_documents.it201v_2025_fill_in.page_1.field_10", type="text", mode="user_entry")
def mailing_address_country_entry(context):
    country = fact(context, "mailing_address_country", type="text", label="Country")
    return value(country, evidence=[embedded("Country")])

@field_rule(target="ny.source_documents.it201v_2025_fill_in.page_1.field_11", type="text", mode="user_entry")
def mailing_address_city_entry(context):
    city = fact(context, "mailing_address_city", type="text", label="City, village or post office")
    return value(city, evidence=[embedded("City, village or post office")])

@field_rule(target="ny.source_documents.it201v_2025_fill_in.page_1.field_12", type="text", mode="user_entry")
def mailing_address_state_entry(context):
    state = fact(context, "mailing_address_state", type="text", label="State")
    return value(state, evidence=[embedded("State")])

@field_rule(target="ny.source_documents.it201v_2025_fill_in.page_1.field_13", type="text", mode="user_entry")
def mailing_address_zip_entry(context):
    zip_code = fact(context, "mailing_address_zip", type="text", label="ZIP code")
    return value(zip_code, evidence=[embedded("ZIP code")])

@field_rule(target="ny.source_documents.it201v_2025_fill_in.page_1.field_14", type="text", mode="user_entry")
def taxpayer_email_entry(context):
    email = fact(context, "taxpayer_email", type="text", label="Email:")
    return value(email, evidence=[embedded("Email:")])

@field_rule(target="ny.source_documents.it201v_2025_fill_in.page_1.field_15", type="money", mode="user_entry")
def payment_amount_entry(context):
    amount = fact(context, "payment_amount", type="money", label="Payment amount")
    return value(amount, evidence=[embedded("Payment amount")])
