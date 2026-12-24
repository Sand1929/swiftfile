@field_rule(target="va.source_documents.2025_form_760_pff.page_1.field_1", type="text", mode="user_entry")
def taxpayer_ssn(context):
    ssn = fact(context, "taxpayer_ssn", type="text", label="Your Social Security Number")
    return value(ssn, evidence=[embedded("Your Social Security Number")])

@field_rule(target="va.source_documents.2025_form_760_pff.page_1.field_2", type="text", mode="user_entry")
def spouse_ssn(context):
    ssn = fact(context, "spouse_ssn", type="text", label="Spouse’s Social Security Number")
    return value(ssn, evidence=[embedded("Spouse's Social Security Number")])

@field_rule(target="va.source_documents.2025_form_760_pff.page_1.field_3", type="text", mode="user_entry")
def taxpayer_name(context):
    name = fact(context, "taxpayer_name", type="text", label="Name(s)")
    return value(name, evidence=[embedded("Name(s)")])

@field_rule(target="va.source_documents.2025_form_760_pff.page_1.field_4", type="text", mode="user_entry")
def taxpayer_address_street(context):
    street = fact(context, "taxpayer.address.street", type="text", label="Address")
    return value(street, evidence=[embedded("Address")])

@field_rule(target="va.source_documents.2025_form_760_pff.page_1.field_5", type="text", mode="user_entry")
def taxpayer_address_city(context):
    city_name = fact(context, "taxpayer.address.city", type="text", label="City")
    return value(city_name, evidence=[embedded("City")])

@field_rule(target="va.source_documents.2025_form_760_pff.page_1.field_6", type="text", mode="user_entry")
def taxpayer_address_state(context):
    state_code = fact(context, "taxpayer.address.state", type="text", label="State")
    return value(state_code, evidence=[embedded("State")])

@field_rule(target="va.source_documents.2025_form_760_pff.page_1.field_7", type="text", mode="user_entry")
def taxpayer_address_zip(context):
    zip_code = fact(context, "taxpayer.address.zip", type="text", label="ZIP Code")
    return value(zip_code, evidence=[embedded("ZIP")])

@field_rule(target="va.source_documents.2025_form_760_pff.page_1.field_8", type="text", mode="user_entry")
def taxpayer_daytime_phone(context):
    phone = fact(context, "taxpayer.daytime_phone", type="text", label="Daytime Phone Number")
    return value(phone, evidence=[embedded("Daytime Phone Number")])

@field_rule(target="va.source_documents.2025_form_760_pff.page_1.field_9", type="money", mode="user_entry")
def tax_payment_amount(context):
    amount = fact(context, "tax_payment.amount", type="money", label="Amount of Payment")
    return value(amount, evidence=[embedded("Amount of Payment")])
