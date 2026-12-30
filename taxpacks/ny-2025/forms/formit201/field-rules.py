@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_1",
    type="text",
    mode="user_entry",
)
def fiscal_year_beginning(context):
    start = fact(
        context,
        "fiscal_year_begin",
        type="text",
        label="For the full year January 1, 2025, through December 31, 2025, or fiscal year beginning",
    )
    return value(
        start,
        evidence=[
            embedded(
                "For the full year January 1, 2025, through December 31, 2025, or fiscal year beginning"
            )
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_2",
    type="date",
    mode="user_entry",
)
def fiscal_year_ending(context):
    end = fact(
        context,
        "fiscal_year_end",
        type="date",
        label="and ending",
    )
    return value(
        end,
        evidence=[
            embedded("and ending")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_3",
    type="text",
    mode="user_entry",
)
def taxpayer_first_name(context):
    first_name = fact(
        context,
        "taxpayer_first_name",
        type="text",
        label="Your first name",
    )
    return value(
        first_name,
        evidence=[
            embedded("Your first name")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_4",
    type="text",
    mode="user_entry",
)
def taxpayer_middle_initial(context):
    mi = fact(
        context,
        "taxpayer_middle_initial",
        type="text",
        label="MI",
    )
    return value(
        mi,
        evidence=[
            embedded("MI")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_5",
    type="text",
    mode="user_entry",
)
def taxpayer_last_name(context):
    last_name = fact(
        context,
        "taxpayer_last_name",
        type="text",
        label="Your last name (for a joint return, enter spouse’s name on line below)",
    )
    return value(
        last_name,
        evidence=[
            embedded(
                "Your last name (for a joint return, enter spouse’s name on line below)"
            )
        ],
    )

@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_6",
    type="date",
    mode="user_entry",
)
def taxpayer_date_of_birth(context):
    dob = fact(
        context,
        "taxpayer_date_of_birth",
        type="date",
        label="Your date of birth (mmddyyyy)",
    )
    return value(
        dob,
        evidence=[
            embedded("Your date of birth (mmddyyyy)")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_7",
    type="text",
    mode="user_entry",
)
def taxpayer_social_security_number(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your Social Security number",
    )
    return value(
        ssn,
        evidence=[
            embedded("Your Social Security number")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_8",
    type="text",
    mode="user_entry",
)
def spouse_first_name(context):
    first_name = fact(
        context,
        "spouse_first_name",
        type="text",
        label="Spouse’s first name",
    )
    return value(
        first_name,
        evidence=[
            embedded("Spouse’s first name")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_9",
    type="text",
    mode="user_entry",
)
def spouse_middle_initial(context):
    mi = fact(
        context,
        "spouse_middle_initial",
        type="text",
        label="MI",
    )
    return value(
        mi,
        evidence=[
            embedded("MI")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_10",
    type="text",
    mode="user_entry",
)
def spouse_last_name(context):
    last_name = fact(
        context,
        "spouse_last_name",
        type="text",
        label="Spouse’s last name",
    )
    return value(
        last_name,
        evidence=[
            embedded("Spouse’s last name")
        ],
    )

@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_11",
    type="date",
    mode="user_entry",
)
def spouse_date_of_birth(context):
    dob = fact(
        context,
        "spouse_date_of_birth",
        type="date",
        label="Spouse’s date of birth (mmddyyyy)",
    )
    return value(
        dob,
        evidence=[
            embedded("Spouse’s date of birth (mmddyyyy)")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_12",
    type="text",
    mode="user_entry",
)
def spouse_social_security_number(context):
    ssn = fact(
        context,
        "spouse_ssn",
        type="text",
        label="Spouse’s Social Security number",
    )
    return value(
        ssn,
        evidence=[
            embedded("Spouse’s Social Security number")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_13",
    type="text",
    mode="user_entry",
)
def taxpayer_mailing_address_street(context):
    street = fact(
        context,
        "mailing_address_street",
        type="text",
        label="Mailing address (see instructions) (number and street or PO Box)",
    )
    return value(
        street,
        evidence=[
            embedded(
                "Mailing address (see instructions) (number and street or PO Box)"
            )
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_14",
    type="text",
    mode="user_entry",
)
def taxpayer_mailing_address_apt(context):
    apt = fact(
        context,
        "mailing_address_apt",
        type="text",
        label="Apartment number",
    )
    return value(
        apt,
        evidence=[
            embedded("Apartment number")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_15",
    type="text",
    mode="user_entry",
)
def taxpayer_nys_county_of_residence(context):
    county = fact(
        context,
        "nys_county_of_residence",
        type="text",
        label="New York State county of residence",
    )
    return value(
        county,
        evidence=[
            embedded("New York State county of residence")
        ],
    )

@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_16",
    type="text",
    mode="user_entry",
)
def taxpayer_mailing_address_city(context):
    city = fact(
        context,
        "mailing_address_city",
        type="text",
        label="City, village, or post office",
    )
    return value(
        city,
        evidence=[
            embedded("City, village, or post office")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_17",
    type="text",
    mode="user_entry",
)
def taxpayer_mailing_address_state(context):
    state = fact(
        context,
        "mailing_address_state",
        type="text",
        label="State",
    )
    return value(
        state,
        evidence=[
            embedded("State")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_18",
    type="text",
    mode="user_entry",
)
def taxpayer_mailing_address_zip(context):
    zip_code = fact(
        context,
        "mailing_address_zip",
        type="text",
        label="ZIP code",
    )
    return value(
        zip_code,
        evidence=[
            embedded("ZIP code")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_19",
    type="text",
    mode="user_entry",
)
def taxpayer_mailing_address_country(context):
    country = fact(
        context,
        "mailing_address_country",
        type="text",
        label="Country",
    )
    return value(
        country,
        evidence=[
            embedded("Country")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_20",
    type="text",
    mode="user_entry",
)
def taxpayer_school_district_name(context):
    school_district = fact(
        context,
        "school_district_name",
        type="text",
        label="School district name",
    )
    return value(
        school_district,
        evidence=[
            embedded("School district name")
        ],
    )

@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_21",
    type="text",
    mode="user_entry",
)
def permanent_home_address_street(context):
    street = fact(
        context,
        "permanent_home_address_street",
        type="text",
        label="Taxpayer’s permanent home address (see instructions) (number and street or rural route)",
    )
    return value(
        street,
        evidence=[
            embedded(
                "Taxpayer’s permanent home address (see instructions) (number and street or rural route)"
            )
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_22",
    type="text",
    mode="user_entry",
)
def permanent_home_address_apartment(context):
    apt = fact(
        context,
        "permanent_home_address_apt",
        type="text",
        label="Apartment number",
    )
    return value(
        apt,
        evidence=[
            embedded("Apartment number")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_23",
    type="text",
    mode="user_entry",
)
def school_district_code_number(context):
    code = fact(
        context,
        "school_district_code",
        type="text",
        label="School district code number",
    )
    return value(
        code,
        evidence=[
            embedded("School district code number ................")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_24",
    type="text",
    mode="user_entry",
)
def permanent_home_address_city(context):
    city = fact(
        context,
        "permanent_home_address_city",
        type="text",
        label="City, village, or post office",
    )
    return value(
        city,
        evidence=[
            embedded("City, village, or post office")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_25",
    type="text",
    mode="user_entry",
)
def permanent_home_address_zip(context):
    zip_code = fact(
        context,
        "permanent_home_address_zip",
        type="text",
        label="ZIP code",
    )
    return value(
        zip_code,
        evidence=[
            embedded("ZIP code")
        ],
    )

@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_26",
    type="date",
    mode="user_entry",
)
def taxpayer_date_of_death(context):
    dod = fact(
        context,
        "taxpayer_date_of_death",
        type="date",
        label="Taxpayer’s date of death (mmddyyyy)",
    )
    return value(
        dod,
        evidence=[
            embedded("Taxpayer’s date of death (mmddyyyy)")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_27",
    type="date",
    mode="user_entry",
)
def spouse_date_of_death(context):
    dod = fact(
        context,
        "spouse_date_of_death",
        type="date",
        label="Spouse’s date of death (mmddyyyy)",
    )
    return value(
        dod,
        evidence=[
            embedded("Spouse’s date of death (mmddyyyy)")
        ],
    )

@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_28",
    type="choice",
    mode="choice",
)
def filing_status_single(context):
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
    target="ny.source_documents.it201_2025_fill_in.page_1.field_29",
    type="choice",
    mode="choice",
)
def filing_status_married_filing_joint(context):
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
            evidence=[
                embedded(
                    "Married filing joint return\n(enter spouse’s Social Security number above)"
                )
            ],
        )
    return no_value(
        evidence=[
            embedded(
                "Married filing joint return\n(enter spouse’s Social Security number above)"
            )
        ]
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_30",
    type="choice",
    mode="choice",
)
def filing_status_married_filing_separate(context):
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
            evidence=[
                embedded(
                    "Married filing separate return\n(enter spouse’s Social Security number above)"
                )
            ],
        )
    return no_value(
        evidence=[
            embedded(
                "Married filing separate return\n(enter spouse’s Social Security number above)"
            )
        ]
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_31",
    type="choice",
    mode="choice",
)
def filing_status_head_of_household(context):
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
            evidence=[
                embedded("Head of household (with qualifying person)")
            ],
        )
    return no_value(
        evidence=[
            embedded("Head of household (with qualifying person)")
        ]
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_32",
    type="choice",
    mode="choice",
)
def filing_status_qualifying_surviving_spouse(context):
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
            evidence=[
                embedded("Qualifying surviving spouse")
            ],
        )
    return no_value(
        evidence=[
            embedded("Qualifying surviving spouse")
        ]
    )

@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_33",
    type="choice",
    mode="choice",
)
def itemized_deductions_federal_yes(context):
    itemized = choice(
        context,
        "itemized_deductions_federal",
        label="Did you itemize your deductions on your 2025 federal income tax return?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if itemized == "yes":
        return value(
            "yes",
            evidence=[
                embedded("your 2025 federal income tax return? ............ Yes")
            ],
        )
    return no_value(
        evidence=[
            embedded("your 2025 federal income tax return? ............ Yes")
        ]
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_34",
    type="choice",
    mode="choice",
)
def itemized_deductions_federal_no(context):
    itemized = choice(
        context,
        "itemized_deductions_federal",
        label="Did you itemize your deductions on your 2025 federal income tax return?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if itemized == "no":
        return value(
            "no",
            evidence=[
                embedded("No")
            ],
        )
    return no_value(
        evidence=[
            embedded("No")
        ]
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_35",
    type="choice",
    mode="choice",
)
def claimed_as_dependent_yes(context):
    claimed = choice(
        context,
        "taxpayer_can_be_claimed_as_dependent",
        label="Can you be claimed as a dependent on another taxpayer’s federal return?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if claimed == "yes":
        return value(
            "yes",
            evidence=[
                embedded("on another taxpayer’s federal return? ............ Yes")
            ],
        )
    return no_value(
        evidence=[
            embedded("on another taxpayer’s federal return? ............ Yes")
        ]
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_36",
    type="choice",
    mode="choice",
)
def claimed_as_dependent_no(context):
    claimed = choice(
        context,
        "taxpayer_can_be_claimed_as_dependent",
        label="Can you be claimed as a dependent on another taxpayer’s federal return?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if claimed == "no":
        return value(
            "no",
            evidence=[
                embedded("No")
            ],
        )
    return no_value(
        evidence=[
            embedded("No")
        ]
    )

@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_37",
    type="choice",
    mode="choice",
)
def foreign_financial_account_yes(context):
    account = choice(
        context,
        "foreign_financial_account",
        label="Did you have a financial account located in a foreign country?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if account == "yes":
        return value(
            "yes",
            evidence=[
                embedded("in a foreign country?\u2009............................................ Yes")
            ],
        )
    return no_value(
        evidence=[
            embedded("in a foreign country?\u2009............................................ Yes")
        ]
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_38",
    type="choice",
    mode="choice",
)
def foreign_financial_account_no(context):
    account = choice(
        context,
        "foreign_financial_account",
        label="Did you have a financial account located in a foreign country?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if account == "no":
        return value(
            "no",
            evidence=[
                embedded("No")
            ],
        )
    return no_value(
        evidence=[
            embedded("No")
        ]
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_39",
    type="choice",
    mode="choice",
)
def maintain_living_quarters_in_yonkers_yes(context):
    quarters = choice(
        context,
        "maintain_living_quarters_in_yonkers",
        label="Did you or your spouse maintain living quarters in Yonkers for any part of 2025?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if quarters == "yes":
        return value(
            "yes",
            evidence=[
                embedded("quarters in Yonkers for any part of 2025?.... Yes")
            ],
        )
    return no_value(
        evidence=[
            embedded("quarters in Yonkers for any part of 2025?.... Yes")
        ]
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_40",
    type="choice",
    mode="choice",
)
def maintain_living_quarters_in_yonkers_no(context):
    quarters = choice(
        context,
        "maintain_living_quarters_in_yonkers",
        label="Did you or your spouse maintain living quarters in Yonkers for any part of 2025?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if quarters == "no":
        return value(
            "no",
            evidence=[
                embedded("No")
            ],
        )
    return no_value(
        evidence=[
            embedded("No")
        ]
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_41",
    type="whole_number",
    mode="user_entry",
)
def taxpayer_months_lived_in_yonkers(context):
    months = fact(
        context,
        "taxpayer_months_lived_in_yonkers",
        type="whole_number",
        label="(2) Number of months you lived in Yonkers in 2025",
    )
    return value(
        months,
        evidence=[
            embedded("(2) Number of months you lived in Yonkers in 2025 ...........")
        ],
    )

@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_42",
    type="whole_number",
    mode="user_entry",
)
def spouse_months_lived_in_yonkers(context):
    months = fact(
        context,
        "spouse_months_lived_in_yonkers",
        type="whole_number",
        label="(3) Number of months your spouse lived in Yonkers in 2025",
    )
    return value(
        months,
        evidence=[
            embedded("(3) Number of months your spouse lived in Yonkers in 2025")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_43",
    type="choice",
    mode="choice",
)
def work_in_yonkers_while_nonresident_yes(context):
    worked = choice(
        context,
        "work_in_yonkers_while_nonresident",
        label="(4) Did you or your spouse work in Yonkers while not living in Yonkers for any part of 2025?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if worked == "yes":
        return value(
            "yes",
            evidence=[
                embedded("not living in Yonkers for any part of 2025? Yes")
            ],
        )
    return no_value(
        evidence=[
            embedded("not living in Yonkers for any part of 2025? Yes")
        ]
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_44",
    type="choice",
    mode="choice",
)
def work_in_yonkers_while_nonresident_no(context):
    worked = choice(
        context,
        "work_in_yonkers_while_nonresident",
        label="(4) Did you or your spouse work in Yonkers while not living in Yonkers for any part of 2025?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if worked == "no":
        return value(
            "no",
            evidence=[
                embedded("No")
            ],
        )
    return no_value(
        evidence=[
            embedded("No")
        ]
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_45",
    type="choice",
    mode="choice",
)
def maintain_living_quarters_in_nyc_yes(context):
    quarters = choice(
        context,
        "maintain_living_quarters_in_nyc",
        label="(1) Did you or your spouse maintain living quarters in NYC (this includes the Bronx, Brooklyn, Manhattan, Queens, and Staten Island) during 2025?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if quarters == "yes":
        return value(
            "yes",
            evidence=[
                embedded("(1) Did you or your spouse maintain living quarters in"),
                embedded("Yes"),
            ],
        )
    return no_value(
        evidence=[
            embedded("(1) Did you or your spouse maintain living quarters in"),
            embedded("Yes"),
        ]
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_46",
    type="choice",
    mode="choice",
)
def maintain_living_quarters_in_nyc_no(context):
    quarters = choice(
        context,
        "maintain_living_quarters_in_nyc",
        label="(1) Did you or your spouse maintain living quarters in NYC (this includes the Bronx, Brooklyn, Manhattan, Queens, and Staten Island) during 2025?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if quarters == "no":
        return value(
            "no",
            evidence=[
                embedded("No")
            ],
        )
    return no_value(
        evidence=[
            embedded("No")
        ]
    )

@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_47",
    type="whole_number",
    mode="user_entry",
)
def days_spent_in_nyc(context):
    days = fact(
        context,
        "days_spent_in_nyc",
        type="whole_number",
        label="(2) Enter the number of days spent in NYC in 2025 (any part of a day spent in NYC is considered a day)",
    )
    return value(
        days,
        evidence=[
            embedded("(any part of a day spent in NYC is considered a day).........")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_48",
    type="whole_number",
    mode="user_entry",
)
def taxpayer_months_lived_in_nyc(context):
    months = fact(
        context,
        "taxpayer_months_lived_in_nyc",
        type="whole_number",
        label="(1) Number of months you lived in NYC in 2025",
    )
    return value(
        months,
        evidence=[
            embedded("(1) Number of months you lived in NYC in 2025")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_49",
    type="whole_number",
    mode="user_entry",
)
def spouse_months_lived_in_nyc(context):
    months = fact(
        context,
        "spouse_months_lived_in_nyc",
        type="whole_number",
        label="(2) Number of months your spouse lived in NYC in 2025",
    )
    return value(
        months,
        evidence=[
            embedded("(2) Number of months your spouse lived in NYC in 2025")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_50",
    type="text",
    mode="user_entry",
)
def special_condition_code_first(context):
    code = fact(
        context,
        "special_condition_code.code_1",
        type="text",
        label="Enter your 2‑character special condition codes if applicable (first code)",
    )
    return value(
        code,
        evidence=[
            embedded("Enter your 2‑character special condition")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_51",
    type="text",
    mode="user_entry",
)
def special_condition_code_second(context):
    code = fact(
        context,
        "special_condition_code.code_2",
        type="text",
        label="Enter your 2‑character special condition codes if applicable (second code)",
    )
    return value(
        code,
        evidence=[
            embedded("Enter your 2‑character special condition")
        ],
    )

@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_52",
    type="text",
    mode="user_entry",
)
def dependent_1_first_name(context):
    first_name = fact(
        context,
        "dependent_first_name.dependent_1",
        type="text",
        label="First name",
    )
    return value(
        first_name,
        evidence=[
            embedded("First name")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_53",
    type="text",
    mode="user_entry",
)
def dependent_1_middle_initial(context):
    mi = fact(
        context,
        "dependent_middle_initial.dependent_1",
        type="text",
        label="MI",
    )
    return value(
        mi,
        evidence=[
            embedded("MI")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_54",
    type="text",
    mode="user_entry",
)
def dependent_1_last_name(context):
    last_name = fact(
        context,
        "dependent_last_name.dependent_1",
        type="text",
        label="Last name",
    )
    return value(
        last_name,
        evidence=[
            embedded("Last name")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_55",
    type="text",
    mode="user_entry",
)
def dependent_1_relationship(context):
    relationship = fact(
        context,
        "dependent_relationship.dependent_1",
        type="text",
        label="Relationship",
    )
    return value(
        relationship,
        evidence=[
            embedded("Relationship")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_56",
    type="text",
    mode="user_entry",
)
def dependent_1_social_security_number(context):
    ssn = fact(
        context,
        "dependent_ssn.dependent_1",
        type="text",
        label="Social Security number",
    )
    return value(
        ssn,
        evidence=[
            embedded("Social Security number")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_57",
    type="date",
    mode="user_entry",
)
def dependent_1_date_of_birth(context):
    dob = fact(
        context,
        "dependent_date_of_birth.dependent_1",
        type="date",
        label="Date of birth (mmddyyyy)",
    )
    return value(
        dob,
        evidence=[
            embedded("Date of birth (mmddyyyy)")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_58",
    type="text",
    mode="user_entry",
)
def dependent_2_first_name(context):
    first_name = fact(
        context,
        "dependent_first_name.dependent_2",
        type="text",
        label="First name",
    )
    return value(
        first_name,
        evidence=[
            embedded("First name")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_59",
    type="text",
    mode="user_entry",
)
def dependent_2_middle_initial(context):
    mi = fact(
        context,
        "dependent_middle_initial.dependent_2",
        type="text",
        label="MI",
    )
    return value(
        mi,
        evidence=[
            embedded("MI")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_60",
    type="text",
    mode="user_entry",
)
def dependent_2_last_name(context):
    last_name = fact(
        context,
        "dependent_last_name.dependent_2",
        type="text",
        label="Last name",
    )
    return value(
        last_name,
        evidence=[
            embedded("Last name")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_61",
    type="text",
    mode="user_entry",
)
def dependent_2_relationship(context):
    relationship = fact(
        context,
        "dependent_relationship.dependent_2",
        type="text",
        label="Relationship",
    )
    return value(
        relationship,
        evidence=[
            embedded("Relationship")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_62",
    type="text",
    mode="user_entry",
)
def dependent_2_social_security_number(context):
    ssn = fact(
        context,
        "dependent_ssn.dependent_2",
        type="text",
        label="Social Security number",
    )
    return value(
        ssn,
        evidence=[
            embedded("Social Security number")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_63",
    type="date",
    mode="user_entry",
)
def dependent_2_date_of_birth(context):
    dob = fact(
        context,
        "dependent_date_of_birth.dependent_2",
        type="date",
        label="Date of birth (mmddyyyy)",
    )
    return value(
        dob,
        evidence=[
            embedded("Date of birth (mmddyyyy)")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_64",
    type="text",
    mode="user_entry",
)
def dependent_3_first_name(context):
    first_name = fact(
        context,
        "dependent_first_name.dependent_3",
        type="text",
        label="First name",
    )
    return value(
        first_name,
        evidence=[
            embedded("First name")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_65",
    type="text",
    mode="user_entry",
)
def dependent_3_middle_initial(context):
    mi = fact(
        context,
        "dependent_middle_initial.dependent_3",
        type="text",
        label="MI",
    )
    return value(
        mi,
        evidence=[
            embedded("MI")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_66",
    type="text",
    mode="user_entry",
)
def dependent_3_last_name(context):
    last_name = fact(
        context,
        "dependent_last_name.dependent_3",
        type="text",
        label="Last name",
    )
    return value(
        last_name,
        evidence=[
            embedded("Last name")
        ],
    )

@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_67",
    type="text",
    mode="user_entry",
)
def dependent_3_relationship(context):
    relationship = fact(
        context,
        "dependent_relationship.dependent_3",
        type="text",
        label="Relationship",
    )
    return value(
        relationship,
        evidence=[
            embedded("Relationship")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_68",
    type="text",
    mode="user_entry",
)
def dependent_3_social_security_number(context):
    ssn = fact(
        context,
        "dependent_ssn.dependent_3",
        type="text",
        label="Social Security number",
    )
    return value(
        ssn,
        evidence=[
            embedded("Social Security number")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_69",
    type="date",
    mode="user_entry",
)
def dependent_3_date_of_birth(context):
    dob = fact(
        context,
        "dependent_date_of_birth.dependent_3",
        type="date",
        label="Date of birth (mmddyyyy)",
    )
    return value(
        dob,
        evidence=[
            embedded("Date of birth (mmddyyyy)")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_70",
    type="text",
    mode="user_entry",
)
def dependent_4_first_name(context):
    first_name = fact(
        context,
        "dependent_first_name.dependent_4",
        type="text",
        label="First name",
    )
    return value(
        first_name,
        evidence=[
            embedded("First name")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_71",
    type="text",
    mode="user_entry",
)
def dependent_4_middle_initial(context):
    mi = fact(
        context,
        "dependent_middle_initial.dependent_4",
        type="text",
        label="MI",
    )
    return value(
        mi,
        evidence=[
            embedded("MI")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_72",
    type="text",
    mode="user_entry",
)
def dependent_4_last_name(context):
    last_name = fact(
        context,
        "dependent_last_name.dependent_4",
        type="text",
        label="Last name",
    )
    return value(
        last_name,
        evidence=[
            embedded("Last name")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_73",
    type="text",
    mode="user_entry",
)
def dependent_4_relationship(context):
    relationship = fact(
        context,
        "dependent_relationship.dependent_4",
        type="text",
        label="Relationship",
    )
    return value(
        relationship,
        evidence=[
            embedded("Relationship")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_74",
    type="text",
    mode="user_entry",
)
def dependent_4_social_security_number(context):
    ssn = fact(
        context,
        "dependent_ssn.dependent_4",
        type="text",
        label="Social Security number",
    )
    return value(
        ssn,
        evidence=[
            embedded("Social Security number")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_75",
    type="date",
    mode="user_entry",
)
def dependent_4_date_of_birth(context):
    dob = fact(
        context,
        "dependent_date_of_birth.dependent_4",
        type="date",
        label="Date of birth (mmddyyyy)",
    )
    return value(
        dob,
        evidence=[
            embedded("Date of birth (mmddyyyy)")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_76",
    type="text",
    mode="user_entry",
)
def dependent_5_first_name(context):
    first_name = fact(
        context,
        "dependent_first_name.dependent_5",
        type="text",
        label="First name",
    )
    return value(
        first_name,
        evidence=[
            embedded("First name")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_77",
    type="text",
    mode="user_entry",
)
def dependent_5_middle_initial(context):
    mi = fact(
        context,
        "dependent_middle_initial.dependent_5",
        type="text",
        label="MI",
    )
    return value(
        mi,
        evidence=[
            embedded("MI")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_78",
    type="text",
    mode="user_entry",
)
def dependent_5_last_name(context):
    last_name = fact(
        context,
        "dependent_last_name.dependent_5",
        type="text",
        label="Last name",
    )
    return value(
        last_name,
        evidence=[
            embedded("Last name")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_79",
    type="text",
    mode="user_entry",
)
def dependent_5_relationship(context):
    relationship = fact(
        context,
        "dependent_relationship.dependent_5",
        type="text",
        label="Relationship",
    )
    return value(
        relationship,
        evidence=[
            embedded("Relationship")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_80",
    type="text",
    mode="user_entry",
)
def dependent_5_social_security_number(context):
    ssn = fact(
        context,
        "dependent_ssn.dependent_5",
        type="text",
        label="Social Security number",
    )
    return value(
        ssn,
        evidence=[
            embedded("Social Security number")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_81",
    type="date",
    mode="user_entry",
)
def dependent_5_date_of_birth(context):
    dob = fact(
        context,
        "dependent_date_of_birth.dependent_5",
        type="date",
        label="Date of birth (mmddyyyy)",
    )
    return value(
        dob,
        evidence=[
            embedded("Date of birth (mmddyyyy)")
        ],
    )

@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_82",
    type="text",
    mode="user_entry",
)
def dependent_6_first_name(context):
    first_name = fact(
        context,
        "dependent_first_name.dependent_6",
        type="text",
        label="First name",
    )
    return value(
        first_name,
        evidence=[
            embedded("First name")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_83",
    type="text",
    mode="user_entry",
)
def dependent_6_middle_initial(context):
    mi = fact(
        context,
        "dependent_middle_initial.dependent_6",
        type="text",
        label="MI",
    )
    return value(
        mi,
        evidence=[
            embedded("MI")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_84",
    type="text",
    mode="user_entry",
)
def dependent_6_last_name(context):
    last_name = fact(
        context,
        "dependent_last_name.dependent_6",
        type="text",
        label="Last name",
    )
    return value(
        last_name,
        evidence=[
            embedded("Last name")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_85",
    type="text",
    mode="user_entry",
)
def dependent_6_relationship(context):
    relationship = fact(
        context,
        "dependent_relationship.dependent_6",
        type="text",
        label="Relationship",
    )
    return value(
        relationship,
        evidence=[
            embedded("Relationship")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_86",
    type="text",
    mode="user_entry",
)
def dependent_6_social_security_number(context):
    ssn = fact(
        context,
        "dependent_ssn.dependent_6",
        type="text",
        label="Social Security number",
    )
    return value(
        ssn,
        evidence=[
            embedded("Social Security number")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_87",
    type="date",
    mode="user_entry",
)
def dependent_6_date_of_birth(context):
    dob = fact(
        context,
        "dependent_date_of_birth.dependent_6",
        type="date",
        label="Date of birth (mmddyyyy)",
    )
    return value(
        dob,
        evidence=[
            embedded("Date of birth (mmddyyyy)")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_88",
    type="text",
    mode="user_entry",
)
def dependent_7_first_name(context):
    first_name = fact(
        context,
        "dependent_first_name.dependent_7",
        type="text",
        label="First name",
    )
    return value(
        first_name,
        evidence=[
            embedded("First name")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_89",
    type="text",
    mode="user_entry",
)
def dependent_7_middle_initial(context):
    mi = fact(
        context,
        "dependent_middle_initial.dependent_7",
        type="text",
        label="MI",
    )
    return value(
        mi,
        evidence=[
            embedded("MI")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_90",
    type="text",
    mode="user_entry",
)
def dependent_7_last_name(context):
    last_name = fact(
        context,
        "dependent_last_name.dependent_7",
        type="text",
        label="Last name",
    )
    return value(
        last_name,
        evidence=[
            embedded("Last name")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_91",
    type="text",
    mode="user_entry",
)
def dependent_7_relationship(context):
    relationship = fact(
        context,
        "dependent_relationship.dependent_7",
        type="text",
        label="Relationship",
    )
    return value(
        relationship,
        evidence=[
            embedded("Relationship")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_92",
    type="text",
    mode="user_entry",
)
def dependent_7_social_security_number(context):
    ssn = fact(
        context,
        "dependent_ssn.dependent_7",
        type="text",
        label="Social Security number",
    )
    return value(
        ssn,
        evidence=[
            embedded("Social Security number")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_93",
    type="date",
    mode="user_entry",
)
def dependent_7_date_of_birth(context):
    dob = fact(
        context,
        "dependent_date_of_birth.dependent_7",
        type="date",
        label="Date of birth (mmddyyyy)",
    )
    return value(
        dob,
        evidence=[
            embedded("Date of birth (mmddyyyy)")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_1.field_94",
    type="boolean",
    mode="user_entry",
)
def more_than_seven_dependents(context):
    more = fact(
        context,
        "more_than_seven_dependents",
        type="boolean",
        label="If more than 7 dependents, mark an X in the box.",
    )
    return value(
        more,
        evidence=[
            embedded("If more than 7 dependents, mark an X in the box.")
        ],
    )

@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_2.field_1",
    type="text",
    mode="user_entry",
)
def taxpayer_ssn_page_2(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your Social Security number",
    )
    return value(
        ssn,
        evidence=[
            embedded("Your Social Security number")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_2.field_2",
    type="money",
    mode="user_entry",
)
def wages_salaries_tips(context):
    wages = fact(
        context,
        "wages_salaries_tips",
        type="money",
        label="Wages, salaries, tips, etc.",
    )
    return value(
        wages,
        evidence=[
            embedded("1 Wages, salaries, tips, etc.")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_2.field_3",
    type="money",
    mode="user_entry",
)
def taxable_interest_income(context):
    interest = fact(
        context,
        "taxable_interest",
        type="money",
        label="Taxable interest income",
    )
    return value(
        interest,
        evidence=[
            embedded("2 Taxable interest income")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_2.field_4",
    type="money",
    mode="user_entry",
)
def ordinary_dividends(context):
    dividends = fact(
        context,
        "ordinary_dividends",
        type="money",
        label="Ordinary dividends",
    )
    return value(
        dividends,
        evidence=[
            embedded("3 Ordinary dividends")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_2.field_5",
    type="money",
    mode="user_entry",
)
def taxable_refunds_credits_offsets_state_local_income_taxes(context):
    refunds = fact(
        context,
        "taxable_refunds_credits_offsets_state_local_income_taxes",
        type="money",
        label="Taxable refunds, credits, or offsets of state and local income taxes (also enter on line 25)",
    )
    return value(
        refunds,
        evidence=[
            embedded(
                "4 Taxable refunds, credits, or offsets of state and local income taxes (also enter on line 25)"
            )
        ],
    )

@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_2.field_6",
    type="money",
    mode="user_entry",
)
def alimony_received(context):
    alimony = fact(
        context,
        "alimony_received",
        type="money",
        label="Alimony received",
    )
    return value(
        alimony,
        evidence=[
            embedded("5 Alimony received")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_2.field_7",
    type="money",
    mode="user_entry",
)
def business_income_or_loss(context):
    business_income = fact(
        context,
        "business_income_or_loss",
        type="money",
        label="Business income or loss (submit a copy of federal Schedule C, Form 1040)",
    )
    return value(
        business_income,
        evidence=[
            embedded(
                "6 Business income or loss (submit a copy of federal Schedule C, Form 1040)"
            )
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_2.field_8",
    type="money",
    mode="user_entry",
)
def capital_gain_or_loss(context):
    capital_gain = fact(
        context,
        "capital_gain_or_loss",
        type="money",
        label="Capital gain or loss (if required, submit a copy of federal Schedule D, Form 1040)",
    )
    return value(
        capital_gain,
        evidence=[
            embedded(
                "7 Capital gain or loss (if required, submit a copy of federal Schedule D, Form 1040)"
            )
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_2.field_9",
    type="money",
    mode="user_entry",
)
def other_gains_or_losses(context):
    other_gains = fact(
        context,
        "other_gains_or_losses",
        type="money",
        label="Other gains or losses (submit a copy of federal Form 4797)",
    )
    return value(
        other_gains,
        evidence=[
            embedded("8 Other gains or losses (submit a copy of federal Form 4797)")
        ],
    )

@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_2.field_10",
    type="boolean",
    mode="user_entry",
)
def ira_distributions_received_as_beneficiary(context):
    beneficiary = fact(
        context,
        "ira_distributions_received_as_beneficiary",
        type="boolean",
        label="Taxable amount of IRA distributions. If received as a beneficiary, mark an X in the box",
    )
    return value(
        beneficiary,
        evidence=[
            embedded(
                "9 Taxable amount of IRA distributions. If received as a beneficiary, mark an X in the box"
            )
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_2.field_11",
    type="money",
    mode="user_entry",
)
def taxable_ira_distributions(context):
    ira_distributions = fact(
        context,
        "taxable_ira_distributions",
        type="money",
        label="Taxable amount of IRA distributions",
    )
    return value(
        ira_distributions,
        evidence=[
            embedded("9 Taxable amount of IRA distributions.")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_2.field_12",
    type="boolean",
    mode="user_entry",
)
def pensions_annuities_received_as_beneficiary(context):
    beneficiary = fact(
        context,
        "pensions_annuities_received_as_beneficiary",
        type="boolean",
        label="Taxable amount of pensions and annuities. If received as a beneficiary, mark an X in the box",
    )
    return value(
        beneficiary,
        evidence=[
            embedded(
                "10 Taxable amount of pensions and annuities. If received as a beneficiary, mark an X in the box"
            )
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_2.field_13",
    type="money",
    mode="user_entry",
)
def taxable_pensions_and_annuities(context):
    pensions = fact(
        context,
        "taxable_pensions_and_annuities",
        type="money",
        label="Taxable amount of pensions and annuities",
    )
    return value(
        pensions,
        evidence=[
            embedded("10 Taxable amount of pensions and annuities.")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_2.field_14",
    type="money",
    mode="user_entry",
)
def rental_real_estate_royalties_partnerships_s_corps_trusts(context):
    rental_income = fact(
        context,
        "rental_real_estate_royalties_partnerships_s_corps_trusts",
        type="money",
        label="Rental real estate, royalties, partnerships, S corporations, trusts, etc. (submit copy of federal Schedule E, Form 1040)",
    )
    return value(
        rental_income,
        evidence=[
            embedded(
                "11 Rental real estate, royalties, partnerships, S corporations, trusts, etc. (submit copy of federal Schedule E, Form 1040)"
            )
        ],
    )

@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_2.field_15",
    type="money",
    mode="user_entry",
)
def rental_real_estate_included_in_line_11(context):
    rental_real_estate = fact(
        context,
        "rental_real_estate_included_in_line_11",
        type="money",
        label="Rental real estate included in line 11",
    )
    return value(
        rental_real_estate,
        evidence=[
            embedded("12 Rental real estate included in line 11")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_2.field_16",
    type="money",
    mode="user_entry",
)
def farm_income_or_loss(context):
    farm_income = fact(
        context,
        "farm_income_or_loss",
        type="money",
        label="Farm income or loss (submit a copy of federal Schedule F, Form 1040)",
    )
    return value(
        farm_income,
        evidence=[
            embedded(
                "13 Farm income or loss (submit a copy of federal Schedule F, Form 1040)"
            )
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_2.field_17",
    type="money",
    mode="user_entry",
)
def unemployment_compensation(context):
    unemployment = fact(
        context,
        "unemployment_compensation",
        type="money",
        label="Unemployment compensation",
    )
    return value(
        unemployment,
        evidence=[
            embedded("14 Unemployment compensation")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_2.field_18",
    type="money",
    mode="user_entry",
)
def taxable_social_security_benefits(context):
    ss_benefits = fact(
        context,
        "taxable_social_security_benefits",
        type="money",
        label="Taxable amount of Social Security benefits (also enter on line 27)",
    )
    return value(
        ss_benefits,
        evidence=[
            embedded(
                "15 Taxable amount of Social Security benefits (also enter on line 27)"
            )
        ],
    )

@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_2.field_19",
    type="text",
    mode="user_entry",
)
def other_income_description(context):
    description = fact(
        context,
        "other_income_description",
        type="text",
        label="Other income Identify:",
    )
    return value(
        description,
        evidence=[
            embedded("16 Other income Identify:")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_2.field_20",
    type="money",
    mode="user_entry",
)
def other_income(context):
    amount = fact(
        context,
        "other_income",
        type="money",
        label="Other income",
    )
    return value(
        amount,
        evidence=[
            embedded("16 Other income Identify:")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_2.field_21",
    type="money",
    mode="calculated",
    provides="total_federal_income",
)
def total_federal_income(context):
    line_1 = field(context, "ny.source_documents.it201_2025_fill_in.page_2.field_2", type="money", blank="zero")
    line_2 = field(context, "ny.source_documents.it201_2025_fill_in.page_2.field_3", type="money", blank="zero")
    line_3 = field(context, "ny.source_documents.it201_2025_fill_in.page_2.field_4", type="money", blank="zero")
    line_4 = field(context, "ny.source_documents.it201_2025_fill_in.page_2.field_5", type="money", blank="zero")
    line_5 = field(context, "ny.source_documents.it201_2025_fill_in.page_2.field_6", type="money", blank="zero")
    line_6 = field(context, "ny.source_documents.it201_2025_fill_in.page_2.field_7", type="money", blank="zero")
    line_7 = field(context, "ny.source_documents.it201_2025_fill_in.page_2.field_8", type="money", blank="zero")
    line_8 = field(context, "ny.source_documents.it201_2025_fill_in.page_2.field_9", type="money", blank="zero")
    line_9 = field(context, "ny.source_documents.it201_2025_fill_in.page_2.field_11", type="money", blank="zero")
    line_10 = field(context, "ny.source_documents.it201_2025_fill_in.page_2.field_13", type="money", blank="zero")
    line_11 = field(context, "ny.source_documents.it201_2025_fill_in.page_2.field_14", type="money", blank="zero")
    line_13 = field(context, "ny.source_documents.it201_2025_fill_in.page_2.field_16", type="money", blank="zero")
    line_14 = field(context, "ny.source_documents.it201_2025_fill_in.page_2.field_17", type="money", blank="zero")
    line_15 = field(context, "ny.source_documents.it201_2025_fill_in.page_2.field_18", type="money", blank="zero")
    line_16 = field(context, "ny.source_documents.it201_2025_fill_in.page_2.field_20", type="money", blank="zero")
    total = sum([
        line_1,
        line_2,
        line_3,
        line_4,
        line_5,
        line_6,
        line_7,
        line_8,
        line_9,
        line_10,
        line_11,
        line_13,
        line_14,
        line_15,
        line_16,
    ])
    return value(
        total,
        evidence=[
            embedded("17 Add lines 1 through 11 and 13 through 16")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_2.field_22",
    type="text",
    mode="user_entry",
)
def total_federal_adjustments_description(context):
    description = fact(
        context,
        "total_federal_adjustments_description",
        type="text",
        label="Total federal adjustments to income Identify:",
    )
    return value(
        description,
        evidence=[
            embedded("18 Total federal adjustments to income Identify:")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_2.field_23",
    type="money",
    mode="user_entry",
)
def total_federal_adjustments(context):
    amount = fact(
        context,
        "total_federal_adjustments",
        type="money",
        label="Total federal adjustments to income",
    )
    return value(
        amount,
        evidence=[
            embedded("18 Total federal adjustments to income Identify:")
        ],
    )

@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_2.field_24",
    type="money",
    mode="calculated",
    provides="federal_adjusted_gross_income",
)
def federal_adjusted_gross_income(context):
    line_17 = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_2.field_21",
        type="money",
        blank="zero",
    )
    line_18 = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_2.field_23",
        type="money",
        blank="zero",
    )
    return value(
        line_17 - line_18,
        evidence=[
            embedded("19 Federal adjusted gross income (subtract line 18 from line 17)")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_2.field_25",
    type="money",
    mode="user_entry",
)
def interest_income_non_nys_bonds(context):
    bonds = fact(
        context,
        "interest_income_non_nys_bonds",
        type="money",
        label="Interest income on state and local bonds and obligations (but not those of NYS or its local governments)",
    )
    return value(
        bonds,
        evidence=[
            embedded(
                "20 Interest income on state and local bonds and obligations (but not those of NYS or its local governments)"
            )
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_2.field_26",
    type="money",
    mode="user_entry",
)
def public_employee_414h_retirement_contributions(context):
    contributions = fact(
        context,
        "public_employee_414h_retirement_contributions",
        type="money",
        label="Public employee 414(h) retirement contributions from your wage and tax statements",
    )
    return value(
        contributions,
        evidence=[
            embedded(
                "21 Public employee 414(h) retirement contributions from your wage and tax statements"
            )
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_2.field_27",
    type="money",
    mode="user_entry",
)
def nys_529_college_savings_distributions(context):
    distributions = fact(
        context,
        "nys_529_college_savings_distributions",
        type="money",
        label="New York’s 529 college savings program distributions",
    )
    return value(
        distributions,
        evidence=[
            embedded("22 New York’s 529 college savings program distributions")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_2.field_28",
    type="money",
    mode="copied",
)
def other_additions(context):
    additions = semantic_value(
        context,
        "total_additions",
        type="money",
    )
    if additions is None:
        return no_value(
            evidence=[
                embedded("23 Other (Form IT-225, line 9)")
            ]
        )
    return value(
        additions,
        evidence=[
            embedded("23 Other (Form IT-225, line 9)")
        ],
    )

@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_2.field_29",
    type="money",
    mode="calculated",
    provides="federal_agi_plus_nys_additions",
)
def federal_agi_plus_nys_additions(context):
    line_19 = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_2.field_24",
        type="money",
        blank="zero",
    )
    line_20 = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_2.field_25",
        type="money",
        blank="zero",
    )
    line_21 = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_2.field_26",
        type="money",
        blank="zero",
    )
    line_22 = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_2.field_27",
        type="money",
        blank="zero",
    )
    line_23 = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_2.field_28",
        type="money",
        blank="zero",
    )
    total = sum([line_19, line_20, line_21, line_22, line_23])
    return value(
        total,
        evidence=[
            embedded("24 Add lines 19 through 23 24")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_2.field_30",
    type="money",
    mode="copied",
)
def taxable_refunds_credits_offsets_subtraction(context):
    line_4 = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_2.field_5",
        type="money",
    )
    amount = line_4 if line_4 is not None else fact(
        context,
        "taxable_refunds_credits_offsets_subtraction",
        type="money",
        label="Taxable refunds, credits, or offsets of state and local income taxes (from line 4)",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded(
                    "25 Taxable refunds, credits, or offsets of state and local income taxes (from line 4) 25"
                )
            ]
        )
    return value(
        amount,
        evidence=[
            embedded(
                "25 Taxable refunds, credits, or offsets of state and local income taxes (from line 4) 25"
            )
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_2.field_31",
    type="money",
    mode="user_entry",
)
def pensions_nys_local_federal_government(context):
    pensions = fact(
        context,
        "pensions_nys_local_federal_government",
        type="money",
        label="Pensions of NYS and local governments and the federal government",
    )
    return value(
        pensions,
        evidence=[
            embedded(
                "26 Pensions of NYS and local governments and the federal government 26"
            )
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_2.field_32",
    type="money",
    mode="copied",
)
def taxable_social_security_benefits_subtraction(context):
    line_15 = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_2.field_18",
        type="money",
    )
    amount = line_15 if line_15 is not None else fact(
        context,
        "taxable_social_security_benefits_subtraction",
        type="money",
        label="Taxable amount of Social Security benefits (from line 15)",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded(
                    "27 Taxable amount of Social Security benefits (from line 15) 27"
                )
            ]
        )
    return value(
        amount,
        evidence=[
            embedded(
                "27 Taxable amount of Social Security benefits (from line 15) 27"
            )
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_2.field_33",
    type="money",
    mode="user_entry",
)
def interest_income_us_government_bonds(context):
    interest = fact(
        context,
        "interest_income_us_government_bonds",
        type="money",
        label="Interest income on U.S. government bonds",
    )
    return value(
        interest,
        evidence=[
            embedded("28 Interest income on U.S. government bonds 28")
        ],
    )

@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_2.field_34",
    type="money",
    mode="user_entry",
)
def pension_and_annuity_income_exclusion(context):
    pension = fact(
        context,
        "pension_and_annuity_income_exclusion",
        type="money",
        label="Pension and annuity income exclusion",
    )
    return value(
        pension,
        evidence=[
            embedded("29 Pension and annuity income exclusion 29")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_2.field_35",
    type="money",
    mode="user_entry",
)
def nys_529_college_savings_deduction(context):
    deduction = fact(
        context,
        "nys_529_college_savings_deduction",
        type="money",
        label="New York’s 529 college savings program deduction/earnings.",
    )
    return value(
        deduction,
        evidence=[
            embedded("30 New York’s 529 college savings program deduction/earnings. 30")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_2.field_36",
    type="money",
    mode="copied",
)
def other_subtractions_line_31(context):
    subtractions = semantic_value(
        context,
        "other_subtractions",
        type="money",
    )
    if subtractions is None:
        return no_value(
            evidence=[
                embedded("31 Other (Form IT-225, line 18).................................................. 31")
            ]
        )
    return value(
        subtractions,
        evidence=[
            embedded("31 Other (Form IT-225, line 18).................................................. 31")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_2.field_37",
    type="money",
    mode="calculated",
    provides="total_nys_subtractions",
)
def total_nys_subtractions(context):
    line_25 = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_2.field_30",
        type="money",
        blank="zero",
    )
    line_26 = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_2.field_31",
        type="money",
        blank="zero",
    )
    line_27 = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_2.field_32",
        type="money",
        blank="zero",
    )
    line_28 = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_2.field_33",
        type="money",
        blank="zero",
    )
    line_29 = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_2.field_34",
        type="money",
        blank="zero",
    )
    line_30 = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_2.field_35",
        type="money",
        blank="zero",
    )
    line_31 = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_2.field_36",
        type="money",
        blank="zero",
    )
    total = sum([
        line_25,
        line_26,
        line_27,
        line_28,
        line_29,
        line_30,
        line_31,
    ])
    return value(
        total,
        evidence=[
            embedded("32 Add lines 25 through 31 32")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_2.field_38",
    type="money",
    mode="calculated",
    provides="new_york_adjusted_gross_income",
)
def new_york_adjusted_gross_income(context):
    line_24 = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_2.field_29",
        type="money",
        blank="zero",
    )
    line_32 = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_2.field_37",
        type="money",
        blank="zero",
    )
    return value(
        line_24 - line_32,
        evidence=[
            embedded("33 New York adjusted gross income (subtract line 32 from line 24) 33")
        ],
    )

@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_2.field_39",
    type="choice",
    mode="choice",
)
def deduction_type_standard(context):
    selected = choice(
        context,
        "deduction_type",
        label="Mark an X in the appropriate box: Standard",
        options={
            "itemized": "Itemized",
            "standard": "Standard",
        },
    )
    if selected == "standard":
        return value("standard", evidence=[embedded("Standard")])
    return no_value(evidence=[embedded("Standard")])


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_2.field_40",
    type="choice",
    mode="choice",
)
def deduction_type_itemized(context):
    selected = choice(
        context,
        "deduction_type",
        label="Mark an X in the appropriate box: Itemized",
        options={
            "itemized": "Itemized",
            "standard": "Standard",
        },
    )
    if selected == "itemized":
        return value("itemized", evidence=[embedded("Itemized")])
    return no_value(evidence=[embedded("Itemized")])


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_2.field_41",
    type="money",
    mode="calculated",
    provides="standard_or_itemized_deduction",
)
def standard_or_itemized_deduction(context):
    table_status = "single"
    if field(context, "ny.source_documents.it201_2025_fill_in.page_1.field_29", type="choice") == "married_filing_jointly":
        table_status = "married_filing_jointly"
    elif field(context, "ny.source_documents.it201_2025_fill_in.page_1.field_30", type="choice") == "married_filing_separately":
        table_status = "married_filing_separately"
    elif field(context, "ny.source_documents.it201_2025_fill_in.page_1.field_31", type="choice") == "head_of_household":
        table_status = "head_of_household"
    elif field(context, "ny.source_documents.it201_2025_fill_in.page_1.field_32", type="choice") == "qualifying_surviving_spouse":
        table_status = "qualifying_surviving_spouse"

    dependent_yes = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_1.field_35",
        type="choice",
    )
    is_dependent = dependent_yes == "yes"

    std_deduction = lookup(
        context,
        "ny.formit201.standard_deduction_table",
        keys=[table_status, is_dependent],
        type="money",
        column="standard_deduction",
    )
    if std_deduction is None and is_dependent:
        std_deduction = lookup(
            context,
            "ny.formit201.standard_deduction_table",
            keys=[table_status, False],
            type="money",
            column="standard_deduction",
        )
    if std_deduction is None and is_dependent:
        std_deduction = dollars(3100)

    itemized_deduction = semantic_value(
        context,
        "new_york_state_itemized_deduction",
        type="money",
    )
    selected_deduction = choice(
        context,
        "deduction_type",
        label="Mark an X in the appropriate box: Standard",
        options={
            "itemized": "Itemized",
            "standard": "Standard",
        },
    )
    ev_larger = instruction(
        "ny.source_documents.it201i_2025.section_0025",
        "enter the larger of the Standard\nor Itemized deduction on line 34",
    )
    ev_std_tbl = instruction(
        "ny.source_documents.it201i_2025.section_0026",
        "Standard deduction\n(enter on line 34)",
    )
    ev_box = embedded("Mark an X in the appropriate box: Standard - or - Itemized 34 .00")

    if selected_deduction == "standard":
        if std_deduction is None:
            return no_value(evidence=[ev_std_tbl, ev_box])
        return value(std_deduction, evidence=[ev_std_tbl, ev_box])

    if selected_deduction == "itemized":
        if itemized_deduction is not None:
            if (
                table_status != "married_filing_separately"
                and std_deduction is not None
                and std_deduction > itemized_deduction
            ):
                return value(std_deduction, evidence=[ev_larger, ev_std_tbl, ev_box])
            return value(itemized_deduction, evidence=[ev_larger, ev_box])
        if std_deduction is not None:
            return value(std_deduction, evidence=[ev_larger, ev_std_tbl, ev_box])
        return no_value(evidence=[ev_larger, ev_box])

    # Auto-select max(standard, itemized) when deduction_type is omitted
    if itemized_deduction is not None and std_deduction is not None:
        if itemized_deduction > std_deduction:
            return value(itemized_deduction, evidence=[ev_larger, ev_box])
        return value(std_deduction, evidence=[ev_larger, ev_std_tbl, ev_box])
    if itemized_deduction is not None:
        return value(itemized_deduction, evidence=[ev_larger, ev_box])
    if std_deduction is None:
        return no_value(evidence=[ev_std_tbl, ev_box])
    return value(std_deduction, evidence=[ev_std_tbl, ev_box])

@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_2.field_42",
    type="money",
    mode="calculated",
    provides="nys_agi_less_deductions",
)
def nys_agi_less_deductions(context):
    line_33 = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_2.field_38",
        type="money",
    )
    line_34 = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_2.field_41",
        type="money",
        blank="zero",
    )
    source = embedded("35 Subtract line 34 from line 33 (if line 34 is more than line 33, enter 0)")
    if line_33 is None:
        return no_value(evidence=[source])
    if line_34 > line_33:
        return value(dollars(0), evidence=[source])
    return value(line_33 - line_34, evidence=[source])


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_2.field_43",
    type="money",
    mode="calculated",
    provides="dependent_exemption_amount",
)
def dependent_exemption_amount(context):
    dep_1 = field(context, "ny.source_documents.it201_2025_fill_in.page_1.field_52", type="text")
    dep_2 = field(context, "ny.source_documents.it201_2025_fill_in.page_1.field_58", type="text")
    dep_3 = field(context, "ny.source_documents.it201_2025_fill_in.page_1.field_64", type="text")
    dep_4 = field(context, "ny.source_documents.it201_2025_fill_in.page_1.field_70", type="text")
    dep_5 = field(context, "ny.source_documents.it201_2025_fill_in.page_1.field_76", type="text")
    dep_6 = field(context, "ny.source_documents.it201_2025_fill_in.page_1.field_82", type="text")
    dep_7 = field(context, "ny.source_documents.it201_2025_fill_in.page_1.field_88", type="text")

    count = 0
    for dep in [dep_1, dep_2, dep_3, dep_4, dep_5, dep_6, dep_7]:
        if dep is not None and dep != "":
            count = count + 1
    dep_count = fact(context, "dependents_count", type="whole_number", label="Number of dependents")
    if dep_count is not None and dep_count > count:
        count = dep_count

    source = embedded(
        "36 Dependent exemption amount (multiply the number of dependents listed in item H by 1,000)"
    )
    return value(count * dollars(1000), evidence=[source])


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_2.field_44",
    type="money",
    mode="calculated",
    provides="taxable_income",
)
def taxable_income(context):
    line_35 = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_2.field_42",
        type="money",
    )
    line_36 = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_2.field_43",
        type="money",
        blank="zero",
    )
    if line_35 is None:
        return no_value(
            evidence=[
                embedded("37 Taxable income (subtract line 36 from line 35)")
            ]
        )
    if line_36 > line_35:
        return no_value(
            evidence=[
                instruction(
                    "ny.source_documents.it201i_2025.section_0027",
                    "If line 36 is more\nthan line 35, leave line 37 and line 38 blank.",
                )
            ]
        )
    return value(
        line_35 - line_36,
        evidence=[
            embedded("37 Taxable income (subtract line 36 from line 35)")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_3.field_1",
    type="text",
    mode="user_entry",
)
def names_as_shown_on_page_1(context):
    names = fact(
        context,
        "names_as_shown_on_page_1",
        type="text",
        label="Names as shown on page 1",
    )
    return value(
        names,
        evidence=[
            embedded("Names as shown on page 1")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_3.field_2",
    type="text",
    mode="user_entry",
)
def taxpayer_ssn_page_3(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your Social Security number",
    )
    return value(
        ssn,
        evidence=[
            embedded("Your Social Security number")
        ],
    )

@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_3.field_3",
    type="money",
    mode="copied",
)
def taxable_income_page_3(context):
    taxable_inc = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_2.field_44",
        type="money",
    )
    if taxable_inc is None:
        return no_value(
            evidence=[
                embedded("38 Taxable income (from line 37 on page 2)")
            ]
        )
    return value(
        taxable_inc,
        evidence=[
            embedded("38 Taxable income (from line 37 on page 2)")
        ],
    )

@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_3.field_4",
    type="money",
    mode="calculated",
    provides="nys_tax",
)
def nys_tax(context):
    line_33 = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_2.field_38",
        type="money",
    )
    line_38 = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_3.field_3",
        type="money",
    )
    if line_33 is None:
        return no_value(evidence=[embedded("39 NYS tax on line 38 amount")])

    table_status = "single"
    if field(context, "ny.source_documents.it201_2025_fill_in.page_1.field_29", type="choice") == "married_filing_jointly":
        table_status = "married_filing_jointly"
    elif field(context, "ny.source_documents.it201_2025_fill_in.page_1.field_30", type="choice") == "married_filing_separately":
        table_status = "married_filing_separately"
    elif field(context, "ny.source_documents.it201_2025_fill_in.page_1.field_31", type="choice") == "head_of_household":
        table_status = "head_of_household"
    elif field(context, "ny.source_documents.it201_2025_fill_in.page_1.field_32", type="choice") == "qualifying_surviving_spouse":
        table_status = "qualifying_surviving_spouse"

    taxable_income = dollars(0) if line_38 is None else max(dollars(0), line_38)
    if taxable_income <= dollars(0):
        return value(dollars(0), evidence=[embedded("39 NYS tax on line 38 amount")])

    ev_agi_107650 = instruction("ny.source_documents.it201i_2025.section_0075", "income is $107,650 or\nless (line 33)")
    ev_line38_less_65k = instruction("ny.source_documents.it201i_2025.section_0075", "is less than $65,000\n(line 38)")
    ev_line38_65k_more = instruction("ny.source_documents.it201i_2025.section_0075", "is $65,000 or more\n(line 38)")
    ev_tax_table = instruction("ny.source_documents.it201i_2025.section_0075", "NYS tax table")
    ev_rate_sched = instruction("ny.source_documents.it201i_2025.section_0075", "NYS tax rate\nschedule")
    ev_line39 = embedded("39 NYS tax on line 38 amount")

    if line_33 <= dollars(107650):
        if taxable_income < dollars(65000):
            table_tax = lookup(
                context,
                "ny.formit201.nys_tax_table",
                keys=[taxable_income, table_status],
                type="money",
                column="tax",
            )
            if table_tax is None:
                return no_value(evidence=[ev_agi_107650, ev_line38_less_65k, ev_tax_table, ev_line39])
            return value(table_tax, evidence=[ev_agi_107650, ev_line38_less_65k, ev_tax_table, ev_line39])
        else:
            base_tax = lookup(
                context,
                "ny.formit201.nys_tax_rate_schedule",
                keys=[table_status, taxable_income],
                type="money",
                column="base_tax",
            )
            rate = lookup(
                context,
                "ny.formit201.nys_tax_rate_schedule",
                keys=[table_status, taxable_income],
                type="rate",
                column="rate",
            )
            excess_over = lookup(
                context,
                "ny.formit201.nys_tax_rate_schedule",
                keys=[table_status, taxable_income],
                type="money",
                column="excess_over",
            )
            if base_tax is None or rate is None or excess_over is None:
                return no_value(evidence=[ev_agi_107650, ev_line38_65k_more, ev_rate_sched, ev_line39])
            schedule_tax = round_dollars(base_tax + rate * (taxable_income - excess_over))
            return value(schedule_tax, evidence=[ev_agi_107650, ev_line38_65k_more, ev_rate_sched, ev_line39])

    ev_25m = instruction("ny.source_documents.it201i_2025.section_0078", "is more\nthan $25,000,000")
    ev_rate_109 = instruction("ny.source_documents.it201i_2025.section_0078", "Multiply line 1 by 10.9% (0.109)")
    if line_33 > dollars(25000000):
        return value(round_dollars(taxable_income * 0.109), evidence=[ev_25m, ev_rate_109, ev_line39])

    base_tax = lookup(
        context,
        "ny.formit201.nys_tax_rate_schedule",
        keys=[table_status, taxable_income],
        type="money",
        column="base_tax",
    )
    rate = lookup(
        context,
        "ny.formit201.nys_tax_rate_schedule",
        keys=[table_status, taxable_income],
        type="rate",
        column="rate",
    )
    excess_over = lookup(
        context,
        "ny.formit201.nys_tax_rate_schedule",
        keys=[table_status, taxable_income],
        type="money",
        column="excess_over",
    )
    schedule_tax = round_dollars(base_tax + rate * (taxable_income - excess_over))

    ev_div_50k = instruction("ny.source_documents.it201i_2025.section_0078", "Divide line 6 by $50,000 and round the")
    ev_stop_157650 = instruction("ny.source_documents.it201i_2025.section_0078", "line 1 amount is $157,650 or more")

    if table_status == "married_filing_jointly" or table_status == "qualifying_surviving_spouse":
        ev_ws1 = instruction("ny.source_documents.it201i_2025.section_0078", "income (line 38) is $161,550 or less")
        ev_rate_055 = instruction("ny.source_documents.it201i_2025.section_0078", "Multiply line 2 by 5.5% (0.055)")
        if taxable_income <= dollars(161550):
            if line_33 >= dollars(157650):
                return value(round_dollars(taxable_income * 0.055), evidence=[ev_ws1, ev_rate_055, ev_stop_157650, ev_line39])
            line_3 = taxable_income * 0.055
            line_5 = line_3 - schedule_tax
            line_6 = line_33 - dollars(107650)
            line_7 = round_cents(dollars(100) * (line_6 / dollars(50000))) / dollars(100)
            line_8 = line_5 * line_7
            return value(round_dollars(schedule_tax + line_8), evidence=[ev_ws1, ev_rate_055, ev_div_50k, ev_line39])
        elif taxable_income <= dollars(323200):
            ev_ws2 = instruction("ny.source_documents.it201i_2025.section_0078", "not more than\n$323,200")
            ev_base_333 = instruction("ny.source_documents.it201i_2025.section_0078", "4 Recapture Base amount.................................. 4\n333")
            ev_ben_807 = instruction("ny.source_documents.it201i_2025.section_0078", "5 Incremental Benefit amount............................. 5\n807")
            line_6 = line_33 - dollars(161550)
            line_7 = min(line_6, dollars(50000))
            line_8 = round_cents(dollars(100) * (line_7 / dollars(50000))) / dollars(100)
            line_9 = dollars(807) * line_8
            return value(round_dollars(schedule_tax + dollars(333) + line_9), evidence=[ev_ws2, ev_base_333, ev_ben_807, ev_div_50k, ev_line39])
        elif taxable_income <= dollars(2155350):
            ev_ws3 = instruction("ny.source_documents.it201i_2025.section_0078", "not more\nthan $2,155,350")
            ev_base_1140 = instruction("ny.source_documents.it201i_2025.section_0078", "4 Recapture Base amount ................................. 4\n1,140")
            ev_ben_2747 = instruction("ny.source_documents.it201i_2025.section_0078", "5 Incremental Benefit amount ............................ 5\n2,747")
            line_6 = line_33 - dollars(323200)
            line_7 = min(line_6, dollars(50000))
            line_8 = round_cents(dollars(100) * (line_7 / dollars(50000))) / dollars(100)
            line_9 = dollars(2747) * line_8
            return value(round_dollars(schedule_tax + dollars(1140) + line_9), evidence=[ev_ws3, ev_base_1140, ev_ben_2747, ev_div_50k, ev_line39])
        elif taxable_income <= dollars(5000000):
            ev_ws4 = instruction("ny.source_documents.it201i_2025.section_0078", "not more\nthan $5,000,000")
            ev_base_3887 = instruction("ny.source_documents.it201i_2025.section_0078", "4 Recapture Base amount ................................. 4\n3,887")
            ev_ben_60350 = instruction("ny.source_documents.it201i_2025.section_0078", "5 Incremental Benefit amount ............................ 5\n60,350")
            line_6 = line_33 - dollars(2155350)
            line_7 = min(line_6, dollars(50000))
            line_8 = round_cents(dollars(100) * (line_7 / dollars(50000))) / dollars(100)
            line_9 = dollars(60350) * line_8
            return value(round_dollars(schedule_tax + dollars(3887) + line_9), evidence=[ev_ws4, ev_base_3887, ev_ben_60350, ev_div_50k, ev_line39])
        else:
            ev_ws5 = instruction("ny.source_documents.it201i_2025.section_0078", "excess of line 1 over $5,000,000.")
            ev_base_64237 = instruction("ny.source_documents.it201i_2025.section_0078", "4 Recapture Base amount ................................. 4 64,237")
            ev_ben_32500 = instruction("ny.source_documents.it201i_2025.section_0078", "5 Incremental Benefit amount .......................... 5\n32,500")
            line_6 = line_33 - dollars(5000000)
            line_7 = min(line_6, dollars(50000))
            line_8 = round_cents(dollars(100) * (line_7 / dollars(50000))) / dollars(100)
            line_9 = dollars(32500) * line_8
            return value(round_dollars(schedule_tax + dollars(64237) + line_9), evidence=[ev_ws5, ev_base_64237, ev_ben_32500, ev_div_50k, ev_line39])

    elif table_status == "single" or table_status == "married_filing_separately":
        ev_ws7 = instruction("ny.source_documents.it201i_2025.section_0078", "income (line 38) is $215,400 or less")
        ev_rate_06 = instruction("ny.source_documents.it201i_2025.section_0078", "Multiply line 2 by 6% (0.06)")
        if taxable_income <= dollars(215400):
            if line_33 >= dollars(157650):
                return value(round_dollars(taxable_income * 0.06), evidence=[ev_ws7, ev_rate_06, ev_stop_157650, ev_line39])
            line_3 = taxable_income * 0.06
            line_5 = line_3 - schedule_tax
            line_6 = line_33 - dollars(107650)
            line_7 = round_cents(dollars(100) * (line_6 / dollars(50000))) / dollars(100)
            line_8 = line_5 * line_7
            return value(round_dollars(schedule_tax + line_8), evidence=[ev_ws7, ev_rate_06, ev_div_50k, ev_line39])
        elif taxable_income <= dollars(1077550):
            ev_ws8 = instruction("ny.source_documents.it201i_2025.section_0078", "not more\nthan $1,077,550")
            ev_base_568 = instruction("ny.source_documents.it201i_2025.section_0078", "4 Recapture Base amount.................................. 4\n568")
            ev_ben_1831 = instruction("ny.source_documents.it201i_2025.section_0078", "5 Incremental Benefit amount ............................ 5\n1,831")
            line_6 = line_33 - dollars(215400)
            line_7 = min(line_6, dollars(50000))
            line_8 = round_cents(dollars(100) * (line_7 / dollars(50000))) / dollars(100)
            line_9 = dollars(1831) * line_8
            return value(round_dollars(schedule_tax + dollars(568) + line_9), evidence=[ev_ws8, ev_base_568, ev_ben_1831, ev_div_50k, ev_line39])
        elif taxable_income <= dollars(5000000):
            ev_ws9 = instruction("ny.source_documents.it201i_2025.section_0078", "not more\nthan $5,000,000")
            ev_base_2399 = instruction("ny.source_documents.it201i_2025.section_0078", "4 Recapture Base amount ................................. 4\n2,399")
            ev_ben_30172 = instruction("ny.source_documents.it201i_2025.section_0078", "5 Incremental Benefit amount ............................ 5\n30,172")
            line_6 = line_33 - dollars(1077550)
            line_7 = min(line_6, dollars(50000))
            line_8 = round_cents(dollars(100) * (line_7 / dollars(50000))) / dollars(100)
            line_9 = dollars(30172) * line_8
            return value(round_dollars(schedule_tax + dollars(2399) + line_9), evidence=[ev_ws9, ev_base_2399, ev_ben_30172, ev_div_50k, ev_line39])
        else:
            ev_ws10 = instruction("ny.source_documents.it201i_2025.section_0078", "excess of line 1 over $5,000,000")
            ev_base_32571 = instruction("ny.source_documents.it201i_2025.section_0078", "4 Recapture Base amount ................................. 4 32,571")
            ev_ben_32500_s = instruction("ny.source_documents.it201i_2025.section_0078", "5 Incremental Benefit amount .......................... 5\n32,500")
            line_6 = line_33 - dollars(5000000)
            line_7 = min(line_6, dollars(50000))
            line_8 = round_cents(dollars(100) * (line_7 / dollars(50000))) / dollars(100)
            line_9 = dollars(32500) * line_8
            return value(round_dollars(schedule_tax + dollars(32571) + line_9), evidence=[ev_ws10, ev_base_32571, ev_ben_32500_s, ev_div_50k, ev_line39])

    else:
        ev_ws12 = instruction("ny.source_documents.it201i_2025.section_0078", "income (line 38) is $269,300 or less")
        ev_rate_06_h = instruction("ny.source_documents.it201i_2025.section_0078", "Multiply line 2 by 6% (0.06)")
        if taxable_income <= dollars(269300):
            if line_33 >= dollars(157650):
                return value(round_dollars(taxable_income * 0.06), evidence=[ev_ws12, ev_rate_06_h, ev_stop_157650, ev_line39])
            line_3 = taxable_income * 0.06
            line_5 = line_3 - schedule_tax
            line_6 = line_33 - dollars(107650)
            line_7 = round_cents(dollars(100) * (line_6 / dollars(50000))) / dollars(100)
            line_8 = line_5 * line_7
            return value(round_dollars(schedule_tax + line_8), evidence=[ev_ws12, ev_rate_06_h, ev_div_50k, ev_line39])
        elif taxable_income <= dollars(1616450):
            ev_ws13 = instruction("ny.source_documents.it201i_2025.section_0078", "not more\nthan $1,616,450")
            ev_base_787 = instruction("ny.source_documents.it201i_2025.section_0078", "4 Recapture Base amount ................................. 4\n787")
            ev_ben_2289 = instruction("ny.source_documents.it201i_2025.section_0078", "5 Incremental Benefit amount ............................ 5\n2,289")
            line_6 = line_33 - dollars(269300)
            line_7 = min(line_6, dollars(50000))
            line_8 = round_cents(dollars(100) * (line_7 / dollars(50000))) / dollars(100)
            line_9 = dollars(2289) * line_8
            return value(round_dollars(schedule_tax + dollars(787) + line_9), evidence=[ev_ws13, ev_base_787, ev_ben_2289, ev_div_50k, ev_line39])
        elif taxable_income <= dollars(5000000):
            ev_ws14 = instruction("ny.source_documents.it201i_2025.section_0078", "not more\nthan $5,000,000")
            ev_base_3076 = instruction("ny.source_documents.it201i_2025.section_0078", "4 Recapture Base amount ................................. 4\n3,076")
            ev_ben_45261 = instruction("ny.source_documents.it201i_2025.section_0078", "5 Incremental Benefit amount ............................ 5\n45,261")
            line_6 = line_33 - dollars(1616450)
            line_7 = min(line_6, dollars(50000))
            line_8 = round_cents(dollars(100) * (line_7 / dollars(50000))) / dollars(100)
            line_9 = dollars(45261) * line_8
            return value(round_dollars(schedule_tax + dollars(3076) + line_9), evidence=[ev_ws14, ev_base_3076, ev_ben_45261, ev_div_50k, ev_line39])
        else:
            ev_ws15 = instruction("ny.source_documents.it201i_2025.section_0078", "excess of line 1 over $5,000,000")
            ev_base_48337 = instruction("ny.source_documents.it201i_2025.section_0078", "4 Recapture Base amount ................................. 4 48,337")
            ev_ben_32500_h = instruction("ny.source_documents.it201i_2025.section_0078", "5 Incremental Benefit amount .......................... 5\n32,500")
            line_6 = line_33 - dollars(5000000)
            line_7 = min(line_6, dollars(50000))
            line_8 = round_cents(dollars(100) * (line_7 / dollars(50000))) / dollars(100)
            line_9 = dollars(32500) * line_8
            return value(round_dollars(schedule_tax + dollars(48337) + line_9), evidence=[ev_ws15, ev_base_48337, ev_ben_32500_h, ev_div_50k, ev_line39])

@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_3.field_5",
    type="money",
    mode="calculated",
    provides="nys_household_credit",
)
def nys_household_credit(context):
    claimed_as_dep = (
        field(
            context,
            "ny.source_documents.it201_2025_fill_in.page_1.field_35",
            type="choice",
        )
        == "yes"
    )
    if claimed_as_dep:
        return no_value(
            evidence=[
                instruction(
                    "ny.source_documents.it201i_2025.section_0028",
                    "you do not qualify for this credit. Continue with line 41.",
                ),
                embedded("40 NYS household credit"),
            ]
        )

    line_19 = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_2.field_24",
        type="money",
    )
    if line_19 is None:
        return no_value(evidence=[embedded("40 NYS household credit")])

    status_single = (
        field(
            context,
            "ny.source_documents.it201_2025_fill_in.page_1.field_28",
            type="choice",
        )
        == "single"
    )
    status_mfj = (
        field(
            context,
            "ny.source_documents.it201_2025_fill_in.page_1.field_29",
            type="choice",
        )
        == "married_filing_jointly"
    )
    status_mfs = (
        field(
            context,
            "ny.source_documents.it201_2025_fill_in.page_1.field_30",
            type="choice",
        )
        == "married_filing_separately"
    )
    status_hoh = (
        field(
            context,
            "ny.source_documents.it201_2025_fill_in.page_1.field_31",
            type="choice",
        )
        == "head_of_household"
    )
    status_qss = (
        field(
            context,
            "ny.source_documents.it201_2025_fill_in.page_1.field_32",
            type="choice",
        )
        == "qualifying_surviving_spouse"
    )

    ev_table1 = instruction(
        "ny.source_documents.it201i_2025.section_0028",
        "household credit table 1.",
    )
    ev_agi_note = instruction(
        "ny.source_documents.it201i_2025.section_0032",
        "For most taxpayers, federal adjusted gross income is the amount from Form IT-201, line 19.",
    )
    ev_line40 = embedded("40 NYS household credit")

    if status_single or (not status_mfj and not status_mfs and not status_hoh and not status_qss):
        credit = lookup(
            context,
            "ny.formit201.nys_household_credit_table_1",
            keys=[line_19],
            type="money",
            column="credit_amount",
        )
        if credit is None or credit <= dollars(0):
            return no_value(evidence=[ev_table1, ev_agi_note, ev_line40])
        return value(credit, evidence=[ev_table1, ev_agi_note, ev_line40])

    dep_count = 0
    for dep in [
        field(context, "ny.source_documents.it201_2025_fill_in.page_1.field_52", type="text"),
        field(context, "ny.source_documents.it201_2025_fill_in.page_1.field_58", type="text"),
        field(context, "ny.source_documents.it201_2025_fill_in.page_1.field_64", type="text"),
        field(context, "ny.source_documents.it201_2025_fill_in.page_1.field_70", type="text"),
        field(context, "ny.source_documents.it201_2025_fill_in.page_1.field_76", type="text"),
        field(context, "ny.source_documents.it201_2025_fill_in.page_1.field_82", type="text"),
        field(context, "ny.source_documents.it201_2025_fill_in.page_1.field_88", type="text"),
    ]:
        if dep is not None and dep != "":
            dep_count = dep_count + 1
    dep_count_fact = fact(context, "dependents_count", type="whole_number", label="Number of dependents")
    if dep_count_fact is not None and dep_count_fact > dep_count:
        dep_count = dep_count_fact

    cur_1 = 1
    cur_2 = cur_1 + 1
    cur_3 = cur_2 + 1
    cur_4 = cur_3 + 1
    cur_5 = cur_4 + 1
    cur_6 = cur_5 + 1
    cur_7 = cur_6 + 1

    if status_mfs:
        ev_table3 = instruction(
            "ny.source_documents.it201i_2025.section_0028",
            "New York State household credit table 3.",
        )
        sp_fagi_hc = fact(context, "spouse_federal_agi", type="money", label="Spouse's federal AGI (for MFS household credit Table 3/6)") or dollars(0)
        sp_deps_hc = fact(context, "spouse_dependents_count", type="whole_number", label="Spouse's dependents count (for MFS household credit Table 3/6)") or 0
        line_19_mfs = line_19 + sp_fagi_hc
        num_persons = dep_count + sp_deps_hc + 1 + 1
        credit = None
        if num_persons == cur_1:
            credit = lookup(
                context,
                "ny.formit201.nys_household_credit_table_3",
                keys=[line_19_mfs],
                type="money",
                column="credit_1",
            )
        elif num_persons == cur_2:
            credit = lookup(
                context,
                "ny.formit201.nys_household_credit_table_3",
                keys=[line_19_mfs],
                type="money",
                column="credit_2",
            )
        elif num_persons == cur_3:
            credit = lookup(
                context,
                "ny.formit201.nys_household_credit_table_3",
                keys=[line_19_mfs],
                type="money",
                column="credit_3",
            )
        elif num_persons == cur_4:
            credit = lookup(
                context,
                "ny.formit201.nys_household_credit_table_3",
                keys=[line_19_mfs],
                type="money",
                column="credit_4",
            )
        elif num_persons == cur_5:
            credit = lookup(
                context,
                "ny.formit201.nys_household_credit_table_3",
                keys=[line_19_mfs],
                type="money",
                column="credit_5",
            )
        elif num_persons == cur_6:
            credit = lookup(
                context,
                "ny.formit201.nys_household_credit_table_3",
                keys=[line_19_mfs],
                type="money",
                column="credit_6",
            )
        elif num_persons == cur_7:
            credit = lookup(
                context,
                "ny.formit201.nys_household_credit_table_3",
                keys=[line_19_mfs],
                type="money",
                column="credit_7",
            )
        else:
            ev_note3 = instruction(
                "ny.source_documents.it201i_2025.section_0032",
                "For each individual over 7, add the amount in this column to the column 7 amount.",
            )
            c7 = lookup(
                context,
                "ny.formit201.nys_household_credit_table_3",
                keys=[line_19_mfs],
                type="money",
                column="credit_7",
            )
            c_add = lookup(
                context,
                "ny.formit201.nys_household_credit_table_3",
                keys=[line_19_mfs],
                type="money",
                column="credit_over_7_add",
            )
            if c7 is None or c_add is None:
                return no_value(evidence=[ev_table3, ev_note3, ev_agi_note, ev_line40])
            credit = c7 + (num_persons - cur_7) * c_add
            return value(credit, evidence=[ev_table3, ev_note3, ev_agi_note, ev_line40])

        if credit is None:
            return no_value(evidence=[ev_table3, ev_agi_note, ev_line40])
        return value(credit, evidence=[ev_table3, ev_agi_note, ev_line40])

    ev_table2 = instruction(
        "ny.source_documents.it201i_2025.section_0028",
        "credit table 2.",
    )
    if status_mfj:
        num_persons = dep_count + 1 + 1
    else:
        num_persons = dep_count + 1

    credit = None
    if num_persons == cur_1:
        credit = lookup(
            context,
            "ny.formit201.nys_household_credit_table_2",
            keys=[line_19],
            type="money",
            column="credit_1",
        )
    elif num_persons == cur_2:
        credit = lookup(
            context,
            "ny.formit201.nys_household_credit_table_2",
            keys=[line_19],
            type="money",
            column="credit_2",
        )
    elif num_persons == cur_3:
        credit = lookup(
            context,
            "ny.formit201.nys_household_credit_table_2",
            keys=[line_19],
            type="money",
            column="credit_3",
        )
    elif num_persons == cur_4:
        credit = lookup(
            context,
            "ny.formit201.nys_household_credit_table_2",
            keys=[line_19],
            type="money",
            column="credit_4",
        )
    elif num_persons == cur_5:
        credit = lookup(
            context,
            "ny.formit201.nys_household_credit_table_2",
            keys=[line_19],
            type="money",
            column="credit_5",
        )
    elif num_persons == cur_6:
        credit = lookup(
            context,
            "ny.formit201.nys_household_credit_table_2",
            keys=[line_19],
            type="money",
            column="credit_6",
        )
    elif num_persons == cur_7:
        credit = lookup(
            context,
            "ny.formit201.nys_household_credit_table_2",
            keys=[line_19],
            type="money",
            column="credit_7",
        )
    else:
        ev_note3 = instruction(
            "ny.source_documents.it201i_2025.section_0032",
            "For each individual over 7, add the amount in this column to the column 7 amount.",
        )
        c7 = lookup(
            context,
            "ny.formit201.nys_household_credit_table_2",
            keys=[line_19],
            type="money",
            column="credit_7",
        )
        c_add = lookup(
            context,
            "ny.formit201.nys_household_credit_table_2",
            keys=[line_19],
            type="money",
            column="credit_over_7_add",
        )
        if c7 is None or c_add is None:
            return no_value(evidence=[ev_table2, ev_note3, ev_agi_note, ev_line40])
        credit = c7 + (num_persons - cur_7) * c_add
        return value(credit, evidence=[ev_table2, ev_note3, ev_agi_note, ev_line40])

    if credit is None:
        return no_value(evidence=[ev_table2, ev_agi_note, ev_line40])
    return value(credit, evidence=[ev_table2, ev_agi_note, ev_line40])

@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_3.field_6",
    type="money",
    mode="copied",
)
def resident_credit_line_41(context):
    credit_r = semantic_value(context, "resident_credit_allowable", type="money")
    credit_c = semantic_value(context, "allowable_resident_credit", type="money")
    if credit_r is not None or credit_c is not None:
        credit = (credit_r if credit_r is not None else dollars(0)) + (
            credit_c if credit_c is not None else dollars(0)
        )
    else:
        credit = fact(
            context,
            "resident_credit",
            type="money",
            label="Resident credit",
        )
    if credit is None:
        return no_value(evidence=[embedded("41 Resident credit")])
    return value(
        credit,
        evidence=[
            embedded("41 Resident credit")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_3.field_7",
    type="money",
    mode="copied",
)
def other_nys_nonrefundable_credits(context):
    credits_amount = semantic_value(
        context,
        "total_nys_nonrefundable_credits_used",
        type="money",
    )
    if credits_amount is None:
        return no_value(
            evidence=[
                embedded("42 Other NYS nonrefundable credits (Form IT-201-ATT, line 7)")
            ]
        )
    return value(
        credits_amount,
        evidence=[
            embedded("42 Other NYS nonrefundable credits (Form IT-201-ATT, line 7)")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_3.field_8",
    type="money",
    mode="calculated",
    provides="total_nys_nonrefundable_credits",
)
def total_nys_nonrefundable_credits(context):
    line_40 = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_3.field_5",
        type="money",
        blank="zero",
    )
    line_41 = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_3.field_6",
        type="money",
        blank="zero",
    )
    line_42 = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_3.field_7",
        type="money",
        blank="zero",
    )
    total = sum([line_40, line_41, line_42])
    return value(
        total,
        evidence=[
            embedded("43 Add lines 40, 41, and 42")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_3.field_9",
    type="money",
    mode="calculated",
    provides="nys_tax_after_nonrefundable_credits",
)
def nys_tax_after_nonrefundable_credits(context):
    line_39 = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_3.field_4",
        type="money",
    )
    line_43 = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_3.field_8",
        type="money",
        blank="zero",
    )
    source = embedded("44 Subtract line 43 from line 39 (if line 43 is more than line 39, enter 0)")
    if line_39 is None:
        return no_value(evidence=[source])
    if line_43 > line_39:
        return value(dollars(0), evidence=[source])
    return value(line_39 - line_43, evidence=[source])


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_3.field_10",
    type="money",
    mode="copied",
)
def net_other_nys_taxes(context):
    taxes = semantic_value(
        context,
        "net_other_nys_taxes",
        type="money",
    )
    if taxes is None:
        return no_value(
            evidence=[
                embedded("45 Net other NYS taxes (Form IT-201-ATT, line 30)")
            ]
        )
    return value(
        taxes,
        evidence=[
            embedded("45 Net other NYS taxes (Form IT-201-ATT, line 30)")
        ],
    )

@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_3.field_11",
    type="money",
    mode="calculated",
    provides="total_nys_taxes",
)
def total_nys_taxes(context):
    line_44 = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_3.field_9",
        type="money",
        blank="zero",
    )
    line_45 = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_3.field_10",
        type="money",
        blank="zero",
    )
    return value(
        line_44 + line_45,
        evidence=[
            embedded("46 Total New York State taxes (add lines 44 and 45)")
        ],
    )

@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_3.field_12",
    type="money",
    mode="calculated",
)
def nyc_taxable_income(context):
    ev = [embedded("47 NYC taxable income")]
    income = fact(
        context,
        "nyc_taxable_income",
        type="money",
        label="NYC taxable income",
    )
    if income is not None:
        return value(income, evidence=ev)
    tp_nyc = field(context, "ny.source_documents.it201_2025_fill_in.page_1.field_48", type="whole_number")
    sp_nyc = field(context, "ny.source_documents.it201_2025_fill_in.page_1.field_49", type="whole_number")
    is_mfj = field(context, "ny.source_documents.it201_2025_fill_in.page_1.field_29", type="choice") == "married_filing_jointly"
    full_year_nyc = (
        tp_nyc == whole_number(12)
        and (not is_mfj or sp_nyc is None or sp_nyc == whole_number(12))
    )
    if not full_year_nyc:
        return no_value(evidence=ev)
    line_38 = field(context, "ny.source_documents.it201_2025_fill_in.page_2.field_44", type="money")
    if line_38 is None:
        return no_value(evidence=ev)
    return value(line_38, evidence=ev)


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_3.field_13",
    type="money",
    mode="calculated",
    provides="nyc_resident_tax",
)
def nyc_resident_tax(context):
    line_47 = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_3.field_12",
        type="money",
    )
    ev_line_47a = embedded("47a 48 NYC NYC resident household tax credit on line 47 amount 47a 48")
    ev_less_65k = instruction(
        "ny.source_documents.it201i_2025.section_0036",
        "Is line 47 (your New York City taxable income) less than\n$65,000?",
    )
    if line_47 is None:
        return no_value(evidence=[ev_line_47a])

    table_status = "single"
    if field(context, "ny.source_documents.it201_2025_fill_in.page_1.field_29", type="choice") == "married_filing_jointly":
        table_status = "married_filing_jointly"
    elif field(context, "ny.source_documents.it201_2025_fill_in.page_1.field_30", type="choice") == "married_filing_separately":
        table_status = "married_filing_separately"
    elif field(context, "ny.source_documents.it201_2025_fill_in.page_1.field_31", type="choice") == "head_of_household":
        table_status = "head_of_household"
    elif field(context, "ny.source_documents.it201_2025_fill_in.page_1.field_32", type="choice") == "qualifying_surviving_spouse":
        table_status = "qualifying_surviving_spouse"

    taxable_income = max(dollars(0), line_47)

    if line_47 < dollars(65000):
        ev_tax_table = instruction(
            "ny.source_documents.it201i_2025.section_0036",
            "If Yes, find your New York City resident tax using the 2025\nNew York City Tax Table. Enter the tax on line 47a.",
        )
        tax = lookup(
            context,
            "ny.formit201.nyc_tax_table",
            keys=[taxable_income, table_status],
            type="money",
            column="tax_amount",
        )
        if tax is None:
            return no_value(evidence=[ev_less_65k, ev_tax_table, ev_line_47a])
        return value(tax, evidence=[ev_less_65k, ev_tax_table, ev_line_47a])

    ev_rate_schedule = instruction(
        "ny.source_documents.it201i_2025.section_0036",
        "If No, find your New York City resident tax using the New York\nCity tax rate schedule below. Enter the tax on line 47a.",
    )
    base_amount = lookup(
        context,
        "ny.formit201.nyc_tax_rate_schedule",
        keys=[table_status, taxable_income],
        type="money",
        column="base_amount",
    )
    rate = lookup(
        context,
        "ny.formit201.nyc_tax_rate_schedule",
        keys=[table_status, taxable_income],
        type="rate",
        column="rate",
    )
    amount_over = lookup(
        context,
        "ny.formit201.nyc_tax_rate_schedule",
        keys=[table_status, taxable_income],
        type="money",
        column="amount_over",
    )
    if base_amount is None or rate is None or amount_over is None:
        return no_value(evidence=[ev_less_65k, ev_rate_schedule, ev_line_47a])

    computed_tax = round_dollars(base_amount + rate * (taxable_income - amount_over))
    return value(computed_tax, evidence=[ev_less_65k, ev_rate_schedule, ev_line_47a])

@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_3.field_14",
    type="money",
    mode="calculated",
    provides="nyc_household_credit",
)
def nyc_household_credit(context):
    ev_line48 = embedded("48 NYC household credit")
    ev_sec36 = instruction(
        "ny.source_documents.it201i_2025.section_0036",
        "If you marked the Yes box at item C on the front of Form IT-201,\n"
        "you do not qualify for this credit and should go to line 49. If\n"
        "you marked No, use the appropriate table (4, 5, or 6) and\n"
        "accompanying notes to determine the amount to enter on\n"
        "line 48.",
    )

    claimed_as_dep = (
        field(
            context,
            "ny.source_documents.it201_2025_fill_in.page_1.field_35",
            type="choice",
        )
        == "yes"
    )
    if claimed_as_dep:
        return no_value(evidence=[ev_sec36, ev_line48])

    # H7: Line 48 (NYC household credit) only applies to full-year NYC residents (Line 47 populated).
    line_47_nyc = field(context, "ny.source_documents.it201_2025_fill_in.page_3.field_12", type="money")
    if line_47_nyc is None:
        return no_value(evidence=[ev_sec36, ev_line48])

    line_19 = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_2.field_24",
        type="money",
    )
    if line_19 is None:
        return no_value(evidence=[ev_line48])

    status_single = (
        field(
            context,
            "ny.source_documents.it201_2025_fill_in.page_1.field_28",
            type="choice",
        )
        == "single"
    )
    status_mfj = (
        field(
            context,
            "ny.source_documents.it201_2025_fill_in.page_1.field_29",
            type="choice",
        )
        == "married_filing_jointly"
    )
    status_mfs = (
        field(
            context,
            "ny.source_documents.it201_2025_fill_in.page_1.field_30",
            type="choice",
        )
        == "married_filing_separately"
    )
    status_hoh = (
        field(
            context,
            "ny.source_documents.it201_2025_fill_in.page_1.field_31",
            type="choice",
        )
        == "head_of_household"
    )
    status_qss = (
        field(
            context,
            "ny.source_documents.it201_2025_fill_in.page_1.field_32",
            type="choice",
        )
        == "qualifying_surviving_spouse"
    )

    ev_agi_note = instruction(
        "ny.source_documents.it201i_2025.section_0040",
        "Note 1 For most taxpayers, federal adjusted gross income is the amount from Form IT-201, line 19.",
    )

    if status_single or (not status_mfj and not status_mfs and not status_hoh and not status_qss):
        ev_table4 = instruction(
            "ny.source_documents.it201i_2025.section_0036",
            "Use New York City household\ncredit table 4.",
        )
        credit = lookup(
            context,
            "ny.formit201.nyc_household_credit_table_4",
            keys=[line_19],
            type="money",
            column="credit_amount",
        )
        if credit is None or credit <= dollars(0):
            return no_value(evidence=[ev_table4, ev_agi_note, ev_line48])
        return value(credit, evidence=[ev_table4, ev_agi_note, ev_line48])

    dep_count = 0
    for dep in [
        field(context, "ny.source_documents.it201_2025_fill_in.page_1.field_52", type="text"),
        field(context, "ny.source_documents.it201_2025_fill_in.page_1.field_58", type="text"),
        field(context, "ny.source_documents.it201_2025_fill_in.page_1.field_64", type="text"),
        field(context, "ny.source_documents.it201_2025_fill_in.page_1.field_70", type="text"),
        field(context, "ny.source_documents.it201_2025_fill_in.page_1.field_76", type="text"),
        field(context, "ny.source_documents.it201_2025_fill_in.page_1.field_82", type="text"),
        field(context, "ny.source_documents.it201_2025_fill_in.page_1.field_88", type="text"),
    ]:
        if dep is not None and dep != "":
            dep_count = dep_count + 1

    cur_1 = 1
    cur_2 = cur_1 + 1
    cur_3 = cur_2 + 1
    cur_4 = cur_3 + 1
    cur_5 = cur_4 + 1
    cur_6 = cur_5 + 1
    cur_7 = cur_6 + 1

    dep_count_fact_48 = fact(context, "dependents_count", type="whole_number", label="Number of dependents")
    if dep_count_fact_48 is not None and dep_count_fact_48 > dep_count:
        dep_count = dep_count_fact_48

    if status_mfs:
        ev_table6 = instruction(
            "ny.source_documents.it201i_2025.section_0036",
            "Use\nNew York City household credit table 6.",
        )
        sp_fagi_hc48 = fact(context, "spouse_federal_agi", type="money", label="Spouse's federal AGI (for MFS household credit Table 3/6)") or dollars(0)
        sp_deps_hc48 = fact(context, "spouse_dependents_count", type="whole_number", label="Spouse's dependents count (for MFS household credit Table 3/6)") or 0
        line_19_mfs_48 = line_19 + sp_fagi_hc48
        num_persons = dep_count + sp_deps_hc48 + 1 + 1
        credit = None
        if num_persons == cur_1:
            credit = lookup(
                context,
                "ny.formit201.nyc_household_credit_table_6",
                keys=[line_19_mfs_48],
                type="money",
                column="credit_1",
            )
        elif num_persons == cur_2:
            credit = lookup(
                context,
                "ny.formit201.nyc_household_credit_table_6",
                keys=[line_19_mfs_48],
                type="money",
                column="credit_2",
            )
        elif num_persons == cur_3:
            credit = lookup(
                context,
                "ny.formit201.nyc_household_credit_table_6",
                keys=[line_19_mfs_48],
                type="money",
                column="credit_3",
            )
        elif num_persons == cur_4:
            credit = lookup(
                context,
                "ny.formit201.nyc_household_credit_table_6",
                keys=[line_19_mfs_48],
                type="money",
                column="credit_4",
            )
        elif num_persons == cur_5:
            credit = lookup(
                context,
                "ny.formit201.nyc_household_credit_table_6",
                keys=[line_19_mfs_48],
                type="money",
                column="credit_5",
            )
        elif num_persons == cur_6:
            credit = lookup(
                context,
                "ny.formit201.nyc_household_credit_table_6",
                keys=[line_19_mfs_48],
                type="money",
                column="credit_6",
            )
        elif num_persons == cur_7:
            credit = lookup(
                context,
                "ny.formit201.nyc_household_credit_table_6",
                keys=[line_19_mfs_48],
                type="money",
                column="credit_7",
            )
        else:
            ev_note3 = instruction(
                "ny.source_documents.it201i_2025.section_0040",
                "Note 3 For each individual over 7, add the amount in this column to the column 7 amount.",
            )
            c7 = lookup(
                context,
                "ny.formit201.nyc_household_credit_table_6",
                keys=[line_19_mfs_48],
                type="money",
                column="credit_7",
            )
            c_add = lookup(
                context,
                "ny.formit201.nyc_household_credit_table_6",
                keys=[line_19_mfs_48],
                type="money",
                column="credit_over_7",
            )
            if c7 is None or c_add is None:
                return no_value(evidence=[ev_table6, ev_note3, ev_agi_note, ev_line48])
            credit = c7 + (num_persons - cur_7) * c_add

        if credit is None or credit <= dollars(0):
            return no_value(evidence=[ev_table6, ev_agi_note, ev_line48])
        return value(credit, evidence=[ev_table6, ev_agi_note, ev_line48])

    ev_table5 = instruction(
        "ny.source_documents.it201i_2025.section_0036",
        "Use New York City household\ncredit table 5.",
    )
    if status_mfj:
        num_persons = dep_count + 1 + 1
    else:
        num_persons = dep_count + 1

    credit = None
    if num_persons == cur_1:
        credit = lookup(
            context,
            "ny.formit201.nyc_household_credit_table_5",
            keys=[line_19],
            type="money",
            column="credit_1",
        )
    elif num_persons == cur_2:
        credit = lookup(
            context,
            "ny.formit201.nyc_household_credit_table_5",
            keys=[line_19],
            type="money",
            column="credit_2",
        )
    elif num_persons == cur_3:
        credit = lookup(
            context,
            "ny.formit201.nyc_household_credit_table_5",
            keys=[line_19],
            type="money",
            column="credit_3",
        )
    elif num_persons == cur_4:
        credit = lookup(
            context,
            "ny.formit201.nyc_household_credit_table_5",
            keys=[line_19],
            type="money",
            column="credit_4",
        )
    elif num_persons == cur_5:
        credit = lookup(
            context,
            "ny.formit201.nyc_household_credit_table_5",
            keys=[line_19],
            type="money",
            column="credit_5",
        )
    elif num_persons == cur_6:
        credit = lookup(
            context,
            "ny.formit201.nyc_household_credit_table_5",
            keys=[line_19],
            type="money",
            column="credit_6",
        )
    elif num_persons == cur_7:
        credit = lookup(
            context,
            "ny.formit201.nyc_household_credit_table_5",
            keys=[line_19],
            type="money",
            column="credit_7",
        )
    else:
        ev_note3 = instruction(
            "ny.source_documents.it201i_2025.section_0040",
            "Note 3 For each individual over 7, add the amount in this column to the column 7 amount.",
        )
        c7 = lookup(
            context,
            "ny.formit201.nyc_household_credit_table_5",
            keys=[line_19],
            type="money",
            column="credit_7",
        )
        c_add = lookup(
            context,
            "ny.formit201.nyc_household_credit_table_5",
            keys=[line_19],
            type="money",
            column="credit_over_7",
        )
        if c7 is None or c_add is None:
            return no_value(evidence=[ev_table5, ev_note3, ev_agi_note, ev_line48])
        credit = c7 + (num_persons - cur_7) * c_add

    if credit is None or credit <= dollars(0):
        return no_value(evidence=[ev_table5, ev_agi_note, ev_line48])
    return value(credit, evidence=[ev_table5, ev_agi_note, ev_line48])

@field_rule(target='ny.source_documents.it201_2025_fill_in.page_3.field_15', type='money', mode='calculated', provides='nyc_resident_tax_after_household_credit')
def nyc_resident_tax_after_household_credit(context):
    evidence_list = [embedded('49 Subtract line 48 from line 47a (if line 48 is more than'), embedded('line 47a, enter 0)')]
    line_47a = field(context, 'ny.source_documents.it201_2025_fill_in.page_3.field_13', type='money')
    if line_47a is None:
        return no_value(evidence=[embedded('49 Subtract line 48 from line 47a (if line 48 is more than'), embedded('line 47a, enter 0)')])
    line_48 = field(context, 'ny.source_documents.it201_2025_fill_in.page_3.field_14', type='money', blank='zero')
    if line_48 > line_47a:
        return value(dollars(0), evidence=[embedded('49 Subtract line 48 from line 47a (if line 48 is more than'), embedded('line 47a, enter 0)')])
    return value(line_47a - line_48, evidence=[embedded('49 Subtract line 48 from line 47a (if line 48 is more than'), embedded('line 47a, enter 0)')])

@field_rule(target='ny.source_documents.it201_2025_fill_in.page_3.field_16', type='money', mode='copied')
def part_year_nyc_resident_tax(context):
    tax = semantic_value(context, 'part_year_nyc_resident_tax', type='money')
    if tax is None:
        return no_value(evidence=[embedded('50 Part-year NYC resident tax (Form IT-360.1)')])
    return value(tax, evidence=[embedded('50 Part-year NYC resident tax (Form IT-360.1)')])

@field_rule(target='ny.source_documents.it201_2025_fill_in.page_3.field_17', type='money', mode='copied')
def other_nyc_taxes(context):
    taxes = semantic_value(context, 'total_other_nyc_taxes', type='money')
    if taxes is None:
        return no_value(evidence=[embedded('51 Other NYC taxes (Form IT-201-ATT, line 34)')])
    return value(taxes, evidence=[embedded('51 Other NYC taxes (Form IT-201-ATT, line 34)')])

@field_rule(target='ny.source_documents.it201_2025_fill_in.page_3.field_18', type='money', mode='calculated', provides='total_nyc_taxes')
def total_nyc_taxes(context):
    source = embedded('52 Add lines 49, 50, and 51')
    line_49 = field(context, 'ny.source_documents.it201_2025_fill_in.page_3.field_15', type='money')
    line_50 = field(context, 'ny.source_documents.it201_2025_fill_in.page_3.field_16', type='money')
    line_51 = field(context, 'ny.source_documents.it201_2025_fill_in.page_3.field_17', type='money')
    if line_49 is None and line_50 is None and (line_51 is None):
        return no_value(evidence=[source])
    val_49 = field(context, 'ny.source_documents.it201_2025_fill_in.page_3.field_15', type='money', blank='zero')
    val_50 = field(context, 'ny.source_documents.it201_2025_fill_in.page_3.field_16', type='money', blank='zero')
    val_51 = field(context, 'ny.source_documents.it201_2025_fill_in.page_3.field_17', type='money', blank='zero')
    return value(val_49 + val_50 + val_51, evidence=[source])

@field_rule(target='ny.source_documents.it201_2025_fill_in.page_3.field_19', type='money', mode='copied')
def nyc_nonrefundable_credits(context):
    credits_amount = semantic_value(context, 'total_other_nyc_nonrefundable_credits_used', type='money')
    if credits_amount is None:
        return no_value(evidence=[embedded('53 NYC nonrefundable credits (Form IT-201-ATT, line 10)')])
    return value(credits_amount, evidence=[embedded('53 NYC nonrefundable credits (Form IT-201-ATT, line 10)')])

@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_3.field_20",
    type="money",
    mode="calculated",
    provides="nyc_tax_after_nonrefundable_credits",
)
def nyc_tax_after_nonrefundable_credits(context):
    line_52 = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_3.field_18",
        type="money",
    )
    line_53 = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_3.field_19",
        type="money",
        blank="zero",
    )
    source_1 = embedded("54 Subtract line 53 from line 52 (if line 53 is more than")
    source_2 = embedded("line 52, enter 0)")
    if line_52 is None:
        return no_value(evidence=[source_1, source_2])
    if line_53 > line_52:
        return value(dollars(0), evidence=[source_1, source_2])
    return value(line_52 - line_53, evidence=[source_1, source_2])


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_3.field_21",
    type="money",
    mode="user_entry",
)
def mctmt_net_earnings_base_zone_1(context):
    base = fact(
        context,
        "mctmt_net_earnings_base_zone_1",
        type="money",
        label="MCTMT net earnings base for Zone 1",
    )
    return value(
        base,
        evidence=[
            embedded("54a MCTMT net earnings"),
            embedded("base for Zone 1.."),
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_3.field_22",
    type="money",
    mode="user_entry",
)
def mctmt_net_earnings_base_zone_2(context):
    base = fact(
        context,
        "mctmt_net_earnings_base_zone_2",
        type="money",
        label="MCTMT net earnings base for Zone 2",
    )
    return value(
        base,
        evidence=[
            embedded("54b MCTMT net earnings"),
            embedded("base for Zone 2..."),
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_3.field_23",
    type="money",
    mode="calculated",
    provides="mctmt_zone_1",
)
def mctmt_zone_1(context):
    line_54a = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_3.field_21",
        type="money",
    )
    ev_calc = instruction(
        "ny.source_documents.it201i_2025.section_0044",
        "Multiply the amount on line 54a by 0.60% (0.0060).",
    )
    ev_line = embedded("54c MCTMT for Zone 1")
    if line_54a is None:
        return no_value(evidence=[ev_calc, ev_line])
    if line_54a <= dollars(50000):
        return value(dollars(0), evidence=[ev_calc, ev_line])
    tax = round_dollars(line_54a * 0.0060)
    return value(tax, evidence=[ev_calc, ev_line])


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_3.field_24",
    type="money",
    mode="calculated",
    provides="mctmt_zone_2",
)
def mctmt_zone_2(context):
    line_54b = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_3.field_22",
        type="money",
    )
    ev_calc = instruction(
        "ny.source_documents.it201i_2025.section_0044",
        "Multiply the amount on line 54b by 0.34% (0.0034).",
    )
    ev_line = embedded("54d MCTMT for Zone 2")
    if line_54b is None:
        return no_value(evidence=[ev_calc, ev_line])
    if line_54b <= dollars(50000):
        return value(dollars(0), evidence=[ev_calc, ev_line])
    tax = round_dollars(line_54b * 0.0034)
    return value(tax, evidence=[ev_calc, ev_line])


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_3.field_25",
    type="money",
    mode="calculated",
    provides="total_mctmt",
)
def total_mctmt(context):
    line_54c = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_3.field_23",
        type="money",
    )
    line_54d = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_3.field_24",
        type="money",
    )
    ev_line = embedded("54e  Total MCTMT (add lines 54c and 54d)")
    if line_54c is None and line_54d is None:
        return no_value(evidence=[ev_line])
    val_54c = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_3.field_23",
        type="money",
        blank="zero",
    )
    val_54d = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_3.field_24",
        type="money",
        blank="zero",
    )
    return value(val_54c + val_54d, evidence=[ev_line])

@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_3.field_26",
    type="money",
    mode="calculated",
    provides="yonkers_resident_income_tax_surcharge",
)
def yonkers_resident_income_tax_surcharge(context):
    ev_sec45 = instruction(
        "ny.source_documents.it201i_2025.section_0045",
        "If you were a resident of Yonkers, did you enter an amount that\n"
        "is more than 0 on line 46?\n"
        "• If No, go to line 56.",
    )
    ev_line55 = embedded("55 Yonkers resident income tax surcharge")

    tax_months = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_1.field_41",
        type="whole_number",
    )
    sp_months = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_1.field_42",
        type="whole_number",
    )
    is_yonkers_resident = False
    if tax_months == 12 or sp_months == 12:
        is_yonkers_resident = True

    if not is_yonkers_resident:
        return no_value(evidence=[ev_sec45, ev_line55])

    # IT-201-I p. 17 Special Condition Code Y1: MFJ where only one spouse lived in Yonkers
    # uses that spouse's separate Yonkers resident surcharge if provided.
    if (tax_months == 12 and sp_months != 12) or (sp_months == 12 and tax_months != 12):
        y1_surcharge = fact(
            context,
            "yonkers_resident_surcharge_one_spouse_y1",
            type="money",
            label="Yonkers resident income tax surcharge for one-spouse Yonkers MFJ return (Special Condition Code Y1)",
        )
        if y1_surcharge is not None:
            return value(y1_surcharge, evidence=[ev_sec45, ev_line55])

    line_46 = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_3.field_11",
        type="money",
    )
    if line_46 is None or line_46 <= dollars(0):
        return no_value(evidence=[ev_sec45, ev_line55])

    ev_a = instruction(
        "ny.source_documents.it201i_2025.section_0046",
        "a Amount from line 46",
    )
    ev_b = instruction(
        "ny.source_documents.it201i_2025.section_0046",
        "Empire State Child Credit, line 9",
    )
    ev_c = instruction(
        "ny.source_documents.it201i_2025.section_0046",
        "Claim for Real\nProperty Tax Credit, line 20",
    )
    ev_d = instruction(
        "ny.source_documents.it201i_2025.section_0046",
        "Claim for Child\nand Dependent Care Credit, line 14",
    )
    ev_e = instruction(
        "ny.source_documents.it201i_2025.section_0046",
        "Claim for Earned\nIncome Credit, line 16",
    )
    ev_f = instruction(
        "ny.source_documents.it201i_2025.section_0046",
        "the larger of line 32 or\nline 42",
    )
    ev_g = instruction(
        "ny.source_documents.it201i_2025.section_0046",
        "claim the college tuition\ncredit",
    )
    ev_h = instruction(
        "ny.source_documents.it201i_2025.section_0046",
        "Total from lines 69 and 69a from Form IT-201.",
    )
    ev_i = instruction(
        "ny.source_documents.it201i_2025.section_0046",
        "Other Tax\nCredits and Taxes, line 13",
    )
    ev_j = instruction(
        "ny.source_documents.it201i_2025.section_0046",
        "Add lines b through i",
    )
    ev_k = instruction(
        "ny.source_documents.it201i_2025.section_0046",
        "STAR reconciliation amount",
    )
    ev_l = instruction(
        "ny.source_documents.it201i_2025.section_0046",
        "Subtract line k from line j",
    )
    ev_m = instruction(
        "ny.source_documents.it201i_2025.section_0046",
        "Subtract line l from line a",
    )
    ev_n = instruction(
        "ny.source_documents.it201i_2025.section_0046",
        "0.1675",
    )
    ev_o = instruction(
        "ny.source_documents.it201i_2025.section_0046",
        "Multiply line m by line n.",
    )

    line_a = line_46
    line_b = semantic_value(
        context, "empire_state_child_credit", type="money", blank="zero"
    )
    line_c = semantic_value(
        context, "real_property_tax_credit", type="money", blank="zero"
    )
    line_d = semantic_value(
        context, "nys_child_and_dependent_care_credit", type="money", blank="zero"
    )

    status_mfs = (
        field(
            context,
            "ny.source_documents.it201_2025_fill_in.page_1.field_30",
            type="choice",
        )
        == "married_filing_separately"
    )
    line_e = dollars(0)
    if status_mfs:
        eic_mfs = semantic_value(context, "mfs_allowable_nys_eic", type="money")
        if eic_mfs is not None:
            line_e = eic_mfs
        else:
            line_e = semantic_value(
                context, "it215_allowable_nys_eic", type="money", blank="zero"
            )
    else:
        line_e = semantic_value(
            context, "it215_allowable_nys_eic", type="money", blank="zero"
        )

    it209_line_32 = semantic_value(context, "noncustodial_eic", type="money")
    it209_line_42 = semantic_value(context, "allowable_nys_eic", type="money")
    line_f = dollars(0)
    if it209_line_42 is not None and it209_line_32 is not None:
        line_f = max(it209_line_32, it209_line_42)
    elif it209_line_32 is not None:
        line_f = it209_line_32
    elif it209_line_42 is not None:
        line_f = it209_line_42

    elected_ded_y = fact(
        context,
        "elect_college_tuition_itemized_deduction",
        type="boolean",
        label="Mark an X in this box only if you elect to claim the college tuition itemized deduction",
    )
    tuition_p2 = semantic_value(context, "college_tuition_credit_part_2", type="money")
    tuition_p3 = semantic_value(context, "college_tuition_credit_part_3", type="money")
    line_g = dollars(0)
    if not elected_ded_y:
        if tuition_p2 is not None:
            line_g = tuition_p2
        elif tuition_p3 is not None:
            line_g = tuition_p3

    line_69 = field(context, "ny.source_documents.it201_2025_fill_in.page_4.field_10", type="money", blank="zero")
    line_69a = field(context, "ny.source_documents.it201_2025_fill_in.page_4.field_11", type="money", blank="zero")
    line_h = line_69 + line_69a
    line_i = semantic_value(
        context, "refundable_credits_lines_11_and_12", type="money", blank="zero"
    )
    line_j = line_b + line_c + line_d + line_e + line_f + line_g + line_h + line_i
    line_k = fact(
        context,
        "star_reconciliation_amount",
        type="money",
        label="STAR reconciliation amount (Form IT-119, line 3)",
    ) or dollars(0)
    line_l = line_j - line_k
    line_m = max(dollars(0), line_a - line_l)
    line_o = round_dollars(line_m * 0.1675)

    return value(
        line_o,
        evidence=[
            ev_sec45,
            ev_a,
            ev_b,
            ev_c,
            ev_d,
            ev_e,
            ev_f,
            ev_g,
            ev_h,
            ev_i,
            ev_j,
            ev_k,
            ev_l,
            ev_m,
            ev_n,
            ev_o,
            ev_line55,
        ],
    )

@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_3.field_27",
    type="money",
    mode="copied",
)
def yonkers_nonresident_earnings_tax(context):
    tax = semantic_value(
        context,
        "total_nonresident_earnings_tax",
        type="money",
    )
    if tax is None:
        tax = fact(
            context,
            "total_nonresident_earnings_tax",
            type="money",
            label="Yonkers nonresident earnings tax (Form Y-203)",
        )
    if tax is None:
        return no_value(
            evidence=[
                embedded("56 Yonkers nonresident earnings tax (Form Y-203)")
            ]
        )
    return value(
        tax,
        evidence=[
            embedded("56 Yonkers nonresident earnings tax (Form Y-203)")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_3.field_28",
    type="money",
    mode="copied",
)
def part_year_yonkers_resident_income_tax_surcharge(context):
    tax = semantic_value(
        context,
        "part_year_yonkers_resident_income_tax_surcharge",
        type="money",
    )
    if tax is None:
        return no_value(
            evidence=[
                embedded(
                    "57 .Part-year Yonkers resident income tax surcharge (Form IT-360.1) 57"
                )
            ]
        )
    return value(
        tax,
        evidence=[
            embedded(
                "57 .Part-year Yonkers resident income tax surcharge (Form IT-360.1) 57"
            )
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_3.field_29",
    type="money",
    mode="calculated",
    provides="total_nyc_yonkers_taxes_surcharges_mctmt",
)
def total_nyc_yonkers_taxes_surcharges_mctmt(context):
    source = embedded(
        "58 Total New York City and Yonkers taxes / surcharges and MCTMT (add lines 54 and 54e through 57)... 58"
    )
    line_54 = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_3.field_20",
        type="money",
    )
    line_54e = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_3.field_25",
        type="money",
    )
    line_55 = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_3.field_26",
        type="money",
    )
    line_56 = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_3.field_27",
        type="money",
    )
    line_57 = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_3.field_28",
        type="money",
    )
    if (
        line_54 is None
        and line_54e is None
        and line_55 is None
        and line_56 is None
        and line_57 is None
    ):
        return no_value(evidence=[source])

    val_54 = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_3.field_20",
        type="money",
        blank="zero",
    )
    val_54e = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_3.field_25",
        type="money",
        blank="zero",
    )
    val_55 = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_3.field_26",
        type="money",
        blank="zero",
    )
    val_56 = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_3.field_27",
        type="money",
        blank="zero",
    )
    val_57 = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_3.field_28",
        type="money",
        blank="zero",
    )
    return value(val_54 + val_54e + val_55 + val_56 + val_57, evidence=[source])

@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_3.field_30",
    type="money",
    mode="calculated",
    provides="sales_or_use_tax",
)
def sales_or_use_tax(context):
    ev_line59 = embedded(
        "59 Sales or use tax (do not leave blank) .........................................................................................  59"
    )
    ev_zero = instruction(
        "ny.source_documents.it201i_2025.section_0054",
        "If you do not owe any sales or use tax, you must enter 0 on\nline 59. Do not leave line 59 blank.",
    )
    ev_st141 = instruction(
        "ny.source_documents.it201i_2025.section_0052",
        "Include the amount from Form ST-141, line 7, on Form IT-201,\nline 59.",
    )
    ev_chart = instruction(
        "ny.source_documents.it201i_2025.section_0051",
        "Sales and use tax chart",
    )
    ev_enter_line_59 = instruction(
        "ny.source_documents.it201i_2025.section_0051",
        "Enter on line 59:",
    )
    ev_rate_or_125 = instruction(
        "ny.source_documents.it201i_2025.section_0051",
        "of income, or\n$125, whichever\namount is smaller",
    )

    owes_tax = fact(
        context,
        "owes_sales_or_use_tax",
        type="boolean",
        label="Do you owe New York State sales or compensating use tax?",
    )
    if owes_tax is None:
        return no_value(evidence=[ev_line59])

    if not owes_tax:
        return value(dollars(0), evidence=[ev_zero, ev_line59])

    uses_st141 = fact(
        context,
        "uses_form_st141",
        type="boolean",
        label="Did you calculate your sales or use tax using Form ST-141?",
    )
    if uses_st141 is None:
        return no_value(evidence=[ev_line59])

    if uses_st141:
        st141_tax = fact(
            context,
            "sales_use_tax_form_st141",
            type="money",
            label="Sales or use tax from Form ST-141, line 7",
            description="Enter the amount from Form ST-141, line 7",
        )
        if st141_tax is None:
            return no_value(evidence=[ev_st141, ev_line59])
        return value(st141_tax, evidence=[ev_st141, ev_line59])

    line_19 = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_2.field_24",
        type="money",
    )
    if line_19 is None:
        return no_value(evidence=[ev_chart, ev_line59])

    lookup_fagi = round_dollars(line_19)
    chart_tax = lookup(
        context,
        "ny.formit201.sales_and_use_tax_chart",
        keys=[lookup_fagi],
        type="money",
        column="tax_amount",
    )
    if chart_tax is not None and chart_tax > dollars(0):
        return value(chart_tax, evidence=[ev_chart, ev_enter_line_59, ev_line59])

    rate = lookup(
        context,
        "ny.formit201.sales_and_use_tax_chart",
        keys=[lookup_fagi],
        type="rate",
        column="rate",
    )
    max_amount = lookup(
        context,
        "ny.formit201.sales_and_use_tax_chart",
        keys=[lookup_fagi],
        type="money",
        column="max_amount",
    )
    if rate is None:
        return no_value(evidence=[ev_chart, ev_enter_line_59, ev_line59])

    computed = round_dollars(lookup_fagi * rate)
    if max_amount is not None:
        tax = min(computed, max_amount)
    else:
        tax = computed

    return value(tax, evidence=[ev_chart, ev_enter_line_59, ev_rate_or_125, ev_line59])

@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_3.field_31",
    type="money",
    mode="copied",
)
def voluntary_contributions_line_60(context):
    contributions = semantic_value(
        context,
        "total_voluntary_contributions",
        type="money",
    )
    if contributions is None:
        return no_value(
            evidence=[
                embedded("60 Voluntary contributions (Form IT-227, Part 2, line 1) 60")
            ]
        )
    return value(
        contributions,
        evidence=[
            instruction(
                "ny.source_documents.it201i_2025.section_0055",
                "• If Yes, complete Form IT-227 and enter the amount from\nPart 2, line 1.",
            ),
            embedded("60 Voluntary contributions (Form IT-227, Part 2, line 1) 60"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_3.field_32",
    type="money",
    mode="calculated",
    provides="total_taxes_and_voluntary_contributions",
)
def total_taxes_and_voluntary_contributions(context):
    source = embedded("voluntary contributions (add lines 46, 58, 59, and 60) 61")
    line_46 = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_3.field_11",
        type="money",
    )
    line_58 = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_3.field_29",
        type="money",
    )
    line_59 = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_3.field_30",
        type="money",
    )
    line_60 = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_3.field_31",
        type="money",
    )
    if (
        line_46 is None
        and line_58 is None
        and line_59 is None
        and line_60 is None
    ):
        return no_value(evidence=[source])

    val_46 = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_3.field_11",
        type="money",
        blank="zero",
    )
    val_58 = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_3.field_29",
        type="money",
        blank="zero",
    )
    val_59 = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_3.field_30",
        type="money",
        blank="zero",
    )
    val_60 = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_3.field_31",
        type="money",
        blank="zero",
    )
    return value(val_46 + val_58 + val_59 + val_60, evidence=[source])


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_4.field_1",
    type="text",
    mode="user_entry",
)
def taxpayer_ssn_page_4(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your Social Security number",
    )
    return value(
        ssn,
        evidence=[
            embedded("Your Social Security number")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_4.field_2",
    type="money",
    mode="copied",
)
def amount_from_line_61(context):
    amount = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_3.field_32",
        type="money",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("62 Enter amount from line 61")
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("62 Enter amount from line 61")
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_4.field_3",
    type="money",
    mode="user_entry",
)
def empire_state_child_credit_line_63(context):
    credit = semantic_value(
        context,
        "empire_state_child_credit",
        type="money",
    )
    if credit is not None:
        return value(
            credit,
            evidence=[
                instruction(
                    "ny.source_documents.it201i_2025.section_0056",
                    "If you qualify, complete Form IT-213, and transfer the amount\nfrom Form IT-213 to Form IT-201, line 63.",
                ),
                embedded("63 Empire State child credit 63"),
            ],
        )
    amount = fact(
        context,
        "empire_state_child_credit",
        type="money",
        label="Empire State child credit",
    )
    return value(
        amount,
        evidence=[
            embedded("63 Empire State child credit 63")
        ],
    )

@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_4.field_4",
    type="money",
    mode="user_entry",
)
def nys_nyc_child_and_dependent_care_credit(context):
    credit = semantic_value(
        context,
        "total_refundable_nys_and_nyc_child_and_dependent_care_credit",
        type="money",
    )
    if credit is not None:
        return value(
            credit,
            evidence=[
                instruction(
                    "ny.source_documents.it201i_2025.section_0056",
                    "Transfer the amount from Form IT-216 to Form IT-201, line 64.",
                ),
                embedded("64 NYS/NYC child and dependent care credit 64 .00"),
            ],
        )
    credit_nys = semantic_value(
        context,
        "nys_child_and_dependent_care_credit",
        type="money",
    )
    if credit_nys is not None:
        return value(
            credit_nys,
            evidence=[
                instruction(
                    "ny.source_documents.it201i_2025.section_0056",
                    "Transfer the amount from Form IT-216 to Form IT-201, line 64.",
                ),
                embedded("64 NYS/NYC child and dependent care credit 64 .00"),
            ],
        )
    amount = fact(
        context,
        "nys_nyc_child_and_dependent_care_credit",
        type="money",
        label="NYS/NYC child and dependent care credit",
    )
    return value(
        amount,
        evidence=[
            embedded("64 NYS/NYC child and dependent care credit 64 .00"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_4.field_5",
    type="text",
    mode="user_entry",
)
def nys_earned_income_credit_irs_calculation(context):
    irs_calc = fact(
        context,
        "nys_earned_income_credit_irs_calculation",
        type="text",
        label="NYS earned income credit (EIC)",
        description="Enter EIC if the IRS is calculating your federal earned income credit",
    )
    return value(
        irs_calc,
        evidence=[
            instruction(
                "ny.source_documents.it201i_2025.section_0056",
                "write EIC in the box to the left of the money column, and\nleave the money column blank on line 65.",
            ),
            embedded("65 NYS earned income credit (EIC) 65 .00"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_4.field_6",
    type="money",
    mode="user_entry",
)
def nys_earned_income_credit(context):
    eic_calc = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_4.field_5",
        type="text",
    )
    if eic_calc == "EIC":
        return no_value(
            evidence=[
                instruction(
                    "ny.source_documents.it201i_2025.section_0056",
                    "write EIC in the box to the left of the money column, and\nleave the money column blank on line 65.",
                ),
                embedded("65 NYS earned income credit (EIC) 65 .00"),
            ]
        )

    mfs_eic = semantic_value(
        context,
        "mfs_allowable_nys_eic",
        type="money",
    )
    if mfs_eic is not None:
        return value(
            mfs_eic,
            evidence=[
                instruction(
                    "ny.source_documents.it201i_2025.section_0056",
                    "If\nyou qualify, complete Form IT-215 and transfer the amount\nfrom Form IT-215 to Form IT-201, line 65.",
                ),
                embedded("65 NYS earned income credit (EIC) 65 .00"),
            ],
        )

    it215_eic = semantic_value(
        context,
        "it215_allowable_nys_eic",
        type="money",
    )
    if it215_eic is not None:
        return value(
            it215_eic,
            evidence=[
                instruction(
                    "ny.source_documents.it201i_2025.section_0056",
                    "If\nyou qualify, complete Form IT-215 and transfer the amount\nfrom Form IT-215 to Form IT-201, line 65.",
                ),
                embedded("65 NYS earned income credit (EIC) 65 .00"),
            ],
        )

    it209_eic = semantic_value(
        context,
        "allowable_nys_eic",
        type="money",
    )
    if it209_eic is not None:
        return value(
            it209_eic,
            evidence=[
                instruction(
                    "ny.source_documents.it201i_2025.section_0056",
                    "If you are claiming\nthe New York State EIC, transfer the New York State EIC from\nForm IT-209 to Form IT-201, line 65, and submit Form IT-209\nwith your return (do not submit Form IT-215).",
                ),
                embedded("65 NYS earned income credit (EIC) 65 .00"),
            ],
        )

    amount = fact(
        context,
        "nys_earned_income_credit",
        type="money",
        label="NYS earned income credit (EIC)",
    )
    return value(
        amount,
        evidence=[
            embedded("65 NYS earned income credit (EIC) 65 .00"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_4.field_7",
    type="money",
    mode="user_entry",
)
def nys_noncustodial_parent_eic(context):
    credit = semantic_value(
        context,
        "noncustodial_eic",
        type="money",
    )
    if credit is not None:
        return value(
            credit,
            evidence=[
                instruction(
                    "ny.source_documents.it201i_2025.section_0056",
                    "If you qualify, complete Form IT-209\nand transfer the credit amount to the appropriate line of\nForm IT-201.",
                ),
                embedded("66 NYS noncustodial parent EIC 66 .00"),
            ],
        )
    amount = fact(
        context,
        "nys_noncustodial_parent_eic",
        type="money",
        label="NYS noncustodial parent EIC",
    )
    return value(
        amount,
        evidence=[
            embedded("66 NYS noncustodial parent EIC 66 .00"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_4.field_8",
    type="money",
    mode="user_entry",
)
def real_property_tax_credit_line_67(context):
    credit = semantic_value(
        context,
        "real_property_tax_credit",
        type="money",
    )
    if credit is not None:
        return value(
            credit,
            evidence=[
                instruction(
                    "ny.source_documents.it201i_2025.section_0056",
                    "If you qualify, complete Form IT-214 and transfer\nthe amount from Form IT-214 to Form IT-201, line 67.",
                ),
                embedded("67 Real property tax credit 67 .00"),
            ],
        )
    amount = fact(
        context,
        "real_property_tax_credit",
        type="money",
        label="Real property tax credit",
    )
    return value(
        amount,
        evidence=[
            embedded("67 Real property tax credit 67 .00"),
        ],
    )

@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_4.field_9",
    type="money",
    mode="user_entry",
)
def college_tuition_credit(context):
    elected_ded = fact(
        context,
        "elect_college_tuition_itemized_deduction",
        type="boolean",
        label="Mark an X in this box only if you elect to claim the college tuition itemized deduction",
    )
    if elected_ded:
        return no_value(evidence=[embedded("68 College tuition credit 68 .00")])
    credit_part_2 = semantic_value(
        context,
        "college_tuition_credit_part_2",
        type="money",
    )
    if credit_part_2 is not None:
        return value(
            credit_part_2,
            evidence=[
                instruction(
                    "ny.source_documents.it201i_2025.section_0056",
                    "College Tuition Credit or Itemized Deduction, and transfer\nthe amount from Form IT-272 to Form IT-201, line 68.",
                ),
                embedded("68 College tuition credit 68 .00"),
            ],
        )

    credit_part_3 = semantic_value(
        context,
        "college_tuition_credit_part_3",
        type="money",
    )
    if credit_part_3 is not None:
        return value(
            credit_part_3,
            evidence=[
                instruction(
                    "ny.source_documents.it201i_2025.section_0056",
                    "College Tuition Credit or Itemized Deduction, and transfer\nthe amount from Form IT-272 to Form IT-201, line 68.",
                ),
                embedded("68 College tuition credit 68 .00"),
            ],
        )

    amount = fact(
        context,
        "college_tuition_credit",
        type="money",
        label="College tuition credit",
    )
    return value(
        amount,
        evidence=[
            embedded("68 College tuition credit 68 .00"),
        ],
    )

@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_4.field_10",
    type="money",
    mode="calculated",
    provides="nyc_school_tax_credit_fixed_amount",
)
def nyc_school_tax_credit_fixed_amount(context):
    ev_line69 = embedded(
        "69 NYC school tax credit (fixed amount) (also complete F on page 1) 69 .00"
    )
    ev_not_resident = instruction(
        "ny.source_documents.it201i_2025.section_0056",
        "If you are not a New York City resident or part-year resident, you\n"
        "do not qualify to claim this credit. Go to line 70.",
    )
    ev_dep_or_income = instruction(
        "ny.source_documents.it201i_2025.section_0056",
        "If you are a New York City resident or part-year resident and\n"
        "marked the Yes box at item C on the front of Form IT-201\n"
        "indicating that you can be claimed as a dependent on another\n"
        "taxpayer’s federal return, or your income (see below) is more\n"
        "than $250,000, you do not qualify for this credit. Go to line 69a.",
    )
    ev_qualify = instruction(
        "ny.source_documents.it201i_2025.section_0056",
        "determine your credit using Table 1 below if you were a full-year\n"
        "resident or Table 2 below if you were a part-year city resident.",
    )
    ev_income_def = instruction(
        "ny.source_documents.it201i_2025.section_0056",
        "Income, for purposes of determining your New York City school\n"
        "tax credit, means your federal adjusted gross income from\n"
        "Form IT-201, line 19, minus distributions from an individual\n"
        "retirement account and an individual retirement annuity, from\n"
        "Form IT-201, line 9, if they were included in your federal\n"
        "adjusted gross income.",
    )
    ev_mfj_both_fy = instruction(
        "ny.source_documents.it201i_2025.section_0056",
        "• If both spouses are full-year city residents, determine your\n"
        "credit using Table 1, filing status .",
    )
    ev_mfj_both_py = instruction(
        "ny.source_documents.it201i_2025.section_0056",
        "• If both spouses are part-year city residents, determine your\n"
        "credit using Table 2, filing status . If you have different\n"
        "periods of city residence, determine your credit using the\n"
        "number of months for the spouse with the longer city resident\n"
        "period.",
    )
    ev_mfj_one_fy_one_nr = instruction(
        "ny.source_documents.it201i_2025.section_0056",
        "• If one spouse is a full-year city resident and one spouse is a\n"
        "full-year city nonresident, and you are calculating your NYC\n"
        "tax as married filing separately, determine your credit for\n"
        "the full-year city resident spouse using Table 1, filing status .\n"
        "The full-year city nonresident spouse may not claim the credit.",
    )
    ev_mfj_one_fy_one_py = instruction(
        "ny.source_documents.it201i_2025.section_0056",
        "• If one spouse is a full-year city resident and one spouse\n"
        "is a part-year city resident, you must calculate each credit\n"
        "separately and add them together. Determine the full-year city\n"
        "resident spouse’s credit using Table 1, filing status , and\n"
        "determine the part-year city resident spouse’s credit using\n"
        "Table 2, filing status .",
    )
    ev_mfj_one_py_one_nr = instruction(
        "ny.source_documents.it201i_2025.section_0056",
        "• If one spouse was a part-year city resident and the other\n"
        "spouse was a full-year city nonresident, determine your credit\n"
        "for the part-year city resident spouse using Table 2, filing\n"
        "status . The full-year city nonresident spouse may not take a\n"
        "credit.",
    )

    claimed_as_dep = (
        field(
            context,
            "ny.source_documents.it201_2025_fill_in.page_1.field_35",
            type="choice",
        )
        == "yes"
    )
    if claimed_as_dep:
        return no_value(evidence=[ev_dep_or_income, ev_line69])

    tp_m = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_1.field_48",
        type="whole_number",
    )
    sp_m = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_1.field_49",
        type="whole_number",
    )
    t_months = 0 if tp_m is None else tp_m
    s_months = 0 if sp_m is None else sp_m
    if t_months == 0 and s_months == 0:
        return no_value(evidence=[ev_not_resident, ev_line69])

    line_19 = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_2.field_24",
        type="money",
    )
    if line_19 is None:
        return no_value(evidence=[ev_income_def, ev_line69])

    line_9 = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_2.field_11",
        type="money",
        blank="zero",
    )
    income = line_19 - line_9
    if income > dollars(250000):
        return no_value(evidence=[ev_dep_or_income, ev_line69])

    income_key = max(dollars(0), income)

    cur_1 = 1
    cur_2 = cur_1 + 1
    cur_3 = cur_2 + 1
    cur_4 = cur_3 + 1
    cur_5 = cur_4 + 1
    cur_6 = cur_5 + 1
    cur_7 = cur_6 + 1
    cur_8 = cur_7 + 1
    cur_9 = cur_8 + 1
    cur_10 = cur_9 + 1
    cur_11 = cur_10 + 1
    cur_12 = cur_11 + 1

    is_mfj = (
        field(
            context,
            "ny.source_documents.it201_2025_fill_in.page_1.field_29",
            type="choice",
        )
        == "married_filing_jointly"
    )
    is_mfs = (
        field(
            context,
            "ny.source_documents.it201_2025_fill_in.page_1.field_30",
            type="choice",
        )
        == "married_filing_separately"
    )
    is_hoh = (
        field(
            context,
            "ny.source_documents.it201_2025_fill_in.page_1.field_31",
            type="choice",
        )
        == "head_of_household"
    )
    is_qss = (
        field(
            context,
            "ny.source_documents.it201_2025_fill_in.page_1.field_32",
            type="choice",
        )
        == "qualifying_surviving_spouse"
    )

    if not is_mfj:
        if t_months == 0:
            return no_value(evidence=[ev_not_resident, ev_line69])

        table_status = "single"
        if is_mfs:
            table_status = "married_filing_separately"
        elif is_hoh:
            table_status = "head_of_household"
        elif is_qss:
            table_status = "qualifying_surviving_spouse"

        if t_months == cur_12:
            credit = lookup(
                context,
                "ny.formit201.nyc_school_tax_credit_fixed_table_1",
                keys=[table_status, income_key],
                type="money",
                column="credit",
            )
            if credit is None:
                return no_value(evidence=[ev_qualify, ev_line69])
            return value(credit, evidence=[ev_qualify, ev_line69])

        credit = lookup(
            context,
            "ny.formit201.nyc_school_tax_credit_proration_chart_table_2",
            keys=[t_months, table_status],
            type="money",
            column="credit",
        )
        if credit is None:
            return no_value(evidence=[ev_qualify, ev_line69])
        return value(credit, evidence=[ev_qualify, ev_line69])

    if t_months == cur_12 and s_months == cur_12:
        credit = lookup(
            context,
            "ny.formit201.nyc_school_tax_credit_fixed_table_1",
            keys=["married_filing_jointly", income_key],
            type="money",
            column="credit",
        )
        if credit is None:
            return no_value(evidence=[ev_mfj_both_fy, ev_line69])
        return value(credit, evidence=[ev_mfj_both_fy, ev_line69])

    if (t_months > 0 and t_months < cur_12) and (s_months > 0 and s_months < cur_12):
        months = max(t_months, s_months)
        credit = lookup(
            context,
            "ny.formit201.nyc_school_tax_credit_proration_chart_table_2",
            keys=[months, "married_filing_jointly"],
            type="money",
            column="credit",
        )
        if credit is None:
            return no_value(evidence=[ev_mfj_both_py, ev_line69])
        return value(credit, evidence=[ev_mfj_both_py, ev_line69])

    if (t_months == cur_12 and s_months > 0 and s_months < cur_12) or (
        s_months == cur_12 and t_months > 0 and t_months < cur_12
    ):
        py_months = s_months if t_months == cur_12 else t_months
        c_fy = lookup(
            context,
            "ny.formit201.nyc_school_tax_credit_fixed_table_1",
            keys=["married_filing_separately", income_key],
            type="money",
            column="credit",
        )
        c_py = lookup(
            context,
            "ny.formit201.nyc_school_tax_credit_proration_chart_table_2",
            keys=[py_months, "married_filing_separately"],
            type="money",
            column="credit",
        )
        if c_fy is None or c_py is None:
            return no_value(evidence=[ev_mfj_one_fy_one_py, ev_line69])
        return value(c_fy + c_py, evidence=[ev_mfj_one_fy_one_py, ev_line69])

    if (t_months == cur_12 and s_months == 0) or (s_months == cur_12 and t_months == 0):
        elect_joint_nyc = fact(
            context,
            "elect_nyc_tax_as_both_full_year_residents",
            type="boolean",
            label="Elect to calculate NYC tax as if both spouses were full-year NYC residents (MFJ one-FY/one-NR)",
        )
        key_one_fy = "married_filing_jointly" if elect_joint_nyc else "married_filing_separately"
        credit = lookup(
            context,
            "ny.formit201.nyc_school_tax_credit_fixed_table_1",
            keys=[key_one_fy, income_key],
            type="money",
            column="credit",
        )
        if credit is None:
            return no_value(evidence=[ev_mfj_one_fy_one_nr, ev_line69])
        return value(credit, evidence=[ev_mfj_one_fy_one_nr, ev_line69])

    py_months = t_months if t_months > 0 else s_months
    credit = lookup(
        context,
        "ny.formit201.nyc_school_tax_credit_proration_chart_table_2",
        keys=[py_months, "married_filing_separately"],
        type="money",
        column="credit",
    )
    if credit is None:
        return no_value(evidence=[ev_mfj_one_py_one_nr, ev_line69])
    return value(credit, evidence=[ev_mfj_one_py_one_nr, ev_line69])


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_4.field_11",
    type="money",
    mode="calculated",
    provides="nyc_school_tax_credit_rate_reduction_amount",
)
def nyc_school_tax_credit_rate_reduction_amount(context):
    ev_line69a = embedded(
        "69a NYC school tax credit (rate reduction amount).................. 69a .00"
    )
    ev_not_resident = instruction(
        "ny.source_documents.it201i_2025.section_0056",
        "If you are not a New York City resident or part-year resident, you\n"
        "do not qualify to claim this credit. Go to line 70.",
    )
    ev_dep_or_income = instruction(
        "ny.source_documents.it201i_2025.section_0056",
        "If you are a New York City resident or part-year resident and\n"
        "you marked Yes at item C on the front of Form IT-201 indicating\n"
        "that you can be claimed as a dependent on another taxpayer’s\n"
        "federal return, or your income (see below) is more than\n"
        "$500,000, you do not qualify to claim this credit. Go to line 70.",
    )
    ev_qualify = instruction(
        "ny.source_documents.it201i_2025.section_0056",
        "If you are a New York City resident or part-year resident and\n"
        "marked No at item C on the front of Form IT-201, use your New\n"
        "York City taxable income (see below) to calculate your credit.",
    )
    ev_income_def = instruction(
        "ny.source_documents.it201i_2025.section_0056",
        "Income, for purposes of determining your New York City school\n"
        "tax credit, means your federal adjusted gross income from\n"
        "Form IT-201, line 19, minus distributions from an individual\n"
        "retirement account and an individual retirement annuity, from\n"
        "Form IT-201, line 9, if they were included in your federal\n"
        "adjusted gross income.",
    )
    ev_table = instruction(
        "ny.source_documents.it201i_2025.section_0056",
        "Calculation of NYC school tax credit\n"
        "(rate reduction amount) for married filing jointly ",
    )

    claimed_as_dep = (
        field(
            context,
            "ny.source_documents.it201_2025_fill_in.page_1.field_35",
            type="choice",
        )
        == "yes"
    )
    if claimed_as_dep:
        return no_value(evidence=[ev_dep_or_income, ev_line69a])

    tp_m = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_1.field_48",
        type="whole_number",
    )
    sp_m = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_1.field_49",
        type="whole_number",
    )
    t_months = 0 if tp_m is None else tp_m
    s_months = 0 if sp_m is None else sp_m
    if t_months == 0 and s_months == 0:
        return no_value(evidence=[ev_not_resident, ev_line69a])

    line_19 = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_2.field_24",
        type="money",
    )
    if line_19 is None:
        return no_value(evidence=[ev_income_def, ev_line69a])

    line_9 = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_2.field_11",
        type="money",
        blank="zero",
    )
    income = line_19 - line_9
    if income > dollars(500000):
        return no_value(evidence=[ev_dep_or_income, ev_line69a])

    line_47 = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_3.field_12",
        type="money",
    )
    if line_47 is not None:
        city_taxable_income = line_47
    else:
        city_taxable_income = semantic_value(
            context,
            "nyc_taxable_income",
            type="money",
        )

    if city_taxable_income is None or city_taxable_income <= dollars(0):
        return no_value(evidence=[ev_qualify, ev_line69a])

    table_status = "single"
    if (
        field(
            context,
            "ny.source_documents.it201_2025_fill_in.page_1.field_29",
            type="choice",
        )
        == "married_filing_jointly"
    ):
        table_status = "married_filing_jointly"
    elif (
        field(
            context,
            "ny.source_documents.it201_2025_fill_in.page_1.field_30",
            type="choice",
        )
        == "married_filing_separately"
    ):
        table_status = "married_filing_separately"
    elif (
        field(
            context,
            "ny.source_documents.it201_2025_fill_in.page_1.field_31",
            type="choice",
        )
        == "head_of_household"
    ):
        table_status = "head_of_household"
    elif (
        field(
            context,
            "ny.source_documents.it201_2025_fill_in.page_1.field_32",
            type="choice",
        )
        == "qualifying_surviving_spouse"
    ):
        table_status = "qualifying_surviving_spouse"

    base_amount = lookup(
        context,
        "ny.formit201.nyc_school_tax_credit_rate_reduction",
        keys=[table_status, city_taxable_income],
        type="money",
        column="base_amount",
    )
    rate = lookup(
        context,
        "ny.formit201.nyc_school_tax_credit_rate_reduction",
        keys=[table_status, city_taxable_income],
        type="rate",
        column="rate",
    )
    amount_over = lookup(
        context,
        "ny.formit201.nyc_school_tax_credit_rate_reduction",
        keys=[table_status, city_taxable_income],
        type="money",
        column="amount_over",
    )

    if base_amount is None:
        return no_value(evidence=[ev_table, ev_line69a])

    credit = base_amount
    if rate is not None and rate > 0:
        over = dollars(0) if amount_over is None else amount_over
        credit = credit + rate * (city_taxable_income - over)

    res = round_dollars(credit)
    if res <= dollars(0):
        return no_value(evidence=[ev_table, ev_line69a])
    return value(res, evidence=[ev_table, ev_line69a])

