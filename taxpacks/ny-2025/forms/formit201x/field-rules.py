@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_1",
    type="text",
    mode="user_entry",
)
def page_1_fiscal_year_beginning_date(context):
    val = fact(
        context,
        "fiscal_year_beginning_date",
        type="date",
        label="For the full year January 1, 2025, through December 31, 2025, or fiscal year beginning",
    )
    return value(
        val,
        evidence=[
            embedded("For the full year January 1, 2025, through December 31, 2025, or fiscal year beginning")
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_2",
    type="date",
    mode="user_entry",
)
def page_1_fiscal_year_ending_date(context):
    val = fact(
        context,
        "fiscal_year_ending_date",
        type="date",
        label="and ending",
    )
    return value(
        val,
        evidence=[
            embedded("and ending")
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_3",
    type="text",
    mode="user_entry",
)
def page_1_taxpayer_first_name(context):
    val = fact(
        context,
        "taxpayer_first_name",
        type="text",
        label="Your first name",
    )
    return value(
        val,
        evidence=[
            embedded("Your first name")
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_4",
    type="text",
    mode="user_entry",
)
def page_1_taxpayer_middle_initial(context):
    val = fact(
        context,
        "taxpayer_middle_initial",
        type="text",
        label="MI",
    )
    return value(
        val,
        evidence=[
            embedded("MI")
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_5",
    type="text",
    mode="user_entry",
)
def page_1_taxpayer_last_name(context):
    val = fact(
        context,
        "taxpayer_last_name",
        type="text",
        label="Your last name (for a joint return, enter spouse’s name on line below)",
    )
    return value(
        val,
        evidence=[
            embedded("Your last name (for a joint return, enter spouse’s name on line below)")
        ],
    )

@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_6",
    type="date",
    mode="user_entry",
)
def page_1_taxpayer_date_of_birth(context):
    val = fact(
        context,
        "taxpayer_date_of_birth",
        type="date",
        label="Your date of birth (mmddyyyy)",
    )
    return value(
        val,
        evidence=[
            embedded("Your date of birth (mmddyyyy)")
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_7",
    type="text",
    mode="user_entry",
)
def page_1_taxpayer_ssn(context):
    val = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your Social Security number",
    )
    return value(
        val,
        evidence=[
            embedded("Your Social Security number")
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_8",
    type="text",
    mode="user_entry",
)
def page_1_spouse_first_name(context):
    val = fact(
        context,
        "spouse_first_name",
        type="text",
        label="Spouse’s first name",
    )
    return value(
        val,
        evidence=[
            embedded("Spouse’s first name")
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_9",
    type="text",
    mode="user_entry",
)
def page_1_spouse_middle_initial(context):
    val = fact(
        context,
        "spouse_middle_initial",
        type="text",
        label="MI",
    )
    return value(
        val,
        evidence=[
            embedded("MI")
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_10",
    type="text",
    mode="user_entry",
)
def page_1_spouse_last_name(context):
    val = fact(
        context,
        "spouse_last_name",
        type="text",
        label="Spouse’s last name",
    )
    return value(
        val,
        evidence=[
            embedded("Spouse’s last name")
        ],
    )

@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_11",
    type="date",
    mode="user_entry",
)
def page_1_spouse_date_of_birth(context):
    val = fact(
        context,
        "spouse_date_of_birth",
        type="date",
        label="Spouse’s date of birth (mmddyyyy)",
    )
    return value(
        val,
        evidence=[
            embedded("Spouse’s date of birth (mmddyyyy)")
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_12",
    type="text",
    mode="user_entry",
)
def page_1_spouse_ssn(context):
    val = fact(
        context,
        "spouse_ssn",
        type="text",
        label="Spouse’s Social Security number",
    )
    return value(
        val,
        evidence=[
            embedded("Spouse’s Social Security number")
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_13",
    type="text",
    mode="user_entry",
)
def page_1_mailing_address_street(context):
    val = fact(
        context,
        "mailing_address_street",
        type="text",
        label="Mailing address (number and street or PO Box)",
    )
    return value(
        val,
        evidence=[
            embedded("Mailing address (number and street or PO Box)")
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_14",
    type="text",
    mode="user_entry",
)
def page_1_mailing_address_apartment_number(context):
    val = fact(
        context,
        "mailing_address_apartment_number",
        type="text",
        label="Apartment number",
    )
    return value(
        val,
        evidence=[
            embedded("Apartment number")
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_15",
    type="text",
    mode="user_entry",
)
def page_1_nys_county_of_residence(context):
    val = fact(
        context,
        "nys_county_of_residence",
        type="text",
        label="New York State county of residence",
    )
    return value(
        val,
        evidence=[
            embedded("New York State county of residence")
        ],
    )

@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_16",
    type="text",
    mode="user_entry",
)
def page_1_mailing_address_city(context):
    val = fact(
        context,
        "mailing_address_city",
        type="text",
        label="City, village, or post office",
    )
    return value(
        val,
        evidence=[
            embedded("City, village, or post office")
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_17",
    type="text",
    mode="user_entry",
)
def page_1_mailing_address_state(context):
    val = fact(
        context,
        "mailing_address_state",
        type="text",
        label="State",
    )
    return value(
        val,
        evidence=[
            embedded("State")
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_18",
    type="text",
    mode="user_entry",
)
def page_1_mailing_address_zip_code(context):
    val = fact(
        context,
        "mailing_address_zip_code",
        type="text",
        label="ZIP code",
    )
    return value(
        val,
        evidence=[
            embedded("ZIP code")
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_19",
    type="text",
    mode="user_entry",
)
def page_1_mailing_address_country(context):
    val = fact(
        context,
        "mailing_address_country",
        type="text",
        label="Country",
    )
    return value(
        val,
        evidence=[
            embedded("Country")
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_20",
    type="text",
    mode="user_entry",
)
def page_1_nys_school_district_name(context):
    val = fact(
        context,
        "nys_school_district_name",
        type="text",
        label="School district name",
    )
    return value(
        val,
        evidence=[
            embedded("School district name")
        ],
    )

@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_21",
    type="text",
    mode="user_entry",
)
def page_1_permanent_home_address_street(context):
    val = fact(
        context,
        "permanent_home_address_street",
        type="text",
        label="Taxpayer’s permanent home address (number and street or rural route)",
    )
    return value(
        val,
        evidence=[
            embedded("Taxpayer’s permanent home address (number and street or rural route)")
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_22",
    type="text",
    mode="user_entry",
)
def page_1_permanent_home_address_apartment_number(context):
    val = fact(
        context,
        "permanent_home_address_apartment_number",
        type="text",
        label="Apartment number",
    )
    return value(
        val,
        evidence=[
            embedded("Apartment number")
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_23",
    type="text",
    mode="user_entry",
)
def page_1_nys_school_district_code(context):
    val = fact(
        context,
        "nys_school_district_code",
        type="text",
        label="School district code number",
    )
    return value(
        val,
        evidence=[
            embedded("School district code number ................")
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_24",
    type="text",
    mode="user_entry",
)
def page_1_permanent_home_address_city(context):
    val = fact(
        context,
        "permanent_home_address_city",
        type="text",
        label="City, village, or post office",
    )
    return value(
        val,
        evidence=[
            embedded("City, village, or post office")
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_25",
    type="text",
    mode="user_entry",
)
def page_1_permanent_home_address_zip_code(context):
    val = fact(
        context,
        "permanent_home_address_zip_code",
        type="text",
        label="ZIP code",
    )
    return value(
        val,
        evidence=[
            embedded("ZIP code")
        ],
    )

@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_26",
    type="date",
    mode="user_entry",
)
def page_1_taxpayer_date_of_death(context):
    val = fact(
        context,
        "taxpayer_date_of_death",
        type="date",
        label="Taxpayer’s date of death (mmddyyyy)",
    )
    return value(
        val,
        evidence=[
            embedded("Taxpayer’s date of death (mmddyyyy)")
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_27",
    type="date",
    mode="user_entry",
)
def page_1_spouse_date_of_death(context):
    val = fact(
        context,
        "spouse_date_of_death",
        type="date",
        label="Spouse’s date of death (mmddyyyy)",
    )
    return value(
        val,
        evidence=[
            embedded("Spouse’s date of death (mmddyyyy)")
        ],
    )

@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_28",
    type="choice",
    mode="choice",
)
def page_1_filing_status_single(context):
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing joint return",
            "married_filing_separately": "Married filing separate return",
            "head_of_household": "Head of household (with qualifying person)",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
        },
    )
    if status == "single":
        return value("single", evidence=[embedded("Single")])
    return no_value(evidence=[embedded("Single")])


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_29",
    type="choice",
    mode="choice",
)
def page_1_filing_status_married_filing_jointly(context):
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing joint return",
            "married_filing_separately": "Married filing separate return",
            "head_of_household": "Head of household (with qualifying person)",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
        },
    )
    if status == "married_filing_jointly":
        return value(
            "married_filing_jointly",
            evidence=[embedded("Married filing joint return")],
        )
    return no_value(evidence=[embedded("Married filing joint return")])


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_30",
    type="choice",
    mode="choice",
)
def page_1_filing_status_married_filing_separately(context):
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing joint return",
            "married_filing_separately": "Married filing separate return",
            "head_of_household": "Head of household (with qualifying person)",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
        },
    )
    if status == "married_filing_separately":
        return value(
            "married_filing_separately",
            evidence=[embedded("Married filing separate return")],
        )
    return no_value(evidence=[embedded("Married filing separate return")])


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_31",
    type="choice",
    mode="choice",
)
def page_1_filing_status_head_of_household(context):
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing joint return",
            "married_filing_separately": "Married filing separate return",
            "head_of_household": "Head of household (with qualifying person)",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
        },
    )
    if status == "head_of_household":
        return value(
            "head_of_household",
            evidence=[embedded("Head of household (with qualifying person)")],
        )
    return no_value(evidence=[embedded("Head of household (with qualifying person)")])


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_32",
    type="choice",
    mode="choice",
)
def page_1_filing_status_qualifying_surviving_spouse(context):
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing joint return",
            "married_filing_separately": "Married filing separate return",
            "head_of_household": "Head of household (with qualifying person)",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
        },
    )
    if status == "qualifying_surviving_spouse":
        return value(
            "qualifying_surviving_spouse",
            evidence=[embedded("Qualifying surviving spouse")],
        )
    return no_value(evidence=[embedded("Qualifying surviving spouse")])

