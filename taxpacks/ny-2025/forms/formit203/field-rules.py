@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_1",
    type="text",
    mode="user_entry"
)
def fiscal_year_beginning(context):
    beginning = fact(
        context,
        "fiscal_year_begin_date",
        type="date",
        label="Fiscal year beginning"
    )
    return value(beginning, evidence=[embedded("fiscal year beginning")])


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_2",
    type="date",
    mode="user_entry"
)
def fiscal_year_ending(context):
    ending = fact(
        context,
        "fiscal_year_end_date",
        type="date",
        label="Fiscal year ending"
    )
    return value(ending, evidence=[embedded("and ending")])


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_3",
    type="text",
    mode="user_entry"
)
def taxpayer_first_name_and_mi(context):
    name = fact(
        context,
        "taxpayer_first_name",
        type="text",
        label="Your first name and middle initial"
    )
    return value(name, evidence=[embedded("Your first name and middle initial")])


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_4",
    type="text",
    mode="user_entry"
)
def taxpayer_surname(context):
    last_name = fact(
        context,
        "taxpayer_last_name",
        type="text",
        label="Your last name"
    )
    return value(
        last_name,
        evidence=[embedded("Your last name (for a joint return, enter spouse’s name on line below)")]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_5",
    type="date",
    mode="user_entry"
)
def taxpayer_dob(context):
    dob = fact(
        context,
        "taxpayer_date_of_birth",
        type="date",
        label="Your date of birth"
    )
    return value(dob, evidence=[embedded("Your date of birth (mmddyyyy)")])

@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_6",
    type="text",
    mode="user_entry"
)
def taxpayer_ssn(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your Social Security number"
    )
    return value(ssn, evidence=[embedded("Your Social Security number")])


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_7",
    type="text",
    mode="user_entry"
)
def spouse_first_name_and_mi(context):
    name = fact(
        context,
        "spouse_first_name_and_middle_initial",
        type="text",
        label="Spouse’s first name and middle initial"
    )
    return value(name, evidence=[embedded("Spouse’s first name and middle initial")])


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_8",
    type="text",
    mode="user_entry"
)
def spouse_surname(context):
    last_name = fact(
        context,
        "spouse_last_name",
        type="text",
        label="Spouse’s last name"
    )
    return value(last_name, evidence=[embedded("Spouse’s last name")])


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_9",
    type="date",
    mode="user_entry"
)
def spouse_dob(context):
    dob = fact(
        context,
        "spouse_date_of_birth",
        type="date",
        label="Spouse’s date of birth"
    )
    return value(dob, evidence=[embedded("Spouse’s date of birth (mmddyyyy)")])


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_10",
    type="text",
    mode="user_entry"
)
def spouse_social_security_number(context):
    ssn = fact(
        context,
        "spouse_ssn",
        type="text",
        label="Spouse’s Social Security number"
    )
    return value(ssn, evidence=[embedded("Spouse’s Social Security number")])

@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_11",
    type="text",
    mode="user_entry"
)
def mailing_street_address(context):
    street = fact(
        context,
        "mailing_address_street",
        type="text",
        label="Mailing address (number and street or PO Box)"
    )
    return value(
        street,
        evidence=[embedded("Mailing address (see instructions) (number and street or PO Box)")]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_12",
    type="text",
    mode="user_entry"
)
def mailing_apartment_number(context):
    apt = fact(
        context,
        "mailing_address_apartment_number",
        type="text",
        label="Apartment number"
    )
    return value(apt, evidence=[embedded("Apartment number")])


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_13",
    type="text",
    mode="user_entry"
)
def nys_county_residence(context):
    county = fact(
        context,
        "nys_county_of_residence",
        type="text",
        label="New York State county of residence"
    )
    return value(county, evidence=[embedded("New York State county of residence")])


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_14",
    type="text",
    mode="user_entry"
)
def mailing_city_village_post_office(context):
    city = fact(
        context,
        "mailing_address_city",
        type="text",
        label="City, village, or post office"
    )
    return value(city, evidence=[embedded("City, village, or post office")])


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_15",
    type="text",
    mode="user_entry"
)
def mailing_state(context):
    state = fact(
        context,
        "mailing_address_state",
        type="text",
        label="State"
    )
    return value(state, evidence=[embedded("State")])

@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_16",
    type="text",
    mode="user_entry"
)
def mailing_zip_code(context):
    zip_code = fact(
        context,
        "mailing_address_zip_code",
        type="text",
        label="ZIP code"
    )
    return value(zip_code, evidence=[embedded("ZIP code")])


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_17",
    type="text",
    mode="user_entry"
)
def mailing_country(context):
    country = fact(
        context,
        "mailing_address_country",
        type="text",
        label="Country"
    )
    return value(country, evidence=[embedded("Country")])


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_18",
    type="text",
    mode="user_entry"
)
def school_district(context):
    district = fact(
        context,
        "school_district_name",
        type="text",
        label="School district name"
    )
    return value(district, evidence=[embedded("School district name")])


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_19",
    type="text",
    mode="user_entry"
)
def permanent_home_street(context):
    street = fact(
        context,
        "permanent_home_address_street",
        type="text",
        label="Taxpayer’s permanent home address (number and street or rural route)"
    )
    return value(
        street,
        evidence=[embedded("Taxpayer’s permanent home address (see instructions) (no. and street or rural route)")]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_20",
    type="text",
    mode="user_entry"
)
def permanent_home_apt(context):
    apt = fact(
        context,
        "permanent_home_address_apartment_number",
        type="text",
        label="Apartment number"
    )
    return value(apt, evidence=[embedded("Apartment no.")])

@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_21",
    type="text",
    mode="user_entry"
)
def permanent_home_city_village_post_office(context):
    city = fact(
        context,
        "permanent_home_address_city",
        type="text",
        label="City, village, or post office"
    )
    return value(city, evidence=[embedded("City, village, or post office")])


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_22",
    type="text",
    mode="user_entry"
)
def school_district_code(context):
    code = fact(
        context,
        "school_district_code_number",
        type="text",
        label="School district code number"
    )
    return value(
        code,
        evidence=[
            embedded("code number"),
            instruction(
                "ny.source_documents.it203i_2025.section_0022",
                "School district name and code number"
            )
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_23",
    type="text",
    mode="user_entry"
)
def permanent_home_state(context):
    state = fact(
        context,
        "permanent_home_address_state",
        type="text",
        label="State"
    )
    return value(state, evidence=[embedded("State")])


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_24",
    type="text",
    mode="user_entry"
)
def permanent_home_zip_code(context):
    zip_code = fact(
        context,
        "permanent_home_address_zip_code",
        type="text",
        label="ZIP code"
    )
    return value(zip_code, evidence=[embedded("ZIP code")])


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_25",
    type="text",
    mode="user_entry"
)
def permanent_home_country(context):
    country = fact(
        context,
        "permanent_home_address_country",
        type="text",
        label="Country"
    )
    return value(country, evidence=[embedded("Country")])

@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_26",
    type="date",
    mode="user_entry"
)
def taxpayer_death_date(context):
    death_date = fact(
        context,
        "taxpayer_date_of_death",
        type="date",
        label="Taxpayer’s date of death"
    )
    return value(death_date, evidence=[embedded("Taxpayer’s date of death")])


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_27",
    type="date",
    mode="user_entry"
)
def spouse_death_date(context):
    death_date = fact(
        context,
        "spouse_date_of_death",
        type="date",
        label="Spouse’s date of death"
    )
    return value(death_date, evidence=[embedded("Spouse’s date of death")])

@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_28",
    type="choice",
    mode="choice"
)
def filing_status_single(context):
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "head_of_household": "Head of household (with qualifying person)",
            "married_filing_jointly": "Married filing joint return",
            "married_filing_separately": "Married filing separate return",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
            "single": "Single",
        }
    )
    if status == "single":
        return value("single", evidence=[embedded("Single")])
    return no_value(evidence=[embedded("Single")])


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_29",
    type="choice",
    mode="choice"
)
def filing_status_married_filing_jointly(context):
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "head_of_household": "Head of household (with qualifying person)",
            "married_filing_jointly": "Married filing joint return",
            "married_filing_separately": "Married filing separate return",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
            "single": "Single",
        }
    )
    if status == "married_filing_jointly" or status == "married_filing_jointly":
        return value("married_filing_jointly", evidence=[embedded("Married filing joint return")])
    return no_value(evidence=[embedded("Married filing joint return")])


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_30",
    type="choice",
    mode="choice"
)
def filing_status_married_filing_separately(context):
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "head_of_household": "Head of household (with qualifying person)",
            "married_filing_jointly": "Married filing joint return",
            "married_filing_separately": "Married filing separate return",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
            "single": "Single",
        }
    )
    if status == "married_filing_separately" or status == "married_filing_separately":
        return value("married_filing_separately", evidence=[embedded("Married filing separate return")])
    return no_value(evidence=[embedded("Married filing separate return")])


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_31",
    type="choice",
    mode="choice"
)
def filing_status_head_of_household(context):
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "head_of_household": "Head of household (with qualifying person)",
            "married_filing_jointly": "Married filing joint return",
            "married_filing_separately": "Married filing separate return",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
            "single": "Single",
        }
    )
    if status == "head_of_household":
        return value("head_of_household", evidence=[embedded("Head of household (with qualifying person)")])
    return no_value(evidence=[embedded("Head of household (with qualifying person)")])


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_32",
    type="choice",
    mode="choice"
)
def filing_status_qualifying_surviving_spouse(context):
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "head_of_household": "Head of household (with qualifying person)",
            "married_filing_jointly": "Married filing joint return",
            "married_filing_separately": "Married filing separate return",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
            "single": "Single",
        }
    )
    if status == "qualifying_surviving_spouse":
        return value("qualifying_surviving_spouse", evidence=[embedded("Qualifying surviving spouse")])
    return no_value(evidence=[embedded("Qualifying surviving spouse")])