@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_4.field_12",
    type="text",
    mode="user_entry",
)
def nyc_earned_income_credit_irs_calculation(context):
    irs_calc = fact(
        context,
        "nyc_earned_income_credit_irs_calculation",
        type="text",
        label="NYC earned income credit",
        description="Enter EIC if the IRS is calculating your federal earned income credit",
    )
    return value(
        irs_calc,
        evidence=[
            instruction(
                "ny.source_documents.it201i_2025.section_0056",
                "write EIC in the box to the left of the money column, and\nleave the money column blank on line 70.",
            ),
            embedded("70 NYC earned income credit 70 .00"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_4.field_13",
    type="money",
    mode="user_entry",
)
def nyc_earned_income_credit(context):
    eic_calc = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_4.field_12",
        type="text",
    )
    if eic_calc == "EIC":
        return no_value(
            evidence=[
                instruction(
                    "ny.source_documents.it201i_2025.section_0056",
                    "write EIC in the box to the left of the money column, and\nleave the money column blank on line 70.",
                ),
                embedded("70 NYC earned income credit 70 .00"),
            ]
        )

    it215_credit = semantic_value(
        context,
        "it215_nyc_eic",
        type="money",
    )
    if it215_credit is not None:
        return value(
            it215_credit,
            evidence=[
                instruction(
                    "ny.source_documents.it201i_2025.section_0056",
                    "If you qualify, complete either\nForm IT-215 or Form IT-209, and transfer the amount from\neither Form IT-215 or Form IT-209 to Form IT-201, line 70.",
                ),
                embedded("70 NYC earned income credit 70 .00"),
            ],
        )

    it209_credit = semantic_value(
        context,
        "nyc_eic",
        type="money",
    )
    if it209_credit is not None:
        return value(
            it209_credit,
            evidence=[
                instruction(
                    "ny.source_documents.it201i_2025.section_0056",
                    "If you qualify, complete either\nForm IT-215 or Form IT-209, and transfer the amount from\neither Form IT-215 or Form IT-209 to Form IT-201, line 70.",
                ),
                embedded("70 NYC earned income credit 70 .00"),
            ],
        )

    amount = fact(
        context,
        "nyc_earned_income_credit",
        type="money",
        label="NYC earned income credit",
    )
    return value(
        amount,
        evidence=[
            embedded("70 NYC earned income credit 70 .00"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_4.field_14",
    type="money",
    mode="calculated",
    provides="nyc_income_tax_elimination_credit",
)
def nyc_income_tax_elimination_credit(context):
    credit = semantic_value(
        context,
        "it270_nyc_income_tax_elimination_credit",
        type="money",
    )
    if credit is not None:
        return value(
            credit,
            evidence=[
                instruction(
                    "ny.source_documents.it201i_2025.section_0056",
                    "If you\nqualify, complete Form IT-270 and transfer the credit amount\nfrom Form IT-270 to Form IT-201, line 70a.",
                ),
                embedded("70a NYC income tax elimination credit 70a .00"),
            ],
        )

    amount = fact(
        context,
        "nyc_income_tax_elimination_credit",
        type="money",
        label="NYC income tax elimination credit",
    )
    return value(
        amount,
        evidence=[
            embedded("70a NYC income tax elimination credit 70a .00"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_4.field_15",
    type="money",
    mode="copied",
)
def other_refundable_credits_line_71(context):
    credits_amount = semantic_value(
        context,
        "total_nys_nyc_yonkers_mctmt_other_refundable_credits",
        type="money",
    )
    if credits_amount is None:
        return no_value(
            evidence=[
                embedded("71 Other refundable credits (Form IT-201-ATT, line 18)"),
            ]
        )
    return value(
        credits_amount,
        evidence=[
            instruction(
                "ny.source_documents.it201i_2025.section_0056",
                "Enter the total amount of other refundable credits from\nForm IT-201-ATT, Part 1, Section D, line 18.",
            ),
            embedded("71 Other refundable credits (Form IT-201-ATT, line 18)"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_4.field_16",
    type="money",
    mode="user_entry",
    provides="it201_nys_tax_withheld",
)
def total_nys_tax_withheld(context):
    withholding = fact(
        context,
        "total_nys_tax_withheld",
        type="money",
        label="Total New York State tax withheld",
    )
    return value(
        withholding,
        evidence=[
            instruction(
                "ny.source_documents.it201i_2025.section_0056",
                "Enter on the appropriate line your total New York State, New\nYork City, and Yonkers tax withheld from any of the following:",
            ),
            embedded("72 Total New York State tax withheld"),
        ],
    )

@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_4.field_17",
    type="money",
    mode="user_entry",
    provides="it201_nyc_tax_withheld",
)
def total_nyc_tax_withheld(context):
    withholding = fact(
        context,
        "total_nyc_tax_withheld",
        type="money",
        label="Total New York City tax withheld",
    )
    return value(
        withholding,
        evidence=[
            instruction(
                "ny.source_documents.it201i_2025.section_0056",
                "Enter on the appropriate line your total New York State, New\nYork City, and Yonkers tax withheld from any of the following:",
            ),
            embedded("73 Total New York City tax withheld ..................................... 73"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_4.field_18",
    type="money",
    mode="user_entry",
    provides="it201_yonkers_tax_withheld",
)
def total_yonkers_tax_withheld(context):
    withholding = fact(
        context,
        "total_yonkers_tax_withheld",
        type="money",
        label="Total Yonkers tax withheld",
    )
    return value(
        withholding,
        evidence=[
            instruction(
                "ny.source_documents.it201i_2025.section_0056",
                "Enter on the appropriate line your total New York State, New\nYork City, and Yonkers tax withheld from any of the following:",
            ),
            embedded("74 Total Yonkers tax withheld ............................................... 74"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_4.field_19",
    type="money",
    mode="user_entry",
)
def total_estimated_tax_payments_and_amount_paid_with_form_it_370(context):
    payments = fact(
        context,
        "total_estimated_tax_payments_and_amount_paid_with_form_it_370",
        type="money",
        label="Total estimated tax payments and amount paid with Form IT-370",
    )
    return value(
        payments,
        evidence=[
            instruction(
                "ny.source_documents.it201i_2025.section_0056",
                "Enter the total of:\n• your 2025 estimated tax payments for New York State, New\nYork City, Yonkers, and metropolitan commuter transportation\nmobility tax (include your last installment even if paid in\n2026).",
            ),
            embedded("75 Total estimated tax payments and amount paid with Form\u202fIT-370 75"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_4.field_20",
    type="money",
    mode="calculated",
    provides="total_payments",
)
def total_payments(context):
    source = embedded("76 Total payments (add lines 63 through 75)")
    line_65_eic = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_4.field_5",
        type="text",
    )
    line_70_eic = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_4.field_12",
        type="text",
    )
    if line_65_eic == "EIC" or line_70_eic == "EIC":
        return no_value(
            evidence=[
                instruction(
                    "ny.source_documents.it201i_2025.section_0056",
                    "do not complete lines 76\nthrough 80.",
                ),
                source,
            ]
        )

    line_63 = field(context, "ny.source_documents.it201_2025_fill_in.page_4.field_3", type="money", blank="zero")
    line_64 = field(context, "ny.source_documents.it201_2025_fill_in.page_4.field_4", type="money", blank="zero")
    line_65 = field(context, "ny.source_documents.it201_2025_fill_in.page_4.field_6", type="money", blank="zero")
    line_66 = field(context, "ny.source_documents.it201_2025_fill_in.page_4.field_7", type="money", blank="zero")
    line_67 = field(context, "ny.source_documents.it201_2025_fill_in.page_4.field_8", type="money", blank="zero")
    line_68 = field(context, "ny.source_documents.it201_2025_fill_in.page_4.field_9", type="money", blank="zero")
    line_69 = field(context, "ny.source_documents.it201_2025_fill_in.page_4.field_10", type="money", blank="zero")
    line_69a = field(context, "ny.source_documents.it201_2025_fill_in.page_4.field_11", type="money", blank="zero")
    line_70 = field(context, "ny.source_documents.it201_2025_fill_in.page_4.field_13", type="money", blank="zero")
    line_70a = field(context, "ny.source_documents.it201_2025_fill_in.page_4.field_14", type="money", blank="zero")
    line_71 = field(context, "ny.source_documents.it201_2025_fill_in.page_4.field_15", type="money", blank="zero")
    line_72 = field(context, "ny.source_documents.it201_2025_fill_in.page_4.field_16", type="money", blank="zero")
    line_73 = field(context, "ny.source_documents.it201_2025_fill_in.page_4.field_17", type="money", blank="zero")
    line_74 = field(context, "ny.source_documents.it201_2025_fill_in.page_4.field_18", type="money", blank="zero")
    line_75 = field(context, "ny.source_documents.it201_2025_fill_in.page_4.field_19", type="money", blank="zero")

    total = sum([
        line_63,
        line_64,
        line_65,
        line_66,
        line_67,
        line_68,
        line_69,
        line_69a,
        line_70,
        line_70a,
        line_71,
        line_72,
        line_73,
        line_74,
        line_75,
    ])
    return value(total, evidence=[source])


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_4.field_21",
    type="money",
    mode="calculated",
    provides="amount_overpaid",
)
def amount_overpaid(context):
    line_62 = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_4.field_2",
        type="money",
    )
    line_76 = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_4.field_20",
        type="money",
    )
    source = embedded("77 Amount overpaid (if line 76 is more than line 62, subtract line 62 from line 76)")
    if line_62 is None or line_76 is None:
        return no_value(evidence=[source])
    line_81 = field(context, "ny.source_documents.it201_2025_fill_in.page_4.field_30", type="money", blank="zero")
    if line_76 > line_62:
        net_overpay = (line_76 - line_62) - line_81
        if net_overpay > dollars(0):
            return value(net_overpay, evidence=[source])
    return no_value(evidence=[source])

@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_4.field_22",
    type="money",
    mode="calculated",
    provides="amount_available_for_refund",
)
def amount_available_for_refund(context):
    line_77 = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_4.field_21",
        type="money",
    )
    line_79 = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_4.field_27",
        type="money",
        blank="zero",
    )
    ev_calc = instruction(
        "ny.source_documents.it201i_2025.section_0057",
        "Subtract the amount on line 79 (estimated tax) from line 77. This\nis the amount available for refund.",
    )
    ev_line = embedded(
        "78 Amount of line 77 available for refund (subtract line 79 from line 77)"
    )
    if line_77 is None:
        return no_value(evidence=[ev_calc, ev_line])
    return value(max(dollars(0), line_77 - line_79), evidence=[ev_calc, ev_line])


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_4.field_23",
    type="money",
    mode="copied",
)
def nys_529_account_deposit(context):
    deposit = semantic_value(
        context,
        "total_nys_529_contribution_allocation",
        type="money",
    )
    ev_line = embedded(
        "78a Amount of line 78 that you want to deposit into a NYS 529 account (Form IT-195, line 4) (also submit Form IT-195) 78a"
    )
    if deposit is None:
        return no_value(evidence=[ev_line])
    return value(
        deposit,
        evidence=[
            instruction(
                "ny.source_documents.it201i_2025.section_0057",
                "Enter on line 78a the amount from Form IT-195, line 4.",
            ),
            ev_line,
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_4.field_24",
    type="money",
    mode="calculated",
    provides="total_refund_after_nys_529_deposit",
)
def total_refund_after_nys_529_deposit(context):
    line_78 = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_4.field_22",
        type="money",
    )
    line_78a = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_4.field_23",
        type="money",
        blank="zero",
    )
    ev_line = embedded(
        "78b Total refund after NYS 529 account deposit (subtract line 78a from line 78)"
    )
    ev_instr = instruction(
        "ny.source_documents.it201i_2025.section_0057",
        "Enter the amount of your overpayment you want refunded to\nyou.",
    )
    if line_78 is None:
        return no_value(evidence=[ev_instr, ev_line])
    return value(max(dollars(0), line_78 - line_78a), evidence=[ev_instr, ev_line])


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_4.field_25",
    type="choice",
    mode="choice",
)
def refund_choice_direct_deposit(context):
    line_78b = field(context, "ny.source_documents.it201_2025_fill_in.page_4.field_24", type="money")
    if line_78b is None or line_78b <= dollars(0):
        return no_value(evidence=[embedded("savings account (fill in line 83)")])
    selected = choice(
        context,
        "refund_choice",
        label="Mark one refund choice: direct deposit to checking or savings account (fill in line 83)",
        options={
            "direct_deposit": "Direct deposit to checking or savings account",
            "paper_check": "Paper check",
        },
    )
    ev_choice = instruction(
        "ny.source_documents.it201i_2025.section_0057",
        "You can choose either direct deposit to have the funds\n"
        "deposited directly into your bank account, or a paper check\n"
        "mailed to you. Mark an X in one box to indicate your choice.",
    )
    ev_line = embedded("savings account (fill in line 83)")
    if selected == "direct_deposit":
        return value("direct_deposit", evidence=[ev_choice, ev_line])
    return no_value(evidence=[ev_choice, ev_line])


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_4.field_26",
    type="choice",
    mode="choice",
)
def refund_choice_paper_check(context):
    line_78b = field(context, "ny.source_documents.it201_2025_fill_in.page_4.field_24", type="money")
    if line_78b is None or line_78b <= dollars(0):
        return no_value(evidence=[embedded("check")])
    selected = choice(
        context,
        "refund_choice",
        label="Mark one refund choice: direct deposit to checking or savings account (fill in line 83)",
        options={
            "direct_deposit": "Direct deposit to checking or savings account",
            "paper_check": "Paper check",
        },
    )
    ev_choice = instruction(
        "ny.source_documents.it201i_2025.section_0057",
        "You can choose either direct deposit to have the funds\n"
        "deposited directly into your bank account, or a paper check\n"
        "mailed to you. Mark an X in one box to indicate your choice.",
    )
    ev_line = embedded("check")
    if selected == "paper_check":
        return value("paper_check", evidence=[ev_choice, ev_line])
    return no_value(evidence=[ev_choice, ev_line])

