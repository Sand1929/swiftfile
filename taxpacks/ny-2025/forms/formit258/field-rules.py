@field_rule(target="ny.source_documents.it258_2025_fill_in.page_1.field_1", type="text", mode="user_entry")
def taxpayer_name_it258(context):
    val = fact(context, "taxpayer_name", type="text", label="Name(s) as shown on return")
    return value(val, evidence=[embedded("Name(s) as shown on return")])

@field_rule(target="ny.source_documents.it258_2025_fill_in.page_1.field_2", type="text", mode="user_entry")
def taxpayer_ssn_it258(context):
    val = fact(context, "taxpayer_ssn", type="text", label="Your Social Security number")
    return value(val, evidence=[embedded("Your Social Security number")])

@field_rule(target="ny.source_documents.it258_2025_fill_in.page_1.field_3", type="text", mode="user_entry")
def nursing_home_facility_name_it258(context):
    val = fact(context, "nursing_home_facility_name", type="text", label="New York State residential health care facility")
    return value(val, evidence=[embedded("New York State residential health care facility")])

@field_rule(target="ny.source_documents.it258_2025_fill_in.page_1.field_4", type="text", mode="user_entry")
def nursing_home_address_street_it258(context):
    val = fact(context, "nursing_home_address_street", type="text", label="Address (number and street)")
    return value(val, evidence=[embedded("Address (number and street)")])

@field_rule(target="ny.source_documents.it258_2025_fill_in.page_1.field_5", type="text", mode="user_entry")
def nursing_home_address_city_it258(context):
    val = fact(context, "nursing_home_address_city", type="text", label="City")
    return value(val, evidence=[embedded("City")])

@field_rule(target="ny.source_documents.it258_2025_fill_in.page_1.field_6", type="text", mode="user_entry")
def nursing_home_address_zip_it258(context):
    val = fact(context, "nursing_home_address_zip", type="text", label="ZIP code")
    return value(val, evidence=[embedded("ZIP code")])

@field_rule(target="ny.source_documents.it258_2025_fill_in.page_1.field_7", type="text", mode="user_entry")
def nursing_home_resident_name_it258(context):
    val = fact(context, "nursing_home_resident_name", type="text", label="Resident’s name (if different from the taxpayer claiming the credit)")
    return value(val, evidence=[embedded("Resident’s name (if different from the taxpayer claiming the credit)")])

@field_rule(target="ny.source_documents.it258_2025_fill_in.page_1.field_8", type="text", mode="user_entry")
def nursing_home_resident_ssn_it258(context):
    val = fact(context, "nursing_home_resident_ssn", type="text", label="Resident’s Social Security number")
    return value(val, evidence=[embedded("Resident’s Social Security number")])

@field_rule(target="ny.source_documents.it258_2025_fill_in.page_1.field_9", type="money", mode="user_entry")
def nursing_home_assessment_credit_it258(context):
    val = fact(
        context,
        "nursing_home_assessment_credit",
        type="money",
        label="Enter the 6% base-rate portion of the assessment imposed on a New York residential health care facility and paid directly by you during this tax year. (Do not enter the amount of the total care expenses you paid during the year; see instructions.)",
    )
    return value(
        val,
        evidence=[
            embedded("1 Enter the 6% base-rate portion of the assessment imposed on a New York residential health care")
        ],
    )
