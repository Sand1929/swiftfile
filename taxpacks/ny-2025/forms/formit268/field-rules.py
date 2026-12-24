@field_rule(target="ny.source_documents.it268_2025_fill_in.page_1.field_1", type="text", mode="user_entry")
def your_name_as_shown_on_return(context):
    val = fact(context, "taxpayer_name", type="text", label="Your name as shown on return")
    if val is None:
        return no_value(evidence=[embedded("Your name as shown on return")])
    return value(val, evidence=[embedded("Your name as shown on return")])

@field_rule(target="ny.source_documents.it268_2025_fill_in.page_1.field_2", type="text", mode="user_entry")
def your_social_security_number(context):
    val = fact(context, "taxpayer_ssn", type="text", label="Your Social Security number (SSN)")
    if val is None:
        return no_value(evidence=[embedded("Your Social Security number (SSN)")])
    return value(val, evidence=[embedded("Your Social Security number (SSN)")])

@field_rule(target="ny.source_documents.it268_2025_fill_in.page_1.field_3", type="text", mode="user_entry")
def spouse_name(context):
    val = fact(context, "spouse_name", type="text", label="Spouse’s name as shown on income tax return, if applicable")
    if val is None:
        return no_value(evidence=[embedded("Spouse’s name")])
    return value(val, evidence=[embedded("Spouse’s name")])

@field_rule(target="ny.source_documents.it268_2025_fill_in.page_1.field_4", type="text", mode="user_entry")
def spouse_ssn(context):
    val = fact(context, "spouse_ssn", type="text", label="Spouse’s Social Security number")
    if val is None:
        return no_value(evidence=[embedded("Spouse’s SSN")])
    return value(val, evidence=[embedded("Spouse’s SSN")])

@field_rule(target="ny.source_documents.it268_2025_fill_in.page_1.field_5", type="text", mode="user_entry")
def primary_residence_street_address(context):
    val = fact(context, "primary_residence_street_address", type="text", label="Address of the primary residence in the Central Business District (number and street)")
    if val is None:
        return no_value(evidence=[embedded("Address of the primary residence in the Central Business District (number and street)")])
    return value(val, evidence=[embedded("Address of the primary residence in the Central Business District (number and street)")])

@field_rule(target="ny.source_documents.it268_2025_fill_in.page_1.field_6", type="text", mode="user_entry")
def primary_residence_apartment_number(context):
    val = fact(context, "primary_residence_apartment_number", type="text", label="Apartment number")
    if val is None:
        return no_value(evidence=[embedded("Apartment number")])
    return value(val, evidence=[embedded("Apartment number")])

@field_rule(target="ny.source_documents.it268_2025_fill_in.page_1.field_7", type="text", mode="user_entry")
def primary_residence_city(context):
    val = fact(context, "primary_residence_city", type="text", label="City")
    if val is None:
        return no_value(evidence=[embedded("City")])
    return value(val, evidence=[embedded("City")])

@field_rule(target="ny.source_documents.it268_2025_fill_in.page_1.field_8", type="text", mode="user_entry")
def primary_residence_zip_code(context):
    val = fact(context, "primary_residence_zip_code", type="text", label="ZIP code")
    if val is None:
        return no_value(evidence=[embedded("ZIP code")])
    return value(val, evidence=[embedded("ZIP code")])

@field_rule(target="ny.source_documents.it268_2025_fill_in.page_1.field_9", type="choice", mode="choice")
def primary_residence_entire_year_yes(context):
    selected = choice(
        context,
        "primary_residence_entire_year",
        label="Was the above address your primary residence for the entire year?",
        options={
            "yes": "Yes",
            "no": "No",
        },
    )
    if selected == "yes":
        return value("yes", evidence=[embedded("1 Was the above address your primary residence for the entire year?")])
    return no_value(evidence=[embedded("1 Was the above address your primary residence for the entire year?")])

@field_rule(target="ny.source_documents.it268_2025_fill_in.page_1.field_10", type="choice", mode="choice")
def primary_residence_entire_year_no(context):
    selected = choice(
        context,
        "primary_residence_entire_year",
        label="Was the above address your primary residence for the entire year?",
        options={
            "yes": "Yes",
            "no": "No",
        },
    )
    if selected == "no":
        return value("no", evidence=[embedded("1 Was the above address your primary residence for the entire year?")])
    return no_value(evidence=[embedded("1 Was the above address your primary residence for the entire year?")])

@field_rule(target="ny.source_documents.it268_2025_fill_in.page_1.field_11", type="date", mode="user_entry")
def primary_residence_start_date(context):
    val = fact(
        context,
        "primary_residence_start_date",
        type="date",
        label="2 If No, enter the dates that you resided at the above address. From",
    )
    if val is None:
        return no_value(evidence=[embedded("2 If No, enter the dates that you resided at the above address. ......................................... From")])
    return value(val, evidence=[embedded("2 If No, enter the dates that you resided at the above address. ......................................... From")])

@field_rule(target="ny.source_documents.it268_2025_fill_in.page_1.field_12", type="date", mode="user_entry")
def primary_residence_end_date(context):
    val = fact(
        context,
        "primary_residence_end_date",
        type="date",
        label="2 If No, enter the dates that you resided at the above address. To",
    )
    if val is None:
        return no_value(evidence=[embedded("To")])
    return value(val, evidence=[embedded("To")])

@field_rule(target="ny.source_documents.it268_2025_fill_in.page_1.field_13", type="choice", mode="choice")
def ny_agi_less_than_60000_yes(context):
    selected = choice(
        context,
        "ny_agi_less_than_60000",
        label="Was your New York adjusted gross income less than $60,000? (amount from Form IT-201, line 33 or Form IT-203, line 32)",
        options={
            "yes": "Yes",
            "no": "No",
        },
    )
    if selected == "yes":
        return value("yes", evidence=[embedded("3 Was your New York adjusted gross income less than $60,000? (amount from Form IT-201, line 33")])
    return no_value(evidence=[embedded("3 Was your New York adjusted gross income less than $60,000? (amount from Form IT-201, line 33")])

@field_rule(target="ny.source_documents.it268_2025_fill_in.page_1.field_14", type="choice", mode="choice")
def ny_agi_less_than_60000_no(context):
    selected = choice(
        context,
        "ny_agi_less_than_60000",
        label="Was your New York adjusted gross income less than $60,000? (amount from Form IT-201, line 33 or Form IT-203, line 32)",
        options={
            "yes": "Yes",
            "no": "No",
        },
    )
    if selected == "no":
        return value("no", evidence=[embedded("No")])
    return no_value(evidence=[embedded("No")])

@field_rule(target="ny.source_documents.it268_2025_fill_in.page_1.field_15", type="money", mode="calculated", provides="central_business_district_toll_credit")
def central_business_district_toll_credit(context):
    line_3_yes = field(context, "ny.source_documents.it268_2025_fill_in.page_1.field_13", type="choice")
    if line_3_yes != "yes":
        return no_value(evidence=[embedded("If No, stop; you do not qualify for this credit.")])
    tolls = record(
        context,
        "central_business_district_tolls_paid",
        type="money",
        label="Central Business District tolls paid",
        description="Total amount of Central Business District tolls you paid during the year while your primary residence was in the Central Business District",
    )
    source = instruction(
        "ny.source_documents.it268_2025_fill_in.section_0004",
        "Enter the total amount of Central Business District tolls you paid\nduring the year while your primary residence was in the Central\nBusiness District.",
    )
    if tolls is None:
        return no_value(evidence=[source])
    return value(tolls, evidence=[source])