@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_4.field_27",
    type="money",
    mode="user_entry",
)
def overpayment_applied_to_estimated_tax(context):
    ev = [
        embedded("79 Amount of line 77 that you want applied to your 2026"),
        embedded("estimated tax (see instructions)"),
    ]
    amount = fact(
        context,
        "overpayment_applied_to_estimated_tax",
        type="money",
        label="Amount of line 77 that you want applied to your 2026 estimated tax (see instructions)",
    )
    if amount is None:
        return no_value(evidence=ev)
    line_77 = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_4.field_21",
        type="money",
        blank="zero",
    )
    return value(min(max(dollars(0), amount), max(dollars(0), line_77)), evidence=ev)


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_4.field_28",
    type="boolean",
    mode="user_entry",
)
def pay_by_electronic_funds_withdrawal(context):
    pay_efw = fact(
        context,
        "pay_by_electronic_funds_withdrawal",
        type="boolean",
        label="To pay by electronic funds withdrawal, mark an X in the box and fill in lines 83 and 84",
    )
    return value(
        pay_efw,
        evidence=[
            embedded("To pay by electronic"),
            embedded("funds withdrawal, mark an X in the box"),
            embedded("and fill in lines 83 and 84."),
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_4.field_29",
    type="money",
    mode="calculated",
    provides="amount_you_owe",
)
def amount_you_owe(context):
    line_62 = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_4.field_2",
        type="money",
    )
    line_76 = field(
        context,
        "ny.source_documents.it201_2025_fill_in.page_4.field_20",
        type="money",
    )
    source = embedded("80 Amount you owe (if line 76 is less than line 62, subtract line 76 from line 62).")
    if line_62 is None or line_76 is None:
        return no_value(evidence=[source])
    line_81 = field(context, "ny.source_documents.it201_2025_fill_in.page_4.field_30", type="money", blank="zero")
    line_82 = field(context, "ny.source_documents.it201_2025_fill_in.page_4.field_31", type="money", blank="zero")
    if line_76 > line_62:
        excess = line_76 - line_62
        if line_81 > excess:
            return value(line_81 - excess + line_82, evidence=[source])
        return no_value(evidence=[source])
    owed = (line_62 - line_76) + line_81 + line_82
    if owed > dollars(0):
        return value(owed, evidence=[source])
    return no_value(evidence=[source])


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_4.field_30",
    type="money",
    mode="user_entry",
)
def estimated_tax_penalty(context):
    penalty_reg = semantic_value(
        context,
        "underpayment_penalty_regular_method",
        type="money",
    )
    if penalty_reg is not None:
        return value(
            penalty_reg,
            evidence=[
                instruction(
                    "ny.source_documents.it201i_2025.section_0057",
                    "If you owe an estimated tax penalty:\n1. Enter the penalty amount on line 81.",
                ),
                embedded("81 Estimated tax penalty (include this amount in line 80 or"),
            ],
        )
    penalty_short = semantic_value(
        context,
        "underpayment_penalty_short_method",
        type="money",
    )
    if penalty_short is not None:
        return value(
            penalty_short,
            evidence=[
                instruction(
                    "ny.source_documents.it201i_2025.section_0057",
                    "If you owe an estimated tax penalty:\n1. Enter the penalty amount on line 81.",
                ),
                embedded("81 Estimated tax penalty (include this amount in line 80 or"),
            ],
        )
    penalty = fact(
        context,
        "estimated_tax_penalty",
        type="money",
        label="Estimated tax penalty (include this amount in line 80 or reduce the overpayment on line 77)",
    )
    return value(
        penalty,
        evidence=[
            embedded("81 Estimated tax penalty (include this amount in line 80 or"),
            embedded("reduce the overpayment on line 77) ...................................."),
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_4.field_31",
    type="money",
    mode="user_entry",
)
def other_penalties_and_interest(context):
    amount = fact(
        context,
        "other_penalties_and_interest",
        type="money",
        label="Other penalties and interest",
    )
    return value(
        amount,
        evidence=[
            embedded("82 Other penalties and interest .............................................."),
        ],
    )

@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_4.field_32",
    type="boolean",
    mode="user_entry",
)
def funds_from_or_to_outside_us_account(context):
    outside = fact(
        context,
        "funds_from_or_to_outside_us_account",
        type="boolean",
        label="If the funds for your payment (or refund) would come from (or go to) an account outside the U.S., mark an X in this box",
    )
    return value(
        outside,
        evidence=[
            embedded(
                "If the funds for your payment (or refund) would come from (or go to) an account outside the U.S., mark an X in this box............"
            )
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_4.field_33",
    type="choice",
    mode="choice",
)
def bank_account_type_personal_checking(context):
    line_78b = field(context, "ny.source_documents.it201_2025_fill_in.page_4.field_24", type="money")
    if line_78b is None or line_78b <= dollars(0):
        return no_value(evidence=[embedded("Personal checking")])
    selected = choice(
        context,
        "bank_account_type",
        label="Account type: Personal checking",
        options={
            "personal_checking": "Personal checking",
            "personal_savings": "Personal savings",
            "business_checking": "Business checking",
            "business_savings": "Business savings",
        },
    )
    ev_instr = instruction(
        "ny.source_documents.it201i_2025.section_0057",
        "On line 83a, mark an X in the box for the type of account.",
    )
    ev_line = embedded("Personal checking")
    if selected == "personal_checking":
        return value("personal_checking", evidence=[ev_instr, ev_line])
    return no_value(evidence=[ev_instr, ev_line])


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_4.field_34",
    type="choice",
    mode="choice",
)
def bank_account_type_personal_savings(context):
    line_78b = field(context, "ny.source_documents.it201_2025_fill_in.page_4.field_24", type="money")
    if line_78b is None or line_78b <= dollars(0):
        return no_value(evidence=[embedded("Personal savings - or -")])
    selected = choice(
        context,
        "bank_account_type",
        label="Account type: Personal savings",
        options={
            "personal_checking": "Personal checking",
            "personal_savings": "Personal savings",
            "business_checking": "Business checking",
            "business_savings": "Business savings",
        },
    )
    ev_instr = instruction(
        "ny.source_documents.it201i_2025.section_0057",
        "On line 83a, mark an X in the box for the type of account.",
    )
    ev_line = embedded("Personal savings - or -")
    if selected == "personal_savings":
        return value("personal_savings", evidence=[ev_instr, ev_line])
    return no_value(evidence=[ev_instr, ev_line])


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_4.field_35",
    type="choice",
    mode="choice",
)
def bank_account_type_business_checking(context):
    line_78b = field(context, "ny.source_documents.it201_2025_fill_in.page_4.field_24", type="money")
    if line_78b is None or line_78b <= dollars(0):
        return no_value(evidence=[embedded("Business checking")])
    selected = choice(
        context,
        "bank_account_type",
        label="Account type: Business checking",
        options={
            "personal_checking": "Personal checking",
            "personal_savings": "Personal savings",
            "business_checking": "Business checking",
            "business_savings": "Business savings",
        },
    )
    ev_instr = instruction(
        "ny.source_documents.it201i_2025.section_0057",
        "On line 83a, mark an X in the box for the type of account.",
    )
    ev_line = embedded("Business checking")
    if selected == "business_checking":
        return value("business_checking", evidence=[ev_instr, ev_line])
    return no_value(evidence=[ev_instr, ev_line])


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_4.field_36",
    type="choice",
    mode="choice",
)
def bank_account_type_business_savings(context):
    line_78b = field(context, "ny.source_documents.it201_2025_fill_in.page_4.field_24", type="money")
    if line_78b is None or line_78b <= dollars(0):
        return no_value(evidence=[embedded("Business savings")])
    selected = choice(
        context,
        "bank_account_type",
        label="Account type: Business savings",
        options={
            "personal_checking": "Personal checking",
            "personal_savings": "Personal savings",
            "business_checking": "Business checking",
            "business_savings": "Business savings",
        },
    )
    ev_instr = instruction(
        "ny.source_documents.it201i_2025.section_0057",
        "On line 83a, mark an X in the box for the type of account.",
    )
    ev_line = embedded("Business savings")
    if selected == "business_savings":
        return value("business_savings", evidence=[ev_instr, ev_line])
    return no_value(evidence=[ev_instr, ev_line])


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_4.field_37",
    type="text",
    mode="user_entry",
)
def bank_routing_number(context):
    routing = fact(
        context,
        "bank_routing_number",
        type="text",
        label="83b Routing number",
    )
    return value(
        routing,
        evidence=[
            instruction(
                "ny.source_documents.it201i_2025.section_0057",
                "On line 83b, enter your bank’s 9-digit routing number (refer to\nyour check or contact your bank).",
            ),
            embedded("83b Routing number"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_4.field_38",
    type="text",
    mode="user_entry",
)
def bank_account_number(context):
    account = fact(
        context,
        "bank_account_number",
        type="text",
        label="83c Account number",
    )
    return value(
        account,
        evidence=[
            instruction(
                "ny.source_documents.it201i_2025.section_0057",
                "On line 83c, enter your account number.",
            ),
            embedded("83c Account number"),
        ],
    )

@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_4.field_39",
    type="date",
    mode="user_entry",
)
def electronic_funds_withdrawal_date(context):
    withdrawal_date = fact(
        context,
        "electronic_funds_withdrawal_date",
        type="date",
        label="84 Electronic funds withdrawal Date",
    )
    return value(
        withdrawal_date,
        evidence=[
            instruction(
                "ny.source_documents.it201i_2025.section_0057",
                "Enter the date you want the Tax Department to automatically\nwithdraw your payment from your bank account.",
            ),
            embedded("84 Electronic funds withdrawal Date"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_4.field_40",
    type="money",
    mode="user_entry",
)
def electronic_funds_withdrawal_amount(context):
    amount = fact(
        context,
        "electronic_funds_withdrawal_amount",
        type="money",
        label="84 Electronic funds withdrawal Amount",
    )
    return value(
        amount,
        evidence=[
            instruction(
                "ny.source_documents.it201i_2025.section_0057",
                "Enter the amount from line 80 you want electronically withdrawn.",
            ),
            embedded("84 Electronic funds withdrawal Date Amount .00"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_4.field_41",
    type="text",
    mode="user_entry",
)
def third_party_designee_name(context):
    name = fact(
        context,
        "third_party_designee_name",
        type="text",
        label="Print designee’s name",
    )
    return value(
        name,
        evidence=[
            instruction(
                "ny.source_documents.it201i_2025.section_0058",
                "– Print the designee’s name, phone number, email address,\n\nand any five numbers the designee chooses as their\npersonal identification number (PIN).",
            ),
            embedded("Print designee’s name"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_4.field_42",
    type="text",
    mode="user_entry",
)
def third_party_designee_phone_area_code(context):
    area_code = fact(
        context,
        "third_party_designee_phone_number.area_code",
        type="text",
        label="Designee’s phone number (area code) (subtracted)",
    )
    return value(
        area_code,
        evidence=[
            instruction(
                "ny.source_documents.it201i_2025.section_0058",
                "– Print the designee’s name, phone number, email address,\n\nand any five numbers the designee chooses as their\npersonal identification number (PIN).",
            ),
            embedded("Designee’s ( ) phone number"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_4.field_43",
    type="text",
    mode="user_entry",
)
def third_party_designee_phone_number(context):
    phone_number = fact(
        context,
        "third_party_designee_phone_number.number",
        type="text",
        label="Designee’s phone number",
    )
    return value(
        phone_number,
        evidence=[
            instruction(
                "ny.source_documents.it201i_2025.section_0058",
                "– Print the designee’s name, phone number, email address,\n\nand any five numbers the designee chooses as their\npersonal identification number (PIN).",
            ),
            embedded("Designee’s ( ) phone number"),
        ],
    )

@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_4.field_44",
    type="choice",
    mode="choice",
)
def third_party_designee_yes(context):
    selected = choice(
        context,
        "third_party_designee",
        label="Third-party designee? (see instr.) Yes",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    ev_line = embedded("Yes")
    ev_instr = instruction(
        "ny.source_documents.it201i_2025.section_0058",
        "• If Yes, mark an X in the Yes box.",
    )
    if selected == "yes":
        return value("yes", evidence=[ev_instr, ev_line])
    return no_value(evidence=[ev_instr, ev_line])


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_4.field_45",
    type="choice",
    mode="choice",
)
def third_party_designee_no(context):
    selected = choice(
        context,
        "third_party_designee",
        label="Third-party designee? (see instr.) No",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    ev_line = embedded("No")
    ev_instr = instruction(
        "ny.source_documents.it201i_2025.section_0058",
        "• If No, mark an X in the No box.",
    )
    if selected == "no":
        return value("no", evidence=[ev_instr, ev_line])
    return no_value(evidence=[ev_instr, ev_line])


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_4.field_46",
    type="text",
    mode="user_entry",
)
def third_party_designee_email(context):
    email = fact(
        context,
        "third_party_designee_email",
        type="text",
        label="Email:",
    )
    return value(
        email,
        evidence=[
            instruction(
                "ny.source_documents.it201i_2025.section_0058",
                "– Print the designee’s name, phone number, email address,\n\nand any five numbers the designee chooses as their\npersonal identification number (PIN).",
            ),
            embedded("Email:"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_4.field_47",
    type="text",
    mode="user_entry",
)
def third_party_designee_pin(context):
    pin = fact(
        context,
        "third_party_designee_pin",
        type="text",
        label="Personal identification number (PIN)",
    )
    return value(
        pin,
        evidence=[
            instruction(
                "ny.source_documents.it201i_2025.section_0058",
                "– Print the designee’s name, phone number, email address,\n\nand any five numbers the designee chooses as their\npersonal identification number (PIN).",
            ),
            embedded("Personal identification"),
            embedded("number (PIN)"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_4.field_48",
    type="text",
    mode="user_entry",
)
def preparer_nytprin(context):
    nytprin = fact(
        context,
        "preparer_nytprin",
        type="text",
        label="Preparer’s NYTPRIN",
    )
    return value(
        nytprin,
        evidence=[
            instruction(
                "ny.source_documents.it201i_2025.section_0059",
                "When completing this section, enter your New York tax preparer\nregistration identification number (NYTPRIN) if you are required\nto have one.",
            ),
            embedded("Preparer’s NYTPRIN"),
        ],
    )

@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_4.field_49",
    type="text",
    mode="user_entry",
)
def preparer_nytprin_exclusion_code(context):
    code = fact(
        context,
        "preparer_nytprin_exclusion_code",
        type="text",
        label="NYTPRIN excl. code",
    )
    return value(
        code,
        evidence=[
            instruction(
                "ny.source_documents.it201i_2025.section_0059",
                "If you are not required to have a NYTPRIN, enter\n"
                "in the NYTPRIN excl. code box one of the specified 2-digit\n"
                "codes listed below that indicates why you are exempt from the\n"
                "registration requirement.",
            ),
            embedded("NYTPRIN excl. code"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_4.field_50",
    type="text",
    mode="user_entry",
)
def preparer_printed_name(context):
    name = fact(
        context,
        "preparer_printed_name",
        type="text",
        label="Preparer’s printed name",
    )
    return value(
        name,
        evidence=[
            instruction(
                "ny.source_documents.it201i_2025.section_0059",
                "If you pay someone to prepare your return, the paid preparer\n"
                "must also sign it and fill in the other blanks in the paid preparer’s\n"
                "area of your return.",
            ),
            embedded("Preparer’s printed name"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_4.field_51",
    type="text",
    mode="user_entry",
)
def preparer_firm_name(context):
    name = fact(
        context,
        "preparer_firm_name",
        type="text",
        label="Firm’s name (or yours, if self-employed)",
    )
    return value(
        name,
        evidence=[
            instruction(
                "ny.source_documents.it201i_2025.section_0059",
                "If you pay someone to prepare your return, the paid preparer\n"
                "must also sign it and fill in the other blanks in the paid preparer’s\n"
                "area of your return.",
            ),
            embedded("Firm’s name (or yours, if self-employed)"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_4.field_52",
    type="text",
    mode="user_entry",
)
def preparer_ptin_or_ssn(context):
    ptin_ssn = fact(
        context,
        "preparer_ptin_or_ssn",
        type="text",
        label="Preparer’s PTIN or SSN",
    )
    return value(
        ptin_ssn,
        evidence=[
            instruction(
                "ny.source_documents.it201i_2025.section_0059",
                "Also, you must enter your federal preparer tax\n"
                "identification number (PTIN) if you have one; if not, you must\n"
                "enter your Social Security number.",
            ),
            embedded("Preparer’s PTIN or SSN"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_4.field_53",
    type="text",
    mode="user_entry",
)
def taxpayer_occupation(context):
    occupation = fact(
        context,
        "taxpayer_occupation",
        type="text",
        label="Your occupation",
    )
    return value(
        occupation,
        evidence=[
            instruction(
                "ny.source_documents.it201i_2025.section_0060",
                "In the spaces provided at the bottom of page 4, sign and date\n"
                "your original return and enter your occupation.",
            ),
            embedded("Your occupation"),
        ],
    )

@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_4.field_54",
    type="text",
    mode="user_entry",
)
def preparer_address_line_1(context):
    address = fact(
        context,
        "preparer_address_line_1",
        type="text",
        label="Address",
    )
    return value(
        address,
        evidence=[
            instruction(
                "ny.source_documents.it201i_2025.section_0059",
                "If you pay someone to prepare your return, the paid preparer\n"
                "must also sign it and fill in the other blanks in the paid preparer’s\n"
                "area of your return.",
            ),
            embedded("Address"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_4.field_55",
    type="text",
    mode="user_entry",
)
def preparer_ein(context):
    ein = fact(
        context,
        "preparer_ein",
        type="text",
        label="Employer identification number",
    )
    return value(
        ein,
        evidence=[
            instruction(
                "ny.source_documents.it201i_2025.section_0059",
                "If you pay someone to prepare your return, the paid preparer\n"
                "must also sign it and fill in the other blanks in the paid preparer’s\n"
                "area of your return.",
            ),
            embedded("Employer identification number"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_4.field_56",
    type="text",
    mode="user_entry",
)
def spouse_occupation(context):
    occupation = fact(
        context,
        "spouse_occupation",
        type="text",
        label="Spouse’s signature and occupation (if joint return)",
    )
    return value(
        occupation,
        evidence=[
            instruction(
                "ny.source_documents.it201i_2025.section_0060",
                "If you are married and filing a joint return, enter your spouse’s\n"
                "occupation.",
            ),
            embedded("Spouse’s signature and occupation (if joint return)"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_4.field_57",
    type="text",
    mode="user_entry",
)
def preparer_address_line_2(context):
    address = fact(
        context,
        "preparer_address_line_2",
        type="text",
        label="Address",
    )
    return value(
        address,
        evidence=[
            instruction(
                "ny.source_documents.it201i_2025.section_0059",
                "If you pay someone to prepare your return, the paid preparer\n"
                "must also sign it and fill in the other blanks in the paid preparer’s\n"
                "area of your return.",
            ),
            embedded("Address"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_4.field_58",
    type="date",
    mode="user_entry",
)
def preparer_signature_date(context):
    sig_date = fact(
        context,
        "preparer_signature_date",
        type="date",
        label="Date",
    )
    return value(
        sig_date,
        evidence=[
            instruction(
                "ny.source_documents.it201i_2025.section_0059",
                "If you pay someone to prepare your return, the paid preparer\n"
                "must also sign it and fill in the other blanks in the paid preparer’s\n"
                "area of your return.",
            ),
            embedded("Date"),
        ],
    )

@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_4.field_59",
    type="date",
    mode="user_entry",
)
def taxpayer_signature_date(context):
    sig_date = fact(
        context,
        "taxpayer_signature_date",
        type="date",
        label="Date",
    )
    return value(
        sig_date,
        evidence=[
            instruction(
                "ny.source_documents.it201i_2025.section_0060",
                "In the spaces provided at the bottom of page 4, sign and date\n"
                "your original return and enter your occupation.",
            ),
            embedded("Date"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_4.field_60",
    type="text",
    mode="user_entry",
)
def taxpayer_daytime_phone_number_area_code(context):
    area_code = fact(
        context,
        "taxpayer_daytime_phone_number.area_code",
        type="text",
        label="Daytime phone number (area code) (subtracted)",
    )
    return value(
        area_code,
        evidence=[
            instruction(
                "ny.source_documents.it201i_2025.section_0060",
                "Daytime phone number\n"
                "This entry will enable the Tax Department to correct minor errors\n"
                "or omissions by calling you rather than writing or sending back\n"
                "your return.",
            ),
            embedded("( )"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_4.field_61",
    type="text",
    mode="user_entry",
)
def taxpayer_daytime_phone_number_number(context):
    phone_number = fact(
        context,
        "taxpayer_daytime_phone_number.number",
        type="text",
        label="Daytime phone number",
    )
    return value(
        phone_number,
        evidence=[
            instruction(
                "ny.source_documents.it201i_2025.section_0060",
                "Daytime phone number\n"
                "This entry will enable the Tax Department to correct minor errors\n"
                "or omissions by calling you rather than writing or sending back\n"
                "your return.",
            ),
            embedded("( )"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_4.field_62",
    type="text",
    mode="user_entry",
)
def preparer_email(context):
    email = fact(
        context,
        "preparer_email",
        type="text",
        label="Email:",
    )
    return value(
        email,
        evidence=[
            instruction(
                "ny.source_documents.it201i_2025.section_0059",
                "If you pay someone to prepare your return, the paid preparer\n"
                "must also sign it and fill in the other blanks in the paid preparer’s\n"
                "area of your return.",
            ),
            embedded("Email:"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201_2025_fill_in.page_4.field_63",
    type="text",
    mode="user_entry",
)
def taxpayer_email(context):
    email = fact(
        context,
        "taxpayer_email",
        type="text",
        label="Email:",
    )
    return value(
        email,
        evidence=[
            embedded("Email:"),
        ],
    )
