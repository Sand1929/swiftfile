@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_1", type="date", mode="user_entry")
def page_1_tax_year_begin_date(context):
    val = fact(context, "tax_year_begin_date", type="date", label="fiscal year beginning")
    if val is None:
        return no_value(evidence=[embedded("fiscal year beginning")])
    return value(val, evidence=[embedded("fiscal year beginning")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_2", type="date", mode="user_entry")
def page_1_tax_year_end_date(context):
    val = fact(context, "tax_year_end_date", type="date", label="and ending")
    if val is None:
        return no_value(evidence=[embedded("and ending")])
    return value(val, evidence=[embedded("and ending")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_3", type="text", mode="user_entry")
def page_1_taxpayer_first_name_and_middle_initial(context):
    val = fact(context, "taxpayer_first_name", type="text", label="Your first name and middle initial")
    if val is None:
        return no_value(evidence=[embedded("Your first name and middle initial")])
    return value(val, evidence=[embedded("Your first name and middle initial")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_4", type="text", mode="user_entry")
def page_1_taxpayer_last_name(context):
    val = fact(context, "taxpayer_last_name", type="text", label="Your last name (for a joint return, enter spouse’s name on line below)")
    if val is None:
        return no_value(evidence=[embedded("Your last name (for a joint return, enter spouse’s name on line below)")])
    return value(val, evidence=[embedded("Your last name (for a joint return, enter spouse’s name on line below)")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_5", type="date", mode="user_entry")
def page_1_taxpayer_dob(context):
    val = fact(context, "taxpayer_date_of_birth", type="date", label="Your date of birth (mmddyyyy)")
    if val is None:
        return no_value(evidence=[embedded("Your date of birth (mmddyyyy)")])
    return value(val, evidence=[embedded("Your date of birth (mmddyyyy)")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_6", type="text", mode="user_entry")
def page_1_taxpayer_ssn(context):
    val = fact(context, "taxpayer_ssn", type="text", label="Your Social Security number")
    if val is None:
        return no_value(evidence=[embedded("Your Social Security number")])
    return value(val, evidence=[embedded("Your Social Security number")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_7", type="text", mode="user_entry")
def page_1_spouse_first_name_and_middle_initial(context):
    val = fact(context, "spouse_first_name_and_middle_initial", type="text", label="Spouse’s first name and middle initial")
    if val is None:
        return no_value(evidence=[embedded("Spouse’s first name and middle initial")])
    return value(val, evidence=[embedded("Spouse’s first name and middle initial")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_8", type="text", mode="user_entry")
def page_1_spouse_last_name(context):
    val = fact(context, "spouse_last_name", type="text", label="Spouse’s last name")
    if val is None:
        return no_value(evidence=[embedded("Spouse’s last name")])
    return value(val, evidence=[embedded("Spouse’s last name")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_9", type="date", mode="user_entry")
def page_1_spouse_dob(context):
    val = fact(context, "spouse_date_of_birth", type="date", label="Spouse’s date of birth (mmddyyyy)")
    if val is None:
        return no_value(evidence=[embedded("Spouse’s date of birth (mmddyyyy)")])
    return value(val, evidence=[embedded("Spouse’s date of birth (mmddyyyy)")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_10", type="text", mode="user_entry")
def page_1_spouse_ssn(context):
    val = fact(context, "spouse_ssn", type="text", label="Spouse’s Social Security number")
    if val is None:
        return no_value(evidence=[embedded("Spouse’s Social Security number")])
    return value(val, evidence=[embedded("Spouse’s Social Security number")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_11", type="text", mode="user_entry")
def page_1_taxpayer_mailing_address_street(context):
    val = fact(context, "taxpayer.mailing_address.street", type="text", label="Mailing address (number and street or PO Box)")
    if val is None:
        return no_value(evidence=[embedded("Mailing address (number and street or PO Box)")])
    return value(val, evidence=[embedded("Mailing address (number and street or PO Box)")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_12", type="text", mode="user_entry")
def page_1_taxpayer_mailing_address_apartment_number(context):
    val = fact(context, "taxpayer_mailing_address_apartment_number", type="text", label="Apartment number")
    if val is None:
        return no_value(evidence=[embedded("Apartment number")])
    return value(val, evidence=[embedded("Apartment number")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_13", type="text", mode="user_entry")
def page_1_taxpayer_nys_county_of_residence(context):
    val = fact(context, "taxpayer_nys_county_of_residence", type="text", label="New York State county of residence")
    if val is None:
        return no_value(evidence=[embedded("New York State county of residence")])
    return value(val, evidence=[embedded("New York State county of residence")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_14", type="text", mode="user_entry")
def page_1_taxpayer_mailing_address_city(context):
    val = fact(context, "taxpayer.mailing_address.city", type="text", label="City, village, or post office")
    if val is None:
        return no_value(evidence=[embedded("City, village, or post office")])
    return value(val, evidence=[embedded("City, village, or post office")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_15", type="text", mode="user_entry")
def page_1_taxpayer_mailing_address_state(context):
    val = fact(context, "taxpayer.mailing_address.state", type="text", label="State")
    if val is None:
        return no_value(evidence=[embedded("State")])
    return value(val, evidence=[embedded("State")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_16", type="text", mode="user_entry")
def page_1_taxpayer_mailing_address_zip_code(context):
    val = fact(context, "taxpayer_mailing_address_zip_code", type="text", label="ZIP code")
    if val is None:
        return no_value(evidence=[embedded("ZIP code")])
    return value(val, evidence=[embedded("ZIP code")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_17", type="text", mode="user_entry")
def page_1_taxpayer_mailing_address_country(context):
    val = fact(context, "taxpayer.mailing_address.country", type="text", label="Country")
    if val is None:
        return no_value(evidence=[embedded("Country")])
    return value(val, evidence=[embedded("Country")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_18", type="text", mode="user_entry")
def page_1_taxpayer_school_district_name(context):
    val = fact(context, "taxpayer_school_district_name", type="text", label="School district name")
    if val is None:
        return no_value(evidence=[embedded("School district name")])
    return value(val, evidence=[embedded("School district name")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_19", type="text", mode="user_entry")
def page_1_taxpayer_permanent_home_address_street(context):
    val = fact(context, "taxpayer_permanent_home_address_street", type="text", label="Taxpayer’s permanent home address (no. and street or rural route)")
    if val is None:
        return no_value(evidence=[embedded("Taxpayer’s permanent home address (no. and street or rural route)")])
    return value(val, evidence=[embedded("Taxpayer’s permanent home address (no. and street or rural route)")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_20", type="text", mode="user_entry")
def page_1_taxpayer_permanent_home_address_apartment_number(context):
    val = fact(context, "taxpayer_permanent_home_address_apartment_number", type="text", label="Apartment no.")
    if val is None:
        return no_value(evidence=[embedded("Apartment no.")])
    return value(val, evidence=[embedded("Apartment no.")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_21", type="text", mode="user_entry")
def page_1_taxpayer_permanent_home_address_city(context):
    val = fact(context, "taxpayer_permanent_home_address_city", type="text", label="City, village, or post office")
    if val is None:
        return no_value(evidence=[embedded("City, village, or post office")])
    return value(val, evidence=[embedded("City, village, or post office")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_22", type="text", mode="user_entry")
def page_1_taxpayer_school_district_code(context):
    val = fact(context, "taxpayer_school_district_code", type="text", label="School district code number")
    if val is None:
        return no_value(evidence=[embedded("code number")])
    return value(val, evidence=[embedded("code number")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_23", type="text", mode="user_entry")
def page_1_taxpayer_permanent_home_address_state(context):
    val = fact(context, "taxpayer_permanent_home_address_state", type="text", label="State")
    if val is None:
        return no_value(evidence=[embedded("State")])
    return value(val, evidence=[embedded("State")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_24", type="text", mode="user_entry")
def page_1_taxpayer_permanent_home_address_zip_code(context):
    val = fact(context, "taxpayer_permanent_home_address_zip_code", type="text", label="ZIP code")
    if val is None:
        return no_value(evidence=[embedded("ZIP code")])
    return value(val, evidence=[embedded("ZIP code")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_25", type="text", mode="user_entry")
def page_1_taxpayer_permanent_home_address_country(context):
    val = fact(context, "taxpayer_permanent_home_address_country", type="text", label="Country")
    if val is None:
        return no_value(evidence=[embedded("Country")])
    return value(val, evidence=[embedded("Country")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_26", type="date", mode="user_entry")
def page_1_taxpayer_date_of_death(context):
    val = fact(context, "taxpayer_date_of_death", type="date", label="Taxpayer’s date of death")
    if val is None:
        return no_value(evidence=[embedded("Taxpayer’s date of death")])
    return value(val, evidence=[embedded("Taxpayer’s date of death")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_27", type="date", mode="user_entry")
def page_1_spouse_date_of_death(context):
    val = fact(context, "spouse_date_of_death", type="date", label="Spouse’s date of death")
    if val is None:
        return no_value(evidence=[embedded("Spouse’s date of death")])
    return value(val, evidence=[embedded("Spouse’s date of death")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_28", type="choice", mode="choice")
def page_1_filing_status_single(context):
    selected = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing joint return",
            "married_filing_separately": "Married filing separate return",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
        },
    )
    if selected == "single":
        return value("single", evidence=[embedded("Single")])
    return no_value(evidence=[embedded("Single")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_29", type="choice", mode="choice")
def page_1_filing_status_married_filing_joint(context):
    selected = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing joint return",
            "married_filing_separately": "Married filing separate return",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
        },
    )
    evidence_text = embedded("Married filing joint return\n(enter both spouses’ Social Security numbers above)")
    if selected == "married_filing_jointly":
        return value("married_filing_jointly", evidence=[evidence_text])
    return no_value(evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_30", type="choice", mode="choice")
def page_1_filing_status_married_filing_separate(context):
    selected = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing joint return",
            "married_filing_separately": "Married filing separate return",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
        },
    )
    evidence_text = embedded("Married filing separate return\n(enter both spouses’ Social Security numbers above)")
    if selected == "married_filing_separately":
        return value("married_filing_separately", evidence=[evidence_text])
    return no_value(evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_31", type="choice", mode="choice")
def page_1_filing_status_head_of_household(context):
    selected = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing joint return",
            "married_filing_separately": "Married filing separate return",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
        },
    )
    evidence_text = embedded("Head of household (with qualifying person)")
    if selected == "head_of_household":
        return value("head_of_household", evidence=[evidence_text])
    return no_value(evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_32", type="choice", mode="choice")
def page_1_filing_status_qualifying_surviving_spouse(context):
    selected = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing joint return",
            "married_filing_separately": "Married filing separate return",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
        },
    )
    evidence_text = embedded("Qualifying surviving spouse")
    if selected == "qualifying_surviving_spouse":
        return value("qualifying_surviving_spouse", evidence=[evidence_text])
    return no_value(evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_33", type="choice", mode="choice")
def page_1_itemized_deductions_federal_return_yes(context):
    selected = choice(
        context,
        "itemized_deductions_federal_return",
        label="Did you itemize your deductions on your 2025 federal income tax return?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    evidence_text = embedded("Did you itemize your deductions on\nyour 2025 federal income tax return? ........... Yes")
    if selected == "yes":
        return value("yes", evidence=[evidence_text])
    return no_value(evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_34", type="choice", mode="choice")
def page_1_itemized_deductions_federal_return_no(context):
    selected = choice(
        context,
        "itemized_deductions_federal_return",
        label="Did you itemize your deductions on your 2025 federal income tax return?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    evidence_text = embedded("No")
    if selected == "no":
        return value("no", evidence=[evidence_text])
    return no_value(evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_35", type="choice", mode="choice")
def page_1_taxpayer_claimed_as_dependent_yes(context):
    selected = choice(
        context,
        "taxpayer_can_be_claimed_as_dependent",
        label="Can you be claimed as a dependent on another taxpayer’s federal return?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    evidence_text = embedded("Can you be claimed as a dependent\non another taxpayer’s federal return? ........... Yes")
    if selected == "yes":
        return value("yes", evidence=[evidence_text])
    return no_value(evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_36", type="choice", mode="choice")
def page_1_taxpayer_claimed_as_dependent_no(context):
    selected = choice(
        context,
        "taxpayer_can_be_claimed_as_dependent",
        label="Can you be claimed as a dependent on another taxpayer’s federal return?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    evidence_text = embedded("No")
    if selected == "no":
        return value("no", evidence=[evidence_text])
    return no_value(evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_37", type="choice", mode="choice")
def page_1_amended_federal_return_yes(context):
    selected = choice(
        context,
        "amended_federal_return",
        label="Did you file an amended federal return? (see instructions)",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    evidence_text = embedded("D1 Did you file an amended federal")
    if selected == "yes":
        return value("yes", evidence=[evidence_text])
    return no_value(evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_38", type="choice", mode="choice")
def page_1_amended_federal_return_no(context):
    selected = choice(
        context,
        "amended_federal_return",
        label="Did you file an amended federal return? (see instructions)",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    evidence_text = embedded("No")
    if selected == "no":
        return value("no", evidence=[evidence_text])
    return no_value(evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_39", type="choice", mode="choice")
def page_1_yonkers_maintained_living_quarters_yes(context):
    selected = choice(
        context,
        "yonkers_maintained_living_quarters",
        label="Did you or your spouse maintain living quarters in Yonkers for any part of 2025?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    evidence_text = embedded("D2 (1) Did you or your spouse maintain living")
    if selected == "yes":
        return value("yes", evidence=[evidence_text])
    return no_value(evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_40", type="choice", mode="choice")
def page_1_yonkers_maintained_living_quarters_no(context):
    selected = choice(
        context,
        "yonkers_maintained_living_quarters",
        label="Did you or your spouse maintain living quarters in Yonkers for any part of 2025?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    evidence_text = embedded("No")
    if selected == "no":
        return value("no", evidence=[evidence_text])
    return no_value(evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_41", type="whole_number", mode="user_entry")
def page_1_yonkers_months_lived_taxpayer(context):
    val = fact(
        context,
        "yonkers_months_lived_taxpayer",
        type="whole_number",
        label="(2) Number of months you lived in Yonkers in 2025",
    )
    if val is None:
        return no_value(evidence=[embedded("(2) Number of months you lived in Yonkers in 2025")])
    return value(val, evidence=[embedded("(2) Number of months you lived in Yonkers in 2025")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_42", type="whole_number", mode="user_entry")
def page_1_yonkers_months_lived_spouse(context):
    val = fact(
        context,
        "yonkers_months_lived_spouse",
        type="whole_number",
        label="(3) Number of months your spouse lived in Yonkers in 2025",
    )
    if val is None:
        return no_value(evidence=[embedded("(3) Number of months your spouse lived in Yonkers")])
    return value(val, evidence=[embedded("(3) Number of months your spouse lived in Yonkers")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_43", type="choice", mode="choice")
def page_1_yonkers_worked_while_not_living_yes(context):
    selected = choice(
        context,
        "yonkers_worked_while_not_living",
        label="(4) Did you or your spouse work in Yonkers while not living in Yonkers for any part of 2025?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    evidence_text = embedded("(4) Did you or your spouse work in Yonkers while")
    if selected == "yes":
        return value("yes", evidence=[evidence_text])
    return no_value(evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_44", type="choice", mode="choice")
def page_1_yonkers_worked_while_not_living_no(context):
    selected = choice(
        context,
        "yonkers_worked_while_not_living",
        label="(4) Did you or your spouse work in Yonkers while not living in Yonkers for any part of 2025?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    evidence_text = embedded("No")
    if selected == "no":
        return value("no", evidence=[evidence_text])
    return no_value(evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_45", type="whole_number", mode="user_entry")
def page_1_nyc_months_lived_taxpayer(context):
    val = fact(
        context,
        "nyc_months_lived_taxpayer",
        type="whole_number",
        label="E New York City part-year residents only: (1) Number of months you lived in NYC in 2025",
    )
    if val is None:
        return no_value(evidence=[embedded("E New York City part-year residents only (this includes")])
    return value(val, evidence=[embedded("E New York City part-year residents only (this includes")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_46", type="whole_number", mode="user_entry")
def page_1_nyc_months_lived_spouse(context):
    val = fact(
        context,
        "nyc_months_lived_spouse",
        type="whole_number",
        label="E New York City part-year residents only: (2) Number of months your spouse lived in NYC in 2025",
    )
    if val is None:
        return no_value(evidence=[embedded("(2) Number of months your spouse lived")])
    return value(val, evidence=[embedded("(2) Number of months your spouse lived")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_47", type="text", mode="user_entry")
def page_1_special_condition_code_1(context):
    val = fact(
        context,
        "special_condition_code.code_1",
        type="text",
        label="Enter your 2‑character special condition codes if applicable (first code)",
    )
    if val is None:
        return no_value(evidence=[embedded("codes if applicable (see instructions) .......................")])
    return value(val, evidence=[embedded("codes if applicable (see instructions) .......................")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_48", type="text", mode="user_entry")
def page_1_special_condition_code_2(context):
    val = fact(
        context,
        "special_condition_code.code_2",
        type="text",
        label="Enter your 2‑character special condition codes if applicable (second code)",
    )
    if val is None:
        return no_value(evidence=[embedded("codes if applicable (see instructions) .......................")])
    return value(val, evidence=[embedded("codes if applicable (see instructions) .......................")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_49", type="date", mode="user_entry")
def page_1_nys_part_year_move_date(context):
    val = fact(
        context,
        "nys_part_year_move_date",
        type="date",
        label="G New York State part-year residents: Enter the date you moved into or out of NYS (mmddyyyy)",
    )
    if val is None:
        return no_value(evidence=[embedded("Enter the date you moved into")])
    return value(val, evidence=[embedded("Enter the date you moved into")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_50", type="choice", mode="choice")
def page_1_nys_part_year_last_day_status_lived_in_nys(context):
    selected = choice(
        context,
        "nys_part_year_last_day_status",
        label="On the last day of the tax year",
        options={
            "lived_in_nys": "1) Lived in NYS",
            "lived_outside_nys_with_nys_income": "2) Lived outside NYS; received income from NYS sources during nonresident period",
            "lived_outside_nys_no_nys_income": "3) Lived outside NYS; received no income from NYS sources during nonresident period",
        },
    )
    evidence_text = embedded("1) Lived in NYS")
    if selected == "lived_in_nys":
        return value("lived_in_nys", evidence=[evidence_text])
    return no_value(evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_51", type="choice", mode="choice")
def page_1_nys_part_year_last_day_status_lived_outside_nys_with_nys_income(context):
    selected = choice(
        context,
        "nys_part_year_last_day_status",
        label="On the last day of the tax year",
        options={
            "lived_in_nys": "1) Lived in NYS",
            "lived_outside_nys_with_nys_income": "2) Lived outside NYS; received income from NYS sources during nonresident period",
            "lived_outside_nys_no_nys_income": "3) Lived outside NYS; received no income from NYS sources during nonresident period",
        },
    )
    evidence_text = embedded("2) Lived outside NYS; received income from")
    if selected == "lived_outside_nys_with_nys_income":
        return value("lived_outside_nys_with_nys_income", evidence=[evidence_text])
    return no_value(evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_52", type="choice", mode="choice")
def page_1_nys_part_year_last_day_status_lived_outside_nys_no_nys_income(context):
    selected = choice(
        context,
        "nys_part_year_last_day_status",
        label="On the last day of the tax year",
        options={
            "lived_in_nys": "1) Lived in NYS",
            "lived_outside_nys_with_nys_income": "2) Lived outside NYS; received income from NYS sources during nonresident period",
            "lived_outside_nys_no_nys_income": "3) Lived outside NYS; received no income from NYS sources during nonresident period",
        },
    )
    evidence_text = embedded("3) Lived outside NYS; received no income from")
    if selected == "lived_outside_nys_no_nys_income":
        return value("lived_outside_nys_no_nys_income", evidence=[evidence_text])
    return no_value(evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_53", type="choice", mode="choice")
def page_1_nys_maintained_living_quarters_yes(context):
    selected = choice(
        context,
        "nys_maintained_living_quarters",
        label="Did you or your spouse maintain living quarters in NYS in 2025?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    evidence_text = embedded("living quarters in NYS in 2025?............................. Yes")
    if selected == "yes":
        return value("yes", evidence=[evidence_text])
    return no_value(evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_54", type="choice", mode="choice")
def page_1_nys_maintained_living_quarters_no(context):
    selected = choice(
        context,
        "nys_maintained_living_quarters",
        label="Did you or your spouse maintain living quarters in NYS in 2025?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    evidence_text = embedded("No")
    if selected == "no":
        return value("no", evidence=[evidence_text])
    return no_value(evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_55", type="text", mode="user_entry")
def page_1_dependent_1_first_name_and_middle_initial(context):
    val = fact(
        context,
        "dependent_first_name_and_middle_initial.dependent_1",
        type="text",
        label="First name and middle initial",
    )
    if val is None:
        return no_value(evidence=[embedded("First name and middle initial")])
    return value(val, evidence=[embedded("First name and middle initial")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_56", type="text", mode="user_entry")
def page_1_dependent_1_last_name(context):
    val = fact(
        context,
        "dependent_last_name.dependent_1",
        type="text",
        label="Last name",
    )
    if val is None:
        return no_value(evidence=[embedded("Last name")])
    return value(val, evidence=[embedded("Last name")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_57", type="text", mode="user_entry")
def page_1_dependent_1_relationship(context):
    val = fact(
        context,
        "dependent_relationship.dependent_1",
        type="text",
        label="Relationship",
    )
    if val is None:
        return no_value(evidence=[embedded("Relationship")])
    return value(val, evidence=[embedded("Relationship")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_58", type="text", mode="user_entry")
def page_1_dependent_1_ssn(context):
    val = fact(
        context,
        "dependent_ssn.dependent_1",
        type="text",
        label="Social Security number",
    )
    if val is None:
        return no_value(evidence=[embedded("Social Security number")])
    return value(val, evidence=[embedded("Social Security number")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_59", type="date", mode="user_entry")
def page_1_dependent_1_dob(context):
    val = fact(
        context,
        "dependent_date_of_birth.dependent_1",
        type="date",
        label="Date of birth (mmddyyyy)",
    )
    if val is None:
        return no_value(evidence=[embedded("Date of birth (mmddyyyy)")])
    return value(val, evidence=[embedded("Date of birth (mmddyyyy)")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_60", type="text", mode="user_entry")
def page_1_dependent_2_first_name_and_middle_initial(context):
    val = fact(
        context,
        "dependent_first_name_and_middle_initial.dependent_2",
        type="text",
        label="First name and middle initial",
    )
    if val is None:
        return no_value(evidence=[embedded("First name and middle initial")])
    return value(val, evidence=[embedded("First name and middle initial")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_61", type="text", mode="user_entry")
def page_1_dependent_2_last_name(context):
    val = fact(
        context,
        "dependent_last_name.dependent_2",
        type="text",
        label="Last name",
    )
    if val is None:
        return no_value(evidence=[embedded("Last name")])
    return value(val, evidence=[embedded("Last name")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_62", type="text", mode="user_entry")
def page_1_dependent_2_relationship(context):
    val = fact(
        context,
        "dependent_relationship.dependent_2",
        type="text",
        label="Relationship",
    )
    if val is None:
        return no_value(evidence=[embedded("Relationship")])
    return value(val, evidence=[embedded("Relationship")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_63", type="text", mode="user_entry")
def page_1_dependent_2_ssn(context):
    val = fact(
        context,
        "dependent_ssn.dependent_2",
        type="text",
        label="Social Security number",
    )
    if val is None:
        return no_value(evidence=[embedded("Social Security number")])
    return value(val, evidence=[embedded("Social Security number")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_64", type="date", mode="user_entry")
def page_1_dependent_2_dob(context):
    val = fact(
        context,
        "dependent_date_of_birth.dependent_2",
        type="date",
        label="Date of birth (mmddyyyy)",
    )
    if val is None:
        return no_value(evidence=[embedded("Date of birth (mmddyyyy)")])
    return value(val, evidence=[embedded("Date of birth (mmddyyyy)")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_65", type="text", mode="user_entry")
def page_1_dependent_3_first_name_and_middle_initial(context):
    val = fact(
        context,
        "dependent_first_name_and_middle_initial.dependent_3",
        type="text",
        label="First name and middle initial",
    )
    if val is None:
        return no_value(evidence=[embedded("First name and middle initial")])
    return value(val, evidence=[embedded("First name and middle initial")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_66", type="text", mode="user_entry")
def page_1_dependent_3_last_name(context):
    val = fact(
        context,
        "dependent_last_name.dependent_3",
        type="text",
        label="Last name",
    )
    if val is None:
        return no_value(evidence=[embedded("Last name")])
    return value(val, evidence=[embedded("Last name")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_67", type="text", mode="user_entry")
def page_1_dependent_3_relationship(context):
    val = fact(
        context,
        "dependent_relationship.dependent_3",
        type="text",
        label="Relationship",
    )
    if val is None:
        return no_value(evidence=[embedded("Relationship")])
    return value(val, evidence=[embedded("Relationship")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_68", type="text", mode="user_entry")
def page_1_dependent_3_ssn(context):
    val = fact(
        context,
        "dependent_ssn.dependent_3",
        type="text",
        label="Social Security number",
    )
    if val is None:
        return no_value(evidence=[embedded("Social Security number")])
    return value(val, evidence=[embedded("Social Security number")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_69", type="date", mode="user_entry")
def page_1_dependent_3_dob(context):
    val = fact(
        context,
        "dependent_date_of_birth.dependent_3",
        type="date",
        label="Date of birth (mmddyyyy)",
    )
    if val is None:
        return no_value(evidence=[embedded("Date of birth (mmddyyyy)")])
    return value(val, evidence=[embedded("Date of birth (mmddyyyy)")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_70", type="text", mode="user_entry")
def page_1_dependent_4_first_name_and_middle_initial(context):
    val = fact(
        context,
        "dependent_first_name_and_middle_initial.dependent_4",
        type="text",
        label="First name and middle initial",
    )
    if val is None:
        return no_value(evidence=[embedded("First name and middle initial")])
    return value(val, evidence=[embedded("First name and middle initial")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_71", type="text", mode="user_entry")
def page_1_dependent_4_last_name(context):
    val = fact(
        context,
        "dependent_last_name.dependent_4",
        type="text",
        label="Last name",
    )
    if val is None:
        return no_value(evidence=[embedded("Last name")])
    return value(val, evidence=[embedded("Last name")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_72", type="text", mode="user_entry")
def page_1_dependent_4_relationship(context):
    val = fact(
        context,
        "dependent_relationship.dependent_4",
        type="text",
        label="Relationship",
    )
    if val is None:
        return no_value(evidence=[embedded("Relationship")])
    return value(val, evidence=[embedded("Relationship")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_73", type="text", mode="user_entry")
def page_1_dependent_4_ssn(context):
    val = fact(
        context,
        "dependent_ssn.dependent_4",
        type="text",
        label="Social Security number",
    )
    if val is None:
        return no_value(evidence=[embedded("Social Security number")])
    return value(val, evidence=[embedded("Social Security number")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_74", type="date", mode="user_entry")
def page_1_dependent_4_dob(context):
    val = fact(
        context,
        "dependent_date_of_birth.dependent_4",
        type="date",
        label="Date of birth (mmddyyyy)",
    )
    if val is None:
        return no_value(evidence=[embedded("Date of birth (mmddyyyy)")])
    return value(val, evidence=[embedded("Date of birth (mmddyyyy)")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_75", type="text", mode="user_entry")
def page_1_dependent_5_first_name_and_middle_initial(context):
    val = fact(
        context,
        "dependent_first_name_and_middle_initial.dependent_5",
        type="text",
        label="First name and middle initial",
    )
    if val is None:
        return no_value(evidence=[embedded("First name and middle initial")])
    return value(val, evidence=[embedded("First name and middle initial")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_76", type="text", mode="user_entry")
def page_1_dependent_5_last_name(context):
    val = fact(
        context,
        "dependent_last_name.dependent_5",
        type="text",
        label="Last name",
    )
    if val is None:
        return no_value(evidence=[embedded("Last name")])
    return value(val, evidence=[embedded("Last name")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_77", type="text", mode="user_entry")
def page_1_dependent_5_relationship(context):
    val = fact(
        context,
        "dependent_relationship.dependent_5",
        type="text",
        label="Relationship",
    )
    if val is None:
        return no_value(evidence=[embedded("Relationship")])
    return value(val, evidence=[embedded("Relationship")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_78", type="text", mode="user_entry")
def page_1_dependent_5_ssn(context):
    val = fact(
        context,
        "dependent_ssn.dependent_5",
        type="text",
        label="Social Security number",
    )
    if val is None:
        return no_value(evidence=[embedded("Social Security number")])
    return value(val, evidence=[embedded("Social Security number")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_79", type="date", mode="user_entry")
def page_1_dependent_5_dob(context):
    val = fact(
        context,
        "dependent_date_of_birth.dependent_5",
        type="date",
        label="Date of birth (mmddyyyy)",
    )
    if val is None:
        return no_value(evidence=[embedded("Date of birth (mmddyyyy)")])
    return value(val, evidence=[embedded("Date of birth (mmddyyyy)")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_80", type="text", mode="user_entry")
def page_1_dependent_6_first_name_and_middle_initial(context):
    val = fact(
        context,
        "dependent_first_name_and_middle_initial.dependent_6",
        type="text",
        label="First name and middle initial",
    )
    if val is None:
        return no_value(evidence=[embedded("First name and middle initial")])
    return value(val, evidence=[embedded("First name and middle initial")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_81", type="text", mode="user_entry")
def page_1_dependent_6_last_name(context):
    val = fact(
        context,
        "dependent_last_name.dependent_6",
        type="text",
        label="Last name",
    )
    if val is None:
        return no_value(evidence=[embedded("Last name")])
    return value(val, evidence=[embedded("Last name")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_82", type="text", mode="user_entry")
def page_1_dependent_6_relationship(context):
    val = fact(
        context,
        "dependent_relationship.dependent_6",
        type="text",
        label="Relationship",
    )
    if val is None:
        return no_value(evidence=[embedded("Relationship")])
    return value(val, evidence=[embedded("Relationship")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_83", type="text", mode="user_entry")
def page_1_dependent_6_ssn(context):
    val = fact(
        context,
        "dependent_ssn.dependent_6",
        type="text",
        label="Social Security number",
    )
    if val is None:
        return no_value(evidence=[embedded("Social Security number")])
    return value(val, evidence=[embedded("Social Security number")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_84", type="date", mode="user_entry")
def page_1_dependent_6_dob(context):
    val = fact(
        context,
        "dependent_date_of_birth.dependent_6",
        type="date",
        label="Date of birth (mmddyyyy)",
    )
    if val is None:
        return no_value(evidence=[embedded("Date of birth (mmddyyyy)")])
    return value(val, evidence=[embedded("Date of birth (mmddyyyy)")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_1.field_85", type="boolean", mode="user_entry")
def page_1_has_more_than_six_dependents(context):
    val = fact(
        context,
        "has_more_than_six_dependents",
        type="boolean",
        label="If more than 6 dependents, mark an X in the box.",
    )
    if val is None:
        return no_value(evidence=[embedded("If more than 6 dependents, mark an X in the box.")])
    return value(val, evidence=[embedded("If more than 6 dependents, mark an X in the box.")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_2.field_1", type="text", mode="copied")
def page_2_taxpayer_ssn(context):
    val = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your Social Security number",
    )
    if val is None:
        return no_value(evidence=[embedded("Enter your Social Security number")])
    return value(val, evidence=[embedded("Enter your Social Security number")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_2.field_2", type="money", mode="user_entry")
def page_2_wages_salaries_tips_federal_amount(context):
    val = fact(
        context,
        "wages_salaries_tips.federal",
        type="money",
        label="Wages, salaries, tips, etc. - Federal amount",
    )
    if val is None:
        return no_value(evidence=[embedded("1 Wages, salaries, tips, etc.")])
    return value(val, evidence=[embedded("1 Wages, salaries, tips, etc.")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_2.field_3", type="money", mode="user_entry")
def page_2_wages_salaries_tips_nys_amount(context):
    val = fact(
        context,
        "wages_salaries_tips.nys",
        type="money",
        label="Wages, salaries, tips, etc. - New York State amount",
    )
    if val is None:
        return no_value(evidence=[embedded("1 Wages, salaries, tips, etc.")])
    return value(val, evidence=[embedded("1 Wages, salaries, tips, etc.")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_2.field_4", type="money", mode="user_entry")
def page_2_taxable_interest_income_federal_amount(context):
    val = fact(
        context,
        "taxable_interest_income_federal_amount",
        type="money",
        label="Taxable interest income - Federal amount",
    )
    if val is None:
        return no_value(evidence=[embedded("2  Taxable interest income")])
    return value(val, evidence=[embedded("2  Taxable interest income")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_2.field_5", type="money", mode="user_entry")
def page_2_taxable_interest_income_nys_amount(context):
    val = fact(
        context,
        "taxable_interest_income.nys",
        type="money",
        label="Taxable interest income - New York State amount",
    )
    if val is None:
        return no_value(evidence=[embedded("2  Taxable interest income")])
    return value(val, evidence=[embedded("2  Taxable interest income")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_2.field_6", type="money", mode="user_entry")
def page_2_ordinary_dividends_federal_amount(context):
    val = fact(
        context,
        "ordinary_dividends",
        type="money",
        label="Ordinary dividends - Federal amount",
    )
    if val is None:
        return no_value(evidence=[embedded("3  Ordinary dividends")])
    return value(val, evidence=[embedded("3  Ordinary dividends")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_2.field_7", type="money", mode="user_entry")
def page_2_ordinary_dividends_nys_amount(context):
    val = fact(
        context,
        "ordinary_dividends.nys",
        type="money",
        label="Ordinary dividends - New York State amount",
    )
    if val is None:
        return no_value(evidence=[embedded("3  Ordinary dividends")])
    return value(val, evidence=[embedded("3  Ordinary dividends")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_2.field_8", type="money", mode="user_entry")
def page_2_taxable_refunds_credits_offsets_federal_amount(context):
    val = fact(
        context,
        "taxable_refunds_credits_offsets_federal_amount",
        type="money",
        label="Taxable refunds, credits, or offsets of state and local income taxes - Federal amount",
    )
    if val is None:
        return no_value(evidence=[embedded("4  Taxable refunds, credits, or offsets of state and local")])
    return value(val, evidence=[embedded("4  Taxable refunds, credits, or offsets of state and local")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_2.field_9", type="money", mode="user_entry")
def page_2_taxable_refunds_credits_offsets_nys_amount(context):
    val = fact(
        context,
        "taxable_refunds_credits_offsets_nys_amount",
        type="money",
        label="Taxable refunds, credits, or offsets of state and local income taxes - New York State amount",
    )
    if val is None:
        return no_value(evidence=[embedded("4  Taxable refunds, credits, or offsets of state and local")])
    return value(val, evidence=[embedded("4  Taxable refunds, credits, or offsets of state and local")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_2.field_10", type="money", mode="user_entry")
def page_2_alimony_received_federal_amount(context):
    val = fact(
        context,
        "alimony_received.federal",
        type="money",
        label="Alimony received - Federal amount",
    )
    if val is None:
        return no_value(evidence=[embedded("5  Alimony received")])
    return value(val, evidence=[embedded("5  Alimony received")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_2.field_11", type="money", mode="user_entry")
def page_2_alimony_received_nys_amount(context):
    val = fact(
        context,
        "alimony_received.nys",
        type="money",
        label="Alimony received - New York State amount",
    )
    if val is None:
        return no_value(evidence=[embedded("5  Alimony received")])
    return value(val, evidence=[embedded("5  Alimony received")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_2.field_12", type="money", mode="user_entry")
def page_2_business_income_loss_federal_amount(context):
    val = fact(
        context,
        "business_income_loss_federal_amount",
        type="money",
        label="Business income or loss (submit a copy of federal Sch. C, Form 1040) - Federal amount",
    )
    if val is None:
        return no_value(evidence=[embedded("6  Business income or loss (submit a copy of federal Sch. C, Form 1040)")])
    return value(val, evidence=[embedded("6  Business income or loss (submit a copy of federal Sch. C, Form 1040)")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_2.field_13", type="money", mode="user_entry")
def page_2_business_income_loss_nys_amount(context):
    val = fact(
        context,
        "business_income_loss_nys",
        type="money",
        label="Business income or loss (submit a copy of federal Sch. C, Form 1040) - New York State amount",
    )
    if val is None:
        return no_value(evidence=[embedded("6  Business income or loss (submit a copy of federal Sch. C, Form 1040)")])
    return value(val, evidence=[embedded("6  Business income or loss (submit a copy of federal Sch. C, Form 1040)")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_2.field_14", type="money", mode="user_entry")
def page_2_capital_gain_loss_federal_amount(context):
    val = fact(
        context,
        "capital_gain_loss_federal_amount",
        type="money",
        label="Capital gain or loss (if required, submit a copy of federal Sch. D, Form 1040) - Federal amount",
    )
    if val is None:
        return no_value(evidence=[embedded("7  Capital gain or loss (if required, submit a copy of federal Sch. D, Form 1040).")])
    return value(val, evidence=[embedded("7  Capital gain or loss (if required, submit a copy of federal Sch. D, Form 1040).")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_2.field_15", type="money", mode="user_entry")
def page_2_capital_gain_loss_nys_amount(context):
    val = fact(
        context,
        "capital_gain_loss_nys",
        type="money",
        label="Capital gain or loss (if required, submit a copy of federal Sch. D, Form 1040) - New York State amount",
    )
    if val is None:
        return no_value(evidence=[embedded("7  Capital gain or loss (if required, submit a copy of federal Sch. D, Form 1040).")])
    return value(val, evidence=[embedded("7  Capital gain or loss (if required, submit a copy of federal Sch. D, Form 1040).")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_2.field_16", type="money", mode="user_entry")
def page_2_other_gains_losses_federal_amount(context):
    val = fact(
        context,
        "other_gains_losses_federal_amount",
        type="money",
        label="Other gains or losses (submit a copy of federal Form 4797) - Federal amount",
    )
    if val is None:
        return no_value(evidence=[embedded("8  Other gains or losses (submit a copy of federal Form\u202f4797) .")])
    return value(val, evidence=[embedded("8  Other gains or losses (submit a copy of federal Form\u202f4797) .")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_2.field_17", type="money", mode="user_entry")
def page_2_other_gains_losses_nys_amount(context):
    val = fact(
        context,
        "other_gains_losses_nys",
        type="money",
        label="Other gains or losses (submit a copy of federal Form 4797) - New York State amount",
    )
    if val is None:
        return no_value(evidence=[embedded("8  Other gains or losses (submit a copy of federal Form\u202f4797) .")])
    return value(val, evidence=[embedded("8  Other gains or losses (submit a copy of federal Form\u202f4797) .")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_2.field_18", type="boolean", mode="user_entry")
def page_2_taxable_ira_distributions_beneficiary_indicator(context):
    val = fact(
        context,
        "taxable_ira_distributions_beneficiary_indicator",
        type="boolean",
        label="Taxable amount of IRA distributions. Beneficiaries: mark X in box",
    )
    if val is None:
        return no_value(evidence=[embedded("Taxable amount of IRA distributions. Beneficiaries: mark X in box")])
    return value(val, evidence=[embedded("Taxable amount of IRA distributions. Beneficiaries: mark X in box")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_2.field_19", type="money", mode="user_entry")
def page_2_taxable_ira_distributions_federal_amount(context):
    val = fact(
        context,
        "taxable_ira_distributions.federal",
        type="money",
        label="Taxable amount of IRA distributions - Federal amount",
    )
    if val is None:
        return no_value(evidence=[embedded("Taxable amount of IRA distributions.")])
    return value(val, evidence=[embedded("Taxable amount of IRA distributions.")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_2.field_20", type="money", mode="user_entry")
def page_2_taxable_ira_distributions_nys_amount(context):
    val = fact(
        context,
        "taxable_ira_distributions.nys",
        type="money",
        label="Taxable amount of IRA distributions - New York State amount",
    )
    if val is None:
        return no_value(evidence=[embedded("Taxable amount of IRA distributions.")])
    return value(val, evidence=[embedded("Taxable amount of IRA distributions.")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_2.field_21", type="boolean", mode="user_entry")
def page_2_taxable_pensions_annuities_beneficiary_indicator(context):
    val = fact(
        context,
        "taxable_pensions_annuities_beneficiary_indicator",
        type="boolean",
        label="Taxable amount of pensions/annuities. Beneficiaries: mark X in box",
    )
    if val is None:
        return no_value(evidence=[embedded("Taxable amount of pensions/annuities. Beneficiaries: mark X in box")])
    return value(val, evidence=[embedded("Taxable amount of pensions/annuities. Beneficiaries: mark X in box")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_2.field_22", type="money", mode="user_entry")
def page_2_taxable_pensions_annuities_federal_amount(context):
    val = fact(
        context,
        "taxable_pensions_annuities.federal",
        type="money",
        label="Taxable amount of pensions/annuities - Federal amount",
    )
    if val is None:
        return no_value(evidence=[embedded("Taxable amount of pensions/annuities.")])
    return value(val, evidence=[embedded("Taxable amount of pensions/annuities.")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_2.field_23", type="money", mode="user_entry")
def page_2_taxable_pensions_annuities_nys_amount(context):
    val = fact(
        context,
        "taxable_pensions_annuities.nys",
        type="money",
        label="Taxable amount of pensions/annuities - New York State amount",
    )
    if val is None:
        return no_value(evidence=[embedded("Taxable amount of pensions/annuities.")])
    return value(val, evidence=[embedded("Taxable amount of pensions/annuities.")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_2.field_24", type="money", mode="user_entry")
def page_2_rental_real_estate_royalties_partnerships_trusts_federal_amount(context):
    val = fact(
        context,
        "rental_real_estate_royalties_partnerships_trusts_federal_amount",
        type="money",
        label="Rental real estate, royalties, partnerships, S corporations, trusts, etc. (submit a copy of federal Schedule E, Form 1040) - Federal amount",
    )
    if val is None:
        return no_value(evidence=[embedded("trusts, etc. (submit a copy of federal Schedule E, Form 1040)")])
    return value(val, evidence=[embedded("trusts, etc. (submit a copy of federal Schedule E, Form 1040)")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_2.field_25", type="money", mode="user_entry")
def page_2_rental_real_estate_royalties_partnerships_trusts_nys_amount(context):
    val = fact(
        context,
        "rental_real_estate_royalties_partnerships_trusts_nys",
        type="money",
        label="Rental real estate, royalties, partnerships, S corporations, trusts, etc. (submit a copy of federal Schedule E, Form 1040) - New York State amount",
    )
    if val is None:
        return no_value(evidence=[embedded("trusts, etc. (submit a copy of federal Schedule E, Form 1040)")])
    return value(val, evidence=[embedded("trusts, etc. (submit a copy of federal Schedule E, Form 1040)")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_2.field_26", type="money", mode="user_entry")
def page_2_rental_real_estate_included_in_line_11_federal_amount(context):
    val = fact(
        context,
        "rental_real_estate_included_in_line_11_federal_amount",
        type="money",
        label="Rental real estate included in line 11 (federal amount)",
    )
    if val is None:
        return no_value(evidence=[embedded("in line 11 (federal amount) 12")])
    return value(val, evidence=[embedded("in line 11 (federal amount) 12")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_2.field_27", type="money", mode="user_entry")
def page_2_farm_income_loss_federal_amount(context):
    val = fact(
        context,
        "farm_income_loss_federal_amount",
        type="money",
        label="Farm income or loss (submit a copy of federal Sch. F, Form 1040) - Federal amount",
    )
    if val is None:
        return no_value(evidence=[embedded("13 Farm income or loss")])
    return value(val, evidence=[embedded("13 Farm income or loss")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_2.field_28", type="money", mode="user_entry")
def page_2_farm_income_loss_nys_amount(context):
    val = fact(
        context,
        "farm_income_loss_nys",
        type="money",
        label="Farm income or loss (submit a copy of federal Sch. F, Form 1040) - New York State amount",
    )
    if val is None:
        return no_value(evidence=[embedded("13 Farm income or loss")])
    return value(val, evidence=[embedded("13 Farm income or loss")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_2.field_29", type="money", mode="user_entry")
def page_2_unemployment_compensation_federal_amount(context):
    val = fact(
        context,
        "unemployment_compensation.federal",
        type="money",
        label="Unemployment compensation - Federal amount",
    )
    if val is None:
        return no_value(evidence=[embedded("14 Unemployment compensation")])
    return value(val, evidence=[embedded("14 Unemployment compensation")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_2.field_30", type="money", mode="user_entry")
def page_2_unemployment_compensation_nys_amount(context):
    val = fact(
        context,
        "unemployment_compensation.nys",
        type="money",
        label="Unemployment compensation - New York State amount",
    )
    if val is None:
        return no_value(evidence=[embedded("14 Unemployment compensation")])
    return value(val, evidence=[embedded("14 Unemployment compensation")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_2.field_31", type="money", mode="user_entry")
def page_2_taxable_social_security_benefits_federal_amount(context):
    val = fact(
        context,
        "taxable_social_security_benefits.federal",
        type="money",
        label="Taxable amount of Social Security benefits (also enter on line 26) - Federal amount",
    )
    if val is None:
        return no_value(evidence=[embedded("15 Taxable amount of Social Security benefits (also enter on line 26).")])
    return value(val, evidence=[embedded("15 Taxable amount of Social Security benefits (also enter on line 26).")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_2.field_32", type="money", mode="user_entry")
def page_2_taxable_social_security_benefits_nys_amount(context):
    val = fact(
        context,
        "taxable_social_security_benefits.nys",
        type="money",
        label="Taxable amount of Social Security benefits (also enter on line 26) - New York State amount",
    )
    if val is None:
        return no_value(evidence=[embedded("15 Taxable amount of Social Security benefits (also enter on line 26).")])
    return value(val, evidence=[embedded("15 Taxable amount of Social Security benefits (also enter on line 26).")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_2.field_33", type="text", mode="user_entry")
def page_2_other_income_description(context):
    val = fact(
        context,
        "other_income_description",
        type="text",
        label="Other income Identify",
    )
    if val is None:
        return no_value(evidence=[embedded("16 Other income Identify:")])
    return value(val, evidence=[embedded("16 Other income Identify:")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_2.field_34", type="money", mode="user_entry")
def page_2_other_income_federal_amount(context):
    val = fact(
        context,
        "other_income.federal",
        type="money",
        label="Other income - Federal amount",
    )
    if val is None:
        return no_value(evidence=[embedded("16 Other income Identify:")])
    return value(val, evidence=[embedded("16 Other income Identify:")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_2.field_35", type="money", mode="user_entry")
def page_2_other_income_nys_amount(context):
    val = fact(
        context,
        "other_income.nys",
        type="money",
        label="Other income - New York State amount",
    )
    if val is None:
        return no_value(evidence=[embedded("16 Other income Identify:")])
    return value(val, evidence=[embedded("16 Other income Identify:")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_2.field_36", type="money", mode="calculated", provides="total_income_federal_amount")
def page_2_total_income_federal_amount(context):
    lines = [
        field(context, "ny.source_documents.it203x_2025_fill_in.page_2.field_2", type="money", blank="zero"),
        field(context, "ny.source_documents.it203x_2025_fill_in.page_2.field_4", type="money", blank="zero"),
        field(context, "ny.source_documents.it203x_2025_fill_in.page_2.field_6", type="money", blank="zero"),
        field(context, "ny.source_documents.it203x_2025_fill_in.page_2.field_8", type="money", blank="zero"),
        field(context, "ny.source_documents.it203x_2025_fill_in.page_2.field_10", type="money", blank="zero"),
        field(context, "ny.source_documents.it203x_2025_fill_in.page_2.field_12", type="money", blank="zero"),
        field(context, "ny.source_documents.it203x_2025_fill_in.page_2.field_14", type="money", blank="zero"),
        field(context, "ny.source_documents.it203x_2025_fill_in.page_2.field_16", type="money", blank="zero"),
        field(context, "ny.source_documents.it203x_2025_fill_in.page_2.field_19", type="money", blank="zero"),
        field(context, "ny.source_documents.it203x_2025_fill_in.page_2.field_22", type="money", blank="zero"),
        field(context, "ny.source_documents.it203x_2025_fill_in.page_2.field_24", type="money", blank="zero"),
        field(context, "ny.source_documents.it203x_2025_fill_in.page_2.field_27", type="money", blank="zero"),
        field(context, "ny.source_documents.it203x_2025_fill_in.page_2.field_29", type="money", blank="zero"),
        field(context, "ny.source_documents.it203x_2025_fill_in.page_2.field_31", type="money", blank="zero"),
        field(context, "ny.source_documents.it203x_2025_fill_in.page_2.field_34", type="money", blank="zero"),
    ]
    return value(sum(lines), evidence=[embedded("17 Add lines 1 through 11 and 13 through 16")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_2.field_37", type="money", mode="calculated", provides="total_income_nys_amount")
def page_2_total_income_nys_amount(context):
    lines = [
        field(context, "ny.source_documents.it203x_2025_fill_in.page_2.field_3", type="money", blank="zero"),
        field(context, "ny.source_documents.it203x_2025_fill_in.page_2.field_5", type="money", blank="zero"),
        field(context, "ny.source_documents.it203x_2025_fill_in.page_2.field_7", type="money", blank="zero"),
        field(context, "ny.source_documents.it203x_2025_fill_in.page_2.field_9", type="money", blank="zero"),
        field(context, "ny.source_documents.it203x_2025_fill_in.page_2.field_11", type="money", blank="zero"),
        field(context, "ny.source_documents.it203x_2025_fill_in.page_2.field_13", type="money", blank="zero"),
        field(context, "ny.source_documents.it203x_2025_fill_in.page_2.field_15", type="money", blank="zero"),
        field(context, "ny.source_documents.it203x_2025_fill_in.page_2.field_17", type="money", blank="zero"),
        field(context, "ny.source_documents.it203x_2025_fill_in.page_2.field_20", type="money", blank="zero"),
        field(context, "ny.source_documents.it203x_2025_fill_in.page_2.field_23", type="money", blank="zero"),
        field(context, "ny.source_documents.it203x_2025_fill_in.page_2.field_25", type="money", blank="zero"),
        field(context, "ny.source_documents.it203x_2025_fill_in.page_2.field_28", type="money", blank="zero"),
        field(context, "ny.source_documents.it203x_2025_fill_in.page_2.field_30", type="money", blank="zero"),
        field(context, "ny.source_documents.it203x_2025_fill_in.page_2.field_32", type="money", blank="zero"),
        field(context, "ny.source_documents.it203x_2025_fill_in.page_2.field_35", type="money", blank="zero"),
    ]
    return value(sum(lines), evidence=[embedded("17 Add lines 1 through 11 and 13 through 16")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_2.field_38", type="text", mode="user_entry")
def page_2_federal_adjustments_to_income_description(context):
    val = fact(
        context,
        "federal_adjustments_to_income_description",
        type="text",
        label="Total federal adjustments to income Identify",
    )
    if val is None:
        return no_value(evidence=[embedded("Identify:")])
    return value(val, evidence=[embedded("Identify:")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_2.field_39", type="money", mode="user_entry")
def page_2_federal_adjustments_to_income_federal_amount(context):
    val = fact(
        context,
        "total_federal_adjustments_to_income.federal",
        type="money",
        label="Total federal adjustments to income - Federal amount",
    )
    if val is None:
        return no_value(evidence=[embedded("Identify:")])
    return value(val, evidence=[embedded("Identify:")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_2.field_40", type="money", mode="user_entry")
def page_2_federal_adjustments_to_income_nys_amount(context):
    val = fact(
        context,
        "total_federal_adjustments_to_income.nys",
        type="money",
        label="Total federal adjustments to income - New York State amount",
    )
    if val is None:
        return no_value(evidence=[embedded("Identify:")])
    return value(val, evidence=[embedded("Identify:")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_2.field_41", type="money", mode="calculated", provides="federal_adjusted_gross_income_federal_amount")
def page_2_federal_adjusted_gross_income_federal_amount(context):
    line_17 = field(context, "ny.source_documents.it203x_2025_fill_in.page_2.field_36", type="money", blank="zero")
    line_18 = field(context, "ny.source_documents.it203x_2025_fill_in.page_2.field_39", type="money", blank="zero")
    return value(line_17 - line_18, evidence=[embedded("19 Federal adjusted gross income (subtract line 18 from line 17) 19")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_2.field_42", type="money", mode="calculated", provides="federal_adjusted_gross_income_nys_amount")
def page_2_federal_adjusted_gross_income_nys_amount(context):
    line_17 = field(context, "ny.source_documents.it203x_2025_fill_in.page_2.field_37", type="money", blank="zero")
    line_18 = field(context, "ny.source_documents.it203x_2025_fill_in.page_2.field_40", type="money", blank="zero")
    return value(line_17 - line_18, evidence=[embedded("19 Federal adjusted gross income (subtract line 18 from line 17) 19")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_2.field_43", type="money", mode="user_entry")
def page_2_interest_income_non_ny_state_local_bonds_federal_amount(context):
    val = fact(
        context,
        "interest_income_non_ny_state_local_bonds_federal_amount",
        type="money",
        label="Interest income on state and local bonds and obligations (but not those of New York State or its localities) - Federal amount",
    )
    if val is None:
        return no_value(evidence=[embedded("(but not those of New\u202fYork\u202fState or its localities) 20")])
    return value(val, evidence=[embedded("(but not those of New\u202fYork\u202fState or its localities) 20")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_2.field_44", type="money", mode="user_entry")
def page_2_interest_income_non_ny_state_local_bonds_nys_amount(context):
    val = fact(
        context,
        "interest_income_non_ny_state_local_bonds_nys_amount",
        type="money",
        label="Interest income on state and local bonds and obligations (but not those of New York State or its localities) - New York State amount",
    )
    if val is None:
        return no_value(evidence=[embedded("(but not those of New\u202fYork\u202fState or its localities) 20")])
    return value(val, evidence=[embedded("(but not those of New\u202fYork\u202fState or its localities) 20")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_2.field_45", type="money", mode="user_entry")
def page_2_public_employee_414h_retirement_contributions_federal_amount(context):
    val = fact(
        context,
        "public_employee_414h_retirement_contributions.federal",
        type="money",
        label="Public employee 414(h) retirement contributions - Federal amount",
    )
    if val is None:
        return no_value(evidence=[embedded("21  Public employee 414(h) retirement contributions ...........  21")])
    return value(val, evidence=[embedded("21  Public employee 414(h) retirement contributions ...........  21")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_2.field_46", type="money", mode="user_entry")
def page_2_public_employee_414h_retirement_contributions_nys_amount(context):
    val = fact(
        context,
        "public_employee_414h_retirement_contributions.nys",
        type="money",
        label="Public employee 414(h) retirement contributions - New York State amount",
    )
    if val is None:
        return no_value(evidence=[embedded("21  Public employee 414(h) retirement contributions ...........")])
    return value(val, evidence=[embedded("21  Public employee 414(h) retirement contributions ...........")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_2.field_47", type="money", mode="copied")
def page_2_other_additions_federal_amount(context):
    val = semantic_value(context, "total_additions", type="money")
    if val is None:
        return no_value(evidence=[embedded("22  Other (Form IT-225, line 9)..................................................  22")])
    return value(val, evidence=[embedded("22  Other (Form IT-225, line 9)..................................................  22")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_2.field_48", type="money", mode="copied")
def page_2_other_additions_nys_amount(context):
    val = semantic_value(context, "total_additions", type="money")
    if val is None:
        val = fact(
            context,
            "other_additions_nys_amount",
            type="money",
            label="Other (Form IT-225, line 9) - New York State amount",
        )
    if val is None:
        return no_value(evidence=[embedded("22  Other (Form IT-225, line 9)..................................................")])
    return value(val, evidence=[embedded("22  Other (Form IT-225, line 9)..................................................")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_2.field_49", type="money", mode="calculated", provides="total_income_and_additions_federal_amount")
def page_2_total_income_and_additions_federal_amount(context):
    lines = [
        field(context, "ny.source_documents.it203x_2025_fill_in.page_2.field_41", type="money", blank="zero"),
        field(context, "ny.source_documents.it203x_2025_fill_in.page_2.field_43", type="money", blank="zero"),
        field(context, "ny.source_documents.it203x_2025_fill_in.page_2.field_45", type="money", blank="zero"),
        field(context, "ny.source_documents.it203x_2025_fill_in.page_2.field_47", type="money", blank="zero"),
    ]
    return value(sum(lines), evidence=[embedded("23 Add lines 19 through 22 ..................................................  23")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_2.field_50", type="money", mode="calculated", provides="total_income_and_additions_nys_amount")
def page_2_total_income_and_additions_nys_amount(context):
    lines = [
        field(context, "ny.source_documents.it203x_2025_fill_in.page_2.field_42", type="money", blank="zero"),
        field(context, "ny.source_documents.it203x_2025_fill_in.page_2.field_44", type="money", blank="zero"),
        field(context, "ny.source_documents.it203x_2025_fill_in.page_2.field_46", type="money", blank="zero"),
        field(context, "ny.source_documents.it203x_2025_fill_in.page_2.field_48", type="money", blank="zero"),
    ]
    return value(sum(lines), evidence=[embedded("23 Add lines 19 through 22 ..................................................")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_2.field_51", type="money", mode="copied")
def page_2_taxable_refunds_credits_offsets_subtraction_federal_amount(context):
    val = fact(
        context,
        "taxable_refunds_credits_offsets_subtraction_federal_amount",
        type="money",
        label="Taxable refunds, credits, or offsets of state and local income taxes (from line 4) - Federal amount",
    )
    if val is None:
        return no_value(evidence=[embedded("local income taxes (from line 4) ....................................  24")])
    return value(val, evidence=[embedded("local income taxes (from line 4) ....................................  24")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_2.field_52", type="money", mode="copied")
def page_2_taxable_refunds_credits_offsets_subtraction_nys_amount(context):
    val = fact(
        context,
        "taxable_refunds_credits_offsets_subtraction_nys_amount",
        type="money",
        label="Taxable refunds, credits, or offsets of state and local income taxes (from line 4) - New York State amount",
    )
    if val is None:
        return no_value(evidence=[embedded("local income taxes (from line 4) ....................................")])
    return value(val, evidence=[embedded("local income taxes (from line 4) ....................................")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_2.field_53", type="money", mode="user_entry")
def page_2_pensions_nys_local_federal_governments_federal_amount(context):
    val = fact(
        context,
        "pensions_nys_local_federal_governments_federal_amount",
        type="money",
        label="Pensions of NYS and local governments and the federal government - Federal amount",
    )
    if val is None:
        return no_value(evidence=[embedded("federal government...................................................... 25")])
    return value(val, evidence=[embedded("federal government...................................................... 25")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_2.field_54", type="money", mode="user_entry")
def page_2_pensions_nys_local_federal_governments_nys_amount(context):
    val = fact(
        context,
        "pensions_nys_local_federal_governments_nys_amount",
        type="money",
        label="Pensions of NYS and local governments and the federal government - New York State amount",
    )
    if val is None:
        return no_value(evidence=[embedded("federal government......................................................")])
    return value(val, evidence=[embedded("federal government......................................................")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_2.field_55", type="money", mode="copied")
def page_2_taxable_social_security_benefits_subtraction_federal_amount(context):
    val = fact(
        context,
        "taxable_social_security_benefits_subtraction_federal_amount",
        type="money",
        label="Taxable amount of Social Security benefits (from line 15) - Federal amount",
    )
    if val is None:
        return no_value(evidence=[embedded("Taxable amount of Social Security benefits (from line 15)")])
    return value(val, evidence=[embedded("Taxable amount of Social Security benefits (from line 15)")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_2.field_56", type="money", mode="copied")
def page_2_taxable_social_security_benefits_subtraction_nys_amount(context):
    val = fact(
        context,
        "taxable_social_security_benefits_subtraction_nys_amount",
        type="money",
        label="Taxable amount of Social Security benefits (from line 15) - New York State amount",
    )
    if val is None:
        return no_value(evidence=[embedded("Taxable amount of Social Security benefits (from line 15)")])
    return value(val, evidence=[embedded("Taxable amount of Social Security benefits (from line 15)")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_2.field_57", type="money", mode="user_entry")
def page_2_interest_income_us_government_bonds_federal_amount(context):
    val = fact(
        context,
        "interest_income_us_government_bonds.federal",
        type="money",
        label="Interest income on U.S. government bonds - Federal amount",
    )
    if val is None:
        return no_value(evidence=[embedded("Interest income on U.S. government bonds")])
    return value(val, evidence=[embedded("Interest income on U.S. government bonds")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_2.field_58", type="money", mode="user_entry")
def page_2_interest_income_us_government_bonds_nys_amount(context):
    val = fact(
        context,
        "interest_income_us_government_bonds.nys",
        type="money",
        label="Interest income on U.S. government bonds - New York State amount",
    )
    if val is None:
        return no_value(evidence=[embedded("Interest income on U.S. government bonds")])
    return value(val, evidence=[embedded("Interest income on U.S. government bonds")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_2.field_59", type="money", mode="user_entry")
def page_2_pension_and_annuity_income_exclusion_federal_amount(context):
    val = fact(
        context,
        "pension_and_annuity_income_exclusion.federal",
        type="money",
        label="Pension and annuity income exclusion - Federal amount",
    )
    if val is None:
        return no_value(evidence=[embedded("Pension and annuity income exclusion")])
    return value(val, evidence=[embedded("Pension and annuity income exclusion")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_2.field_60", type="money", mode="user_entry")
def page_2_pension_and_annuity_income_exclusion_nys_amount(context):
    val = fact(
        context,
        "pension_and_annuity_income_exclusion.nys",
        type="money",
        label="Pension and annuity income exclusion - New York State amount",
    )
    if val is None:
        return no_value(evidence=[embedded("Pension and annuity income exclusion")])
    return value(val, evidence=[embedded("Pension and annuity income exclusion")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_2.field_61", type="money", mode="copied")
def page_2_other_subtractions_federal_amount(context):
    val = semantic_value(context, "other_subtractions", type="money")
    if val is None:
        return no_value(evidence=[embedded("Other (Form IT-225, line 18)")])
    return value(val, evidence=[embedded("Other (Form IT-225, line 18)")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_2.field_62", type="money", mode="copied")
def page_2_other_subtractions_nys_amount(context):
    val = semantic_value(context, "other_subtractions", type="money")
    if val is None:
        val = fact(
            context,
            "other_subtractions_nys_amount",
            type="money",
            label="Other (Form IT-225, line 18) - New York State amount",
        )
    if val is None:
        return no_value(evidence=[embedded("Other (Form IT-225, line 18)")])
    return value(val, evidence=[embedded("Other (Form IT-225, line 18)")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_2.field_63", type="money", mode="calculated", provides="total_subtractions_federal_amount")
def page_2_total_subtractions_federal_amount(context):
    lines = [
        field(context, "ny.source_documents.it203x_2025_fill_in.page_2.field_51", type="money", blank="zero"),
        field(context, "ny.source_documents.it203x_2025_fill_in.page_2.field_53", type="money", blank="zero"),
        field(context, "ny.source_documents.it203x_2025_fill_in.page_2.field_55", type="money", blank="zero"),
        field(context, "ny.source_documents.it203x_2025_fill_in.page_2.field_57", type="money", blank="zero"),
        field(context, "ny.source_documents.it203x_2025_fill_in.page_2.field_59", type="money", blank="zero"),
        field(context, "ny.source_documents.it203x_2025_fill_in.page_2.field_61", type="money", blank="zero"),
    ]
    return value(sum(lines), evidence=[embedded("Add lines 24 through 29")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_2.field_64", type="money", mode="calculated", provides="total_subtractions_nys_amount")
def page_2_total_subtractions_nys_amount(context):
    lines = [
        field(context, "ny.source_documents.it203x_2025_fill_in.page_2.field_52", type="money", blank="zero"),
        field(context, "ny.source_documents.it203x_2025_fill_in.page_2.field_54", type="money", blank="zero"),
        field(context, "ny.source_documents.it203x_2025_fill_in.page_2.field_56", type="money", blank="zero"),
        field(context, "ny.source_documents.it203x_2025_fill_in.page_2.field_58", type="money", blank="zero"),
        field(context, "ny.source_documents.it203x_2025_fill_in.page_2.field_60", type="money", blank="zero"),
        field(context, "ny.source_documents.it203x_2025_fill_in.page_2.field_62", type="money", blank="zero"),
    ]
    return value(sum(lines), evidence=[embedded("Add lines 24 through 29")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_2.field_65", type="money", mode="calculated", provides="new_york_adjusted_gross_income_federal_amount")
def page_2_new_york_adjusted_gross_income_federal_amount(context):
    line_23 = field(context, "ny.source_documents.it203x_2025_fill_in.page_2.field_49", type="money", blank="zero")
    line_30 = field(context, "ny.source_documents.it203x_2025_fill_in.page_2.field_63", type="money", blank="zero")
    return value(line_23 - line_30, evidence=[embedded("31 New York adjusted gross income (subtract line 30 from line 23)")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_2.field_66", type="money", mode="calculated", provides="new_york_adjusted_gross_income_nys_amount")
def page_2_new_york_adjusted_gross_income_nys_amount(context):
    line_23 = field(context, "ny.source_documents.it203x_2025_fill_in.page_2.field_50", type="money", blank="zero")
    line_30 = field(context, "ny.source_documents.it203x_2025_fill_in.page_2.field_64", type="money", blank="zero")
    return value(line_23 - line_30, evidence=[embedded("31 New York adjusted gross income (subtract line 30 from line 23)")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_2.field_67", type="money", mode="copied")
def page_2_enter_amount_from_line_31_federal(context):
    val = field(context, "ny.source_documents.it203x_2025_fill_in.page_2.field_65", type="money")
    if val is None:
        return no_value(evidence=[embedded("32 Enter the amount from line 31, Federal amount column 32")])
    return value(val, evidence=[embedded("32 Enter the amount from line 31, Federal amount column 32")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_3.field_1", type="text", mode="copied")
def page_3_names_as_shown_on_page_1(context):
    val = fact(context, "taxpayer_names", type="text", label="Names as shown on page 1")
    if val is None:
        return no_value(evidence=[embedded("Names as shown on page 1")])
    return value(val, evidence=[embedded("Names as shown on page 1")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_3.field_2", type="text", mode="copied")
def page_3_taxpayer_ssn(context):
    val = fact(context, "taxpayer_ssn", type="text", label="Your Social Security number")
    if val is None:
        return no_value(evidence=[embedded("Your Social Security number")])
    return value(val, evidence=[embedded("Your Social Security number")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_3.field_3", type="choice", mode="choice")
def page_3_deduction_type_standard(context):
    selected = choice(
        context,
        "deduction_type",
        label="Enter your standard deduction (from table below) or your itemized deduction (from Form IT-196). Mark an X in the appropriate box",
        options={
            "itemized": "Itemized",
            "standard": "Standard",
        },
    )
    evidence_text = embedded("Standard - or -")
    if selected == "standard":
        return value("standard", evidence=[evidence_text])
    return no_value(evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_3.field_4", type="choice", mode="choice")
def page_3_deduction_type_itemized(context):
    selected = choice(
        context,
        "deduction_type",
        label="Enter your standard deduction (from table below) or your itemized deduction (from Form IT-196). Mark an X in the appropriate box",
        options={
            "itemized": "Itemized",
            "standard": "Standard",
        },
    )
    evidence_text = embedded("Itemized .................. 33")
    if selected == "itemized":
        return value("itemized", evidence=[evidence_text])
    return no_value(evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_3.field_5", type="money", mode="calculated", provides="standard_or_itemized_deduction_amount")
def page_3_standard_or_itemized_deduction_amount(context):
    evidence_text = embedded("33 Enter your standard deduction (from table below) or your itemized deduction (from Form IT-196).")
    instr = instruction(
        "ny.source_documents.it203xi_2025.section_0008",
        "If you are claiming the standard deduction on your amended\nreturn, enter the appropriate amount for your filing status from\nthe table on page 3 of Form IT-203-X.",
    )
    f28 = field(context, "ny.source_documents.it203x_2025_fill_in.page_1.field_28", type="choice")
    f29 = field(context, "ny.source_documents.it203x_2025_fill_in.page_1.field_29", type="choice")
    f30 = field(context, "ny.source_documents.it203x_2025_fill_in.page_1.field_30", type="choice")
    f31 = field(context, "ny.source_documents.it203x_2025_fill_in.page_1.field_31", type="choice")
    f32 = field(context, "ny.source_documents.it203x_2025_fill_in.page_1.field_32", type="choice")

    if f28 == "single":
        status_key = "single"
    elif f29 == "married_filing_jointly":
        status_key = "married_filing_jointly"
    elif f30 == "married_filing_separately":
        status_key = "married_filing_separately"
    elif f31 == "head_of_household":
        status_key = "head_of_household"
    elif f32 == "qualifying_surviving_spouse":
        status_key = "qualifying_surviving_spouse"
    else:
        status_key = None

    std_ded = None
    if status_key is not None:
        claimed_dep = field(context, "ny.source_documents.it203x_2025_fill_in.page_1.field_35", type="choice") == "yes"
        std_ded = lookup(
            context,
            "ny.formit203x.standard_deduction",
            keys=[status_key, boolean(claimed_dep)],
            type="money",
            column="standard_deduction",
        )

    itemized_amt = semantic_value(context, "new_york_state_itemized_deduction", type="money")
    ded_choice = choice(
        context,
        "deduction_type",
        label="Deduction type",
        options={"standard": "Standard", "itemized": "Itemized"},
    )
    if ded_choice == "standard":
        if std_ded is None:
            return no_value(evidence=[evidence_text, instr])
        return value(std_ded, evidence=[evidence_text, instr])
    if ded_choice == "itemized":
        if itemized_amt is not None:
            if status_key != "married_filing_separately" and std_ded is not None and std_ded > itemized_amt:
                return value(std_ded, evidence=[evidence_text, instr])
            return value(itemized_amt, evidence=[evidence_text])
        if std_ded is not None:
            return value(std_ded, evidence=[evidence_text, instr])
        return no_value(evidence=[evidence_text])

    if itemized_amt is not None and std_ded is not None:
        return value(max(std_ded, itemized_amt), evidence=[evidence_text, instr])
    if itemized_amt is not None:
        return value(itemized_amt, evidence=[evidence_text])
    if std_ded is None:
        return no_value(evidence=[evidence_text, instr])
    return value(std_ded, evidence=[evidence_text, instr])

@field_rule(target='ny.source_documents.it203x_2025_fill_in.page_3.field_6', type='money', mode='calculated', provides='adjusted_gross_income_less_deductions')
def page_3_line_34_adjusted_gross_income_less_deductions(context):
    line_32 = field(context, 'ny.source_documents.it203x_2025_fill_in.page_2.field_67', type='money')
    line_33 = field(context, 'ny.source_documents.it203x_2025_fill_in.page_3.field_5', type='money')
    evidence_text = embedded('34 Subtract line 33 from line 32 (if line 33 is more than line 32, enter 0)')
    if line_32 is None or line_33 is None:
        return no_value(evidence=[evidence_text])
    if line_33 >= line_32:
        return value(dollars(0), evidence=[evidence_text])
    return value(line_32 - line_33, evidence=[evidence_text])

@field_rule(target='ny.source_documents.it203x_2025_fill_in.page_3.field_7', type='money', mode='calculated', provides='it203x_dependent_exemption_amount')
def page_3_line_35_dependent_exemption_amount(context):
    evidence_text = embedded('35 Dependent exemption amount (multiply the number of dependents listed in item I by 1,000)')
    count = 0
    if field(context, 'ny.source_documents.it203x_2025_fill_in.page_1.field_55', type='text') is not None or field(context, 'ny.source_documents.it203x_2025_fill_in.page_1.field_58', type='text') is not None:
        count = count + 1
    if field(context, 'ny.source_documents.it203x_2025_fill_in.page_1.field_60', type='text') is not None or field(context, 'ny.source_documents.it203x_2025_fill_in.page_1.field_63', type='text') is not None:
        count = count + 1
    if field(context, 'ny.source_documents.it203x_2025_fill_in.page_1.field_65', type='text') is not None or field(context, 'ny.source_documents.it203x_2025_fill_in.page_1.field_68', type='text') is not None:
        count = count + 1
    if field(context, 'ny.source_documents.it203x_2025_fill_in.page_1.field_70', type='text') is not None or field(context, 'ny.source_documents.it203x_2025_fill_in.page_1.field_73', type='text') is not None:
        count = count + 1
    if field(context, 'ny.source_documents.it203x_2025_fill_in.page_1.field_75', type='text') is not None or field(context, 'ny.source_documents.it203x_2025_fill_in.page_1.field_78', type='text') is not None:
        count = count + 1
    if field(context, 'ny.source_documents.it203x_2025_fill_in.page_1.field_80', type='text') is not None or field(context, 'ny.source_documents.it203x_2025_fill_in.page_1.field_83', type='text') is not None:
        count = count + 1
    dep_fact = fact(context, "dependents_count", type="whole_number", label="Number of dependents")
    if dep_fact is not None and dep_fact > count:
        count = dep_fact
    if count == 0:
        return no_value(evidence=[evidence_text])
    return value(count * dollars(1000), evidence=[evidence_text])

@field_rule(target='ny.source_documents.it203x_2025_fill_in.page_3.field_8', type='money', mode='calculated', provides='it203x_new_york_taxable_income')
def page_3_line_36_new_york_taxable_income(context):
    line_34 = field(context, 'ny.source_documents.it203x_2025_fill_in.page_3.field_6', type='money')
    line_35 = field(context, 'ny.source_documents.it203x_2025_fill_in.page_3.field_7', type='money', blank='zero')
    evidence_text = embedded('36 New York taxable income (subtract line 35 from line 34)')
    if line_34 is None:
        return no_value(evidence=[evidence_text])
    diff = line_34 - line_35
    if diff < dollars(0):
        return value(dollars(0), evidence=[evidence_text])
    return value(diff, evidence=[evidence_text])

@field_rule(target='ny.source_documents.it203x_2025_fill_in.page_4.field_1', type='text', mode='copied')
def page_4_taxpayer_ssn(context):
    val = fact(context, 'taxpayer_ssn', type='text', label='Your Social Security number')
    if val is None:
        return no_value(evidence=[embedded('Enter your Social Security number')])
    return value(val, evidence=[embedded('Enter your Social Security number')])

@field_rule(target='ny.source_documents.it203x_2025_fill_in.page_4.field_2', type='money', mode='copied')
def page_4_line_37_new_york_taxable_income(context):
    val = field(context, 'ny.source_documents.it203x_2025_fill_in.page_3.field_8', type='money')
    evidence_text = embedded('37 New York taxable income (from line 36 on page 3)....................................................................... 37')
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_4.field_3", type="money", mode="calculated", provides="new_york_state_tax_on_taxable_income")
def page_4_line_38_new_york_state_tax_on_taxable_income(context):
    evidence_text = embedded("38 New York State tax on line 37 amount")
    line_37 = field(context, "ny.source_documents.it203x_2025_fill_in.page_4.field_2", type="money")
    if line_37 is None:
        return no_value(evidence=[evidence_text])
    if line_37 <= dollars(0):
        return value(dollars(0), evidence=[evidence_text])
    tax = fact(
        context,
        "tax_from_it203_instructions",
        type="money",
        label="New York State tax from Form IT-203 instructions tax table or tax rate schedule",
        description="Tax on line 37 amount from the New York State tax rate schedules or tax table in Form IT-203 instructions",
    )
    if tax is not None:
        return value(max(dollars(0), tax), evidence=[evidence_text])
    is_mfj = (
        field(context, "ny.source_documents.it203x_2025_fill_in.page_1.field_29", type="choice") == "married_filing_jointly"
        or field(context, "ny.source_documents.it203x_2025_fill_in.page_1.field_32", type="choice") == "qualifying_surviving_spouse"
    )
    is_hoh = field(context, "ny.source_documents.it203x_2025_fill_in.page_1.field_31", type="choice") == "head_of_household"
    if is_mfj:
        if line_37 <= dollars(17150):
            computed = round_dollars(line_37 * 0.04)
        elif line_37 <= dollars(23600):
            computed = dollars(686) + round_dollars((line_37 - dollars(17150)) * 0.045)
        elif line_37 <= dollars(27900):
            computed = dollars(976) + round_dollars((line_37 - dollars(23600)) * 0.0525)
        elif line_37 <= dollars(161550):
            computed = dollars(1202) + round_dollars((line_37 - dollars(27900)) * 0.055)
        elif line_37 <= dollars(323200):
            computed = dollars(8553) + round_dollars((line_37 - dollars(161550)) * 0.06)
        elif line_37 <= dollars(2155350):
            computed = dollars(18252) + round_dollars((line_37 - dollars(323200)) * 0.0685)
        elif line_37 <= dollars(5000000):
            computed = dollars(143754) + round_dollars((line_37 - dollars(2155350)) * 0.0965)
        elif line_37 <= dollars(25000000):
            computed = dollars(418263) + round_dollars((line_37 - dollars(5000000)) * 0.103)
        else:
            computed = dollars(2478263) + round_dollars((line_37 - dollars(25000000)) * 0.109)
    elif is_hoh:
        if line_37 <= dollars(12800):
            computed = round_dollars(line_37 * 0.04)
        elif line_37 <= dollars(17650):
            computed = dollars(512) + round_dollars((line_37 - dollars(12800)) * 0.045)
        elif line_37 <= dollars(20900):
            computed = dollars(730) + round_dollars((line_37 - dollars(17650)) * 0.0525)
        elif line_37 <= dollars(107650):
            computed = dollars(901) + round_dollars((line_37 - dollars(20900)) * 0.055)
        elif line_37 <= dollars(269300):
            computed = dollars(5672) + round_dollars((line_37 - dollars(107650)) * 0.06)
        elif line_37 <= dollars(1616450):
            computed = dollars(15371) + round_dollars((line_37 - dollars(269300)) * 0.0685)
        elif line_37 <= dollars(5000000):
            computed = dollars(107651) + round_dollars((line_37 - dollars(1616450)) * 0.0965)
        elif line_37 <= dollars(25000000):
            computed = dollars(434163) + round_dollars((line_37 - dollars(5000000)) * 0.103)
        else:
            computed = dollars(2494163) + round_dollars((line_37 - dollars(25000000)) * 0.109)
    else:
        if line_37 <= dollars(8500):
            computed = round_dollars(line_37 * 0.04)
        elif line_37 <= dollars(11700):
            computed = dollars(340) + round_dollars((line_37 - dollars(8500)) * 0.045)
        elif line_37 <= dollars(13900):
            computed = dollars(484) + round_dollars((line_37 - dollars(11700)) * 0.0525)
        elif line_37 <= dollars(80650):
            computed = dollars(600) + round_dollars((line_37 - dollars(13900)) * 0.055)
        elif line_37 <= dollars(215400):
            computed = dollars(4271) + round_dollars((line_37 - dollars(80650)) * 0.06)
        elif line_37 <= dollars(1077550):
            computed = dollars(12356) + round_dollars((line_37 - dollars(215400)) * 0.0685)
        elif line_37 <= dollars(5000000):
            computed = dollars(71413) + round_dollars((line_37 - dollars(1077550)) * 0.0965)
        elif line_37 <= dollars(25000000):
            computed = dollars(449929) + round_dollars((line_37 - dollars(5000000)) * 0.103)
        else:
            computed = dollars(2509929) + round_dollars((line_37 - dollars(25000000)) * 0.109)
    ny_agi = field(context, "ny.source_documents.it203x_2025_fill_in.page_2.field_65", type="money")
    if ny_agi is not None and ny_agi > dollars(107650):
        if ny_agi > dollars(25000000):
            computed = round_dollars(line_37 * 0.109)
        elif is_mfj:
            if line_37 <= dollars(161550):
                if ny_agi >= dollars(157650):
                    computed = round_dollars(line_37 * 0.055)
                else:
                    r_rec = round_rate((ny_agi - dollars(107650)) / dollars(50000), 4)
                    computed = round_dollars(computed + max(dollars(0), round_dollars(line_37 * 0.055) - computed) * r_rec)
            elif line_37 <= dollars(323200):
                r_rec = round_rate(min(max(dollars(0), ny_agi - dollars(161550)), dollars(50000)) / dollars(50000), 4)
                computed = round_dollars(computed + dollars(333) + dollars(807) * r_rec)
            elif line_37 <= dollars(2155350):
                r_rec = round_rate(min(max(dollars(0), ny_agi - dollars(323200)), dollars(50000)) / dollars(50000), 4)
                computed = round_dollars(computed + dollars(1140) + dollars(2747) * r_rec)
            elif line_37 <= dollars(5000000):
                r_rec = round_rate(min(max(dollars(0), ny_agi - dollars(2155350)), dollars(50000)) / dollars(50000), 4)
                computed = round_dollars(computed + dollars(3887) + dollars(60350) * r_rec)
            else:
                r_rec = round_rate(min(max(dollars(0), ny_agi - dollars(5000000)), dollars(50000)) / dollars(50000), 4)
                computed = round_dollars(computed + dollars(64237) + dollars(32500) * r_rec)
        elif is_hoh:
            if line_37 <= dollars(269300):
                if ny_agi >= dollars(157650):
                    computed = round_dollars(line_37 * 0.06)
                else:
                    r_rec = round_rate((ny_agi - dollars(107650)) / dollars(50000), 4)
                    computed = round_dollars(computed + max(dollars(0), round_dollars(line_37 * 0.06) - computed) * r_rec)
            elif line_37 <= dollars(1616450):
                r_rec = round_rate(min(max(dollars(0), ny_agi - dollars(269300)), dollars(50000)) / dollars(50000), 4)
                computed = round_dollars(computed + dollars(787) + dollars(2289) * r_rec)
            elif line_37 <= dollars(5000000):
                r_rec = round_rate(min(max(dollars(0), ny_agi - dollars(1616450)), dollars(50000)) / dollars(50000), 4)
                computed = round_dollars(computed + dollars(3076) + dollars(45261) * r_rec)
            else:
                r_rec = round_rate(min(max(dollars(0), ny_agi - dollars(5000000)), dollars(50000)) / dollars(50000), 4)
                computed = round_dollars(computed + dollars(48337) + dollars(32500) * r_rec)
        else:
            if line_37 <= dollars(215400):
                if ny_agi >= dollars(157650):
                    computed = round_dollars(line_37 * 0.06)
                else:
                    r_rec = round_rate((ny_agi - dollars(107650)) / dollars(50000), 4)
                    computed = round_dollars(computed + max(dollars(0), round_dollars(line_37 * 0.06) - computed) * r_rec)
            elif line_37 <= dollars(1077550):
                r_rec = round_rate(min(max(dollars(0), ny_agi - dollars(215400)), dollars(50000)) / dollars(50000), 4)
                computed = round_dollars(computed + dollars(568) + dollars(1831) * r_rec)
            elif line_37 <= dollars(5000000):
                r_rec = round_rate(min(max(dollars(0), ny_agi - dollars(1077550)), dollars(50000)) / dollars(50000), 4)
                computed = round_dollars(computed + dollars(2399) + dollars(30172) * r_rec)
            else:
                r_rec = round_rate(min(max(dollars(0), ny_agi - dollars(5000000)), dollars(50000)) / dollars(50000), 4)
                computed = round_dollars(computed + dollars(32571) + dollars(32500) * r_rec)
    return value(computed, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_4.field_4", type="money", mode="calculated", provides="new_york_state_household_credit")
def page_4_line_39_new_york_state_household_credit(context):
    evidence_text = embedded("39 New York State household credit")
    claimed_as_dep = field(context, "ny.source_documents.it203x_2025_fill_in.page_1.field_35", type="choice") == "yes"
    if claimed_as_dep:
        return value(dollars(0), evidence=[evidence_text])
    credit = fact(
        context,
        "household_credit_from_it203_instructions",
        type="money",
        label="New York State household credit from Form IT-203 instructions",
        description="Household credit amount from the table in Form IT-203 instructions",
    )
    if credit is not None:
        return value(max(dollars(0), credit), evidence=[evidence_text])
    fagi = field(context, "ny.source_documents.it203x_2025_fill_in.page_2.field_41", type="money")
    if fagi is None:
        return no_value(evidence=[evidence_text])
    is_single = field(context, "ny.source_documents.it203x_2025_fill_in.page_1.field_28", type="choice") == "single"
    is_mfj = field(context, "ny.source_documents.it203x_2025_fill_in.page_1.field_29", type="choice") == "married_filing_jointly"
    is_mfs = field(context, "ny.source_documents.it203x_2025_fill_in.page_1.field_30", type="choice") == "married_filing_separately"
    dep_amt = field(context, "ny.source_documents.it203x_2025_fill_in.page_3.field_7", type="money", blank="zero")
    deps = whole_number(dep_amt / dollars(1000)) if dep_amt > dollars(0) else 0
    if is_single:
        if fagi <= dollars(5000):
            return value(dollars(75), evidence=[evidence_text])
        if fagi <= dollars(6000):
            return value(dollars(60), evidence=[evidence_text])
        if fagi <= dollars(7000):
            return value(dollars(50), evidence=[evidence_text])
        if fagi <= dollars(20000):
            return value(dollars(45), evidence=[evidence_text])
        if fagi <= dollars(25000):
            return value(dollars(40), evidence=[evidence_text])
        if fagi <= dollars(28000):
            return value(dollars(20), evidence=[evidence_text])
        return value(dollars(0), evidence=[evidence_text])
    if is_mfs:
        comb = fact(context, "combined_federal_agi_both_spouses", type="money", label="Combined federal adjusted gross income from both spouses' returns")
        mfs_fagi = comb if comb is not None else fagi
        if mfs_fagi > dollars(32000):
            return value(dollars(0), evidence=[evidence_text])
        sp_deps = fact(context, "spouse_dependents_count", type="whole_number", label="Number of dependents claimed on spouse's separate return") or 0
        tot_p = 2 + deps + sp_deps
        if mfs_fagi <= dollars(5000):
            hc = dollars(45) + dollars(7.5) * (tot_p - 1)
        elif mfs_fagi <= dollars(6000):
            hc = dollars(37.5) + dollars(7.5) * (tot_p - 1)
        elif mfs_fagi <= dollars(7000):
            hc = dollars(32.5) + dollars(7.5) * (tot_p - 1)
        elif mfs_fagi <= dollars(20000):
            hc = dollars(30) + dollars(7.5) * (tot_p - 1)
        elif mfs_fagi <= dollars(22000):
            hc = dollars(30) + dollars(5) * (tot_p - 1)
        elif mfs_fagi <= dollars(25000):
            hc = dollars(25) + dollars(5) * (tot_p - 1)
        elif mfs_fagi <= dollars(28000):
            hc = dollars(20) + dollars(2.5) * (tot_p - 1)
        else:
            hc = dollars(10) + dollars(2.5) * (tot_p - 1)
        return value(round_dollars(hc), evidence=[evidence_text])
    if fagi > dollars(32000):
        return value(dollars(0), evidence=[evidence_text])
    extra_p = (1 if is_mfj else 0) + deps
    if fagi <= dollars(5000):
        hc = dollars(90) + dollars(15) * extra_p
    elif fagi <= dollars(6000):
        hc = dollars(75) + dollars(15) * extra_p
    elif fagi <= dollars(7000):
        hc = dollars(65) + dollars(15) * extra_p
    elif fagi <= dollars(20000):
        hc = dollars(60) + dollars(15) * extra_p
    elif fagi <= dollars(22000):
        hc = dollars(60) + dollars(10) * extra_p
    elif fagi <= dollars(25000):
        hc = dollars(50) + dollars(10) * extra_p
    elif fagi <= dollars(28000):
        hc = dollars(40) + dollars(5) * extra_p
    else:
        hc = dollars(20) + dollars(5) * extra_p
    return value(hc, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_4.field_5", type="money", mode="calculated", provides="it203x_tax_less_household_credit")
def page_4_line_40_tax_less_household_credit(context):
    evidence_text = embedded("40 Subtract line 39 from line 38 (if line 39 is more than line 38, enter 0)")
    line_38 = field(context, "ny.source_documents.it203x_2025_fill_in.page_4.field_3", type="money")
    line_39 = field(context, "ny.source_documents.it203x_2025_fill_in.page_4.field_4", type="money", blank="zero")
    if line_38 is None:
        return no_value(evidence=[evidence_text])
    if line_39 >= line_38:
        return value(dollars(0), evidence=[evidence_text])
    return value(line_38 - line_39, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_4.field_6", type="money", mode="user_entry")
def page_4_line_41_new_york_state_child_and_dependent_care_credit(context):
    evidence_text = embedded("41 New York State child and dependent care credit")
    val = fact(
        context,
        "new_york_state_child_and_dependent_care_credit",
        type="money",
        label="41 New York State child and dependent care credit",
    )
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_4.field_7", type="money", mode="calculated", provides="tax_less_child_and_dependent_care_credit")
def page_4_line_42_tax_less_child_and_dependent_care_credit(context):
    evidence_text = embedded("42 Subtract line 41 from line 40 (if line 41 is more than line 40, enter 0)")
    line_40 = field(context, "ny.source_documents.it203x_2025_fill_in.page_4.field_5", type="money")
    line_41 = field(context, "ny.source_documents.it203x_2025_fill_in.page_4.field_6", type="money", blank="zero")
    if line_40 is None:
        return no_value(evidence=[evidence_text])
    if line_41 >= line_40:
        return value(dollars(0), evidence=[evidence_text])
    return value(line_40 - line_41, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_4.field_8", type="text", mode="informational")
def page_4_line_43_earned_income_credit_info(context):
    return None

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_4.field_9", type="money", mode="user_entry")
def page_4_line_43_new_york_state_earned_income_credit(context):
    evidence_text = embedded("43 New York State earned income credit 43 .00")
    val = fact(
        context,
        "new_york_state_earned_income_credit",
        type="money",
        label="43 New York State earned income credit",
    )
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_4.field_10", type="money", mode="calculated", provides="it203x_base_tax")
def page_4_line_44_base_tax(context):
    evidence_text = embedded("44 Base tax (subtract line 43 from line 42; if line 43 is more than line 42, enter 0) 44 .00")
    line_42 = field(context, "ny.source_documents.it203x_2025_fill_in.page_4.field_7", type="money")
    line_43 = field(context, "ny.source_documents.it203x_2025_fill_in.page_4.field_9", type="money", blank="zero")
    if line_42 is None:
        return no_value(evidence=[evidence_text])
    if line_43 >= line_42:
        return value(dollars(0), evidence=[evidence_text])
    return value(line_42 - line_43, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_4.field_11", type="text", mode="informational")
def page_4_line_45_income_percentage_info(context):
    return None

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_4.field_12", type="money", mode="copied")
def page_4_line_45_income_percentage_nys_amount(context):
    val = field(context, "ny.source_documents.it203x_2025_fill_in.page_2.field_66", type="money")
    evidence_text = embedded("45 Income percentage New York State amount from line .00 31 ÷ Federal amount from line 31 .00 = 45 Round result to 4 decimal places")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_4.field_13", type="money", mode="copied")
def page_4_line_45_income_percentage_federal_amount(context):
    val = field(context, "ny.source_documents.it203x_2025_fill_in.page_2.field_65", type="money")
    evidence_text = embedded("45 Income percentage New York State amount from line .00 31 ÷ Federal amount from line 31 .00 = 45 Round result to 4 decimal places")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_4.field_14", type="rate", mode="calculated", provides="it203x_income_percentage")
def page_4_line_45_income_percentage(context):
    line_45a = field(context, "ny.source_documents.it203x_2025_fill_in.page_4.field_12", type="money")
    line_45b = field(context, "ny.source_documents.it203x_2025_fill_in.page_4.field_13", type="money")
    evidence_text = embedded("45 Income percentage New York State amount from line .00 31 ÷ Federal amount from line 31 .00 = 45 Round result to 4 decimal places")
    if line_45a is None or line_45b is None:
        return no_value(evidence=[evidence_text])
    if line_45a <= dollars(0) or line_45b <= dollars(0):
        return value(0, evidence=[evidence_text])
    return value(round_rate(line_45a / line_45b, 4), evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_4.field_15", type="money", mode="calculated", provides="it203x_allocated_new_york_state_tax")
def page_4_line_46_allocated_new_york_state_tax(context):
    line_44 = field(context, "ny.source_documents.it203x_2025_fill_in.page_4.field_10", type="money")
    line_45 = field(context, "ny.source_documents.it203x_2025_fill_in.page_4.field_14", type="rate")
    evidence_text = embedded("46 Allocated New York State tax (multiply line 44 by the decimal on line 45)")
    if line_44 is None or line_45 is None:
        return no_value(evidence=[evidence_text])
    return value(round_dollars(line_44 * line_45), evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_4.field_16", type="money", mode="copied")
def page_4_line_47_nys_nonrefundable_credits(context):
    val = semantic_value(context, "it203_att_total_nys_nonrefundable_credits_used", type="money")
    evidence_text = embedded("47 New York State nonrefundable credits (Form IT-203-ATT, line 8)")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_4.field_17", type="money", mode="calculated", provides="it203x_tax_less_nonrefundable_credits")
def page_4_line_48_tax_less_nonrefundable_credits(context):
    evidence_text = embedded("48 Subtract line 47 from line 46 (if line 47 is more than line 46, enter 0)")
    line_46 = field(context, "ny.source_documents.it203x_2025_fill_in.page_4.field_15", type="money")
    line_47 = field(context, "ny.source_documents.it203x_2025_fill_in.page_4.field_16", type="money", blank="zero")
    if line_46 is None:
        return no_value(evidence=[evidence_text])
    if line_47 >= line_46:
        return value(dollars(0), evidence=[evidence_text])
    return value(line_46 - line_47, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_4.field_18", type="money", mode="copied")
def page_4_line_49_net_other_nys_taxes(context):
    val = semantic_value(context, "it203_net_other_nys_taxes", type="money")
    evidence_text = embedded("49 Net other New York State taxes (Form\u202fIT-203-ATT, line 33)")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_4.field_19", type="money", mode="calculated", provides="it203x_total_new_york_state_taxes")
def page_4_line_50_total_new_york_state_taxes(context):
    evidence_text = embedded("50 Total New York State taxes (add lines 48 and 49)")
    line_48 = field(context, "ny.source_documents.it203x_2025_fill_in.page_4.field_17", type="money")
    line_49 = field(context, "ny.source_documents.it203x_2025_fill_in.page_4.field_18", type="money", blank="zero")
    if line_48 is None:
        return no_value(evidence=[evidence_text])
    return value(line_48 + line_49, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_4.field_20", type="money", mode="copied")
def page_4_line_51_part_year_nyc_resident_tax(context):
    val = semantic_value(context, "part_year_nyc_resident_tax", type="money")
    evidence_text = embedded("51 Part-year New York City resident tax (Form\u202fIT-360.1)")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_4.field_21", type="money", mode="user_entry")
def page_4_line_52_part_year_resident_nonrefundable_nyc_child_and_dependent_care_credit(context):
    evidence_text = embedded("52 Part-year resident nonrefundable New York City")
    val = fact(
        context,
        "part_year_resident_nonrefundable_nyc_child_and_dependent_care_credit",
        type="money",
        label="Part-year resident nonrefundable New York City child and dependent care credit",
    )
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_4.field_22", type="money", mode="calculated", provides="tax_less_nyc_child_and_dependent_care_credit")
def page_4_line_52a_tax_less_nyc_child_and_dependent_care_credit(context):
    evidence_text = embedded("52a Subtract line 52 from 51 .................................................. 52a")
    line_51 = field(context, "ny.source_documents.it203x_2025_fill_in.page_4.field_20", type="money")
    line_52 = field(context, "ny.source_documents.it203x_2025_fill_in.page_4.field_21", type="money", blank="zero")
    if line_51 is None:
        return no_value(evidence=[evidence_text])
    if line_52 >= line_51:
        return value(dollars(0), evidence=[evidence_text])
    return value(line_51 - line_52, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_4.field_23", type="money", mode="user_entry")
def page_4_line_52b_mctmt_net_earnings_base_zone_1(context):
    evidence_text = embedded("52b MCTMT net earnings")
    val = fact(
        context,
        "mctmt_net_earnings_base_zone_1",
        type="money",
        label="MCTMT net earnings base for Zone 1",
    )
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_4.field_24", type="money", mode="user_entry")
def page_4_line_52c_mctmt_net_earnings_base_zone_2(context):
    evidence_text = embedded("52c MCTMT net earnings")
    val = fact(
        context,
        "mctmt_net_earnings_base_zone_2",
        type="money",
        label="MCTMT net earnings base for Zone 2",
    )
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_4.field_25", type="money", mode="calculated", provides="mctmt_tax_zone_1")
def page_4_line_52d_mctmt_tax_zone_1(context):
    evidence_text = embedded("52d MCTMT for Zone 1........................................................... 52d")
    line_52b = field(context, "ny.source_documents.it203x_2025_fill_in.page_4.field_23", type="money")
    if line_52b is None:
        return no_value(evidence=[evidence_text])
    if line_52b <= dollars(50000):
        return value(dollars(0), evidence=[evidence_text])
    tax = fact(
        context,
        "mctmt_zone_1_tax_from_instructions",
        type="money",
        label="MCTMT for Zone 1 from Form IT-203 instructions",
        description="MCTMT for Zone 1 from Form IT-203 instructions or worksheet",
    )
    if tax is not None:
        return value(max(dollars(0), tax), evidence=[evidence_text])
    return value(round_dollars(line_52b * 0.0060), evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_4.field_26", type="money", mode="calculated", provides="mctmt_tax_zone_2")
def page_4_line_52e_mctmt_tax_zone_2(context):
    evidence_text = embedded("52e MCTMT for Zone 2 .......................................................... 52e")
    line_52c = field(context, "ny.source_documents.it203x_2025_fill_in.page_4.field_24", type="money")
    if line_52c is None:
        return no_value(evidence=[evidence_text])
    if line_52c <= dollars(50000):
        return value(dollars(0), evidence=[evidence_text])
    tax = fact(
        context,
        "mctmt_zone_2_tax_from_instructions",
        type="money",
        label="MCTMT for Zone 2 from Form IT-203 instructions",
        description="MCTMT for Zone 2 from Form IT-203 instructions or worksheet",
    )
    if tax is not None:
        return value(max(dollars(0), tax), evidence=[evidence_text])
    return value(round_dollars(line_52c * 0.0034), evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_4.field_27", type="money", mode="calculated", provides="total_mctmt_tax")
def page_4_line_52f_total_mctmt_tax(context):
    evidence_text = embedded("52f Total MCTMT (add lines 52d and 52e).................................. 52f")
    line_52d = field(context, "ny.source_documents.it203x_2025_fill_in.page_4.field_25", type="money")
    line_52e = field(context, "ny.source_documents.it203x_2025_fill_in.page_4.field_26", type="money")
    if line_52d is None and line_52e is None:
        return no_value(evidence=[evidence_text])
    val_52d = field(context, "ny.source_documents.it203x_2025_fill_in.page_4.field_25", type="money", blank="zero")
    val_52e = field(context, "ny.source_documents.it203x_2025_fill_in.page_4.field_26", type="money", blank="zero")
    return value(val_52d + val_52e, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_4.field_28", type="money", mode="copied")
def page_4_line_53_yonkers_nonresident_earnings_tax(context):
    evidence_text = embedded("53 Yonkers nonresident earnings tax (Form Y-203) ...............")
    val = semantic_value(context, "total_nonresident_earnings_tax", type="money")
    if val is None:
        val = fact(
            context,
            "total_nonresident_earnings_tax",
            type="money",
            label="Yonkers nonresident earnings tax (Form Y-203)",
        )
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_4.field_29", type="money", mode="copied")
def page_4_line_54_part_year_yonkers_resident_surcharge(context):
    evidence_text = embedded("54 Part-year Yonkers resident income tax surcharge")
    val = semantic_value(context, "part_year_yonkers_resident_income_tax_surcharge", type="money")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_4.field_30", type="money", mode="calculated", provides="it203x_total_nyc_yonkers_taxes_and_mctmt")
def page_4_line_55_total_nyc_yonkers_taxes_and_mctmt(context):
    evidence_text = embedded("55 Total New York City and Yonkers taxes / surcharges and MCTMT (add lines 52a and 52f through 54) 55")
    line_52a = field(context, "ny.source_documents.it203x_2025_fill_in.page_4.field_22", type="money")
    line_52f = field(context, "ny.source_documents.it203x_2025_fill_in.page_4.field_27", type="money")
    line_53 = field(context, "ny.source_documents.it203x_2025_fill_in.page_4.field_28", type="money")
    line_54 = field(context, "ny.source_documents.it203x_2025_fill_in.page_4.field_29", type="money")
    if line_52a is None and line_52f is None and line_53 is None and line_54 is None:
        return no_value(evidence=[evidence_text])
    val_52a = field(context, "ny.source_documents.it203x_2025_fill_in.page_4.field_22", type="money", blank="zero")
    val_52f = field(context, "ny.source_documents.it203x_2025_fill_in.page_4.field_27", type="money", blank="zero")
    val_53 = field(context, "ny.source_documents.it203x_2025_fill_in.page_4.field_28", type="money", blank="zero")
    val_54 = field(context, "ny.source_documents.it203x_2025_fill_in.page_4.field_29", type="money", blank="zero")
    return value(val_52a + val_52f + val_53 + val_54, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_4.field_31", type="money", mode="user_entry")
def page_4_line_56_sales_or_use_tax_reported(context):
    evidence_text = embedded("56 Sales or use tax as reported on your original return (See instructions. Do not leave line 56 blank.) 56")
    instr = instruction(
        "ny.source_documents.it203xi_2025.section_0009",
        "Enter the amount of New York State and local sales or use tax\nyou reported on your original return. You cannot change the\namount of sales or use tax you owe using Form IT-203-X.",
    )
    val = fact(
        context,
        "sales_or_use_tax_reported_on_original_return",
        type="money",
        label="56 Sales or use tax as reported on your original return (See instructions. Do not leave line 56 blank.)",
    )
    if val is None:
        return no_value(evidence=[evidence_text, instr])
    return value(val, evidence=[evidence_text, instr])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_4.field_32", type="money", mode="user_entry")
def page_4_line_57_voluntary_contributions_reported(context):
    evidence_text = embedded("57 Voluntary contributions as reported on your original return (or as adjusted by the")
    instr = instruction(
        "ny.source_documents.it203xi_2025.section_0010",
        "Enter the total amount of voluntary contributions you reported\non your original return. This amount should be the same as\nthe total reported on your original Form IT-227, New York\nState Voluntary Contributions.",
    )
    val = fact(
        context,
        "voluntary_contributions_reported_on_original_return",
        type="money",
        label="57 Voluntary contributions as reported on your original return (or as adjusted by the Tax Department; see instructions)",
    )
    if val is None:
        return no_value(evidence=[evidence_text, instr])
    return value(val, evidence=[evidence_text, instr])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_4.field_33", type="money", mode="calculated", provides="total_taxes_and_voluntary_contributions_it_203_x")
def page_4_line_58_total_taxes_and_voluntary_contributions(context):
    evidence_text = embedded("and voluntary contributions (add lines 50, 55, 56, and 57) 58")
    line_50 = field(context, "ny.source_documents.it203x_2025_fill_in.page_4.field_19", type="money")
    line_55 = field(context, "ny.source_documents.it203x_2025_fill_in.page_4.field_30", type="money")
    line_56 = field(context, "ny.source_documents.it203x_2025_fill_in.page_4.field_31", type="money")
    line_57 = field(context, "ny.source_documents.it203x_2025_fill_in.page_4.field_32", type="money")
    if line_50 is None and line_55 is None and line_56 is None and line_57 is None:
        return no_value(evidence=[evidence_text])
    val_50 = field(context, "ny.source_documents.it203x_2025_fill_in.page_4.field_19", type="money", blank="zero")
    val_55 = field(context, "ny.source_documents.it203x_2025_fill_in.page_4.field_30", type="money", blank="zero")
    val_56 = field(context, "ny.source_documents.it203x_2025_fill_in.page_4.field_31", type="money", blank="zero")
    val_57 = field(context, "ny.source_documents.it203x_2025_fill_in.page_4.field_32", type="money", blank="zero")
    return value(val_50 + val_55 + val_56 + val_57, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_5.field_1", type="text", mode="copied")
def page_5_names_as_shown_on_page_1(context):
    val = fact(context, "taxpayer_names", type="text", label="Names as shown on page 1")
    if val is None:
        return no_value(evidence=[embedded("Names as shown on page 1")])
    return value(val, evidence=[embedded("Names as shown on page 1")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_5.field_2", type="text", mode="copied")
def page_5_taxpayer_ssn(context):
    val = fact(context, "taxpayer_ssn", type="text", label="Your Social Security number")
    if val is None:
        return no_value(evidence=[embedded("Enter your Social Security number")])
    return value(val, evidence=[embedded("Enter your Social Security number")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_5.field_3", type="money", mode="copied")
def page_5_line_59_enter_amount_from_line_58(context):
    val = field(context, "ny.source_documents.it203x_2025_fill_in.page_4.field_33", type="money")
    evidence_text = embedded("59 Enter amount from line 58........................................................................................................... 59")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_5.field_4", type="money", mode="calculated", provides="amended_part_year_nyc_school_tax_credit_fixed_amount")
def page_5_line_60_part_year_nyc_school_tax_credit_fixed_amount(context):
    evidence_text = embedded("60 Part-year NYC school tax credit (fixed amount) (also complete E on front) 60")
    t_m = field(context, "ny.source_documents.it203x_2025_fill_in.page_1.field_45", type="whole_number") or 0
    s_m = field(context, "ny.source_documents.it203x_2025_fill_in.page_1.field_46", type="whole_number") or 0
    if t_m <= 0 and s_m <= 0:
        return no_value(evidence=[evidence_text])
    claimed_as_dep = field(context, "ny.source_documents.it203x_2025_fill_in.page_1.field_35", type="choice") == "yes"
    if claimed_as_dep:
        return no_value(evidence=[evidence_text])
    line_19 = field(context, "ny.source_documents.it203x_2025_fill_in.page_2.field_41", type="money")
    if line_19 is None:
        return no_value(evidence=[evidence_text])
    line_9 = field(context, "ny.source_documents.it203x_2025_fill_in.page_2.field_19", type="money", blank="zero")
    if (line_19 - line_9) > dollars(250000):
        return no_value(evidence=[evidence_text])
    is_mfj = field(context, "ny.source_documents.it203x_2025_fill_in.page_1.field_29", type="choice") is not None
    is_qss = field(context, "ny.source_documents.it203x_2025_fill_in.page_1.field_32", type="choice") is not None
    if is_mfj and t_m > 0 and s_m > 0:
        months = min(12, max(t_m, s_m))
        annual_base = dollars(125)
    elif is_qss:
        months = min(12, max(t_m, s_m))
        annual_base = dollars(125)
    else:
        months = min(12, max(t_m, s_m))
        annual_base = dollars(63)
    return value(round_dollars(annual_base * months / 12), evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_5.field_5", type="money", mode="calculated", provides="amended_nyc_school_tax_credit_rate_reduction_amount")
def page_5_line_60a_nyc_school_tax_credit_rate_reduction_amount(context):
    evidence_text = embedded("60a NYC school tax credit (rate reduction amount) ..................... 60a")
    t_m = field(context, "ny.source_documents.it203x_2025_fill_in.page_1.field_45", type="whole_number") or 0
    s_m = field(context, "ny.source_documents.it203x_2025_fill_in.page_1.field_46", type="whole_number") or 0
    if t_m <= 0 and s_m <= 0:
        return no_value(evidence=[evidence_text])
    claimed_as_dep = field(context, "ny.source_documents.it203x_2025_fill_in.page_1.field_35", type="choice") == "yes"
    if claimed_as_dep:
        return no_value(evidence=[evidence_text])
    line_19 = field(context, "ny.source_documents.it203x_2025_fill_in.page_2.field_41", type="money")
    if line_19 is None:
        return no_value(evidence=[evidence_text])
    line_9 = field(context, "ny.source_documents.it203x_2025_fill_in.page_2.field_19", type="money", blank="zero")
    if (line_19 - line_9) > dollars(500000):
        return no_value(evidence=[evidence_text])
    city_ti = semantic_value(context, "nyc_taxable_income", type="money")
    if city_ti is None:
        city_ti = fact(context, "nyc_taxable_income", type="money", label="NYC taxable income")
    if city_ti is None or city_ti <= dollars(0):
        return no_value(evidence=[evidence_text])
    is_mfj = field(context, "ny.source_documents.it203x_2025_fill_in.page_1.field_29", type="choice") is not None
    is_hoh = field(context, "ny.source_documents.it203x_2025_fill_in.page_1.field_31", type="choice") is not None
    is_qss = field(context, "ny.source_documents.it203x_2025_fill_in.page_1.field_32", type="choice") is not None
    if is_mfj or is_qss:
        b1 = dollars(21600)
        b2 = dollars(500000)
        c1 = dollars(37)
    elif is_hoh:
        b1 = dollars(14400)
        b2 = dollars(500000)
        c1 = dollars(25)
    else:
        b1 = dollars(12000)
        b2 = dollars(500000)
        c1 = dollars(21)
    if city_ti <= b1:
        credit = round_dollars(city_ti * 0.00171)
    else:
        credit = round_dollars(c1 + (min(city_ti, b2) - b1) * 0.00228)
    return value(max(dollars(0), credit), evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_5.field_6", type="money", mode="calculated", provides="amended_nyc_income_tax_elimination_credit")
def page_5_line_60b_nyc_income_tax_elimination_credit(context):
    evidence_text = embedded("60b NYC income tax elimination credit ......................................... 60b")
    credit = semantic_value(context, "it270_nyc_income_tax_elimination_credit", type="money")
    if credit is None:
        return no_value(evidence=[evidence_text])
    return value(max(dollars(0), credit), evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_5.field_7", type="money", mode="copied")
def page_5_line_61_other_refundable_credits(context):
    val = semantic_value(context, "total_nys_nyc_yonkers_mctmt_refundable_credits", type="money")
    evidence_text = embedded("61 Other refundable credits (Form IT-203-ATT, line 17) ............. 61")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_5.field_8", type="money", mode="user_entry")
def page_5_line_62_total_new_york_state_tax_withheld(context):
    evidence_text = embedded("62 Total New York State tax withheld ................................... 62")
    val = fact(
        context,
        "total_new_york_state_tax_withheld",
        type="money",
        label="Total New York State tax withheld",
    )
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_5.field_9", type="money", mode="user_entry")
def page_5_line_63_total_new_york_city_tax_withheld(context):
    evidence_text = embedded("63 Total New York City tax withheld ..................................... 63")
    val = fact(
        context,
        "total_new_york_city_tax_withheld",
        type="money",
        label="Total New York City tax withheld",
    )
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_5.field_10", type="money", mode="user_entry")
def page_5_line_64_total_yonkers_tax_withheld(context):
    evidence_text = embedded("64 Total Yonkers tax withheld ............................................... 64")
    val = fact(
        context,
        "total_yonkers_tax_withheld",
        type="money",
        label="Total Yonkers tax withheld",
    )
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_5.field_11", type="money", mode="user_entry")
def page_5_line_65_total_estimated_tax_payments(context):
    evidence_text = embedded("65 Total estimated tax payments and amount paid with Form\u202fIT-370. 65")
    val = fact(
        context,
        "total_estimated_tax_payments_and_amount_paid_with_form_it_370",
        type="money",
        label="Total estimated tax payments and amount paid with Form IT-370.",
    )
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_5.field_12", type="money", mode="user_entry")
def page_5_line_66_amount_paid_with_original_return(context):
    evidence_text = embedded("after original return was filed (see instructions) 66")
    instr = instruction(
        "ny.source_documents.it203xi_2025.section_0011",
        "Enter the amount from your original Form IT-203, line 70 (or\nForm IT-201, line 80).",
    )
    val = fact(
        context,
        "amount_paid_with_original_return_plus_additional_tax_paid",
        type="money",
        label="66 Amount paid with original return, plus additional tax paid after original return was filed (see instructions)",
    )
    if val is None:
        return no_value(evidence=[evidence_text, instr])
    return value(val, evidence=[evidence_text, instr])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_5.field_13", type="money", mode="calculated", provides="it203x_total_payments_and_refundable_credits")
def page_5_line_67_total_payments_and_refundable_credits(context):
    evidence_text = embedded("67 Total payments and refundable credits (add lines 60 through 66)")
    f4 = field(context, "ny.source_documents.it203x_2025_fill_in.page_5.field_4", type="money")
    f5 = field(context, "ny.source_documents.it203x_2025_fill_in.page_5.field_5", type="money")
    f6 = field(context, "ny.source_documents.it203x_2025_fill_in.page_5.field_6", type="money")
    f7 = field(context, "ny.source_documents.it203x_2025_fill_in.page_5.field_7", type="money")
    f8 = field(context, "ny.source_documents.it203x_2025_fill_in.page_5.field_8", type="money")
    f9 = field(context, "ny.source_documents.it203x_2025_fill_in.page_5.field_9", type="money")
    f10 = field(context, "ny.source_documents.it203x_2025_fill_in.page_5.field_10", type="money")
    f11 = field(context, "ny.source_documents.it203x_2025_fill_in.page_5.field_11", type="money")
    f12 = field(context, "ny.source_documents.it203x_2025_fill_in.page_5.field_12", type="money")

    if (
        f4 is None
        and f5 is None
        and f6 is None
        and f7 is None
        and f8 is None
        and f9 is None
        and f10 is None
        and f11 is None
        and f12 is None
    ):
        return no_value(evidence=[evidence_text])

    val_4 = field(context, "ny.source_documents.it203x_2025_fill_in.page_5.field_4", type="money", blank="zero")
    val_5 = field(context, "ny.source_documents.it203x_2025_fill_in.page_5.field_5", type="money", blank="zero")
    val_6 = field(context, "ny.source_documents.it203x_2025_fill_in.page_5.field_6", type="money", blank="zero")
    val_7 = field(context, "ny.source_documents.it203x_2025_fill_in.page_5.field_7", type="money", blank="zero")
    val_8 = field(context, "ny.source_documents.it203x_2025_fill_in.page_5.field_8", type="money", blank="zero")
    val_9 = field(context, "ny.source_documents.it203x_2025_fill_in.page_5.field_9", type="money", blank="zero")
    val_10 = field(context, "ny.source_documents.it203x_2025_fill_in.page_5.field_10", type="money", blank="zero")
    val_11 = field(context, "ny.source_documents.it203x_2025_fill_in.page_5.field_11", type="money", blank="zero")
    val_12 = field(context, "ny.source_documents.it203x_2025_fill_in.page_5.field_12", type="money", blank="zero")

    total = val_4 + val_5 + val_6 + val_7 + val_8 + val_9 + val_10 + val_11 + val_12
    return value(total, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_5.field_14", type="money", mode="user_entry")
def page_5_line_68_overpayment_on_original_return(context):
    evidence_text = embedded("68 Overpayment, if any, as shown on original return or previously adjusted by NY State (see instr.) 68")
    instr = instruction(
        "ny.source_documents.it203xi_2025.section_0012",
        "Enter the amount from your original Form IT-203, line 67 (or\nForm IT-201, line 77).",
    )
    val = fact(
        context,
        "overpayment_on_original_return_or_previously_adjusted",
        type="money",
        label="68 Overpayment, if any, as shown on original return or previously adjusted by NY State (see instr.)",
    )
    if val is None:
        return no_value(evidence=[evidence_text, instr])
    return value(val, evidence=[evidence_text, instr])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_5.field_15", type="money", mode="copied")
def page_5_line_68a_amount_from_original_form_it_203(context):
    evidence_text = embedded("68a Amount from original Form IT-203, line 69 (see instr.) ....")
    instr = instruction(
        "ny.source_documents.it203xi_2025.section_0013",
        "If you filed Form IT-201, enter the amount from Form IT-201,\nline 79.",
    )
    val = fact(
        context,
        "overpayment_from_original_form_it_203",
        type="money",
        label="68a Amount from original Form IT-203, line 69 (see instr.)",
    )
    if val is None:
        return no_value(evidence=[evidence_text, instr])
    return value(val, evidence=[evidence_text, instr])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_5.field_16", type="money", mode="calculated", provides="total_payments_and_refundable_credits_less_overpayment")
def page_5_line_69_payments_less_overpayment(context):
    evidence_text = embedded("69 Subtract line 68 from line 67 ....................................................................................................... 69")
    line_67 = field(context, "ny.source_documents.it203x_2025_fill_in.page_5.field_13", type="money")
    line_68 = field(context, "ny.source_documents.it203x_2025_fill_in.page_5.field_14", type="money", blank="zero")
    if line_67 is None:
        return no_value(evidence=[evidence_text])
    return value(line_67 - line_68, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_5.field_17", type="choice", mode="choice")
def page_5_field_17_refund_choice_direct_deposit(context):
    selected = choice(
        context,
        "refund_choice",
        label="Mark one refund choice",
        options={
            "direct_deposit": "Direct deposit",
            "paper_check": "Paper check",
        },
    )
    evidence_text = embedded("Mark one refund choice:")
    if selected == "direct_deposit":
        return value("direct_deposit", evidence=[evidence_text])
    return no_value(evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_5.field_18", type="choice", mode="choice")
def page_5_field_18_refund_choice_paper_check(context):
    selected = choice(
        context,
        "refund_choice",
        label="Mark one refund choice",
        options={
            "direct_deposit": "Direct deposit",
            "paper_check": "Paper check",
        },
    )
    evidence_text = embedded("check....................................... 70")
    if selected == "paper_check":
        return value("paper_check", evidence=[evidence_text])
    return no_value(evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_5.field_19", type="money", mode="calculated", provides="amended_refund_amount")
def page_5_line_70_amended_refund_amount(context):
    evidence_text = embedded("70 If line 69 is more than line 59, subtract line 59 from line 69 and indicate how you want your refund")
    line_59 = field(context, "ny.source_documents.it203x_2025_fill_in.page_5.field_3", type="money", blank="zero")
    line_69 = field(context, "ny.source_documents.it203x_2025_fill_in.page_5.field_16", type="money")
    if line_69 is None:
        return no_value(evidence=[evidence_text])
    if line_69 > line_59:
        return value(line_69 - line_59, evidence=[evidence_text])
    return no_value(evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_5.field_20", type="money", mode="calculated", provides="it203x_amended_amount_you_owe")
def page_5_line_71_amended_amount_you_owe(context):
    evidence_text = embedded("71 If line 69 is less than line 59, subtract line 69 from line 59 (see instructions) ............................... 71")
    line_59 = field(context, "ny.source_documents.it203x_2025_fill_in.page_5.field_3", type="money")
    line_69 = field(context, "ny.source_documents.it203x_2025_fill_in.page_5.field_16", type="money", blank="zero")
    if line_59 is None:
        return no_value(evidence=[evidence_text])
    if line_69 < line_59:
        return value(line_59 - line_69, evidence=[evidence_text])
    return no_value(evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_5.field_21", type="boolean", mode="user_entry")
def page_5_pay_by_electronic_funds_withdrawal(context):
    val = fact(
        context,
        "pay_by_electronic_funds_withdrawal",
        type="boolean",
        label="To pay by electronic funds withdrawal, mark an X in the box and fill in lines 72 through 72d.",
    )
    evidence_text = embedded("To pay by electronic funds withdrawal, mark an X in the box")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_5.field_22", type="boolean", mode="user_entry")
def page_5_funds_from_or_to_account_outside_us(context):
    val = fact(
        context,
        "funds_from_or_to_account_outside_us",
        type="boolean",
        label="If the funds for your payment (or refund) would come from (or go to) an account outside the U.S., mark an X in this box (see instructions)",
    )
    evidence_text = embedded("If the funds for your payment (or refund) would come from (or go to) an account outside the U.S., mark an X in this box (see instr.)")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_5.field_23", type="choice", mode="choice")
def page_5_bank_account_type_personal_checking(context):
    selected = choice(
        context,
        "bank_account_type",
        label="Account type",
        options={
            "personal_checking": "Personal checking",
            "personal_savings": "Personal savings",
            "business_checking": "Business checking",
            "business_savings": "Business savings",
        },
    )
    evidence_text = embedded("Personal checking")
    if selected == "personal_checking":
        return value("personal_checking", evidence=[evidence_text])
    return no_value(evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_5.field_24", type="choice", mode="choice")
def page_5_bank_account_type_personal_savings(context):
    selected = choice(
        context,
        "bank_account_type",
        label="Account type",
        options={
            "personal_checking": "Personal checking",
            "personal_savings": "Personal savings",
            "business_checking": "Business checking",
            "business_savings": "Business savings",
        },
    )
    evidence_text = embedded("Personal savings")
    if selected == "personal_savings":
        return value("personal_savings", evidence=[evidence_text])
    return no_value(evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_5.field_25", type="choice", mode="choice")
def page_5_bank_account_type_business_checking(context):
    selected = choice(
        context,
        "bank_account_type",
        label="Account type",
        options={
            "personal_checking": "Personal checking",
            "personal_savings": "Personal savings",
            "business_checking": "Business checking",
            "business_savings": "Business savings",
        },
    )
    evidence_text = embedded("Business checking")
    if selected == "business_checking":
        return value("business_checking", evidence=[evidence_text])
    return no_value(evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_5.field_26", type="choice", mode="choice")
def page_5_bank_account_type_business_savings(context):
    selected = choice(
        context,
        "bank_account_type",
        label="Account type",
        options={
            "personal_checking": "Personal checking",
            "personal_savings": "Personal savings",
            "business_checking": "Business checking",
            "business_savings": "Business savings",
        },
    )
    evidence_text = embedded("Business savings")
    if selected == "business_savings":
        return value("business_savings", evidence=[evidence_text])
    return no_value(evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_5.field_27", type="text", mode="user_entry")
def page_5_bank_routing_number(context):
    val = fact(
        context,
        "bank_routing_number",
        type="text",
        label="72b Routing number",
    )
    evidence_text = embedded("72b Routing number")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_5.field_28", type="text", mode="user_entry")
def page_5_bank_account_number(context):
    val = fact(
        context,
        "bank_account_number",
        type="text",
        label="72c Account number",
    )
    evidence_text = embedded("72c Account number")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_5.field_29", type="date", mode="user_entry")
def page_5_electronic_funds_withdrawal_date(context):
    val = fact(
        context,
        "electronic_funds_withdrawal_date",
        type="date",
        label="72d Electronic funds withdrawal Date",
    )
    evidence_text = embedded("72d Electronic funds withdrawal (see instructions) Date")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_5.field_30", type="money", mode="user_entry")
def page_5_electronic_funds_withdrawal_amount(context):
    val = fact(
        context,
        "electronic_funds_withdrawal_amount",
        type="money",
        label="72d Electronic funds withdrawal Amount",
    )
    evidence_text = embedded("Amount")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_5.field_31", type="choice", mode="choice")
def page_5_field_31_original_return_residency_status_nonresident(context):
    selected = choice(
        context,
        "original_return_residency_status",
        label="73 Original return filed as",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "resident": "Resident",
        },
    )
    evidence_text = embedded("73a Nonresident")
    if selected == "nonresident":
        return value("nonresident", evidence=[evidence_text])
    return no_value(evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_5.field_32", type="choice", mode="choice")
def page_5_field_32_original_return_residency_status_part_year_resident(context):
    selected = choice(
        context,
        "original_return_residency_status",
        label="73 Original return filed as",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "resident": "Resident",
        },
    )
    evidence_text = embedded("73b Part-year resident")
    if selected == "part_year_resident":
        return value("part_year_resident", evidence=[evidence_text])
    return no_value(evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_5.field_33", type="choice", mode="choice")
def page_5_field_33_original_return_residency_status_resident(context):
    selected = choice(
        context,
        "original_return_residency_status",
        label="73 Original return filed as",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "resident": "Resident",
        },
    )
    evidence_text = embedded("73c Resident")
    if selected == "resident":
        return value("resident", evidence=[evidence_text])
    return no_value(evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_5.field_34", type="choice", mode="choice")
def page_5_field_34_amended_return_residency_status_nonresident(context):
    selected = choice(
        context,
        "amended_return_residency_status",
        label="74 Amended return filed as",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
        },
    )
    evidence_text = embedded("74a Nonresident")
    if selected == "nonresident":
        return value("nonresident", evidence=[evidence_text])
    return no_value(evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_5.field_35", type="choice", mode="choice")
def page_5_field_35_amended_return_residency_status_part_year_resident(context):
    selected = choice(
        context,
        "amended_return_residency_status",
        label="74 Amended return filed as",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
        },
    )
    evidence_text = embedded("74b Part-year resident")
    if selected == "part_year_resident":
        return value("part_year_resident", evidence=[evidence_text])
    return no_value(evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_1", type="text", mode="copied")
def page_6_taxpayer_ssn(context):
    val = fact(context, "taxpayer_ssn", type="text", label="Your Social Security number")
    if val is None:
        return no_value(evidence=[embedded("Enter your Social Security number")])
    return value(val, evidence=[embedded("Enter your Social Security number")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_2", type="boolean", mode="user_entry")
def page_6_reason_for_amending_federal_audit_change(context):
    val = fact(
        context,
        "reason_for_amending_federal_audit_change",
        type="boolean",
        label="75a Federal audit change (complete lines 76 through 83 below)",
    )
    evidence_text = embedded("75a Federal audit change (complete lines 76 through 83 below)")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_3", type="boolean", mode="user_entry")
def page_6_reason_for_amending_military(context):
    val = fact(
        context,
        "reason_for_amending_military",
        type="boolean",
        label="75b Military",
    )
    evidence_text = embedded("75b Military")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_4", type="boolean", mode="user_entry")
def page_6_reason_for_amending_court_ruling(context):
    val = fact(
        context,
        "reason_for_amending_court_ruling",
        type="boolean",
        label="75c Court ruling",
    )
    evidence_text = embedded("75c Court ruling")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_5", type="boolean", mode="user_entry")
def page_6_reason_for_amending_treaties_visa(context):
    val = fact(
        context,
        "reason_for_amending_treaties_visa",
        type="boolean",
        label="75d Treaties/visa",
    )
    evidence_text = embedded("75d Treaties/visa")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_6", type="boolean", mode="user_entry")
def page_6_reason_for_amending_tax_shelter_transaction(context):
    val = fact(
        context,
        "reason_for_amending_tax_shelter_transaction",
        type="boolean",
        label="75e Tax shelter transaction",
    )
    evidence_text = embedded("75e Tax shelter transaction")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_7", type="boolean", mode="user_entry")
def page_6_reason_for_amending_wages_allocation(context):
    val = fact(
        context,
        "reason_for_amending_wages_allocation",
        type="boolean",
        label="75f Wages allocation",
    )
    evidence_text = embedded("75f Wages allocation")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_8", type="boolean", mode="user_entry")
def page_6_reason_for_amending_worthless_stock_securities(context):
    val = fact(
        context,
        "reason_for_amending_worthless_stock_securities",
        type="boolean",
        label="75g Worthless stock/securities",
    )
    evidence_text = embedded("75g Worthless stock/securities")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_9", type="boolean", mode="user_entry")
def page_6_reason_for_amending_workers_compensation(context):
    val = fact(
        context,
        "reason_for_amending_workers_compensation",
        type="boolean",
        label="75h Workers’ compensation",
    )
    evidence_text = embedded("75h Workers’ compensation")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_10", type="boolean", mode="user_entry")
def page_6_reason_for_amending_claim_of_right(context):
    val = fact(
        context,
        "reason_for_amending_claim_of_right",
        type="boolean",
        label="75i Claim of right",
    )
    evidence_text = embedded("75i Claim of right")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_11", type="boolean", mode="user_entry")
def page_6_reason_for_amending_credit_claim(context):
    val = fact(
        context,
        "reason_for_amending_credit_claim",
        type="boolean",
        label="75j Credit claim",
    )
    evidence_text = embedded("75j Credit claim")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_12", type="boolean", mode="user_entry")
def page_6_reason_for_amending_protective_claim(context):
    val = fact(
        context,
        "reason_for_amending_protective_claim",
        type="boolean",
        label="75k Protective claim (see instructions)",
    )
    evidence_text = embedded("75k Protective claim (see instructions)")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_13", type="boolean", mode="user_entry")
def page_6_reason_for_amending_net_operating_loss(context):
    val = fact(
        context,
        "reason_for_amending_net_operating_loss",
        type="boolean",
        label="75l Net operating loss (see instructions). Mark an X in the box",
    )
    evidence_text = embedded("75l Net operating loss (see instructions). Mark an X in the box and enter the year of the loss")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_14", type="text", mode="user_entry")
def page_6_reason_for_amending_net_operating_loss_year(context):
    val = fact(
        context,
        "reason_for_amending_net_operating_loss_year",
        type="text",
        label="and enter the year of the loss",
    )
    evidence_text = embedded("and enter the year of the loss")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_15", type="boolean", mode="user_entry")
def page_6_reason_for_amending_report_ssn(context):
    val = fact(
        context,
        "reason_for_amending_report_ssn",
        type="boolean",
        label="75m Report Social Security number (SSN)",
    )
    evidence_text = embedded("75m Report Social Security number (SSN)")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_16", type="text", mode="user_entry")
def page_6_reason_for_amending_prior_identification_number(context):
    val = fact(
        context,
        "reason_for_amending_prior_identification_number",
        type="text",
        label="Prior identification number",
    )
    evidence_text = embedded("Prior identification number")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_17", type="date", mode="user_entry")
def page_6_reason_for_amending_date_ssn_issued(context):
    val = fact(
        context,
        "reason_for_amending_date_ssn_issued",
        type="date",
        label="Date SSN was issued",
    )
    evidence_text = embedded("Date SSN was issued")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_18", type="boolean", mode="user_entry")
def page_6_reason_for_amending_other(context):
    val = fact(
        context,
        "reason_for_amending_other",
        type="boolean",
        label="75n Other. Mark an X in the box",
    )
    evidence_text = embedded("75n Other. Mark an X in the box and explain:")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_19", type="text", mode="user_entry")
def page_6_reason_for_amending_other_explanation(context):
    val = fact(
        context,
        "reason_for_amending_other_explanation",
        type="text",
        label="and explain:",
    )
    evidence_text = embedded("and explain:")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_20", type="choice", mode="choice")
def page_6_partnership_or_s_corporation_partnership(context):
    selected = choice(
        context,
        "partnership_or_s_corporation",
        label="To report adjustments to partnership or S corporation income, gain, loss or deduction, provide the following information",
        options={
            "partnership": "Partnership",
            "s_corporation": "S corporation",
        },
    )
    evidence_text = embedded("Partnership")
    if selected == "partnership":
        return value("partnership", evidence=[evidence_text])
    return no_value(evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_21", type="choice", mode="choice")
def page_6_partnership_or_s_corporation_s_corporation(context):
    selected = choice(
        context,
        "partnership_or_s_corporation",
        label="To report adjustments to partnership or S corporation income, gain, loss or deduction, provide the following information",
        options={
            "partnership": "Partnership",
            "s_corporation": "S corporation",
        },
    )
    evidence_text = embedded("S corporation")
    if selected == "s_corporation":
        return value("s_corporation", evidence=[evidence_text])
    return no_value(evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_22", type="text", mode="user_entry")
def page_6_partnership_or_s_corporation_name(context):
    val = fact(
        context,
        "partnership_or_s_corporation_name",
        type="text",
        label="Name of partnership or S corporation",
    )
    evidence_text = embedded("Name of partnership or S corporation")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_23", type="text", mode="user_entry")
def page_6_partnership_or_s_corporation_identifying_number(context):
    val = fact(
        context,
        "partnership_or_s_corporation_identifying_number",
        type="text",
        label="Identifying number",
    )
    evidence_text = embedded("Identifying number")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_24", type="text", mode="user_entry")
def page_6_partnership_or_s_corporation_principal_business_activity(context):
    val = fact(
        context,
        "partnership_or_s_corporation_principal_business_activity",
        type="text",
        label="Principal business activity",
    )
    evidence_text = embedded("Principal business activity")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_25", type="text", mode="user_entry")
def page_6_partnership_or_s_corporation_address(context):
    val = fact(
        context,
        "partnership_or_s_corporation_address",
        type="text",
        label="Address of partnership or S corporation",
    )
    evidence_text = embedded("Address of partnership or S corporation")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_26", type="date", mode="user_entry")
def page_6_federal_audit_final_determination_date(context):
    val = fact(
        context,
        "federal_audit_final_determination_date",
        type="date",
        label="76 Enter the date (mmddyyyy) of the final federal determination",
    )
    evidence_text = embedded("final federal determination.....")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_27", type="choice", mode="choice")
def page_6_concede_federal_audit_changes_yes(context):
    selected = choice(
        context,
        "concede_federal_audit_changes",
        label="77 Do you concede the federal audit changes? (If No, explain below.)",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    evidence_text = embedded("changes? (If No, explain below.)........Yes")
    if selected == "yes":
        return value("yes", evidence=[evidence_text])
    return no_value(evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_28", type="choice", mode="choice")
def page_6_concede_federal_audit_changes_no(context):
    selected = choice(
        context,
        "concede_federal_audit_changes",
        label="77 Do you concede the federal audit changes? (If No, explain below.)",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    evidence_text = embedded("No")
    if selected == "no":
        return value("no", evidence=[evidence_text])
    return no_value(evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_29", type="text", mode="user_entry")
def page_6_federal_audit_changes_not_conceded_explanation_line_1(context):
    val = fact(
        context,
        "federal_audit_changes_not_conceded_explanation.line_1",
        type="text",
        label="77 Do you concede the federal audit changes? (If No, explain below.) (Explain) line 1",
    )
    evidence_text = embedded("(Explain)")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_30", type="text", mode="user_entry")
def page_6_federal_audit_changes_not_conceded_explanation_line_2(context):
    val = fact(
        context,
        "federal_audit_changes_not_conceded_explanation.line_2",
        type="text",
        label="77 Do you concede the federal audit changes? (If No, explain below.) (Explain) line 2",
    )
    evidence_text = embedded("(Explain)")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_31", type="text", mode="user_entry")
def page_6_federal_change_description_change_a(context):
    val = fact(
        context,
        "federal_change_description.change_a",
        type="text",
        label="78 List federal changes 78a",
    )
    evidence_text = embedded("78 List federal changes")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_32", type="money", mode="user_entry")
def page_6_federal_change_amount_change_a(context):
    val = fact(
        context,
        "federal_change_amount.change_a",
        type="money",
        label="78 List federal changes 78a amount",
    )
    evidence_text = embedded("78 List federal changes")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_33", type="text", mode="user_entry")
def page_6_federal_change_description_change_b(context):
    val = fact(
        context,
        "federal_change_description.change_b",
        type="text",
        label="78 List federal changes 78b",
    )
    evidence_text = embedded("78 List federal changes")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_34", type="money", mode="user_entry")
def page_6_federal_change_amount_change_b(context):
    val = fact(
        context,
        "federal_change_amount.change_b",
        type="money",
        label="78 List federal changes 78b amount",
    )
    evidence_text = embedded("78 List federal changes")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_35", type="text", mode="user_entry")
def page_6_federal_change_description_change_c(context):
    val = fact(
        context,
        "federal_change_description.change_c",
        type="text",
        label="78 List federal changes 78c",
    )
    evidence_text = embedded("78 List federal changes")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_36", type="money", mode="user_entry")
def page_6_federal_change_amount_change_c(context):
    val = fact(
        context,
        "federal_change_amount.change_c",
        type="money",
        label="78 List federal changes 78c amount",
    )
    evidence_text = embedded("78 List federal changes")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_37", type="text", mode="user_entry")
def page_6_federal_change_description_change_d(context):
    val = fact(
        context,
        "federal_change_description.change_d",
        type="text",
        label="78 List federal changes 78d",
    )
    evidence_text = embedded("78 List federal changes")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_38", type="money", mode="user_entry")
def page_6_federal_change_amount_change_d(context):
    val = fact(
        context,
        "federal_change_amount.change_d",
        type="money",
        label="78 List federal changes 78d amount",
    )
    evidence_text = embedded("78 List federal changes")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_39", type="text", mode="user_entry")
def page_6_federal_change_description_change_e(context):
    val = fact(
        context,
        "federal_change_description.change_e",
        type="text",
        label="78 List federal changes 78e",
    )
    evidence_text = embedded("78 List federal changes")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_40", type="money", mode="user_entry")
def page_6_federal_change_amount_change_e(context):
    val = fact(
        context,
        "federal_change_amount.change_e",
        type="money",
        label="78 List federal changes 78e amount",
    )
    evidence_text = embedded("78 List federal changes")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_41", type="money", mode="calculated", provides="it203x_net_federal_changes")
def page_6_line_79_net_federal_changes(context):
    evidence_text = embedded("79 Net federal changes (increase or decrease) 79")
    f32 = field(context, "ny.source_documents.it203x_2025_fill_in.page_6.field_32", type="money")
    f34 = field(context, "ny.source_documents.it203x_2025_fill_in.page_6.field_34", type="money")
    f36 = field(context, "ny.source_documents.it203x_2025_fill_in.page_6.field_36", type="money")
    f38 = field(context, "ny.source_documents.it203x_2025_fill_in.page_6.field_38", type="money")
    f40 = field(context, "ny.source_documents.it203x_2025_fill_in.page_6.field_40", type="money")
    if f32 is None and f34 is None and f36 is None and f38 is None and f40 is None:
        return no_value(evidence=[evidence_text])
    val_32 = field(context, "ny.source_documents.it203x_2025_fill_in.page_6.field_32", type="money", blank="zero")
    val_34 = field(context, "ny.source_documents.it203x_2025_fill_in.page_6.field_34", type="money", blank="zero")
    val_36 = field(context, "ny.source_documents.it203x_2025_fill_in.page_6.field_36", type="money", blank="zero")
    val_38 = field(context, "ny.source_documents.it203x_2025_fill_in.page_6.field_38", type="money", blank="zero")
    val_40 = field(context, "ny.source_documents.it203x_2025_fill_in.page_6.field_40", type="money", blank="zero")
    return value(val_32 + val_34 + val_36 + val_38 + val_40, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_42", type="choice", mode="choice")
def page_6_federal_taxable_income_basis_per_return(context):
    selected = choice(
        context,
        "federal_taxable_income_basis",
        label="80 Federal taxable income (mark an X in one box)",
        options={
            "per_return": "Per return",
            "previously_adjusted": "Previously adjusted",
        },
    )
    evidence_text = embedded("80 Federal taxable income (mark an X in one box)........ Per return")
    if selected == "per_return":
        return value("per_return", evidence=[evidence_text])
    return no_value(evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_43", type="choice", mode="choice")
def page_6_federal_taxable_income_basis_previously_adjusted(context):
    selected = choice(
        context,
        "federal_taxable_income_basis",
        label="80 Federal taxable income (mark an X in one box)",
        options={
            "per_return": "Per return",
            "previously_adjusted": "Previously adjusted",
        },
    )
    evidence_text = embedded("Previously adjusted")
    if selected == "previously_adjusted":
        return value("previously_adjusted", evidence=[evidence_text])
    return no_value(evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_44", type="money", mode="user_entry")
def page_6_line_80_federal_taxable_income(context):
    evidence_text = embedded("80 Federal taxable income (mark an X in one box)........ Per return Previously adjusted 80 .00")
    val = fact(
        context,
        "federal_taxable_income",
        type="money",
        label="80 Federal taxable income",
    )
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_45", type="money", mode="calculated", provides="it203x_corrected_federal_taxable_income")
def page_6_line_81_corrected_federal_taxable_income(context):
    evidence_text = embedded("81 Corrected federal taxable income 81")
    line_80 = field(context, "ny.source_documents.it203x_2025_fill_in.page_6.field_44", type="money")
    line_79 = field(context, "ny.source_documents.it203x_2025_fill_in.page_6.field_41", type="money", blank="zero")
    if line_80 is None:
        return no_value(evidence=[evidence_text])
    return value(line_80 + line_79, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_46", type="boolean", mode="user_entry")
def page_6_federal_earned_income_credit_disallowed(context):
    val = fact(
        context,
        "federal_earned_income_credit_disallowed",
        type="boolean",
        label="82 Federal credits disallowed: Earned income credit",
    )
    evidence_text = embedded("82 Federal credits disallowed\u2009.........\u2009 Earned income credit")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_47", type="money", mode="user_entry")
def page_6_federal_earned_income_credit_disallowed_amount(context):
    val = fact(
        context,
        "federal_earned_income_credit_disallowed_amount",
        type="money",
        label="82 Federal credits disallowed: Earned income credit Amount disallowed",
    )
    evidence_text = embedded("Amount disallowed")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_48", type="boolean", mode="user_entry")
def page_6_federal_child_care_credit_disallowed(context):
    val = fact(
        context,
        "federal_child_care_credit_disallowed",
        type="boolean",
        label="82 Federal credits disallowed: Child care credit",
    )
    evidence_text = embedded("Child care credit")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_49", type="money", mode="user_entry")
def page_6_federal_child_care_credit_disallowed_amount(context):
    val = fact(
        context,
        "federal_child_care_credit_disallowed_amount",
        type="money",
        label="82 Federal credits disallowed: Child care credit Amount disallowed",
    )
    evidence_text = embedded("Amount disallowed")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_50", type="boolean", mode="user_entry")
def page_6_federal_penalties_assessed_fraud(context):
    val = fact(
        context,
        "federal_penalties_assessed_fraud",
        type="boolean",
        label="83a Fraud",
    )
    if val is None:
        return no_value(evidence=[embedded("83a Fraud")])
    return value(val, evidence=[embedded("83a Fraud")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_51", type="boolean", mode="user_entry")
def page_6_federal_penalties_assessed_negligence(context):
    val = fact(
        context,
        "federal_penalties_assessed_negligence",
        type="boolean",
        label="83b Negligence",
    )
    if val is None:
        return no_value(evidence=[embedded("83b Negligence")])
    return value(val, evidence=[embedded("83b Negligence")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_52", type="boolean", mode="user_entry")
def page_6_federal_penalties_assessed_other(context):
    val = fact(
        context,
        "federal_penalties_assessed_other",
        type="boolean",
        label="83c Other (explain below)",
    )
    if val is None:
        return no_value(evidence=[embedded("83c Other (explain below)")])
    return value(val, evidence=[embedded("83c Other (explain below)")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_53", type="text", mode="user_entry")
def page_6_federal_penalties_assessed_other_explanation(context):
    val = fact(
        context,
        "federal_penalties_assessed_other_explanation",
        type="text",
        label="83c Other (explain below) (Explain)",
    )
    if val is None:
        return no_value(evidence=[embedded("83c Other (explain below)")])
    return value(val, evidence=[embedded("83c Other (explain below)")])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_54", type="choice", mode="choice")
def page_6_third_party_designee_authorization_yes(context):
    selected = choice(
        context,
        "third_party_designee_authorization",
        label="Third-party designee?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    evidence_text = embedded("Yes")
    if selected == "yes":
        return value("yes", evidence=[evidence_text])
    return no_value(evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_55", type="choice", mode="choice")
def page_6_third_party_designee_authorization_no(context):
    selected = choice(
        context,
        "third_party_designee_authorization",
        label="Third-party designee?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    evidence_text = embedded("No")
    if selected == "no":
        return value("no", evidence=[evidence_text])
    return no_value(evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_56", type="text", mode="user_entry")
def page_6_third_party_designee_name(context):
    val = fact(
        context,
        "third_party_designee_name",
        type="text",
        label="Print designee’s name",
    )
    evidence_text = embedded("Print designee’s name")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_57", type="text", mode="user_entry")
def page_6_third_party_designee_phone_number_area_code(context):
    val = fact(
        context,
        "third_party_designee_phone_number.area_code",
        type="text",
        label="Designee’s phone number (area code)",
    )
    evidence_text = embedded("Designee’s phone number")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_58", type="text", mode="user_entry")
def page_6_third_party_designee_phone_number_local_number(context):
    val = fact(
        context,
        "third_party_designee_phone_number.local_number",
        type="text",
        label="Designee’s phone number",
    )
    evidence_text = embedded("Designee’s phone number")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_59", type="text", mode="user_entry")
def page_6_third_party_designee_email(context):
    val = fact(
        context,
        "third_party_designee_email",
        type="text",
        label="Third-party designee Email:",
    )
    evidence_text = embedded("Email:")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_60", type="text", mode="user_entry")
def page_6_third_party_designee_pin(context):
    val = fact(
        context,
        "third_party_designee_pin",
        type="text",
        label="Personal identification number (PIN)",
    )
    evidence_text = embedded("Personal identification")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_61", type="text", mode="user_entry")
def page_6_paid_preparer_nytprin(context):
    val = fact(
        context,
        "paid_preparer_nytprin",
        type="text",
        label="Preparer’s NYTPRIN",
    )
    evidence_text = embedded("Preparer’s NYTPRIN")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_62", type="text", mode="calculated", provides="it203x_paid_preparer_nytprin_exclusion_code")
def page_6_paid_preparer_nytprin_exclusion_code(context):
    evidence_text = embedded("NYTPRIN")
    instr = instruction(
        "ny.source_documents.it203xi_2025.section_0024",
        "If you are not required to have a NYTPRIN, enter\nin the NYTPRIN excl. code box one of the specified 2-digit\ncodes listed below that indicates why you are exempt from the\nregistration requirement.",
    )
    nytprin = field(context, "ny.source_documents.it203x_2025_fill_in.page_6.field_61", type="text")
    if nytprin is not None:
        return no_value(evidence=[evidence_text, instr])
    code = choice(
        context,
        "paid_preparer_exemption_code",
        label="NYTPRIN exclusion code",
        options={
            "01": "01 Attorney",
            "02": "02 Employee of attorney",
            "03": "03 CPA",
            "04": "04 Employee of CPA",
            "05": "05 PA (Public Accountant)",
            "06": "06 Employee of PA",
            "07": "07 Enrolled agent",
            "08": "08 Employee of enrolled agent",
            "09": "09 Volunteer tax preparer",
            "10": "10 Employee of business preparing that business’ return",
        },
    )
    if code is None:
        return no_value(evidence=[evidence_text, instr])
    return value(code, evidence=[evidence_text, instr])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_63", type="text", mode="user_entry")
def page_6_paid_preparer_printed_name(context):
    val = fact(
        context,
        "paid_preparer_printed_name",
        type="text",
        label="Preparer’s printed name",
    )
    evidence_text = embedded("Preparer’s printed name")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_64", type="text", mode="user_entry")
def page_6_paid_preparer_firm_name(context):
    val = fact(
        context,
        "paid_preparer_firm_name",
        type="text",
        label="Firm’s name (or yours, if self-employed)",
    )
    evidence_text = embedded("Firm’s name (or yours, if self-employed)")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_65", type="text", mode="user_entry")
def page_6_paid_preparer_address_street(context):
    val = fact(
        context,
        "paid_preparer_address_street",
        type="text",
        label="Address (number and street)",
    )
    evidence_text = embedded("Address")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_66", type="text", mode="user_entry")
def page_6_paid_preparer_address_city_state_zip(context):
    val = fact(
        context,
        "paid_preparer_address_city_state_zip",
        type="text",
        label="Address (city, state, ZIP code)",
    )
    evidence_text = embedded("Address")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_67", type="text", mode="user_entry")
def page_6_paid_preparer_email(context):
    val = fact(
        context,
        "paid_preparer_email",
        type="text",
        label="Paid preparer Email:",
    )
    evidence_text = embedded("Email:")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_68", type="text", mode="user_entry")
def page_6_paid_preparer_ptin_or_ssn(context):
    val = fact(
        context,
        "paid_preparer_ptin_or_ssn",
        type="text",
        label="Preparer’s PTIN or SSN",
    )
    evidence_text = embedded("Preparer’s PTIN or SSN")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_69", type="text", mode="user_entry")
def page_6_paid_preparer_ein(context):
    val = fact(
        context,
        "paid_preparer_ein",
        type="text",
        label="Employer identification number",
    )
    evidence_text = embedded("Employer identification number")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_70", type="date", mode="user_entry")
def page_6_paid_preparer_signature_date(context):
    val = fact(
        context,
        "paid_preparer_signature_date",
        type="date",
        label="Date",
    )
    evidence_text = embedded("Date")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_71", type="text", mode="user_entry")
def page_6_taxpayer_occupation(context):
    val = fact(
        context,
        "taxpayer_occupation",
        type="text",
        label="Your occupation",
    )
    evidence_text = embedded("Your occupation")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_72", type="text", mode="user_entry")
def page_6_spouse_occupation(context):
    val = fact(
        context,
        "spouse_occupation",
        type="text",
        label="Spouse’s signature and occupation (if joint return)",
    )
    evidence_text = embedded("Spouse’s signature and occupation (if joint return)")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_73", type="date", mode="user_entry")
def page_6_taxpayer_signature_date(context):
    val = fact(
        context,
        "taxpayer_signature_date",
        type="date",
        label="Date",
    )
    evidence_text = embedded("Date")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_74", type="text", mode="user_entry")
def page_6_taxpayer_daytime_phone_number_area_code(context):
    val = fact(
        context,
        "taxpayer_daytime_phone_number.area_code",
        type="text",
        label="Daytime phone number (area code)",
    )
    evidence_text = embedded("Daytime phone number")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_75", type="text", mode="user_entry")
def page_6_taxpayer_daytime_phone_number_local_number(context):
    val = fact(
        context,
        "taxpayer_daytime_phone_number.local_number",
        type="text",
        label="Daytime phone number",
    )
    evidence_text = embedded("Daytime phone number")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])

@field_rule(target="ny.source_documents.it203x_2025_fill_in.page_6.field_76", type="text", mode="user_entry")
def page_6_taxpayer_email(context):
    val = fact(
        context,
        "taxpayer_email",
        type="text",
        label="Taxpayer Email:",
    )
    evidence_text = embedded("Email:")
    if val is None:
        return no_value(evidence=[evidence_text])
    return value(val, evidence=[evidence_text])