@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_33",
    type="choice",
    mode="choice",
)
def page_1_itemized_deductions_federal_return_yes(context):
    ans = choice(
        context,
        "itemized_deductions_federal_return",
        label="Did you itemize your deductions on your 2025 federal income tax return?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if ans == "yes":
        return value("yes", evidence=[embedded("your 2025 federal income tax return? Yes No")])
    return no_value(evidence=[embedded("your 2025 federal income tax return? Yes No")])


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_34",
    type="choice",
    mode="choice",
)
def page_1_itemized_deductions_federal_return_no(context):
    ans = choice(
        context,
        "itemized_deductions_federal_return",
        label="Did you itemize your deductions on your 2025 federal income tax return?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if ans == "no":
        return value("no", evidence=[embedded("your 2025 federal income tax return? Yes No")])
    return no_value(evidence=[embedded("your 2025 federal income tax return? Yes No")])


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_35",
    type="choice",
    mode="choice",
)
def page_1_taxpayer_claimed_as_dependent_yes(context):
    ans = choice(
        context,
        "taxpayer_can_be_claimed_as_dependent",
        label="Can you be claimed as a dependent on another taxpayer’s federal return?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if ans == "yes":
        return value("yes", evidence=[embedded("on another taxpayer’s federal return? Yes No")])
    return no_value(evidence=[embedded("on another taxpayer’s federal return? Yes No")])


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_36",
    type="choice",
    mode="choice",
)
def page_1_taxpayer_claimed_as_dependent_no(context):
    ans = choice(
        context,
        "taxpayer_can_be_claimed_as_dependent",
        label="Can you be claimed as a dependent on another taxpayer’s federal return?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if ans == "no":
        return value("no", evidence=[embedded("on another taxpayer’s federal return? Yes No")])
    return no_value(evidence=[embedded("on another taxpayer’s federal return? Yes No")])

@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_37",
    type="choice",
    mode="choice",
)
def page_1_filed_amended_federal_return_yes(context):
    ans = choice(
        context,
        "filed_amended_federal_return",
        label="Did you file an amended federal return?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if ans == "yes":
        return value("yes", evidence=[embedded("file an amended federal return? Yes No")])
    return no_value(evidence=[embedded("file an amended federal return? Yes No")])


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_38",
    type="choice",
    mode="choice",
)
def page_1_filed_amended_federal_return_no(context):
    ans = choice(
        context,
        "filed_amended_federal_return",
        label="Did you file an amended federal return?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if ans == "no":
        return value("no", evidence=[embedded("file an amended federal return? Yes No")])
    return no_value(evidence=[embedded("file an amended federal return? Yes No")])


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_39",
    type="choice",
    mode="choice",
)
def page_1_yonkers_maintained_living_quarters_yes(context):
    ans = choice(
        context,
        "yonkers_maintained_living_quarters",
        label="Did you or your spouse maintain living quarters in Yonkers for any part of 2025?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if ans == "yes":
        return value(
            "yes",
            evidence=[
                embedded("D2 (1) Did you or your spouse maintain living")
            ],
        )
    return no_value(
        evidence=[
            embedded("D2 (1) Did you or your spouse maintain living")
        ]
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_40",
    type="choice",
    mode="choice",
)
def page_1_yonkers_maintained_living_quarters_no(context):
    ans = choice(
        context,
        "yonkers_maintained_living_quarters",
        label="Did you or your spouse maintain living quarters in Yonkers for any part of 2025?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if ans == "no":
        return value(
            "no",
            evidence=[
                embedded("D2 (1) Did you or your spouse maintain living")
            ],
        )
    return no_value(
        evidence=[
            embedded("D2 (1) Did you or your spouse maintain living")
        ]
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_41",
    type="whole_number",
    mode="user_entry",
)
def page_1_taxpayer_months_lived_in_yonkers(context):
    val = fact(
        context,
        "taxpayer_months_lived_in_yonkers",
        type="whole_number",
        label="Number of months you lived in Yonkers in 2025",
    )
    return value(
        val,
        evidence=[
            embedded("(2) Number of months you lived in Yonkers in 2025 ...........")
        ],
    )

@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_42",
    type="whole_number",
    mode="user_entry",
)
def page_1_spouse_months_lived_in_yonkers(context):
    val = fact(
        context,
        "spouse_months_lived_in_yonkers",
        type="whole_number",
        label="(3) Number of months your spouse lived in Yonkers in 2025",
    )
    return value(
        val,
        evidence=[
            embedded("(3) Number of months your spouse lived in Yonkers in 2025")
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_43",
    type="choice",
    mode="choice",
)
def page_1_yonkers_worked_while_not_living_yes(context):
    ans = choice(
        context,
        "yonkers_worked_while_not_living",
        label="Did you or your spouse work in Yonkers while not living in Yonkers for any part of 2025?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if ans == "yes":
        return value(
            "yes",
            evidence=[
                embedded("(4) Did you or your spouse work in Yonkers while")
            ],
        )
    return no_value(
        evidence=[
            embedded("(4) Did you or your spouse work in Yonkers while")
        ]
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_44",
    type="choice",
    mode="choice",
)
def page_1_yonkers_worked_while_not_living_no(context):
    ans = choice(
        context,
        "yonkers_worked_while_not_living",
        label="Did you or your spouse work in Yonkers while not living in Yonkers for any part of 2025?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if ans == "no":
        return value(
            "no",
            evidence=[
                embedded("(4) Did you or your spouse work in Yonkers while")
            ],
        )
    return no_value(
        evidence=[
            embedded("(4) Did you or your spouse work in Yonkers while")
        ]
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_45",
    type="choice",
    mode="choice",
)
def page_1_nyc_maintained_living_quarters_yes(context):
    ans = choice(
        context,
        "nyc_maintained_living_quarters",
        label="Did you or your spouse maintain living quarters in NYC during 2025?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if ans == "yes":
        return value(
            "yes",
            evidence=[
                embedded("Queens, and Staten Island) during 2025? Yes No")
            ],
        )
    return no_value(
        evidence=[
            embedded("Queens, and Staten Island) during 2025? Yes No")
        ]
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_46",
    type="choice",
    mode="choice",
)
def page_1_nyc_maintained_living_quarters_no(context):
    ans = choice(
        context,
        "nyc_maintained_living_quarters",
        label="Did you or your spouse maintain living quarters in NYC during 2025?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if ans == "no":
        return value(
            "no",
            evidence=[
                embedded("Queens, and Staten Island) during 2025? Yes No")
            ],
        )
    return no_value(
        evidence=[
            embedded("Queens, and Staten Island) during 2025? Yes No")
        ]
    )

@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_47",
    type="whole_number",
    mode="user_entry",
)
def page_1_days_spent_in_nyc(context):
    val = fact(
        context,
        "days_spent_in_nyc",
        type="whole_number",
        label="Enter the number of days spent in NYC in 2025",
    )
    return value(
        val,
        evidence=[
            embedded("(any part of a day spent in NYC is considered a day).........")
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_48",
    type="whole_number",
    mode="user_entry",
)
def page_1_taxpayer_months_lived_in_nyc(context):
    val = fact(
        context,
        "taxpayer_months_lived_in_nyc",
        type="whole_number",
        label="(1) Number of months you lived in NYC in 2025",
    )
    return value(
        val,
        evidence=[
            embedded("(1) Number of months you lived in NYC in 2025 .................")
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_49",
    type="whole_number",
    mode="user_entry",
)
def page_1_spouse_months_lived_in_nyc(context):
    val = fact(
        context,
        "spouse_months_lived_in_nyc",
        type="whole_number",
        label="(2) Number of months your spouse lived in NYC in 2025",
    )
    return value(
        val,
        evidence=[
            embedded("(2) Number of months your spouse lived in NYC in 2025 .....")
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_50",
    type="text",
    mode="user_entry",
)
def page_1_special_condition_code_1(context):
    val = fact(
        context,
        "special_condition_code.code_1",
        type="text",
        label="Enter your 2‑character special condition codes if applicable (first code)",
    )
    return value(
        val,
        evidence=[
            embedded("codes if applicable (see instructions) .....................")
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_51",
    type="text",
    mode="user_entry",
)
def page_1_special_condition_code_2(context):
    val = fact(
        context,
        "special_condition_code.code_2",
        type="text",
        label="Enter your 2‑character special condition codes if applicable (second code)",
    )
    return value(
        val,
        evidence=[
            embedded("codes if applicable (see instructions) .....................")
        ],
    )

@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_52",
    type="text",
    mode="user_entry",
)
def page_1_dependent_1_first_name(context):
    val = fact(
        context,
        "dependent_first_name.dependent_1",
        type="text",
        label="First name",
    )
    return value(
        val,
        evidence=[
            embedded("H Dependent information"),
            embedded("First name"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_53",
    type="text",
    mode="user_entry",
)
def page_1_dependent_1_middle_initial(context):
    val = fact(
        context,
        "dependent_middle_initial.dependent_1",
        type="text",
        label="MI",
    )
    return value(
        val,
        evidence=[
            embedded("H Dependent information"),
            embedded("MI"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_54",
    type="text",
    mode="user_entry",
)
def page_1_dependent_1_last_name(context):
    val = fact(
        context,
        "dependent_last_name.dependent_1",
        type="text",
        label="Last name",
    )
    return value(
        val,
        evidence=[
            embedded("H Dependent information"),
            embedded("Last name"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_55",
    type="text",
    mode="user_entry",
)
def page_1_dependent_1_relationship(context):
    val = fact(
        context,
        "dependent_relationship.dependent_1",
        type="text",
        label="Relationship",
    )
    return value(
        val,
        evidence=[
            embedded("H Dependent information"),
            embedded("Relationship"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_56",
    type="text",
    mode="user_entry",
)
def page_1_dependent_1_ssn(context):
    val = fact(
        context,
        "dependent_ssn.dependent_1",
        type="text",
        label="Social Security number",
    )
    return value(
        val,
        evidence=[
            embedded("H Dependent information"),
            embedded("Social Security number"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_57",
    type="date",
    mode="user_entry",
)
def page_1_dependent_1_date_of_birth(context):
    val = fact(
        context,
        "dependent_date_of_birth.dependent_1",
        type="date",
        label="Date of birth (mmddyyyy)",
    )
    return value(
        val,
        evidence=[
            embedded("H Dependent information"),
            embedded("Date of birth (mmddyyyy)"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_58",
    type="text",
    mode="user_entry",
)
def page_1_dependent_2_first_name(context):
    val = fact(
        context,
        "dependent_first_name.dependent_2",
        type="text",
        label="First name",
    )
    return value(
        val,
        evidence=[
            embedded("H Dependent information"),
            embedded("First name"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_59",
    type="text",
    mode="user_entry",
)
def page_1_dependent_2_middle_initial(context):
    val = fact(
        context,
        "dependent_middle_initial.dependent_2",
        type="text",
        label="MI",
    )
    return value(
        val,
        evidence=[
            embedded("H Dependent information"),
            embedded("MI"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_60",
    type="text",
    mode="user_entry",
)
def page_1_dependent_2_last_name(context):
    val = fact(
        context,
        "dependent_last_name.dependent_2",
        type="text",
        label="Last name",
    )
    return value(
        val,
        evidence=[
            embedded("H Dependent information"),
            embedded("Last name"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_61",
    type="text",
    mode="user_entry",
)
def page_1_dependent_2_relationship(context):
    val = fact(
        context,
        "dependent_relationship.dependent_2",
        type="text",
        label="Relationship",
    )
    return value(
        val,
        evidence=[
            embedded("H Dependent information"),
            embedded("Relationship"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_62",
    type="text",
    mode="user_entry",
)
def page_1_dependent_2_ssn(context):
    val = fact(
        context,
        "dependent_ssn.dependent_2",
        type="text",
        label="Social Security number",
    )
    return value(
        val,
        evidence=[
            embedded("H Dependent information"),
            embedded("Social Security number"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_63",
    type="date",
    mode="user_entry",
)
def page_1_dependent_2_date_of_birth(context):
    val = fact(
        context,
        "dependent_date_of_birth.dependent_2",
        type="date",
        label="Date of birth (mmddyyyy)",
    )
    return value(
        val,
        evidence=[
            embedded("H Dependent information"),
            embedded("Date of birth (mmddyyyy)"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_64",
    type="text",
    mode="user_entry",
)
def page_1_dependent_3_first_name(context):
    val = fact(
        context,
        "dependent_first_name.dependent_3",
        type="text",
        label="First name",
    )
    return value(
        val,
        evidence=[
            embedded("H Dependent information"),
            embedded("First name"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_65",
    type="text",
    mode="user_entry",
)
def page_1_dependent_3_middle_initial(context):
    val = fact(
        context,
        "dependent_middle_initial.dependent_3",
        type="text",
        label="MI",
    )
    return value(
        val,
        evidence=[
            embedded("H Dependent information"),
            embedded("MI"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_66",
    type="text",
    mode="user_entry",
)
def page_1_dependent_3_last_name(context):
    val = fact(
        context,
        "dependent_last_name.dependent_3",
        type="text",
        label="Last name",
    )
    return value(
        val,
        evidence=[
            embedded("H Dependent information"),
            embedded("Last name"),
        ],
    )

@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_67",
    type="text",
    mode="user_entry",
)
def page_1_dependent_3_relationship(context):
    val = fact(
        context,
        "dependent_relationship.dependent_3",
        type="text",
        label="Relationship",
    )
    return value(
        val,
        evidence=[
            embedded("H Dependent information"),
            embedded("Relationship"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_68",
    type="text",
    mode="user_entry",
)
def page_1_dependent_3_ssn(context):
    val = fact(
        context,
        "dependent_ssn.dependent_3",
        type="text",
        label="Social Security number",
    )
    return value(
        val,
        evidence=[
            embedded("H Dependent information"),
            embedded("Social Security number"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_69",
    type="date",
    mode="user_entry",
)
def page_1_dependent_3_date_of_birth(context):
    val = fact(
        context,
        "dependent_date_of_birth.dependent_3",
        type="date",
        label="Date of birth (mmddyyyy)",
    )
    return value(
        val,
        evidence=[
            embedded("H Dependent information"),
            embedded("Date of birth (mmddyyyy)"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_70",
    type="text",
    mode="user_entry",
)
def page_1_dependent_4_first_name(context):
    val = fact(
        context,
        "dependent_first_name.dependent_4",
        type="text",
        label="First name",
    )
    return value(
        val,
        evidence=[
            embedded("H Dependent information"),
            embedded("First name"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_71",
    type="text",
    mode="user_entry",
)
def page_1_dependent_4_middle_initial(context):
    val = fact(
        context,
        "dependent_middle_initial.dependent_4",
        type="text",
        label="MI",
    )
    return value(
        val,
        evidence=[
            embedded("H Dependent information"),
            embedded("MI"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_72",
    type="text",
    mode="user_entry",
)
def page_1_dependent_4_last_name(context):
    val = fact(
        context,
        "dependent_last_name.dependent_4",
        type="text",
        label="Last name",
    )
    return value(
        val,
        evidence=[
            embedded("H Dependent information"),
            embedded("Last name"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_73",
    type="text",
    mode="user_entry",
)
def page_1_dependent_4_relationship(context):
    val = fact(
        context,
        "dependent_relationship.dependent_4",
        type="text",
        label="Relationship",
    )
    return value(
        val,
        evidence=[
            embedded("H Dependent information"),
            embedded("Relationship"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_74",
    type="text",
    mode="user_entry",
)
def page_1_dependent_4_ssn(context):
    val = fact(
        context,
        "dependent_ssn.dependent_4",
        type="text",
        label="Social Security number",
    )
    return value(
        val,
        evidence=[
            embedded("H Dependent information"),
            embedded("Social Security number"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_75",
    type="date",
    mode="user_entry",
)
def page_1_dependent_4_date_of_birth(context):
    val = fact(
        context,
        "dependent_date_of_birth.dependent_4",
        type="date",
        label="Date of birth (mmddyyyy)",
    )
    return value(
        val,
        evidence=[
            embedded("H Dependent information"),
            embedded("Date of birth (mmddyyyy)"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_76",
    type="text",
    mode="user_entry",
)
def page_1_dependent_5_first_name(context):
    val = fact(
        context,
        "dependent_first_name.dependent_5",
        type="text",
        label="First name",
    )
    return value(
        val,
        evidence=[
            embedded("H Dependent information"),
            embedded("First name"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_77",
    type="text",
    mode="user_entry",
)
def page_1_dependent_5_middle_initial(context):
    val = fact(
        context,
        "dependent_middle_initial.dependent_5",
        type="text",
        label="MI",
    )
    return value(
        val,
        evidence=[
            embedded("H Dependent information"),
            embedded("MI"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_78",
    type="text",
    mode="user_entry",
)
def page_1_dependent_5_last_name(context):
    val = fact(
        context,
        "dependent_last_name.dependent_5",
        type="text",
        label="Last name",
    )
    return value(
        val,
        evidence=[
            embedded("H Dependent information"),
            embedded("Last name"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_79",
    type="text",
    mode="user_entry",
)
def page_1_dependent_5_relationship(context):
    val = fact(
        context,
        "dependent_relationship.dependent_5",
        type="text",
        label="Relationship",
    )
    return value(
        val,
        evidence=[
            embedded("H Dependent information"),
            embedded("Relationship"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_80",
    type="text",
    mode="user_entry",
)
def page_1_dependent_5_ssn(context):
    val = fact(
        context,
        "dependent_ssn.dependent_5",
        type="text",
        label="Social Security number",
    )
    return value(
        val,
        evidence=[
            embedded("H Dependent information"),
            embedded("Social Security number"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_81",
    type="date",
    mode="user_entry",
)
def page_1_dependent_5_date_of_birth(context):
    val = fact(
        context,
        "dependent_date_of_birth.dependent_5",
        type="date",
        label="Date of birth (mmddyyyy)",
    )
    return value(
        val,
        evidence=[
            embedded("H Dependent information"),
            embedded("Date of birth (mmddyyyy)"),
        ],
    )

@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_82",
    type="text",
    mode="user_entry",
)
def page_1_dependent_6_first_name(context):
    val = fact(
        context,
        "dependent_first_name.dependent_6",
        type="text",
        label="First name",
    )
    return value(
        val,
        evidence=[
            embedded("H Dependent information"),
            embedded("First name"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_83",
    type="text",
    mode="user_entry",
)
def page_1_dependent_6_middle_initial(context):
    val = fact(
        context,
        "dependent_middle_initial.dependent_6",
        type="text",
        label="MI",
    )
    return value(
        val,
        evidence=[
            embedded("H Dependent information"),
            embedded("MI"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_84",
    type="text",
    mode="user_entry",
)
def page_1_dependent_6_last_name(context):
    val = fact(
        context,
        "dependent_last_name.dependent_6",
        type="text",
        label="Last name",
    )
    return value(
        val,
        evidence=[
            embedded("H Dependent information"),
            embedded("Last name"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_85",
    type="text",
    mode="user_entry",
)
def page_1_dependent_6_relationship(context):
    val = fact(
        context,
        "dependent_relationship.dependent_6",
        type="text",
        label="Relationship",
    )
    return value(
        val,
        evidence=[
            embedded("H Dependent information"),
            embedded("Relationship"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_86",
    type="text",
    mode="user_entry",
)
def page_1_dependent_6_ssn(context):
    val = fact(
        context,
        "dependent_ssn.dependent_6",
        type="text",
        label="Social Security number",
    )
    return value(
        val,
        evidence=[
            embedded("H Dependent information"),
            embedded("Social Security number"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_87",
    type="date",
    mode="user_entry",
)
def page_1_dependent_6_date_of_birth(context):
    val = fact(
        context,
        "dependent_date_of_birth.dependent_6",
        type="date",
        label="Date of birth (mmddyyyy)",
    )
    return value(
        val,
        evidence=[
            embedded("H Dependent information"),
            embedded("Date of birth (mmddyyyy)"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_88",
    type="text",
    mode="user_entry",
)
def page_1_dependent_7_first_name(context):
    val = fact(
        context,
        "dependent_first_name.dependent_7",
        type="text",
        label="First name",
    )
    return value(
        val,
        evidence=[
            embedded("H Dependent information"),
            embedded("First name"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_89",
    type="text",
    mode="user_entry",
)
def page_1_dependent_7_middle_initial(context):
    val = fact(
        context,
        "dependent_middle_initial.dependent_7",
        type="text",
        label="MI",
    )
    return value(
        val,
        evidence=[
            embedded("H Dependent information"),
            embedded("MI"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_90",
    type="text",
    mode="user_entry",
)
def page_1_dependent_7_last_name(context):
    val = fact(
        context,
        "dependent_last_name.dependent_7",
        type="text",
        label="Last name",
    )
    return value(
        val,
        evidence=[
            embedded("H Dependent information"),
            embedded("Last name"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_91",
    type="text",
    mode="user_entry",
)
def page_1_dependent_7_relationship(context):
    val = fact(
        context,
        "dependent_relationship.dependent_7",
        type="text",
        label="Relationship",
    )
    return value(
        val,
        evidence=[
            embedded("H Dependent information"),
            embedded("Relationship"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_92",
    type="text",
    mode="user_entry",
)
def page_1_dependent_7_ssn(context):
    val = fact(
        context,
        "dependent_ssn.dependent_7",
        type="text",
        label="Social Security number",
    )
    return value(
        val,
        evidence=[
            embedded("H Dependent information"),
            embedded("Social Security number"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_93",
    type="date",
    mode="user_entry",
)
def page_1_dependent_7_date_of_birth(context):
    val = fact(
        context,
        "dependent_date_of_birth.dependent_7",
        type="date",
        label="Date of birth (mmddyyyy)",
    )
    return value(
        val,
        evidence=[
            embedded("H Dependent information"),
            embedded("Date of birth (mmddyyyy)"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_1.field_94",
    type="boolean",
    mode="user_entry",
)
def page_1_more_than_7_dependents(context):
    val = fact(
        context,
        "more_than_7_dependents",
        type="boolean",
        label="If more than 7 dependents, mark an X in the box.",
    )
    return value(
        val,
        evidence=[
            embedded("If more than 7 dependents, mark an X in the box.")
        ],
    )

@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_2.field_1",
    type="text",
    mode="copied",
)
def page_2_taxpayer_ssn(context):
    val = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your Social Security number",
    )
    return value(
        val,
        evidence=[
            embedded("Your Social Security number")
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_2.field_2",
    type="money",
    mode="user_entry",
)
def page_2_wages_salaries_tips(context):
    val = fact(
        context,
        "wages_salaries_tips",
        type="money",
        label="Wages, salaries, tips, etc.",
    )
    return value(
        val,
        evidence=[
            embedded("1 Wages, salaries, tips, etc.")
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_2.field_3",
    type="money",
    mode="user_entry",
)
def page_2_taxable_interest_income(context):
    val = fact(
        context,
        "taxable_interest",
        type="money",
        label="Taxable interest income",
    )
    return value(
        val,
        evidence=[
            embedded("2 Taxable interest income")
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_2.field_4",
    type="money",
    mode="user_entry",
)
def page_2_ordinary_dividends(context):
    val = fact(
        context,
        "ordinary_dividends",
        type="money",
        label="Ordinary dividends",
    )
    return value(
        val,
        evidence=[
            embedded("3 Ordinary dividends")
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_2.field_5",
    type="money",
    mode="user_entry",
)
def page_2_taxable_refunds_credits_offsets_state_local_income_taxes(context):
    val = fact(
        context,
        "taxable_refunds_credits_offsets_state_local_income_taxes",
        type="money",
        label="Taxable refunds, credits, or offsets of state and local income taxes (also enter on line 25)",
    )
    return value(
        val,
        evidence=[
            embedded("4 Taxable refunds, credits, or offsets of state and local income taxes (also enter on line 25)")
        ],
    )

@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_2.field_6",
    type="money",
    mode="user_entry",
)
def page_2_alimony_received(context):
    val = fact(
        context,
        "alimony_received",
        type="money",
        label="Alimony received",
    )
    return value(
        val,
        evidence=[
            embedded("5 Alimony received")
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_2.field_7",
    type="money",
    mode="user_entry",
)
def page_2_business_income_or_loss(context):
    val = fact(
        context,
        "business_income_or_loss",
        type="money",
        label="Business income or loss (submit a copy of federal Schedule C, Form 1040)",
    )
    return value(
        val,
        evidence=[
            embedded("6 Business income or loss (submit a copy of federal Schedule C, Form 1040)")
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_2.field_8",
    type="money",
    mode="user_entry",
)
def page_2_capital_gain_or_loss(context):
    val = fact(
        context,
        "capital_gain_or_loss",
        type="money",
        label="Capital gain or loss (if required, submit a copy of federal Schedule D, Form 1040)",
    )
    return value(
        val,
        evidence=[
            embedded("7 Capital gain or loss (if required, submit a copy of federal Schedule D, Form 1040)")
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_2.field_9",
    type="money",
    mode="user_entry",
)
def page_2_other_gains_or_losses(context):
    val = fact(
        context,
        "other_gains_or_losses",
        type="money",
        label="Other gains or losses (submit a copy of federal Form 4797)",
    )
    return value(
        val,
        evidence=[
            embedded("8 Other gains or losses (submit a copy of federal Form 4797)")
        ],
    )

@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_2.field_10",
    type="boolean",
    mode="user_entry",
)
def page_2_ira_distributions_received_as_beneficiary(context):
    val = fact(
        context,
        "ira_distributions_received_as_beneficiary",
        type="boolean",
        label="Taxable amount of IRA distributions. If received as a beneficiary, mark an X in the box",
    )
    return value(
        val,
        evidence=[
            embedded("9 Taxable amount of IRA distributions. If received as a beneficiary, mark an X in the box 9 .00")
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_2.field_11",
    type="money",
    mode="user_entry",
)
def page_2_taxable_ira_distributions(context):
    val = fact(
        context,
        "taxable_ira_distributions",
        type="money",
        label="Taxable amount of IRA distributions",
    )
    return value(
        val,
        evidence=[
            embedded("9 Taxable amount of IRA distributions. If received as a beneficiary, mark an X in the box 9 .00")
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_2.field_12",
    type="boolean",
    mode="user_entry",
)
def page_2_pensions_annuities_received_as_beneficiary(context):
    val = fact(
        context,
        "pensions_annuities_received_as_beneficiary",
        type="boolean",
        label="Taxable amount of pensions and annuities. If received as a beneficiary, mark an X in the box.",
    )
    return value(
        val,
        evidence=[
            embedded("10 Taxable amount of pensions and annuities. If received as a beneficiary, mark an X in the box. 10 .00")
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_2.field_13",
    type="money",
    mode="user_entry",
)
def page_2_taxable_pensions_and_annuities(context):
    val = fact(
        context,
        "taxable_pensions_and_annuities",
        type="money",
        label="Taxable amount of pensions and annuities",
    )
    return value(
        val,
        evidence=[
            embedded("10 Taxable amount of pensions and annuities. If received as a beneficiary, mark an X in the box. 10 .00")
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_2.field_14",
    type="money",
    mode="user_entry",
)
def page_2_rental_real_estate_royalties_partnerships_s_corps_trusts(context):
    val = fact(
        context,
        "rental_real_estate_royalties_partnerships_s_corps_trusts",
        type="money",
        label="Rental real estate, royalties, partnerships, S corporations, trusts, etc. (submit copy of federal Schedule E, Form 1040)",
    )
    return value(
        val,
        evidence=[
            embedded("11 Rental real estate, royalties, partnerships, S corporations, trusts, etc. (submit copy of federal Schedule E, Form 1040) 11 .00")
        ],
    )

@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_2.field_15",
    type="money",
    mode="user_entry",
)
def page_2_rental_real_estate_included_in_line_11(context):
    val = fact(
        context,
        "rental_real_estate_included_in_line_11",
        type="money",
        label="Rental real estate included in line 11",
    )
    return value(
        val,
        evidence=[
            embedded("12 Rental real estate included in line 11 12 .00")
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_2.field_16",
    type="money",
    mode="user_entry",
)
def page_2_farm_income_or_loss(context):
    val = fact(
        context,
        "farm_income_or_loss",
        type="money",
        label="Farm income or loss (submit a copy of federal Schedule F, Form 1040)",
    )
    return value(
        val,
        evidence=[
            embedded("13 Farm income or loss (submit a copy of federal Schedule F, Form 1040) 13 .00")
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_2.field_17",
    type="money",
    mode="user_entry",
)
def page_2_unemployment_compensation(context):
    val = fact(
        context,
        "unemployment_compensation",
        type="money",
        label="Unemployment compensation",
    )
    return value(
        val,
        evidence=[
            embedded("14 Unemployment compensation 14 .00")
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_2.field_18",
    type="money",
    mode="user_entry",
)
def page_2_taxable_social_security_benefits(context):
    val = fact(
        context,
        "taxable_social_security_benefits",
        type="money",
        label="Taxable amount of Social Security benefits (also enter on line 27)",
    )
    return value(
        val,
        evidence=[
            embedded("15 Taxable amount of Social Security benefits (also enter on line 27) 15 .00")
        ],
    )

@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_2.field_19",
    type="text",
    mode="user_entry",
)
def page_2_other_income_description(context):
    val = fact(
        context,
        "other_income_description",
        type="text",
        label="16 Other income Identify:",
    )
    return value(
        val,
        evidence=[
            embedded("16 Other income Identify:")
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_2.field_20",
    type="money",
    mode="user_entry",
)
def page_2_other_income(context):
    val = fact(
        context,
        "other_income",
        type="money",
        label="16 Other income",
    )
    return value(
        val,
        evidence=[
            embedded("16 Other income Identify:")
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_2.field_21",
    type="money",
    mode="calculated",
    provides="amended_total_federal_income",
)
def page_2_amended_total_federal_income(context):
    line_1 = field(context, "ny.source_documents.it201x_2025_fill_in.page_2.field_2", type="money", blank="zero")
    line_2 = field(context, "ny.source_documents.it201x_2025_fill_in.page_2.field_3", type="money", blank="zero")
    line_3 = field(context, "ny.source_documents.it201x_2025_fill_in.page_2.field_4", type="money", blank="zero")
    line_4 = field(context, "ny.source_documents.it201x_2025_fill_in.page_2.field_5", type="money", blank="zero")
    line_5 = field(context, "ny.source_documents.it201x_2025_fill_in.page_2.field_6", type="money", blank="zero")
    line_6 = field(context, "ny.source_documents.it201x_2025_fill_in.page_2.field_7", type="money", blank="zero")
    line_7 = field(context, "ny.source_documents.it201x_2025_fill_in.page_2.field_8", type="money", blank="zero")
    line_8 = field(context, "ny.source_documents.it201x_2025_fill_in.page_2.field_9", type="money", blank="zero")
    line_9 = field(context, "ny.source_documents.it201x_2025_fill_in.page_2.field_11", type="money", blank="zero")
    line_10 = field(context, "ny.source_documents.it201x_2025_fill_in.page_2.field_13", type="money", blank="zero")
    line_11 = field(context, "ny.source_documents.it201x_2025_fill_in.page_2.field_14", type="money", blank="zero")
    line_13 = field(context, "ny.source_documents.it201x_2025_fill_in.page_2.field_16", type="money", blank="zero")
    line_14 = field(context, "ny.source_documents.it201x_2025_fill_in.page_2.field_17", type="money", blank="zero")
    line_15 = field(context, "ny.source_documents.it201x_2025_fill_in.page_2.field_18", type="money", blank="zero")
    line_16 = field(context, "ny.source_documents.it201x_2025_fill_in.page_2.field_20", type="money", blank="zero")

    total = (
        line_1
        + line_2
        + line_3
        + line_4
        + line_5
        + line_6
        + line_7
        + line_8
        + line_9
        + line_10
        + line_11
        + line_13
        + line_14
        + line_15
        + line_16
    )
    return value(
        total,
        evidence=[
            embedded("17 Add lines 1 through 11 and 13 through 16")
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_2.field_22",
    type="text",
    mode="user_entry",
)
def page_2_federal_adjustments_to_income_description(context):
    val = fact(
        context,
        "federal_adjustments_to_income_description",
        type="text",
        label="18 Total federal adjustments to income Identify:",
    )
    return value(
        val,
        evidence=[
            embedded("18 Total federal adjustments to income Identify:")
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_2.field_23",
    type="money",
    mode="user_entry",
)
def page_2_total_federal_adjustments_to_income(context):
    val = fact(
        context,
        "federal_adjustments_to_income",
        type="money",
        label="18 Total federal adjustments to income",
    )
    return value(
        val,
        evidence=[
            embedded("18 Total federal adjustments to income Identify:")
        ],
    )

@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_2.field_24",
    type="money",
    mode="calculated",
    provides="amended_federal_adjusted_gross_income",
)
def page_2_amended_federal_adjusted_gross_income(context):
    line_17 = field(
        context,
        "ny.source_documents.it201x_2025_fill_in.page_2.field_21",
        type="money",
        blank="zero",
    )
    line_18 = field(
        context,
        "ny.source_documents.it201x_2025_fill_in.page_2.field_23",
        type="money",
        blank="zero",
    )
    result = line_17 - line_18
    return value(
        result,
        evidence=[
            embedded("19 Federal adjusted gross income (subtract line 18 from line 17)")
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_2.field_25",
    type="money",
    mode="user_entry",
)
def page_2_interest_income_state_and_local_bonds(context):
    val = fact(
        context,
        "interest_income_state_and_local_bonds",
        type="money",
        label="20 Interest income on state and local bonds and obligations (but not those of NYS or its local governments).",
    )
    return value(
        val,
        evidence=[
            embedded("20 Interest income on state and local bonds and obligations (but not those of NYS or its local governments).")
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_2.field_26",
    type="money",
    mode="user_entry",
)
def page_2_public_employee_414h_retirement_contributions(context):
    val = fact(
        context,
        "public_employee_414h_retirement_contributions",
        type="money",
        label="21 Public employee 414(h) retirement contributions from your wage and tax statements",
    )
    return value(
        val,
        evidence=[
            embedded("21 Public employee 414(h) retirement contributions from your wage and tax statements")
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_2.field_27",
    type="money",
    mode="user_entry",
)
def page_2_nys_529_college_savings_program_distributions(context):
    val = fact(
        context,
        "nys_529_college_savings_program_distributions",
        type="money",
        label="22 New York’s 529 college savings program distributions",
    )
    return value(
        val,
        evidence=[
            embedded("22 New York’s 529 college savings program distributions................................................................")
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_2.field_28",
    type="money",
    mode="copied",
)
def page_2_total_additions(context):
    val = semantic_value(
        context,
        "total_additions",
        type="money",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("23 Other (Form IT-225, line 9)")
            ]
        )
    return value(
        val,
        evidence=[
            embedded("23 Other (Form IT-225, line 9)")
        ],
    )

@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_2.field_29",
    type="money",
    mode="calculated",
    provides="total_federal_agi_and_additions",
)
def page_2_total_federal_agi_and_additions(context):
    line_19 = field(
        context,
        "ny.source_documents.it201x_2025_fill_in.page_2.field_24",
        type="money",
        blank="zero",
    )
    line_20 = field(
        context,
        "ny.source_documents.it201x_2025_fill_in.page_2.field_25",
        type="money",
        blank="zero",
    )
    line_21 = field(
        context,
        "ny.source_documents.it201x_2025_fill_in.page_2.field_26",
        type="money",
        blank="zero",
    )
    line_22 = field(
        context,
        "ny.source_documents.it201x_2025_fill_in.page_2.field_27",
        type="money",
        blank="zero",
    )
    line_23 = field(
        context,
        "ny.source_documents.it201x_2025_fill_in.page_2.field_28",
        type="money",
        blank="zero",
    )
    total = line_19 + line_20 + line_21 + line_22 + line_23
    return value(
        total,
        evidence=[
            embedded("24 Add lines 19 through 23")
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_2.field_30",
    type="money",
    mode="copied",
)
def page_2_taxable_refunds_credits_offsets_subtraction(context):
    val = fact(
        context,
        "taxable_refunds_credits_offsets_subtraction",
        type="money",
        label="Taxable refunds, credits, or offsets of state and local income taxes (from line 4)",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("25 Taxable refunds, credits, or offsets of state and local income taxes (from line 4). 25")
            ]
        )
    return value(
        val,
        evidence=[
            embedded("25 Taxable refunds, credits, or offsets of state and local income taxes (from line 4). 25")
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_2.field_31",
    type="money",
    mode="user_entry",
)
def page_2_pensions_nys_local_and_federal_governments(context):
    val = fact(
        context,
        "pensions_nys_local_and_federal_governments",
        type="money",
        label="26 Pensions of NYS and local governments and the federal government",
    )
    return value(
        val,
        evidence=[
            embedded("26 Pensions of NYS and local governments and the federal government 26")
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_2.field_32",
    type="money",
    mode="copied",
)
def page_2_taxable_social_security_benefits_subtraction(context):
    val = fact(
        context,
        "taxable_social_security_benefits_subtraction",
        type="money",
        label="Taxable amount of Social Security benefits (from line 15)",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("27 Taxable amount of Social Security benefits (from line 15)")
            ]
        )
    return value(
        val,
        evidence=[
            embedded("27 Taxable amount of Social Security benefits (from line 15)")
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_2.field_33",
    type="money",
    mode="user_entry",
)
def page_2_interest_income_us_government_bonds(context):
    val = fact(
        context,
        "interest_income_us_government_bonds",
        type="money",
        label="28 Interest income on U.S. government bonds",
    )
    return value(
        val,
        evidence=[
            embedded("28 Interest income on U.S. government bonds")
        ],
    )

@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_2.field_34",
    type="money",
    mode="user_entry",
)
def page_2_pension_and_annuity_income_exclusion(context):
    val = fact(
        context,
        "pension_and_annuity_income_exclusion",
        type="money",
        label="29 Pension and annuity income exclusion",
    )
    return value(
        val,
        evidence=[
            embedded("29 Pension and annuity income exclusion")
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_2.field_35",
    type="money",
    mode="user_entry",
)
def page_2_nys_529_college_savings_program_deduction_earnings(context):
    val = fact(
        context,
        "nys_529_college_savings_program_deduction_earnings",
        type="money",
        label="30 New York’s 529 college savings program deduction/earnings.",
    )
    return value(
        val,
        evidence=[
            embedded("30 New York’s 529 college savings program deduction/earnings. 30")
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_2.field_36",
    type="money",
    mode="copied",
)
def page_2_other_subtractions(context):
    val = semantic_value(
        context,
        "other_subtractions",
        type="money",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("31 Other (Form IT-225, line 18)")
            ]
        )
    return value(
        val,
        evidence=[
            embedded("31 Other (Form IT-225, line 18)")
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_2.field_37",
    type="money",
    mode="calculated",
    provides="total_new_york_subtractions",
)
def page_2_total_new_york_subtractions(context):
    line_25 = field(
        context,
        "ny.source_documents.it201x_2025_fill_in.page_2.field_30",
        type="money",
        blank="zero",
    )
    line_26 = field(
        context,
        "ny.source_documents.it201x_2025_fill_in.page_2.field_31",
        type="money",
        blank="zero",
    )
    line_27 = field(
        context,
        "ny.source_documents.it201x_2025_fill_in.page_2.field_32",
        type="money",
        blank="zero",
    )
    line_28 = field(
        context,
        "ny.source_documents.it201x_2025_fill_in.page_2.field_33",
        type="money",
        blank="zero",
    )
    line_29 = field(
        context,
        "ny.source_documents.it201x_2025_fill_in.page_2.field_34",
        type="money",
        blank="zero",
    )
    line_30 = field(
        context,
        "ny.source_documents.it201x_2025_fill_in.page_2.field_35",
        type="money",
        blank="zero",
    )
    line_31 = field(
        context,
        "ny.source_documents.it201x_2025_fill_in.page_2.field_36",
        type="money",
        blank="zero",
    )
    total = (
        line_25
        + line_26
        + line_27
        + line_28
        + line_29
        + line_30
        + line_31
    )
    return value(
        total,
        evidence=[
            embedded("32 Add lines 25 through 31")
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_2.field_38",
    type="money",
    mode="calculated",
    provides="amended_new_york_adjusted_gross_income",
)
def page_2_amended_new_york_adjusted_gross_income(context):
    line_24 = field(
        context,
        "ny.source_documents.it201x_2025_fill_in.page_2.field_29",
        type="money",
        blank="zero",
    )
    line_32 = field(
        context,
        "ny.source_documents.it201x_2025_fill_in.page_2.field_37",
        type="money",
        blank="zero",
    )
    result = line_24 - line_32
    return value(
        result,
        evidence=[
            embedded("33 New York adjusted gross income (subtract line 32 from line 24)")
        ],
    )

@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_3.field_1",
    type="text",
    mode="copied",
)
def page_3_names_as_shown_on_page_1(context):
    val = fact(
        context,
        "names_as_shown_on_page_1",
        type="text",
        label="Names as shown on page 1",
    )
    return value(
        val,
        evidence=[
            embedded("Names as shown on page 1")
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_3.field_2",
    type="text",
    mode="copied",
)
def page_3_taxpayer_ssn(context):
    val = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your Social Security number",
    )
    return value(
        val,
        evidence=[
            embedded("Your Social Security number")
        ],
    )

@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_3.field_3",
    type="choice",
    mode="choice",
)
def page_3_deduction_type_standard(context):
    ded_type = choice(
        context,
        "deduction_type",
        label="Standard or itemized deduction",
        options={
            "standard": "Standard",
            "itemized": "Itemized",
        },
    )
    if ded_type == "standard":
        return value(
            "standard",
            evidence=[
                embedded("Mark an X in the appropriate box: Standard - or - Itemized 34 .00")
            ],
        )
    return no_value(
        evidence=[
            embedded("Mark an X in the appropriate box: Standard - or - Itemized 34 .00")
        ]
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_3.field_4",
    type="choice",
    mode="choice",
)
def page_3_deduction_type_itemized(context):
    ded_type = choice(
        context,
        "deduction_type",
        label="Standard or itemized deduction",
        options={
            "standard": "Standard",
            "itemized": "Itemized",
        },
    )
    if ded_type == "itemized":
        return value(
            "itemized",
            evidence=[
                embedded("Mark an X in the appropriate box: Standard - or - Itemized 34 .00")
            ],
        )
    return no_value(
        evidence=[
            embedded("Mark an X in the appropriate box: Standard - or - Itemized 34 .00")
        ]
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_3.field_5",
    type="money",
    mode="calculated",
    provides="amended_standard_or_itemized_deduction",
)
def page_3_amended_standard_or_itemized_deduction(context):
    src_std = embedded("34 Enter your standard deduction (from table below) or your itemized deduction (from Form IT-196)")
    instr_std = instruction(
        "ny.source_documents.it201xi_2025.section_0008",
        "If you are claiming the standard deduction on your amended\nreturn, enter the appropriate amount for your filing status from\nthe table on page 3 of Form IT-201-X.",
    )
    src_itemized = instruction(
        "ny.source_documents.it201xi_2025.section_0008",
        "If you are claiming the New York itemized deduction on your\noriginal and amended return and you meet all three of the\nfollowing conditions, submit a copy of your original Form IT-196:",
    )

    is_itemized = (
        field(
            context,
            "ny.source_documents.it201x_2025_fill_in.page_3.field_4",
            type="choice",
        )
        == "itemized"
    )

    if is_itemized:
        itemized_ded = semantic_value(
            context,
            "new_york_state_itemized_deduction",
            type="money",
        )
        if itemized_ded is None:
            return no_value(evidence=[src_itemized, src_std])
        return value(itemized_ded, evidence=[src_itemized, src_std])

    status = None
    if field(context, "ny.source_documents.it201x_2025_fill_in.page_1.field_28", type="choice") == "single":
        status = "single"
    elif field(context, "ny.source_documents.it201x_2025_fill_in.page_1.field_29", type="choice") == "married_filing_jointly":
        status = "married_filing_jointly"
    elif field(context, "ny.source_documents.it201x_2025_fill_in.page_1.field_30", type="choice") == "married_filing_separately":
        status = "married_filing_separately"
    elif field(context, "ny.source_documents.it201x_2025_fill_in.page_1.field_31", type="choice") == "head_of_household":
        status = "head_of_household"
    elif field(context, "ny.source_documents.it201x_2025_fill_in.page_1.field_32", type="choice") == "qualifying_surviving_spouse":
        status = "qualifying_surviving_spouse"

    if status is None:
        return no_value(evidence=[src_std, instr_std])

    can_be_claimed = (
        field(
            context,
            "ny.source_documents.it201x_2025_fill_in.page_1.field_35",
            type="choice",
        )
        == "yes"
    )

    std_ded = lookup(
        context,
        "ny.formit201x.standard_deduction",
        keys=[status, can_be_claimed],
        type="money",
        column="standard_deduction",
    )
    if std_ded is None:
        return no_value(evidence=[src_std, instr_std])
    ded_choice = field(context, "ny.source_documents.it201x_2025_fill_in.page_3.field_4", type="choice")
    if ded_choice is None:
        itemized_ded = semantic_value(context, "new_york_state_itemized_deduction", type="money")
        if itemized_ded is not None and itemized_ded > std_ded:
            return value(itemized_ded, evidence=[src_itemized, src_std])
    return value(std_ded, evidence=[src_std, instr_std])

@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_3.field_6",
    type="money",
    mode="calculated",
    provides="amended_nys_agi_less_deductions",
)
def page_3_amended_nys_agi_less_deductions(context):
    line_33 = field(
        context,
        "ny.source_documents.it201x_2025_fill_in.page_2.field_38",
        type="money",
        blank="zero",
    )
    line_34 = field(
        context,
        "ny.source_documents.it201x_2025_fill_in.page_3.field_5",
        type="money",
        blank="zero",
    )
    src = embedded("35 Subtract line 34 from line 33 (if line 34 is more than line 33, enter 0)")
    if line_34 > line_33:
        return value(dollars(0), evidence=[src])
    return value(line_33 - line_34, evidence=[src])


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_3.field_7",
    type="money",
    mode="calculated",
    provides="amended_dependent_exemption_amount",
)
def page_3_amended_dependent_exemption_amount(context):
    src = embedded("36 Dependent exemption amount (multiply the number of dependents listed in item H by 1,000)")
    count = 0

    dep1_fn = field(context, "ny.source_documents.it201x_2025_fill_in.page_1.field_52", type="text")
    dep1_ln = field(context, "ny.source_documents.it201x_2025_fill_in.page_1.field_54", type="text")
    dep1_ssn = field(context, "ny.source_documents.it201x_2025_fill_in.page_1.field_56", type="text")
    if dep1_fn is not None or dep1_ln is not None or dep1_ssn is not None:
        count = count + 1

    dep2_fn = field(context, "ny.source_documents.it201x_2025_fill_in.page_1.field_58", type="text")
    dep2_ln = field(context, "ny.source_documents.it201x_2025_fill_in.page_1.field_60", type="text")
    dep2_ssn = field(context, "ny.source_documents.it201x_2025_fill_in.page_1.field_62", type="text")
    if dep2_fn is not None or dep2_ln is not None or dep2_ssn is not None:
        count = count + 1

    dep3_fn = field(context, "ny.source_documents.it201x_2025_fill_in.page_1.field_64", type="text")
    dep3_ln = field(context, "ny.source_documents.it201x_2025_fill_in.page_1.field_66", type="text")
    dep3_ssn = field(context, "ny.source_documents.it201x_2025_fill_in.page_1.field_68", type="text")
    if dep3_fn is not None or dep3_ln is not None or dep3_ssn is not None:
        count = count + 1

    dep4_fn = field(context, "ny.source_documents.it201x_2025_fill_in.page_1.field_70", type="text")
    dep4_ln = field(context, "ny.source_documents.it201x_2025_fill_in.page_1.field_72", type="text")
    dep4_ssn = field(context, "ny.source_documents.it201x_2025_fill_in.page_1.field_74", type="text")
    if dep4_fn is not None or dep4_ln is not None or dep4_ssn is not None:
        count = count + 1

    dep5_fn = field(context, "ny.source_documents.it201x_2025_fill_in.page_1.field_76", type="text")
    dep5_ln = field(context, "ny.source_documents.it201x_2025_fill_in.page_1.field_78", type="text")
    dep5_ssn = field(context, "ny.source_documents.it201x_2025_fill_in.page_1.field_80", type="text")
    if dep5_fn is not None or dep5_ln is not None or dep5_ssn is not None:
        count = count + 1

    dep6_fn = field(context, "ny.source_documents.it201x_2025_fill_in.page_1.field_82", type="text")
    dep6_ln = field(context, "ny.source_documents.it201x_2025_fill_in.page_1.field_84", type="text")
    dep6_ssn = field(context, "ny.source_documents.it201x_2025_fill_in.page_1.field_86", type="text")
    if dep6_fn is not None or dep6_ln is not None or dep6_ssn is not None:
        count = count + 1

    dep7_fn = field(context, "ny.source_documents.it201x_2025_fill_in.page_1.field_88", type="text")
    dep7_ln = field(context, "ny.source_documents.it201x_2025_fill_in.page_1.field_90", type="text")
    dep7_ssn = field(context, "ny.source_documents.it201x_2025_fill_in.page_1.field_92", type="text")
    if dep7_fn is not None or dep7_ln is not None or dep7_ssn is not None:
        count = count + 1

    dep_fact = fact(context, "dependents_count", type="whole_number", label="Number of dependents")
    if dep_fact is not None and dep_fact > count:
        count = dep_fact
    return value(dollars(1000) * count, evidence=[src])


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_3.field_8",
    type="money",
    mode="calculated",
    provides="amended_taxable_income",
)
def page_3_amended_taxable_income(context):
    line_35 = field(
        context,
        "ny.source_documents.it201x_2025_fill_in.page_3.field_6",
        type="money",
        blank="zero",
    )
    line_36 = field(
        context,
        "ny.source_documents.it201x_2025_fill_in.page_3.field_7",
        type="money",
        blank="zero",
    )
    src = embedded("37 Taxable income (subtract line 36 from line 35)")
    result = max(dollars(0), line_35 - line_36)
    return value(result, evidence=[src])


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_4.field_1",
    type="text",
    mode="copied",
)
def page_4_taxpayer_ssn(context):
    val = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your Social Security number",
    )
    return value(
        val,
        evidence=[
            embedded("Your Social Security number")
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_4.field_2",
    type="money",
    mode="copied",
)
def page_4_amended_taxable_income(context):
    val = field(
        context,
        "ny.source_documents.it201x_2025_fill_in.page_3.field_8",
        type="money",
    )
    src = embedded("38 Taxable income (from line 37 on page 3)")
    if val is None:
        return no_value(evidence=[src])
    return value(val, evidence=[src])

@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_4.field_3",
    type="money",
    mode="calculated",
    provides="amended_nys_tax",
)
def page_4_amended_nys_tax(context):
    src = embedded("39 NYS tax on line 38 amount")
    line_38 = field(
        context,
        "ny.source_documents.it201x_2025_fill_in.page_4.field_2",
        type="money",
    )
    if line_38 is None:
        return no_value(evidence=[src])
    if line_38 <= dollars(0):
        return value(dollars(0), evidence=[src])
    is_mfj = (
        field(context, "ny.source_documents.it201x_2025_fill_in.page_1.field_29", type="choice") == "married_filing_jointly"
        or field(context, "ny.source_documents.it201x_2025_fill_in.page_1.field_32", type="choice") == "qualifying_surviving_spouse"
    )
    is_hoh = field(context, "ny.source_documents.it201x_2025_fill_in.page_1.field_31", type="choice") == "head_of_household"
    if is_mfj:
        if line_38 <= dollars(17150):
            tax = round_dollars(line_38 * 0.04)
        elif line_38 <= dollars(23600):
            tax = dollars(686) + round_dollars((line_38 - dollars(17150)) * 0.045)
        elif line_38 <= dollars(27900):
            tax = dollars(976) + round_dollars((line_38 - dollars(23600)) * 0.0525)
        elif line_38 <= dollars(161550):
            tax = dollars(1202) + round_dollars((line_38 - dollars(27900)) * 0.055)
        elif line_38 <= dollars(323200):
            tax = dollars(8553) + round_dollars((line_38 - dollars(161550)) * 0.06)
        elif line_38 <= dollars(2155350):
            tax = dollars(18252) + round_dollars((line_38 - dollars(323200)) * 0.0685)
        elif line_38 <= dollars(5000000):
            tax = dollars(143754) + round_dollars((line_38 - dollars(2155350)) * 0.0965)
        elif line_38 <= dollars(25000000):
            tax = dollars(418263) + round_dollars((line_38 - dollars(5000000)) * 0.103)
        else:
            tax = dollars(2478263) + round_dollars((line_38 - dollars(25000000)) * 0.109)
    elif is_hoh:
        if line_38 <= dollars(12800):
            tax = round_dollars(line_38 * 0.04)
        elif line_38 <= dollars(17650):
            tax = dollars(512) + round_dollars((line_38 - dollars(12800)) * 0.045)
        elif line_38 <= dollars(20900):
            tax = dollars(730) + round_dollars((line_38 - dollars(17650)) * 0.0525)
        elif line_38 <= dollars(107650):
            tax = dollars(901) + round_dollars((line_38 - dollars(20900)) * 0.055)
        elif line_38 <= dollars(269300):
            tax = dollars(5672) + round_dollars((line_38 - dollars(107650)) * 0.06)
        elif line_38 <= dollars(1616450):
            tax = dollars(15371) + round_dollars((line_38 - dollars(269300)) * 0.0685)
        elif line_38 <= dollars(5000000):
            tax = dollars(107651) + round_dollars((line_38 - dollars(1616450)) * 0.0965)
        elif line_38 <= dollars(25000000):
            tax = dollars(434163) + round_dollars((line_38 - dollars(5000000)) * 0.103)
        else:
            tax = dollars(2494163) + round_dollars((line_38 - dollars(25000000)) * 0.109)
    else:
        if line_38 <= dollars(8500):
            tax = round_dollars(line_38 * 0.04)
        elif line_38 <= dollars(11700):
            tax = dollars(340) + round_dollars((line_38 - dollars(8500)) * 0.045)
        elif line_38 <= dollars(13900):
            tax = dollars(484) + round_dollars((line_38 - dollars(11700)) * 0.0525)
        elif line_38 <= dollars(80650):
            tax = dollars(600) + round_dollars((line_38 - dollars(13900)) * 0.055)
        elif line_38 <= dollars(215400):
            tax = dollars(4271) + round_dollars((line_38 - dollars(80650)) * 0.06)
        elif line_38 <= dollars(1077550):
            tax = dollars(12356) + round_dollars((line_38 - dollars(215400)) * 0.0685)
        elif line_38 <= dollars(5000000):
            tax = dollars(71413) + round_dollars((line_38 - dollars(1077550)) * 0.0965)
        elif line_38 <= dollars(25000000):
            tax = dollars(449929) + round_dollars((line_38 - dollars(5000000)) * 0.103)
        else:
            tax = dollars(2509929) + round_dollars((line_38 - dollars(25000000)) * 0.109)
    # 2025 NYS Tax Benefit Recapture (Worksheets 1-16) when NYAGI > $107,650
    ny_agi = field(context, "ny.source_documents.it201x_2025_fill_in.page_2.field_38", type="money")
    if ny_agi is not None and ny_agi > dollars(107650):
        if ny_agi > dollars(25000000):
            tax = round_dollars(line_38 * 0.109)
        elif is_mfj:
            if line_38 <= dollars(161550):
                if ny_agi >= dollars(157650):
                    tax = round_dollars(line_38 * 0.055)
                else:
                    r_rec = round_rate((ny_agi - dollars(107650)) / dollars(50000), 4)
                    tax = round_dollars(tax + max(dollars(0), round_dollars(line_38 * 0.055) - tax) * r_rec)
            elif line_38 <= dollars(323200):
                r_rec = round_rate(min(max(dollars(0), ny_agi - dollars(161550)), dollars(50000)) / dollars(50000), 4)
                tax = round_dollars(tax + dollars(333) + dollars(807) * r_rec)
            elif line_38 <= dollars(2155350):
                r_rec = round_rate(min(max(dollars(0), ny_agi - dollars(323200)), dollars(50000)) / dollars(50000), 4)
                tax = round_dollars(tax + dollars(1140) + dollars(2747) * r_rec)
            elif line_38 <= dollars(5000000):
                r_rec = round_rate(min(max(dollars(0), ny_agi - dollars(2155350)), dollars(50000)) / dollars(50000), 4)
                tax = round_dollars(tax + dollars(3887) + dollars(60350) * r_rec)
            else:
                r_rec = round_rate(min(max(dollars(0), ny_agi - dollars(5000000)), dollars(50000)) / dollars(50000), 4)
                tax = round_dollars(tax + dollars(64237) + dollars(32500) * r_rec)
        elif is_hoh:
            if line_38 <= dollars(269300):
                if ny_agi >= dollars(157650):
                    tax = round_dollars(line_38 * 0.06)
                else:
                    r_rec = round_rate((ny_agi - dollars(107650)) / dollars(50000), 4)
                    tax = round_dollars(tax + max(dollars(0), round_dollars(line_38 * 0.06) - tax) * r_rec)
            elif line_38 <= dollars(1616450):
                r_rec = round_rate(min(max(dollars(0), ny_agi - dollars(269300)), dollars(50000)) / dollars(50000), 4)
                tax = round_dollars(tax + dollars(787) + dollars(2289) * r_rec)
            elif line_38 <= dollars(5000000):
                r_rec = round_rate(min(max(dollars(0), ny_agi - dollars(1616450)), dollars(50000)) / dollars(50000), 4)
                tax = round_dollars(tax + dollars(3076) + dollars(45261) * r_rec)
            else:
                r_rec = round_rate(min(max(dollars(0), ny_agi - dollars(5000000)), dollars(50000)) / dollars(50000), 4)
                tax = round_dollars(tax + dollars(48337) + dollars(32500) * r_rec)
        else:
            if line_38 <= dollars(215400):
                if ny_agi >= dollars(157650):
                    tax = round_dollars(line_38 * 0.06)
                else:
                    r_rec = round_rate((ny_agi - dollars(107650)) / dollars(50000), 4)
                    tax = round_dollars(tax + max(dollars(0), round_dollars(line_38 * 0.06) - tax) * r_rec)
            elif line_38 <= dollars(1077550):
                r_rec = round_rate(min(max(dollars(0), ny_agi - dollars(215400)), dollars(50000)) / dollars(50000), 4)
                tax = round_dollars(tax + dollars(568) + dollars(1831) * r_rec)
            elif line_38 <= dollars(5000000):
                r_rec = round_rate(min(max(dollars(0), ny_agi - dollars(1077550)), dollars(50000)) / dollars(50000), 4)
                tax = round_dollars(tax + dollars(2399) + dollars(30172) * r_rec)
            else:
                r_rec = round_rate(min(max(dollars(0), ny_agi - dollars(5000000)), dollars(50000)) / dollars(50000), 4)
                tax = round_dollars(tax + dollars(32571) + dollars(32500) * r_rec)
    return value(tax, evidence=[src])


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_4.field_4",
    type="money",
    mode="calculated",
    provides="amended_nys_household_credit",
)
def page_4_amended_nys_household_credit(context):
    src = embedded("40 NYS household credit")
    line_39 = field(
        context,
        "ny.source_documents.it201x_2025_fill_in.page_4.field_3",
        type="money",
    )
    if line_39 is None:
        return no_value(evidence=[src])
    if line_39 <= dollars(0):
        return value(dollars(0), evidence=[src])
    if field(context, "ny.source_documents.it201x_2025_fill_in.page_1.field_35", type="choice") == "yes":
        return value(dollars(0), evidence=[src])
    fagi = field(context, "ny.source_documents.it201x_2025_fill_in.page_2.field_24", type="money")
    if fagi is None:
        return value(dollars(0), evidence=[src])
    is_single = field(context, "ny.source_documents.it201x_2025_fill_in.page_1.field_28", type="choice") == "single"
    is_mfs = field(context, "ny.source_documents.it201x_2025_fill_in.page_1.field_30", type="choice") == "married_filing_separately"
    dep_amt = field(context, "ny.source_documents.it201x_2025_fill_in.page_3.field_7", type="money", blank="zero")
    deps = whole_number(dep_amt / dollars(1000)) if dep_amt > dollars(0) else 0
    if is_single:
        if fagi <= dollars(5000):
            hc = dollars(75)
        elif fagi <= dollars(6000):
            hc = dollars(60)
        elif fagi <= dollars(7000):
            hc = dollars(50)
        elif fagi <= dollars(20000):
            hc = dollars(45)
        elif fagi <= dollars(25000):
            hc = dollars(40)
        elif fagi <= dollars(28000):
            hc = dollars(20)
        else:
            hc = dollars(0)
        return value(hc, evidence=[src])
    if is_mfs:
        comb = fact(context, "combined_federal_agi_both_spouses", type="money", label="Combined federal adjusted gross income from both spouses' returns")
        mfs_fagi = comb if comb is not None else fagi
        if mfs_fagi > dollars(32000):
            return value(dollars(0), evidence=[src])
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
        return value(round_dollars(hc), evidence=[src])
    if fagi > dollars(32000):
        return value(dollars(0), evidence=[src])
    is_mfj = field(context, "ny.source_documents.it201x_2025_fill_in.page_1.field_29", type="choice") == "married_filing_jointly"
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
    return value(hc, evidence=[src])


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_4.field_5",
    type="money",
    mode="user_entry",
)
def page_4_resident_credit(context):
    val_r = semantic_value(context, "resident_credit_allowable", type="money")
    val_c = semantic_value(context, "resident_credit_applied", type="money")
    if val_r is not None or val_c is not None:
        return value((val_r or dollars(0)) + (val_c or dollars(0)), evidence=[embedded("41 Resident credit")])
    val = fact(
        context,
        "resident_credit",
        type="money",
        label="Resident credit",
    )
    return value(
        val,
        evidence=[
            embedded("41 Resident credit")
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_4.field_6",
    type="money",
    mode="copied",
)
def page_4_other_nys_nonrefundable_credits(context):
    src = embedded("42 Other NYS nonrefundable credits (Form IT-201-ATT, line 7)")
    val = semantic_value(
        context,
        "total_nys_nonrefundable_credits_used",
        type="money",
    )
    if val is None:
        return no_value(evidence=[src])
    return value(val, evidence=[src])


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_4.field_7",
    type="money",
    mode="calculated",
    provides="it201x_total_nys_nonrefundable_credits",
)
def page_4_it201x_total_nys_nonrefundable_credits(context):
    line_40 = field(
        context,
        "ny.source_documents.it201x_2025_fill_in.page_4.field_4",
        type="money",
        blank="zero",
    )
    line_41 = field(
        context,
        "ny.source_documents.it201x_2025_fill_in.page_4.field_5",
        type="money",
        blank="zero",
    )
    line_42 = field(
        context,
        "ny.source_documents.it201x_2025_fill_in.page_4.field_6",
        type="money",
        blank="zero",
    )
    total = line_40 + line_41 + line_42
    return value(
        total,
        evidence=[
            embedded("43 Add lines 40, 41, and 42")
        ],
    )

@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_4.field_8",
    type="money",
    mode="calculated",
    provides="nys_tax_after_credits",
)
def page_4_nys_tax_after_credits(context):
    src = embedded("44 Subtract line 43 from line 39 (if line 43 is more than line 39, enter 0)")
    line_39 = field(
        context,
        "ny.source_documents.it201x_2025_fill_in.page_4.field_3",
        type="money",
    )
    if line_39 is None:
        return no_value(evidence=[src])
    line_43 = field(
        context,
        "ny.source_documents.it201x_2025_fill_in.page_4.field_7",
        type="money",
        blank="zero",
    )
    if line_43 > line_39:
        return value(dollars(0), evidence=[src])
    return value(line_39 - line_43, evidence=[src])


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_4.field_9",
    type="money",
    mode="copied",
)
def page_4_net_other_nys_taxes(context):
    src = embedded("45 Net other NYS taxes (Form IT-201-ATT, line 30)")
    val = semantic_value(
        context,
        "net_other_nys_taxes",
        type="money",
    )
    if val is None:
        return no_value(evidence=[src])
    return value(val, evidence=[src])


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_4.field_10",
    type="money",
    mode="calculated",
    provides="amended_total_nys_taxes",
)
def page_4_amended_total_nys_taxes(context):
    src = embedded("46 Total New York State taxes (add lines 44 and 45)")
    line_44 = field(
        context,
        "ny.source_documents.it201x_2025_fill_in.page_4.field_8",
        type="money",
    )
    if line_44 is None:
        return no_value(evidence=[src])
    line_45 = field(
        context,
        "ny.source_documents.it201x_2025_fill_in.page_4.field_9",
        type="money",
        blank="zero",
    )
    return value(line_44 + line_45, evidence=[src])


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_4.field_11",
    type="money",
    mode="calculated",
)
def page_4_nyc_taxable_income(context):
    ev = [embedded("47 NYC taxable income")]
    val = fact(
        context,
        "nyc_taxable_income",
        type="money",
        label="NYC taxable income",
    )
    if val is not None:
        return value(val, evidence=ev)
    tp_nyc = field(context, "ny.source_documents.it201x_2025_fill_in.page_1.field_48", type="whole_number")
    sp_nyc = field(context, "ny.source_documents.it201x_2025_fill_in.page_1.field_49", type="whole_number")
    is_mfj = field(context, "ny.source_documents.it201x_2025_fill_in.page_1.field_29", type="choice") == "married_filing_jointly"
    if tp_nyc == whole_number(12) and (not is_mfj or sp_nyc is None or sp_nyc == whole_number(12)):
        line_38 = field(context, "ny.source_documents.it201x_2025_fill_in.page_4.field_2", type="money")
        if line_38 is not None:
            return value(line_38, evidence=ev)
    return no_value(evidence=ev)


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_4.field_12",
    type="money",
    mode="calculated",
    provides="amended_nyc_resident_tax",
)
def page_4_amended_nyc_resident_tax(context):
    src = embedded("47a NYC resident tax on line 47 amount")
    line_47 = field(
        context,
        "ny.source_documents.it201x_2025_fill_in.page_4.field_11",
        type="money",
    )
    if line_47 is None:
        return no_value(evidence=[src])
    if line_47 <= dollars(0):
        return value(dollars(0), evidence=[src])
    is_mfj = (
        field(context, "ny.source_documents.it201x_2025_fill_in.page_1.field_29", type="choice") == "married_filing_jointly"
        or field(context, "ny.source_documents.it201x_2025_fill_in.page_1.field_32", type="choice") == "qualifying_surviving_spouse"
    )
    is_hoh = field(context, "ny.source_documents.it201x_2025_fill_in.page_1.field_31", type="choice") == "head_of_household"
    if is_mfj:
        if line_47 <= dollars(21600):
            nyc_tax = round_dollars(line_47 * 0.03078)
        elif line_47 <= dollars(45000):
            nyc_tax = dollars(665) + round_dollars((line_47 - dollars(21600)) * 0.03762)
        elif line_47 <= dollars(90000):
            nyc_tax = dollars(1545) + round_dollars((line_47 - dollars(45000)) * 0.03819)
        else:
            nyc_tax = dollars(3264) + round_dollars((line_47 - dollars(90000)) * 0.03876)
    elif is_hoh:
        if line_47 <= dollars(14400):
            nyc_tax = round_dollars(line_47 * 0.03078)
        elif line_47 <= dollars(30000):
            nyc_tax = dollars(443) + round_dollars((line_47 - dollars(14400)) * 0.03762)
        elif line_47 <= dollars(60000):
            nyc_tax = dollars(1030) + round_dollars((line_47 - dollars(30000)) * 0.03819)
        else:
            nyc_tax = dollars(2176) + round_dollars((line_47 - dollars(60000)) * 0.03876)
    else:
        if line_47 <= dollars(12000):
            nyc_tax = round_dollars(line_47 * 0.03078)
        elif line_47 <= dollars(25000):
            nyc_tax = dollars(369) + round_dollars((line_47 - dollars(12000)) * 0.03762)
        elif line_47 <= dollars(50000):
            nyc_tax = dollars(858) + round_dollars((line_47 - dollars(25000)) * 0.03819)
        else:
            nyc_tax = dollars(1813) + round_dollars((line_47 - dollars(50000)) * 0.03876)
    return value(nyc_tax, evidence=[src])

@field_rule(target='ny.source_documents.it201x_2025_fill_in.page_4.field_13', type='money', mode='calculated', provides='amended_nyc_household_credit')
def page_4_amended_nyc_household_credit(context):
    src = embedded('48 NYC household credit')
    line_47a = field(context, 'ny.source_documents.it201x_2025_fill_in.page_4.field_12', type='money')
    if line_47a is None:
        return no_value(evidence=[src])
    if line_47a <= dollars(0):
        return value(dollars(0), evidence=[src])
    if field(context, 'ny.source_documents.it201x_2025_fill_in.page_1.field_35', type='choice') == 'yes':
        return value(dollars(0), evidence=[src])
    fagi = field(context, 'ny.source_documents.it201x_2025_fill_in.page_2.field_24', type='money')
    if fagi is None:
        return value(dollars(0), evidence=[src])
    is_single = field(context, 'ny.source_documents.it201x_2025_fill_in.page_1.field_28', type='choice') == 'single'
    is_mfs = field(context, 'ny.source_documents.it201x_2025_fill_in.page_1.field_30', type='choice') == 'married_filing_separately'
    is_mfj = field(context, 'ny.source_documents.it201x_2025_fill_in.page_1.field_29', type='choice') == 'married_filing_jointly'
    dep_amt = field(context, 'ny.source_documents.it201x_2025_fill_in.page_3.field_7', type='money', blank='zero')
    deps = whole_number(dep_amt / dollars(1000)) if dep_amt > dollars(0) else 0
    if is_single:
        if fagi <= dollars(10000):
            return value(dollars(15), evidence=[src])
        if fagi <= dollars(12500):
            return value(dollars(10), evidence=[src])
        return value(dollars(0), evidence=[src])
    if is_mfs:
        comb = fact(context, "combined_federal_agi_both_spouses", type="money", label="Combined federal adjusted gross income from both spouses' returns")
        mfs_fagi = comb if comb is not None else fagi
        if mfs_fagi > dollars(22500):
            return value(dollars(0), evidence=[src])
        sp_deps = fact(context, "spouse_dependents_count", type="whole_number", label="Number of dependents claimed on spouse's separate return") or 0
        tot_p = 2 + deps + sp_deps
        if mfs_fagi <= dollars(15000):
            return value(round_dollars(dollars(15) * tot_p), evidence=[src])
        if mfs_fagi <= dollars(17500):
            return value(round_dollars(dollars(12.5) * tot_p), evidence=[src])
        if mfs_fagi <= dollars(20000):
            return value(round_dollars(dollars(7.5) * tot_p), evidence=[src])
        return value(round_dollars(dollars(5) * tot_p), evidence=[src])
    if fagi > dollars(22500):
        return value(dollars(0), evidence=[src])
    tot_p = (2 if is_mfj else 1) + deps
    if fagi <= dollars(15000):
        return value(dollars(30) * tot_p, evidence=[src])
    if fagi <= dollars(17500):
        return value(dollars(25) * tot_p, evidence=[src])
    if fagi <= dollars(20000):
        return value(dollars(15) * tot_p, evidence=[src])
    return value(dollars(10) * tot_p, evidence=[src])

@field_rule(target='ny.source_documents.it201x_2025_fill_in.page_4.field_14', type='money', mode='calculated', provides='nyc_tax_after_household_credit')
def page_4_nyc_tax_after_household_credit(context):
    src = [embedded('49 Subtract line 48 from line 47a (if line 48 is more than'), embedded('line 47a, enter 0)')]
    line_47a = field(context, 'ny.source_documents.it201x_2025_fill_in.page_4.field_12', type='money')
    if line_47a is None:
        return no_value(evidence=[embedded('49 Subtract line 48 from line 47a (if line 48 is more than'), embedded('line 47a, enter 0)')])
    line_48 = field(context, 'ny.source_documents.it201x_2025_fill_in.page_4.field_13', type='money', blank='zero')
    if line_48 > line_47a:
        return value(dollars(0), evidence=[embedded('49 Subtract line 48 from line 47a (if line 48 is more than'), embedded('line 47a, enter 0)')])
    return value(line_47a - line_48, evidence=[embedded('49 Subtract line 48 from line 47a (if line 48 is more than'), embedded('line 47a, enter 0)')])

@field_rule(target='ny.source_documents.it201x_2025_fill_in.page_4.field_15', type='money', mode='copied')
def page_4_part_year_nyc_resident_tax(context):
    src = embedded('50 Part-year NYC resident tax (Form IT-360.1)')
    val = semantic_value(context, 'part_year_nyc_resident_tax', type='money')
    if val is None:
        return no_value(evidence=[src])
    return value(val, evidence=[src])

@field_rule(target='ny.source_documents.it201x_2025_fill_in.page_4.field_16', type='money', mode='copied')
def page_4_total_other_nyc_taxes(context):
    src = embedded('51 Other NYC taxes (Form IT-201-ATT, line 34)')
    val = semantic_value(context, 'total_other_nyc_taxes', type='money')
    if val is None:
        return no_value(evidence=[src])
    return value(val, evidence=[src])

@field_rule(target='ny.source_documents.it201x_2025_fill_in.page_4.field_17', type='money', mode='calculated', provides='amended_total_nyc_taxes')
def page_4_amended_total_nyc_taxes(context):
    src = embedded('52 Add lines 49, 50, and 51')
    line_49 = field(context, 'ny.source_documents.it201x_2025_fill_in.page_4.field_14', type='money')
    line_50 = field(context, 'ny.source_documents.it201x_2025_fill_in.page_4.field_15', type='money')
    line_51 = field(context, 'ny.source_documents.it201x_2025_fill_in.page_4.field_16', type='money')
    if line_49 is None and line_50 is None and (line_51 is None):
        return no_value(evidence=[src])
    val_49 = field(context, 'ny.source_documents.it201x_2025_fill_in.page_4.field_14', type='money', blank='zero')
    val_50 = field(context, 'ny.source_documents.it201x_2025_fill_in.page_4.field_15', type='money', blank='zero')
    val_51 = field(context, 'ny.source_documents.it201x_2025_fill_in.page_4.field_16', type='money', blank='zero')
    return value(val_49 + val_50 + val_51, evidence=[src])

@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_4.field_18",
    type="money",
    mode="copied",
)
def page_4_nyc_nonrefundable_credits(context):
    src = embedded("53 NYC nonrefundable credits (Form IT-201-ATT, line 10)")
    val = semantic_value(
        context,
        "total_other_nyc_nonrefundable_credits_used",
        type="money",
    )
    if val is None:
        return no_value(evidence=[src])
    return value(val, evidence=[src])

@field_rule(target='ny.source_documents.it201x_2025_fill_in.page_4.field_19', type='money', mode='calculated', provides='amended_nyc_tax_after_nonrefundable_credits')
def page_4_amended_nyc_tax_after_nonrefundable_credits(context):
    src = [embedded('54 Subtract line 53 from line 52 (if line 53 is more than'), embedded('line 52, enter 0)')]
    line_52 = field(context, 'ny.source_documents.it201x_2025_fill_in.page_4.field_17', type='money')
    if line_52 is None:
        return no_value(evidence=[embedded('54 Subtract line 53 from line 52 (if line 53 is more than'), embedded('line 52, enter 0)')])
    line_53 = field(context, 'ny.source_documents.it201x_2025_fill_in.page_4.field_18', type='money', blank='zero')
    if line_53 > line_52:
        return value(dollars(0), evidence=[embedded('54 Subtract line 53 from line 52 (if line 53 is more than'), embedded('line 52, enter 0)')])
    return value(line_52 - line_53, evidence=[embedded('54 Subtract line 53 from line 52 (if line 53 is more than'), embedded('line 52, enter 0)')])

@field_rule(target='ny.source_documents.it201x_2025_fill_in.page_4.field_20', type='money', mode='user_entry')
def page_4_mctmt_net_earnings_base_zone_1(context):
    val = fact(context, 'mctmt_net_earnings_base_zone_1', type='money', label='54a MCTMT net earnings base for Zone 1')
    return value(val, evidence=[embedded('54a MCTMT net earnings'), embedded('base for Zone 1....')])

@field_rule(target='ny.source_documents.it201x_2025_fill_in.page_4.field_21', type='money', mode='user_entry')
def page_4_mctmt_net_earnings_base_zone_2(context):
    val = fact(context, 'mctmt_net_earnings_base_zone_2', type='money', label='54b MCTMT net earnings base for Zone 2')
    return value(val, evidence=[embedded('54b MCTMT net earnings'), embedded('base for Zone 2....')])

@field_rule(target='ny.source_documents.it201x_2025_fill_in.page_4.field_22', type='money', mode='calculated', provides='amended_mctmt_zone_1')
def page_4_amended_mctmt_zone_1(context):
    src = embedded('54c MCTMT for Zone 1...........................................................')
    line_54a = field(context, 'ny.source_documents.it201x_2025_fill_in.page_4.field_20', type='money')
    if line_54a is None:
        return no_value(evidence=[src])
    if line_54a <= dollars(50000):
        return value(dollars(0), evidence=[src])
    return value(round_dollars(line_54a * 0.0060), evidence=[src])

@field_rule(target='ny.source_documents.it201x_2025_fill_in.page_4.field_23', type='money', mode='calculated', provides='amended_mctmt_zone_2')
def page_4_amended_mctmt_zone_2(context):
    src = embedded('54d MCTMT for Zone 2')
    line_54b = field(context, 'ny.source_documents.it201x_2025_fill_in.page_4.field_21', type='money')
    if line_54b is None:
        return no_value(evidence=[src])
    if line_54b <= dollars(50000):
        return value(dollars(0), evidence=[src])
    return value(round_dollars(line_54b * 0.0034), evidence=[src])

@field_rule(target='ny.source_documents.it201x_2025_fill_in.page_4.field_24', type='money', mode='calculated', provides='amended_total_mctmt')
def page_4_amended_total_mctmt(context):
    src = embedded('54e  Total MCTMT (add lines 54c and 54d)..................................')
    line_54c = field(context, 'ny.source_documents.it201x_2025_fill_in.page_4.field_22', type='money')
    line_54d = field(context, 'ny.source_documents.it201x_2025_fill_in.page_4.field_23', type='money')
    if line_54c is None and line_54d is None:
        return no_value(evidence=[src])
    val_54c = field(context, 'ny.source_documents.it201x_2025_fill_in.page_4.field_22', type='money', blank='zero')
    val_54d = field(context, 'ny.source_documents.it201x_2025_fill_in.page_4.field_23', type='money', blank='zero')
    return value(val_54c + val_54d, evidence=[src])

@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_4.field_25",
    type="money",
    mode="calculated",
    provides="amended_yonkers_resident_income_tax_surcharge",
)
def page_4_amended_yonkers_resident_income_tax_surcharge(context):
    src = embedded("55 Yonkers resident income tax surcharge")
    line_46 = field(
        context,
        "ny.source_documents.it201x_2025_fill_in.page_4.field_10",
        type="money",
    )
    if line_46 is None:
        return no_value(evidence=[src])
    tp_ynk = field(context, "ny.source_documents.it201x_2025_fill_in.page_1.field_41", type="whole_number")
    if tp_ynk != whole_number(12):
        return no_value(evidence=[src])
    # Yonkers Worksheet: Line 46 minus refundable NYS credits (L63 IT-213, L64 IT-216, L65 IT-215, L66 IT-209, L67 IT-214, L68 IT-272)
    ref_credits = (
        field(context, "ny.source_documents.it201x_2025_fill_in.page_5.field_4", type="money", blank="zero")
        + field(context, "ny.source_documents.it201x_2025_fill_in.page_5.field_5", type="money", blank="zero")
        + field(context, "ny.source_documents.it201x_2025_fill_in.page_5.field_7", type="money", blank="zero")
        + field(context, "ny.source_documents.it201x_2025_fill_in.page_5.field_8", type="money", blank="zero")
        + field(context, "ny.source_documents.it201x_2025_fill_in.page_5.field_9", type="money", blank="zero")
        + field(context, "ny.source_documents.it201x_2025_fill_in.page_5.field_10", type="money", blank="zero")
    )
    base = max(dollars(0), line_46 - ref_credits)
    return value(round_dollars(base * 0.1675), evidence=[src])


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_4.field_26",
    type="money",
    mode="copied",
)
def page_4_yonkers_nonresident_earnings_tax(context):
    src = embedded("56 Yonkers nonresident earnings tax (Form Y-203)")
    val = semantic_value(
        context,
        "total_nonresident_earnings_tax",
        type="money",
    )
    if val is None:
        val = fact(
            context,
            "total_nonresident_earnings_tax",
            type="money",
            label="Yonkers nonresident earnings tax (Form Y-203)",
        )
    if val is None:
        return no_value(evidence=[src])
    return value(val, evidence=[src])


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_4.field_27",
    type="money",
    mode="copied",
)
def page_4_part_year_yonkers_resident_income_tax_surcharge(context):
    src = embedded("57 Part-year Yonkers resident income tax surcharge (Form IT-360.1) 57")
    val = semantic_value(
        context,
        "part_year_yonkers_resident_income_tax_surcharge",
        type="money",
    )
    if val is None:
        return no_value(evidence=[src])
    return value(val, evidence=[src])


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_4.field_28",
    type="money",
    mode="calculated",
    provides="total_nyc_yonkers_taxes_and_mctmt",
)
def page_4_total_nyc_yonkers_taxes_and_mctmt(context):
    src = embedded(
        "58 Total New York City and Yonkers taxes / surcharges and MCTMT (add lines 54 and 54e through 57)"
    )
    line_54 = field(
        context,
        "ny.source_documents.it201x_2025_fill_in.page_4.field_19",
        type="money",
    )
    line_54e = field(
        context,
        "ny.source_documents.it201x_2025_fill_in.page_4.field_24",
        type="money",
    )
    line_55 = field(
        context,
        "ny.source_documents.it201x_2025_fill_in.page_4.field_25",
        type="money",
    )
    line_56 = field(
        context,
        "ny.source_documents.it201x_2025_fill_in.page_4.field_26",
        type="money",
    )
    line_57 = field(
        context,
        "ny.source_documents.it201x_2025_fill_in.page_4.field_27",
        type="money",
    )
    if (
        line_54 is None
        and line_54e is None
        and line_55 is None
        and line_56 is None
        and line_57 is None
    ):
        return no_value(evidence=[src])
    val_54 = field(
        context,
        "ny.source_documents.it201x_2025_fill_in.page_4.field_19",
        type="money",
        blank="zero",
    )
    val_54e = field(
        context,
        "ny.source_documents.it201x_2025_fill_in.page_4.field_24",
        type="money",
        blank="zero",
    )
    val_55 = field(
        context,
        "ny.source_documents.it201x_2025_fill_in.page_4.field_25",
        type="money",
        blank="zero",
    )
    val_56 = field(
        context,
        "ny.source_documents.it201x_2025_fill_in.page_4.field_26",
        type="money",
        blank="zero",
    )
    val_57 = field(
        context,
        "ny.source_documents.it201x_2025_fill_in.page_4.field_27",
        type="money",
        blank="zero",
    )
    return value(
        val_54 + val_54e + val_55 + val_56 + val_57,
        evidence=[src],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_4.field_29",
    type="money",
    mode="user_entry",
)
def page_4_sales_or_use_tax_original_return(context):
    val = fact(
        context,
        "sales_or_use_tax_original_return",
        type="money",
        label="59 Sales or use tax as reported on your original return (see instructions. Do not leave line 59 blank.)",
    )
    return value(
        val,
        evidence=[
            embedded(
                "59 Sales or use tax as reported on your original return (see instructions. Do not leave line 59 blank.)"
            ),
            instruction(
                "ny.source_documents.it201xi_2025.section_0009",
                "Enter the amount of New York State and local sales or use tax\nyou reported on your original return. You cannot change the\namount of sales or use tax you owe using Form IT-201-X.",
            ),
        ],
    )

@field_rule(target='ny.source_documents.it201x_2025_fill_in.page_4.field_30', type='money', mode='user_entry')
def page_4_voluntary_contributions_original_return(context):
    val = fact(context, 'voluntary_contributions_original_return', type='money', label='60 Voluntary contributions as reported on your original return (or as adjusted by the Tax Department; see instructions)')
    return value(val, evidence=[embedded('60 Voluntary contributions as reported on your original return (or as adjusted by the'), embedded('Tax Department; see instructions)'), instruction('ny.source_documents.it201xi_2025.section_0010', 'Enter the total amount of voluntary contributions you reported\non your original return. This amount should be the same as\nthe total reported on your original Form IT-227, New York\nState Voluntary Contributions.')])

@field_rule(target='ny.source_documents.it201x_2025_fill_in.page_4.field_31', type='money', mode='calculated', provides='total_taxes_mctmt_and_voluntary_contributions')
def page_4_total_taxes_mctmt_and_voluntary_contributions(context):
    src = [embedded('61 Total New York State, New York City, Yonkers, and sales or use taxes, MCTMT, and'), embedded('voluntary contributions (add lines 46, 58, 59, and 60)')]
    line_46 = field(context, 'ny.source_documents.it201x_2025_fill_in.page_4.field_10', type='money')
    line_58 = field(context, 'ny.source_documents.it201x_2025_fill_in.page_4.field_28', type='money')
    line_59 = field(context, 'ny.source_documents.it201x_2025_fill_in.page_4.field_29', type='money')
    line_60 = field(context, 'ny.source_documents.it201x_2025_fill_in.page_4.field_30', type='money')
    if line_46 is None and line_58 is None and (line_59 is None) and (line_60 is None):
        return no_value(evidence=[embedded('61 Total New York State, New York City, Yonkers, and sales or use taxes, MCTMT, and'), embedded('voluntary contributions (add lines 46, 58, 59, and 60)')])
    val_46 = field(context, 'ny.source_documents.it201x_2025_fill_in.page_4.field_10', type='money', blank='zero')
    val_58 = field(context, 'ny.source_documents.it201x_2025_fill_in.page_4.field_28', type='money', blank='zero')
    val_59 = field(context, 'ny.source_documents.it201x_2025_fill_in.page_4.field_29', type='money', blank='zero')
    val_60 = field(context, 'ny.source_documents.it201x_2025_fill_in.page_4.field_30', type='money', blank='zero')
    return value(val_46 + val_58 + val_59 + val_60, evidence=[embedded('61 Total New York State, New York City, Yonkers, and sales or use taxes, MCTMT, and'), embedded('voluntary contributions (add lines 46, 58, 59, and 60)')])

@field_rule(target='ny.source_documents.it201x_2025_fill_in.page_5.field_1', type='text', mode='copied')
def page_5_names_as_shown_on_page_1(context):
    val = fact(context, 'names_as_shown_on_page_1', type='text', label='Names as shown on page 1')
    return value(val, evidence=[embedded('Names as shown on page 1')])

@field_rule(target='ny.source_documents.it201x_2025_fill_in.page_5.field_2', type='text', mode='copied')
def page_5_taxpayer_ssn(context):
    val = fact(context, 'taxpayer_ssn', type='text', label='Your Social Security number')
    return value(val, evidence=[embedded('Your Social Security number')])

@field_rule(target='ny.source_documents.it201x_2025_fill_in.page_5.field_3', type='money', mode='copied')
def page_5_enter_amount_from_line_61(context):
    src = embedded('62 Enter amount from line 61')
    val = field(context, 'ny.source_documents.it201x_2025_fill_in.page_4.field_31', type='money')
    if val is None:
        return no_value(evidence=[src])
    return value(val, evidence=[src])

@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_5.field_4",
    type="money",
    mode="user_entry",
)
def page_5_empire_state_child_credit(context):
    ev = [embedded("63 Empire State child credit")]
    val = semantic_value(context, "empire_state_child_credit", type="money")
    if val is not None:
        return value(val, evidence=ev)
    val = fact(
        context,
        "empire_state_child_credit",
        type="money",
        label="Empire State child credit",
    )
    return value(val, evidence=ev)


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_5.field_5",
    type="money",
    mode="user_entry",
)
def page_5_nys_nyc_child_and_dependent_care_credit(context):
    ev = [embedded("64 NYS/NYC child and dependent care credit")]
    it216 = semantic_value(context, "total_refundable_nys_and_nyc_child_and_dependent_care_credit", type="money")
    if it216 is None:
        it216 = semantic_value(context, "nys_child_and_dependent_care_credit", type="money")
    if it216 is not None:
        return value(it216, evidence=ev)
    val = fact(
        context,
        "nys_nyc_child_and_dependent_care_credit",
        type="money",
        label="NYS/NYC child and dependent care credit",
    )
    return value(val, evidence=ev)


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_5.field_6",
    type="text",
    mode="informational",
)
def page_5_nys_earned_income_credit_info(context):
    return None


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_5.field_7",
    type="money",
    mode="user_entry",
)
def page_5_nys_earned_income_credit(context):
    ev = [embedded("65 NYS earned income credit (EIC)")]
    mfs_eic = semantic_value(context, "mfs_allowable_nys_eic", type="money")
    if mfs_eic is not None:
        return value(mfs_eic, evidence=ev)
    it215_eic = semantic_value(context, "it215_allowable_nys_eic", type="money")
    if it215_eic is not None:
        return value(it215_eic, evidence=ev)
    it209_eic = semantic_value(context, "allowable_nys_eic", type="money")
    if it209_eic is not None:
        return value(it209_eic, evidence=ev)
    val = fact(
        context,
        "nys_earned_income_credit",
        type="money",
        label="NYS earned income credit (EIC)",
    )
    return value(val, evidence=ev)


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_5.field_8",
    type="money",
    mode="user_entry",
)
def page_5_nys_noncustodial_parent_eic(context):
    ev = [embedded("66 NYS noncustodial parent EIC")]
    it209 = semantic_value(context, "noncustodial_eic", type="money")
    if it209 is not None:
        return value(it209, evidence=ev)
    val = fact(
        context,
        "nys_noncustodial_parent_eic",
        type="money",
        label="NYS noncustodial parent EIC",
    )
    return value(val, evidence=ev)

@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_5.field_9",
    type="money",
    mode="user_entry",
)
def page_5_real_property_tax_credit(context):
    ev = [embedded("67 Real property tax credit")]
    val = semantic_value(context, "real_property_tax_credit", type="money")
    if val is not None:
        return value(val, evidence=ev)
    val = fact(
        context,
        "real_property_tax_credit",
        type="money",
        label="Real property tax credit",
    )
    return value(val, evidence=ev)


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_5.field_10",
    type="money",
    mode="user_entry",
)
def page_5_college_tuition_credit(context):
    ev = [embedded("68 College tuition credit")]
    ded_choice = field(context, "ny.source_documents.it201x_2025_fill_in.page_3.field_4", type="choice")
    elect_ded = fact(context, "elect_college_tuition_itemized_deduction", type="boolean", label="Elect to claim the college tuition itemized deduction instead of the college tuition credit?")
    if ded_choice == "itemized" and elect_ded:
        return value(dollars(0), evidence=ev)
    it272_p2 = semantic_value(context, "college_tuition_credit_part_2", type="money")
    it272_p3 = semantic_value(context, "college_tuition_credit_part_3", type="money")
    if it272_p2 is not None or it272_p3 is not None:
        return value((it272_p2 or dollars(0)) + (it272_p3 or dollars(0)), evidence=ev)
    val = fact(
        context,
        "college_tuition_credit",
        type="money",
        label="College tuition credit",
    )
    return value(val, evidence=ev)


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_5.field_11",
    type="money",
    mode="user_entry",
)
def page_5_nyc_school_tax_credit_fixed_amount(context):
    ev = [embedded("69 NYC school tax credit (fixed amount) (also complete F on page 1)")]
    val = fact(
        context,
        "nyc_school_tax_credit_fixed_amount",
        type="money",
        label="69 NYC school tax credit (fixed amount) (also complete F on page 1)",
    )
    if val is not None:
        return value(val, evidence=ev)
    if field(context, "ny.source_documents.it201x_2025_fill_in.page_1.field_35", type="choice") == "yes":
        return no_value(evidence=ev)
    tp_nyc = field(context, "ny.source_documents.it201x_2025_fill_in.page_1.field_48", type="whole_number")
    sp_nyc = field(context, "ny.source_documents.it201x_2025_fill_in.page_1.field_49", type="whole_number")
    tp_m = tp_nyc if tp_nyc is not None else 0
    sp_m = sp_nyc if sp_nyc is not None else 0
    if tp_m <= 0 and sp_m <= 0:
        return no_value(evidence=ev)
    fagi = field(context, "ny.source_documents.it201x_2025_fill_in.page_2.field_24", type="money")
    if fagi is None:
        return no_value(evidence=ev)
    ira = field(context, "ny.source_documents.it201x_2025_fill_in.page_2.field_11", type="money", blank="zero")
    if fagi - ira > dollars(250000):
        return no_value(evidence=ev)
    is_mfj = field(context, "ny.source_documents.it201x_2025_fill_in.page_1.field_29", type="choice") == "married_filing_jointly"
    is_qss = field(context, "ny.source_documents.it201x_2025_fill_in.page_1.field_32", type="choice") == "qualifying_surviving_spouse"
    if is_mfj:
        if tp_m >= 12 and sp_m >= 12:
            return value(dollars(125), evidence=ev)
        if tp_m >= 12 and sp_m <= 0:
            return value(dollars(63), evidence=ev)
        if sp_m >= 12 and tp_m <= 0:
            return value(dollars(63), evidence=ev)
        if tp_m >= 12 and sp_m > 0:
            return value(dollars(63) + round_dollars(dollars(62.5) * (sp_m / 12)), evidence=ev)
        if sp_m >= 12 and tp_m > 0:
            return value(dollars(63) + round_dollars(dollars(62.5) * (tp_m / 12)), evidence=ev)
        if tp_m > 0 and sp_m > 0:
            m = max(tp_m, sp_m)
            return value(round_dollars(dollars(125) * (m / 12)), evidence=ev)
        m = max(tp_m, sp_m)
        return value(round_dollars(dollars(62.5) * (m / 12)), evidence=ev)
    base = dollars(125) if is_qss else dollars(63)
    if tp_m >= 12:
        return value(base, evidence=ev)
    return value(round_dollars((dollars(125) if is_qss else dollars(62.5)) * (tp_m / 12)), evidence=ev)


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_5.field_12",
    type="money",
    mode="user_entry",
)
def page_5_nyc_school_tax_credit_rate_reduction_amount(context):
    ev = [embedded("69a NYC school tax credit (rate reduction amount)")]
    val = fact(
        context,
        "nyc_school_tax_credit_rate_reduction_amount",
        type="money",
        label="69a NYC school tax credit (rate reduction amount)",
    )
    if val is not None:
        return value(val, evidence=ev)
    if field(context, "ny.source_documents.it201x_2025_fill_in.page_1.field_35", type="choice") == "yes":
        return no_value(evidence=ev)
    tp_nyc = field(context, "ny.source_documents.it201x_2025_fill_in.page_1.field_48", type="whole_number")
    sp_nyc = field(context, "ny.source_documents.it201x_2025_fill_in.page_1.field_49", type="whole_number")
    if (tp_nyc is None or tp_nyc <= 0) and (sp_nyc is None or sp_nyc <= 0):
        return no_value(evidence=ev)
    nyc_ti = field(context, "ny.source_documents.it201x_2025_fill_in.page_4.field_11", type="money")
    if nyc_ti is None or nyc_ti <= dollars(0) or nyc_ti > dollars(500000):
        return no_value(evidence=ev)
    is_mfj_qss = (
        field(context, "ny.source_documents.it201x_2025_fill_in.page_1.field_29", type="choice") == "married_filing_jointly"
        or field(context, "ny.source_documents.it201x_2025_fill_in.page_1.field_32", type="choice") == "qualifying_surviving_spouse"
    )
    is_hoh = field(context, "ny.source_documents.it201x_2025_fill_in.page_1.field_31", type="choice") == "head_of_household"
    if is_mfj_qss:
        if nyc_ti <= dollars(21600):
            rr = round_dollars(nyc_ti * 0.00171)
        else:
            rr = dollars(37) + round_dollars((nyc_ti - dollars(21600)) * 0.00228)
    elif is_hoh:
        if nyc_ti <= dollars(14400):
            rr = round_dollars(nyc_ti * 0.00171)
        else:
            rr = dollars(25) + round_dollars((nyc_ti - dollars(14400)) * 0.00228)
    else:
        if nyc_ti <= dollars(12000):
            rr = round_dollars(nyc_ti * 0.00171)
        else:
            rr = dollars(21) + round_dollars((nyc_ti - dollars(12000)) * 0.00228)
    return value(rr, evidence=ev)

@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_5.field_13",
    type="text",
    mode="informational",
)
def page_5_nyc_earned_income_credit_info(context):
    return None


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_5.field_14",
    type="money",
    mode="user_entry",
)
def page_5_nyc_earned_income_credit(context):
    ev = [embedded("70 NYC earned income credit")]
    it215 = semantic_value(context, "it215_nyc_eic", type="money")
    if it215 is not None:
        return value(it215, evidence=ev)
    it209 = semantic_value(context, "nyc_eic", type="money")
    if it209 is not None:
        return value(it209, evidence=ev)
    val = fact(
        context,
        "nyc_earned_income_credit",
        type="money",
        label="NYC earned income credit",
    )
    return value(val, evidence=ev)


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_5.field_15",
    type="money",
    mode="user_entry",
)
def page_5_nyc_income_tax_elimination_credit(context):
    val = fact(
        context,
        "nyc_income_tax_elimination_credit",
        type="money",
        label="NYC income tax elimination credit",
    )
    return value(
        val,
        evidence=[
            embedded("70a NYC income tax elimination credit"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_5.field_16",
    type="money",
    mode="copied",
)
def page_5_other_refundable_credits(context):
    src = embedded("71 Other refundable credits (Form IT-201-ATT, line 18)")
    val = semantic_value(
        context,
        "total_nys_nyc_yonkers_mctmt_other_refundable_credits",
        type="money",
    )
    if val is None:
        return no_value(evidence=[src])
    return value(val, evidence=[src])


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_5.field_17",
    type="money",
    mode="user_entry",
)
def page_5_total_nys_tax_withheld(context):
    val = fact(
        context,
        "total_nys_tax_withheld",
        type="money",
        label="Total New York State tax withheld",
    )
    return value(
        val,
        evidence=[
            embedded("72 Total New York State tax withheld"),
        ],
    )

@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_5.field_18",
    type="money",
    mode="user_entry",
)
def page_5_total_nyc_tax_withheld(context):
    val = fact(
        context,
        "total_nyc_tax_withheld",
        type="money",
        label="Total New York City tax withheld",
    )
    return value(
        val,
        evidence=[
            embedded("73 Total New York City tax withheld"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_5.field_19",
    type="money",
    mode="user_entry",
)
def page_5_total_yonkers_tax_withheld(context):
    val = fact(
        context,
        "total_yonkers_tax_withheld",
        type="money",
        label="Total Yonkers tax withheld",
    )
    return value(
        val,
        evidence=[
            embedded("74 Total Yonkers tax withheld"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_5.field_20",
    type="money",
    mode="user_entry",
)
def page_5_estimated_tax_payments_and_amount_paid_with_extension(context):
    val = fact(
        context,
        "estimated_tax_payments_and_amount_paid_with_extension",
        type="money",
        label="75 Total estimated tax payments / Amount paid with Form IT-370.",
    )
    return value(
        val,
        evidence=[
            embedded("75 Total estimated tax payments / Amount paid with Form IT-370. 75"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_5.field_21",
    type="money",
    mode="user_entry",
)
def page_5_amount_paid_with_original_return_and_additional_tax(context):
    val = fact(
        context,
        "amount_paid_with_original_return_and_additional_tax",
        type="money",
        label="76 Amount paid with original return, plus additional tax paid after your original return was filed (see instructions)",
    )
    return value(
        val,
        evidence=[
            embedded("after your original return was filed (see instructions)......... 76"),
            instruction(
                "ny.source_documents.it201xi_2025.section_0011",
                "Enter the amount from your original Form IT-201, line 80 (or\nForm IT-203, line 70). If you paid additional amounts since you\nfiled your original return, include these payments on line 76. If\nyou did not pay the entire balance due shown on your original\nreturn, enter the actual amount you have paid. Do not include\npayments of interest or penalties.",
            ),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_5.field_22",
    type="money",
    mode="calculated",
    provides="amended_total_payments",
)
def page_5_amended_total_payments(context):
    src = embedded("77 Total payments (add lines 63 through 76)")
    line_63 = field(
        context,
        "ny.source_documents.it201x_2025_fill_in.page_5.field_4",
        type="money",
        blank="zero",
    )
    line_64 = field(
        context,
        "ny.source_documents.it201x_2025_fill_in.page_5.field_5",
        type="money",
        blank="zero",
    )
    line_65 = field(
        context,
        "ny.source_documents.it201x_2025_fill_in.page_5.field_7",
        type="money",
        blank="zero",
    )
    line_66 = field(
        context,
        "ny.source_documents.it201x_2025_fill_in.page_5.field_8",
        type="money",
        blank="zero",
    )
    line_67 = field(
        context,
        "ny.source_documents.it201x_2025_fill_in.page_5.field_9",
        type="money",
        blank="zero",
    )
    line_68 = field(
        context,
        "ny.source_documents.it201x_2025_fill_in.page_5.field_10",
        type="money",
        blank="zero",
    )
    line_69 = field(
        context,
        "ny.source_documents.it201x_2025_fill_in.page_5.field_11",
        type="money",
        blank="zero",
    )
    line_69a = field(
        context,
        "ny.source_documents.it201x_2025_fill_in.page_5.field_12",
        type="money",
        blank="zero",
    )
    line_70 = field(
        context,
        "ny.source_documents.it201x_2025_fill_in.page_5.field_14",
        type="money",
        blank="zero",
    )
    line_70a = field(
        context,
        "ny.source_documents.it201x_2025_fill_in.page_5.field_15",
        type="money",
        blank="zero",
    )
    line_71 = field(
        context,
        "ny.source_documents.it201x_2025_fill_in.page_5.field_16",
        type="money",
        blank="zero",
    )
    line_72 = field(
        context,
        "ny.source_documents.it201x_2025_fill_in.page_5.field_17",
        type="money",
        blank="zero",
    )
    line_73 = field(
        context,
        "ny.source_documents.it201x_2025_fill_in.page_5.field_18",
        type="money",
        blank="zero",
    )
    line_74 = field(
        context,
        "ny.source_documents.it201x_2025_fill_in.page_5.field_19",
        type="money",
        blank="zero",
    )
    line_75 = field(
        context,
        "ny.source_documents.it201x_2025_fill_in.page_5.field_20",
        type="money",
        blank="zero",
    )
    line_76 = field(
        context,
        "ny.source_documents.it201x_2025_fill_in.page_5.field_21",
        type="money",
        blank="zero",
    )

    total = (
        line_63
        + line_64
        + line_65
        + line_66
        + line_67
        + line_68
        + line_69
        + line_69a
        + line_70
        + line_70a
        + line_71
        + line_72
        + line_73
        + line_74
        + line_75
        + line_76
    )
    return value(total, evidence=[src])

@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_5.field_23",
    type="money",
    mode="user_entry",
)
def page_5_overpayment_on_original_return_or_adjusted(context):
    val = fact(
        context,
        "overpayment_on_original_return_or_adjusted",
        type="money",
        label="78 Overpayment, if any, as shown on original return or previously adjusted by NY State (see instr.)",
    )
    return value(
        val,
        evidence=[
            embedded("78 Overpayment, if any, as shown on original return or previously adjusted by NY State (see instr.) 78"),
            instruction(
                "ny.source_documents.it201xi_2025.section_0012",
                "Enter the amount from your original Form IT-201, line 77 (or\nForm IT-203, line 67). If the Tax Department previously adjusted\nthe overpayment you claimed on your original return, then enter\nthe adjusted overpayment on this line. Do not include interest\nyou received on any refund.",
            ),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_5.field_24",
    type="money",
    mode="user_entry",
)
def page_5_original_return_line_79_amount(context):
    val = fact(
        context,
        "original_return_line_79_amount",
        type="money",
        label="78a Amount from original Form IT-201, line 79 (see instructions)",
    )
    return value(
        val,
        evidence=[
            embedded("78a Amount from original Form IT-201, line 79 (see instructions) 78a"),
            instruction(
                "ny.source_documents.it201xi_2025.section_0013",
                "If you filed Form IT-203, enter the amount from Form IT-203,\nline 69.",
            ),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_5.field_25",
    type="money",
    mode="calculated",
    provides="total_payments_less_overpayment",
)
def page_5_total_payments_less_overpayment(context):
    src = embedded("79 Subtract line 78 from line 77........................................................................................................ 79")
    line_77 = field(
        context,
        "ny.source_documents.it201x_2025_fill_in.page_5.field_22",
        type="money",
    )
    if line_77 is None:
        return no_value(evidence=[src])
    line_78 = field(
        context,
        "ny.source_documents.it201x_2025_fill_in.page_5.field_23",
        type="money",
        blank="zero",
    )
    return value(line_77 - line_78, evidence=[src])

@field_rule(target='ny.source_documents.it201x_2025_fill_in.page_5.field_26', type='choice', mode='choice')
def page_5_refund_choice_direct_deposit(context):
    selected = choice(context, 'refund_choice', label='Mark one refund choice: direct deposit (fill in lines 82 through 82c)', options={'direct_deposit': 'Direct deposit', 'paper_check': 'Paper check'})
    evidence_list = [embedded('Mark one refund choice: direct deposit (fill through in lines 82c) 82 - or - paper check 80 .00\nAmount you owe'), instruction('ny.source_documents.it201xi_2025.section_0014', 'Mark an X in one box to indicate your choice.')]
    if selected == 'direct_deposit':
        return value('direct_deposit', evidence=[embedded('Mark one refund choice: direct deposit (fill through in lines 82c) 82 - or - paper check 80 .00\nAmount you owe'), instruction('ny.source_documents.it201xi_2025.section_0014', 'Mark an X in one box to indicate your choice.')])
    return no_value(evidence=[embedded('Mark one refund choice: direct deposit (fill through in lines 82c) 82 - or - paper check 80 .00\nAmount you owe'), instruction('ny.source_documents.it201xi_2025.section_0014', 'Mark an X in one box to indicate your choice.')])

@field_rule(target='ny.source_documents.it201x_2025_fill_in.page_5.field_27', type='choice', mode='choice')
def page_5_refund_choice_paper_check(context):
    selected = choice(context, 'refund_choice', label='Mark one refund choice: - or - paper check', options={'direct_deposit': 'Direct deposit', 'paper_check': 'Paper check'})
    evidence_list = [embedded('Mark one refund choice: direct deposit (fill through in lines 82c) 82 - or - paper check 80 .00\nAmount you owe'), instruction('ny.source_documents.it201xi_2025.section_0014', 'Mark an X in one box to indicate your choice.')]
    if selected == 'paper_check':
        return value('paper_check', evidence=[embedded('Mark one refund choice: direct deposit (fill through in lines 82c) 82 - or - paper check 80 .00\nAmount you owe'), instruction('ny.source_documents.it201xi_2025.section_0014', 'Mark an X in one box to indicate your choice.')])
    return no_value(evidence=[embedded('Mark one refund choice: direct deposit (fill through in lines 82c) 82 - or - paper check 80 .00\nAmount you owe'), instruction('ny.source_documents.it201xi_2025.section_0014', 'Mark an X in one box to indicate your choice.')])

@field_rule(target='ny.source_documents.it201x_2025_fill_in.page_5.field_28', type='money', mode='calculated', provides='refund_amount')
def page_5_refund_amount(context):
    src = instruction('ny.source_documents.it201xi_2025.section_0014', 'If line 79 is more than line 62, subtract line 62 from line 79;\nthis is your refund amount.')
    line_79 = field(context, 'ny.source_documents.it201x_2025_fill_in.page_5.field_25', type='money')
    line_62 = field(context, 'ny.source_documents.it201x_2025_fill_in.page_5.field_3', type='money')
    if line_79 is None or line_62 is None:
        return no_value(evidence=[src])
    if line_79 > line_62:
        return value(line_79 - line_62, evidence=[src])
    return no_value(evidence=[src])

@field_rule(target='ny.source_documents.it201x_2025_fill_in.page_5.field_29', type='money', mode='calculated', provides='amended_amount_you_owe')
def page_5_amended_amount_you_owe(context):
    src = embedded('81 If line 79 is less than line 62, subtract line 79 from line 62 (see instructions) 81 .00\nTo pay by electronic funds withdrawal, mark an X in the box and fill in lines 82 through 82d. If you pay by check or money\norder you must complete Form IT-201-V and mail it with your return.\nAccount information')
    line_79 = field(context, 'ny.source_documents.it201x_2025_fill_in.page_5.field_25', type='money')
    line_62 = field(context, 'ny.source_documents.it201x_2025_fill_in.page_5.field_3', type='money')
    if line_79 is None or line_62 is None:
        return no_value(evidence=[src])
    if line_79 < line_62:
        return value(line_62 - line_79, evidence=[src])
    return no_value(evidence=[src])

@field_rule(target='ny.source_documents.it201x_2025_fill_in.page_5.field_30', type='boolean', mode='user_entry')
def page_5_pay_by_electronic_funds_withdrawal(context):
    val = fact(context, 'pay_by_electronic_funds_withdrawal', type='boolean', label='To pay by electronic funds withdrawal, mark an X in the box and fill in lines 82 through 82d.')
    return value(val, evidence=[embedded('To pay by electronic funds withdrawal, mark an X in the box and fill in lines 82 through 82d. If you pay by check or money\norder you must complete Form IT-201-V and mail it with your return.\nAccount information'), instruction('ny.source_documents.it201xi_2025.section_0015', 'If you choose to have your payment withdrawn directly from your\nbank account (paying by electronic funds withdrawal), complete\nthe following:\n1. Mark an X in the box.')])

@field_rule(target='ny.source_documents.it201x_2025_fill_in.page_5.field_31', type='boolean', mode='user_entry')
def page_5_funds_from_or_to_account_outside_us(context):
    val = fact(context, 'funds_from_or_to_account_outside_us', type='boolean', label='If the funds for your payment (or refund) would come from (or go to) an account outside the U.S., mark an X in this box (see instructions)')
    return value(val, evidence=[embedded('If the funds for your payment (or refund) would come from (or go to) an account outside the U.S.,'), embedded('mark an X in this box (see instructions)'), instruction('ny.source_documents.it201xi_2025.section_0016', 'If you marked the box that indicates your payment (or refund)\nwould come from (or go to) an account outside the U.S.,\nstop. Do not complete lines 82a, 82b, or 82c.')])

@field_rule(target='ny.source_documents.it201x_2025_fill_in.page_5.field_32', type='choice', mode='choice')
def page_5_bank_account_type_personal_checking(context):
    selected = choice(context, 'bank_account_type', label='Account type', options={'business_checking': 'Business checking', 'business_savings': 'Business savings', 'personal_checking': 'Personal checking', 'personal_savings': 'Personal savings'})
    evidence_list = [embedded('82a Account type:'), embedded('Personal checking'), instruction('ny.source_documents.it201xi_2025.section_0016', 'On line 82a, mark an X in the box for the type of account.')]
    if selected == 'personal_checking':
        return value('personal_checking', evidence=[embedded('82a Account type:'), embedded('Personal checking'), instruction('ny.source_documents.it201xi_2025.section_0016', 'On line 82a, mark an X in the box for the type of account.')])
    return no_value(evidence=[embedded('82a Account type:'), embedded('Personal checking'), instruction('ny.source_documents.it201xi_2025.section_0016', 'On line 82a, mark an X in the box for the type of account.')])

@field_rule(target='ny.source_documents.it201x_2025_fill_in.page_5.field_33', type='choice', mode='choice')
def page_5_bank_account_type_personal_savings(context):
    selected = choice(context, 'bank_account_type', label='Account type', options={'business_checking': 'Business checking', 'business_savings': 'Business savings', 'personal_checking': 'Personal checking', 'personal_savings': 'Personal savings'})
    evidence_list = [embedded('82a Account type:'), embedded('Personal savings - or -'), instruction('ny.source_documents.it201xi_2025.section_0016', 'On line 82a, mark an X in the box for the type of account.')]
    if selected == 'personal_savings':
        return value('personal_savings', evidence=[embedded('82a Account type:'), embedded('Personal savings - or -'), instruction('ny.source_documents.it201xi_2025.section_0016', 'On line 82a, mark an X in the box for the type of account.')])
    return no_value(evidence=[embedded('82a Account type:'), embedded('Personal savings - or -'), instruction('ny.source_documents.it201xi_2025.section_0016', 'On line 82a, mark an X in the box for the type of account.')])

@field_rule(target='ny.source_documents.it201x_2025_fill_in.page_5.field_34', type='choice', mode='choice')
def page_5_bank_account_type_business_checking(context):
    selected = choice(context, 'bank_account_type', label='Account type', options={'business_checking': 'Business checking', 'business_savings': 'Business savings', 'personal_checking': 'Personal checking', 'personal_savings': 'Personal savings'})
    evidence_list = [embedded('82a Account type:'), embedded('Business checking'), instruction('ny.source_documents.it201xi_2025.section_0016', 'On line 82a, mark an X in the box for the type of account.')]
    if selected == 'business_checking':
        return value('business_checking', evidence=[embedded('82a Account type:'), embedded('Business checking'), instruction('ny.source_documents.it201xi_2025.section_0016', 'On line 82a, mark an X in the box for the type of account.')])
    return no_value(evidence=[embedded('82a Account type:'), embedded('Business checking'), instruction('ny.source_documents.it201xi_2025.section_0016', 'On line 82a, mark an X in the box for the type of account.')])

@field_rule(target='ny.source_documents.it201x_2025_fill_in.page_5.field_35', type='choice', mode='choice')
def page_5_bank_account_type_business_savings(context):
    selected = choice(context, 'bank_account_type', label='Account type', options={'business_checking': 'Business checking', 'business_savings': 'Business savings', 'personal_checking': 'Personal checking', 'personal_savings': 'Personal savings'})
    evidence_list = [embedded('82a Account type:'), embedded('Business savings'), instruction('ny.source_documents.it201xi_2025.section_0016', 'On line 82a, mark an X in the box for the type of account.')]
    if selected == 'business_savings':
        return value('business_savings', evidence=[embedded('82a Account type:'), embedded('Business savings'), instruction('ny.source_documents.it201xi_2025.section_0016', 'On line 82a, mark an X in the box for the type of account.')])
    return no_value(evidence=[embedded('82a Account type:'), embedded('Business savings'), instruction('ny.source_documents.it201xi_2025.section_0016', 'On line 82a, mark an X in the box for the type of account.')])

@field_rule(target='ny.source_documents.it201x_2025_fill_in.page_5.field_36', type='text', mode='user_entry')
def page_5_bank_routing_number(context):
    val = fact(context, 'bank_routing_number', type='text', label='82b Routing number')
    return value(val, evidence=[embedded('82b Routing number'), instruction('ny.source_documents.it201xi_2025.section_0016', 'On line 82b, enter your bank’s 9-digit routing number (refer to\nyour check or contact your bank).')])

@field_rule(target='ny.source_documents.it201x_2025_fill_in.page_5.field_37', type='text', mode='user_entry')
def page_5_bank_account_number(context):
    val = fact(context, 'bank_account_number', type='text', label='82c Account number')
    return value(val, evidence=[embedded('82c Account number'), instruction('ny.source_documents.it201xi_2025.section_0016', 'On line 82c, enter your account number.')])

@field_rule(target='ny.source_documents.it201x_2025_fill_in.page_5.field_38', type='date', mode='user_entry')
def page_5_electronic_funds_withdrawal_date(context):
    val = fact(context, 'electronic_funds_withdrawal_date', type='date', label='82d Electronic funds withdrawal (see instructions) Date')
    return value(val, evidence=[embedded('82d Electronic funds withdrawal (see instructions)'), embedded('Date'), instruction('ny.source_documents.it201xi_2025.section_0017', 'Enter the date you want the Tax Department to make an\nelectronic funds withdrawal from your bank account and the\namount from line 81 you want electronically withdrawn.')])

@field_rule(target='ny.source_documents.it201x_2025_fill_in.page_5.field_39', type='money', mode='user_entry')
def page_5_electronic_funds_withdrawal_amount(context):
    val = fact(context, 'electronic_funds_withdrawal_amount', type='money', label='82d Electronic funds withdrawal (see instructions) Amount')
    return value(val, evidence=[embedded('82d Electronic funds withdrawal (see instructions)'), embedded('Amount'), instruction('ny.source_documents.it201xi_2025.section_0017', 'Enter the date you want the Tax Department to make an\nelectronic funds withdrawal from your bank account and the\namount from line 81 you want electronically withdrawn.')])

@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_6.field_1",
    type="text",
    mode="copied",
)
def page_6_taxpayer_ssn(context):
    val = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your Social Security number",
    )
    return value(
        val,
        evidence=[
            embedded("Your Social Security number")
        ],
    )

@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_6.field_2",
    type="boolean",
    mode="user_entry",
)
def page_6_amendment_reason_federal_audit_change(context):
    val = fact(
        context,
        "amendment_reason_federal_audit_change",
        type="boolean",
        label="83a Federal audit change (complete lines 84 through 91 below)",
    )
    return value(
        val,
        evidence=[
            embedded("83a Federal audit change (complete lines 84 through 91 below)"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_6.field_3",
    type="boolean",
    mode="user_entry",
)
def page_6_amendment_reason_worthless_stock_securities(context):
    val = fact(
        context,
        "amendment_reason_worthless_stock_securities",
        type="boolean",
        label="83b Worthless stock/securities",
    )
    return value(
        val,
        evidence=[
            embedded("83b Worthless stock/securities"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_6.field_4",
    type="boolean",
    mode="user_entry",
)
def page_6_amendment_reason_claim_of_right(context):
    val = fact(
        context,
        "amendment_reason_claim_of_right",
        type="boolean",
        label="83c Claim of right",
    )
    return value(
        val,
        evidence=[
            embedded("83c Claim of right"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_6.field_5",
    type="boolean",
    mode="user_entry",
)
def page_6_amendment_reason_wages(context):
    val = fact(
        context,
        "amendment_reason_wages",
        type="boolean",
        label="83d Wages",
    )
    return value(
        val,
        evidence=[
            embedded("83d Wages"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_6.field_6",
    type="boolean",
    mode="user_entry",
)
def page_6_amendment_reason_military(context):
    val = fact(
        context,
        "amendment_reason_military",
        type="boolean",
        label="83e Military",
    )
    return value(
        val,
        evidence=[
            embedded("83e Military"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_6.field_7",
    type="boolean",
    mode="user_entry",
)
def page_6_amendment_reason_court_ruling(context):
    val = fact(
        context,
        "amendment_reason_court_ruling",
        type="boolean",
        label="83f Court ruling",
    )
    return value(
        val,
        evidence=[
            embedded("83f Court ruling"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_6.field_8",
    type="boolean",
    mode="user_entry",
)
def page_6_amendment_reason_workers_compensation(context):
    val = fact(
        context,
        "amendment_reason_workers_compensation",
        type="boolean",
        label="83g Workers’ compensation",
    )
    return value(
        val,
        evidence=[
            embedded("83g Workers’ compensation"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_6.field_9",
    type="boolean",
    mode="user_entry",
)
def page_6_amendment_reason_treaties_visa(context):
    val = fact(
        context,
        "amendment_reason_treaties_visa",
        type="boolean",
        label="83h Treaties/visa",
    )
    return value(
        val,
        evidence=[
            embedded("83h Treaties/visa"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_6.field_10",
    type="boolean",
    mode="user_entry",
)
def page_6_amendment_reason_tax_shelter_transaction(context):
    val = fact(
        context,
        "amendment_reason_tax_shelter_transaction",
        type="boolean",
        label="83i Tax shelter transaction",
    )
    return value(
        val,
        evidence=[
            embedded("83i Tax shelter transaction"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_6.field_11",
    type="boolean",
    mode="user_entry",
)
def page_6_amendment_reason_credit_claim(context):
    val = fact(
        context,
        "amendment_reason_credit_claim",
        type="boolean",
        label="83j Credit claim",
    )
    return value(
        val,
        evidence=[
            embedded("83j Credit claim"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_6.field_12",
    type="boolean",
    mode="user_entry",
)
def page_6_amendment_reason_protective_claim(context):
    val = fact(
        context,
        "amendment_reason_protective_claim",
        type="boolean",
        label="83k Protective claim (see instructions)",
    )
    return value(
        val,
        evidence=[
            embedded("83k Protective claim (see instructions)"),
            instruction(
                "ny.source_documents.it201xi_2025.section_0018",
                "A protective claim is a refund claim that is based on any\nunresolved issue that involves the Tax Department or another\ntaxing jurisdiction that may affect your New York taxes.",
            ),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_6.field_13",
    type="boolean",
    mode="user_entry",
)
def page_6_amendment_reason_net_operating_loss(context):
    val = fact(
        context,
        "amendment_reason_net_operating_loss",
        type="boolean",
        label="83l Net operating loss (see instructions). Mark an X in the box",
    )
    return value(
        val,
        evidence=[
            embedded("83l Net operating loss (see instructions). Mark an X in the box"),
            instruction(
                "ny.source_documents.it201xi_2025.section_0019",
                "If you marked the Net operating loss box, you must enter the\nyear of the loss on line 83l and enter code N3 at item G on the\nfront of your Form IT-201-X.",
            ),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_6.field_14",
    type="text",
    mode="user_entry",
)
def page_6_amendment_net_operating_loss_year(context):
    val = fact(
        context,
        "amendment_net_operating_loss_year",
        type="text",
        label="and enter the year of the loss",
    )
    return value(
        val,
        evidence=[
            embedded("and enter the year of the loss"),
            instruction(
                "ny.source_documents.it201xi_2025.section_0019",
                "If you marked the Net operating loss box, you must enter the\nyear of the loss on line 83l and enter code N3 at item G on the\nfront of your Form IT-201-X.",
            ),
        ],
    )

@field_rule(target='ny.source_documents.it201x_2025_fill_in.page_6.field_15', type='boolean', mode='user_entry')
def page_6_amendment_reason_report_ssn(context):
    val = fact(context, 'amendment_reason_report_ssn', type='boolean', label='83m Report Social Security number (SSN)')
    return value(val, evidence=[embedded('83m Report Social Security number (SSN)'), instruction('ny.source_documents.it201xi_2025.section_0020', 'If you filed your original return using either an individual\ntaxpayer identification number (ITIN) or a New York State\ntemporary identification number (with a TF prefix) and now have\na Social Security number (SSN), then mark the box, enter the\nidentification number used on your original return, and enter the\ndate when the SSN was issued.')])

@field_rule(target='ny.source_documents.it201x_2025_fill_in.page_6.field_16', type='text', mode='user_entry')
def page_6_amendment_prior_identification_number(context):
    val = fact(context, 'amendment_prior_identification_number', type='text', label='Prior identification number')
    return value(val, evidence=[embedded('Prior identification number'), instruction('ny.source_documents.it201xi_2025.section_0020', 'If you filed your original return using either an individual\ntaxpayer identification number (ITIN) or a New York State\ntemporary identification number (with a TF prefix) and now have\na Social Security number (SSN), then mark the box, enter the\nidentification number used on your original return, and enter the\ndate when the SSN was issued.')])

@field_rule(target='ny.source_documents.it201x_2025_fill_in.page_6.field_17', type='date', mode='user_entry')
def page_6_amendment_ssn_issue_date(context):
    val = fact(context, 'amendment_ssn_issue_date', type='date', label='Date SSN was issued')
    return value(val, evidence=[embedded('Date SSN was issued'), instruction('ny.source_documents.it201xi_2025.section_0020', 'If you filed your original return using either an individual\ntaxpayer identification number (ITIN) or a New York State\ntemporary identification number (with a TF prefix) and now have\na Social Security number (SSN), then mark the box, enter the\nidentification number used on your original return, and enter the\ndate when the SSN was issued.')])

@field_rule(target='ny.source_documents.it201x_2025_fill_in.page_6.field_18', type='boolean', mode='user_entry')
def page_6_amendment_reason_other(context):
    val = fact(context, 'amendment_reason_other', type='boolean', label='83n Other. Mark an X in the box')
    return value(val, evidence=[embedded('83n Other. Mark an X in the box and explain:'), instruction('ny.source_documents.it201xi_2025.section_0021', 'If you marked the Other box, include an explanation of the\nchange on the explanation line on line 83n (for example, you are\nchanging your New York State dependent exemption amount).')])

@field_rule(target='ny.source_documents.it201x_2025_fill_in.page_6.field_19', type='text', mode='user_entry')
def page_6_amendment_reason_other_explanation(context):
    val = fact(context, 'amendment_reason_other_explanation', type='text', label='and explain:')
    return value(val, evidence=[embedded('and explain:'), instruction('ny.source_documents.it201xi_2025.section_0021', 'If you marked the Other box, include an explanation of the\nchange on the explanation line on line 83n (for example, you are\nchanging your New York State dependent exemption amount).')])

@field_rule(target='ny.source_documents.it201x_2025_fill_in.page_6.field_20', type='choice', mode='choice')
def page_6_amendment_entity_type_partnership(context):
    entity_type = choice(context, 'amendment_entity_type', label='Adjustment entity type', options={'partnership': 'Partnership', 's_corporation': 'S corporation'})
    evidence_list = [embedded('gain, loss or deduction, provide the following information: Partnership S corporation'), instruction('ny.source_documents.it201xi_2025.section_0022', 'If you marked a box on line 83o, enter the partnership’s or\nS corporation’s name, identifying number, principal business\nactivity, and address.')]
    if entity_type == 'partnership':
        return value('partnership', evidence=[embedded('gain, loss or deduction, provide the following information: Partnership S corporation'), instruction('ny.source_documents.it201xi_2025.section_0022', 'If you marked a box on line 83o, enter the partnership’s or\nS corporation’s name, identifying number, principal business\nactivity, and address.')])
    return no_value(evidence=[embedded('gain, loss or deduction, provide the following information: Partnership S corporation'), instruction('ny.source_documents.it201xi_2025.section_0022', 'If you marked a box on line 83o, enter the partnership’s or\nS corporation’s name, identifying number, principal business\nactivity, and address.')])

@field_rule(target='ny.source_documents.it201x_2025_fill_in.page_6.field_21', type='choice', mode='choice')
def page_6_amendment_entity_type_s_corporation(context):
    entity_type = choice(context, 'amendment_entity_type', label='Adjustment entity type', options={'partnership': 'Partnership', 's_corporation': 'S corporation'})
    evidence_list = [embedded('gain, loss or deduction, provide the following information: Partnership S corporation'), instruction('ny.source_documents.it201xi_2025.section_0022', 'If you marked a box on line 83o, enter the partnership’s or\nS corporation’s name, identifying number, principal business\nactivity, and address.')]
    if entity_type == 's_corporation':
        return value('s_corporation', evidence=[embedded('gain, loss or deduction, provide the following information: Partnership S corporation'), instruction('ny.source_documents.it201xi_2025.section_0022', 'If you marked a box on line 83o, enter the partnership’s or\nS corporation’s name, identifying number, principal business\nactivity, and address.')])
    return no_value(evidence=[embedded('gain, loss or deduction, provide the following information: Partnership S corporation'), instruction('ny.source_documents.it201xi_2025.section_0022', 'If you marked a box on line 83o, enter the partnership’s or\nS corporation’s name, identifying number, principal business\nactivity, and address.')])

@field_rule(target='ny.source_documents.it201x_2025_fill_in.page_6.field_22', type='text', mode='user_entry')
def page_6_amendment_entity_name(context):
    val = fact(context, 'amendment_entity_name', type='text', label='Name of partnership or S corporation')
    return value(val, evidence=[embedded('Name of partnership or S corporation'), instruction('ny.source_documents.it201xi_2025.section_0022', 'If you marked a box on line 83o, enter the partnership’s or\nS corporation’s name, identifying number, principal business\nactivity, and address.')])

@field_rule(target='ny.source_documents.it201x_2025_fill_in.page_6.field_23', type='text', mode='user_entry')
def page_6_amendment_entity_identifying_number(context):
    val = fact(context, 'amendment_entity_identifying_number', type='text', label='Identifying number')
    return value(val, evidence=[embedded('Identifying number'), instruction('ny.source_documents.it201xi_2025.section_0022', 'If you marked a box on line 83o, enter the partnership’s or\nS corporation’s name, identifying number, principal business\nactivity, and address.')])

@field_rule(target='ny.source_documents.it201x_2025_fill_in.page_6.field_24', type='text', mode='user_entry')
def page_6_amendment_entity_principal_business_activity(context):
    val = fact(context, 'amendment_entity_principal_business_activity', type='text', label='Principal business activity')
    return value(val, evidence=[embedded('Principal business activity'), instruction('ny.source_documents.it201xi_2025.section_0022', 'If you marked a box on line 83o, enter the partnership’s or\nS corporation’s name, identifying number, principal business\nactivity, and address.')])

@field_rule(target='ny.source_documents.it201x_2025_fill_in.page_6.field_25', type='text', mode='user_entry')
def page_6_amendment_entity_address(context):
    val = fact(context, 'amendment_entity_address', type='text', label='Address of partnership or S corporation')
    return value(val, evidence=[embedded('Address of partnership or S corporation'), instruction('ny.source_documents.it201xi_2025.section_0022', 'If you marked a box on line 83o, enter the partnership’s or\nS corporation’s name, identifying number, principal business\nactivity, and address.')])

@field_rule(target='ny.source_documents.it201x_2025_fill_in.page_6.field_26', type='date', mode='user_entry')
def page_6_final_federal_determination_date(context):
    val = fact(context, 'final_federal_determination_date', type='date', label='84 Enter the date (mmddyyyy) of the final federal determination')
    return value(val, evidence=[embedded('84 Enter the date (mmddyyyy) of the'), embedded('final federal determination'), instruction('ny.source_documents.it201xi_2025.section_0023', 'If you marked the line 83a box and are reporting changes\nmade by the IRS, complete lines 84 through 91 by entering\nthe information requested as it appears on your final federal\nreport of examination changes. Use a minus sign to show any\ndecreases.')])

@field_rule(target='ny.source_documents.it201x_2025_fill_in.page_6.field_27', type='choice', mode='choice')
def page_6_concede_federal_audit_changes_yes(context):
    selected = choice(context, 'concede_federal_audit_changes', label='Do you concede the federal audit changes?', options={'no': 'No', 'yes': 'Yes'})
    evidence_list = [embedded('85 Do you concede the federal audit'), embedded('Yes'), instruction('ny.source_documents.it201xi_2025.section_0023', 'If you marked the line 83a box and are reporting changes\nmade by the IRS, complete lines 84 through 91 by entering\nthe information requested as it appears on your final federal\nreport of examination changes. Use a minus sign to show any\ndecreases.')]
    if selected == 'yes':
        return value('yes', evidence=[embedded('85 Do you concede the federal audit'), embedded('Yes'), instruction('ny.source_documents.it201xi_2025.section_0023', 'If you marked the line 83a box and are reporting changes\nmade by the IRS, complete lines 84 through 91 by entering\nthe information requested as it appears on your final federal\nreport of examination changes. Use a minus sign to show any\ndecreases.')])
    return no_value(evidence=[embedded('85 Do you concede the federal audit'), embedded('Yes'), instruction('ny.source_documents.it201xi_2025.section_0023', 'If you marked the line 83a box and are reporting changes\nmade by the IRS, complete lines 84 through 91 by entering\nthe information requested as it appears on your final federal\nreport of examination changes. Use a minus sign to show any\ndecreases.')])

@field_rule(target='ny.source_documents.it201x_2025_fill_in.page_6.field_28', type='choice', mode='choice')
def page_6_concede_federal_audit_changes_no(context):
    selected = choice(context, 'concede_federal_audit_changes', label='Do you concede the federal audit changes?', options={'no': 'No', 'yes': 'Yes'})
    evidence_list = [embedded('85 Do you concede the federal audit'), embedded('No'), instruction('ny.source_documents.it201xi_2025.section_0023', 'If you marked the line 83a box and are reporting changes\nmade by the IRS, complete lines 84 through 91 by entering\nthe information requested as it appears on your final federal\nreport of examination changes. Use a minus sign to show any\ndecreases.')]
    if selected == 'no':
        return value('no', evidence=[embedded('85 Do you concede the federal audit'), embedded('No'), instruction('ny.source_documents.it201xi_2025.section_0023', 'If you marked the line 83a box and are reporting changes\nmade by the IRS, complete lines 84 through 91 by entering\nthe information requested as it appears on your final federal\nreport of examination changes. Use a minus sign to show any\ndecreases.')])
    return no_value(evidence=[embedded('85 Do you concede the federal audit'), embedded('No'), instruction('ny.source_documents.it201xi_2025.section_0023', 'If you marked the line 83a box and are reporting changes\nmade by the IRS, complete lines 84 through 91 by entering\nthe information requested as it appears on your final federal\nreport of examination changes. Use a minus sign to show any\ndecreases.')])

@field_rule(target='ny.source_documents.it201x_2025_fill_in.page_6.field_29', type='text', mode='user_entry')
def page_6_concede_federal_audit_changes_explanation_line_1(context):
    val = fact(context, 'concede_federal_audit_changes_explanation.line_1', type='text', label='85 Do you concede the federal audit changes (If No, explain below.) (Explain)')
    return value(val, evidence=[embedded('(Explain)'), instruction('ny.source_documents.it201xi_2025.section_0023', 'If you marked the line 83a box and are reporting changes\nmade by the IRS, complete lines 84 through 91 by entering\nthe information requested as it appears on your final federal\nreport of examination changes. Use a minus sign to show any\ndecreases.')])

@field_rule(target='ny.source_documents.it201x_2025_fill_in.page_6.field_30', type='text', mode='user_entry')
def page_6_concede_federal_audit_changes_explanation_line_2(context):
    val = fact(context, 'concede_federal_audit_changes_explanation.line_2', type='text', label='85 Do you concede the federal audit changes (If No, explain below.) (Explain)')
    return value(val, evidence=[embedded('85 Do you concede the federal audit'), embedded('changes (If No, explain below.).........'), embedded('(Explain)'), instruction('ny.source_documents.it201xi_2025.section_0023', 'If you marked the line 83a box and are reporting changes\nmade by the IRS, complete lines 84 through 91 by entering\nthe information requested as it appears on your final federal\nreport of examination changes. Use a minus sign to show any\ndecreases.')])

@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_6.field_31",
    type="text",
    mode="user_entry",
)
def page_6_federal_change_description_a(context):
    val = fact(
        context,
        "federal_change_description.change_a",
        type="text",
        label="86 List federal changes 86a",
    )
    return value(
        val,
        evidence=[
            embedded("86 List federal changes"),
            instruction(
                "ny.source_documents.it201xi_2025.section_0023",
                "If you marked the line 83a box and are reporting changes\nmade by the IRS, complete lines 84 through 91 by entering\nthe information requested as it appears on your final federal\nreport of examination changes. Use a minus sign to show any\ndecreases.",
            ),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_6.field_32",
    type="money",
    mode="user_entry",
)
def page_6_federal_change_amount_a(context):
    val = fact(
        context,
        "federal_change_amount.change_a",
        type="money",
        label="86a",
    )
    return value(
        val,
        evidence=[
            embedded("86a 86a .00"),
            instruction(
                "ny.source_documents.it201xi_2025.section_0023",
                "If you marked the line 83a box and are reporting changes\nmade by the IRS, complete lines 84 through 91 by entering\nthe information requested as it appears on your final federal\nreport of examination changes. Use a minus sign to show any\ndecreases.",
            ),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_6.field_33",
    type="text",
    mode="user_entry",
)
def page_6_federal_change_description_b(context):
    val = fact(
        context,
        "federal_change_description.change_b",
        type="text",
        label="86 List federal changes 86b",
    )
    return value(
        val,
        evidence=[
            embedded("86 List federal changes"),
            instruction(
                "ny.source_documents.it201xi_2025.section_0023",
                "If you marked the line 83a box and are reporting changes\nmade by the IRS, complete lines 84 through 91 by entering\nthe information requested as it appears on your final federal\nreport of examination changes. Use a minus sign to show any\ndecreases.",
            ),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_6.field_34",
    type="money",
    mode="user_entry",
)
def page_6_federal_change_amount_b(context):
    val = fact(
        context,
        "federal_change_amount.change_b",
        type="money",
        label="86b",
    )
    return value(
        val,
        evidence=[
            embedded("86b 86b .00"),
            instruction(
                "ny.source_documents.it201xi_2025.section_0023",
                "If you marked the line 83a box and are reporting changes\nmade by the IRS, complete lines 84 through 91 by entering\nthe information requested as it appears on your final federal\nreport of examination changes. Use a minus sign to show any\ndecreases.",
            ),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_6.field_35",
    type="text",
    mode="user_entry",
)
def page_6_federal_change_description_c(context):
    val = fact(
        context,
        "federal_change_description.change_c",
        type="text",
        label="86 List federal changes 86c",
    )
    return value(
        val,
        evidence=[
            embedded("86 List federal changes"),
            instruction(
                "ny.source_documents.it201xi_2025.section_0023",
                "If you marked the line 83a box and are reporting changes\nmade by the IRS, complete lines 84 through 91 by entering\nthe information requested as it appears on your final federal\nreport of examination changes. Use a minus sign to show any\ndecreases.",
            ),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_6.field_36",
    type="money",
    mode="user_entry",
)
def page_6_federal_change_amount_c(context):
    val = fact(
        context,
        "federal_change_amount.change_c",
        type="money",
        label="86c",
    )
    return value(
        val,
        evidence=[
            embedded("86c 86c .00"),
            instruction(
                "ny.source_documents.it201xi_2025.section_0023",
                "If you marked the line 83a box and are reporting changes\nmade by the IRS, complete lines 84 through 91 by entering\nthe information requested as it appears on your final federal\nreport of examination changes. Use a minus sign to show any\ndecreases.",
            ),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_6.field_37",
    type="text",
    mode="user_entry",
)
def page_6_federal_change_description_d(context):
    val = fact(
        context,
        "federal_change_description.change_d",
        type="text",
        label="86 List federal changes 86d",
    )
    return value(
        val,
        evidence=[
            embedded("86 List federal changes"),
            instruction(
                "ny.source_documents.it201xi_2025.section_0023",
                "If you marked the line 83a box and are reporting changes\nmade by the IRS, complete lines 84 through 91 by entering\nthe information requested as it appears on your final federal\nreport of examination changes. Use a minus sign to show any\ndecreases.",
            ),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_6.field_38",
    type="money",
    mode="user_entry",
)
def page_6_federal_change_amount_d(context):
    val = fact(
        context,
        "federal_change_amount.change_d",
        type="money",
        label="86d",
    )
    return value(
        val,
        evidence=[
            embedded("86d 86d .00"),
            instruction(
                "ny.source_documents.it201xi_2025.section_0023",
                "If you marked the line 83a box and are reporting changes\nmade by the IRS, complete lines 84 through 91 by entering\nthe information requested as it appears on your final federal\nreport of examination changes. Use a minus sign to show any\ndecreases.",
            ),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_6.field_39",
    type="text",
    mode="user_entry",
)
def page_6_federal_change_description_e(context):
    val = fact(
        context,
        "federal_change_description.change_e",
        type="text",
        label="86 List federal changes 86e",
    )
    return value(
        val,
        evidence=[
            embedded("86 List federal changes"),
            instruction(
                "ny.source_documents.it201xi_2025.section_0023",
                "If you marked the line 83a box and are reporting changes\nmade by the IRS, complete lines 84 through 91 by entering\nthe information requested as it appears on your final federal\nreport of examination changes. Use a minus sign to show any\ndecreases.",
            ),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_6.field_40",
    type="money",
    mode="user_entry",
)
def page_6_federal_change_amount_e(context):
    val = fact(
        context,
        "federal_change_amount.change_e",
        type="money",
        label="86e",
    )
    return value(
        val,
        evidence=[
            embedded("86e 86e .00"),
            instruction(
                "ny.source_documents.it201xi_2025.section_0023",
                "If you marked the line 83a box and are reporting changes\nmade by the IRS, complete lines 84 through 91 by entering\nthe information requested as it appears on your final federal\nreport of examination changes. Use a minus sign to show any\ndecreases.",
            ),
        ],
    )

@field_rule(target='ny.source_documents.it201x_2025_fill_in.page_6.field_41', type='money', mode='calculated', provides='net_federal_changes')
def page_6_net_federal_changes(context):
    src = embedded('87 Net federal changes (increase or decrease)')
    line_86a = field(context, 'ny.source_documents.it201x_2025_fill_in.page_6.field_32', type='money')
    line_86b = field(context, 'ny.source_documents.it201x_2025_fill_in.page_6.field_34', type='money')
    line_86c = field(context, 'ny.source_documents.it201x_2025_fill_in.page_6.field_36', type='money')
    line_86d = field(context, 'ny.source_documents.it201x_2025_fill_in.page_6.field_38', type='money')
    line_86e = field(context, 'ny.source_documents.it201x_2025_fill_in.page_6.field_40', type='money')
    if line_86a is None and line_86b is None and (line_86c is None) and (line_86d is None) and (line_86e is None):
        return no_value(evidence=[src])
    val_86a = field(context, 'ny.source_documents.it201x_2025_fill_in.page_6.field_32', type='money', blank='zero')
    val_86b = field(context, 'ny.source_documents.it201x_2025_fill_in.page_6.field_34', type='money', blank='zero')
    val_86c = field(context, 'ny.source_documents.it201x_2025_fill_in.page_6.field_36', type='money', blank='zero')
    val_86d = field(context, 'ny.source_documents.it201x_2025_fill_in.page_6.field_38', type='money', blank='zero')
    val_86e = field(context, 'ny.source_documents.it201x_2025_fill_in.page_6.field_40', type='money', blank='zero')
    total = val_86a + val_86b + val_86c + val_86d + val_86e
    return value(total, evidence=[src])

@field_rule(target='ny.source_documents.it201x_2025_fill_in.page_6.field_42', type='choice', mode='choice')
def page_6_federal_taxable_income_basis_per_return(context):
    selected = choice(context, 'federal_taxable_income_basis', label='Federal taxable income basis', options={'per_return': 'Per return', 'previously_adjusted': 'Previously adjusted'})
    evidence_list = [embedded('88 Federal taxable income (mark an X in one box)'), embedded('Per return')]
    if selected == 'per_return':
        return value('per_return', evidence=[embedded('88 Federal taxable income (mark an X in one box)'), embedded('Per return')])
    return no_value(evidence=[embedded('88 Federal taxable income (mark an X in one box)'), embedded('Per return')])

@field_rule(target='ny.source_documents.it201x_2025_fill_in.page_6.field_43', type='choice', mode='choice')
def page_6_federal_taxable_income_basis_previously_adjusted(context):
    selected = choice(context, 'federal_taxable_income_basis', label='Federal taxable income basis', options={'per_return': 'Per return', 'previously_adjusted': 'Previously adjusted'})
    evidence_list = [embedded('88 Federal taxable income (mark an X in one box)'), embedded('Previously adjusted')]
    if selected == 'previously_adjusted':
        return value('previously_adjusted', evidence=[embedded('88 Federal taxable income (mark an X in one box)'), embedded('Previously adjusted')])
    return no_value(evidence=[embedded('88 Federal taxable income (mark an X in one box)'), embedded('Previously adjusted')])

@field_rule(target='ny.source_documents.it201x_2025_fill_in.page_6.field_44', type='money', mode='user_entry')
def page_6_federal_taxable_income(context):
    val = fact(context, 'federal_taxable_income', type='money', label='88 Federal taxable income')
    return value(val, evidence=[embedded('88 Federal taxable income (mark an X in one box)'), instruction('ny.source_documents.it201xi_2025.section_0023', 'If you marked the line 83a box and are reporting changes\nmade by the IRS, complete lines 84 through 91 by entering\nthe information requested as it appears on your final federal\nreport of examination changes. Use a minus sign to show any\ndecreases.')])

@field_rule(target='ny.source_documents.it201x_2025_fill_in.page_6.field_45', type='money', mode='calculated', provides='corrected_federal_taxable_income')
def page_6_corrected_federal_taxable_income(context):
    src = embedded('89 Corrected federal taxable income')
    line_88 = field(context, 'ny.source_documents.it201x_2025_fill_in.page_6.field_44', type='money')
    if line_88 is None:
        return no_value(evidence=[src])
    line_87 = field(context, 'ny.source_documents.it201x_2025_fill_in.page_6.field_41', type='money', blank='zero')
    return value(line_88 + line_87, evidence=[src])

@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_6.field_46",
    type="boolean",
    mode="user_entry",
)
def page_6_federal_disallowed_earned_income_credit(context):
    val = fact(
        context,
        "federal_disallowed_earned_income_credit",
        type="boolean",
        label="90 Federal credits disallowed Earned income credit",
    )
    return value(
        val,
        evidence=[
            embedded("90 Federal credits disallowed"),
            embedded("Earned income credit"),
            instruction(
                "ny.source_documents.it201xi_2025.section_0023",
                "If you marked the line 83a box and are reporting changes\nmade by the IRS, complete lines 84 through 91 by entering\nthe information requested as it appears on your final federal\nreport of examination changes. Use a minus sign to show any\ndecreases.",
            ),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_6.field_47",
    type="money",
    mode="user_entry",
)
def page_6_federal_disallowed_earned_income_credit_amount(context):
    val = fact(
        context,
        "federal_disallowed_earned_income_credit_amount",
        type="money",
        label="90 Federal credits disallowed Earned income credit Amount disallowed",
    )
    return value(
        val,
        evidence=[
            embedded("90 Federal credits disallowed"),
            embedded("Earned income credit"),
            embedded("Amount disallowed"),
            instruction(
                "ny.source_documents.it201xi_2025.section_0023",
                "If you marked the line 83a box and are reporting changes\nmade by the IRS, complete lines 84 through 91 by entering\nthe information requested as it appears on your final federal\nreport of examination changes. Use a minus sign to show any\ndecreases.",
            ),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_6.field_48",
    type="boolean",
    mode="user_entry",
)
def page_6_federal_disallowed_child_care_credit(context):
    val = fact(
        context,
        "federal_disallowed_child_care_credit",
        type="boolean",
        label="90 Federal credits disallowed Child care credit",
    )
    return value(
        val,
        evidence=[
            embedded("90 Federal credits disallowed"),
            embedded("Child care credit"),
            instruction(
                "ny.source_documents.it201xi_2025.section_0023",
                "If you marked the line 83a box and are reporting changes\nmade by the IRS, complete lines 84 through 91 by entering\nthe information requested as it appears on your final federal\nreport of examination changes. Use a minus sign to show any\ndecreases.",
            ),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_6.field_49",
    type="money",
    mode="user_entry",
)
def page_6_federal_disallowed_child_care_credit_amount(context):
    val = fact(
        context,
        "federal_disallowed_child_care_credit_amount",
        type="money",
        label="90 Federal credits disallowed Child care credit Amount disallowed",
    )
    return value(
        val,
        evidence=[
            embedded("90 Federal credits disallowed"),
            embedded("Child care credit"),
            embedded("Amount disallowed"),
            instruction(
                "ny.source_documents.it201xi_2025.section_0023",
                "If you marked the line 83a box and are reporting changes\nmade by the IRS, complete lines 84 through 91 by entering\nthe information requested as it appears on your final federal\nreport of examination changes. Use a minus sign to show any\ndecreases.",
            ),
        ],
    )

@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_6.field_50",
    type="boolean",
    mode="user_entry",
)
def page_6_federal_penalties_assessed_fraud(context):
    val = fact(
        context,
        "federal_penalties_assessed_fraud",
        type="boolean",
        label="91a Fraud",
    )
    return value(
        val,
        evidence=[
            embedded("91 Federal penalties assessed"),
            embedded("91a"),
            embedded("Fraud .............................................."),
            instruction(
                "ny.source_documents.it201xi_2025.section_0023",
                "If you marked the line 83a box and are reporting changes\nmade by the IRS, complete lines 84 through 91 by entering\nthe information requested as it appears on your final federal\nreport of examination changes. Use a minus sign to show any\ndecreases.",
            ),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_6.field_51",
    type="boolean",
    mode="user_entry",
)
def page_6_federal_penalties_assessed_negligence(context):
    val = fact(
        context,
        "federal_penalties_assessed_negligence",
        type="boolean",
        label="91b Negligence",
    )
    return value(
        val,
        evidence=[
            embedded("91b Negligence ........................."),
            instruction(
                "ny.source_documents.it201xi_2025.section_0023",
                "If you marked the line 83a box and are reporting changes\nmade by the IRS, complete lines 84 through 91 by entering\nthe information requested as it appears on your final federal\nreport of examination changes. Use a minus sign to show any\ndecreases.",
            ),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_6.field_52",
    type="boolean",
    mode="user_entry",
)
def page_6_federal_penalties_assessed_other(context):
    val = fact(
        context,
        "federal_penalties_assessed_other",
        type="boolean",
        label="91c Other (explain below)",
    )
    return value(
        val,
        evidence=[
            embedded("91c Other (explain below) ..........................."),
            instruction(
                "ny.source_documents.it201xi_2025.section_0023",
                "If you marked the line 83a box and are reporting changes\nmade by the IRS, complete lines 84 through 91 by entering\nthe information requested as it appears on your final federal\nreport of examination changes. Use a minus sign to show any\ndecreases.",
            ),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_6.field_53",
    type="text",
    mode="user_entry",
)
def page_6_federal_penalties_assessed_other_explanation(context):
    val = fact(
        context,
        "federal_penalties_assessed_other_explanation",
        type="text",
        label="91c Other (explain below)",
    )
    return value(
        val,
        evidence=[
            embedded("91c Other (explain below) ..........................."),
            instruction(
                "ny.source_documents.it201xi_2025.section_0023",
                "If you marked the line 83a box and are reporting changes\nmade by the IRS, complete lines 84 through 91 by entering\nthe information requested as it appears on your final federal\nreport of examination changes. Use a minus sign to show any\ndecreases.",
            ),
        ],
    )

@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_6.field_54",
    type="choice",
    mode="choice",
)
def page_6_third_party_designee_yes(context):
    selected = choice(
        context,
        "third_party_designee",
        label="Third-party designee?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "yes":
        return value("yes", evidence=[embedded("Third-party designee?")])
    return no_value(evidence=[embedded("Third-party designee?")])


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_6.field_55",
    type="choice",
    mode="choice",
)
def page_6_third_party_designee_no(context):
    selected = choice(
        context,
        "third_party_designee",
        label="Third-party designee?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "no":
        return value("no", evidence=[embedded("Third-party designee?")])
    return no_value(evidence=[embedded("Third-party designee?")])


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_6.field_56",
    type="text",
    mode="user_entry",
)
def page_6_third_party_designee_name(context):
    val = fact(
        context,
        "third_party_designee_name",
        type="text",
        label="Print designee’s name",
    )
    return value(
        val,
        evidence=[
            embedded("Print designee’s name"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_6.field_57",
    type="text",
    mode="user_entry",
)
def page_6_third_party_designee_phone_area_code(context):
    val = fact(
        context,
        "third_party_designee_phone_number.area_code",
        type="text",
        label="Designee’s phone number (area code) (subtracted)",
    )
    return value(
        val,
        evidence=[
            embedded("Designee’s ( ) phone number"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_6.field_58",
    type="text",
    mode="user_entry",
)
def page_6_third_party_designee_phone_local_number(context):
    val = fact(
        context,
        "third_party_designee_phone_number.local_number",
        type="text",
        label="Designee’s phone number",
    )
    return value(
        val,
        evidence=[
            embedded("Designee’s ( ) phone number"),
        ],
    )

@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_6.field_59",
    type="text",
    mode="user_entry",
)
def page_6_third_party_designee_email(context):
    val = fact(
        context,
        "third_party_designee_email",
        type="text",
        label="Email:",
    )
    return value(
        val,
        evidence=[
            embedded("Email:"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_6.field_60",
    type="text",
    mode="user_entry",
)
def page_6_third_party_designee_pin(context):
    val = fact(
        context,
        "third_party_designee_pin",
        type="text",
        label="Personal identification number (PIN)",
    )
    return value(
        val,
        evidence=[
            embedded("Personal identification"),
            embedded("number (PIN)"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_6.field_61",
    type="text",
    mode="user_entry",
)
def page_6_paid_preparer_nytprin(context):
    val = fact(
        context,
        "paid_preparer_nytprin",
        type="text",
        label="Preparer’s NYTPRIN",
    )
    return value(
        val,
        evidence=[
            embedded("Preparer’s NYTPRIN"),
            instruction(
                "ny.source_documents.it201xi_2025.section_0025",
                "When completing this section, enter your New York tax preparer\nregistration identification number (NYTPRIN) if you are required\nto have one.",
            ),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_6.field_62",
    type="text",
    mode="calculated",
    provides="paid_preparer_nytprin_exclusion_code",
)
def page_6_paid_preparer_nytprin_exclusion_code(context):
    src = instruction(
        "ny.source_documents.it201xi_2025.section_0025",
        "If you are not required to have a NYTPRIN, enter\nin the NYTPRIN excl. code box one of the specified 2-digit\ncodes listed below that indicates why you are exempt from the\nregistration requirement.",
    )
    emb_nytprin = embedded("NYTPRIN")
    emb_excl = embedded("excl. code")
    nytprin = field(
        context,
        "ny.source_documents.it201x_2025_fill_in.page_6.field_61",
        type="text",
    )
    if nytprin is not None:
        return no_value(evidence=[src, emb_nytprin, emb_excl])
    code = choice(
        context,
        "paid_preparer_exemption_code",
        label="NYTPRIN exclusion code",
        options={
            "01": "01 - Attorney",
            "02": "02 - Employee of attorney",
            "03": "03 - CPA",
            "04": "04 - Employee of CPA",
            "05": "05 - PA (Public Accountant)",
            "06": "06 - Employee of PA",
            "07": "07 - Enrolled agent",
            "08": "08 - Employee of enrolled agent",
            "09": "09 - Volunteer tax preparer",
            "10": "10 - Employee of business preparing that business’ return",
        },
    )
    if code is None:
        return no_value(evidence=[src, emb_nytprin, emb_excl])
    exemption = lookup(
        context,
        "ny.formit201x.paid_preparer_exemption_codes",
        keys=[code],
        type="text",
        column="exemption_type",
    )
    if exemption is not None:
        return value(code, evidence=[src, emb_nytprin, emb_excl])
    return no_value(evidence=[src, emb_nytprin, emb_excl])


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_6.field_63",
    type="text",
    mode="user_entry",
)
def page_6_paid_preparer_name(context):
    val = fact(
        context,
        "paid_preparer_name",
        type="text",
        label="Preparer’s printed name",
    )
    return value(
        val,
        evidence=[
            embedded("Preparer’s printed name"),
        ],
    )

@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_6.field_64",
    type="text",
    mode="user_entry",
)
def page_6_paid_preparer_ptin_or_ssn(context):
    val = fact(
        context,
        "paid_preparer_ptin_or_ssn",
        type="text",
        label="Preparer’s PTIN or SSN",
    )
    return value(
        val,
        evidence=[
            embedded("Preparer’s PTIN or SSN"),
            instruction(
                "ny.source_documents.it201xi_2025.section_0025",
                "Also, you must enter your federal preparer tax\nidentification number (PTIN) if you have one; if not, you must\nenter your Social Security number.",
            ),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_6.field_65",
    type="text",
    mode="user_entry",
)
def page_6_paid_preparer_firm_name(context):
    val = fact(
        context,
        "paid_preparer_firm_name",
        type="text",
        label="Firm’s name (or yours, if self-employed)",
    )
    return value(
        val,
        evidence=[
            embedded("Firm’s name (or yours, if self-employed)"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_6.field_66",
    type="text",
    mode="user_entry",
)
def page_6_paid_preparer_address_street(context):
    val = fact(
        context,
        "paid_preparer_address_street",
        type="text",
        label="Address",
    )
    return value(
        val,
        evidence=[
            embedded("Address"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_6.field_67",
    type="text",
    mode="user_entry",
)
def page_6_paid_preparer_address_city_state_zip(context):
    val = fact(
        context,
        "paid_preparer_address_city_state_zip",
        type="text",
        label="Address (city, state, and ZIP code)",
    )
    return value(
        val,
        evidence=[
            embedded("Address"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_6.field_68",
    type="text",
    mode="user_entry",
)
def page_6_paid_preparer_email(context):
    val = fact(
        context,
        "paid_preparer_email",
        type="text",
        label="Email:",
    )
    return value(
        val,
        evidence=[
            embedded("Email:"),
        ],
    )

@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_6.field_69",
    type="text",
    mode="user_entry",
)
def page_6_paid_preparer_ein(context):
    val = fact(
        context,
        "paid_preparer_ein",
        type="text",
        label="Employer identification number",
    )
    return value(
        val,
        evidence=[
            embedded("Employer identification number"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_6.field_70",
    type="date",
    mode="user_entry",
)
def page_6_paid_preparer_date_signed(context):
    val = fact(
        context,
        "paid_preparer_date_signed",
        type="date",
        label="Date",
    )
    return value(
        val,
        evidence=[
            embedded("Date"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_6.field_71",
    type="text",
    mode="user_entry",
)
def page_6_taxpayer_occupation(context):
    val = fact(
        context,
        "taxpayer_occupation",
        type="text",
        label="Your occupation",
    )
    return value(
        val,
        evidence=[
            embedded("Your occupation"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_6.field_72",
    type="text",
    mode="user_entry",
)
def page_6_spouse_occupation(context):
    val = fact(
        context,
        "spouse_occupation",
        type="text",
        label="Spouse’s signature and occupation (if joint return)",
    )
    return value(
        val,
        evidence=[
            embedded("Spouse’s signature and occupation (if joint return)"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_6.field_73",
    type="date",
    mode="user_entry",
)
def page_6_taxpayer_date_signed(context):
    val = fact(
        context,
        "taxpayer_date_signed",
        type="date",
        label="Date",
    )
    return value(
        val,
        evidence=[
            embedded("Date"),
        ],
    )

@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_6.field_74",
    type="text",
    mode="user_entry",
)
def page_6_taxpayer_daytime_phone_number_area_code(context):
    val = fact(
        context,
        "taxpayer_daytime_phone_number.area_code",
        type="text",
        label="Daytime phone number (area code) (subtracted)",
    )
    return value(
        val,
        evidence=[
            embedded("Daytime phone number"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_6.field_75",
    type="text",
    mode="user_entry",
)
def page_6_taxpayer_daytime_phone_number_local_number(context):
    val = fact(
        context,
        "taxpayer_daytime_phone_number.local_number",
        type="text",
        label="Daytime phone number",
    )
    return value(
        val,
        evidence=[
            embedded("Daytime phone number"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201x_2025_fill_in.page_6.field_76",
    type="text",
    mode="user_entry",
)
def page_6_taxpayer_email(context):
    val = fact(
        context,
        "taxpayer_email",
        type="text",
        label="Email:",
    )
    return value(
        val,
        evidence=[
            embedded("Email:"),
        ],
    )