@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_33",
    type="choice",
    mode="choice"
)
def itemized_deductions_federal_yes(context):
    selected = choice(
        context,
        "itemized_deductions_federal_return",
        label="Did you itemize your deductions on your 2025 federal income tax return?",
        options={
            "no": "No",
            "yes": "Yes",
        }
    )
    if selected == "yes":
        return value(
            "yes",
            evidence=[
                embedded("B Did you itemize your deductions on your 2025"),
                embedded("federal income tax return? ....................................... Yes"),
            ]
        )
    return no_value(
        evidence=[
            embedded("B Did you itemize your deductions on your 2025"),
            embedded("federal income tax return? ....................................... Yes"),
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_34",
    type="choice",
    mode="choice"
)
def itemized_deductions_federal_no(context):
    selected = choice(
        context,
        "itemized_deductions_federal_return",
        label="Did you itemize your deductions on your 2025 federal income tax return?",
        options={
            "no": "No",
            "yes": "Yes",
        }
    )
    if selected == "no":
        return value(
            "no",
            evidence=[
                embedded("B Did you itemize your deductions on your 2025"),
                embedded("No"),
            ]
        )
    return no_value(
        evidence=[
            embedded("B Did you itemize your deductions on your 2025"),
            embedded("No"),
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_35",
    type="choice",
    mode="choice"
)
def claimed_as_dependent_federal_yes(context):
    selected = choice(
        context,
        "taxpayer_can_be_claimed_as_dependent",
        label="Can you be claimed as a dependent on another taxpayer’s federal return?",
        options={
            "no": "No",
            "yes": "Yes",
        }
    )
    if selected == "yes":
        return value(
            "yes",
            evidence=[
                embedded("C Can you be claimed as a dependent on another"),
                embedded("taxpayer’s federal return? ........................................ Yes"),
            ]
        )
    return no_value(
        evidence=[
            embedded("C Can you be claimed as a dependent on another"),
            embedded("taxpayer’s federal return? ........................................ Yes"),
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_36",
    type="choice",
    mode="choice"
)
def claimed_as_dependent_federal_no(context):
    selected = choice(
        context,
        "taxpayer_can_be_claimed_as_dependent",
        label="Can you be claimed as a dependent on another taxpayer’s federal return?",
        options={
            "no": "No",
            "yes": "Yes",
        }
    )
    if selected == "no":
        return value(
            "no",
            evidence=[
                embedded("C Can you be claimed as a dependent on another"),
                embedded("No"),
            ]
        )
    return no_value(
        evidence=[
            embedded("C Can you be claimed as a dependent on another"),
            embedded("No"),
        ]
    )

@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_37",
    type="choice",
    mode="choice"
)
def financial_account_foreign_country_yes(context):
    selected = choice(
        context,
        "financial_account_foreign_country",
        label="Did you have a financial account located in a foreign country?",
        options={
            "no": "No",
            "yes": "Yes",
        }
    )
    if selected == "yes":
        return value(
            "yes",
            evidence=[
                embedded("D1 Did you have a financial account located in a"),
                embedded("foreign country? ....................................................... Yes"),
            ]
        )
    return no_value(
        evidence=[
            embedded("D1 Did you have a financial account located in a"),
            embedded("foreign country? ....................................................... Yes"),
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_38",
    type="choice",
    mode="choice"
)
def financial_account_foreign_country_no(context):
    selected = choice(
        context,
        "financial_account_foreign_country",
        label="Did you have a financial account located in a foreign country?",
        options={
            "no": "No",
            "yes": "Yes",
        }
    )
    if selected == "no":
        return value(
            "no",
            evidence=[
                embedded("D1 Did you have a financial account located in a"),
                embedded("foreign country? ....................................................... Yes"),
                embedded("No"),
            ]
        )
    return no_value(
        evidence=[
            embedded("D1 Did you have a financial account located in a"),
            embedded("foreign country? ....................................................... Yes"),
            embedded("No"),
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_39",
    type="choice",
    mode="choice"
)
def yonkers_maintain_living_quarters_yes(context):
    selected = choice(
        context,
        "yonkers_maintain_living_quarters",
        label="Did you or your spouse maintain living quarters in Yonkers for any part of 2025?",
        options={
            "no": "No",
            "yes": "Yes",
        }
    )
    if selected == "yes":
        return value(
            "yes",
            evidence=[
                embedded("D2 (1) Did you or your spouse maintain living quarters"),
                embedded("in Yonkers for any part of 2025?................ Yes"),
            ]
        )
    return no_value(
        evidence=[
            embedded("D2 (1) Did you or your spouse maintain living quarters"),
            embedded("in Yonkers for any part of 2025?................ Yes"),
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_40",
    type="choice",
    mode="choice"
)
def yonkers_maintain_living_quarters_no(context):
    selected = choice(
        context,
        "yonkers_maintain_living_quarters",
        label="Did you or your spouse maintain living quarters in Yonkers for any part of 2025?",
        options={
            "no": "No",
            "yes": "Yes",
        }
    )
    if selected == "no":
        return value(
            "no",
            evidence=[
                embedded("D2 (1) Did you or your spouse maintain living quarters"),
                embedded("in Yonkers for any part of 2025?................ Yes"),
                embedded("No"),
            ]
        )
    return no_value(
        evidence=[
            embedded("D2 (1) Did you or your spouse maintain living quarters"),
            embedded("in Yonkers for any part of 2025?................ Yes"),
            embedded("No"),
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_41",
    type="whole_number",
    mode="user_entry"
)
def yonkers_months_lived_taxpayer(context):
    months = fact(
        context,
        "yonkers_months_lived_taxpayer",
        type="whole_number",
        label="Number of months you lived in Yonkers in 2025"
    )
    return value(
        months,
        evidence=[embedded("(2) Number of months you lived in Yonkers in 2025 ....")]
    )

@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_42",
    type="whole_number",
    mode="user_entry"
)
def yonkers_months_lived_spouse(context):
    months = fact(
        context,
        "yonkers_months_lived_spouse",
        type="whole_number",
        label="Number of months your spouse lived in Yonkers in 2025"
    )
    return value(
        months,
        evidence=[embedded("(3) Number of months your spouse lived in Yonkers in 2025")]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_43",
    type="choice",
    mode="choice"
)
def yonkers_work_not_living_yes(context):
    selected = choice(
        context,
        "yonkers_work_not_living",
        label="Did you or your spouse work in Yonkers while not living in Yonkers for any part of 2025?",
        options={
            "no": "No",
            "yes": "Yes",
        }
    )
    if selected == "yes":
        return value(
            "yes",
            evidence=[
                embedded("(4) Did you or your spouse work in Yonkers while"),
                embedded("not living in Yonkers for any part of 2025? ..Yes"),
            ]
        )
    return no_value(
        evidence=[
            embedded("(4) Did you or your spouse work in Yonkers while"),
            embedded("not living in Yonkers for any part of 2025? ..Yes"),
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_44",
    type="choice",
    mode="choice"
)
def yonkers_work_not_living_no(context):
    selected = choice(
        context,
        "yonkers_work_not_living",
        label="Did you or your spouse work in Yonkers while not living in Yonkers for any part of 2025?",
        options={
            "no": "No",
            "yes": "Yes",
        }
    )
    if selected == "no":
        return value(
            "no",
            evidence=[
                embedded("(4) Did you or your spouse work in Yonkers while"),
                embedded("not living in Yonkers for any part of 2025? ..Yes"),
                embedded("No"),
            ]
        )
    return no_value(
        evidence=[
            embedded("(4) Did you or your spouse work in Yonkers while"),
            embedded("not living in Yonkers for any part of 2025? ..Yes"),
            embedded("No"),
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_45",
    type="whole_number",
    mode="user_entry"
)
def nyc_months_lived_taxpayer(context):
    months = fact(
        context,
        "nyc_months_lived_taxpayer",
        type="whole_number",
        label="Number of months you lived in NYC in 2025"
    )
    return value(
        months,
        evidence=[embedded("(1) Number of months you lived in NYC in 2025")]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_46",
    type="whole_number",
    mode="user_entry"
)
def nyc_months_lived_spouse(context):
    months = fact(
        context,
        "nyc_months_lived_spouse",
        type="whole_number",
        label="Number of months your spouse lived in NYC in 2025"
    )
    return value(
        months,
        evidence=[
            embedded("(2) Number of months your spouse lived"),
            embedded("in NYC in 2025"),
        ]
    )

@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_47",
    type="text",
    mode="user_entry"
)
def special_condition_code_1(context):
    code = fact(
        context,
        "special_condition_code.code_1",
        type="text",
        label="Special condition code (first code)"
    )
    return value(
        code,
        evidence=[
            embedded("F Enter your 2‑character special condition"),
            embedded("codes if applicable")
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_48",
    type="text",
    mode="user_entry"
)
def special_condition_code_2(context):
    code = fact(
        context,
        "special_condition_code.code_2",
        type="text",
        label="Special condition code (second code)"
    )
    return value(
        code,
        evidence=[
            embedded("F Enter your 2‑character special condition"),
            embedded("codes if applicable")
        ]
    )

@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_49",
    type="date",
    mode="user_entry"
)
def part_year_move_date(context):
    move_date = fact(
        context,
        "part_year_move_date",
        type="date",
        label="Enter the date you moved into or out of NYS"
    )
    return value(move_date, evidence=[embedded("Enter the date you moved into")])


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_50",
    type="choice",
    mode="choice"
)
def part_year_status_last_day_lived_in_nys(context):
    status = choice(
        context,
        "nys_part_year_last_day_status",
        label="On the last day of the tax year (mark an X in one box)",
        options={
            "lived_in_nys": "1) Lived in NYS",
            "lived_outside_nys_no_nys_income": "3) Lived outside NYS; received no income from NYS sources during nonresident period",
            "lived_outside_nys_with_nys_income": "2) Lived outside NYS; received income from NYS sources during nonresident period",
        }
    )
    if status == "lived_in_nys":
        return value("lived_in_nys", evidence=[embedded("1) Lived in NYS")])
    return no_value(evidence=[embedded("1) Lived in NYS")])


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_51",
    type="choice",
    mode="choice"
)
def part_year_status_last_day_outside_with_income(context):
    status = choice(
        context,
        "nys_part_year_last_day_status",
        label="On the last day of the tax year (mark an X in one box)",
        options={
            "lived_in_nys": "1) Lived in NYS",
            "lived_outside_nys_no_nys_income": "3) Lived outside NYS; received no income from NYS sources during nonresident period",
            "lived_outside_nys_with_nys_income": "2) Lived outside NYS; received income from NYS sources during nonresident period",
        }
    )
    if status == "lived_outside_nys_with_nys_income":
        return value(
            "lived_outside_nys_with_nys_income",
            evidence=[
                embedded("2) Lived outside NYS; received income from"),
                embedded("NYS sources during nonresident period"),
            ]
        )
    return no_value(
        evidence=[
            embedded("2) Lived outside NYS; received income from"),
            embedded("NYS sources during nonresident period"),
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_52",
    type="choice",
    mode="choice"
)
def part_year_status_last_day_outside_no_income(context):
    status = choice(
        context,
        "nys_part_year_last_day_status",
        label="On the last day of the tax year (mark an X in one box)",
        options={
            "lived_in_nys": "1) Lived in NYS",
            "lived_outside_nys_no_nys_income": "3) Lived outside NYS; received no income from NYS sources during nonresident period",
            "lived_outside_nys_with_nys_income": "2) Lived outside NYS; received income from NYS sources during nonresident period",
        }
    )
    if status == "lived_outside_nys_no_nys_income":
        return value(
            "lived_outside_nys_no_nys_income",
            evidence=[
                embedded("3) Lived outside NYS; received no income from"),
                embedded("NYS sources during nonresident period"),
            ]
        )
    return no_value(
        evidence=[
            embedded("3) Lived outside NYS; received no income from"),
            embedded("NYS sources during nonresident period"),
        ]
    )

@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_53",
    type="choice",
    mode="choice"
)
def nys_maintain_living_quarters_yes(context):
    selected = choice(
        context,
        "nys_maintain_living_quarters",
        label="Did you or your spouse maintain living quarters in NYS in 2025?",
        options={
            "no": "No",
            "yes": "Yes",
        }
    )
    if selected == "yes":
        return value(
            "yes",
            evidence=[
                embedded("H Did you or your spouse maintain"),
                embedded("living quarters in NYS in 2025?...................Yes"),
            ]
        )
    return no_value(
        evidence=[
            embedded("H Did you or your spouse maintain"),
            embedded("living quarters in NYS in 2025?...................Yes"),
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_54",
    type="choice",
    mode="choice"
)
def nys_maintain_living_quarters_no(context):
    selected = choice(
        context,
        "nys_maintain_living_quarters",
        label="Did you or your spouse maintain living quarters in NYS in 2025?",
        options={
            "no": "No",
            "yes": "Yes",
        }
    )
    if selected == "no":
        return value(
            "no",
            evidence=[
                embedded("H Did you or your spouse maintain"),
                embedded("living quarters in NYS in 2025?...................Yes"),
                embedded("No"),
            ]
        )
    return no_value(
        evidence=[
            embedded("H Did you or your spouse maintain"),
            embedded("living quarters in NYS in 2025?...................Yes"),
            embedded("No"),
        ]
    )

@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_55",
    type="text",
    mode="user_entry"
)
def dependent_1_first_name_and_mi(context):
    val = fact(
        context,
        "dependent_first_name_and_middle_initial.dependent_1",
        type="text",
        label="First name and middle initial"
    )
    return value(
        val,
        evidence=[
            embedded("I Dependent information"),
            embedded("First name and middle initial"),
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_56",
    type="text",
    mode="user_entry"
)
def dependent_1_last_name(context):
    val = fact(
        context,
        "dependent_last_name.dependent_1",
        type="text",
        label="Last name"
    )
    return value(
        val,
        evidence=[
            embedded("I Dependent information"),
            embedded("Last name"),
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_57",
    type="text",
    mode="user_entry"
)
def dependent_1_relationship(context):
    val = fact(
        context,
        "dependent_relationship.dependent_1",
        type="text",
        label="Relationship"
    )
    return value(
        val,
        evidence=[
            embedded("I Dependent information"),
            embedded("Relationship"),
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_58",
    type="text",
    mode="user_entry"
)
def dependent_1_ssn(context):
    val = fact(
        context,
        "dependent_ssn.dependent_1",
        type="text",
        label="Social Security number"
    )
    return value(
        val,
        evidence=[
            embedded("I Dependent information"),
            embedded("Social Security number"),
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_59",
    type="date",
    mode="user_entry"
)
def dependent_1_date_of_birth(context):
    val = fact(
        context,
        "dependent_date_of_birth.dependent_1",
        type="date",
        label="Date of birth (mmddyyyy)"
    )
    return value(
        val,
        evidence=[
            embedded("I Dependent information"),
            embedded("Date of birth (mmddyyyy)"),
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_60",
    type="text",
    mode="user_entry"
)
def dependent_2_first_name_and_mi(context):
    val = fact(
        context,
        "dependent_first_name_and_middle_initial.dependent_2",
        type="text",
        label="First name and middle initial"
    )
    return value(
        val,
        evidence=[
            embedded("I Dependent information"),
            embedded("First name and middle initial"),
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_61",
    type="text",
    mode="user_entry"
)
def dependent_2_last_name(context):
    val = fact(
        context,
        "dependent_last_name.dependent_2",
        type="text",
        label="Last name"
    )
    return value(
        val,
        evidence=[
            embedded("I Dependent information"),
            embedded("Last name"),
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_62",
    type="text",
    mode="user_entry"
)
def dependent_2_relationship(context):
    val = fact(
        context,
        "dependent_relationship.dependent_2",
        type="text",
        label="Relationship"
    )
    return value(
        val,
        evidence=[
            embedded("I Dependent information"),
            embedded("Relationship"),
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_63",
    type="text",
    mode="user_entry"
)
def dependent_2_ssn(context):
    val = fact(
        context,
        "dependent_ssn.dependent_2",
        type="text",
        label="Social Security number"
    )
    return value(
        val,
        evidence=[
            embedded("I Dependent information"),
            embedded("Social Security number"),
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_64",
    type="date",
    mode="user_entry"
)
def dependent_2_date_of_birth(context):
    val = fact(
        context,
        "dependent_date_of_birth.dependent_2",
        type="date",
        label="Date of birth (mmddyyyy)"
    )
    return value(
        val,
        evidence=[
            embedded("I Dependent information"),
            embedded("Date of birth (mmddyyyy)"),
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_65",
    type="text",
    mode="user_entry"
)
def dependent_3_first_name_and_mi(context):
    val = fact(
        context,
        "dependent_first_name_and_middle_initial.dependent_3",
        type="text",
        label="First name and middle initial"
    )
    return value(
        val,
        evidence=[
            embedded("First name and middle initial"),
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_66",
    type="text",
    mode="user_entry"
)
def dependent_3_last_name(context):
    val = fact(
        context,
        "dependent_last_name.dependent_3",
        type="text",
        label="Last name"
    )
    return value(
        val,
        evidence=[
            embedded("Last name"),
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_67",
    type="text",
    mode="user_entry"
)
def dependent_3_relationship(context):
    val = fact(
        context,
        "dependent_relationship.dependent_3",
        type="text",
        label="Relationship"
    )
    return value(
        val,
        evidence=[
            embedded("Relationship"),
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_68",
    type="text",
    mode="user_entry"
)
def dependent_3_ssn(context):
    val = fact(
        context,
        "dependent_ssn.dependent_3",
        type="text",
        label="Social Security number"
    )
    return value(
        val,
        evidence=[
            embedded("Social Security number"),
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_69",
    type="date",
    mode="user_entry"
)
def dependent_3_date_of_birth(context):
    val = fact(
        context,
        "dependent_date_of_birth.dependent_3",
        type="date",
        label="Date of birth (mmddyyyy)"
    )
    return value(
        val,
        evidence=[
            embedded("Date of birth (mmddyyyy)"),
        ]
    )

@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_70",
    type="text",
    mode="user_entry"
)
def dependent_4_first_name_and_mi(context):
    val = fact(
        context,
        "dependent_first_name_and_middle_initial.dependent_4",
        type="text",
        label="First name and middle initial"
    )
    return value(
        val,
        evidence=[embedded("First name and middle initial")]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_71",
    type="text",
    mode="user_entry"
)
def dependent_4_last_name(context):
    val = fact(
        context,
        "dependent_last_name.dependent_4",
        type="text",
        label="Last name"
    )
    return value(
        val,
        evidence=[embedded("Last name")]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_72",
    type="text",
    mode="user_entry"
)
def dependent_4_relationship(context):
    val = fact(
        context,
        "dependent_relationship.dependent_4",
        type="text",
        label="Relationship"
    )
    return value(
        val,
        evidence=[embedded("Relationship")]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_73",
    type="text",
    mode="user_entry"
)
def dependent_4_ssn(context):
    val = fact(
        context,
        "dependent_ssn.dependent_4",
        type="text",
        label="Social Security number"
    )
    return value(
        val,
        evidence=[embedded("Social Security number")]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_74",
    type="date",
    mode="user_entry"
)
def dependent_4_date_of_birth(context):
    val = fact(
        context,
        "dependent_date_of_birth.dependent_4",
        type="date",
        label="Date of birth (mmddyyyy)"
    )
    return value(
        val,
        evidence=[embedded("Date of birth (mmddyyyy)")]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_75",
    type="text",
    mode="user_entry"
)
def dependent_5_first_name_and_mi(context):
    val = fact(
        context,
        "dependent_first_name_and_middle_initial.dependent_5",
        type="text",
        label="First name and middle initial"
    )
    return value(
        val,
        evidence=[
            embedded("I Dependent information"),
            embedded("First name and middle initial"),
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_76",
    type="text",
    mode="user_entry"
)
def dependent_5_last_name(context):
    val = fact(
        context,
        "dependent_last_name.dependent_5",
        type="text",
        label="Last name"
    )
    return value(
        val,
        evidence=[
            embedded("I Dependent information"),
            embedded("Last name"),
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_77",
    type="text",
    mode="user_entry"
)
def dependent_5_relationship(context):
    val = fact(
        context,
        "dependent_relationship.dependent_5",
        type="text",
        label="Relationship"
    )
    return value(
        val,
        evidence=[
            embedded("I Dependent information"),
            embedded("Relationship"),
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_78",
    type="text",
    mode="user_entry"
)
def dependent_5_ssn(context):
    val = fact(
        context,
        "dependent_ssn.dependent_5",
        type="text",
        label="Social Security number"
    )
    return value(
        val,
        evidence=[
            embedded("I Dependent information"),
            embedded("Social Security number"),
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_79",
    type="date",
    mode="user_entry"
)
def dependent_5_date_of_birth(context):
    val = fact(
        context,
        "dependent_date_of_birth.dependent_5",
        type="date",
        label="Date of birth (mmddyyyy)"
    )
    return value(
        val,
        evidence=[
            embedded("I Dependent information"),
            embedded("Date of birth (mmddyyyy)"),
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_80",
    type="text",
    mode="user_entry"
)
def dependent_6_first_name_and_mi(context):
    val = fact(
        context,
        "dependent_first_name_and_middle_initial.dependent_6",
        type="text",
        label="First name and middle initial"
    )
    return value(
        val,
        evidence=[
            embedded("I Dependent information"),
            embedded("First name and middle initial"),
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_81",
    type="text",
    mode="user_entry"
)
def dependent_6_last_name(context):
    val = fact(
        context,
        "dependent_last_name.dependent_6",
        type="text",
        label="Last name"
    )
    return value(
        val,
        evidence=[
            embedded("I Dependent information"),
            embedded("Last name"),
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_82",
    type="text",
    mode="user_entry"
)
def dependent_6_relationship(context):
    val = fact(
        context,
        "dependent_relationship.dependent_6",
        type="text",
        label="Relationship"
    )
    return value(
        val,
        evidence=[
            embedded("I Dependent information"),
            embedded("Relationship"),
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_83",
    type="text",
    mode="user_entry"
)
def dependent_6_ssn(context):
    val = fact(
        context,
        "dependent_ssn.dependent_6",
        type="text",
        label="Social Security number"
    )
    return value(
        val,
        evidence=[
            embedded("I Dependent information"),
            embedded("Social Security number"),
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_84",
    type="date",
    mode="user_entry"
)
def dependent_6_date_of_birth(context):
    val = fact(
        context,
        "dependent_date_of_birth.dependent_6",
        type="date",
        label="Date of birth (mmddyyyy)"
    )
    return value(
        val,
        evidence=[
            embedded("I Dependent information"),
            embedded("Date of birth (mmddyyyy)"),
        ]
    )

@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_1.field_85",
    type="boolean",
    mode="user_entry"
)
def more_than_six_dependents(context):
    has_more = fact(
        context,
        "more_than_6_dependents",
        type="boolean",
        label="If more than 6 dependents, mark an X in the box."
    )
    return value(
        has_more,
        evidence=[embedded("If more than 6 dependents, mark an X in the box.")]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_2.field_1",
    type="text",
    mode="user_entry"
)
def taxpayer_ssn_page_2(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Enter your Social Security number"
    )
    return value(ssn, evidence=[embedded("Enter your Social Security number")])


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_2.field_2",
    type="money",
    mode="user_entry"
)
def wages_salaries_tips_federal(context):
    wages = fact(
        context,
        "wages_salaries_tips.federal",
        type="money",
        label="Wages, salaries, tips, etc. (Federal amount)"
    )
    return value(
        wages,
        evidence=[
            embedded("1 Wages, salaries, tips, etc."),
            embedded("Federal amount")
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_2.field_3",
    type="money",
    mode="user_entry"
)
def wages_salaries_tips_nys(context):
    wages = fact(
        context,
        "wages_salaries_tips.nys",
        type="money",
        label="Wages, salaries, tips, etc. (New York State amount)"
    )
    return value(
        wages,
        evidence=[
            embedded("1 Wages, salaries, tips, etc."),
            embedded("New York State amount")
        ]
    )

@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_2.field_4",
    type="money",
    mode="user_entry"
)
def taxable_interest_income_federal(context):
    interest = fact(
        context,
        "taxable_interest",
        type="money",
        label="Taxable interest income (Federal amount)"
    )
    return value(
        interest,
        evidence=[
            embedded("2 Taxable interest income"),
            embedded("Federal amount")
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_2.field_5",
    type="money",
    mode="user_entry"
)
def taxable_interest_income_nys(context):
    interest = fact(
        context,
        "taxable_interest_income.nys",
        type="money",
        label="Taxable interest income (New York State amount)"
    )
    return value(
        interest,
        evidence=[
            embedded("2 Taxable interest income"),
            embedded("New York State amount")
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_2.field_6",
    type="money",
    mode="user_entry"
)
def ordinary_dividends_federal(context):
    dividends = fact(
        context,
        "ordinary_dividends",
        type="money",
        label="Ordinary dividends (Federal amount)"
    )
    return value(
        dividends,
        evidence=[
            embedded("3 Ordinary dividends"),
            embedded("Federal amount")
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_2.field_7",
    type="money",
    mode="user_entry"
)
def ordinary_dividends_nys(context):
    dividends = fact(
        context,
        "ordinary_dividends.nys",
        type="money",
        label="Ordinary dividends (New York State amount)"
    )
    return value(
        dividends,
        evidence=[
            embedded("3 Ordinary dividends"),
            embedded("New York State amount")
        ]
    )

@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_2.field_8",
    type="money",
    mode="user_entry"
)
def taxable_refunds_credits_offsets_federal(context):
    amount = fact(
        context,
        "taxable_refunds_credits_offsets_of_state_and_local_income_taxes.federal",
        type="money",
        label="Taxable refunds, credits, or offsets of state and local income taxes (Federal amount)"
    )
    return value(
        amount,
        evidence=[
            embedded("4 Taxable refunds, credits, or offsets of state and local"),
            embedded("income taxes (also enter on line 24)"),
            embedded("Federal amount")
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_2.field_9",
    type="money",
    mode="user_entry"
)
def taxable_refunds_credits_offsets_nys(context):
    amount = fact(
        context,
        "taxable_refunds_credits_offsets_of_state_and_local_income_taxes.nys",
        type="money",
        label="Taxable refunds, credits, or offsets of state and local income taxes (New York State amount)"
    )
    return value(
        amount,
        evidence=[
            embedded("4 Taxable refunds, credits, or offsets of state and local"),
            embedded("income taxes (also enter on line 24)"),
            embedded("New York State amount")
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_2.field_10",
    type="money",
    mode="user_entry"
)
def alimony_received_federal(context):
    amount = fact(
        context,
        "alimony_received.federal",
        type="money",
        label="Alimony received (Federal amount)"
    )
    return value(
        amount,
        evidence=[
            embedded("5 Alimony received"),
            embedded("Federal amount")
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_2.field_11",
    type="money",
    mode="user_entry"
)
def alimony_received_nys(context):
    amount = fact(
        context,
        "alimony_received.nys",
        type="money",
        label="Alimony received (New York State amount)"
    )
    return value(
        amount,
        evidence=[
            embedded("5 Alimony received"),
            embedded("New York State amount")
        ]
    )

@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_2.field_12",
    type="money",
    mode="user_entry"
)
def business_income_or_loss_federal(context):
    amount = fact(
        context,
        "business_income_or_loss.federal",
        type="money",
        label="Business income or loss (Federal amount)"
    )
    return value(
        amount,
        evidence=[
            embedded("6 Business income or loss (submit a copy of federal Sch. C, Form 1040)"),
            embedded("Federal amount")
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_2.field_13",
    type="money",
    mode="user_entry"
)
def business_income_or_loss_nys(context):
    amount = fact(
        context,
        "business_income_or_loss.nys",
        type="money",
        label="Business income or loss (New York State amount)"
    )
    return value(
        amount,
        evidence=[
            embedded("6 Business income or loss (submit a copy of federal Sch. C, Form 1040)"),
            embedded("New York State amount")
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_2.field_14",
    type="money",
    mode="user_entry"
)
def capital_gain_or_loss_federal(context):
    amount = fact(
        context,
        "capital_gain_or_loss.federal",
        type="money",
        label="Capital gain or loss (Federal amount)"
    )
    return value(
        amount,
        evidence=[
            embedded("7 Capital gain or loss (if required, submit a copy of federal Sch. D, Form 1040)"),
            embedded("Federal amount")
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_2.field_15",
    type="money",
    mode="user_entry"
)
def capital_gain_or_loss_nys(context):
    amount = fact(
        context,
        "capital_gain_or_loss.nys",
        type="money",
        label="Capital gain or loss (New York State amount)"
    )
    return value(
        amount,
        evidence=[
            embedded("7 Capital gain or loss (if required, submit a copy of federal Sch. D, Form 1040)"),
            embedded("New York State amount")
        ]
    )

@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_2.field_16",
    type="money",
    mode="user_entry"
)
def other_gains_or_losses_federal(context):
    amount = fact(
        context,
        "other_gains_or_losses.federal",
        type="money",
        label="Other gains or losses (Federal amount)"
    )
    return value(
        amount,
        evidence=[
            embedded("8 Other gains or losses (submit a copy of federal Form\u202f4797)"),
            embedded("Federal amount")
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_2.field_17",
    type="money",
    mode="user_entry"
)
def other_gains_or_losses_nys(context):
    amount = fact(
        context,
        "other_gains_or_losses.nys",
        type="money",
        label="Other gains or losses (New York State amount)"
    )
    return value(
        amount,
        evidence=[
            embedded("8 Other gains or losses (submit a copy of federal Form\u202f4797)"),
            embedded("New York State amount")
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_2.field_18",
    type="boolean",
    mode="user_entry"
)
def ira_distributions_beneficiary(context):
    beneficiary = fact(
        context,
        "ira_distributions_beneficiary",
        type="boolean",
        label="Taxable amount of IRA distributions. Beneficiaries: mark X in box"
    )
    return value(
        beneficiary,
        evidence=[embedded("9 Taxable amount of IRA distributions. Beneficiaries: mark X in box")]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_2.field_19",
    type="money",
    mode="user_entry"
)
def taxable_ira_distributions_federal(context):
    amount = fact(
        context,
        "taxable_ira_distributions.federal",
        type="money",
        label="Taxable amount of IRA distributions (Federal amount)"
    )
    return value(
        amount,
        evidence=[
            embedded("9 Taxable amount of IRA distributions. Beneficiaries: mark X in box"),
            embedded("Federal amount")
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_2.field_20",
    type="money",
    mode="user_entry"
)
def taxable_ira_distributions_nys(context):
    amount = fact(
        context,
        "taxable_ira_distributions.nys",
        type="money",
        label="Taxable amount of IRA distributions (New York State amount)"
    )
    return value(
        amount,
        evidence=[
            embedded("9 Taxable amount of IRA distributions. Beneficiaries: mark X in box"),
            embedded("New York State amount")
        ]
    )

@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_2.field_21",
    type="boolean",
    mode="user_entry"
)
def pensions_annuities_beneficiary(context):
    beneficiary = fact(
        context,
        "pensions_annuities_beneficiary",
        type="boolean",
        label="Taxable amount of pensions/annuities. Beneficiaries: mark X in box"
    )
    return value(
        beneficiary,
        evidence=[embedded("10 Taxable amount of pensions/annuities. Beneficiaries: mark X in box")]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_2.field_22",
    type="money",
    mode="user_entry"
)
def taxable_pensions_annuities_federal(context):
    amount = fact(
        context,
        "taxable_pensions_annuities.federal",
        type="money",
        label="Taxable amount of pensions/annuities (Federal amount)"
    )
    return value(
        amount,
        evidence=[
            embedded("10 Taxable amount of pensions/annuities. Beneficiaries: mark X in box"),
            embedded("Federal amount")
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_2.field_23",
    type="money",
    mode="user_entry"
)
def taxable_pensions_annuities_nys(context):
    amount = fact(
        context,
        "taxable_pensions_annuities.nys",
        type="money",
        label="Taxable amount of pensions/annuities (New York State amount)"
    )
    return value(
        amount,
        evidence=[
            embedded("10 Taxable amount of pensions/annuities. Beneficiaries: mark X in box"),
            embedded("New York State amount")
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_2.field_24",
    type="money",
    mode="user_entry"
)
def rental_real_estate_royalties_partnerships_s_corps_trusts_federal(context):
    amount = fact(
        context,
        "rental_real_estate_royalties_partnerships_s_corporations_trusts.federal",
        type="money",
        label="Rental real estate, royalties, partnerships, S corporations, trusts, etc. (Federal amount)"
    )
    return value(
        amount,
        evidence=[
            embedded("trusts, etc. (submit a copy of federal Schedule E, Form 1040)"),
            embedded("Federal amount")
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_2.field_25",
    type="money",
    mode="user_entry"
)
def rental_real_estate_royalties_partnerships_s_corps_trusts_nys(context):
    amount = fact(
        context,
        "rental_real_estate_royalties_partnerships_s_corporations_trusts.nys",
        type="money",
        label="Rental real estate, royalties, partnerships, S corporations, trusts, etc. (New York State amount)"
    )
    return value(
        amount,
        evidence=[
            embedded("trusts, etc. (submit a copy of federal Schedule E, Form 1040)"),
            embedded("New York State amount")
        ]
    )

@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_2.field_26",
    type="money",
    mode="user_entry"
)
def rental_real_estate_in_line_11(context):
    amount = fact(
        context,
        "rental_real_estate_included_in_line_11",
        type="money",
        label="Rental real estate included in line 11 (federal amount)"
    )
    return value(
        amount,
        evidence=[
            embedded("12  Rental real estate included"),
            embedded("in line 11 (federal amount) 12.")
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_2.field_27",
    type="money",
    mode="user_entry"
)
def farm_income_or_loss_federal(context):
    amount = fact(
        context,
        "farm_income_or_loss.federal",
        type="money",
        label="Farm income or loss (submit a copy of federal Sch. F, Form 1040)"
    )
    return value(
        amount,
        evidence=[
            embedded("13 Farm income or loss (submit a copy of federal Sch. F, Form\u202f1040)."),
            embedded("Federal amount")
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_2.field_28",
    type="money",
    mode="user_entry"
)
def farm_income_or_loss_nys(context):
    amount = fact(
        context,
        "farm_income_or_loss.nys",
        type="money",
        label="Farm income or loss (submit a copy of federal Sch. F, Form 1040)"
    )
    return value(
        amount,
        evidence=[
            embedded("13 Farm income or loss (submit a copy of federal Sch. F, Form\u202f1040)."),
            embedded("New York State amount")
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_2.field_29",
    type="money",
    mode="user_entry"
)
def unemployment_compensation_federal(context):
    amount = fact(
        context,
        "unemployment_compensation.federal",
        type="money",
        label="Unemployment compensation"
    )
    return value(
        amount,
        evidence=[
            embedded("14 Unemployment compensation........................................."),
            embedded("Federal amount")
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_2.field_30",
    type="money",
    mode="user_entry"
)
def unemployment_compensation_nys(context):
    amount = fact(
        context,
        "unemployment_compensation.nys",
        type="money",
        label="Unemployment compensation"
    )
    return value(
        amount,
        evidence=[
            embedded("14 Unemployment compensation........................................."),
            embedded("New York State amount")
        ]
    )

@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_2.field_31",
    type="money",
    mode="user_entry"
)
def taxable_social_security_benefits_federal(context):
    amount = fact(
        context,
        "taxable_social_security_benefits.federal",
        type="money",
        label="Taxable amount of Social Security benefits (Federal amount)"
    )
    return value(
        amount,
        evidence=[
            embedded("15 Taxable amount of Social Security benefits (also enter on line 26). 15"),
            embedded("Federal amount")
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_2.field_32",
    type="money",
    mode="user_entry"
)
def taxable_social_security_benefits_nys(context):
    amount = fact(
        context,
        "taxable_social_security_benefits.nys",
        type="money",
        label="Taxable amount of Social Security benefits (New York State amount)"
    )
    return value(
        amount,
        evidence=[
            embedded("15 Taxable amount of Social Security benefits (also enter on line 26). 15"),
            embedded("New York State amount")
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_2.field_33",
    type="text",
    mode="user_entry"
)
def other_income_identify(context):
    description = fact(
        context,
        "other_income_description",
        type="text",
        label="Other income Identify:"
    )
    return value(
        description,
        evidence=[embedded("16 Other income Identify:")]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_2.field_34",
    type="money",
    mode="user_entry"
)
def other_income_federal(context):
    amount = fact(
        context,
        "other_income.federal",
        type="money",
        label="Other income (Federal amount)"
    )
    return value(
        amount,
        evidence=[
            embedded("16 Other income Identify:"),
            embedded("Federal amount")
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_2.field_35",
    type="money",
    mode="user_entry"
)
def other_income_nys(context):
    amount = fact(
        context,
        "other_income.nys",
        type="money",
        label="Other income (New York State amount)"
    )
    return value(
        amount,
        evidence=[
            embedded("16 Other income Identify:"),
            embedded("New York State amount")
        ]
    )

@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_2.field_36",
    type="money",
    mode="calculated",
    provides="total_income"
)
def total_income_federal(context):
    line_1 = field(context, "ny.source_documents.it203_2025_fill_in.page_2.field_2", type="money", blank="zero")
    line_2 = field(context, "ny.source_documents.it203_2025_fill_in.page_2.field_4", type="money", blank="zero")
    line_3 = field(context, "ny.source_documents.it203_2025_fill_in.page_2.field_6", type="money", blank="zero")
    line_4 = field(context, "ny.source_documents.it203_2025_fill_in.page_2.field_8", type="money", blank="zero")
    line_5 = field(context, "ny.source_documents.it203_2025_fill_in.page_2.field_10", type="money", blank="zero")
    line_6 = field(context, "ny.source_documents.it203_2025_fill_in.page_2.field_12", type="money", blank="zero")
    line_7 = field(context, "ny.source_documents.it203_2025_fill_in.page_2.field_14", type="money", blank="zero")
    line_8 = field(context, "ny.source_documents.it203_2025_fill_in.page_2.field_16", type="money", blank="zero")
    line_9 = field(context, "ny.source_documents.it203_2025_fill_in.page_2.field_19", type="money", blank="zero")
    line_10 = field(context, "ny.source_documents.it203_2025_fill_in.page_2.field_22", type="money", blank="zero")
    line_11 = field(context, "ny.source_documents.it203_2025_fill_in.page_2.field_24", type="money", blank="zero")
    line_13 = field(context, "ny.source_documents.it203_2025_fill_in.page_2.field_27", type="money", blank="zero")
    line_14 = field(context, "ny.source_documents.it203_2025_fill_in.page_2.field_29", type="money", blank="zero")
    line_15 = field(context, "ny.source_documents.it203_2025_fill_in.page_2.field_31", type="money", blank="zero")
    line_16 = field(context, "ny.source_documents.it203_2025_fill_in.page_2.field_34", type="money", blank="zero")
    total = (
        line_1 + line_2 + line_3 + line_4 + line_5 + line_6 + line_7 +
        line_8 + line_9 + line_10 + line_11 + line_13 + line_14 + line_15 + line_16
    )
    return value(
        total,
        evidence=[embedded("17 Add lines 1 through 11 and 13 through 16")]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_2.field_37",
    type="money",
    mode="calculated",
    provides="total_income.nys"
)
def total_income_nys(context):
    line_1 = field(context, "ny.source_documents.it203_2025_fill_in.page_2.field_3", type="money", blank="zero")
    line_2 = field(context, "ny.source_documents.it203_2025_fill_in.page_2.field_5", type="money", blank="zero")
    line_3 = field(context, "ny.source_documents.it203_2025_fill_in.page_2.field_7", type="money", blank="zero")
    line_4 = field(context, "ny.source_documents.it203_2025_fill_in.page_2.field_9", type="money", blank="zero")
    line_5 = field(context, "ny.source_documents.it203_2025_fill_in.page_2.field_11", type="money", blank="zero")
    line_6 = field(context, "ny.source_documents.it203_2025_fill_in.page_2.field_13", type="money", blank="zero")
    line_7 = field(context, "ny.source_documents.it203_2025_fill_in.page_2.field_15", type="money", blank="zero")
    line_8 = field(context, "ny.source_documents.it203_2025_fill_in.page_2.field_17", type="money", blank="zero")
    line_9 = field(context, "ny.source_documents.it203_2025_fill_in.page_2.field_20", type="money", blank="zero")
    line_10 = field(context, "ny.source_documents.it203_2025_fill_in.page_2.field_23", type="money", blank="zero")
    line_11 = field(context, "ny.source_documents.it203_2025_fill_in.page_2.field_25", type="money", blank="zero")
    line_13 = field(context, "ny.source_documents.it203_2025_fill_in.page_2.field_28", type="money", blank="zero")
    line_14 = field(context, "ny.source_documents.it203_2025_fill_in.page_2.field_30", type="money", blank="zero")
    line_15 = field(context, "ny.source_documents.it203_2025_fill_in.page_2.field_32", type="money", blank="zero")
    line_16 = field(context, "ny.source_documents.it203_2025_fill_in.page_2.field_35", type="money", blank="zero")
    total = (
        line_1 + line_2 + line_3 + line_4 + line_5 + line_6 + line_7 +
        line_8 + line_9 + line_10 + line_11 + line_13 + line_14 + line_15 + line_16
    )
    return value(
        total,
        evidence=[embedded("17 Add lines 1 through 11 and 13 through 16")]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_2.field_38",
    type="text",
    mode="user_entry"
)
def total_federal_adjustments_identify(context):
    description = fact(
        context,
        "total_federal_adjustments_description",
        type="text",
        label="Total federal adjustments to income Identify:"
    )
    return value(
        description,
        evidence=[
            embedded("Identify:"),
            instruction(
                "ny.source_documents.it203i_2025.section_0028",
                "Write each adjustment and its amount in the\nIdentify area on line 18."
            )
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_2.field_39",
    type="money",
    mode="user_entry"
)
def total_federal_adjustments_federal(context):
    amount = fact(
        context,
        "total_federal_adjustments_to_income.federal",
        type="money",
        label="Total federal adjustments to income"
    )
    return value(
        amount,
        evidence=[
            embedded("18  Total federal adjustments to income"),
            instruction(
                "ny.source_documents.it203i_2025.section_0028",
                "Line 18: Total federal adjustments to income\n\nFederal amount column\nEnter the total adjustments to income you reported on your\nfederal return."
            )
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_2.field_40",
    type="money",
    mode="user_entry"
)
def total_federal_adjustments_nys(context):
    amount = fact(
        context,
        "total_federal_adjustments_to_income.nys",
        type="money",
        label="Total federal adjustments to income"
    )
    return value(
        amount,
        evidence=[
            embedded("18  Total federal adjustments to income"),
            instruction(
                "ny.source_documents.it203i_2025.section_0028",
                "New York State amount column\nEnter that part of the federal amount that represents adjustments\nrelated to income you received as a nonresident that was\nderived from or connected with New York State sources."
            )
        ]
    )

@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_2.field_41",
    type="money",
    mode="calculated",
    provides="federal_adjusted_gross_income.federal"
)
def federal_adjusted_gross_income_federal(context):
    line_17 = field(
        context,
        "ny.source_documents.it203_2025_fill_in.page_2.field_36",
        type="money",
        blank="zero"
    )
    line_18 = field(
        context,
        "ny.source_documents.it203_2025_fill_in.page_2.field_39",
        type="money",
        blank="zero"
    )
    return value(
        line_17 - line_18,
        evidence=[
            embedded("19 Federal adjusted gross income (subtract line 18 from line 17)..."),
            instruction(
                "ny.source_documents.it203i_2025.section_0028",
                "Subtract line 18 from line 17 in each column and enter the\nresults on line 19."
            )
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_2.field_42",
    type="money",
    mode="calculated",
    provides="federal_adjusted_gross_income.nys"
)
def federal_adjusted_gross_income_nys(context):
    line_17 = field(
        context,
        "ny.source_documents.it203_2025_fill_in.page_2.field_37",
        type="money",
        blank="zero"
    )
    line_18 = field(
        context,
        "ny.source_documents.it203_2025_fill_in.page_2.field_40",
        type="money",
        blank="zero"
    )
    return value(
        line_17 - line_18,
        evidence=[
            embedded("19 Federal adjusted gross income (subtract line 18 from line 17)..."),
            instruction(
                "ny.source_documents.it203i_2025.section_0028",
                "Subtract line 18 from line 17 in each column and enter the\nresults on line 19."
            )
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_2.field_43",
    type="money",
    mode="user_entry"
)
def interest_income_bonds_federal(context):
    amount = fact(
        context,
        "interest_income_state_and_local_bonds.federal",
        type="money",
        label="Interest income on state and local bonds and obligations (but not those of New York State or its localities)"
    )
    return value(
        amount,
        evidence=[
            instruction(
                "ny.source_documents.it203i_2025.section_0030",
                "If Yes, enter any such interest income that you received or that\nwas credited to you during 2025 that was not included in your\nfederal adjusted gross income."
            )
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_2.field_44",
    type="money",
    mode="user_entry"
)
def interest_income_bonds_nys(context):
    amount = fact(
        context,
        "interest_income_state_and_local_bonds.nys",
        type="money",
        label="Interest income on state and local bonds and obligations (but not those of New York State or its localities)"
    )
    return value(
        amount,
        evidence=[
            instruction(
                "ny.source_documents.it203i_2025.section_0030",
                "Do not make this addition for any period you were a\nnonresident unless the addition is attributable to a business,\ntrade, profession, or occupation carried on in New York State."
            )
        ]
    )

@field_rule(target='ny.source_documents.it203_2025_fill_in.page_2.field_45', type='money', mode='user_entry')
def public_employee_414h_retirement_contributions_federal(context):
    amount = fact(context, 'public_employee_414h_retirement_contributions.federal', type='money', label='Public employee 414(h) retirement contributions')
    return value(amount, evidence=[embedded('21 Public employee 414(h) retirement contributions'), instruction('ny.source_documents.it203i_2025.section_0030', 'If Yes, enter in both the Federal amount column and the New\nYork State amount column the amount of 414(h) retirement\ncontributions, if shown on federal Form W-2, Wage and tax\nstatement, if you are:')])

@field_rule(target='ny.source_documents.it203_2025_fill_in.page_2.field_46', type='money', mode='user_entry')
def public_employee_414h_retirement_contributions_nys(context):
    amount = fact(context, 'public_employee_414h_retirement_contributions.nys', type='money', label='Public employee 414(h) retirement contributions')
    return value(amount, evidence=[embedded('21 Public employee 414(h) retirement contributions'), instruction('ny.source_documents.it203i_2025.section_0030', 'If Yes, enter in both the Federal amount column and the New\nYork State amount column the amount of 414(h) retirement\ncontributions, if shown on federal Form W-2, Wage and tax\nstatement, if you are:')])

@field_rule(target='ny.source_documents.it203_2025_fill_in.page_2.field_47', type='money', mode='copied')
def other_additions_federal(context):
    amount = semantic_value(context, 'total_additions', type='money')
    source = [embedded('22 Other (Form IT-225, line 9)'), instruction('ny.source_documents.it203i_2025.section_0030', 'Enter on line 22, Federal amount column, the amount from\nForm IT-225, line 9.')]
    if amount is None:
        return no_value(evidence=[embedded('22 Other (Form IT-225, line 9)'), instruction('ny.source_documents.it203i_2025.section_0030', 'Enter on line 22, Federal amount column, the amount from\nForm IT-225, line 9.')])
    return value(amount, evidence=[embedded('22 Other (Form IT-225, line 9)'), instruction('ny.source_documents.it203i_2025.section_0030', 'Enter on line 22, Federal amount column, the amount from\nForm IT-225, line 9.')])

@field_rule(target='ny.source_documents.it203_2025_fill_in.page_2.field_48', type='money', mode='copied')
def other_additions_nys(context):
    amount = semantic_value(context, 'total_additions', type='money')
    if amount is None:
        amount = fact(context, 'other_additions', type='money', label='Other New York State additions (Form IT-225, lines 1 and 5, column B)')
    source = [embedded('22 Other (Form IT-225, line 9)'), instruction('ny.source_documents.it203i_2025.section_0030', 'Enter on line 22, New York State amount column, the sum of\nthe entries from Form IT-225, lines 1 and 5, column B.')]
    if amount is None:
        return no_value(evidence=[embedded('22 Other (Form IT-225, line 9)'), instruction('ny.source_documents.it203i_2025.section_0030', 'Enter on line 22, New York State amount column, the sum of\nthe entries from Form IT-225, lines 1 and 5, column B.')])
    return value(amount, evidence=[embedded('22 Other (Form IT-225, line 9)'), instruction('ny.source_documents.it203i_2025.section_0030', 'Enter on line 22, New York State amount column, the sum of\nthe entries from Form IT-225, lines 1 and 5, column B.')])

@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_2.field_49",
    type="money",
    mode="calculated",
    provides="federal_agi_plus_additions"
)
def federal_agi_plus_additions_federal(context):
    line_19 = field(context, "ny.source_documents.it203_2025_fill_in.page_2.field_41", type="money", blank="zero")
    line_20 = field(context, "ny.source_documents.it203_2025_fill_in.page_2.field_43", type="money", blank="zero")
    line_21 = field(context, "ny.source_documents.it203_2025_fill_in.page_2.field_45", type="money", blank="zero")
    line_22 = field(context, "ny.source_documents.it203_2025_fill_in.page_2.field_47", type="money", blank="zero")
    total = line_19 + line_20 + line_21 + line_22
    return value(total, evidence=[embedded("23 Add lines 19 through 22")])


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_2.field_50",
    type="money",
    mode="calculated",
    provides="federal_agi_plus_additions_nys"
)
def federal_agi_plus_additions_nys(context):
    line_19 = field(context, "ny.source_documents.it203_2025_fill_in.page_2.field_42", type="money", blank="zero")
    line_20 = field(context, "ny.source_documents.it203_2025_fill_in.page_2.field_44", type="money", blank="zero")
    line_21 = field(context, "ny.source_documents.it203_2025_fill_in.page_2.field_46", type="money", blank="zero")
    line_22 = field(context, "ny.source_documents.it203_2025_fill_in.page_2.field_48", type="money", blank="zero")
    total = line_19 + line_20 + line_21 + line_22
    return value(total, evidence=[embedded("23 Add lines 19 through 22")])


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_2.field_51",
    type="money",
    mode="copied"
)
def taxable_refunds_state_local_income_taxes_subtraction_federal(context):
    amount = fact(
        context,
        "taxable_refunds_state_local_income_taxes_subtraction",
        type="money",
        label="Taxable refunds, credits, or offsets of state and local income taxes (from line 4)"
    )
    if amount is None:
        return no_value(evidence=[embedded("local income taxes (from line 4)")])
    return value(amount, evidence=[embedded("local income taxes (from line 4)")])


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_2.field_52",
    type="money",
    mode="copied"
)
def taxable_refunds_state_local_income_taxes_subtraction_nys(context):
    amount = fact(
        context,
        "taxable_refunds_state_local_income_taxes_subtraction",
        type="money",
        label="Taxable refunds, credits, or offsets of state and local income taxes (from line 4)"
    )
    if amount is None:
        return no_value(evidence=[embedded("local income taxes (from line 4)")])
    return value(amount, evidence=[embedded("local income taxes (from line 4)")])

@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_2.field_53",
    type="money",
    mode="user_entry"
)
def pensions_nys_local_federal_governments_federal(context):
    amount = fact(
        context,
        "pensions_of_nys_local_federal_government.federal",
        type="money",
        label="Pensions of NYS and local governments and the federal government"
    )
    return value(
        amount,
        evidence=[
            embedded("25 Pensions of NYS and local governments and the"),
            embedded("federal government"),
            instruction(
                "ny.source_documents.it203i_2025.section_0031",
                "If Yes, in both the Federal and New York columns, enter the\namount of any pension you received—or any distributions\nmade to you from a pension plan that represents a return\nof contributions in a year prior to retirement—as an officer,\nemployee, or beneficiary of an officer or employee of any of\nthe following:"
            )
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_2.field_54",
    type="money",
    mode="user_entry"
)
def pensions_nys_local_federal_governments_nys(context):
    amount = fact(
        context,
        "pensions_of_nys_local_federal_government.nys",
        type="money",
        label="Pensions of NYS and local governments and the federal government"
    )
    return value(
        amount,
        evidence=[
            embedded("25 Pensions of NYS and local governments and the"),
            embedded("federal government"),
            instruction(
                "ny.source_documents.it203i_2025.section_0031",
                "If Yes, in both the Federal and New York columns, enter the\namount of any pension you received—or any distributions\nmade to you from a pension plan that represents a return\nof contributions in a year prior to retirement—as an officer,\nemployee, or beneficiary of an officer or employee of any of\nthe following:"
            )
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_2.field_55",
    type="money",
    mode="copied"
)
def taxable_social_security_benefits_subtraction_federal(context):
    amount = fact(
        context,
        "taxable_social_security_benefits_subtraction",
        type="money",
        label="Taxable amount of Social Security benefits (from line 15)"
    )
    if amount is None:
        return no_value(
            evidence=[embedded("26 Taxable amount of Social Security benefits (from line 15)")]
        )
    return value(
        amount,
        evidence=[embedded("26 Taxable amount of Social Security benefits (from line 15)")]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_2.field_56",
    type="money",
    mode="copied"
)
def taxable_social_security_benefits_subtraction_nys(context):
    amount = fact(
        context,
        "taxable_social_security_benefits_subtraction",
        type="money",
        label="Taxable amount of Social Security benefits (from line 15)"
    )
    if amount is None:
        return no_value(
            evidence=[embedded("26 Taxable amount of Social Security benefits (from line 15)")]
        )
    return value(
        amount,
        evidence=[embedded("26 Taxable amount of Social Security benefits (from line 15)")]
    )

@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_2.field_57",
    type="money",
    mode="user_entry"
)
def interest_income_us_bonds_federal(context):
    amount = fact(
        context,
        "interest_income_us_government_bonds.federal",
        type="money",
        label="Interest income on U.S. government bonds (Federal amount)"
    )
    return value(
        amount,
        evidence=[
            embedded("27 Interest income on U.S. government bonds"),
            instruction(
                "ny.source_documents.it203i_2025.section_0031",
                "If Yes, enter in the Federal amount column and, if applicable,\nthe New York State amount column the amount of interest\nincome you earned from bonds or other obligations of the\nU.S. government."
            )
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_2.field_58",
    type="money",
    mode="user_entry"
)
def interest_income_us_bonds_nys(context):
    amount = fact(
        context,
        "interest_income_us_government_bonds.nys",
        type="money",
        label="Interest income on U.S. government bonds (New York State amount)"
    )
    return value(
        amount,
        evidence=[
            embedded("27 Interest income on U.S. government bonds"),
            instruction(
                "ny.source_documents.it203i_2025.section_0031",
                "If Yes, enter in the Federal amount column and, if applicable,\nthe New York State amount column the amount of interest\nincome you earned from bonds or other obligations of the\nU.S. government."
            )
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_2.field_59",
    type="money",
    mode="user_entry"
)
def pension_annuity_income_exclusion_federal(context):
    amount = fact(
        context,
        "pension_and_annuity_income_exclusion.federal",
        type="money",
        label="Pension and annuity income exclusion (Federal amount)"
    )
    return value(
        amount,
        evidence=[
            embedded("28 Pension and annuity income exclusion"),
            instruction(
                "ny.source_documents.it203i_2025.section_0031",
                "If Yes, and you were 59½ years old before January 1,\n\n2025, enter the qualifying pension and annuity income"
            )
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_2.field_60",
    type="money",
    mode="user_entry"
)
def pension_annuity_income_exclusion_nys(context):
    amount = fact(
        context,
        "pension_and_annuity_income_exclusion.nys",
        type="money",
        label="Pension and annuity income exclusion (New York State amount)"
    )
    return value(
        amount,
        evidence=[
            embedded("28 Pension and annuity income exclusion"),
            instruction(
                "ny.source_documents.it203i_2025.section_0031",
                "If you received pension or annuity income as a nonresident of\nNew York State, and were required to report it in the New York\nState amount column on line 10 and it qualifies for the pension\nand annuity income exclusion (see above), enter that amount,\nbut not more than $20,000, in the New York State amount\ncolumn."
            )
        ]
    )

@field_rule(target='ny.source_documents.it203_2025_fill_in.page_2.field_61', type='money', mode='copied')
def other_subtractions_federal(context):
    amount = semantic_value(context, 'other_subtractions', type='money')
    source = [embedded('29 Other (Form IT-225, line 18)'), instruction('ny.source_documents.it203i_2025.section_0031', 'Enter on line 29, Federal amount column, the amount from\nForm IT-225, line 18.')]
    if amount is None:
        return no_value(evidence=[embedded('29 Other (Form IT-225, line 18)'), instruction('ny.source_documents.it203i_2025.section_0031', 'Enter on line 29, Federal amount column, the amount from\nForm IT-225, line 18.')])
    return value(amount, evidence=[embedded('29 Other (Form IT-225, line 18)'), instruction('ny.source_documents.it203i_2025.section_0031', 'Enter on line 29, Federal amount column, the amount from\nForm IT-225, line 18.')])

@field_rule(target='ny.source_documents.it203_2025_fill_in.page_2.field_62', type='money', mode='copied')
def other_subtractions_nys(context):
    amount = semantic_value(context, 'other_subtractions', type='money')
    source = [embedded('29 Other (Form IT-225, line 18)'), instruction('ny.source_documents.it203i_2025.section_0031', 'Enter on line 29, New York State amount column, the sum of\nthe entries from Form IT-225, lines 10 and 14, column B.')]
    if amount is None:
        return no_value(evidence=[embedded('29 Other (Form IT-225, line 18)'), instruction('ny.source_documents.it203i_2025.section_0031', 'Enter on line 29, New York State amount column, the sum of\nthe entries from Form IT-225, lines 10 and 14, column B.')])
    return value(amount, evidence=[embedded('29 Other (Form IT-225, line 18)'), instruction('ny.source_documents.it203i_2025.section_0031', 'Enter on line 29, New York State amount column, the sum of\nthe entries from Form IT-225, lines 10 and 14, column B.')])

@field_rule(target='ny.source_documents.it203_2025_fill_in.page_2.field_63', type='money', mode='calculated', provides='total_subtractions')
def total_subtractions_federal(context):
    line_24 = field(context, 'ny.source_documents.it203_2025_fill_in.page_2.field_51', type='money', blank='zero')
    line_25 = field(context, 'ny.source_documents.it203_2025_fill_in.page_2.field_53', type='money', blank='zero')
    line_26 = field(context, 'ny.source_documents.it203_2025_fill_in.page_2.field_55', type='money', blank='zero')
    line_27 = field(context, 'ny.source_documents.it203_2025_fill_in.page_2.field_57', type='money', blank='zero')
    line_28 = field(context, 'ny.source_documents.it203_2025_fill_in.page_2.field_59', type='money', blank='zero')
    line_29 = field(context, 'ny.source_documents.it203_2025_fill_in.page_2.field_61', type='money', blank='zero')
    total = line_24 + line_25 + line_26 + line_27 + line_28 + line_29
    return value(total, evidence=[embedded('30 Add lines 24 through 29')])

@field_rule(target='ny.source_documents.it203_2025_fill_in.page_2.field_64', type='money', mode='calculated', provides='total_subtractions_nys')
def total_subtractions_nys(context):
    line_24 = field(context, 'ny.source_documents.it203_2025_fill_in.page_2.field_52', type='money', blank='zero')
    line_25 = field(context, 'ny.source_documents.it203_2025_fill_in.page_2.field_54', type='money', blank='zero')
    line_26 = field(context, 'ny.source_documents.it203_2025_fill_in.page_2.field_56', type='money', blank='zero')
    line_27 = field(context, 'ny.source_documents.it203_2025_fill_in.page_2.field_58', type='money', blank='zero')
    line_28 = field(context, 'ny.source_documents.it203_2025_fill_in.page_2.field_60', type='money', blank='zero')
    line_29 = field(context, 'ny.source_documents.it203_2025_fill_in.page_2.field_62', type='money', blank='zero')
    total = line_24 + line_25 + line_26 + line_27 + line_28 + line_29
    return value(total, evidence=[embedded('30 Add lines 24 through 29')])

@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_2.field_65",
    type="money",
    mode="calculated",
    provides="new_york_adjusted_gross_income_federal"
)
def new_york_adjusted_gross_income_federal(context):
    line_23 = field(
        context,
        "ny.source_documents.it203_2025_fill_in.page_2.field_49",
        type="money",
        blank="zero"
    )
    line_30 = field(
        context,
        "ny.source_documents.it203_2025_fill_in.page_2.field_63",
        type="money",
        blank="zero"
    )
    return value(
        line_23 - line_30,
        evidence=[
            embedded("31 New York adjusted gross income (subtract line 30 from line 23)"),
            embedded("Federal amount"),
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_2.field_66",
    type="money",
    mode="calculated",
    provides="new_york_adjusted_gross_income_nys"
)
def new_york_adjusted_gross_income_nys(context):
    line_23 = field(
        context,
        "ny.source_documents.it203_2025_fill_in.page_2.field_50",
        type="money",
        blank="zero"
    )
    line_30 = field(
        context,
        "ny.source_documents.it203_2025_fill_in.page_2.field_64",
        type="money",
        blank="zero"
    )
    return value(
        line_23 - line_30,
        evidence=[
            embedded("31 New York adjusted gross income (subtract line 30 from line 23)"),
            embedded("New York State amount"),
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_2.field_67",
    type="money",
    mode="copied"
)
def enter_line_31_federal(context):
    amount = field(
        context,
        "ny.source_documents.it203_2025_fill_in.page_2.field_65",
        type="money"
    )
    if amount is None:
        return no_value(
            evidence=[embedded("32 Enter the amount from line 31, Federal amount column")]
        )
    return value(
        amount,
        evidence=[embedded("32 Enter the amount from line 31, Federal amount column")]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_3.field_1",
    type="text",
    mode="user_entry"
)
def names_page_3(context):
    names = fact(
        context,
        "names_as_shown_on_page_1",
        type="text",
        label="Names as shown on page 1"
    )
    return value(names, evidence=[embedded("Names as shown on page 1")])


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_3.field_2",
    type="text",
    mode="user_entry"
)
def taxpayer_ssn_page_3(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Enter your Social Security number"
    )
    return value(ssn, evidence=[embedded("Enter your Social Security number")])

@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_3.field_3",
    type="choice",
    mode="choice"
)
def deduction_type_standard(context):
    selected = choice(
        context,
        "deduction_type",
        label="Standard or itemized deduction",
        options={
            "itemized": "Itemized",
            "standard": "Standard",
        }
    )
    if selected == "standard":
        return value("standard", evidence=[embedded("Standard – or –")])
    return no_value(evidence=[embedded("Standard – or –")])


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_3.field_4",
    type="choice",
    mode="choice"
)
def deduction_type_itemized(context):
    selected = choice(
        context,
        "deduction_type",
        label="Standard or itemized deduction",
        options={
            "itemized": "Itemized",
            "standard": "Standard",
        }
    )
    if selected == "itemized":
        return value("itemized", evidence=[embedded("Itemized")])
    return no_value(evidence=[embedded("Itemized")])


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_3.field_5",
    type="money",
    mode="calculated",
    provides="it203_standard_or_itemized_deduction"
)
def standard_or_itemized_deduction_amount(context):
    instr_table = instruction(
        "ny.source_documents.it203i_2025.section_0032",
        "To find the standard deduction amount for your filing status,\nuse the New York State standard deduction table below."
    )
    instr_compare = instruction(
        "ny.source_documents.it203i_2025.section_0032",
        "For a greater tax benefit, enter the larger of these amounts\non line 33 and mark an X in the appropriate box, Standard or\nItemized."
    )
    embedded_evidence = embedded("33 Enter your standard deduction or your itemized deduction (from Form IT-196).")

    if field(context, "ny.source_documents.it203_2025_fill_in.page_1.field_29", type="choice") is not None:
        status = "married_filing_jointly"
    elif field(context, "ny.source_documents.it203_2025_fill_in.page_1.field_30", type="choice") is not None:
        status = "married_filing_separately"
    elif field(context, "ny.source_documents.it203_2025_fill_in.page_1.field_31", type="choice") is not None:
        status = "head_of_household"
    elif field(context, "ny.source_documents.it203_2025_fill_in.page_1.field_32", type="choice") is not None:
        status = "qualifying_surviving_spouse"
    else:
        status = "single"

    is_dependent = field(
        context,
        "ny.source_documents.it203_2025_fill_in.page_1.field_35",
        type="choice"
    ) == "yes"

    std_deduction = lookup(
        context,
        "ny.formit203.standard_deduction",
        keys=[status, is_dependent],
        type="money",
        column="standard_deduction"
    )

    it196_amount = semantic_value(
        context,
        "new_york_state_itemized_deduction",
        type="money"
    )
    selected_deduction = choice(
        context,
        "deduction_type",
        label="Mark an X in the appropriate box: Standard or Itemized",
        options={
            "itemized": "Itemized",
            "standard": "Standard",
        },
    )

    if selected_deduction == "standard":
        if std_deduction is not None:
            return value(std_deduction, evidence=[embedded_evidence, instr_table])
        return no_value(evidence=[embedded_evidence, instr_table])

    if selected_deduction == "itemized":
        if it196_amount is not None:
            if status != "married_filing_separately" and std_deduction is not None and std_deduction > it196_amount:
                return value(std_deduction, evidence=[embedded_evidence, instr_compare, instr_table])
            return value(it196_amount, evidence=[embedded_evidence, instr_compare])
        if std_deduction is not None:
            return value(std_deduction, evidence=[embedded_evidence, instr_table])
        return no_value(evidence=[embedded_evidence, instr_table])

    # Auto-select max(standard, itemized) when deduction_type is omitted
    if it196_amount is not None and std_deduction is not None:
        if it196_amount > std_deduction:
            return value(it196_amount, evidence=[embedded_evidence, instr_compare])
        return value(std_deduction, evidence=[embedded_evidence, instr_compare, instr_table])
    if it196_amount is not None:
        return value(it196_amount, evidence=[embedded_evidence, instr_compare])
    if std_deduction is not None:
        return value(std_deduction, evidence=[embedded_evidence, instr_table])

    return no_value(evidence=[embedded_evidence, instr_table])

@field_rule(target='ny.source_documents.it203_2025_fill_in.page_3.field_6', type='money', mode='calculated', provides='taxable_income_before_exemption')
def taxable_income_before_exemption(context):
    line_32 = field(context, 'ny.source_documents.it203_2025_fill_in.page_2.field_67', type='money', blank='zero')
    line_33 = field(context, 'ny.source_documents.it203_2025_fill_in.page_3.field_5', type='money', blank='zero')
    source = embedded('34 Subtract line 33 from line 32 (if line 33 is more than line 32, enter 0) 34')
    if line_33 > line_32:
        return value(dollars(0), evidence=[source])
    return value(line_32 - line_33, evidence=[source])

@field_rule(target='ny.source_documents.it203_2025_fill_in.page_3.field_7', type='money', mode='calculated', provides='it203_dependent_exemption_amount')
def dependent_exemption_amount(context):
    dep_count = 0
    if field(context, 'ny.source_documents.it203_2025_fill_in.page_1.field_55', type='text') is not None or field(context, 'ny.source_documents.it203_2025_fill_in.page_1.field_56', type='text') is not None:
        dep_count = dep_count + 1
    if field(context, 'ny.source_documents.it203_2025_fill_in.page_1.field_60', type='text') is not None or field(context, 'ny.source_documents.it203_2025_fill_in.page_1.field_61', type='text') is not None:
        dep_count = dep_count + 1
    if field(context, 'ny.source_documents.it203_2025_fill_in.page_1.field_65', type='text') is not None or field(context, 'ny.source_documents.it203_2025_fill_in.page_1.field_66', type='text') is not None:
        dep_count = dep_count + 1
    if field(context, 'ny.source_documents.it203_2025_fill_in.page_1.field_70', type='text') is not None or field(context, 'ny.source_documents.it203_2025_fill_in.page_1.field_71', type='text') is not None:
        dep_count = dep_count + 1
    if field(context, 'ny.source_documents.it203_2025_fill_in.page_1.field_75', type='text') is not None or field(context, 'ny.source_documents.it203_2025_fill_in.page_1.field_76', type='text') is not None:
        dep_count = dep_count + 1
    if field(context, 'ny.source_documents.it203_2025_fill_in.page_1.field_80', type='text') is not None or field(context, 'ny.source_documents.it203_2025_fill_in.page_1.field_81', type='text') is not None:
        dep_count = dep_count + 1
    dep_fact = fact(context, "dependents_count", type="whole_number", label="Number of dependents")
    if dep_fact is not None and dep_fact > dep_count:
        dep_count = dep_fact
    src_embedded = embedded('35 Dependent exemption amount (multiply the number of dependents listed in Item I by 1,000; see instructions)... 35')
    src_instruction = instruction('ny.source_documents.it203i_2025.section_0032', 'Multiply the number of your dependents listed on Form IT-203,\nitem I (and on Form IT-203 - item I continued, if you are claiming\nmore than 6 dependents) by 1,000 and enter the amount on\nline 35.')
    total = dollars(1000) * dep_count
    return value(total, evidence=[src_embedded, src_instruction])

@field_rule(target='ny.source_documents.it203_2025_fill_in.page_3.field_8', type='money', mode='calculated', provides='new_york_taxable_income')
def new_york_taxable_income_line_36(context):
    line_34 = field(context, 'ny.source_documents.it203_2025_fill_in.page_3.field_6', type='money', blank='zero')
    line_35 = field(context, 'ny.source_documents.it203_2025_fill_in.page_3.field_7', type='money', blank='zero')
    src_embedded = embedded('36 New York taxable income (subtract line 35 from line 34) 36')
    src_instruction = instruction('ny.source_documents.it203i_2025.section_0032', 'Subtract line 35 from line 34. The result is your taxable income.\nEnter this amount on both line 36 and line 37. If line 35 is more\nthan line 34, leave line 36 and line 37 blank.')
    if line_35 > line_34:
        return no_value(evidence=[src_embedded, src_instruction])
    return value(line_34 - line_35, evidence=[src_embedded, src_instruction])

@field_rule(target='ny.source_documents.it203_2025_fill_in.page_3.field_9', type='money', mode='copied')
def new_york_taxable_income_line_37(context):
    amount = field(context, 'ny.source_documents.it203_2025_fill_in.page_3.field_8', type='money')
    src_embedded = embedded('37 New York taxable income (from line 36)........................................................................................ 37')
    src_instruction = instruction('ny.source_documents.it203i_2025.section_0032', 'Subtract line 35 from line 34. The result is your taxable income.\nEnter this amount on both line 36 and line 37. If line 35 is more\nthan line 34, leave line 36 and line 37 blank.')
    if amount is None:
        return no_value(evidence=[src_embedded, src_instruction])
    return value(amount, evidence=[src_embedded, src_instruction])

@field_rule(target='ny.source_documents.it203_2025_fill_in.page_3.field_10', type='money', mode='calculated', provides='new_york_state_tax_on_line_37')
def new_york_state_tax_line_38(context):
    evidence_all = [embedded('38 New York State tax on line 37 amount .......................................................................................... 38'), instruction('ny.source_documents.it203i_2025.section_0033', 'Is line 32 (your New York adjusted gross income) $107,650 or\nless?\n• If Yes, find your New York State tax using the 2025 New York\nState Tax Table (visit www.tax.ny.gov and search: table); or if\nline 37 is $65,000 or more, use the New York State tax rate\nschedule below. Enter the tax due on line 38.'), instruction('ny.source_documents.it203i_2025.section_0088', 'taxable income (line 37) is $161,550 or less'), instruction('ny.source_documents.it203i_2025.section_0088', 'Multiply line 2 by 5.5% (0.055)'), instruction('ny.source_documents.it203i_2025.section_0088', 'line 1 amount is $157,650 or more'), instruction('ny.source_documents.it203i_2025.section_0088', 'Divide line 6 by $50,000'), instruction('ny.source_documents.it203i_2025.section_0088', 'more than $161,550 but not more than\n$323,200'), instruction('ny.source_documents.it203i_2025.section_0088', '333'), instruction('ny.source_documents.it203i_2025.section_0088', '807'), instruction('ny.source_documents.it203i_2025.section_0088', 'more than $323,200 but not more\nthan $2,155,350'), instruction('ny.source_documents.it203i_2025.section_0088', '1,140'), instruction('ny.source_documents.it203i_2025.section_0088', '2,747'), instruction('ny.source_documents.it203i_2025.section_0088', 'not more\nthan $5,000,000'), instruction('ny.source_documents.it203i_2025.section_0088', '3,887'), instruction('ny.source_documents.it203i_2025.section_0088', '60,350'), instruction('ny.source_documents.it203i_2025.section_0088', '64,237'), instruction('ny.source_documents.it203i_2025.section_0088', '32,500'), instruction('ny.source_documents.it203i_2025.section_0088', 'more than $25,000,000'), instruction('ny.source_documents.it203i_2025.section_0088', 'Multiply line 1 by 10.9% (0.109)'), instruction('ny.source_documents.it203i_2025.section_0089', 'taxable income (line 37) is $215,400 or less'), instruction('ny.source_documents.it203i_2025.section_0089', 'Multiply line 2 by 6% (0.06)'), instruction('ny.source_documents.it203i_2025.section_0089', 'not more\nthan $1,077,550'), instruction('ny.source_documents.it203i_2025.section_0089', '568'), instruction('ny.source_documents.it203i_2025.section_0089', '1,831'), instruction('ny.source_documents.it203i_2025.section_0089', '2,399'), instruction('ny.source_documents.it203i_2025.section_0089', '30,172'), instruction('ny.source_documents.it203i_2025.section_0089', '32,571'), instruction('ny.source_documents.it203i_2025.section_0090', 'taxable income (line 37) is $269,300 or less'), instruction('ny.source_documents.it203i_2025.section_0090', 'not more\nthan $1,616,450'), instruction('ny.source_documents.it203i_2025.section_0090', '787'), instruction('ny.source_documents.it203i_2025.section_0090', '2,289'), instruction('ny.source_documents.it203i_2025.section_0090', '3,076'), instruction('ny.source_documents.it203i_2025.section_0090', '45,261'), instruction('ny.source_documents.it203i_2025.section_0090', '48,337')]
    line_32 = field(context, 'ny.source_documents.it203_2025_fill_in.page_2.field_67', type='money')
    line_37 = field(context, 'ny.source_documents.it203_2025_fill_in.page_3.field_9', type='money')
    if line_37 is None:
        line_34 = field(context, 'ny.source_documents.it203_2025_fill_in.page_3.field_6', type='money')
        line_35 = field(context, 'ny.source_documents.it203_2025_fill_in.page_3.field_7', type='money')
        if line_34 is not None and line_35 is not None and (line_35 > line_34):
            line_37 = dollars(0)
        else:
            return no_value(evidence=[embedded('38 New York State tax on line 37 amount .......................................................................................... 38'), instruction('ny.source_documents.it203i_2025.section_0033', 'Is line 32 (your New York adjusted gross income) $107,650 or\nless?\n• If Yes, find your New York State tax using the 2025 New York\nState Tax Table (visit www.tax.ny.gov and search: table); or if\nline 37 is $65,000 or more, use the New York State tax rate\nschedule below. Enter the tax due on line 38.'), instruction('ny.source_documents.it203i_2025.section_0088', 'taxable income (line 37) is $161,550 or less'), instruction('ny.source_documents.it203i_2025.section_0088', 'Multiply line 2 by 5.5% (0.055)'), instruction('ny.source_documents.it203i_2025.section_0088', 'line 1 amount is $157,650 or more'), instruction('ny.source_documents.it203i_2025.section_0088', 'Divide line 6 by $50,000'), instruction('ny.source_documents.it203i_2025.section_0088', 'more than $161,550 but not more than\n$323,200'), instruction('ny.source_documents.it203i_2025.section_0088', '333'), instruction('ny.source_documents.it203i_2025.section_0088', '807'), instruction('ny.source_documents.it203i_2025.section_0088', 'more than $323,200 but not more\nthan $2,155,350'), instruction('ny.source_documents.it203i_2025.section_0088', '1,140'), instruction('ny.source_documents.it203i_2025.section_0088', '2,747'), instruction('ny.source_documents.it203i_2025.section_0088', 'not more\nthan $5,000,000'), instruction('ny.source_documents.it203i_2025.section_0088', '3,887'), instruction('ny.source_documents.it203i_2025.section_0088', '60,350'), instruction('ny.source_documents.it203i_2025.section_0088', '64,237'), instruction('ny.source_documents.it203i_2025.section_0088', '32,500'), instruction('ny.source_documents.it203i_2025.section_0088', 'more than $25,000,000'), instruction('ny.source_documents.it203i_2025.section_0088', 'Multiply line 1 by 10.9% (0.109)'), instruction('ny.source_documents.it203i_2025.section_0089', 'taxable income (line 37) is $215,400 or less'), instruction('ny.source_documents.it203i_2025.section_0089', 'Multiply line 2 by 6% (0.06)'), instruction('ny.source_documents.it203i_2025.section_0089', 'not more\nthan $1,077,550'), instruction('ny.source_documents.it203i_2025.section_0089', '568'), instruction('ny.source_documents.it203i_2025.section_0089', '1,831'), instruction('ny.source_documents.it203i_2025.section_0089', '2,399'), instruction('ny.source_documents.it203i_2025.section_0089', '30,172'), instruction('ny.source_documents.it203i_2025.section_0089', '32,571'), instruction('ny.source_documents.it203i_2025.section_0090', 'taxable income (line 37) is $269,300 or less'), instruction('ny.source_documents.it203i_2025.section_0090', 'not more\nthan $1,616,450'), instruction('ny.source_documents.it203i_2025.section_0090', '787'), instruction('ny.source_documents.it203i_2025.section_0090', '2,289'), instruction('ny.source_documents.it203i_2025.section_0090', '3,076'), instruction('ny.source_documents.it203i_2025.section_0090', '45,261'), instruction('ny.source_documents.it203i_2025.section_0090', '48,337')])
    if line_32 is None:
        return no_value(evidence=[embedded('38 New York State tax on line 37 amount .......................................................................................... 38'), instruction('ny.source_documents.it203i_2025.section_0033', 'Is line 32 (your New York adjusted gross income) $107,650 or\nless?\n• If Yes, find your New York State tax using the 2025 New York\nState Tax Table (visit www.tax.ny.gov and search: table); or if\nline 37 is $65,000 or more, use the New York State tax rate\nschedule below. Enter the tax due on line 38.'), instruction('ny.source_documents.it203i_2025.section_0088', 'taxable income (line 37) is $161,550 or less'), instruction('ny.source_documents.it203i_2025.section_0088', 'Multiply line 2 by 5.5% (0.055)'), instruction('ny.source_documents.it203i_2025.section_0088', 'line 1 amount is $157,650 or more'), instruction('ny.source_documents.it203i_2025.section_0088', 'Divide line 6 by $50,000'), instruction('ny.source_documents.it203i_2025.section_0088', 'more than $161,550 but not more than\n$323,200'), instruction('ny.source_documents.it203i_2025.section_0088', '333'), instruction('ny.source_documents.it203i_2025.section_0088', '807'), instruction('ny.source_documents.it203i_2025.section_0088', 'more than $323,200 but not more\nthan $2,155,350'), instruction('ny.source_documents.it203i_2025.section_0088', '1,140'), instruction('ny.source_documents.it203i_2025.section_0088', '2,747'), instruction('ny.source_documents.it203i_2025.section_0088', 'not more\nthan $5,000,000'), instruction('ny.source_documents.it203i_2025.section_0088', '3,887'), instruction('ny.source_documents.it203i_2025.section_0088', '60,350'), instruction('ny.source_documents.it203i_2025.section_0088', '64,237'), instruction('ny.source_documents.it203i_2025.section_0088', '32,500'), instruction('ny.source_documents.it203i_2025.section_0088', 'more than $25,000,000'), instruction('ny.source_documents.it203i_2025.section_0088', 'Multiply line 1 by 10.9% (0.109)'), instruction('ny.source_documents.it203i_2025.section_0089', 'taxable income (line 37) is $215,400 or less'), instruction('ny.source_documents.it203i_2025.section_0089', 'Multiply line 2 by 6% (0.06)'), instruction('ny.source_documents.it203i_2025.section_0089', 'not more\nthan $1,077,550'), instruction('ny.source_documents.it203i_2025.section_0089', '568'), instruction('ny.source_documents.it203i_2025.section_0089', '1,831'), instruction('ny.source_documents.it203i_2025.section_0089', '2,399'), instruction('ny.source_documents.it203i_2025.section_0089', '30,172'), instruction('ny.source_documents.it203i_2025.section_0089', '32,571'), instruction('ny.source_documents.it203i_2025.section_0090', 'taxable income (line 37) is $269,300 or less'), instruction('ny.source_documents.it203i_2025.section_0090', 'not more\nthan $1,616,450'), instruction('ny.source_documents.it203i_2025.section_0090', '787'), instruction('ny.source_documents.it203i_2025.section_0090', '2,289'), instruction('ny.source_documents.it203i_2025.section_0090', '3,076'), instruction('ny.source_documents.it203i_2025.section_0090', '45,261'), instruction('ny.source_documents.it203i_2025.section_0090', '48,337')])
    if field(context, 'ny.source_documents.it203_2025_fill_in.page_1.field_29', type='choice') is not None:
        status = 'married_filing_jointly'
    elif field(context, 'ny.source_documents.it203_2025_fill_in.page_1.field_30', type='choice') is not None:
        status = 'married_filing_separately'
    elif field(context, 'ny.source_documents.it203_2025_fill_in.page_1.field_31', type='choice') is not None:
        status = 'head_of_household'
    elif field(context, 'ny.source_documents.it203_2025_fill_in.page_1.field_32', type='choice') is not None:
        status = 'qualifying_surviving_spouse'
    else:
        status = 'single'
    line_37 = max(dollars(0), line_37)
    if line_37 <= dollars(0):
        return value(dollars(0), evidence=evidence_all)
    if line_32 <= dollars(107650):
        if line_37 < dollars(65000):
            tax = lookup(context, 'ny.formit203.tax_table', keys=[line_37, status], type='money', column='tax')
            if tax is None:
                return no_value(evidence=evidence_all)
            return value(tax, evidence=evidence_all)
        else:
            sched_base = lookup(context, 'ny.formit203.tax_rate_schedule', keys=[status, line_37], type='money', column='base_tax')
            sched_rate = lookup(context, 'ny.formit203.tax_rate_schedule', keys=[status, line_37], type='rate', column='rate')
            sched_excess = lookup(context, 'ny.formit203.tax_rate_schedule', keys=[status, line_37], type='money', column='excess_over')
            if sched_base is None or sched_rate is None or sched_excess is None:
                return no_value(evidence=evidence_all)
            tax = round_dollars(sched_base + (line_37 - sched_excess) * sched_rate)
            return value(tax, evidence=evidence_all)
    sched_base = lookup(context, 'ny.formit203.tax_rate_schedule', keys=[status, line_37], type='money', column='base_tax')
    sched_rate = lookup(context, 'ny.formit203.tax_rate_schedule', keys=[status, line_37], type='rate', column='rate')
    sched_excess = lookup(context, 'ny.formit203.tax_rate_schedule', keys=[status, line_37], type='money', column='excess_over')
    if sched_base is None or sched_rate is None or sched_excess is None:
        return no_value(evidence=evidence_all)
    sched_tax = round_dollars(sched_base + (line_37 - sched_excess) * sched_rate)
    if status == 'married_filing_jointly' or status == 'qualifying_surviving_spouse':
        if line_32 > dollars(25000000):
            tax = round_dollars(line_37 * 0.109)
        elif line_37 <= dollars(161550):
            line_3 = line_37 * 0.055
            if line_32 >= dollars(157650):
                tax = round_dollars(line_3)
            else:
                line_4 = sched_tax
                line_5 = line_3 - line_4
                line_6 = line_32 - dollars(107650)
                line_7 = round_rate(line_6 / dollars(50000), 4)
                line_8 = line_5 * line_7
                tax = round_dollars(line_4 + line_8)
        elif line_37 <= dollars(323200):
            line_3 = sched_tax
            line_4 = dollars(333)
            line_5 = dollars(807)
            line_6 = line_32 - dollars(161550)
            line_7 = min(line_6, dollars(50000))
            line_8 = round_rate(line_7 / dollars(50000), 4)
            line_9 = line_5 * line_8
            tax = round_dollars(line_3 + line_4 + line_9)
        elif line_37 <= dollars(2155350):
            line_3 = sched_tax
            line_4 = dollars(1140)
            line_5 = dollars(2747)
            line_6 = line_32 - dollars(323200)
            line_7 = min(line_6, dollars(50000))
            line_8 = round_rate(line_7 / dollars(50000), 4)
            line_9 = line_5 * line_8
            tax = round_dollars(line_3 + line_4 + line_9)
        elif line_37 <= dollars(5000000):
            line_3 = sched_tax
            line_4 = dollars(3887)
            line_5 = dollars(60350)
            line_6 = line_32 - dollars(2155350)
            line_7 = min(line_6, dollars(50000))
            line_8 = round_rate(line_7 / dollars(50000), 4)
            line_9 = line_5 * line_8
            tax = round_dollars(line_3 + line_4 + line_9)
        else:
            line_3 = sched_tax
            line_4 = dollars(64237)
            line_5 = dollars(32500)
            line_6 = line_32 - dollars(5000000)
            line_7 = min(line_6, dollars(50000))
            line_8 = round_rate(line_7 / dollars(50000), 4)
            line_9 = line_5 * line_8
            tax = round_dollars(line_3 + line_4 + line_9)
    elif status == 'head_of_household':
        if line_32 > dollars(25000000):
            tax = round_dollars(line_37 * 0.109)
        elif line_37 <= dollars(269300):
            line_3 = line_37 * 0.06
            if line_32 >= dollars(157650):
                tax = round_dollars(line_3)
            else:
                line_4 = sched_tax
                line_5 = line_3 - line_4
                line_6 = line_32 - dollars(107650)
                line_7 = round_rate(line_6 / dollars(50000), 4)
                line_8 = line_5 * line_7
                tax = round_dollars(line_4 + line_8)
        elif line_37 <= dollars(1616450):
            line_3 = sched_tax
            line_4 = dollars(787)
            line_5 = dollars(2289)
            line_6 = line_32 - dollars(269300)
            line_7 = min(line_6, dollars(50000))
            line_8 = round_rate(line_7 / dollars(50000), 4)
            line_9 = line_5 * line_8
            tax = round_dollars(line_3 + line_4 + line_9)
        elif line_37 <= dollars(5000000):
            line_3 = sched_tax
            line_4 = dollars(3076)
            line_5 = dollars(45261)
            line_6 = line_32 - dollars(1616450)
            line_7 = min(line_6, dollars(50000))
            line_8 = round_rate(line_7 / dollars(50000), 4)
            line_9 = line_5 * line_8
            tax = round_dollars(line_3 + line_4 + line_9)
        else:
            line_3 = sched_tax
            line_4 = dollars(48337)
            line_5 = dollars(32500)
            line_6 = line_32 - dollars(5000000)
            line_7 = min(line_6, dollars(50000))
            line_8 = round_rate(line_7 / dollars(50000), 4)
            line_9 = line_5 * line_8
            tax = round_dollars(line_3 + line_4 + line_9)
    elif line_32 > dollars(25000000):
        tax = round_dollars(line_37 * 0.109)
    elif line_37 <= dollars(215400):
        line_3 = line_37 * 0.06
        if line_32 >= dollars(157650):
            tax = round_dollars(line_3)
        else:
            line_4 = sched_tax
            line_5 = line_3 - line_4
            line_6 = line_32 - dollars(107650)
            line_7 = round_rate(line_6 / dollars(50000), 4)
            line_8 = line_5 * line_7
            tax = round_dollars(line_4 + line_8)
    elif line_37 <= dollars(1077550):
        line_3 = sched_tax
        line_4 = dollars(568)
        line_5 = dollars(1831)
        line_6 = line_32 - dollars(215400)
        line_7 = min(line_6, dollars(50000))
        line_8 = round_rate(line_7 / dollars(50000), 4)
        line_9 = line_5 * line_8
        tax = round_dollars(line_3 + line_4 + line_9)
    elif line_37 <= dollars(5000000):
        line_3 = sched_tax
        line_4 = dollars(2399)
        line_5 = dollars(30172)
        line_6 = line_32 - dollars(1077550)
        line_7 = min(line_6, dollars(50000))
        line_8 = round_rate(line_7 / dollars(50000), 4)
        line_9 = line_5 * line_8
        tax = round_dollars(line_3 + line_4 + line_9)
    else:
        line_3 = sched_tax
        line_4 = dollars(32571)
        line_5 = dollars(32500)
        line_6 = line_32 - dollars(5000000)
        line_7 = min(line_6, dollars(50000))
        line_8 = round_rate(line_7 / dollars(50000), 4)
        line_9 = line_5 * line_8
        tax = round_dollars(line_3 + line_4 + line_9)
    return value(tax, evidence=[embedded('38 New York State tax on line 37 amount .......................................................................................... 38'), instruction('ny.source_documents.it203i_2025.section_0033', 'Is line 32 (your New York adjusted gross income) $107,650 or\nless?\n• If Yes, find your New York State tax using the 2025 New York\nState Tax Table (visit www.tax.ny.gov and search: table); or if\nline 37 is $65,000 or more, use the New York State tax rate\nschedule below. Enter the tax due on line 38.'), instruction('ny.source_documents.it203i_2025.section_0088', 'taxable income (line 37) is $161,550 or less'), instruction('ny.source_documents.it203i_2025.section_0088', 'Multiply line 2 by 5.5% (0.055)'), instruction('ny.source_documents.it203i_2025.section_0088', 'line 1 amount is $157,650 or more'), instruction('ny.source_documents.it203i_2025.section_0088', 'Divide line 6 by $50,000'), instruction('ny.source_documents.it203i_2025.section_0088', 'more than $161,550 but not more than\n$323,200'), instruction('ny.source_documents.it203i_2025.section_0088', '333'), instruction('ny.source_documents.it203i_2025.section_0088', '807'), instruction('ny.source_documents.it203i_2025.section_0088', 'more than $323,200 but not more\nthan $2,155,350'), instruction('ny.source_documents.it203i_2025.section_0088', '1,140'), instruction('ny.source_documents.it203i_2025.section_0088', '2,747'), instruction('ny.source_documents.it203i_2025.section_0088', 'not more\nthan $5,000,000'), instruction('ny.source_documents.it203i_2025.section_0088', '3,887'), instruction('ny.source_documents.it203i_2025.section_0088', '60,350'), instruction('ny.source_documents.it203i_2025.section_0088', '64,237'), instruction('ny.source_documents.it203i_2025.section_0088', '32,500'), instruction('ny.source_documents.it203i_2025.section_0088', 'more than $25,000,000'), instruction('ny.source_documents.it203i_2025.section_0088', 'Multiply line 1 by 10.9% (0.109)'), instruction('ny.source_documents.it203i_2025.section_0089', 'taxable income (line 37) is $215,400 or less'), instruction('ny.source_documents.it203i_2025.section_0089', 'Multiply line 2 by 6% (0.06)'), instruction('ny.source_documents.it203i_2025.section_0089', 'not more\nthan $1,077,550'), instruction('ny.source_documents.it203i_2025.section_0089', '568'), instruction('ny.source_documents.it203i_2025.section_0089', '1,831'), instruction('ny.source_documents.it203i_2025.section_0089', '2,399'), instruction('ny.source_documents.it203i_2025.section_0089', '30,172'), instruction('ny.source_documents.it203i_2025.section_0089', '32,571'), instruction('ny.source_documents.it203i_2025.section_0090', 'taxable income (line 37) is $269,300 or less'), instruction('ny.source_documents.it203i_2025.section_0090', 'not more\nthan $1,616,450'), instruction('ny.source_documents.it203i_2025.section_0090', '787'), instruction('ny.source_documents.it203i_2025.section_0090', '2,289'), instruction('ny.source_documents.it203i_2025.section_0090', '3,076'), instruction('ny.source_documents.it203i_2025.section_0090', '45,261'), instruction('ny.source_documents.it203i_2025.section_0090', '48,337')])

@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_3.field_11",
    type="money",
    mode="calculated",
    provides="it203_nys_household_credit"
)
def nys_household_credit(context):
    src_embedded = embedded("39 New York State household credit")
    src_item_c = instruction(
        "ny.source_documents.it203i_2025.section_0035",
        "If you marked the Yes box at item C on the front of Form IT-203,\nyou do not qualify for this credit. Continue with line 40."
    )
    src_single = instruction(
        "ny.source_documents.it203i_2025.section_0035",
        "• Filing status  only (Single): Use New York State\n  household credit table 1."
    )
    src_table_1 = instruction(
        "ny.source_documents.it203i_2025.section_0036",
        "New York State household credit table 1"
    )
    src_table_2_status = instruction(
        "ny.source_documents.it203i_2025.section_0035",
        "• Filing status , , and : Use New York State household\n  credit table 2."
    )
    src_table_2 = instruction(
        "ny.source_documents.it203i_2025.section_0037",
        "New York State household credit table 2"
    )
    src_2 = instruction("ny.source_documents.it203i_2025.section_0037", "2")
    src_3 = instruction("ny.source_documents.it203i_2025.section_0037", "3")
    src_4 = instruction("ny.source_documents.it203i_2025.section_0037", "4")
    src_5 = instruction("ny.source_documents.it203i_2025.section_0037", "5")
    src_6 = instruction("ny.source_documents.it203i_2025.section_0037", "6")
    src_7 = instruction("ny.source_documents.it203i_2025.section_0037", "7")
    src_table_3_status = instruction(
        "ny.source_documents.it203i_2025.section_0035",
        "• Filing status  only (Married filing separate return): Use\n  New York State household credit table 3."
    )
    src_table_3 = instruction(
        "ny.source_documents.it203i_2025.section_0038",
        "total from both returns is:"
    )
    src_table_3_over_7 = instruction(
        "ny.source_documents.it203i_2025.section_0038",
        "over 7"
    )

    item_c_yes = (
        field(context, "ny.source_documents.it203_2025_fill_in.page_1.field_35", type="choice")
        == "yes"
    )
    if item_c_yes:
        return no_value(evidence=[src_embedded, src_item_c])

    line_19_fed = field(
        context,
        "ny.source_documents.it203_2025_fill_in.page_2.field_41",
        type="money"
    )
    if line_19_fed is None:
        return no_value(evidence=[src_embedded, src_single])

    is_mfj = field(context, "ny.source_documents.it203_2025_fill_in.page_1.field_29", type="choice") is not None
    is_mfs = field(context, "ny.source_documents.it203_2025_fill_in.page_1.field_30", type="choice") is not None
    is_hoh = field(context, "ny.source_documents.it203_2025_fill_in.page_1.field_31", type="choice") is not None
    is_qss = field(context, "ny.source_documents.it203_2025_fill_in.page_1.field_32", type="choice") is not None
    is_single = (not is_mfj) and (not is_mfs) and (not is_hoh) and (not is_qss)

    if is_single:
        credit = lookup(
            context,
            "ny.formit203.household_credit_table_1",
            keys=[line_19_fed],
            type="money",
            column="household_credit"
        )
        if credit is not None:
            return value(credit, evidence=[src_embedded, src_single, src_table_1])
        return no_value(evidence=[src_embedded, src_single, src_table_1])

    dep_count = 0
    if (
        field(context, "ny.source_documents.it203_2025_fill_in.page_1.field_55", type="text") is not None
        or field(context, "ny.source_documents.it203_2025_fill_in.page_1.field_56", type="text") is not None
    ):
        dep_count = dep_count + 1
    if (
        field(context, "ny.source_documents.it203_2025_fill_in.page_1.field_60", type="text") is not None
        or field(context, "ny.source_documents.it203_2025_fill_in.page_1.field_61", type="text") is not None
    ):
        dep_count = dep_count + 1
    if (
        field(context, "ny.source_documents.it203_2025_fill_in.page_1.field_65", type="text") is not None
        or field(context, "ny.source_documents.it203_2025_fill_in.page_1.field_66", type="text") is not None
    ):
        dep_count = dep_count + 1
    if (
        field(context, "ny.source_documents.it203_2025_fill_in.page_1.field_70", type="text") is not None
        or field(context, "ny.source_documents.it203_2025_fill_in.page_1.field_71", type="text") is not None
    ):
        dep_count = dep_count + 1
    if (
        field(context, "ny.source_documents.it203_2025_fill_in.page_1.field_75", type="text") is not None
        or field(context, "ny.source_documents.it203_2025_fill_in.page_1.field_76", type="text") is not None
    ):
        dep_count = dep_count + 1
    if (
        field(context, "ny.source_documents.it203_2025_fill_in.page_1.field_80", type="text") is not None
        or field(context, "ny.source_documents.it203_2025_fill_in.page_1.field_81", type="text") is not None
    ):
        dep_count = dep_count + 1
    dep_fact = fact(context, "dependents_count", type="whole_number", label="Number of dependents")
    if dep_fact is not None and dep_fact > dep_count:
        dep_count = dep_fact

    if is_mfj or is_hoh or is_qss:
        num = dep_count + 1
        if is_mfj:
            num = num + 1
        if num == 1:
            credit = lookup(
                context,
                "ny.formit203.household_credit_table_2",
                keys=[line_19_fed],
                type="money",
                column="credit_1"
            )
        elif num == 2:
            credit = lookup(
                context,
                "ny.formit203.household_credit_table_2",
                keys=[line_19_fed],
                type="money",
                column="credit_2"
            )
        elif num == 3:
            credit = lookup(
                context,
                "ny.formit203.household_credit_table_2",
                keys=[line_19_fed],
                type="money",
                column="credit_3"
            )
        elif num == 4:
            credit = lookup(
                context,
                "ny.formit203.household_credit_table_2",
                keys=[line_19_fed],
                type="money",
                column="credit_4"
            )
        elif num == 5:
            credit = lookup(
                context,
                "ny.formit203.household_credit_table_2",
                keys=[line_19_fed],
                type="money",
                column="credit_5"
            )
        elif num == 6:
            credit = lookup(
                context,
                "ny.formit203.household_credit_table_2",
                keys=[line_19_fed],
                type="money",
                column="credit_6"
            )
        else:
            credit = lookup(
                context,
                "ny.formit203.household_credit_table_2",
                keys=[line_19_fed],
                type="money",
                column="credit_7"
            )
        if num > 7 and credit is not None:
            extra = lookup(
                context,
                "ny.formit203.household_credit_table_2",
                keys=[line_19_fed],
                type="money",
                column="additional_credit_over_7"
            )
            if extra is not None:
                credit = credit + (num - 7) * extra
        if credit is not None:
            return value(
                credit,
                evidence=[
                    src_embedded,
                    src_table_2_status,
                    src_table_2,
                    src_2,
                    src_3,
                    src_4,
                    src_5,
                    src_6,
                    src_7
                ]
            )
        return no_value(
            evidence=[
                src_embedded,
                src_table_2_status,
                src_table_2,
                src_2,
                src_3,
                src_4,
                src_5,
                src_6,
                src_7
            ]
        )

    sp_deps = fact(context, "spouse_dependents_count", type="whole_number", label="Number of dependents claimed on spouse's separate return")
    num = dep_count + (sp_deps if sp_deps is not None else 0) + 1 + 1
    mfs_fed_agi = fact(
        context,
        "combined_federal_agi_both_spouses",
        type="money",
        label="Combined federal adjusted gross income from both spouses' returns"
    )
    if mfs_fed_agi is None:
        mfs_fed_agi = fact(
            context,
            "federal_agi_both_returns",
            type="money",
            label="Federal adjusted gross income total from both returns"
        )
    if mfs_fed_agi is None:
        mfs_fed_agi = line_19_fed
    if num == 1:
        credit = lookup(
            context,
            "ny.formit203.household_credit_table_3",
            keys=[mfs_fed_agi],
            type="money",
            column="credit_1"
        )
    elif num == 2:
        credit = lookup(
            context,
            "ny.formit203.household_credit_table_3",
            keys=[mfs_fed_agi],
            type="money",
            column="credit_2"
        )
    elif num == 3:
        credit = lookup(
            context,
            "ny.formit203.household_credit_table_3",
            keys=[mfs_fed_agi],
            type="money",
            column="credit_3"
        )
    elif num == 4:
        credit = lookup(
            context,
            "ny.formit203.household_credit_table_3",
            keys=[mfs_fed_agi],
            type="money",
            column="credit_4"
        )
    elif num == 5:
        credit = lookup(
            context,
            "ny.formit203.household_credit_table_3",
            keys=[mfs_fed_agi],
            type="money",
            column="credit_5"
        )
    elif num == 6:
        credit = lookup(
            context,
            "ny.formit203.household_credit_table_3",
            keys=[mfs_fed_agi],
            type="money",
            column="credit_6"
        )
    else:
        credit = lookup(
            context,
            "ny.formit203.household_credit_table_3",
            keys=[mfs_fed_agi],
            type="money",
            column="credit_7"
        )
    if num > 7 and credit is not None:
        extra = lookup(
            context,
            "ny.formit203.household_credit_table_3",
            keys=[mfs_fed_agi],
            type="money",
            column="additional_over_7"
        )
        if extra is not None:
            credit = credit + (num - 7) * extra
    if credit is not None:
        return value(
            credit,
            evidence=[
                src_embedded,
                src_table_3_status,
                src_table_3,
                src_table_3_over_7,
                src_2,
                src_3,
                src_4,
                src_5,
                src_6,
                src_7
            ]
        )
    return no_value(
        evidence=[
            src_embedded,
            src_table_3_status,
            src_table_3,
            src_table_3_over_7,
            src_2,
            src_3,
            src_4,
            src_5,
            src_6,
            src_7
        ]
    )

@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_3.field_12",
    type="money",
    mode="calculated",
    provides="tax_less_household_credit"
)
def tax_less_household_credit(context):
    line_38 = field(
        context,
        "ny.source_documents.it203_2025_fill_in.page_3.field_10",
        type="money",
        blank="zero"
    )
    line_39 = field(
        context,
        "ny.source_documents.it203_2025_fill_in.page_3.field_11",
        type="money",
        blank="zero"
    )
    source = embedded("40 Subtract line 39 from line 38 (if line 39 is more than line 38, enter 0)")
    if line_39 > line_38:
        return value(dollars(0), evidence=[source])
    return value(line_38 - line_39, evidence=[source])


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_3.field_13",
    type="money",
    mode="user_entry"
)
def nys_child_and_dependent_care_credit(context):
    ev = [
        embedded("41 New York State child and dependent care credit"),
        instruction(
            "ny.source_documents.it203i_2025.section_0040",
            "complete Form IT-216, Claim for Child and Dependent\nCare Credit, and transfer the amount from Form IT-216 to\nForm IT-203, line 41."
        ),
    ]
    credit = semantic_value(
        context,
        "nys_child_and_dependent_care_credit",
        type="money",
    )
    if credit is not None:
        return value(credit, evidence=ev)
    credit = fact(
        context,
        "nys_child_and_dependent_care_credit",
        type="money",
        label="New York State child and dependent care credit"
    )
    return value(credit, evidence=ev)


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_3.field_14",
    type="money",
    mode="calculated",
    provides="tax_less_child_care_credit"
)
def tax_less_child_care_credit(context):
    line_40 = field(
        context,
        "ny.source_documents.it203_2025_fill_in.page_3.field_12",
        type="money",
        blank="zero"
    )
    line_41 = field(
        context,
        "ny.source_documents.it203_2025_fill_in.page_3.field_13",
        type="money",
        blank="zero"
    )
    source = embedded("42 Subtract line 41 from line 40 (if line 41 is more than line 40, enter 0)")
    if line_41 > line_40:
        return value(dollars(0), evidence=[source])
    return value(line_40 - line_41, evidence=[source])


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_3.field_15",
    type="text",
    mode="user_entry"
)
def nys_earned_income_credit_eic_code(context):
    code = fact(
        context,
        "irs_calculating_earned_income_credit",
        type="text",
        label="New York State earned income credit"
    )
    return value(
        code,
        evidence=[
            embedded("43 New York State earned income credit"),
            instruction(
                "ny.source_documents.it203i_2025.section_0041",
                "write EIC in the box to the left of the money column and\nleave the money column blank on line 43."
            )
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_3.field_16",
    type="money",
    mode="user_entry"
)
def nys_earned_income_credit_amount(context):
    ev = [
        embedded("43 New York State earned income credit"),
        instruction(
            "ny.source_documents.it203i_2025.section_0041",
            "complete Form IT-215, and transfer the amount\nfrom Form IT-215 to Form IT-203, line 43."
        ),
    ]
    mfs_eic = semantic_value(context, "mfs_allowable_nys_eic", type="money")
    if mfs_eic is not None:
        return value(mfs_eic, evidence=ev)
    it215_eic = semantic_value(context, "it215_allowable_nys_eic", type="money")
    if it215_eic is not None:
        return value(it215_eic, evidence=ev)
    it209_eic = semantic_value(context, "allowable_nys_eic", type="money")
    if it209_eic is not None:
        return value(it209_eic, evidence=ev)
    credit = fact(
        context,
        "nys_earned_income_credit",
        type="money",
        label="New York State earned income credit"
    )
    return value(credit, evidence=ev)

@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_3.field_17",
    type="money",
    mode="calculated",
    provides="base_tax"
)
def base_tax(context):
    line_42 = field(
        context,
        "ny.source_documents.it203_2025_fill_in.page_3.field_14",
        type="money",
        blank="zero"
    )
    line_43 = field(
        context,
        "ny.source_documents.it203_2025_fill_in.page_3.field_16",
        type="money",
        blank="zero"
    )
    source = embedded("44 Base tax (subtract line 43 from line 42; if line 43 is more than line 42, enter 0)")
    if line_43 > line_42:
        return value(dollars(0), evidence=[source])
    return value(line_42 - line_43, evidence=[source])


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_3.field_18",
    type="text",
    mode="informational"
)
def income_percentage_heading(context):
    return None


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_3.field_19",
    type="money",
    mode="copied"
)
def income_percentage_nys_amount(context):
    amount = field(
        context,
        "ny.source_documents.it203_2025_fill_in.page_2.field_66",
        type="money"
    )
    source = instruction(
        "ny.source_documents.it203i_2025.section_0031",
        "In the amount boxes to the left of line 45, enter the amounts from\nline 31 in the Federal amount column and the New York State\namount column."
    )
    if amount is None:
        return no_value(evidence=[source])
    return value(amount, evidence=[source])


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_3.field_20",
    type="money",
    mode="copied"
)
def income_percentage_federal_amount(context):
    amount = field(
        context,
        "ny.source_documents.it203_2025_fill_in.page_2.field_65",
        type="money"
    )
    source = instruction(
        "ny.source_documents.it203i_2025.section_0031",
        "In the amount boxes to the left of line 45, enter the amounts from\nline 31 in the Federal amount column and the New York State\namount column."
    )
    if amount is None:
        return no_value(evidence=[source])
    return value(amount, evidence=[source])


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_3.field_21",
    type="rate",
    mode="calculated",
    provides="income_percentage"
)
def income_percentage(context):
    nys_amount = field(
        context,
        "ny.source_documents.it203_2025_fill_in.page_3.field_19",
        type="money"
    )
    fed_amount = field(
        context,
        "ny.source_documents.it203_2025_fill_in.page_3.field_20",
        type="money"
    )
    src_calc = instruction(
        "ny.source_documents.it203i_2025.section_0042",
        "To calculate your income percentage, divide the amount from\nline 31 in the New York State amount column by the amount\nfrom line 31 in the Federal amount column."
    )
    src_zero = instruction(
        "ny.source_documents.it203i_2025.section_0042",
        "If the amount on line 31 in either the Federal amount column\nor New York State amount column is zero or less, enter 0 on\nline 45."
    )
    if nys_amount is None or fed_amount is None:
        return no_value(evidence=[src_calc])
    if nys_amount <= dollars(0) or fed_amount <= dollars(0):
        return value(0.0, evidence=[src_zero])
    return value(round_rate(nys_amount / fed_amount, 4), evidence=[src_calc])

@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_3.field_22",
    type="money",
    mode="calculated",
    provides="allocated_new_york_state_tax"
)
def allocated_new_york_state_tax(context):
    line_44 = field(
        context,
        "ny.source_documents.it203_2025_fill_in.page_3.field_17",
        type="money",
        blank="zero"
    )
    line_45 = field(
        context,
        "ny.source_documents.it203_2025_fill_in.page_3.field_21",
        type="rate"
    )
    source = embedded("46 Allocated New York State tax (multiply line 44 by the decimal on line 45)")
    if line_45 is None:
        return no_value(evidence=[source])
    return value(round_dollars(line_44 * line_45), evidence=[source])


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_3.field_23",
    type="money",
    mode="copied",
    provides="it203_nys_nonrefundable_credits",
)
def nys_nonrefundable_credits(context):
    amount = semantic_value(
        context,
        "it203_att_total_nys_nonrefundable_credits_used",
        type="money"
    )
    source = instruction(
        "ny.source_documents.it203i_2025.section_0043",
        "Transfer the total amount of nonrefundable credits to\nline 47."
    )
    if amount is None:
        return no_value(evidence=[source])
    return value(amount, evidence=[source])


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_3.field_24",
    type="money",
    mode="calculated",
    provides="tax_less_nonrefundable_credits"
)
def tax_less_nonrefundable_credits(context):
    line_46 = field(
        context,
        "ny.source_documents.it203_2025_fill_in.page_3.field_22",
        type="money",
        blank="zero"
    )
    line_47 = field(
        context,
        "ny.source_documents.it203_2025_fill_in.page_3.field_23",
        type="money",
        blank="zero"
    )
    source = embedded("48 Subtract line 47 from line 46 (if line 47 is more than line 46, enter 0)")
    if line_47 > line_46:
        return value(dollars(0), evidence=[source])
    return value(line_46 - line_47, evidence=[source])


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_3.field_25",
    type="money",
    mode="copied"
)
def net_other_nys_taxes(context):
    amount = semantic_value(
        context,
        "it203_net_other_nys_taxes",
        type="money"
    )
    source = instruction(
        "ny.source_documents.it203i_2025.section_0044",
        "Transfer the total amount\nfrom Form IT-203-ATT, line 33 Net other New York State taxes,\nto line 49."
    )
    if amount is None:
        return no_value(evidence=[source])
    return value(amount, evidence=[source])


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_3.field_26",
    type="money",
    mode="calculated",
    provides="total_new_york_state_taxes"
)
def total_new_york_state_taxes(context):
    line_48 = field(
        context,
        "ny.source_documents.it203_2025_fill_in.page_3.field_24",
        type="money",
        blank="zero"
    )
    line_49 = field(
        context,
        "ny.source_documents.it203_2025_fill_in.page_3.field_25",
        type="money",
        blank="zero"
    )
    source = embedded("50 Total New York State taxes (add lines 48 and 49)")
    return value(line_48 + line_49, evidence=[source])

@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_3.field_27",
    type="money",
    mode="copied"
)
def part_year_nyc_resident_tax(context):
    amount = semantic_value(
        context,
        "part_year_nyc_resident_tax",
        type="money"
    )
    src_embedded = embedded("51 Part-year New York City resident tax (Form\u202fIT-360.1)")
    src_instruction = instruction(
        "ny.source_documents.it203i_2025.section_0045",
        "Enter the tax\namount on line 51 and submit Form IT-360.1 with your return."
    )
    if amount is None:
        return no_value(evidence=[src_embedded, src_instruction])
    return value(amount, evidence=[src_embedded, src_instruction])

@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_3.field_28",
    type="money",
    mode="user_entry"
)
def part_year_nyc_child_care_credit(context):
    ev = [
        embedded("52 Part-year resident nonrefundable New York City"),
        embedded("child and dependent care credit"),
        instruction(
            "ny.source_documents.it203i_2025.section_0046",
            "transfer the amount from Form IT-216 to Form IT-203, line 52."
        )
    ]
    credit = semantic_value(
        context,
        "part_year_nyc_resident_nonrefundable_credit_it203",
        type="money",
    )
    if credit is None:
        credit = fact(
            context,
            "part_year_resident_nonrefundable_nyc_child_and_dependent_care_credit",
            type="money",
            label="Part-year resident nonrefundable New York City child and dependent care credit"
        )
    return value(credit, evidence=ev)


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_3.field_29",
    type="money",
    mode="calculated",
    provides="part_year_nyc_resident_tax_less_child_care_credit"
)
def part_year_nyc_resident_tax_less_child_care_credit(context):
    line_51 = field(
        context,
        "ny.source_documents.it203_2025_fill_in.page_3.field_27",
        type="money"
    )
    line_52 = field(
        context,
        "ny.source_documents.it203_2025_fill_in.page_3.field_28",
        type="money"
    )
    source = embedded("52a Subtract line 52 from 51")
    if line_51 is None and line_52 is None:
        return no_value(evidence=[source])
    val_51 = line_51 if line_51 is not None else dollars(0)
    val_52 = line_52 if line_52 is not None else dollars(0)
    if val_52 > val_51:
        return value(dollars(0), evidence=[source])
    return value(val_51 - val_52, evidence=[source])


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_3.field_30",
    type="money",
    mode="user_entry"
)
def mctmt_net_earnings_base_zone_1(context):
    amount = fact(
        context,
        "mctmt_net_earnings_base_zone_1",
        type="money",
        label="MCTMT net earnings base for Zone 1"
    )
    return value(
        amount,
        evidence=[
            embedded("52b MCTMT net earnings"),
            embedded("base for Zone 1.."),
            instruction(
                "ny.source_documents.it203i_2025.section_0048",
                "Zone 1- Enter the amount of net earnings from\nself-employment allocated to Zone 1 for the tax year on\nline 52b."
            )
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_3.field_31",
    type="money",
    mode="user_entry"
)
def mctmt_net_earnings_base_zone_2(context):
    amount = fact(
        context,
        "mctmt_net_earnings_base_zone_2",
        type="money",
        label="MCTMT net earnings base for Zone 2"
    )
    return value(
        amount,
        evidence=[
            embedded("52c MCTMT net earnings"),
            embedded("base for Zone 2..."),
            instruction(
                "ny.source_documents.it203i_2025.section_0048",
                "Zone 2- Enter the amount of net earnings from\nself-employment allocated to Zone 2 for the tax year on\nline 52c."
            )
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_3.field_32",
    type="money",
    mode="calculated",
    provides="it203_mctmt_zone_1"
)
def mctmt_zone_1(context):
    line_52b = field(
        context,
        "ny.source_documents.it203_2025_fill_in.page_3.field_30",
        type="money"
    )
    src_embedded = embedded("52d MCTMT for Zone 1")
    src_instruction = instruction(
        "ny.source_documents.it203i_2025.section_0049",
        "Multiply the amount on line 52b by 0.60% (0.0060)."
    )
    if line_52b is None:
        return no_value(evidence=[src_embedded, src_instruction])
    if line_52b <= dollars(50000):
        return value(dollars(0), evidence=[src_embedded, src_instruction])
    tax = round_dollars(line_52b * 0.0060)
    return value(tax, evidence=[src_embedded, src_instruction])


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_3.field_33",
    type="money",
    mode="calculated",
    provides="it203_mctmt_zone_2"
)
def mctmt_zone_2(context):
    line_52c = field(
        context,
        "ny.source_documents.it203_2025_fill_in.page_3.field_31",
        type="money"
    )
    src_embedded = embedded("52e MCTMT for Zone 2")
    src_instruction = instruction(
        "ny.source_documents.it203i_2025.section_0050",
        "Multiply the amount on line 52c by 0.34% (0.0034)."
    )
    if line_52c is None:
        return no_value(evidence=[src_embedded, src_instruction])
    if line_52c <= dollars(50000):
        return value(dollars(0), evidence=[src_embedded, src_instruction])
    tax = round_dollars(line_52c * 0.0034)
    return value(tax, evidence=[src_embedded, src_instruction])


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_3.field_34",
    type="money",
    mode="calculated",
    provides="it203_total_mctmt"
)
def total_mctmt(context):
    field_52d = field(
        context,
        "ny.source_documents.it203_2025_fill_in.page_3.field_32",
        type="money"
    )
    field_52e = field(
        context,
        "ny.source_documents.it203_2025_fill_in.page_3.field_33",
        type="money"
    )
    source = embedded("52f Total MCTMT (add lines 52d and 52e)")
    if field_52d is None and field_52e is None:
        return no_value(evidence=[source])
    d_val = field_52d if field_52d is not None else dollars(0)
    e_val = field_52e if field_52e is not None else dollars(0)
    return value(d_val + e_val, evidence=[source])

@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_3.field_35",
    type="money",
    mode="copied"
)
def yonkers_nonresident_earnings_tax(context):
    amount = semantic_value(
        context,
        "total_nonresident_earnings_tax",
        type="money",
    )
    if amount is None:
        amount = fact(
            context,
            "total_nonresident_earnings_tax",
            type="money",
            label="Yonkers nonresident earnings tax (Form Y-203)"
        )
    src_embedded = embedded("53 Yonkers nonresident earnings tax")
    src_instruction = instruction(
        "ny.source_documents.it203i_2025.section_0051",
        "Enter the amount of tax on line 53 and submit\nForm Y-203 with your return."
    )
    if amount is None:
        return no_value(evidence=[src_embedded, src_instruction])
    return value(amount, evidence=[src_embedded, src_instruction])


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_3.field_36",
    type="money",
    mode="copied"
)
def part_year_yonkers_resident_income_tax_surcharge(context):
    amount = semantic_value(
        context,
        "part_year_yonkers_resident_income_tax_surcharge",
        type="money"
    )
    src_embedded = embedded("(Form\u202fIT-360.1) 54")
    src_instruction = instruction(
        "ny.source_documents.it203i_2025.section_0052",
        "Enter the tax\namount on line 54 and submit Form IT-360.1 with your return."
    )
    if amount is None:
        return no_value(evidence=[src_embedded, src_instruction])
    return value(amount, evidence=[src_embedded, src_instruction])


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_3.field_37",
    type="money",
    mode="calculated",
    provides="total_nyc_yonkers_taxes_surcharges_and_mctmt"
)
def total_nyc_yonkers_taxes_surcharges_and_mctmt(context):
    line_52a = field(
        context,
        "ny.source_documents.it203_2025_fill_in.page_3.field_29",
        type="money",
        blank="zero"
    )
    line_52f = field(
        context,
        "ny.source_documents.it203_2025_fill_in.page_3.field_34",
        type="money",
        blank="zero"
    )
    line_53 = field(
        context,
        "ny.source_documents.it203_2025_fill_in.page_3.field_35",
        type="money",
        blank="zero"
    )
    line_54 = field(
        context,
        "ny.source_documents.it203_2025_fill_in.page_3.field_36",
        type="money",
        blank="zero"
    )
    source = embedded(
        "55 Total New York City and Yonkers taxes / surcharges and MCTMT (add lines 52a, and 52f through 54)"
    )
    total = line_52a + line_52f + line_53 + line_54
    return value(total, evidence=[source])

@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_3.field_38",
    type="money",
    mode="calculated",
    provides="it203_sales_or_use_tax"
)
def sales_or_use_tax(context):
    src_embedded = embedded("56 Sales or use tax (Do not leave blank.)")
    src_zero = instruction(
        "ny.source_documents.it203i_2025.section_0055",
        "If you do not owe any sales or use tax, you must enter 0 on\nline 56. Do not leave line 56 blank."
    )
    src_st141 = instruction(
        "ny.source_documents.it203i_2025.section_0055",
        "Include the amount from Form ST-141, line 7, on Form IT-203,\nline 56. Do not submit Form ST-141 with your return."
    )
    src_chart = instruction(
        "ny.source_documents.it203i_2025.section_0054",
        "If your federal\nadjusted gross income\n(line 19) is:\nEnter on line 56:"
    )
    src_chart_top = instruction(
        "ny.source_documents.it203i_2025.section_0054",
        "of income, or\n$125, whichever\nis smaller"
    )

    owes_tax = fact(
        context,
        "owes_sales_or_use_tax",
        type="boolean",
        label="Do you owe New York State sales or compensating use tax?"
    )
    if owes_tax is False:
        return value(dollars(0), evidence=[src_embedded, src_zero])
    if owes_tax is None:
        return no_value(evidence=[src_embedded, src_zero])

    uses_st141 = fact(
        context,
        "uses_form_st141",
        type="boolean",
        label="Did you calculate your sales or use tax using Form ST-141?"
    )
    if uses_st141:
        st141_amount = fact(
            context,
            "sales_use_tax_form_st141",
            type="money",
            label="Sales or use tax from Form ST-141, line 7"
        )
        if st141_amount is None:
            return no_value(evidence=[src_embedded, src_st141])
        return value(st141_amount, evidence=[src_embedded, src_st141])

    line_19 = field(
        context,
        "ny.source_documents.it203_2025_fill_in.page_2.field_41",
        type="money",
        blank="zero"
    )

    tax_amount = lookup(
        context,
        "ny.formit203.sales_tax",
        keys=[line_19],
        type="money",
        column="tax_amount"
    )
    if tax_amount is not None and tax_amount > dollars(0):
        return value(tax_amount, evidence=[src_embedded, src_chart])

    rate = lookup(
        context,
        "ny.formit203.sales_tax",
        keys=[line_19],
        type="rate",
        column="rate"
    )
    max_tax = lookup(
        context,
        "ny.formit203.sales_tax",
        keys=[line_19],
        type="money",
        column="max_tax_amount"
    )
    if rate is not None and max_tax is not None:
        computed = round_dollars(line_19 * rate)
        return value(min(computed, max_tax), evidence=[src_embedded, src_chart, src_chart_top])

    return no_value(evidence=[src_embedded, src_zero])

@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_3.field_39",
    type="money",
    mode="copied"
)
def voluntary_contributions(context):
    amount = semantic_value(
        context,
        "total_voluntary_contributions",
        type="money"
    )
    src_embedded = embedded("57 Voluntary contributions (Form IT-227, Part 2, line 1)")
    src_instruction = instruction(
        "ny.source_documents.it203i_2025.section_0056",
        "If Yes, complete Form IT-227 and enter the amount from\nPart 2, line 1. Submit Form IT-227 with your return."
    )
    if amount is None:
        return no_value(evidence=[src_embedded, src_instruction])
    return value(amount, evidence=[src_embedded, src_instruction])


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_3.field_40",
    type="money",
    mode="calculated",
    provides="it203_total_taxes_and_voluntary_contributions"
)
def total_taxes_and_voluntary_contributions(context):
    line_50 = field(
        context,
        "ny.source_documents.it203_2025_fill_in.page_3.field_26",
        type="money",
        blank="zero"
    )
    line_55 = field(
        context,
        "ny.source_documents.it203_2025_fill_in.page_3.field_37",
        type="money",
        blank="zero"
    )
    line_56 = field(
        context,
        "ny.source_documents.it203_2025_fill_in.page_3.field_38",
        type="money",
        blank="zero"
    )
    line_57 = field(
        context,
        "ny.source_documents.it203_2025_fill_in.page_3.field_39",
        type="money",
        blank="zero"
    )
    source = embedded("and voluntary contributions (add lines 50, 55, 56, and 57)")
    total = line_50 + line_55 + line_56 + line_57
    return value(total, evidence=[source])


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_4.field_1",
    type="text",
    mode="user_entry"
)
def taxpayer_ssn_page_4(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Enter your Social Security number"
    )
    return value(ssn, evidence=[embedded("Enter your Social Security number")])


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_4.field_2",
    type="money",
    mode="copied"
)
def enter_line_58_amount(context):
    amount = field(
        context,
        "ny.source_documents.it203_2025_fill_in.page_3.field_40",
        type="money"
    )
    source = embedded("59 Enter amount from line 58 ............................................................................................................. 59")
    if amount is None:
        return no_value(evidence=[source])
    return value(amount, evidence=[source])

@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_4.field_3",
    type="money",
    mode="calculated",
    provides="part_year_nyc_school_tax_credit_fixed_amount"
)
def part_year_nyc_school_tax_credit_fixed(context):
    taxpayer_months = field(
        context,
        "ny.source_documents.it203_2025_fill_in.page_1.field_45",
        type="whole_number"
    )
    spouse_months = field(
        context,
        "ny.source_documents.it203_2025_fill_in.page_1.field_46",
        type="whole_number"
    )

    t_m = taxpayer_months if taxpayer_months is not None else 0
    s_m = spouse_months if spouse_months is not None else 0
    if t_m <= 0 and s_m <= 0:
        return no_value(
            evidence=[
                embedded("60 Part-year NYC school tax credit (fixed amount) (also complete E on front). 60"),
                instruction(
                    "ny.source_documents.it203i_2025.section_0057",
                    "If you are not a New York City part-year resident, you do not\nqualify to claim this credit. Go to line 61."
                )
            ]
        )

    item_c_yes = (
        field(context, "ny.source_documents.it203_2025_fill_in.page_1.field_35", type="choice")
        == "yes"
    )
    if item_c_yes:
        return no_value(
            evidence=[
                embedded("60 Part-year NYC school tax credit (fixed amount) (also complete E on front). 60"),
                instruction(
                    "ny.source_documents.it203i_2025.section_0057",
                    "If you are a New York City part-year resident and marked the\nYes box at item C on the front of Form IT-203 indicating that you\ncan be claimed as a dependent on another taxpayer’s federal\nreturn, or your income*(see chart below) is more than $250,000,\nyou do not qualify for this credit. Go to line 61."
                )
            ]
        )

    line_19 = field(
        context,
        "ny.source_documents.it203_2025_fill_in.page_2.field_41",
        type="money"
    )
    if line_19 is None:
        return no_value(
            evidence=[
                embedded("60 Part-year NYC school tax credit (fixed amount) (also complete E on front). 60"),
                instruction(
                    "ny.source_documents.it203i_2025.section_0057",
                    "If you are a New York City part-year resident and marked the\nYes box at item C on the front of Form IT-203 indicating that you\ncan be claimed as a dependent on another taxpayer’s federal\nreturn, or your income*(see chart below) is more than $250,000,\nyou do not qualify for this credit. Go to line 61."
                )
            ]
        )

    line_9 = field(
        context,
        "ny.source_documents.it203_2025_fill_in.page_2.field_19",
        type="money",
        blank="zero"
    )
    income = line_19 - line_9
    if income > dollars(250000):
        return no_value(
            evidence=[
                embedded("60 Part-year NYC school tax credit (fixed amount) (also complete E on front). 60"),
                instruction(
                    "ny.source_documents.it203i_2025.section_0057",
                    "If you are a New York City part-year resident and marked the\nYes box at item C on the front of Form IT-203 indicating that you\ncan be claimed as a dependent on another taxpayer’s federal\nreturn, or your income*(see chart below) is more than $250,000,\nyou do not qualify for this credit. Go to line 61."
                ),
                instruction(
                    "ny.source_documents.it203i_2025.section_0057",
                    "*Income, for purposes of determining your New York City\nschool tax credit, means your federal adjusted gross income\nfrom Form IT-203, line 19 (Federal amount column), minus\ndistributions from an individual retirement account and an\nindividual retirement annuity, from Form IT-203, line 9 (Federal\namount column), if they were included in your federal adjusted\ngross income."
                )
            ]
        )

    is_mfj = field(context, "ny.source_documents.it203_2025_fill_in.page_1.field_29", type="choice") is not None
    is_mfs = field(context, "ny.source_documents.it203_2025_fill_in.page_1.field_30", type="choice") is not None
    is_hoh = field(context, "ny.source_documents.it203_2025_fill_in.page_1.field_31", type="choice") is not None
    is_qss = field(context, "ny.source_documents.it203_2025_fill_in.page_1.field_32", type="choice") is not None

    if is_mfj:
        if t_m > 0 and s_m > 0:
            months = max(t_m, s_m)
            status_key = "married_filing_jointly"
            credit = lookup(
                context,
                "ny.formit203.nyc_school_tax_credit_fixed",
                keys=[months, status_key],
                type="money",
                column="credit"
            )
            if credit is not None:
                return value(
                    credit,
                    evidence=[
                        embedded("60 Part-year NYC school tax credit (fixed amount) (also complete E on front). 60"),
                        instruction(
                            "ny.source_documents.it203i_2025.section_0057",
                            "If you are filing status , and both spouses were part-year city\nresidents, determine your credit using the third column in the tax\ncredit proration chart. If both spouses do not have the same city\nresident period, determine the credit using the number of months\nfor the spouse with the longer city resident period."
                        )
                    ]
                )
            return no_value(
                evidence=[
                    embedded("60 Part-year NYC school tax credit (fixed amount) (also complete E on front). 60"),
                    instruction(
                        "ny.source_documents.it203i_2025.section_0057",
                        "If you are filing status , and both spouses were part-year city\nresidents, determine your credit using the third column in the tax\ncredit proration chart. If both spouses do not have the same city\nresident period, determine the credit using the number of months\nfor the spouse with the longer city resident period."
                    )
                ]
            )
        elif t_m > 0:
            months = t_m
            status_key = "married_filing_separately"
            credit = lookup(
                context,
                "ny.formit203.nyc_school_tax_credit_fixed",
                keys=[months, status_key],
                type="money",
                column="credit"
            )
            if credit is not None:
                return value(
                    credit,
                    evidence=[
                        embedded("60 Part-year NYC school tax credit (fixed amount) (also complete E on front). 60"),
                        instruction(
                            "ny.source_documents.it203i_2025.section_0057",
                            "If one spouse was a New York City part-year resident and\nthe other spouse was a city nonresident for the entire year,\ndetermine the part-year resident’s credit using the second\ncolumn and filing status . The nonresident spouse may not\ntake a credit."
                        )
                    ]
                )
            return no_value(
                evidence=[
                    embedded("60 Part-year NYC school tax credit (fixed amount) (also complete E on front). 60"),
                    instruction(
                        "ny.source_documents.it203i_2025.section_0057",
                        "If one spouse was a New York City part-year resident and\nthe other spouse was a city nonresident for the entire year,\ndetermine the part-year resident’s credit using the second\ncolumn and filing status . The nonresident spouse may not\ntake a credit."
                    )
                ]
            )
        elif s_m > 0:
            months = s_m
            status_key = "married_filing_separately"
            credit = lookup(
                context,
                "ny.formit203.nyc_school_tax_credit_fixed",
                keys=[months, status_key],
                type="money",
                column="credit"
            )
            if credit is not None:
                return value(
                    credit,
                    evidence=[
                        embedded("60 Part-year NYC school tax credit (fixed amount) (also complete E on front). 60"),
                        instruction(
                            "ny.source_documents.it203i_2025.section_0057",
                            "If one spouse was a New York City part-year resident and\nthe other spouse was a city nonresident for the entire year,\ndetermine the part-year resident’s credit using the second\ncolumn and filing status . The nonresident spouse may not\ntake a credit."
                        )
                    ]
                )
            return no_value(
                evidence=[
                    embedded("60 Part-year NYC school tax credit (fixed amount) (also complete E on front). 60"),
                    instruction(
                        "ny.source_documents.it203i_2025.section_0057",
                        "If one spouse was a New York City part-year resident and\nthe other spouse was a city nonresident for the entire year,\ndetermine the part-year resident’s credit using the second\ncolumn and filing status . The nonresident spouse may not\ntake a credit."
                    )
                ]
            )
        else:
            return no_value(
                evidence=[
                    embedded("60 Part-year NYC school tax credit (fixed amount) (also complete E on front). 60"),
                    instruction(
                        "ny.source_documents.it203i_2025.section_0057",
                        "If you are not a New York City part-year resident, you do not\nqualify to claim this credit. Go to line 61."
                    )
                ]
            )
    else:
        if t_m <= 0:
            return no_value(
                evidence=[
                    embedded("60 Part-year NYC school tax credit (fixed amount) (also complete E on front). 60"),
                    instruction(
                        "ny.source_documents.it203i_2025.section_0057",
                        "If you are not a New York City part-year resident, you do not\nqualify to claim this credit. Go to line 61."
                    )
                ]
            )
        months = t_m
        if is_qss:
            status_key = "qualifying_surviving_spouse"
            credit = lookup(
                context,
                "ny.formit203.nyc_school_tax_credit_fixed",
                keys=[months, status_key],
                type="money",
                column="credit"
            )
            if credit is not None:
                return value(
                    credit,
                    evidence=[
                        embedded("60 Part-year NYC school tax credit (fixed amount) (also complete E on front). 60"),
                        instruction(
                            "ny.source_documents.it203i_2025.section_0057",
                            "If you are filing status , determine your credit using the third\ncolumn in the tax credit proration chart."
                        )
                    ]
                )
            return no_value(
                evidence=[
                    embedded("60 Part-year NYC school tax credit (fixed amount) (also complete E on front). 60"),
                    instruction(
                        "ny.source_documents.it203i_2025.section_0057",
                        "If you are filing status , determine your credit using the third\ncolumn in the tax credit proration chart."
                    )
                ]
            )
        elif is_mfs:
            status_key = "married_filing_separately"
            credit = lookup(
                context,
                "ny.formit203.nyc_school_tax_credit_fixed",
                keys=[months, status_key],
                type="money",
                column="credit"
            )
            if credit is not None:
                return value(
                    credit,
                    evidence=[
                        embedded("60 Part-year NYC school tax credit (fixed amount) (also complete E on front). 60"),
                        instruction(
                            "ny.source_documents.it203i_2025.section_0057",
                            "If you are filing status , , or , determine your credit using\nthe second column in the tax credit proration chart."
                        )
                    ]
                )
            return no_value(
                evidence=[
                    embedded("60 Part-year NYC school tax credit (fixed amount) (also complete E on front). 60"),
                    instruction(
                        "ny.source_documents.it203i_2025.section_0057",
                        "If you are filing status , , or , determine your credit using\nthe second column in the tax credit proration chart."
                    )
                ]
            )
        elif is_hoh:
            status_key = "head_of_household"
            credit = lookup(
                context,
                "ny.formit203.nyc_school_tax_credit_fixed",
                keys=[months, status_key],
                type="money",
                column="credit"
            )
            if credit is not None:
                return value(
                    credit,
                    evidence=[
                        embedded("60 Part-year NYC school tax credit (fixed amount) (also complete E on front). 60"),
                        instruction(
                            "ny.source_documents.it203i_2025.section_0057",
                            "If you are filing status , , or , determine your credit using\nthe second column in the tax credit proration chart."
                        )
                    ]
                )
            return no_value(
                evidence=[
                    embedded("60 Part-year NYC school tax credit (fixed amount) (also complete E on front). 60"),
                    instruction(
                        "ny.source_documents.it203i_2025.section_0057",
                        "If you are filing status , , or , determine your credit using\nthe second column in the tax credit proration chart."
                    )
                ]
            )
        else:
            status_key = "single"
            credit = lookup(
                context,
                "ny.formit203.nyc_school_tax_credit_fixed",
                keys=[months, status_key],
                type="money",
                column="credit"
            )
            if credit is not None:
                return value(
                    credit,
                    evidence=[
                        embedded("60 Part-year NYC school tax credit (fixed amount) (also complete E on front). 60"),
                        instruction(
                            "ny.source_documents.it203i_2025.section_0057",
                            "If you are filing status , , or , determine your credit using\nthe second column in the tax credit proration chart."
                        )
                    ]
                )
            return no_value(
                evidence=[
                    embedded("60 Part-year NYC school tax credit (fixed amount) (also complete E on front). 60"),
                    instruction(
                        "ny.source_documents.it203i_2025.section_0057",
                        "If you are filing status , , or , determine your credit using\nthe second column in the tax credit proration chart."
                    )
                ]
            )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_4.field_4",
    type="money",
    mode="calculated",
    provides="part_year_nyc_school_tax_credit_rate_reduction_amount"
)
def part_year_nyc_school_tax_credit_rate_reduction(context):
    taxpayer_months = field(
        context,
        "ny.source_documents.it203_2025_fill_in.page_1.field_45",
        type="whole_number"
    )
    spouse_months = field(
        context,
        "ny.source_documents.it203_2025_fill_in.page_1.field_46",
        type="whole_number"
    )

    t_m = taxpayer_months if taxpayer_months is not None else 0
    s_m = spouse_months if spouse_months is not None else 0
    if t_m <= 0 and s_m <= 0:
        return no_value(
            evidence=[
                embedded("60a NYC school tax credit (rate reduction amount)...................... 60a"),
                instruction(
                    "ny.source_documents.it203i_2025.section_0057",
                    "If you are not a New York City part-year resident, you do not\nqualify to claim this credit. Go to line 61."
                )
            ]
        )

    item_c_yes = (
        field(context, "ny.source_documents.it203_2025_fill_in.page_1.field_35", type="choice")
        == "yes"
    )
    if item_c_yes:
        return no_value(
            evidence=[
                embedded("60a NYC school tax credit (rate reduction amount)...................... 60a"),
                instruction(
                    "ny.source_documents.it203i_2025.section_0057",
                    "or your income (see below) is more than $500,000, you do not\nqualify to claim this credit. Go to line 61."
                )
            ]
        )

    line_19 = field(
        context,
        "ny.source_documents.it203_2025_fill_in.page_2.field_41",
        type="money"
    )
    if line_19 is None:
        return no_value(
            evidence=[
                embedded("60a NYC school tax credit (rate reduction amount)...................... 60a"),
                instruction(
                    "ny.source_documents.it203i_2025.section_0057",
                    "or your income (see below) is more than $500,000, you do not\nqualify to claim this credit. Go to line 61."
                )
            ]
        )

    line_9 = field(
        context,
        "ny.source_documents.it203_2025_fill_in.page_2.field_19",
        type="money",
        blank="zero"
    )
    income = line_19 - line_9
    if income > dollars(500000):
        return no_value(
            evidence=[
                embedded("60a NYC school tax credit (rate reduction amount)...................... 60a"),
                instruction(
                    "ny.source_documents.it203i_2025.section_0057",
                    "or your income (see below) is more than $500,000, you do not\nqualify to claim this credit. Go to line 61."
                )
            ]
        )

    city_taxable_income = semantic_value(
        context,
        "nyc_taxable_income",
        type="money"
    )
    if city_taxable_income is None:
        return no_value(
            evidence=[
                embedded("60a NYC school tax credit (rate reduction amount)...................... 60a"),
                instruction(
                    "ny.source_documents.it203i_2025.section_0057",
                    "If you are a New York City part-year resident and marked No\nat item C on the front of Form IT-203, use your New York City\ntaxable income (see below) to calculate your credit."
                )
            ]
        )

    taxable_income = max(dollars(0), city_taxable_income)

    is_mfj = field(context, "ny.source_documents.it203_2025_fill_in.page_1.field_29", type="choice") is not None
    is_hoh = field(context, "ny.source_documents.it203_2025_fill_in.page_1.field_31", type="choice") is not None
    is_qss = field(context, "ny.source_documents.it203_2025_fill_in.page_1.field_32", type="choice") is not None

    if is_mfj or is_qss:
        base_credit = lookup(
            context,
            "ny.formit203.nyc_school_tax_credit_rate_reduction_mfj",
            keys=[taxable_income],
            type="money",
            column="base_credit"
        )
        rate = lookup(
            context,
            "ny.formit203.nyc_school_tax_credit_rate_reduction_mfj",
            keys=[taxable_income],
            type="rate",
            column="rate"
        )
        excess_over = lookup(
            context,
            "ny.formit203.nyc_school_tax_credit_rate_reduction_mfj",
            keys=[taxable_income],
            type="money",
            column="excess_over"
        )
        if base_credit is None or rate is None or excess_over is None:
            return no_value(
                evidence=[
                    embedded("60a NYC school tax credit (rate reduction amount)...................... 60a"),
                    instruction(
                        "ny.source_documents.it203i_2025.section_0057",
                        "Calculation of NYC school tax credit\n(rate reduction amount) for married filing jointly \n\nand qualifying surviving spouse "
                    )
                ]
            )
        credit = round_dollars(base_credit + (taxable_income - excess_over) * rate)
        return value(
            max(dollars(0), credit),
            evidence=[
                embedded("60a NYC school tax credit (rate reduction amount)...................... 60a"),
                instruction(
                    "ny.source_documents.it203i_2025.section_0057",
                    "Calculation of NYC school tax credit\n(rate reduction amount) for married filing jointly \n\nand qualifying surviving spouse "
                )
            ]
        )
    elif is_hoh:
        base_amount = lookup(
            context,
            "ny.formit203.nyc_school_tax_credit_rate_reduction_hoh",
            keys=[taxable_income],
            type="money",
            column="base_amount"
        )
        rate = lookup(
            context,
            "ny.formit203.nyc_school_tax_credit_rate_reduction_hoh",
            keys=[taxable_income],
            type="rate",
            column="rate"
        )
        excess_over = lookup(
            context,
            "ny.formit203.nyc_school_tax_credit_rate_reduction_hoh",
            keys=[taxable_income],
            type="money",
            column="excess_over"
        )
        if base_amount is None or rate is None or excess_over is None:
            return no_value(
                evidence=[
                    embedded("60a NYC school tax credit (rate reduction amount)...................... 60a"),
                    instruction(
                        "ny.source_documents.it203i_2025.section_0057",
                        "Calculation of NYC school tax credit\n(rate reduction amount) for head of household "
                    )
                ]
            )
        credit = round_dollars(base_amount + (taxable_income - excess_over) * rate)
        return value(
            max(dollars(0), credit),
            evidence=[
                embedded("60a NYC school tax credit (rate reduction amount)...................... 60a"),
                instruction(
                    "ny.source_documents.it203i_2025.section_0057",
                    "Calculation of NYC school tax credit\n(rate reduction amount) for head of household "
                )
            ]
        )
    else:
        base_amount = lookup(
            context,
            "ny.formit203.nyc_school_tax_credit_rate_reduction_single",
            keys=[taxable_income],
            type="money",
            column="base_amount"
        )
        rate = lookup(
            context,
            "ny.formit203.nyc_school_tax_credit_rate_reduction_single",
            keys=[taxable_income],
            type="rate",
            column="rate"
        )
        amount_over = lookup(
            context,
            "ny.formit203.nyc_school_tax_credit_rate_reduction_single",
            keys=[taxable_income],
            type="money",
            column="amount_over"
        )
        if base_amount is None or rate is None or amount_over is None:
            return no_value(
                evidence=[
                    embedded("60a NYC school tax credit (rate reduction amount)...................... 60a"),
                    instruction(
                        "ny.source_documents.it203i_2025.section_0057",
                        "Calculation of NYC school tax credit\n(rate reduction amount) for single  and\n\nmarried filing separately "
                    )
                ]
            )
        credit = round_dollars(base_amount + (taxable_income - amount_over) * rate)
        return value(
            max(dollars(0), credit),
            evidence=[
                embedded("60a NYC school tax credit (rate reduction amount)...................... 60a"),
                instruction(
                    "ny.source_documents.it203i_2025.section_0057",
                    "Calculation of NYC school tax credit\n(rate reduction amount) for single  and\n\nmarried filing separately "
                )
            ]
        )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_4.field_5",
    type="money",
    mode="calculated",
    provides="nyc_income_tax_elimination_credit"
)
def nyc_income_tax_elimination_credit_line_60b(context):
    credit = semantic_value(
        context,
        "it270_nyc_income_tax_elimination_credit",
        type="money"
    )
    if credit is not None:
        return value(
            credit,
            evidence=[
                embedded("60b NYC income tax elimination credit .................................... 60b"),
                instruction(
                    "ny.source_documents.it203i_2025.section_0057",
                    "Review the instructions for Form IT-270, New York City Income\nTax Elimination Credit, to see if you qualify for this credit. If you\nqualify, complete Form IT-270 and transfer the credit amount\nfrom Form IT-270 to Form IT-203, line 60b."
                )
            ]
        )
    return no_value(
        evidence=[
            embedded("60b NYC income tax elimination credit .................................... 60b"),
            instruction(
                "ny.source_documents.it203i_2025.section_0057",
                "Review the instructions for Form IT-270, New York City Income\nTax Elimination Credit, to see if you qualify for this credit. If you\nqualify, complete Form IT-270 and transfer the credit amount\nfrom Form IT-270 to Form IT-203, line 60b."
            )
        ]
    )

@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_4.field_6",
    type="money",
    mode="copied"
)
def other_refundable_credits(context):
    amount = semantic_value(
        context,
        "total_nys_nyc_yonkers_mctmt_refundable_credits",
        type="money"
    )
    src_embedded = embedded("61 Other refundable credits (Form IT-203-ATT, line 17) ............. 61")
    src_instruction = instruction(
        "ny.source_documents.it203i_2025.section_0057",
        "If you are claiming any refundable credits, complete the\nappropriate credit forms and Form IT-203-ATT. Transfer the\namount of refundable credits to line 61."
    )
    if amount is None:
        return no_value(evidence=[src_embedded, src_instruction])
    return value(amount, evidence=[src_embedded, src_instruction])


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_4.field_7",
    type="money",
    mode="user_entry",
    provides="it203_nys_tax_withheld",
)
def total_nys_tax_withheld(context):
    amount = fact(
        context,
        "total_new_york_state_tax_withheld",
        type="money",
        label="Total New York State tax withheld"
    )
    return value(
        amount,
        evidence=[
            embedded("62 Total New York State tax withheld ................................... 62"),
            instruction(
                "ny.source_documents.it203i_2025.section_0057",
                "Enter on the appropriate line your total New York State, New\nYork City, and Yonkers tax withheld from any of the following:\n• Form IT-2, Summary of W-2 Statements\n• Form IT-1099-R, Summary of Federal Form 1099-R\nStatements\n• Form 1099-G, Certain Government Payments\n• Form W-2G, Certain Gambling Winnings."
            )
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_4.field_8",
    type="money",
    mode="user_entry",
    provides="it203_nyc_tax_withheld",
)
def total_nyc_tax_withheld(context):
    amount = fact(
        context,
        "total_new_york_city_tax_withheld",
        type="money",
        label="Total New York City tax withheld"
    )
    return value(
        amount,
        evidence=[
            embedded("63 Total New York City tax withheld ..................................... 63"),
            instruction(
                "ny.source_documents.it203i_2025.section_0057",
                "Enter on the appropriate line your total New York State, New\nYork City, and Yonkers tax withheld from any of the following:\n• Form IT-2, Summary of W-2 Statements\n• Form IT-1099-R, Summary of Federal Form 1099-R\nStatements\n• Form 1099-G, Certain Government Payments\n• Form W-2G, Certain Gambling Winnings."
            )
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_4.field_9",
    type="money",
    mode="user_entry",
    provides="it203_yonkers_tax_withheld",
)
def total_yonkers_tax_withheld(context):
    amount = fact(
        context,
        "total_yonkers_tax_withheld",
        type="money",
        label="Total Yonkers tax withheld"
    )
    return value(
        amount,
        evidence=[
            embedded("64 Total Yonkers tax withheld ............................................... 64"),
            instruction(
                "ny.source_documents.it203i_2025.section_0057",
                "Enter on the appropriate line your total New York State, New\nYork City, and Yonkers tax withheld from any of the following:\n• Form IT-2, Summary of W-2 Statements\n• Form IT-1099-R, Summary of Federal Form 1099-R\nStatements\n• Form 1099-G, Certain Government Payments\n• Form W-2G, Certain Gambling Winnings."
            )
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_4.field_10",
    type="money",
    mode="user_entry"
)
def total_estimated_tax_payments(context):
    amount = fact(
        context,
        "total_estimated_tax_payments_and_amount_paid_with_form_it_370",
        type="money",
        label="Total estimated tax payments and amount paid with Form IT-370"
    )
    return value(
        amount,
        evidence=[
            embedded("65 Total estimated tax payments and amount paid with Form\u202fIT-370 65"),
            instruction(
                "ny.source_documents.it203i_2025.section_0057",
                "Enter the total of:\n• your 2025 estimated tax payments for New York State, New\nYork City, Yonkers, and metropolitan commuter transportation\nmobility tax (include your last installment even if paid in\n2026)."
            )
        ]
    )

@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_4.field_11",
    type="money",
    mode="calculated",
    provides="total_payments_and_refundable_credits"
)
def total_payments_and_refundable_credits_line_66(context):
    line_60 = field(
        context,
        "ny.source_documents.it203_2025_fill_in.page_4.field_3",
        type="money",
        blank="zero"
    )
    line_60a = field(
        context,
        "ny.source_documents.it203_2025_fill_in.page_4.field_4",
        type="money",
        blank="zero"
    )
    line_60b = field(
        context,
        "ny.source_documents.it203_2025_fill_in.page_4.field_5",
        type="money",
        blank="zero"
    )
    line_61 = field(
        context,
        "ny.source_documents.it203_2025_fill_in.page_4.field_6",
        type="money",
        blank="zero"
    )
    line_62 = field(
        context,
        "ny.source_documents.it203_2025_fill_in.page_4.field_7",
        type="money",
        blank="zero"
    )
    line_63 = field(
        context,
        "ny.source_documents.it203_2025_fill_in.page_4.field_8",
        type="money",
        blank="zero"
    )
    line_64 = field(
        context,
        "ny.source_documents.it203_2025_fill_in.page_4.field_9",
        type="money",
        blank="zero"
    )
    line_65 = field(
        context,
        "ny.source_documents.it203_2025_fill_in.page_4.field_10",
        type="money",
        blank="zero"
    )
    total = (
        line_60 + line_60a + line_60b + line_61 +
        line_62 + line_63 + line_64 + line_65
    )
    return value(
        total,
        evidence=[
            embedded("66 Total payments and refundable credits (add lines 60 through 65)")
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_4.field_12",
    type="money",
    mode="calculated",
    provides="it203_amount_overpaid"
)
def amount_overpaid_line_67(context):
    line_59 = field(
        context,
        "ny.source_documents.it203_2025_fill_in.page_4.field_2",
        type="money",
        blank="zero"
    )
    line_66 = field(
        context,
        "ny.source_documents.it203_2025_fill_in.page_4.field_11",
        type="money",
        blank="zero"
    )
    src_embedded = embedded(
        "67 Amount overpaid (if line 66 is more than line 59, subtract line 59 from line 66)"
    )
    src_instruction = instruction(
        "ny.source_documents.it203i_2025.section_0058",
        "If you have to pay an estimated tax penalty (see line 71\ninstructions), subtract the penalty from the overpayment and\nenter the net overpayment on line 67."
    )
    if line_66 <= line_59:
        return no_value(evidence=[src_embedded, src_instruction])
    overpayment = line_66 - line_59
    penalty = fact(
        context,
        "estimated_tax_penalty",
        type="money",
        label="Estimated tax penalty"
    )
    if penalty is not None:
        if penalty >= overpayment:
            return no_value(evidence=[src_embedded, src_instruction])
        return value(overpayment - penalty, evidence=[src_embedded, src_instruction])
    return value(overpayment, evidence=[src_embedded, src_instruction])


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_4.field_13",
    type="money",
    mode="calculated",
    provides="it203_amount_available_for_refund"
)
def amount_available_for_refund_line_68(context):
    line_67 = field(
        context,
        "ny.source_documents.it203_2025_fill_in.page_4.field_12",
        type="money"
    )
    src_embedded = embedded(
        "68 Amount of line 67 available for refund (subtract line 69 from line 67)"
    )
    src_instruction = instruction(
        "ny.source_documents.it203i_2025.section_0058",
        "Subtract the amount on line 69 (estimated tax) from line 67. This\nis the amount available for refund."
    )
    if line_67 is None:
        return no_value(evidence=[src_embedded, src_instruction])
    line_69 = fact(
        context,
        "overpayment_applied_to_estimated_tax",
        type="money",
        label="Amount of line 67 that you want applied to your 2026 estimated tax"
    )
    applied = min(max(dollars(0), line_69), max(dollars(0), line_67)) if line_69 is not None else dollars(0)
    return value(max(dollars(0), line_67 - applied), evidence=[src_embedded, src_instruction])


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_4.field_14",
    type="money",
    mode="copied"
)
def deposit_into_nys_529_account_line_68a(context):
    amount = semantic_value(
        context,
        "total_nys_529_contribution_allocation",
        type="money"
    )
    src_embedded = embedded(
        "68a Amount of line 68 that you want to deposit into a NYS 529 account (Form IT-195, line 4) (also submit Form IT-195)"
    )
    src_instruction = instruction(
        "ny.source_documents.it203i_2025.section_0058",
        "Enter on line 68a the amount from Form IT-195, Allocation of\nRefund, line 4."
    )
    if amount is None:
        return no_value(evidence=[src_embedded, src_instruction])
    return value(amount, evidence=[src_embedded, src_instruction])


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_4.field_15",
    type="money",
    mode="calculated",
    provides="it203_total_refund_after_nys_529_deposit"
)
def total_refund_after_nys_529_deposit_line_68b(context):
    line_68 = field(
        context,
        "ny.source_documents.it203_2025_fill_in.page_4.field_13",
        type="money"
    )
    line_68a = field(
        context,
        "ny.source_documents.it203_2025_fill_in.page_4.field_14",
        type="money",
        blank="zero"
    )
    src_embedded = embedded(
        "68b Total refund after NYS 529 account deposit (subtract line 68a from line 68)"
    )
    src_instruction = instruction(
        "ny.source_documents.it203i_2025.section_0058",
        "Enter the amount of your overpayment you want refunded to\nyou."
    )
    if line_68 is None:
        return no_value(evidence=[src_embedded, src_instruction])
    return value(max(dollars(0), line_68 - max(dollars(0), line_68a)), evidence=[src_embedded, src_instruction])

@field_rule(target='ny.source_documents.it203_2025_fill_in.page_4.field_16', type='choice', mode='choice')
def refund_choice_direct_deposit(context):
    refund_amt = field(context, "ny.source_documents.it203_2025_fill_in.page_4.field_15", type="money")
    if refund_amt is None or refund_amt <= dollars(0):
        return no_value()
    selected = choice(context, 'refund_choice', label='Mark one refund choice', options={'direct_deposit': 'Direct deposit to checking or savings account (fill in line 73)', 'paper_check': 'Paper check'})
    evidence_list = [embedded('Mark one refund choice:'), embedded('direct deposit to checking or'), embedded('savings account (fill in line 73)')]
    if selected == 'direct_deposit':
        return value('direct_deposit', evidence=[embedded('Mark one refund choice:'), embedded('direct deposit to checking or'), embedded('savings account (fill in line 73)')])
    return no_value(evidence=[embedded('Mark one refund choice:'), embedded('direct deposit to checking or'), embedded('savings account (fill in line 73)')])

@field_rule(target='ny.source_documents.it203_2025_fill_in.page_4.field_17', type='choice', mode='choice')
def refund_choice_paper_check(context):
    refund_amt = field(context, "ny.source_documents.it203_2025_fill_in.page_4.field_15", type="money")
    if refund_amt is None or refund_amt <= dollars(0):
        return no_value()
    selected = choice(context, 'refund_choice', label='Mark one refund choice', options={'direct_deposit': 'Direct deposit to checking or savings account (fill in line 73)', 'paper_check': 'Paper check'})
    evidence_list = [embedded('Mark one refund choice:'), embedded('paper'), embedded('check')]
    if selected == 'paper_check':
        return value('paper_check', evidence=[embedded('Mark one refund choice:'), embedded('paper'), embedded('check')])
    return no_value(evidence=[embedded('Mark one refund choice:'), embedded('paper'), embedded('check')])

@field_rule(target='ny.source_documents.it203_2025_fill_in.page_4.field_18', type='money', mode='user_entry')
def amount_applied_to_estimated_tax_line_69(context):
    ev = [embedded('69 Amount of line 67 that you want applied to your 2026'), embedded('estimated tax (see instructions)'), instruction('ny.source_documents.it203i_2025.section_0058', 'Enter the amount of overpayment from line 67 that you want\napplied to your New York State, New York City, Yonkers, and\nmetropolitan commuter transportation mobility tax estimated\ntax for 2026.')]
    amount = fact(context, 'overpayment_applied_to_estimated_tax', type='money', label='Amount of line 67 that you want applied to your 2026 estimated tax')
    if amount is None:
        return no_value(evidence=ev)
    line_67 = field(context, 'ny.source_documents.it203_2025_fill_in.page_4.field_12', type='money', blank='zero')
    return value(min(max(dollars(0), amount), max(dollars(0), line_67)), evidence=ev)

@field_rule(target='ny.source_documents.it203_2025_fill_in.page_4.field_19', type='boolean', mode='user_entry')
def pay_by_electronic_funds_withdrawal(context):
    withdraw = fact(context, 'pay_by_electronic_funds_withdrawal', type='boolean', label='To pay by electronic funds withdrawal, mark an X in the box and fill in lines 73 and 74.')
    return value(withdraw, evidence=[embedded('To pay by electronic'), embedded('funds withdrawal, mark an X in the box'), embedded('and fill in lines 73 and 74.'), instruction('ny.source_documents.it203i_2025.section_0058', 'If you choose to have your payment withdrawn directly from your\nbank account (paying by electronic funds withdrawal), complete\nthe following:\n1. Mark an X in the box.\n2. Enter your account information on line 73.\n3. Enter your electronic funds withdrawal information on line 74.')])

@field_rule(target='ny.source_documents.it203_2025_fill_in.page_4.field_20', type='money', mode='calculated', provides='it203_amount_you_owe')
def amount_you_owe_line_70(context):
    line_59 = field(context, 'ny.source_documents.it203_2025_fill_in.page_4.field_2', type='money', blank='zero')
    line_66 = field(context, 'ny.source_documents.it203_2025_fill_in.page_4.field_11', type='money', blank='zero')
    penalty = fact(context, 'estimated_tax_penalty', type='money', label='Estimated tax penalty')
    other_penalties = fact(context, 'other_penalties_and_interest', type='money', label='Other penalties and interest')
    penalty_amt = penalty if penalty is not None else dollars(0)
    other_amt = other_penalties if other_penalties is not None else dollars(0)
    src_embedded = embedded('70 Amount you owe (if line 66 is less than line 59, subtract line 66 from line 59).')
    src_instruction = instruction('ny.source_documents.it203i_2025.section_0058', 'Enter on line 70 the amount of tax you owe plus any estimated\ntax penalty you owe (see line 71 instructions) and any other\npenalties and interest you owe (see line 72 instructions).')
    src_diff = instruction('ny.source_documents.it203i_2025.section_0058', 'If your estimated tax penalty on line 71 is greater than your\noverpayment on line 67, enter the difference on line 70 (amount\nyou owe).')
    if line_66 < line_59:
        tax_owed = line_59 - line_66
        total_owed = tax_owed + penalty_amt + other_amt
        return value(total_owed, evidence=[src_embedded, src_instruction])
    overpayment = line_66 - line_59
    if penalty_amt > overpayment:
        diff = penalty_amt - overpayment
        total_owed = diff + other_amt
        return value(total_owed, evidence=[src_embedded, src_instruction, src_diff])
    return no_value(evidence=[src_embedded, src_instruction])

@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_4.field_21",
    type="money",
    mode="user_entry"
)
def estimated_tax_penalty_line_71(context):
    penalty = fact(
        context,
        "estimated_tax_penalty",
        type="money",
        label="Estimated tax penalty"
    )
    return value(
        penalty,
        evidence=[
            embedded("71 Estimated tax penalty (include this amount on line 70,"),
            embedded("or reduce the overpayment on line 67)"),
            instruction(
                "ny.source_documents.it203i_2025.section_0058",
                "If you owe an estimated tax penalty:\n1. Enter the penalty amount on line 71."
            )
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_4.field_22",
    type="money",
    mode="user_entry"
)
def other_penalties_and_interest_line_72(context):
    penalties = fact(
        context,
        "other_penalties_and_interest",
        type="money",
        label="Other penalties and interest"
    )
    return value(
        penalties,
        evidence=[
            embedded("72 Other penalties and interest"),
            instruction(
                "ny.source_documents.it203i_2025.section_0058",
                "If you owe a late filing penalty, late payment penalty, or interest:\n1. Calculate the penalty and interest using the Penalty and\nInterest Calculator (search: penalty).\n2. Enter the penalty and interest amount on line 72.\n3. Include that amount in the total on line 70."
            )
        ]
    )

@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_4.field_23",
    type="boolean",
    mode="user_entry"
)
def electronic_funds_foreign_account(context):
    foreign_account = fact(
        context,
        "electronic_funds_foreign_account",
        type="boolean",
        label="If the funds for your payment (or refund) would come from (or go to) an account outside the U.S., mark an X in this box"
    )
    return value(
        foreign_account,
        evidence=[
            embedded("If the funds for your payment (or refund) would come from (or go to) an account outside the U.S., mark an X in this box"),
            instruction(
                "ny.source_documents.it203i_2025.section_0058",
                "If you marked the box that indicates your payment (or refund)\nwould come from (or go to) an account outside the U.S., stop.\nDo not complete lines 73a, 73b, or 73c."
            )
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_4.field_24",
    type="choice",
    mode="choice"
)
def bank_account_type_personal_checking(context):
    refund_amt = field(context, "ny.source_documents.it203_2025_fill_in.page_4.field_15", type="money")
    if refund_amt is None or refund_amt <= dollars(0):
        return no_value()
    selected = choice(
        context,
        "bank_account_type",
        label="Account type",
        options={
            "business_checking": "Business checking",
            "business_savings": "Business savings",
            "personal_checking": "Personal checking",
            "personal_savings": "Personal savings",
        }
    )
    if selected == "personal_checking":
        return value("personal_checking", evidence=[embedded("Personal checking")])
    return no_value(evidence=[embedded("Personal checking")])


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_4.field_25",
    type="choice",
    mode="choice"
)
def bank_account_type_personal_savings(context):
    refund_amt = field(context, "ny.source_documents.it203_2025_fill_in.page_4.field_15", type="money")
    if refund_amt is None or refund_amt <= dollars(0):
        return no_value()
    selected = choice(
        context,
        "bank_account_type",
        label="Account type",
        options={
            "business_checking": "Business checking",
            "business_savings": "Business savings",
            "personal_checking": "Personal checking",
            "personal_savings": "Personal savings",
        }
    )
    if selected == "personal_savings":
        return value("personal_savings", evidence=[embedded("Personal savings")])
    return no_value(evidence=[embedded("Personal savings")])


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_4.field_26",
    type="choice",
    mode="choice"
)
def bank_account_type_business_checking(context):
    refund_amt = field(context, "ny.source_documents.it203_2025_fill_in.page_4.field_15", type="money")
    if refund_amt is None or refund_amt <= dollars(0):
        return no_value()
    selected = choice(
        context,
        "bank_account_type",
        label="Account type",
        options={
            "business_checking": "Business checking",
            "business_savings": "Business savings",
            "personal_checking": "Personal checking",
            "personal_savings": "Personal savings",
        }
    )
    if selected == "business_checking":
        return value("business_checking", evidence=[embedded("Business checking")])
    return no_value(evidence=[embedded("Business checking")])


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_4.field_27",
    type="choice",
    mode="choice"
)
def bank_account_type_business_savings(context):
    refund_amt = field(context, "ny.source_documents.it203_2025_fill_in.page_4.field_15", type="money")
    if refund_amt is None or refund_amt <= dollars(0):
        return no_value()
    selected = choice(
        context,
        "bank_account_type",
        label="Account type",
        options={
            "business_checking": "Business checking",
            "business_savings": "Business savings",
            "personal_checking": "Personal checking",
            "personal_savings": "Personal savings",
        }
    )
    if selected == "business_savings":
        return value("business_savings", evidence=[embedded("Business savings")])
    return no_value(evidence=[embedded("Business savings")])


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_4.field_28",
    type="text",
    mode="user_entry"
)
def routing_number(context):
    number = fact(
        context,
        "routing_number",
        type="text",
        label="73b Routing number"
    )
    return value(
        number,
        evidence=[
            embedded("73b Routing number"),
            instruction(
                "ny.source_documents.it203i_2025.section_0058",
                "On line 73b, enter your bank’s 9-digit routing number (refer to\nyour check or contact your bank)."
            )
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_4.field_29",
    type="text",
    mode="user_entry"
)
def account_number(context):
    number = fact(
        context,
        "account_number",
        type="text",
        label="73c Account number"
    )
    return value(
        number,
        evidence=[
            embedded("73c Account number"),
            instruction(
                "ny.source_documents.it203i_2025.section_0058",
                "On line 73c, enter your account number."
            )
        ]
    )

@field_rule(target='ny.source_documents.it203_2025_fill_in.page_4.field_30', type='date', mode='user_entry')
def electronic_funds_withdrawal_date(context):
    withdrawal_date = fact(context, 'electronic_funds_withdrawal_date', type='date', label='Electronic funds withdrawal Date')
    return value(withdrawal_date, evidence=[embedded('74 Electronic funds withdrawal'), embedded('Date'), instruction('ny.source_documents.it203i_2025.section_0058', 'Enter the date you want the Tax Department to automatically\nwithdraw your payment from your bank account.')])

@field_rule(target='ny.source_documents.it203_2025_fill_in.page_4.field_31', type='money', mode='user_entry')
def electronic_funds_withdrawal_amount(context):
    withdrawal_amount = fact(context, 'electronic_funds_withdrawal_amount', type='money', label='Electronic funds withdrawal Amount')
    return value(withdrawal_amount, evidence=[embedded('74 Electronic funds withdrawal'), embedded('Amount'), instruction('ny.source_documents.it203i_2025.section_0058', 'Enter the amount from line 70 you want electronically withdrawn.')])

@field_rule(target='ny.source_documents.it203_2025_fill_in.page_4.field_32', type='choice', mode='choice')
def third_party_designee_yes(context):
    selected = choice(context, 'third_party_designee', label='Third-party designee?', options={'no': 'No', 'yes': 'Yes'})
    evidence_list = [embedded('Third-party'), embedded('designee? (see instr.)'), embedded('Yes'), instruction('ny.source_documents.it203i_2025.section_0059', '• If Yes, mark an X in the Yes box.')]
    if selected == 'yes':
        return value('yes', evidence=[embedded('Third-party'), embedded('designee? (see instr.)'), embedded('Yes'), instruction('ny.source_documents.it203i_2025.section_0059', '• If Yes, mark an X in the Yes box.')])
    return no_value(evidence=[embedded('Third-party'), embedded('designee? (see instr.)'), embedded('Yes'), instruction('ny.source_documents.it203i_2025.section_0059', '• If Yes, mark an X in the Yes box.')])

@field_rule(target='ny.source_documents.it203_2025_fill_in.page_4.field_33', type='choice', mode='choice')
def third_party_designee_no(context):
    selected = choice(context, 'third_party_designee', label='Third-party designee?', options={'no': 'No', 'yes': 'Yes'})
    evidence_list = [embedded('Third-party'), embedded('designee? (see instr.)'), embedded('No'), instruction('ny.source_documents.it203i_2025.section_0059', '• If No, mark an X in the No box.')]
    if selected == 'no':
        return value('no', evidence=[embedded('Third-party'), embedded('designee? (see instr.)'), embedded('No'), instruction('ny.source_documents.it203i_2025.section_0059', '• If No, mark an X in the No box.')])
    return no_value(evidence=[embedded('Third-party'), embedded('designee? (see instr.)'), embedded('No'), instruction('ny.source_documents.it203i_2025.section_0059', '• If No, mark an X in the No box.')])

@field_rule(target='ny.source_documents.it203_2025_fill_in.page_4.field_34', type='text', mode='user_entry')
def third_party_designee_name(context):
    name = fact(context, 'third_party_designee_name', type='text', label='Print designee’s name')
    return value(name, evidence=[embedded('Print designee’s name'), instruction('ny.source_documents.it203i_2025.section_0059', '– Print the designee’s name, phone number, email address,\n\nand any five numbers the designee chooses as their\npersonal identification number (PIN).')])

@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_4.field_35",
    type="text",
    mode="user_entry"
)
def third_party_designee_phone_area_code(context):
    area_code = fact(
        context,
        "third_party_designee_phone_number.area_code",
        type="text",
        label="Designee’s phone number (area code)"
    )
    return value(
        area_code,
        evidence=[
            embedded("Designee’s ( ) phone number"),
            instruction(
                "ny.source_documents.it203i_2025.section_0059",
                "– Print the designee’s name, phone number, email address,\n\nand any five numbers the designee chooses as their\npersonal identification number (PIN)."
            )
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_4.field_36",
    type="text",
    mode="user_entry"
)
def third_party_designee_phone_local_number(context):
    number = fact(
        context,
        "third_party_designee_phone_number.local_number",
        type="text",
        label="Designee’s phone number"
    )
    return value(
        number,
        evidence=[
            embedded("Designee’s ( ) phone number"),
            instruction(
                "ny.source_documents.it203i_2025.section_0059",
                "– Print the designee’s name, phone number, email address,\n\nand any five numbers the designee chooses as their\npersonal identification number (PIN)."
            )
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_4.field_37",
    type="text",
    mode="user_entry"
)
def third_party_designee_email_address(context):
    email = fact(
        context,
        "third_party_designee_email",
        type="text",
        label="Email:"
    )
    return value(
        email,
        evidence=[
            embedded("Email:"),
            instruction(
                "ny.source_documents.it203i_2025.section_0059",
                "– Print the designee’s name, phone number, email address,\n\nand any five numbers the designee chooses as their\npersonal identification number (PIN)."
            )
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_4.field_38",
    type="text",
    mode="user_entry"
)
def third_party_designee_personal_id_number(context):
    pin = fact(
        context,
        "third_party_designee_pin",
        type="text",
        label="Personal identification number (PIN)"
    )
    return value(
        pin,
        evidence=[
            embedded("Personal number identification (PIN)"),
            instruction(
                "ny.source_documents.it203i_2025.section_0059",
                "– Print the designee’s name, phone number, email address,\n\nand any five numbers the designee chooses as their\npersonal identification number (PIN)."
            )
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_4.field_39",
    type="text",
    mode="user_entry"
)
def paid_preparer_nytprin_number(context):
    nytprin = fact(
        context,
        "preparer_nytprin",
        type="text",
        label="Preparer’s NYTPRIN"
    )
    return value(
        nytprin,
        evidence=[
            embedded("Preparer’s NYTPRIN"),
            instruction(
                "ny.source_documents.it203i_2025.section_0059",
                "When completing this section, enter your New York tax preparer\nregistration identification number (NYTPRIN) if you are required\nto have one."
            )
        ]
    )

@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_4.field_40",
    type="text",
    mode="user_entry"
)
def preparer_nytprin_excl_code(context):
    code = fact(
        context,
        "preparer_nytprin_exclusion_code",
        type="text",
        label="NYTPRIN excl. code"
    )
    return value(
        code,
        evidence=[
            embedded("NYTPRIN excl. code"),
            instruction(
                "ny.source_documents.it203i_2025.section_0059",
                "If you are not required to have a NYTPRIN, enter\nin the NYTPRIN excl. code box one of the specified 2-digit\ncodes listed below that indicates why you are exempt from the\nregistration requirement."
            )
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_4.field_41",
    type="text",
    mode="user_entry"
)
def preparer_name_printed(context):
    name = fact(
        context,
        "preparer_printed_name",
        type="text",
        label="Preparer’s printed name"
    )
    return value(
        name,
        evidence=[
            embedded("Preparer’s printed name"),
            instruction(
                "ny.source_documents.it203i_2025.section_0059",
                "If you pay someone to prepare your return, the paid preparer\nmust also sign it and fill in the other blanks in the paid preparer’s\narea of your return."
            )
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_4.field_42",
    type="text",
    mode="user_entry"
)
def preparer_ptin_or_ssn_number(context):
    ptin_ssn = fact(
        context,
        "preparer_ptin_or_ssn",
        type="text",
        label="Preparer’s PTIN or SSN"
    )
    return value(
        ptin_ssn,
        evidence=[
            embedded("Preparer’s PTIN or SSN"),
            instruction(
                "ny.source_documents.it203i_2025.section_0059",
                "Also, you must enter your federal preparer tax\nidentification number (PTIN) if you have one; if not, you must\nenter your Social Security number."
            )
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_4.field_43",
    type="text",
    mode="user_entry"
)
def preparer_firm_name_entry(context):
    firm_name = fact(
        context,
        "preparer_firm_name",
        type="text",
        label="Firm’s name (or yours, if self-employed)"
    )
    return value(
        firm_name,
        evidence=[
            embedded("Firm’s name (or yours, if self-employed)"),
            instruction(
                "ny.source_documents.it203i_2025.section_0059",
                "If you pay someone to prepare your return, the paid preparer\nmust also sign it and fill in the other blanks in the paid preparer’s\narea of your return."
            )
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_4.field_44",
    type="text",
    mode="user_entry"
)
def preparer_street_address(context):
    address = fact(
        context,
        "preparer_address_street",
        type="text",
        label="Address"
    )
    return value(
        address,
        evidence=[
            embedded("Address"),
            instruction(
                "ny.source_documents.it203i_2025.section_0059",
                "If you pay someone to prepare your return, the paid preparer\nmust also sign it and fill in the other blanks in the paid preparer’s\narea of your return."
            )
        ]
    )

@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_4.field_45",
    type="text",
    mode="user_entry"
)
def preparer_city_state_zip(context):
    address = fact(
        context,
        "preparer_address_city_state_zip",
        type="text",
        label="Address (city, state, and ZIP code)"
    )
    return value(
        address,
        evidence=[
            embedded("Address"),
            instruction(
                "ny.source_documents.it203i_2025.section_0059",
                "If you pay someone to prepare your return, the paid preparer\nmust also sign it and fill in the other blanks in the paid preparer’s\narea of your return."
            )
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_4.field_46",
    type="text",
    mode="user_entry"
)
def preparer_email_address(context):
    email = fact(
        context,
        "preparer_email",
        type="text",
        label="Email:"
    )
    return value(
        email,
        evidence=[
            embedded("Email:"),
            instruction(
                "ny.source_documents.it203i_2025.section_0059",
                "If you pay someone to prepare your return, the paid preparer\nmust also sign it and fill in the other blanks in the paid preparer’s\narea of your return."
            )
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_4.field_47",
    type="text",
    mode="user_entry"
)
def preparer_ein_number(context):
    ein = fact(
        context,
        "preparer_employer_identification_number",
        type="text",
        label="Employer identification number"
    )
    return value(
        ein,
        evidence=[
            embedded("Employer identification number"),
            instruction(
                "ny.source_documents.it203i_2025.section_0059",
                "If you pay someone to prepare your return, the paid preparer\nmust also sign it and fill in the other blanks in the paid preparer’s\narea of your return."
            )
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_4.field_48",
    type="date",
    mode="user_entry"
)
def preparer_date_signed(context):
    date_val = fact(
        context,
        "preparer_signature_date",
        type="date",
        label="Date"
    )
    return value(
        date_val,
        evidence=[
            embedded("Date"),
            instruction(
                "ny.source_documents.it203i_2025.section_0059",
                "If you pay someone to prepare your return, the paid preparer\nmust also sign it and fill in the other blanks in the paid preparer’s\narea of your return."
            )
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_4.field_49",
    type="text",
    mode="user_entry"
)
def taxpayer_occupation_entry(context):
    occupation = fact(
        context,
        "taxpayer_occupation",
        type="text",
        label="Your occupation"
    )
    return value(
        occupation,
        evidence=[
            embedded("Your occupation"),
            instruction(
                "ny.source_documents.it203i_2025.section_0059",
                "In the spaces provided at the bottom of page 4, sign and date\nyour original return and enter your occupation."
            )
        ]
    )

@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_4.field_50",
    type="text",
    mode="user_entry"
)
def spouse_occupation_entry(context):
    occupation = fact(
        context,
        "spouse_occupation",
        type="text",
        label="Spouse’s signature and occupation (if joint return)"
    )
    return value(
        occupation,
        evidence=[
            embedded("Spouse’s signature and occupation (if joint return)"),
            instruction(
                "ny.source_documents.it203i_2025.section_0059",
                "If you are married and filing a joint return, enter your spouse’s\noccupation."
            )
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_4.field_51",
    type="date",
    mode="user_entry"
)
def taxpayer_signature_date_entry(context):
    date_signed = fact(
        context,
        "taxpayer_signature_date",
        type="date",
        label="Date"
    )
    return value(
        date_signed,
        evidence=[
            embedded("Date"),
            instruction(
                "ny.source_documents.it203i_2025.section_0059",
                "In the spaces provided at the bottom of page 4, sign and date\nyour original return and enter your occupation."
            )
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_4.field_52",
    type="text",
    mode="user_entry"
)
def taxpayer_daytime_phone_area_code(context):
    area_code = fact(
        context,
        "taxpayer_daytime_phone_number.area_code",
        type="text",
        label="Daytime phone number (area code)"
    )
    return value(
        area_code,
        evidence=[
            embedded("Daytime phone number"),
            instruction(
                "ny.source_documents.it203i_2025.section_0059",
                "This entry will enable the Tax Department to correct minor errors\nor omissions by calling you rather than writing or sending back\nyour return."
            )
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_4.field_53",
    type="text",
    mode="user_entry"
)
def taxpayer_daytime_phone_local_number(context):
    local_number = fact(
        context,
        "taxpayer_daytime_phone_number.local_number",
        type="text",
        label="Daytime phone number"
    )
    return value(
        local_number,
        evidence=[
            embedded("Daytime phone number"),
            instruction(
                "ny.source_documents.it203i_2025.section_0059",
                "This entry will enable the Tax Department to correct minor errors\nor omissions by calling you rather than writing or sending back\nyour return."
            )
        ]
    )


@field_rule(
    target="ny.source_documents.it203_2025_fill_in.page_4.field_54",
    type="text",
    mode="user_entry"
)
def taxpayer_email_entry(context):
    email = fact(
        context,
        "taxpayer_email",
        type="text",
        label="Email:"
    )
    return value(
        email,
        evidence=[embedded("Email:")]
    )
