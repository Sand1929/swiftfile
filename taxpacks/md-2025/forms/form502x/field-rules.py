@field_rule(target="md.source_documents.2025_form_502x.page_1.field_1", type="text", mode="user_entry")
def fiscal_year_begin_date(context):
    val = fact(context, "fiscal_year_begin_date", type="text", label="OR FISCAL YEAR BEGINNING")
    if val is None:
        return no_value(evidence=[embedded("OR FISCAL YEAR BEGINNING")])
    return value(val, evidence=[embedded("OR FISCAL YEAR BEGINNING")])

@field_rule(target="md.source_documents.2025_form_502x.page_1.field_2", type="date", mode="user_entry")
def fiscal_year_end_date(context):
    val = fact(context, "fiscal_year_end_date", type="date", label="2025, ENDING")
    if val is None:
        return no_value(evidence=[embedded("2025, ENDING")])
    return value(val, evidence=[embedded("2025, ENDING")])

@field_rule(target="md.source_documents.2025_form_502x.page_1.field_3", type="text", mode="user_entry")
def taxpayer_ssn(context):
    val = fact(context, "taxpayer_ssn", type="text", label="Your Social Security Number")
    if val is None:
        return no_value(evidence=[embedded("Your Social Security Number")])
    return value(val, evidence=[embedded("Your Social Security Number")])

@field_rule(target="md.source_documents.2025_form_502x.page_1.field_4", type="text", mode="user_entry")
def spouse_ssn(context):
    val = fact(context, "spouse_ssn", type="text", label="Spouse's Social Security Number")
    if val is None:
        return no_value(evidence=[embedded("Spouse's Social Security Number")])
    return value(val, evidence=[embedded("Spouse's Social Security Number")])

@field_rule(target="md.source_documents.2025_form_502x.page_1.field_5", type="text", mode="user_entry")
def taxpayer_first_name(context):
    val = fact(context, "taxpayer_first_name", type="text", label="Your First Name")
    if val is None:
        return no_value(evidence=[embedded("Your First Name")])
    return value(val, evidence=[embedded("Your First Name")])

@field_rule(
    target="md.source_documents.2025_form_502x.page_1.field_6",
    type="text",
    mode="user_entry",
)
def primary_middle_initial(context):
    mi = fact(
        context,
        "taxpayer_middle_initial",
        type="text",
        label="Your middle initial",
    )
    return value(mi, evidence=[embedded("MI")])


@field_rule(
    target="md.source_documents.2025_form_502x.page_1.field_7",
    type="text",
    mode="user_entry",
)
def primary_last_name(context):
    last_name = fact(
        context,
        "taxpayer_last_name",
        type="text",
        label="Your Last Name",
    )
    return value(last_name, evidence=[embedded("Your Last Name")])


@field_rule(
    target="md.source_documents.2025_form_502x.page_1.field_8",
    type="text",
    mode="user_entry",
)
def spouse_first_name_input(context):
    first_name = fact(
        context,
        "spouse_first_name",
        type="text",
        label="Spouse's First Name",
    )
    return value(first_name, evidence=[embedded("Spouse's First Name")])


@field_rule(
    target="md.source_documents.2025_form_502x.page_1.field_9",
    type="text",
    mode="user_entry",
)
def spouse_middle_initial_input(context):
    mi = fact(
        context,
        "spouse_middle_initial",
        type="text",
        label="Spouse's Middle Initial",
    )
    return value(mi, evidence=[embedded("MI")])


@field_rule(
    target="md.source_documents.2025_form_502x.page_1.field_10",
    type="text",
    mode="user_entry",
)
def spouse_last_name_input(context):
    last_name = fact(
        context,
        "spouse_last_name",
        type="text",
        label="Spouse's Last Name",
    )
    return value(last_name, evidence=[embedded("Spouse's Last Name")])

@field_rule(
    target="md.source_documents.2025_form_502x.page_1.field_11",
    type="text",
    mode="user_entry",
)
def mailing_address_line_1_input(context):
    addr1 = fact(
        context,
        "mailing_address_line_1",
        type="text",
        label="Current Mailing Address Line 1 (Street No. and Street Name or PO Box)",
    )
    return value(
        addr1,
        evidence=[
            embedded(
                "Current Mailing Address Line 1 (Street No. and Street Name or PO Box)"
            )
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502x.page_1.field_12",
    type="text",
    mode="user_entry",
)
def mailing_address_line_2_input(context):
    addr2 = fact(
        context,
        "mailing_address_line_2",
        type="text",
        label="Line 2 Current Mailing Address (Apt No., Suite No., Floor No.)",
    )
    return value(
        addr2,
        evidence=[
            embedded("Line 2 Current Mailing Address (Apt No., Suite No., Floor No.)")
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502x.page_1.field_13",
    type="text",
    mode="user_entry",
)
def mailing_address_city_input(context):
    city = fact(
        context,
        "mailing_address_city",
        type="text",
        label="City or Town",
    )
    return value(city, evidence=[embedded("City or Town")])


@field_rule(
    target="md.source_documents.2025_form_502x.page_1.field_14",
    type="text",
    mode="user_entry",
)
def mailing_address_state_input(context):
    st = fact(
        context,
        "mailing_address_state",
        type="text",
        label="State",
    )
    return value(st, evidence=[embedded("State")])


@field_rule(
    target="md.source_documents.2025_form_502x.page_1.field_15",
    type="text",
    mode="user_entry",
)
def mailing_address_zip_input(context):
    zip_code = fact(
        context,
        "mailing_address_zip",
        type="text",
        label="ZIP Code + 4",
    )
    return value(zip_code, evidence=[embedded("ZIP Code + 4")])

@field_rule(
    target="md.source_documents.2025_form_502x.page_1.field_16",
    type="text",
    mode="user_entry",
)
def mailing_address_foreign_country_input(context):
    country = fact(
        context,
        "mailing_address_foreign_country",
        type="text",
        label="Foreign Country Name",
    )
    return value(country, evidence=[embedded("Foreign Country Name")])


@field_rule(
    target="md.source_documents.2025_form_502x.page_1.field_17",
    type="text",
    mode="user_entry",
)
def mailing_address_foreign_province_input(context):
    province = fact(
        context,
        "mailing_address_foreign_province",
        type="text",
        label="Foreign Province/State/County",
    )
    return value(province, evidence=[embedded("Foreign Province/State/County")])


@field_rule(
    target="md.source_documents.2025_form_502x.page_1.field_18",
    type="text",
    mode="user_entry",
)
def mailing_address_foreign_postal_code_input(context):
    postal_code = fact(
        context,
        "mailing_address_foreign_postal_code",
        type="text",
        label="Foreign Postal Code",
    )
    return value(postal_code, evidence=[embedded("Foreign Postal Code")])

@field_rule(
    target="md.source_documents.2025_form_502x.page_1.field_19",
    type="text",
    mode="calculated",
    provides="maryland_political_subdivision_code",
)
def maryland_political_subdivision_code(context):
    form_text = embedded("4 Digit Political Subdivision Code (See Instruction 6)")
    instr = instruction(
        "md.source_documents.2025_form_502x.section_0008",
        "1. Find your 4-Digit Political Subdivision Code in the\nLIST OF INCORPORATED CITIES, TOWNS, AND TAX-\nING AREAS IN MARYLAND and enter this number\non the 4-DIGIT POLITICAL SUBDIVISION CODE\nline.",
    )
    county = fact(
        context,
        "physical_address_county",
        type="text",
        label="Maryland County",
    )
    subdivision = fact(
        context,
        "political_subdivision_name",
        type="text",
        label="Maryland Political Subdivision",
    )
    if county is None or subdivision is None:
        return no_value(evidence=[form_text, instr])
    code = lookup(
        context,
        "md.form502x.political_subdivisions",
        keys=[county, subdivision],
        type="text",
        column="code",
    )
    if code is None:
        return no_value(evidence=[form_text, instr])
    return value(code, evidence=[form_text, instr])

@field_rule(
    target="md.source_documents.2025_form_502x.page_1.field_20",
    type="text",
    mode="user_entry",
)
def political_subdivision_input(context):
    subdivision = fact(
        context,
        "political_subdivision_name",
        type="text",
        label="Maryland Political Subdivision",
    )
    return value(
        subdivision,
        evidence=[embedded("Maryland Political Subdivision (See Instruction 6)")],
    )


@field_rule(
    target="md.source_documents.2025_form_502x.page_1.field_21",
    type="text",
    mode="user_entry",
)
def physical_address_line_1_input(context):
    line_1 = fact(
        context,
        "physical_address_line_1",
        type="text",
        label="Maryland Physical Address Line 1",
    )
    return value(
        line_1,
        evidence=[
            embedded(
                "Maryland Physical Address Line 1 (Street No. and Street Name) (No PO Box)"
            )
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502x.page_1.field_22",
    type="text",
    mode="user_entry",
)
def physical_address_line_2_input(context):
    line_2 = fact(
        context,
        "physical_address_line_2",
        type="text",
        label="Maryland Physical Address Line 2",
    )
    return value(
        line_2,
        evidence=[
            embedded(
                "Maryland Physical Address Line 2 (Apt No., Suite No., Floor No.) (No PO Box)"
            )
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502x.page_1.field_23",
    type="text",
    mode="user_entry",
)
def physical_address_city_input(context):
    city = fact(
        context,
        "physical_address_city",
        type="text",
        label="City",
    )
    return value(city, evidence=[embedded("City")])


@field_rule(
    target="md.source_documents.2025_form_502x.page_1.field_24",
    type="text",
    mode="user_entry",
)
def physical_address_zip_input(context):
    zip_code = fact(
        context,
        "physical_address_zip",
        type="text",
        label="ZIP Code + 4",
    )
    return value(zip_code, evidence=[embedded("ZIP Code + 4")])

@field_rule(
    target="md.source_documents.2025_form_502x.page_1.field_25",
    type="text",
    mode="user_entry",
)
def physical_address_county_input(context):
    county = fact(
        context,
        "physical_address_county",
        type="text",
        label="Maryland County",
    )
    return value(county, evidence=[embedded("Maryland County")])


@field_rule(
    target="md.source_documents.2025_form_502x.page_1.field_26",
    type="boolean",
    mode="user_entry",
)
def taxpayer_age_65_or_over_input(context):
    is_65 = fact(
        context,
        "exemption_age_65_or_over_taxpayer",
        type="boolean",
        label="Check here if you are: 65 or over",
    )
    return value(
        is_65,
        evidence=[
            embedded("Check here if you are:"),
            embedded("65 or over"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502x.page_1.field_27",
    type="boolean",
    mode="user_entry",
)
def taxpayer_blind_input(context):
    is_blind = fact(
        context,
        "exemption_blind_taxpayer",
        type="boolean",
        label="Check here if you are: Blind",
    )
    return value(
        is_blind,
        evidence=[
            embedded("Check here if you are:"),
            embedded("Blind"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502x.page_1.field_28",
    type="boolean",
    mode="user_entry",
)
def spouse_age_65_or_over_input(context):
    status = choice(context, 'filing_status', label='Filing status', options={'dependent_taxpayer': 'Dependent taxpayer', 'head_of_household': 'Head of household', 'married_filing_jointly': 'Married filing jointly', 'married_filing_separately': 'Married filing separately', 'qualifying_surviving_spouse': 'Qualifying surviving spouse', 'single': 'Single'})
    if status != 'married_filing_jointly':
        return no_value(evidence=[embedded("Check here if your spouse is:"), embedded("65 or over")])
    is_65 = fact(
        context,
        "exemption_age_65_or_over_spouse",
        type="boolean",
        label="Check here if your spouse is: 65 or over",
    )
    return value(
        is_65,
        evidence=[
            embedded("Check here if your spouse is:"),
            embedded("65 or over"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502x.page_1.field_29",
    type="boolean",
    mode="user_entry",
)
def spouse_blind_input(context):
    status = choice(context, 'filing_status', label='Filing status', options={'dependent_taxpayer': 'Dependent taxpayer', 'head_of_household': 'Head of household', 'married_filing_jointly': 'Married filing jointly', 'married_filing_separately': 'Married filing separately', 'qualifying_surviving_spouse': 'Qualifying surviving spouse', 'single': 'Single'})
    if status != 'married_filing_jointly':
        return no_value(evidence=[embedded("Check here if your spouse is:"), embedded("Blind")])
    is_blind = fact(
        context,
        "exemption_blind_spouse",
        type="boolean",
        label="Check here if your spouse is: Blind",
    )
    return value(
        is_blind,
        evidence=[
            embedded("Check here if your spouse is:"),
            embedded("Blind"),
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_502x.page_1.field_30",
    type="choice",
    mode="choice",
)
def net_operating_loss_carry_back(context):
    nol_type = choice(
        context,
        "net_operating_loss_type",
        label="Net operating loss type",
        options={
            "carry_back": "Carry back (farming loss only)",
            "carry_forward": "Carry forward",
        },
    )
    if nol_type == "carry_back":
        return value(
            "carry_back",
            evidence=[
                embedded("IF THIS IS BEING FILED TO CLAIM A NET OPERATING LOSS, CHECK"),
                embedded("THE APPROPRIATE BOX:"),
                embedded("CARRY BACK (farming loss only)"),
            ],
        )
    return no_value(
        evidence=[
            embedded("IF THIS IS BEING FILED TO CLAIM A NET OPERATING LOSS, CHECK"),
            embedded("THE APPROPRIATE BOX:"),
            embedded("CARRY BACK (farming loss only)"),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_502x.page_1.field_31",
    type="choice",
    mode="choice",
)
def net_operating_loss_carry_forward(context):
    nol_type = choice(
        context,
        "net_operating_loss_type",
        label="Net operating loss type",
        options={
            "carry_back": "Carry back (farming loss only)",
            "carry_forward": "Carry forward",
        },
    )
    if nol_type == "carry_forward":
        return value(
            "carry_forward",
            evidence=[
                embedded("IF THIS IS BEING FILED TO CLAIM A NET OPERATING LOSS, CHECK"),
                embedded("THE APPROPRIATE BOX:"),
                embedded("CARRY FORWARD"),
            ],
        )
    return no_value(
        evidence=[
            embedded("IF THIS IS BEING FILED TO CLAIM A NET OPERATING LOSS, CHECK"),
            embedded("THE APPROPRIATE BOX:"),
            embedded("CARRY FORWARD"),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_502x.page_1.field_32",
    type="choice",
    mode="choice",
)
def address_different_from_original_return_yes(context):
    diff = choice(
        context,
        "is_address_different_from_original_return",
        label="Is this address different from the address on your original return?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if diff == "yes":
        return value(
            "yes",
            evidence=[
                embedded("Is this address different from the address on your original return?"),
                embedded("YES"),
            ],
        )
    return no_value(
        evidence=[
            embedded("Is this address different from the address on your original return?"),
            embedded("YES"),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_502x.page_1.field_33",
    type="choice",
    mode="choice",
)
def address_different_from_original_return_no(context):
    diff = choice(
        context,
        "is_address_different_from_original_return",
        label="Is this address different from the address on your original return?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if diff == "no":
        return value(
            "no",
            evidence=[
                embedded("Is this address different from the address on your original return?"),
                embedded("NO"),
            ],
        )
    return no_value(
        evidence=[
            embedded("Is this address different from the address on your original return?"),
            embedded("NO"),
        ]
    )

@field_rule(
    target="md.source_documents.2025_form_502x.page_1.field_34",
    type="choice",
    mode="choice",
)
def residency_status_full_year_resident(context):
    status = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "full_year_resident": "Full-year resident",
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
        },
    )
    if status == "full_year_resident":
        return value(
            "full_year_resident",
            evidence=[
                embedded("Check:"),
                embedded("Full-year resident"),
            ],
        )
    return no_value(
        evidence=[
            embedded("Check:"),
            embedded("Full-year resident"),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_502x.page_1.field_35",
    type="choice",
    mode="choice",
)
def residency_status_part_year_resident(context):
    status = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "full_year_resident": "Full-year resident",
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
        },
    )
    if status == "part_year_resident":
        return value(
            "part_year_resident",
            evidence=[
                embedded("Check:"),
                embedded("Part-year resident or"),
            ],
        )
    return no_value(
        evidence=[
            embedded("Check:"),
            embedded("Part-year resident or"),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_502x.page_1.field_36",
    type="choice",
    mode="choice",
)
def residency_status_nonresident(context):
    status = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "full_year_resident": "Full-year resident",
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
        },
    )
    if status == "nonresident":
        return value(
            "nonresident",
            evidence=[
                embedded("Check:"),
                embedded("Nonresident (See Instruction 14.)"),
            ],
        )
    return no_value(
        evidence=[
            embedded("Check:"),
            embedded("Nonresident (See Instruction 14.)"),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_502x.page_1.field_37",
    type="date",
    mode="user_entry",
)
def maryland_residency_start_date_input(context):
    start_date = fact(
        context,
        "maryland_residency_start_date",
        type="date",
        label="Maryland residency start date",
    )
    return value(
        start_date,
        evidence=[
            embedded(
                "If part-year resident or nonresident, enter dates you resided in Maryland"
            ),
            embedded("-"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502x.page_1.field_38",
    type="date",
    mode="user_entry",
)
def maryland_residency_end_date_input(context):
    end_date = fact(
        context,
        "maryland_residency_end_date",
        type="date",
        label="Maryland residency end date",
    )
    return value(
        end_date,
        evidence=[
            embedded(
                "If part-year resident or nonresident, enter dates you resided in Maryland"
            ),
            embedded("-"),
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_502x.page_1.field_39",
    type="choice",
    mode="choice",
)
def requested_extension_original_return_yes(context):
    ext = choice(
        context,
        "requested_extension_to_file_original_return",
        label="Did you request an extension of time to file the original return?",
        options={
            "NO": "No",
            "YES": "Yes",
        },
    )
    if ext == "YES":
        return value(
            "YES",
            evidence=[
                embedded("Did you request an extension of time to file the original return?"),
                embedded("YES"),
            ],
        )
    return no_value(
        evidence=[
            embedded("Did you request an extension of time to file the original return?"),
            embedded("YES"),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_502x.page_1.field_40",
    type="choice",
    mode="choice",
)
def requested_extension_original_return_no(context):
    ext = choice(
        context,
        "requested_extension_to_file_original_return",
        label="Did you request an extension of time to file the original return?",
        options={
            "NO": "No",
            "YES": "Yes",
        },
    )
    if ext == "NO":
        return value(
            "NO",
            evidence=[
                embedded("Did you request an extension of time to file the original return?"),
                embedded("NO"),
            ],
        )
    return no_value(
        evidence=[
            embedded("Did you request an extension of time to file the original return?"),
            embedded("NO"),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_502x.page_1.field_41",
    type="date",
    mode="user_entry",
)
def original_return_filed_date_input(context):
    filed_date = fact(
        context,
        "original_return_filed_date",
        type="date",
        label="Date original return was filed",
    )
    return value(
        filed_date,
        evidence=[embedded("If yes, enter the date the return was filed")],
    )


@field_rule(
    target="md.source_documents.2025_form_502x.page_1.field_42",
    type="choice",
    mode="choice",
)
def amended_federal_return_filed_yes(context):
    amended = choice(
        context,
        "amended_federal_return_filed",
        label="Is an amended federal return being filed?",
        options={
            "NO": "No",
            "YES": "Yes",
        },
    )
    if amended == "YES":
        return value(
            "YES",
            evidence=[
                embedded("Is an amended federal return being filed? If yes, submit copy."),
                embedded("YES"),
            ],
        )
    return no_value(
        evidence=[
            embedded("Is an amended federal return being filed? If yes, submit copy."),
            embedded("YES"),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_502x.page_1.field_43",
    type="choice",
    mode="choice",
)
def amended_federal_return_filed_no(context):
    amended = choice(
        context,
        "amended_federal_return_filed",
        label="Is an amended federal return being filed?",
        options={
            "NO": "No",
            "YES": "Yes",
        },
    )
    if amended == "NO":
        return value(
            "NO",
            evidence=[
                embedded("Is an amended federal return being filed? If yes, submit copy."),
                embedded("NO"),
            ],
        )
    return no_value(
        evidence=[
            embedded("Is an amended federal return being filed? If yes, submit copy."),
            embedded("NO"),
        ]
    )

@field_rule(
    target="md.source_documents.2025_form_502x.page_1.field_44",
    type="choice",
    mode="choice",
)
def original_federal_return_changed_by_irs_yes(context):
    changed = choice(
        context,
        "original_federal_return_changed_by_irs",
        label="Has your original federal return been changed or corrected by the Internal Revenue Service?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if changed == "yes":
        return value(
            "yes",
            evidence=[
                embedded(
                    "Has your original federal return been changed or corrected by the Internal Revenue Service? If yes, submit copy"
                ),
                embedded("of the IRS notice."),
                embedded("YES"),
            ],
        )
    return no_value(
        evidence=[
            embedded(
                "Has your original federal return been changed or corrected by the Internal Revenue Service? If yes, submit copy"
            ),
            embedded("of the IRS notice."),
            embedded("YES"),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_502x.page_1.field_45",
    type="choice",
    mode="choice",
)
def original_federal_return_changed_by_irs_no(context):
    changed = choice(
        context,
        "original_federal_return_changed_by_irs",
        label="Has your original federal return been changed or corrected by the Internal Revenue Service?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if changed == "no":
        return value(
            "no",
            evidence=[
                embedded(
                    "Has your original federal return been changed or corrected by the Internal Revenue Service? If yes, submit copy"
                ),
                embedded("of the IRS notice."),
                embedded("NO"),
            ],
        )
    return no_value(
        evidence=[
            embedded(
                "Has your original federal return been changed or corrected by the Internal Revenue Service? If yes, submit copy"
            ),
            embedded("of the IRS notice."),
            embedded("NO"),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_502x.page_1.field_46",
    type="choice",
    mode="choice",
)
def original_filing_status_single(context):
    status = choice(
        context,
        "original_filing_status",
        label="Original filing status",
        options={
            "dependent_taxpayer": "Dependent taxpayer",
            "head_of_household": "Head of household",
            "married_filing_jointly": "Married filing joint return or spouse had no income",
            "married_filing_separately": "Married filing separately",
            "qualifying_surviving_spouse": "Qualifying Surviving Spouse with dependent child",
            "single": "Single",
        },
    )
    if status == "single":
        return value(
            "single",
            evidence=[
                embedded("CHANGE\u2008OF FILING\u2008STATUS"),
                embedded("Original"),
                embedded("Single"),
            ],
        )
    return no_value(
        evidence=[
            embedded("CHANGE\u2008OF FILING\u2008STATUS"),
            embedded("Original"),
            embedded("Single"),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_502x.page_1.field_47",
    type="choice",
    mode="choice",
)
def amended_filing_status_single(context):
    status = choice(
        context,
        "amended_filing_status",
        label="Amended filing status",
        options={
            "dependent_taxpayer": "Dependent taxpayer",
            "head_of_household": "Head of household",
            "married_filing_jointly": "Married filing joint return or spouse had no income",
            "married_filing_separately": "Married filing separately",
            "qualifying_surviving_spouse": "Qualifying Surviving Spouse with dependent child",
            "single": "Single",
        },
    )
    if status == "single":
        return value(
            "single",
            evidence=[
                embedded("CHANGE\u2008OF FILING\u2008STATUS"),
                embedded("Amended"),
                embedded("Single"),
            ],
        )
    return no_value(
        evidence=[
            embedded("CHANGE\u2008OF FILING\u2008STATUS"),
            embedded("Amended"),
            embedded("Single"),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_502x.page_1.field_48",
    type="choice",
    mode="choice",
)
def original_filing_status_married_filing_jointly(context):
    status = choice(
        context,
        "original_filing_status",
        label="Original filing status",
        options={
            "dependent_taxpayer": "Dependent taxpayer",
            "head_of_household": "Head of household",
            "married_filing_jointly": "Married filing joint return or spouse had no income",
            "married_filing_separately": "Married filing separately",
            "qualifying_surviving_spouse": "Qualifying Surviving Spouse with dependent child",
            "single": "Single",
        },
    )
    if status == "married_filing_jointly":
        return value(
            "married_filing_jointly",
            evidence=[
                embedded("CHANGE\u2008OF FILING\u2008STATUS"),
                embedded("Original"),
                embedded("Married filing joint return or spouse had no income"),
            ],
        )
    return no_value(
        evidence=[
            embedded("CHANGE\u2008OF FILING\u2008STATUS"),
            embedded("Original"),
            embedded("Married filing joint return or spouse had no income"),
        ]
    )

@field_rule(
    target="md.source_documents.2025_form_502x.page_1.field_49",
    type="choice",
    mode="choice",
)
def amended_filing_status_married_filing_jointly(context):
    status = choice(
        context,
        "amended_filing_status",
        label="Amended filing status",
        options={
            "dependent_taxpayer": "Dependent taxpayer",
            "head_of_household": "Head of household",
            "married_filing_jointly": "Married filing joint return or spouse had no income",
            "married_filing_separately": "Married filing separately",
            "qualifying_surviving_spouse": "Qualifying Surviving Spouse with dependent child",
            "single": "Single",
        },
    )
    if status == "married_filing_jointly":
        return value(
            "married_filing_jointly",
            evidence=[
                embedded("CHANGE\u2008OF FILING\u2008STATUS"),
                embedded("Amended"),
                embedded("Married filing joint return or spouse had no income"),
            ],
        )
    return no_value(
        evidence=[
            embedded("CHANGE\u2008OF FILING\u2008STATUS"),
            embedded("Amended"),
            embedded("Married filing joint return or spouse had no income"),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_502x.page_1.field_50",
    type="choice",
    mode="choice",
)
def amended_filing_status_married_filing_separately(context):
    status = choice(
        context,
        "amended_filing_status",
        label="Amended filing status",
        options={
            "dependent_taxpayer": "Dependent taxpayer",
            "head_of_household": "Head of household",
            "married_filing_jointly": "Married filing joint return or spouse had no income",
            "married_filing_separately": "Married filing separately",
            "qualifying_surviving_spouse": "Qualifying Surviving Spouse with dependent child",
            "single": "Single",
        },
    )
    if status == "married_filing_separately":
        return value(
            "married_filing_separately",
            evidence=[
                embedded("CHANGE\u2008OF FILING\u2008STATUS"),
                embedded("Amended"),
                embedded("Married filing separately"),
            ],
        )
    return no_value(
        evidence=[
            embedded("CHANGE\u2008OF FILING\u2008STATUS"),
            embedded("Amended"),
            embedded("Married filing separately"),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_502x.page_1.field_51",
    type="choice",
    mode="choice",
)
def original_filing_status_married_filing_separately(context):
    status = choice(
        context,
        "original_filing_status",
        label="Original filing status",
        options={
            "dependent_taxpayer": "Dependent taxpayer",
            "head_of_household": "Head of household",
            "married_filing_jointly": "Married filing joint return or spouse had no income",
            "married_filing_separately": "Married filing separately",
            "qualifying_surviving_spouse": "Qualifying Surviving Spouse with dependent child",
            "single": "Single",
        },
    )
    if status == "married_filing_separately":
        return value(
            "married_filing_separately",
            evidence=[
                embedded("CHANGE\u2008OF FILING\u2008STATUS"),
                embedded("Original"),
                embedded("Married filing separately"),
            ],
        )
    return no_value(
        evidence=[
            embedded("CHANGE\u2008OF FILING\u2008STATUS"),
            embedded("Original"),
            embedded("Married filing separately"),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_502x.page_1.field_52",
    type="text",
    mode="user_entry",
)
def mfs_spouse_ssn_input(context):
    ssn = fact(
        context,
        "mfs_spouse_ssn",
        type="text",
        label="Spouse's Social Security No.",
    )
    return value(
        ssn,
        evidence=[
            embedded("Married filing separately"),
            embedded("Spouse's Social Security No."),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502x.page_1.field_53",
    type="choice",
    mode="choice",
)
def original_filing_status_head_of_household(context):
    status = choice(
        context,
        "original_filing_status",
        label="Original filing status",
        options={
            "dependent_taxpayer": "Dependent taxpayer",
            "head_of_household": "Head of household",
            "married_filing_jointly": "Married filing joint return or spouse had no income",
            "married_filing_separately": "Married filing separately",
            "qualifying_surviving_spouse": "Qualifying Surviving Spouse with dependent child",
            "single": "Single",
        },
    )
    if status == "head_of_household":
        return value(
            "head_of_household",
            evidence=[
                embedded("CHANGE\u2008OF FILING\u2008STATUS"),
                embedded("Original"),
                embedded("Head of household"),
            ],
        )
    return no_value(
        evidence=[
            embedded("CHANGE\u2008OF FILING\u2008STATUS"),
            embedded("Original"),
            embedded("Head of household"),
        ]
    )

@field_rule(
    target="md.source_documents.2025_form_502x.page_1.field_54",
    type="choice",
    mode="choice",
)
def amended_filing_status_head_of_household(context):
    status = choice(
        context,
        "amended_filing_status",
        label="Amended filing status",
        options={
            "dependent_taxpayer": "Dependent taxpayer",
            "head_of_household": "Head of household",
            "married_filing_jointly": "Married filing joint return or spouse had no income",
            "married_filing_separately": "Married filing separately",
            "qualifying_surviving_spouse": "Qualifying Surviving Spouse with dependent child",
            "single": "Single",
        },
    )
    if status == "head_of_household":
        return value(
            "head_of_household",
            evidence=[
                embedded("CHANGE\u2008OF FILING\u2008STATUS"),
                embedded("Amended"),
                embedded("Head of household"),
            ],
        )
    return no_value(
        evidence=[
            embedded("CHANGE\u2008OF FILING\u2008STATUS"),
            embedded("Amended"),
            embedded("Head of household"),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_502x.page_1.field_55",
    type="choice",
    mode="choice",
)
def original_filing_status_qualifying_surviving_spouse(context):
    status = choice(
        context,
        "original_filing_status",
        label="Original filing status",
        options={
            "dependent_taxpayer": "Dependent taxpayer",
            "head_of_household": "Head of household",
            "married_filing_jointly": "Married filing joint return or spouse had no income",
            "married_filing_separately": "Married filing separately",
            "qualifying_surviving_spouse": "Qualifying Surviving Spouse with dependent child",
            "single": "Single",
        },
    )
    if status == "qualifying_surviving_spouse":
        return value(
            "qualifying_surviving_spouse",
            evidence=[
                embedded("CHANGE\u2008OF FILING\u2008STATUS"),
                embedded("Original"),
                embedded("Qualifying Surviving Spouse with dependent child"),
            ],
        )
    return no_value(
        evidence=[
            embedded("CHANGE\u2008OF FILING\u2008STATUS"),
            embedded("Original"),
            embedded("Qualifying Surviving Spouse with dependent child"),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_502x.page_1.field_56",
    type="choice",
    mode="choice",
)
def amended_filing_status_qualifying_surviving_spouse(context):
    status = choice(
        context,
        "amended_filing_status",
        label="Amended filing status",
        options={
            "dependent_taxpayer": "Dependent taxpayer",
            "head_of_household": "Head of household",
            "married_filing_jointly": "Married filing joint return or spouse had no income",
            "married_filing_separately": "Married filing separately",
            "qualifying_surviving_spouse": "Qualifying Surviving Spouse with dependent child",
            "single": "Single",
        },
    )
    if status == "qualifying_surviving_spouse":
        return value(
            "qualifying_surviving_spouse",
            evidence=[
                embedded("CHANGE\u2008OF FILING\u2008STATUS"),
                embedded("Amended"),
                embedded("Qualifying Surviving Spouse with dependent child"),
            ],
        )
    return no_value(
        evidence=[
            embedded("CHANGE\u2008OF FILING\u2008STATUS"),
            embedded("Amended"),
            embedded("Qualifying Surviving Spouse with dependent child"),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_502x.page_1.field_57",
    type="choice",
    mode="choice",
)
def amended_filing_status_dependent_taxpayer(context):
    status = choice(
        context,
        "amended_filing_status",
        label="Amended filing status",
        options={
            "dependent_taxpayer": "Dependent taxpayer",
            "head_of_household": "Head of household",
            "married_filing_jointly": "Married filing joint return or spouse had no income",
            "married_filing_separately": "Married filing separately",
            "qualifying_surviving_spouse": "Qualifying Surviving Spouse with dependent child",
            "single": "Single",
        },
    )
    if status == "dependent_taxpayer":
        return value(
            "dependent_taxpayer",
            evidence=[
                embedded("CHANGE\u2008OF FILING\u2008STATUS"),
                embedded("Amended"),
                embedded("Dependent taxpayer"),
            ],
        )
    return no_value(
        evidence=[
            embedded("CHANGE\u2008OF FILING\u2008STATUS"),
            embedded("Amended"),
            embedded("Dependent taxpayer"),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_502x.page_1.field_58",
    type="choice",
    mode="choice",
)
def original_filing_status_dependent_taxpayer(context):
    status = choice(
        context,
        "original_filing_status",
        label="Original filing status",
        options={
            "dependent_taxpayer": "Dependent taxpayer",
            "head_of_household": "Head of household",
            "married_filing_jointly": "Married filing joint return or spouse had no income",
            "married_filing_separately": "Married filing separately",
            "qualifying_surviving_spouse": "Qualifying Surviving Spouse with dependent child",
            "single": "Single",
        },
    )
    if status == "dependent_taxpayer":
        return value(
            "dependent_taxpayer",
            evidence=[
                embedded("CHANGE\u2008OF FILING\u2008STATUS"),
                embedded("Original"),
                embedded("Dependent taxpayer"),
            ],
        )
    return no_value(
        evidence=[
            embedded("CHANGE\u2008OF FILING\u2008STATUS"),
            embedded("Original"),
            embedded("Dependent taxpayer"),
        ]
    )

@field_rule(
    target="md.source_documents.2025_form_502x.page_2.field_1",
    type="text",
    mode="user_entry",
)
def page_2_name_input(context):
    name = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name",
    )
    return value(name, evidence=[embedded("Name")])


@field_rule(
    target="md.source_documents.2025_form_502x.page_2.field_2",
    type="text",
    mode="user_entry",
)
def page_2_ssn_input(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your Social Security Number",
    )
    return value(ssn, evidence=[embedded("SSN")])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_3', type='money', mode='calculated', provides='federal_adjusted_gross_income_original')
def federal_adjusted_gross_income_original_calc(context):
    ev = [embedded('1. Federal adjusted gross income. . . . . . . . . . . 1.'), instruction('md.source_documents.2025_form_502x.section_0016', 'LINE\u20081 – Income and adjustments from federal return.\nCopy the amounts from your federal amended return or as\ncorrected by the IRS and enter a complete explanation of the\nchanges in Part III.')]
    val = field(context, 'md.source_documents.2025_form_502x.page_3.field_75', type='money')
    if val is None:
        return no_value(evidence=[embedded('1. Federal adjusted gross income. . . . . . . . . . . 1.'), instruction('md.source_documents.2025_form_502x.section_0016', 'LINE\u20081 – Income and adjustments from federal return.\nCopy the amounts from your federal amended return or as\ncorrected by the IRS and enter a complete explanation of the\nchanges in Part III.')])
    return value(val, evidence=[embedded('1. Federal adjusted gross income. . . . . . . . . . . 1.'), instruction('md.source_documents.2025_form_502x.section_0016', 'LINE\u20081 – Income and adjustments from federal return.\nCopy the amounts from your federal amended return or as\ncorrected by the IRS and enter a complete explanation of the\nchanges in Part III.')])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_4', type='money', mode='calculated', provides='federal_adjusted_gross_income_net_change')
def federal_adjusted_gross_income_net_change_calc(context):
    ev = [embedded('1. Federal adjusted gross income. . . . . . . . . . . 1.'), instruction('md.source_documents.2025_form_502x.section_0016', 'LINE\u20081 – Income and adjustments from federal return.\nCopy the amounts from your federal amended return or as\ncorrected by the IRS and enter a complete explanation of the\nchanges in Part III.')]
    val = field(context, 'md.source_documents.2025_form_502x.page_3.field_76', type='money')
    if val is None:
        return no_value(evidence=[embedded('1. Federal adjusted gross income. . . . . . . . . . . 1.'), instruction('md.source_documents.2025_form_502x.section_0016', 'LINE\u20081 – Income and adjustments from federal return.\nCopy the amounts from your federal amended return or as\ncorrected by the IRS and enter a complete explanation of the\nchanges in Part III.')])
    return value(val, evidence=[embedded('1. Federal adjusted gross income. . . . . . . . . . . 1.'), instruction('md.source_documents.2025_form_502x.section_0016', 'LINE\u20081 – Income and adjustments from federal return.\nCopy the amounts from your federal amended return or as\ncorrected by the IRS and enter a complete explanation of the\nchanges in Part III.')])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_5', type='money', mode='calculated', provides='federal_adjusted_gross_income_corrected')
def federal_adjusted_gross_income_corrected_calc(context):
    ev = [embedded('1. Federal adjusted gross income. . . . . . . . . . . 1.'), embedded('C. Corrected amount.'), instruction('md.source_documents.2025_form_502x.section_0015', 'For Column C, add the increase in Column B to the amount in\nColumn A, or subtract the Column B decrease from Column A.\nFor any item you do not change, enter the amount from\nColumn A in Column C.')]
    val_c = field(context, 'md.source_documents.2025_form_502x.page_3.field_77', type='money')
    if val_c is not None:
        return value(val_c, evidence=[embedded('1. Federal adjusted gross income. . . . . . . . . . . 1.'), embedded('C. Corrected amount.'), instruction('md.source_documents.2025_form_502x.section_0015', 'For Column C, add the increase in Column B to the amount in\nColumn A, or subtract the Column B decrease from Column A.\nFor any item you do not change, enter the amount from\nColumn A in Column C.')])
    col_a = field(context, 'md.source_documents.2025_form_502x.page_2.field_3', type='money')
    if col_a is None:
        return no_value(evidence=[embedded('1. Federal adjusted gross income. . . . . . . . . . . 1.'), embedded('C. Corrected amount.'), instruction('md.source_documents.2025_form_502x.section_0015', 'For Column C, add the increase in Column B to the amount in\nColumn A, or subtract the Column B decrease from Column A.\nFor any item you do not change, enter the amount from\nColumn A in Column C.')])
    col_b = field(context, 'md.source_documents.2025_form_502x.page_2.field_4', type='money', blank='zero')
    return value(col_a + col_b, evidence=[embedded('1. Federal adjusted gross income. . . . . . . . . . . 1.'), embedded('C. Corrected amount.'), instruction('md.source_documents.2025_form_502x.section_0015', 'For Column C, add the increase in Column B to the amount in\nColumn A, or subtract the Column B decrease from Column A.\nFor any item you do not change, enter the amount from\nColumn A in Column C.')])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_6', type='money', mode='user_entry')
def earned_income_original_entry(context):
    ev = [embedded('1a. Earned income. . . . . . . . . . . . . . . . 1a.'), instruction('md.source_documents.2025_form_502x.section_0016', 'LINE 1a. – Earned income. Enter the amount from Line 1b\nof form 502 used to calculate your federal earned income\ncredit (EIC), Maryland Earned Income Credit, or poverty level\ncredit (PLC).')]
    val = fact(context, 'earned_income_original', type='money', label='Earned income - As originally reported or as previously adjusted')
    if val is None:
        return no_value(evidence=[embedded('1a. Earned income. . . . . . . . . . . . . . . . 1a.'), instruction('md.source_documents.2025_form_502x.section_0016', 'LINE 1a. – Earned income. Enter the amount from Line 1b\nof form 502 used to calculate your federal earned income\ncredit (EIC), Maryland Earned Income Credit, or poverty level\ncredit (PLC).')])
    return value(val, evidence=[embedded('1a. Earned income. . . . . . . . . . . . . . . . 1a.'), instruction('md.source_documents.2025_form_502x.section_0016', 'LINE 1a. – Earned income. Enter the amount from Line 1b\nof form 502 used to calculate your federal earned income\ncredit (EIC), Maryland Earned Income Credit, or poverty level\ncredit (PLC).')])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_7', type='money', mode='user_entry')
def earned_income_net_change_entry(context):
    ev = [embedded('1a. Earned income. . . . . . . . . . . . . . . . 1a.'), embedded('B. Net change–increase or\n(decrease) – explain on page 4.')]
    val = fact(context, 'earned_income_net_change', type='money', label='Earned income - Net change–increase or (decrease)')
    if val is None:
        return no_value(evidence=[embedded('1a. Earned income. . . . . . . . . . . . . . . . 1a.'), embedded('B. Net change–increase or\n(decrease) – explain on page 4.')])
    return value(val, evidence=[embedded('1a. Earned income. . . . . . . . . . . . . . . . 1a.'), embedded('B. Net change–increase or\n(decrease) – explain on page 4.')])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_8', type='money', mode='calculated', provides='earned_income_corrected')
def earned_income_corrected_calc(context):
    ev = [embedded('1a. Earned income. . . . . . . . . . . . . . . . 1a.'), embedded('C. Corrected amount.'), instruction('md.source_documents.2025_form_502x.section_0015', 'For Column C, add the increase in Column B to the amount in\nColumn A, or subtract the Column B decrease from Column A.\nFor any item you do not change, enter the amount from\nColumn A in Column C.')]
    orig = field(context, 'md.source_documents.2025_form_502x.page_2.field_6', type='money')
    change = field(context, 'md.source_documents.2025_form_502x.page_2.field_7', type='money')
    if orig is None and change is None:
        return no_value(evidence=[embedded('1a. Earned income. . . . . . . . . . . . . . . . 1a.'), embedded('C. Corrected amount.'), instruction('md.source_documents.2025_form_502x.section_0015', 'For Column C, add the increase in Column B to the amount in\nColumn A, or subtract the Column B decrease from Column A.\nFor any item you do not change, enter the amount from\nColumn A in Column C.')])
    orig_amt = field(context, 'md.source_documents.2025_form_502x.page_2.field_6', type='money', blank='zero')
    change_amt = field(context, 'md.source_documents.2025_form_502x.page_2.field_7', type='money', blank='zero')
    return value(orig_amt + change_amt, evidence=[embedded('1a. Earned income. . . . . . . . . . . . . . . . 1a.'), embedded('C. Corrected amount.'), instruction('md.source_documents.2025_form_502x.section_0015', 'For Column C, add the increase in Column B to the amount in\nColumn A, or subtract the Column B decrease from Column A.\nFor any item you do not change, enter the amount from\nColumn A in Column C.')])

@field_rule(
    target="md.source_documents.2025_form_502x.page_2.field_9",
    type="money",
    mode="user_entry",
)
def additions_to_income_original(context):
    orig = fact(
        context,
        "additions_to_income_original",
        type="money",
        label="Additions to income (from Lines 2, 3, 4, and 5 of 502) - As originally reported or as previously adjusted",
    )
    return value(
        orig,
        evidence=[
            embedded("2. Additions to income (from Lines 2, 3, 4, and 5 of 502) . . 2."),
            embedded("A. As originally reported or as pre­"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502x.page_2.field_10",
    type="money",
    mode="user_entry",
)
def additions_to_income_net_change(context):
    change = fact(
        context,
        "additions_to_income_net_change",
        type="money",
        label="Additions to income (from Lines 2, 3, 4, and 5 of 502) - Net change–increase or (decrease)",
    )
    return value(
        change,
        evidence=[
            embedded("2. Additions to income (from Lines 2, 3, 4, and 5 of 502) . . 2."),
            embedded("B. Net change–increase or\n(decrease) – explain on page 4."),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502x.page_2.field_11",
    type="text",
    mode="user_entry",
)
def additions_original_code_4(context):
    code = fact(
        context,
        "additions_original_code.4",
        type="text",
        label="Enter original code letter(s) from Line 5 of 502 (fourth)",
    )
    return value(
        code,
        evidence=[
            embedded("Enter original code letter(s) ►"),
            embedded("from Line 5 of 502. If corrected, enter new code"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502x.page_2.field_12",
    type="text",
    mode="user_entry",
)
def additions_original_code_3(context):
    code = fact(
        context,
        "additions_original_code.3",
        type="text",
        label="Enter original code letter(s) from Line 5 of 502 (third)",
    )
    return value(
        code,
        evidence=[
            embedded("Enter original code letter(s) ►"),
            embedded("from Line 5 of 502. If corrected, enter new code"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502x.page_2.field_13",
    type="text",
    mode="user_entry",
)
def additions_original_code_2(context):
    code = fact(
        context,
        "additions_original_code.2",
        type="text",
        label="Enter original code letter(s) from Line 5 of 502 (second)",
    )
    return value(
        code,
        evidence=[
            embedded("Enter original code letter(s) ►"),
            embedded("from Line 5 of 502. If corrected, enter new code"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502x.page_2.field_14",
    type="text",
    mode="user_entry",
)
def additions_original_code_1(context):
    code = fact(
        context,
        "additions_original_code.1",
        type="text",
        label="Enter original code letter(s) from Line 5 of 502 (first)",
    )
    return value(
        code,
        evidence=[
            embedded("Enter original code letter(s) ►"),
            embedded("from Line 5 of 502. If corrected, enter new code"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502x.page_2.field_15",
    type="money",
    mode="calculated",
    provides="additions_to_income_corrected",
)
def additions_to_income_corrected(context):
    col_a = field(
        context,
        "md.source_documents.2025_form_502x.page_2.field_9",
        type="money",
    )
    col_b = field(
        context,
        "md.source_documents.2025_form_502x.page_2.field_10",
        type="money",
        blank="zero",
    )
    instr = instruction(
        "md.source_documents.2025_form_502x.section_0015",
        "For Column C, add the increase in Column B to the amount in\nColumn A, or subtract the Column B decrease from Column A.\nFor any item you do not change, enter the amount from\nColumn A in Column C.",
    )
    if col_a is None:
        return no_value(evidence=[instr])
    return value(col_a + col_b, evidence=[instr])


@field_rule(
    target="md.source_documents.2025_form_502x.page_2.field_16",
    type="text",
    mode="user_entry",
)
def additions_corrected_code_4(context):
    code = fact(
        context,
        "additions_corrected_code.4",
        type="text",
        label="If corrected, enter new code if applicable (fourth)",
    )
    return value(
        code,
        evidence=[
            embedded("from Line 5 of 502. If corrected, enter new code"),
            embedded("if applicable. ►"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502x.page_2.field_17",
    type="text",
    mode="user_entry",
)
def additions_corrected_code_1(context):
    code = fact(
        context,
        "additions_corrected_code.1",
        type="text",
        label="If corrected, enter new code if applicable (first)",
    )
    return value(
        code,
        evidence=[
            embedded("from Line 5 of 502. If corrected, enter new code"),
            embedded("if applicable. ►"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502x.page_2.field_18",
    type="text",
    mode="user_entry",
)
def additions_corrected_code_2(context):
    code = fact(
        context,
        "additions_corrected_code.2",
        type="text",
        label="If corrected, enter new code if applicable (second)",
    )
    return value(
        code,
        evidence=[
            embedded("from Line 5 of 502. If corrected, enter new code"),
            embedded("if applicable. ►"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502x.page_2.field_19",
    type="text",
    mode="user_entry",
)
def additions_corrected_code_3(context):
    code = fact(
        context,
        "additions_corrected_code.3",
        type="text",
        label="If corrected, enter new code if applicable (third)",
    )
    return value(
        code,
        evidence=[
            embedded("from Line 5 of 502. If corrected, enter new code"),
            embedded("if applicable. ►"),
        ],
    )

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_20', type='money', mode='calculated', provides='total_income_original')
def total_income_original(context):
    ev = [embedded('3. Total (Add Lines 1 and 2). . . . . . . . . . . . . 3.'), embedded('A.\u2002As originally reported or as pre\xad'), embedded('viously adjusted (See instructions.)')]
    line_1 = field(context, 'md.source_documents.2025_form_502x.page_2.field_3', type='money')
    line_2 = field(context, 'md.source_documents.2025_form_502x.page_2.field_9', type='money', blank='zero')
    if line_1 is None:
        return no_value(evidence=[embedded('3. Total (Add Lines 1 and 2). . . . . . . . . . . . . 3.'), embedded('A.\u2002As originally reported or as pre\xad'), embedded('viously adjusted (See instructions.)')])
    return value(line_1 + line_2, evidence=[embedded('3. Total (Add Lines 1 and 2). . . . . . . . . . . . . 3.'), embedded('A.\u2002As originally reported or as pre\xad'), embedded('viously adjusted (See instructions.)')])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_21', type='money', mode='calculated', provides='total_income_net_change')
def total_income_net_change(context):
    ev = [embedded('3. Total (Add Lines 1 and 2). . . . . . . . . . . . . 3.'), embedded('B. Net change–increase or'), embedded('(decrease) – explain on page 4.')]
    line_1_change = field(context, 'md.source_documents.2025_form_502x.page_2.field_4', type='money')
    line_2_change = field(context, 'md.source_documents.2025_form_502x.page_2.field_10', type='money')
    if line_1_change is None and line_2_change is None:
        return no_value(evidence=[embedded('3. Total (Add Lines 1 and 2). . . . . . . . . . . . . 3.'), embedded('B. Net change–increase or'), embedded('(decrease) – explain on page 4.')])
    val_1 = field(context, 'md.source_documents.2025_form_502x.page_2.field_4', type='money', blank='zero')
    val_2 = field(context, 'md.source_documents.2025_form_502x.page_2.field_10', type='money', blank='zero')
    return value(val_1 + val_2, evidence=[embedded('3. Total (Add Lines 1 and 2). . . . . . . . . . . . . 3.'), embedded('B. Net change–increase or'), embedded('(decrease) – explain on page 4.')])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_22', type='money', mode='calculated', provides='total_income_corrected')
def total_income_corrected(context):
    ev = [embedded('3. Total (Add Lines 1 and 2). . . . . . . . . . . . . 3.'), embedded('C. Corrected amount.')]
    line_1 = field(context, 'md.source_documents.2025_form_502x.page_2.field_5', type='money')
    line_2 = field(context, 'md.source_documents.2025_form_502x.page_2.field_15', type='money', blank='zero')
    if line_1 is None:
        return no_value(evidence=[embedded('3. Total (Add Lines 1 and 2). . . . . . . . . . . . . 3.'), embedded('C. Corrected amount.')])
    return value(line_1 + line_2, evidence=[embedded('3. Total (Add Lines 1 and 2). . . . . . . . . . . . . 3.'), embedded('C. Corrected amount.')])

@field_rule(
    target="md.source_documents.2025_form_502x.page_2.field_23",
    type="money",
    mode="calculated",
    provides="subtractions_from_income_corrected",
)
def subtractions_from_income_corrected(context):
    col_a = field(
        context,
        "md.source_documents.2025_form_502x.page_2.field_24",
        type="money",
    )
    col_b = field(
        context,
        "md.source_documents.2025_form_502x.page_2.field_25",
        type="money",
        blank="zero",
    )
    instr = instruction(
        "md.source_documents.2025_form_502x.section_0015",
        "For Column C, add the increase in Column B to the amount in\nColumn A, or subtract the Column B decrease from Column A.\nFor any item you do not change, enter the amount from\nColumn A in Column C.",
    )
    if col_a is None:
        return no_value(evidence=[instr])
    return value(col_a + col_b, evidence=[instr])


@field_rule(
    target="md.source_documents.2025_form_502x.page_2.field_24",
    type="money",
    mode="user_entry",
)
def subtractions_from_income_original(context):
    orig = fact(
        context,
        "subtractions_from_income_original",
        type="money",
        label="Subtractions from income (from Lines 8 through 14 of 502) - As originally reported or as previously adjusted",
    )
    return value(
        orig,
        evidence=[
            embedded("4. Subtractions from income (from Lines 8 through 14 of 502).4."),
            embedded("A. As originally reported or as pre­"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502x.page_2.field_25",
    type="money",
    mode="user_entry",
)
def subtractions_from_income_net_change(context):
    change = fact(
        context,
        "subtractions_from_income_net_change",
        type="money",
        label="Subtractions from income (from Lines 8 through 14 of 502) - Net change–increase or (decrease)",
    )
    return value(
        change,
        evidence=[
            embedded("4. Subtractions from income (from Lines 8 through 14 of 502).4."),
            embedded("B. Net change–increase or\n(decrease) – explain on page 4."),
        ],
    )

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_26', type='money', mode='calculated', provides='maryland_adjusted_gross_income_net_change')
def maryland_adjusted_gross_income_net_change(context):
    ev = [embedded('5. Total Maryland adjusted gross income . . . . . . . . . 5.'), embedded('B. Net change–increase or'), embedded('(decrease) – explain on page 4.'), embedded('4. Subtractions from income (from Lines 8 through 14 of 502).4.')]
    line_3_change = field(context, 'md.source_documents.2025_form_502x.page_2.field_21', type='money')
    line_4_change = field(context, 'md.source_documents.2025_form_502x.page_2.field_25', type='money')
    if line_3_change is None and line_4_change is None:
        return no_value(evidence=[embedded('5. Total Maryland adjusted gross income . . . . . . . . . 5.'), embedded('B. Net change–increase or'), embedded('(decrease) – explain on page 4.'), embedded('4. Subtractions from income (from Lines 8 through 14 of 502).4.')])
    val_3 = field(context, 'md.source_documents.2025_form_502x.page_2.field_21', type='money', blank='zero')
    val_4 = field(context, 'md.source_documents.2025_form_502x.page_2.field_25', type='money', blank='zero')
    return value(val_3 - val_4, evidence=[embedded('5. Total Maryland adjusted gross income . . . . . . . . . 5.'), embedded('B. Net change–increase or'), embedded('(decrease) – explain on page 4.'), embedded('4. Subtractions from income (from Lines 8 through 14 of 502).4.')])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_27', type='money', mode='calculated', provides='maryland_adjusted_gross_income_original')
def maryland_adjusted_gross_income_original(context):
    ev = [embedded('5. Total Maryland adjusted gross income . . . . . . . . . 5.'), embedded('A.\u2002As originally reported or as pre\xad'), embedded('viously adjusted (See instructions.)'), embedded('4. Subtractions from income (from Lines 8 through 14 of 502).4.')]
    line_3 = field(context, 'md.source_documents.2025_form_502x.page_2.field_20', type='money')
    line_4 = field(context, 'md.source_documents.2025_form_502x.page_2.field_24', type='money', blank='zero')
    if line_3 is None:
        return no_value(evidence=[embedded('5. Total Maryland adjusted gross income . . . . . . . . . 5.'), embedded('A.\u2002As originally reported or as pre\xad'), embedded('viously adjusted (See instructions.)'), embedded('4. Subtractions from income (from Lines 8 through 14 of 502).4.')])
    return value(line_3 - line_4, evidence=[embedded('5. Total Maryland adjusted gross income . . . . . . . . . 5.'), embedded('A.\u2002As originally reported or as pre\xad'), embedded('viously adjusted (See instructions.)'), embedded('4. Subtractions from income (from Lines 8 through 14 of 502).4.')])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_28', type='money', mode='calculated', provides='maryland_adjusted_gross_income_corrected')
def maryland_adjusted_gross_income_corrected(context):
    ev = [embedded('5. Total Maryland adjusted gross income . . . . . . . . . 5.'), embedded('C. Corrected amount.'), embedded('4. Subtractions from income (from Lines 8 through 14 of 502).4.')]
    line_3 = field(context, 'md.source_documents.2025_form_502x.page_2.field_22', type='money')
    line_4 = field(context, 'md.source_documents.2025_form_502x.page_2.field_23', type='money', blank='zero')
    if line_3 is None:
        return no_value(evidence=[embedded('5. Total Maryland adjusted gross income . . . . . . . . . 5.'), embedded('C. Corrected amount.'), embedded('4. Subtractions from income (from Lines 8 through 14 of 502).4.')])
    return value(line_3 - line_4, evidence=[embedded('5. Total Maryland adjusted gross income . . . . . . . . . 5.'), embedded('C. Corrected amount.'), embedded('4. Subtractions from income (from Lines 8 through 14 of 502).4.')])

@field_rule(
    target="md.source_documents.2025_form_502x.page_2.field_29",
    type="choice",
    mode="choice",
)
def deduction_method_standard(context):
    method = choice(
        context,
        "deduction_method",
        label="Deduction method",
        options={
            "itemized": "Itemized deduction method",
            "standard": "Standard deduction method",
        },
    )
    if method == "standard":
        return value(
            "standard",
            evidence=[
                embedded("6. CHECK\u2008ONLY\u2008ONE\u2008METHOD (See Instruction 5.)"),
                embedded("STANDARD\u2008DEDUCTION\u2008METHOD"),
            ],
        )
    return no_value(
        evidence=[
            embedded("6. CHECK\u2008ONLY\u2008ONE\u2008METHOD (See Instruction 5.)"),
            embedded("STANDARD\u2008DEDUCTION\u2008METHOD"),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_502x.page_2.field_30",
    type="choice",
    mode="choice",
)
def deduction_method_itemized(context):
    method = choice(
        context,
        "deduction_method",
        label="Deduction method",
        options={
            "itemized": "Itemized deduction method",
            "standard": "Standard deduction method",
        },
    )
    if method == "itemized":
        return value(
            "itemized",
            evidence=[
                embedded("6. CHECK\u2008ONLY\u2008ONE\u2008METHOD (See Instruction 5.)"),
                embedded("ITEMIZED DEDUCTION METHOD"),
            ],
        )
    return no_value(
        evidence=[
            embedded("6. CHECK\u2008ONLY\u2008ONE\u2008METHOD (See Instruction 5.)"),
            embedded("ITEMIZED DEDUCTION METHOD"),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_502x.page_2.field_31",
    type="money",
    mode="calculated",
    provides="deductions_original",
)
def deductions_original_calc(context):
    ev_page = embedded("Enter total MD itemized deductions from Part II, on page 4. . 6.")
    ev_col = embedded("A.\u2002As originally reported or as pre\xad")
    ev_item = instruction(
        "md.source_documents.2025_form_502x.section_0016",
        "Itemized deduction method. Check the box and enter your\ntotal Maryland itemized deductions.",
    )
    ev_std_3350 = instruction(
        "md.source_documents.2025_form_502x.section_0016",
        "your standard deduction amount is $3,350.",
    )
    ev_std_6700 = instruction(
        "md.source_documents.2025_form_502x.section_0016",
        "your standard deduction\namount is $6,700.",
    )

    part_ii_col_a = field(
        context,
        "md.source_documents.2025_form_502x.page_4.field_34",
        type="money",
    )
    if part_ii_col_a is not None:
        return value(part_ii_col_a, evidence=[ev_page, ev_col, ev_item])

    orig_status = choice(
        context,
        "original_filing_status",
        label="Original filing status",
        options={
            "dependent_taxpayer": "Dependent taxpayer",
            "head_of_household": "Head of household",
            "married_filing_jointly": "Married filing joint return or spouse had no income",
            "married_filing_separately": "Married filing separately",
            "qualifying_surviving_spouse": "Qualifying Surviving Spouse with dependent child",
            "single": "Single",
        },
    )
    if orig_status is None:
        orig_status = choice(
            context,
            "amended_filing_status",
            label="Amended filing status",
            options={
                "dependent_taxpayer": "Dependent taxpayer",
                "head_of_household": "Head of household",
                "married_filing_jointly": "Married filing joint return or spouse had no income",
                "married_filing_separately": "Married filing separately",
                "qualifying_surviving_spouse": "Qualifying Surviving Spouse with dependent child",
                "single": "Single",
            },
        )
    if orig_status is None:
        orig_status = choice(
            context,
            "filing_status",
            label="Filing status",
            options={
                "dependent_taxpayer": "Dependent taxpayer",
                "head_of_household": "Head of household",
                "married_filing_jointly": "Married filing jointly",
                "married_filing_separately": "Married filing separately",
                "qualifying_surviving_spouse": "Qualifying surviving spouse",
                "single": "Single",
            },
        )
    if orig_status is None:
        return no_value(evidence=[ev_page, ev_col])

    if orig_status in ("single", "dependent_taxpayer", "married_filing_separately"):
        base_amt = dollars(3350)
        ev_stat = ev_std_3350
    elif orig_status in ("married_filing_jointly", "head_of_household", "qualifying_surviving_spouse"):
        base_amt = dollars(6700)
        ev_stat = ev_std_6700
    else:
        return no_value(evidence=[ev_page, ev_col])

    res_status = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "full_year_resident": "Full-year resident",
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
        },
    )
    if res_status == "part_year_resident":
        ev_prorate = instruction(
            "md.source_documents.2025_form_502x.section_0024",
            "Enter the prorated amount on Line 6 (column c) of Part I, and\ncheck the STANDARD DEDUCTION METHOD box.",
        )
        orig_line_5 = field(
            context,
            "md.source_documents.2025_form_502x.page_2.field_27",
            type="money",
        )
        orig_line_1 = field(
            context,
            "md.source_documents.2025_form_502x.page_2.field_3",
            type="money",
        )
        if orig_line_5 is not None and orig_line_1 is not None:
            if orig_line_5 <= 0:
                factor = 0.0
            elif orig_line_1 <= 0:
                factor = 1.0
            else:
                factor = min(1.0, orig_line_5 / orig_line_1)
            return value(
                round_dollars(base_amt * factor),
                evidence=[ev_page, ev_col, ev_stat, ev_prorate],
            )

    return value(base_amt, evidence=[ev_page, ev_col, ev_stat])


@field_rule(
    target="md.source_documents.2025_form_502x.page_2.field_32",
    type="money",
    mode="calculated",
    provides="deductions_net_change",
)
def deductions_net_change_calc(context):
    ev_page = embedded("Enter total MD itemized deductions from Part II, on page 4. . 6.")
    ev_col = embedded("B. Net change–increase or\n(decrease) – explain on page 4.")
    ev_instr = instruction(
        "md.source_documents.2025_form_502x.section_0015",
        "In Column B, enter the net increase or net decrease for each\nline you are changing.",
    )

    part_ii_col_b = field(
        context,
        "md.source_documents.2025_form_502x.page_4.field_35",
        type="money",
    )
    if part_ii_col_b is not None:
        return value(part_ii_col_b, evidence=[ev_page, ev_col, ev_instr])

    col_a = field(
        context,
        "md.source_documents.2025_form_502x.page_2.field_31",
        type="money",
    )
    col_c = field(
        context,
        "md.source_documents.2025_form_502x.page_2.field_33",
        type="money",
    )
    if col_a is None or col_c is None:
        return no_value(evidence=[ev_page, ev_col, ev_instr])

    diff = col_c - col_a
    if diff == 0:
        return no_value(evidence=[ev_page, ev_col, ev_instr])
    return value(diff, evidence=[ev_page, ev_col, ev_instr])


@field_rule(
    target="md.source_documents.2025_form_502x.page_2.field_33",
    type="money",
    mode="calculated",
    provides="deductions_corrected",
)
def deductions_corrected_calc(context):
    ev_page = embedded("Enter total MD itemized deductions from Part II, on page 4. . 6.")
    ev_col = embedded("C. Corrected amount.")
    ev_item = instruction(
        "md.source_documents.2025_form_502x.section_0016",
        "Itemized deduction method. Check the box and enter your\ntotal Maryland itemized deductions.",
    )
    ev_std_3350 = instruction(
        "md.source_documents.2025_form_502x.section_0016",
        "your standard deduction amount is $3,350.",
    )
    ev_std_6700 = instruction(
        "md.source_documents.2025_form_502x.section_0016",
        "your standard deduction\namount is $6,700.",
    )

    method = choice(
        context,
        "deduction_method",
        label="Deduction method",
        options={
            "itemized": "Itemized deduction method",
            "standard": "Standard deduction method",
        },
    )
    if method == "itemized":
        part_ii_col_c = field(
            context,
            "md.source_documents.2025_form_502x.page_4.field_36",
            type="money",
        )
        if part_ii_col_c is not None:
            return value(part_ii_col_c, evidence=[ev_page, ev_col, ev_item])
        return no_value(evidence=[ev_page, ev_col, ev_item])

    if method == "standard":
        status = choice(
            context,
            "amended_filing_status",
            label="Amended filing status",
            options={
                "dependent_taxpayer": "Dependent taxpayer",
                "head_of_household": "Head of household",
                "married_filing_jointly": "Married filing joint return or spouse had no income",
                "married_filing_separately": "Married filing separately",
                "qualifying_surviving_spouse": "Qualifying Surviving Spouse with dependent child",
                "single": "Single",
            },
        )
        if status is None:
            status = choice(
                context,
                "original_filing_status",
                label="Original filing status",
                options={
                    "dependent_taxpayer": "Dependent taxpayer",
                    "head_of_household": "Head of household",
                    "married_filing_jointly": "Married filing joint return or spouse had no income",
                    "married_filing_separately": "Married filing separately",
                    "qualifying_surviving_spouse": "Qualifying Surviving Spouse with dependent child",
                    "single": "Single",
                },
            )
        if status is None:
            status = choice(
                context,
                "filing_status",
                label="Filing status",
                options={
                    "dependent_taxpayer": "Dependent taxpayer",
                    "head_of_household": "Head of household",
                    "married_filing_jointly": "Married filing jointly",
                    "married_filing_separately": "Married filing separately",
                    "qualifying_surviving_spouse": "Qualifying surviving spouse",
                    "single": "Single",
                },
            )
        if status is None:
            return no_value(evidence=[ev_page, ev_col])

        if status in ("single", "dependent_taxpayer", "married_filing_separately"):
            base_amt = dollars(3350)
            ev_stat = ev_std_3350
        elif status in ("married_filing_jointly", "head_of_household", "qualifying_surviving_spouse"):
            base_amt = dollars(6700)
            ev_stat = ev_std_6700
        else:
            return no_value(evidence=[ev_page, ev_col])

        res_status = choice(
            context,
            "residency_status",
            label="Residency status",
            options={
                "full_year_resident": "Full-year resident",
                "nonresident": "Nonresident",
                "part_year_resident": "Part-year resident",
            },
        )
        if res_status == "part_year_resident":
            ev_prorate = instruction(
                "md.source_documents.2025_form_502x.section_0024",
                "Enter the prorated amount on Line 6 (column c) of Part I, and\ncheck the STANDARD DEDUCTION METHOD box.",
            )
            line_5 = field(
                context,
                "md.source_documents.2025_form_502x.page_2.field_28",
                type="money",
            )
            line_1 = field(
                context,
                "md.source_documents.2025_form_502x.page_2.field_5",
                type="money",
            )
            if line_5 is not None and line_1 is not None:
                if line_5 <= 0:
                    factor = 0.0
                elif line_1 <= 0:
                    factor = 1.0
                else:
                    factor = min(1.0, line_5 / line_1)
                return value(
                    round_dollars(base_amt * factor),
                    evidence=[ev_page, ev_col, ev_stat, ev_prorate],
                )

        return value(base_amt, evidence=[ev_page, ev_col, ev_stat])

    return no_value(evidence=[ev_page, ev_col])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_34', type='money', mode='calculated', provides='net_income_original')
def net_income_original(context):
    ev = [embedded('7. Net income (Subtract Line 6 from Line 5.) . . . . . . . 7.'), embedded('A.\u2002As originally reported or as pre\xad'), embedded('viously adjusted (See instructions.)')]
    line_5 = field(context, 'md.source_documents.2025_form_502x.page_2.field_27', type='money')
    line_6 = field(context, 'md.source_documents.2025_form_502x.page_2.field_31', type='money', blank='zero')
    if line_5 is None:
        return no_value(evidence=[embedded('7. Net income (Subtract Line 6 from Line 5.) . . . . . . . 7.'), embedded('A.\u2002As originally reported or as pre\xad'), embedded('viously adjusted (See instructions.)')])
    return value(line_5 - line_6, evidence=[embedded('7. Net income (Subtract Line 6 from Line 5.) . . . . . . . 7.'), embedded('A.\u2002As originally reported or as pre\xad'), embedded('viously adjusted (See instructions.)')])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_35', type='money', mode='calculated', provides='net_income_net_change')
def net_income_net_change(context):
    ev = [embedded('7. Net income (Subtract Line 6 from Line 5.) . . . . . . . 7.'), embedded('B. Net change–increase or'), embedded('(decrease) – explain on page 4.')]
    line_5_change = field(context, 'md.source_documents.2025_form_502x.page_2.field_26', type='money')
    line_6_change = field(context, 'md.source_documents.2025_form_502x.page_2.field_32', type='money')
    if line_5_change is None and line_6_change is None:
        return no_value(evidence=[embedded('7. Net income (Subtract Line 6 from Line 5.) . . . . . . . 7.'), embedded('B. Net change–increase or'), embedded('(decrease) – explain on page 4.')])
    val_5 = field(context, 'md.source_documents.2025_form_502x.page_2.field_26', type='money', blank='zero')
    val_6 = field(context, 'md.source_documents.2025_form_502x.page_2.field_32', type='money', blank='zero')
    return value(val_5 - val_6, evidence=[embedded('7. Net income (Subtract Line 6 from Line 5.) . . . . . . . 7.'), embedded('B. Net change–increase or'), embedded('(decrease) – explain on page 4.')])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_36', type='money', mode='calculated', provides='net_income_corrected')
def net_income_corrected(context):
    ev = [embedded('7. Net income (Subtract Line 6 from Line 5.) . . . . . . . 7.'), embedded('C. Corrected amount.')]
    line_5 = field(context, 'md.source_documents.2025_form_502x.page_2.field_28', type='money')
    line_6 = field(context, 'md.source_documents.2025_form_502x.page_2.field_33', type='money', blank='zero')
    if line_5 is None:
        return no_value(evidence=[embedded('7. Net income (Subtract Line 6 from Line 5.) . . . . . . . 7.'), embedded('C. Corrected amount.')])
    return value(line_5 - line_6, evidence=[embedded('7. Net income (Subtract Line 6 from Line 5.) . . . . . . . 7.'), embedded('C. Corrected amount.')])

@field_rule(
    target="md.source_documents.2025_form_502x.page_2.field_37",
    type="money",
    mode="user_entry",
)
def exemption_amount_original(context):
    orig = fact(
        context,
        "exemption_amount_original",
        type="money",
        label="Exemption amount (See Instruction 5.) - As originally reported or as previously adjusted",
    )
    return value(
        orig,
        evidence=[
            embedded("8. Exemption amount (See Instruction 5.) . . . . . . . . 8."),
            embedded("A. As originally reported or as pre­"),
            embedded("viously adjusted (See instructions.)"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502x.page_2.field_38",
    type="money",
    mode="user_entry",
)
def exemption_amount_net_change(context):
    change = fact(
        context,
        "exemption_amount_net_change",
        type="money",
        label="Exemption amount (See Instruction 5.) - Net change–increase or (decrease)",
    )
    return value(
        change,
        evidence=[
            embedded("8. Exemption amount (See Instruction 5.) . . . . . . . . 8."),
            embedded("B. Net change–increase or"),
            embedded("(decrease) – explain on page 4."),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502x.page_2.field_39",
    type="money",
    mode="calculated",
    provides="exemption_amount_corrected",
)
def exemption_amount_corrected(context):
    col_a = field(
        context,
        "md.source_documents.2025_form_502x.page_2.field_37",
        type="money",
    )
    col_b = field(
        context,
        "md.source_documents.2025_form_502x.page_2.field_38",
        type="money",
        blank="zero",
    )
    instr = instruction(
        "md.source_documents.2025_form_502x.section_0015",
        "For Column C, add the increase in Column B to the amount in\nColumn A, or subtract the Column B decrease from Column A.\nFor any item you do not change, enter the amount from\nColumn A in Column C.",
    )
    if col_a is None:
        return no_value(evidence=[instr])
    return value(col_a + col_b, evidence=[instr])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_40', type='money', mode='calculated', provides='taxable_net_income_original')
def taxable_net_income_original(context):
    ev = [embedded('9. Taxable net income (Subtract Line 8 from Line 7.)'), embedded('A.\u2002As originally reported or as pre\xad'), embedded('viously adjusted (See instructions.)')]
    line_7 = field(context, 'md.source_documents.2025_form_502x.page_2.field_34', type='money')
    line_8 = field(context, 'md.source_documents.2025_form_502x.page_2.field_37', type='money', blank='zero')
    if line_7 is None:
        return no_value(evidence=[embedded('9. Taxable net income (Subtract Line 8 from Line 7.)'), embedded('A.\u2002As originally reported or as pre\xad'), embedded('viously adjusted (See instructions.)')])
    return value(line_7 - line_8, evidence=[embedded('9. Taxable net income (Subtract Line 8 from Line 7.)'), embedded('A.\u2002As originally reported or as pre\xad'), embedded('viously adjusted (See instructions.)')])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_41', type='money', mode='calculated', provides='taxable_net_income_net_change')
def taxable_net_income_net_change(context):
    ev = [embedded('9. Taxable net income (Subtract Line 8 from Line 7.)'), embedded('B. Net change–increase or'), embedded('(decrease) – explain on page 4.')]
    line_7_change = field(context, 'md.source_documents.2025_form_502x.page_2.field_35', type='money')
    line_8_change = field(context, 'md.source_documents.2025_form_502x.page_2.field_38', type='money')
    if line_7_change is None and line_8_change is None:
        return no_value(evidence=[embedded('9. Taxable net income (Subtract Line 8 from Line 7.)'), embedded('B. Net change–increase or'), embedded('(decrease) – explain on page 4.')])
    val_7 = field(context, 'md.source_documents.2025_form_502x.page_2.field_35', type='money', blank='zero')
    val_8 = field(context, 'md.source_documents.2025_form_502x.page_2.field_38', type='money', blank='zero')
    return value(val_7 - val_8, evidence=[embedded('9. Taxable net income (Subtract Line 8 from Line 7.)'), embedded('B. Net change–increase or'), embedded('(decrease) – explain on page 4.')])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_42', type='money', mode='calculated', provides='taxable_net_income_corrected')
def taxable_net_income_corrected(context):
    ev = [embedded('9. Taxable net income (Subtract Line 8 from Line 7.)'), embedded('C. Corrected amount.')]
    line_7 = field(context, 'md.source_documents.2025_form_502x.page_2.field_36', type='money')
    line_8 = field(context, 'md.source_documents.2025_form_502x.page_2.field_39', type='money', blank='zero')
    if line_7 is None:
        return no_value(evidence=[embedded('9. Taxable net income (Subtract Line 8 from Line 7.)'), embedded('C. Corrected amount.')])
    return value(line_7 - line_8, evidence=[embedded('9. Taxable net income (Subtract Line 8 from Line 7.)'), embedded('C. Corrected amount.')])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_43', type='money', mode='user_entry')
def net_capital_gain_income_original(context):
    orig = fact(context, 'net_capital_gain_income_original', type='money', label='Net capital gain income subject to additional tax from Line 9 of Form 502CG (Attach Form 502CG). - As originally reported or as previously adjusted')
    return value(orig, evidence=[embedded('9a. Net capital gain income subject to additional tax from'), embedded('Line 9 of Form 502CG (Attach Form 502CG).'), embedded('A.\u2002As originally reported or as pre\xad'), embedded('viously adjusted (See instructions.)')])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_44', type='money', mode='user_entry')
def net_capital_gain_income_net_change(context):
    change = fact(context, 'net_capital_gain_income_net_change', type='money', label='Net capital gain income subject to additional tax from Line 9 of Form 502CG (Attach Form 502CG). - Net change–increase or (decrease)')
    return value(change, evidence=[embedded('9a. Net capital gain income subject to additional tax from'), embedded('Line 9 of Form 502CG (Attach Form 502CG).'), embedded('B. Net change–increase or'), embedded('(decrease) – explain on page 4.')])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_45', type='money', mode='copied')
def net_capital_gain_income_corrected(context):
    val = semantic_value(context, 'net_capital_gain_income_subject_to_additional_tax', type='money')
    ev = [embedded('9a. Net capital gain income subject to additional tax from'), embedded('Line 9 of Form 502CG (Attach Form 502CG).'), embedded('C. Corrected amount.')]
    if val is None:
        return no_value(evidence=[embedded('9a. Net capital gain income subject to additional tax from'), embedded('Line 9 of Form 502CG (Attach Form 502CG).'), embedded('C. Corrected amount.')])
    return value(val, evidence=[embedded('9a. Net capital gain income subject to additional tax from'), embedded('Line 9 of Form 502CG (Attach Form 502CG).'), embedded('C. Corrected amount.')])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_46', type='money', mode='calculated', provides='maryland_tax_net_change')
def maryland_tax_net_change_calc(context):
    ev_line = embedded('10. Maryland tax (from Tax Table or Computation Worksheet.). . 10.')
    ev_col = embedded('B. Net change–increase or\n(decrease) – explain on page 4.')
    ev_instr = instruction('md.source_documents.2025_form_502x.section_0015', 'In Column B, enter the net increase or net decrease for each\nline you are changing.')
    col_a = field(context, 'md.source_documents.2025_form_502x.page_2.field_47', type='money')
    col_c = field(context, 'md.source_documents.2025_form_502x.page_2.field_108', type='money')
    if col_a is None or col_c is None:
        return no_value(evidence=[ev_line, ev_col, ev_instr])
    diff = col_c - col_a
    if diff == 0:
        return no_value(evidence=[ev_line, ev_col, ev_instr])
    return value(diff, evidence=[ev_line, ev_col, ev_instr])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_47', type='money', mode='user_entry')
def maryland_tax_original_entry(context):
    ev = [embedded('10. Maryland tax (from Tax Table or Computation Worksheet.). . 10.'), embedded('A.\u2002As originally reported or as pre\xad'), embedded('viously adjusted (See instructions.)')]
    tax = fact(context, 'maryland_tax_original', type='money', label='Maryland tax (from Tax Table or Computation Worksheet.) - As originally reported or as previously adjusted')
    if tax is None:
        return no_value(evidence=[embedded('10. Maryland tax (from Tax Table or Computation Worksheet.). . 10.'), embedded('A.\u2002As originally reported or as pre\xad'), embedded('viously adjusted (See instructions.)')])
    return value(tax, evidence=[embedded('10. Maryland tax (from Tax Table or Computation Worksheet.). . 10.'), embedded('A.\u2002As originally reported or as pre\xad'), embedded('viously adjusted (See instructions.)')])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_48', type='text', mode='informational')
def earned_income_credit_info(context):
    return None

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_49', type='money', mode='user_entry')
def recaptured_credits_original_input(context):
    val = fact(context, 'recaptured_credits_original', type='money', label='Recaptured credits from Part DD, Line 1 of Form 502CR - As originally reported or as previously adjusted')
    return value(val, evidence=[embedded('10a. Recaptured credits from Part DD, Line 1 of Form 502CR'), embedded('(Attach Form 502CR.). . . . . . . . . . . . . . 10a.'), embedded('A.\u2002As originally reported or as pre\xad')])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_50', type='money', mode='user_entry')
def recaptured_credits_net_change_input(context):
    val = fact(context, 'recaptured_credits_net_change', type='money', label='Recaptured credits from Part DD, Line 1 of Form 502CR - Net change–increase or (decrease)')
    return value(val, evidence=[embedded('10a. Recaptured credits from Part DD, Line 1 of Form 502CR'), embedded('(Attach Form 502CR.). . . . . . . . . . . . . . 10a.'), embedded('B. Net change–increase or\n(decrease) – explain on page 4.')])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_51', type='money', mode='user_entry')
def recaptured_credits_corrected_input(context):
    val = fact(context, 'recaptured_credits_corrected', type='money', label='Recaptured credits from Part DD, Line 1 of Form 502CR - Corrected amount')
    return value(val, evidence=[embedded('10a. Recaptured credits from Part DD, Line 1 of Form 502CR'), embedded('(Attach Form 502CR.). . . . . . . . . . . . . . 10a.'), embedded('C. Corrected amount.')])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_52', type='money', mode='user_entry')
def additional_tax_on_net_capital_gain_income_original_input(context):
    val = fact(context, 'additional_tax_on_net_capital_gain_income_original', type='money', label='Additional tax on net capital gain income - As originally reported or as previously adjusted')
    return value(val, evidence=[embedded('10b. Additional tax on net capital gain income. Multiply Line 9a by .02..10b.'), embedded('A.\u2002As originally reported or as pre\xad')])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_53', type='money', mode='user_entry')
def additional_tax_on_net_capital_gain_income_net_change_input(context):
    val = fact(context, 'additional_tax_on_net_capital_gain_income_net_change', type='money', label='Additional tax on net capital gain income - Net change–increase or (decrease)')
    return value(val, evidence=[embedded('10b. Additional tax on net capital gain income. Multiply Line 9a by .02..10b.'), embedded('B. Net change–increase or\n(decrease) – explain on page 4.')])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_54', type='money', mode='calculated', provides='additional_tax_on_net_capital_gain_income_corrected')
def additional_tax_on_net_capital_gain_income_corrected_calc(context):
    ev_line = embedded('10b. Additional tax on net capital gain income. Multiply Line 9a by .02..10b.')
    ev_col = embedded('C. Corrected amount.')
    ev_instr = instruction('md.source_documents.2025_form_502x.section_0016', 'Multiply the\namount on Line 9a by .02.')
    ev_col_c = instruction('md.source_documents.2025_form_502x.section_0015', 'For Column C, add the increase in Column B to the amount in\nColumn A, or subtract the Column B decrease from Column A.\nFor any item you do not change, enter the amount from\nColumn A in Column C.')
    line_9a = field(context, 'md.source_documents.2025_form_502x.page_2.field_45', type='money')
    if line_9a is not None:
        fagi_c = field(context, 'md.source_documents.2025_form_502x.page_2.field_5', type='money')
        if fagi_c is not None and fagi_c <= dollars(350000):
            return value(dollars(0), evidence=[ev_line, ev_col, ev_instr])
        return value(round_dollars(line_9a * 0.02), evidence=[ev_line, ev_col, ev_instr])
    col_a = field(context, 'md.source_documents.2025_form_502x.page_2.field_52', type='money')
    if col_a is not None:
        col_b = field(context, 'md.source_documents.2025_form_502x.page_2.field_53', type='money', blank='zero')
        return value(col_a + col_b, evidence=[ev_line, ev_col, ev_col_c])
    return no_value(evidence=[ev_line, ev_col, ev_instr])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_55', type='money', mode='user_entry')
def earned_income_credit_dollars_input(context):
    val = fact(context, 'earned_income_credit.dollars', type='money', label='Credits: Earned Income Credit (dollars)')
    return value(val, evidence=[embedded('10c. Credits:\u2008Earned Income Credit. . ►')])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_56', type='whole_number', mode='user_entry')
def earned_income_credit_cents_input(context):
    val = fact(context, 'earned_income_credit.cents', type='whole_number', label='Credits: Earned Income Credit (cents)')
    return value(val, evidence=[embedded('10c. Credits:\u2008Earned Income Credit. . ►')])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_57', type='whole_number', mode='user_entry')
def poverty_level_credit_dollars_input(context):
    val = fact(context, 'poverty_level_credit.dollars', type='whole_number', label='Poverty Level Credit (dollars)')
    return value(val, evidence=[embedded('Poverty Level Credit. . ►')])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_58', type='whole_number', mode='user_entry')
def poverty_level_credit_cents_input(context):
    val = fact(context, 'poverty_level_credit.cents', type='whole_number', label='Poverty Level Credit (cents)')
    return value(val, evidence=[embedded('Poverty Level Credit. . ►')])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_59', type='whole_number', mode='calculated', provides='personal_credit.dollars')
def personal_credit_dollars_calc(context):
    ev = [embedded('Personal Credit.. . .'), instruction('md.source_documents.2025_form_502x.section_0017', 'Personal income tax credits from Form 502CR should be\nentered on the appropriate field on Line 10c.')]
    val = semantic_value(context, 'part_aa_total_credits', type='money')
    if val is None or val <= 0:
        return no_value(evidence=[embedded('Personal Credit.. . .'), instruction('md.source_documents.2025_form_502x.section_0017', 'Personal income tax credits from Form 502CR should be\nentered on the appropriate field on Line 10c.')])
    return value(whole_number(val / dollars(1)), evidence=[embedded('Personal Credit.. . .'), instruction('md.source_documents.2025_form_502x.section_0017', 'Personal income tax credits from Form 502CR should be\nentered on the appropriate field on Line 10c.')])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_60', type='whole_number', mode='calculated', provides='personal_credit.cents')
def personal_credit_cents_calc(context):
    ev = [embedded('Personal Credit.. . .'), instruction('md.source_documents.2025_form_502x.section_0017', 'Personal income tax credits from Form 502CR should be\nentered on the appropriate field on Line 10c.')]
    val = semantic_value(context, 'part_aa_total_credits', type='money')
    if val is None or val <= 0:
        return no_value(evidence=ev)
    d = whole_number(val / dollars(1))
    return value(whole_number(round_cents(val - dollars(d)) / cents(1)), evidence=ev)

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_61', type='money', mode='user_entry')
def total_credits_net_change_input(context):
    val = fact(context, 'total_credits_net_change', type='money', label='Enter total credits. - Net change–increase or (decrease)')
    return value(val, evidence=[embedded('Enter total credits. . . . . . . . . . . . . . . . . . . . . . . 10c.'), embedded('B. Net change–increase or\n(decrease) – explain on page 4.')])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_62', type='money', mode='user_entry')
def total_credits_original_input(context):
    val = fact(context, 'total_credits_original', type='money', label='Enter total credits. - As originally reported or as previously adjusted')
    return value(val, evidence=[embedded('Enter total credits. . . . . . . . . . . . . . . . . . . . . . . 10c.'), embedded('A.\u2002As originally reported or as pre\xad')])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_63', type='money', mode='calculated', provides='total_credits_corrected')
def total_credits_corrected_calc(context):
    ev = [embedded('Enter total credits. . . . . . . . . . . . . . . . . . . . . . . 10c.'), embedded('C. Corrected amount.'), instruction('md.source_documents.2025_form_502x.section_0015', 'For Column C, add the increase in Column B to the amount in\nColumn A, or subtract the Column B decrease from Column A.\nFor any item you do not change, enter the amount from\nColumn A in Column C.'), instruction('md.source_documents.2025_form_502x.section_0017', 'Enter each credit being claimed on the appropriate field on\nLine 10c.')]
    eic = field(context, 'md.source_documents.2025_form_502x.page_2.field_55', type='money')
    eic_c = field(context, 'md.source_documents.2025_form_502x.page_2.field_56', type='whole_number')
    pov = field(context, 'md.source_documents.2025_form_502x.page_2.field_57', type='whole_number')
    pov_c = field(context, 'md.source_documents.2025_form_502x.page_2.field_58', type='whole_number')
    pers = field(context, 'md.source_documents.2025_form_502x.page_2.field_59', type='whole_number')
    pers_c = field(context, 'md.source_documents.2025_form_502x.page_2.field_60', type='whole_number')
    if eic is not None or eic_c is not None or pov is not None or pov_c is not None or pers is not None or pers_c is not None:
        total = dollars(0)
        if eic is not None:
            total = total + eic
        if eic_c is not None:
            total = total + cents(eic_c)
        if pov is not None:
            total = total + dollars(pov)
        if pov_c is not None:
            total = total + cents(pov_c)
        if pers is not None:
            total = total + dollars(pers)
        if pers_c is not None:
            total = total + cents(pers_c)
        return value(total, evidence=ev)
    col_a = field(context, 'md.source_documents.2025_form_502x.page_2.field_62', type='money')
    if col_a is not None:
        col_b = field(context, 'md.source_documents.2025_form_502x.page_2.field_61', type='money', blank='zero')
        return value(col_a + col_b, evidence=[embedded('Enter total credits. . . . . . . . . . . . . . . . . . . . . . . 10c.'), embedded('C. Corrected amount.'), instruction('md.source_documents.2025_form_502x.section_0015', 'For Column C, add the increase in Column B to the amount in\nColumn A, or subtract the Column B decrease from Column A.\nFor any item you do not change, enter the amount from\nColumn A in Column C.'), instruction('md.source_documents.2025_form_502x.section_0017', 'Enter each credit being claimed on the appropriate field on\nLine 10c.')])
    return no_value(evidence=[embedded('Enter total credits. . . . . . . . . . . . . . . . . . . . . . . 10c.'), embedded('C. Corrected amount.'), instruction('md.source_documents.2025_form_502x.section_0015', 'For Column C, add the increase in Column B to the amount in\nColumn A, or subtract the Column B decrease from Column A.\nFor any item you do not change, enter the amount from\nColumn A in Column C.'), instruction('md.source_documents.2025_form_502x.section_0017', 'Enter each credit being claimed on the appropriate field on\nLine 10c.')])

@field_rule(
    target="md.source_documents.2025_form_502x.page_2.field_64",
    type="money",
    mode="calculated",
    provides="maryland_tax_after_credits_original",
)
def maryland_tax_after_credits_original_calc(context):
    ev_line = embedded("Maryland tax after credits (Add Lines 10 through 10b and subtract")
    ev_zero = embedded("Line 10c.) If less than 0, enter 0.")
    ev_col = embedded("A. As originally reported or as pre­")
    ev_instr = instruction(
        "md.source_documents.2025_form_502x.section_0017",
        "If the total credits on Line 10c are greater than the sum of\nLine 10, 10a, and 10b, enter zero on Line 10d.",
    )
    line_10 = field(
        context,
        "md.source_documents.2025_form_502x.page_2.field_47",
        type="money",
    )
    if line_10 is None:
        return no_value(evidence=[ev_line, ev_zero, ev_col, ev_instr])
    line_10a = field(
        context,
        "md.source_documents.2025_form_502x.page_2.field_49",
        type="money",
        blank="zero",
    )
    line_10b = field(
        context,
        "md.source_documents.2025_form_502x.page_2.field_52",
        type="money",
        blank="zero",
    )
    line_10c = field(
        context,
        "md.source_documents.2025_form_502x.page_2.field_62",
        type="money",
        blank="zero",
    )
    tax = line_10 + line_10a + line_10b - line_10c
    if tax < dollars(0):
        return value(dollars(0), evidence=[ev_line, ev_zero, ev_col, ev_instr])
    return value(tax, evidence=[ev_line, ev_zero, ev_col, ev_instr])


@field_rule(
    target="md.source_documents.2025_form_502x.page_2.field_65",
    type="money",
    mode="calculated",
    provides="maryland_tax_after_credits_net_change",
)
def maryland_tax_after_credits_net_change_calc(context):
    ev_line = embedded("Maryland tax after credits (Add Lines 10 through 10b and subtract")
    ev_col1 = embedded("B. Net change–increase or")
    ev_col2 = embedded("(decrease) – explain on page 4.")
    col_a = field(
        context,
        "md.source_documents.2025_form_502x.page_2.field_64",
        type="money",
    )
    col_c = field(
        context,
        "md.source_documents.2025_form_502x.page_2.field_66",
        type="money",
    )
    if col_a is None or col_c is None:
        return no_value(evidence=[ev_line, ev_col1, ev_col2])
    diff = col_c - col_a
    if diff == 0:
        return no_value(evidence=[ev_line, ev_col1, ev_col2])
    return value(diff, evidence=[ev_line, ev_col1, ev_col2])


@field_rule(
    target="md.source_documents.2025_form_502x.page_2.field_66",
    type="money",
    mode="calculated",
    provides="maryland_tax_after_credits_corrected",
)
def maryland_tax_after_credits_corrected_calc(context):
    ev_label = embedded("10d.")
    ev_line = embedded("Maryland tax after credits (Add Lines 10 through 10b and subtract")
    ev_zero = embedded("Line 10c.) If less than 0, enter 0.")
    ev_col = embedded("C. Corrected amount.")
    ev_instr = instruction(
        "md.source_documents.2025_form_502x.section_0017",
        "If the total credits on Line 10c are greater than the sum of\nLine 10, 10a, and 10b, enter zero on Line 10d.",
    )
    line_10 = field(
        context,
        "md.source_documents.2025_form_502x.page_2.field_108",
        type="money",
    )
    if line_10 is None:
        return no_value(evidence=[ev_label, ev_line, ev_zero, ev_col, ev_instr])
    line_10a = field(
        context,
        "md.source_documents.2025_form_502x.page_2.field_51",
        type="money",
        blank="zero",
    )
    line_10b = field(
        context,
        "md.source_documents.2025_form_502x.page_2.field_54",
        type="money",
        blank="zero",
    )
    line_10c = field(
        context,
        "md.source_documents.2025_form_502x.page_2.field_63",
        type="money",
        blank="zero",
    )
    tax = line_10 + line_10a + line_10b - line_10c
    if tax < dollars(0):
        return value(dollars(0), evidence=[ev_label, ev_line, ev_zero, ev_col, ev_instr])
    return value(tax, evidence=[ev_label, ev_line, ev_zero, ev_col, ev_instr])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_67', type='rate', mode='calculated', provides='applicable_local_tax_rate')
def applicable_local_tax_rate_calc(context):
    ev_line = embedded('11. Local income tax (Use rate applicable for year of return.)')
    ev_mult = embedded('Multiply Line 9 by')
    ev_see = embedded('(See Instruction 7.)')
    ev_instr = instruction('md.source_documents.2025_form_502x.section_0018', 'Use the local tax rate for the\ncounty (or Baltimore City) in which you resided on the last day\nof the tax year.')
    res_status = choice(context, 'residency_status', label='Residency status', options={'full_year_resident': 'Full-year resident', 'nonresident': 'Nonresident', 'part_year_resident': 'Part-year resident'})
    subdiv_key = None
    if res_status == 'nonresident':
        subdiv_key = 'Nonresidents use'
    else:
        county = fact(context, 'physical_address_county', type='text', label='Maryland County')
        if county is None:
            county = fact(context, 'political_subdivision_name', type='text', label='Political Subdivision')
        if county is None:
            return no_value(evidence=[ev_line, ev_mult, ev_see, ev_instr])
        if 'Anne Arundel' in county or 'anne arundel' in county or 'Frederick' in county or 'frederick' in county:
            line_9 = field(context, 'md.source_documents.2025_form_502x.page_2.field_42', type='money', blank='zero')
            status = choice(context, 'filing_status', label='Filing status', options={'dependent_taxpayer': 'Dependent taxpayer', 'head_of_household': 'Head of household', 'married_filing_jointly': 'Married filing jointly', 'married_filing_separately': 'Married filing separately', 'qualifying_surviving_spouse': 'Qualifying surviving spouse', 'single': 'Single'})
            is_s2 = status in ('married_filing_jointly', 'head_of_household', 'qualifying_surviving_spouse')
            if 'Frederick' in county or 'frederick' in county:
                if is_s2:
                    fr = 0.0225 if line_9 <= dollars(25000) else (0.0275 if line_9 <= dollars(100000) else (0.0296 if line_9 <= dollars(250000) else 0.032))
                else:
                    fr = 0.0225 if line_9 <= dollars(25000) else (0.0275 if line_9 <= dollars(50000) else (0.0296 if line_9 <= dollars(150000) else 0.032))
                return value(fr, evidence=[ev_line, ev_mult, ev_see, ev_instr])
            if line_9 <= dollars(0):
                return value(0.027, evidence=[ev_line, ev_mult, ev_see, ev_instr])
            if is_s2:
                aa = line_9 * 0.027 if line_9 <= dollars(75000) else (dollars(2025) + (line_9 - dollars(75000)) * 0.0294 if line_9 <= dollars(480000) else dollars(13932) + (line_9 - dollars(480000)) * 0.032)
            else:
                aa = line_9 * 0.027 if line_9 <= dollars(50000) else (dollars(1350) + (line_9 - dollars(50000)) * 0.0294 if line_9 <= dollars(400000) else dollars(11640) + (line_9 - dollars(400000)) * 0.032)
            return value(round_rate(aa / line_9, 6), evidence=[ev_line, ev_mult, ev_see, ev_instr])
        for kv in ('Allegany County', 'Baltimore City', 'Baltimore County', 'Calvert County', 'Caroline County', 'Carroll County', 'Cecil County', 'Charles County', 'Dorchester County', 'Garrett County', 'Harford County', 'Howard County', 'Kent County', 'Montgomery County', 'Prince George’s County', 'Queen Anne’s County', 'Somerset County', 'St. Mary’s County', 'Talbot County', 'Washington County', 'Wicomico County', 'Worcester County'):
            if county == kv:
                subdiv_key = kv
        if subdiv_key is None:
            if county == "Prince George's County" or county == "Prince George's":
                subdiv_key = 'Prince George’s County'
            elif county == "Queen Anne's County" or county == "Queen Anne's":
                subdiv_key = 'Queen Anne’s County'
            elif county == "St. Mary's County" or county == "St. Mary's":
                subdiv_key = 'St. Mary’s County'
            elif county == 'Baltimore':
                subdiv_key = 'Baltimore County'
            else:
                for c_name in ('Allegany', 'Calvert', 'Caroline', 'Carroll', 'Cecil', 'Charles', 'Dorchester', 'Garrett', 'Harford', 'Howard', 'Kent', 'Montgomery', 'Somerset', 'Talbot', 'Washington', 'Wicomico', 'Worcester'):
                    if county == c_name:
                        for kv in ('Allegany County', 'Calvert County', 'Caroline County', 'Carroll County', 'Cecil County', 'Charles County', 'Dorchester County', 'Garrett County', 'Harford County', 'Howard County', 'Kent County', 'Montgomery County', 'Somerset County', 'Talbot County', 'Washington County', 'Wicomico County', 'Worcester County'):
                            if kv == c_name + ' County':
                                subdiv_key = kv
    if subdiv_key is None:
        subdiv_key = county
    rate = lookup(context, 'md.form502x.local_tax_rates', keys=[subdiv_key], type='rate', column='rate')
    if rate is None:
        return no_value(evidence=[ev_line, ev_mult, ev_see, ev_instr])
    return value(rate, evidence=[ev_line, ev_mult, ev_see, ev_instr])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_68', type='money', mode='calculated', provides='local_tax_net_change')
def local_tax_net_change_calc(context):
    ev_line = embedded('11. Local income tax (Use rate applicable for year of return.)')
    ev_col = embedded('(decrease) – explain on page 4.')
    ev_instr = instruction('md.source_documents.2025_form_502x.section_0018', 'Use the local tax rate for the\ncounty (or Baltimore City) in which you resided on the last day\nof the tax year. Enter the result on Line 11.')
    col_a = field(context, 'md.source_documents.2025_form_502x.page_2.field_69', type='money')
    col_c = field(context, 'md.source_documents.2025_form_502x.page_2.field_70', type='money')
    if col_a is None or col_c is None:
        return no_value(evidence=[ev_line, ev_col, ev_instr])
    diff = col_c - col_a
    if diff == 0:
        return no_value(evidence=[ev_line, ev_col, ev_instr])
    return value(diff, evidence=[ev_line, ev_col, ev_instr])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_69', type='money', mode='user_entry')
def local_tax_original_input(context):
    ev = [embedded('11. Local income tax (Use rate applicable for year of return.)'), embedded('11.'), embedded('A.\u2002As originally reported or as pre\xad'), embedded('viously adjusted (See instructions.)')]
    val = fact(context, 'local_tax_original', type='money', label='Local income tax (Use rate applicable for year of return.) - As originally reported or as previously adjusted')
    if val is None:
        return no_value(evidence=[embedded('11. Local income tax (Use rate applicable for year of return.)'), embedded('11.'), embedded('A.\u2002As originally reported or as pre\xad'), embedded('viously adjusted (See instructions.)')])
    return value(val, evidence=[embedded('11. Local income tax (Use rate applicable for year of return.)'), embedded('11.'), embedded('A.\u2002As originally reported or as pre\xad'), embedded('viously adjusted (See instructions.)')])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_70', type='money', mode='calculated', provides='local_tax_corrected')
def local_tax_corrected_calc(context):
    ev_line = embedded('11. Local income tax (Use rate applicable for year of return.)')
    ev_11 = embedded('11.')
    ev_col = embedded('C. Corrected amount.')
    ev_instr = instruction('md.source_documents.2025_form_502x.section_0018', 'Use the local tax rate for the\ncounty (or Baltimore City) in which you resided on the last day\nof the tax year. Enter the result on Line 11.')
    line_9 = field(context, 'md.source_documents.2025_form_502x.page_2.field_42', type='money')
    county = fact(context, 'physical_address_county', type='text', label='Maryland County')
    if county is None:
        county = fact(context, 'political_subdivision_name', type='text', label='Political Subdivision')
    if line_9 is not None and county is not None and ('Anne Arundel' in county or 'anne arundel' in county or 'Frederick' in county or 'frederick' in county):
        if line_9 <= dollars(0):
            return value(dollars(0), evidence=[ev_line, ev_11, ev_col, ev_instr])
        status = choice(context, 'filing_status', label='Filing status', options={'dependent_taxpayer': 'Dependent taxpayer', 'head_of_household': 'Head of household', 'married_filing_jointly': 'Married filing jointly', 'married_filing_separately': 'Married filing separately', 'qualifying_surviving_spouse': 'Qualifying surviving spouse', 'single': 'Single'})
        is_s2 = status in ('married_filing_jointly', 'head_of_household', 'qualifying_surviving_spouse')
        if 'Anne Arundel' in county or 'anne arundel' in county:
            if is_s2:
                aa = line_9 * 0.027 if line_9 <= dollars(75000) else (dollars(2025) + (line_9 - dollars(75000)) * 0.0294 if line_9 <= dollars(480000) else dollars(13932) + (line_9 - dollars(480000)) * 0.032)
            else:
                aa = line_9 * 0.027 if line_9 <= dollars(50000) else (dollars(1350) + (line_9 - dollars(50000)) * 0.0294 if line_9 <= dollars(400000) else dollars(11640) + (line_9 - dollars(400000)) * 0.032)
            return value(round_cents(aa), evidence=[ev_line, ev_11, ev_col, ev_instr])
        if is_s2:
            fr = 0.0225 if line_9 <= dollars(25000) else (0.0275 if line_9 <= dollars(100000) else (0.0296 if line_9 <= dollars(250000) else 0.032))
        else:
            fr = 0.0225 if line_9 <= dollars(25000) else (0.0275 if line_9 <= dollars(50000) else (0.0296 if line_9 <= dollars(150000) else 0.032))
        return value(round_cents(line_9 * fr), evidence=[ev_line, ev_11, ev_col, ev_instr])
    rate = field(context, 'md.source_documents.2025_form_502x.page_2.field_67', type='rate')
    if line_9 is not None and rate is not None:
        if line_9 <= dollars(0):
            return value(dollars(0), evidence=[ev_line, ev_11, ev_col, ev_instr])
        return value(round_dollars(line_9 * rate), evidence=[ev_line, ev_11, ev_col, ev_instr])
    col_a = field(context, 'md.source_documents.2025_form_502x.page_2.field_69', type='money')
    if col_a is not None:
        return value(col_a, evidence=[ev_line, ev_11, ev_col, ev_instr])
    return no_value(evidence=[ev_line, ev_11, ev_col, ev_instr])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_71', type='money', mode='user_entry')
def local_earned_income_credit_dollars_input(context):
    val = fact(context, 'local_earned_income_credit.dollars', type='money', label='Local credits: Earned Income Credit (dollars)')
    return value(val, evidence=[embedded('11a. Local credits:'), embedded('Earned Income Credit.')])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_72', type='whole_number', mode='user_entry')
def local_earned_income_credit_cents_input(context):
    val = fact(context, 'local_earned_income_credit.cents', type='whole_number', label='Local credits: Earned Income Credit (cents)')
    return value(val, evidence=[embedded('11a. Local credits:'), embedded('Earned Income Credit.')])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_73', type='money', mode='user_entry')
def local_poverty_level_credit_dollars_input(context):
    val = fact(context, 'local_poverty_level_credit.dollars', type='money', label='Local credits: Poverty Level Credit (dollars)')
    return value(val, evidence=[embedded('11a. Local credits:'), embedded('Poverty Level Credit. . .')])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_74', type='whole_number', mode='user_entry')
def local_poverty_level_credit_cents_input(context):
    val = fact(context, 'local_poverty_level_credit.cents', type='whole_number', label='Local credits: Poverty Level Credit (cents)')
    return value(val, evidence=[embedded('11a. Local credits:'), embedded('Poverty Level Credit. . .')])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_75', type='money', mode='calculated', provides='local_personal_credit.dollars')
def local_personal_credit_dollars_calc(context):
    ev_line = embedded('Personal Credit.')
    ev_instr = instruction('md.source_documents.2025_form_502x.section_0018', 'Enter the amount of the credit calculated in the local summary\nof Form 502CR, Part BB on the Personal Credit field on Line 11a.')
    val = semantic_value(context, 'local_credit_for_tax_paid_to_other_state', type='money')
    if val is None or val <= dollars(0):
        return no_value(evidence=[ev_line, ev_instr])
    return value(round_dollars(val), evidence=[ev_line, ev_instr])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_76', type='whole_number', mode='calculated', provides='local_personal_credit.cents')
def local_personal_credit_cents_calc(context):
    ev_line = embedded('Personal Credit.')
    ev_instr = instruction('md.source_documents.2025_form_502x.section_0018', 'Enter the amount of the credit calculated in the local summary\nof Form 502CR, Part BB on the Personal Credit field on Line 11a.')
    val = semantic_value(context, 'local_credit_for_tax_paid_to_other_state', type='money')
    if val is None or val <= dollars(0):
        return no_value(evidence=[ev_line, ev_instr])
    return value(whole_number(0), evidence=[ev_line, ev_instr])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_77', type='money', mode='user_entry')
def total_local_credits_net_change_input(context):
    ev = [embedded('11a. Local credits:'), embedded('Enter total credits. . . . . . . . . . . . 11a.'), embedded('B. Net change–increase or'), embedded('(decrease) – explain on page 4.')]
    val = fact(context, 'total_local_credits_net_change', type='money', label='Enter total credits. - Net change–increase or (decrease)')
    if val is None:
        return no_value(evidence=[embedded('11a. Local credits:'), embedded('Enter total credits. . . . . . . . . . . . 11a.'), embedded('B. Net change–increase or'), embedded('(decrease) – explain on page 4.')])
    return value(val, evidence=[embedded('11a. Local credits:'), embedded('Enter total credits. . . . . . . . . . . . 11a.'), embedded('B. Net change–increase or'), embedded('(decrease) – explain on page 4.')])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_78', type='money', mode='user_entry')
def total_local_credits_original_input(context):
    ev = [embedded('11a. Local credits:'), embedded('Enter total credits. . . . . . . . . . . . 11a.'), embedded('A. As originally reported or as pre\xad'), embedded('viously adjusted (See instructions.)')]
    val = fact(context, 'total_local_credits_original', type='money', label='Enter total credits. - As originally reported or as previously adjusted')
    if val is None:
        return no_value(evidence=[embedded('11a. Local credits:'), embedded('Enter total credits. . . . . . . . . . . . 11a.'), embedded('A. As originally reported or as pre\xad'), embedded('viously adjusted (See instructions.)')])
    return value(val, evidence=[embedded('11a. Local credits:'), embedded('Enter total credits. . . . . . . . . . . . 11a.'), embedded('A. As originally reported or as pre\xad'), embedded('viously adjusted (See instructions.)')])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_79', type='money', mode='calculated', provides='total_local_credits_corrected')
def total_local_credits_corrected_calc(context):
    ev = [embedded('11a. Local credits:'), embedded('Enter total credits. . . . . . . . . . . . 11a.'), embedded('C. Corrected amount.'), instruction('md.source_documents.2025_form_502x.section_0018', 'Use the worksheets in\nthe appropriate instructions to compute the local credits and\nenter the result on Line 11a. If you were a part-year resident,\nyou must prorate the local credits using the Maryland income\nfactor. See Instruction 13.')]
    eic = field(context, 'md.source_documents.2025_form_502x.page_2.field_71', type='money')
    eic_c = field(context, 'md.source_documents.2025_form_502x.page_2.field_72', type='whole_number')
    pov = field(context, 'md.source_documents.2025_form_502x.page_2.field_73', type='money')
    pov_c = field(context, 'md.source_documents.2025_form_502x.page_2.field_74', type='whole_number')
    pers = field(context, 'md.source_documents.2025_form_502x.page_2.field_75', type='money')
    pers_c = field(context, 'md.source_documents.2025_form_502x.page_2.field_76', type='whole_number')
    if eic is not None or eic_c is not None or pov is not None or pov_c is not None or pers is not None or pers_c is not None:
        total = dollars(0)
        if eic is not None:
            total = total + eic
        if eic_c is not None:
            total = total + cents(eic_c)
        if pov is not None:
            total = total + pov
        if pov_c is not None:
            total = total + cents(pov_c)
        if pers is not None:
            total = total + pers
        if pers_c is not None:
            total = total + cents(pers_c)
        return value(total, evidence=ev)
    col_a = field(context, 'md.source_documents.2025_form_502x.page_2.field_78', type='money')
    if col_a is not None:
        col_b = field(context, 'md.source_documents.2025_form_502x.page_2.field_77', type='money', blank='zero')
        return value(col_a + col_b, evidence=[embedded('11a. Local credits:'), embedded('Enter total credits. . . . . . . . . . . . 11a.'), embedded('C. Corrected amount.'), instruction('md.source_documents.2025_form_502x.section_0018', 'Use the worksheets in\nthe appropriate instructions to compute the local credits and\nenter the result on Line 11a. If you were a part-year resident,\nyou must prorate the local credits using the Maryland income\nfactor. See Instruction 13.')])
    return no_value(evidence=[embedded('11a. Local credits:'), embedded('Enter total credits. . . . . . . . . . . . 11a.'), embedded('C. Corrected amount.'), instruction('md.source_documents.2025_form_502x.section_0018', 'Use the worksheets in\nthe appropriate instructions to compute the local credits and\nenter the result on Line 11a. If you were a part-year resident,\nyou must prorate the local credits using the Maryland income\nfactor. See Instruction 13.')])

@field_rule(
    target="md.source_documents.2025_form_502x.page_2.field_80",
    type="money",
    mode="calculated",
    provides="local_tax_after_credits_original",
)
def local_tax_after_credits_original_calc(context):
    ev_line = embedded("11b. Local tax after credits (Subtract Line 11a from Line 11.)")
    ev_zero = embedded("If less than 0, enter 0. . . . . . . . . . . . . . . . . . . . . . . . . .11b.")
    ev_col = embedded("A. As originally reported or as pre­")
    ev_instr = instruction(
        "md.source_documents.2025_form_502x.section_0018",
        "Complete Lines 11, 11a and 11b.",
    )
    line_11 = field(
        context,
        "md.source_documents.2025_form_502x.page_2.field_69",
        type="money",
    )
    if line_11 is None:
        return no_value(evidence=[ev_line, ev_zero, ev_col, ev_instr])
    line_11a = field(
        context,
        "md.source_documents.2025_form_502x.page_2.field_78",
        type="money",
        blank="zero",
    )
    tax = line_11 - line_11a
    if tax < dollars(0):
        return value(dollars(0), evidence=[ev_line, ev_zero, ev_col, ev_instr])
    return value(tax, evidence=[ev_line, ev_zero, ev_col, ev_instr])


@field_rule(
    target="md.source_documents.2025_form_502x.page_2.field_81",
    type="money",
    mode="calculated",
    provides="local_tax_after_credits_net_change",
)
def local_tax_after_credits_net_change_calc(context):
    ev_line = embedded("11b. Local tax after credits (Subtract Line 11a from Line 11.)")
    ev_col1 = embedded("B. Net change–increase or")
    ev_col2 = embedded("(decrease) – explain on page 4.")
    col_a = field(
        context,
        "md.source_documents.2025_form_502x.page_2.field_80",
        type="money",
    )
    col_c = field(
        context,
        "md.source_documents.2025_form_502x.page_2.field_82",
        type="money",
    )
    if col_a is None or col_c is None:
        return no_value(evidence=[ev_line, ev_col1, ev_col2])
    diff = col_c - col_a
    if diff == 0:
        return no_value(evidence=[ev_line, ev_col1, ev_col2])
    return value(diff, evidence=[ev_line, ev_col1, ev_col2])


@field_rule(
    target="md.source_documents.2025_form_502x.page_2.field_82",
    type="money",
    mode="calculated",
    provides="local_tax_after_credits_corrected",
)
def local_tax_after_credits_corrected_calc(context):
    ev_line = embedded("11b. Local tax after credits (Subtract Line 11a from Line 11.)")
    ev_zero = embedded("If less than 0, enter 0. . . . . . . . . . . . . . . . . . . . . . . . . .11b.")
    ev_col = embedded("C. Corrected amount.")
    ev_instr = instruction(
        "md.source_documents.2025_form_502x.section_0018",
        "Complete Lines 11, 11a and 11b.",
    )
    line_11 = field(
        context,
        "md.source_documents.2025_form_502x.page_2.field_70",
        type="money",
    )
    if line_11 is None:
        return no_value(evidence=[ev_line, ev_zero, ev_col, ev_instr])
    line_11a = field(
        context,
        "md.source_documents.2025_form_502x.page_2.field_79",
        type="money",
        blank="zero",
    )
    tax = line_11 - line_11a
    if tax < dollars(0):
        return value(dollars(0), evidence=[ev_line, ev_zero, ev_col, ev_instr])
    return value(tax, evidence=[ev_line, ev_zero, ev_col, ev_instr])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_83', type='money', mode='calculated', provides='total_maryland_and_local_tax_net_change')
def total_maryland_and_local_tax_net_change(context):
    ev = [embedded('12. Total Maryland and local income tax'), embedded('(Add Lines 10d and 11b.).'), embedded('B. Net change–increase or'), embedded('(decrease) – explain on page 4.')]
    line_10d_change = field(context, 'md.source_documents.2025_form_502x.page_2.field_65', type='money')
    line_11b_change = field(context, 'md.source_documents.2025_form_502x.page_2.field_81', type='money')
    if line_10d_change is None and line_11b_change is None:
        return no_value(evidence=[embedded('12. Total Maryland and local income tax'), embedded('(Add Lines 10d and 11b.).'), embedded('B. Net change–increase or'), embedded('(decrease) – explain on page 4.')])
    val_10d = field(context, 'md.source_documents.2025_form_502x.page_2.field_65', type='money', blank='zero')
    val_11b = field(context, 'md.source_documents.2025_form_502x.page_2.field_81', type='money', blank='zero')
    return value(val_10d + val_11b, evidence=[embedded('12. Total Maryland and local income tax'), embedded('(Add Lines 10d and 11b.).'), embedded('B. Net change–increase or'), embedded('(decrease) – explain on page 4.')])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_84', type='money', mode='calculated', provides='total_maryland_and_local_tax_original')
def total_maryland_and_local_tax_original(context):
    ev = [embedded('12. Total Maryland and local income tax'), embedded('(Add Lines 10d and 11b.).'), embedded('A.\u2002As originally reported or as pre\xad'), embedded('viously adjusted (See instructions.)')]
    line_10d = field(context, 'md.source_documents.2025_form_502x.page_2.field_64', type='money')
    line_11b = field(context, 'md.source_documents.2025_form_502x.page_2.field_80', type='money')
    if line_10d is None and line_11b is None:
        return no_value(evidence=[embedded('12. Total Maryland and local income tax'), embedded('(Add Lines 10d and 11b.).'), embedded('A.\u2002As originally reported or as pre\xad'), embedded('viously adjusted (See instructions.)')])
    val_10d = field(context, 'md.source_documents.2025_form_502x.page_2.field_64', type='money', blank='zero')
    val_11b = field(context, 'md.source_documents.2025_form_502x.page_2.field_80', type='money', blank='zero')
    return value(val_10d + val_11b, evidence=[embedded('12. Total Maryland and local income tax'), embedded('(Add Lines 10d and 11b.).'), embedded('A.\u2002As originally reported or as pre\xad'), embedded('viously adjusted (See instructions.)')])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_85', type='money', mode='calculated', provides='total_maryland_and_local_tax_corrected')
def total_maryland_and_local_tax_corrected(context):
    ev = [embedded('12. Total Maryland and local income tax'), embedded('(Add Lines 10d and 11b.).'), embedded('C. Corrected amount.')]
    line_10d = field(context, 'md.source_documents.2025_form_502x.page_2.field_66', type='money')
    line_11b = field(context, 'md.source_documents.2025_form_502x.page_2.field_82', type='money')
    if line_10d is None and line_11b is None:
        return no_value(evidence=[embedded('12. Total Maryland and local income tax'), embedded('(Add Lines 10d and 11b.).'), embedded('C. Corrected amount.')])
    val_10d = field(context, 'md.source_documents.2025_form_502x.page_2.field_66', type='money', blank='zero')
    val_11b = field(context, 'md.source_documents.2025_form_502x.page_2.field_82', type='money', blank='zero')
    return value(val_10d + val_11b, evidence=[embedded('12. Total Maryland and local income tax'), embedded('(Add Lines 10d and 11b.).'), embedded('C. Corrected amount.')])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_86', type='whole_number', mode='user_entry')
def contribution_a_dollars_input(context):
    val = fact(context, 'contribution_a.dollars', type='whole_number', label='Contributions: A. (dollars)')
    if val is None:
        return no_value(evidence=[embedded('13. Contributions:'), embedded('A.')])
    return value(val, evidence=[embedded('13. Contributions:'), embedded('A.')])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_87', type='whole_number', mode='user_entry')
def contribution_a_cents_input(context):
    val = fact(context, 'contribution_a.cents', type='whole_number', label='Contributions: A. (cents)')
    if val is None:
        return no_value(evidence=[embedded('13. Contributions:'), embedded('A.'), embedded('.')])
    return value(val, evidence=[embedded('13. Contributions:'), embedded('A.'), embedded('.')])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_88', type='whole_number', mode='user_entry')
def contribution_b_dollars_input(context):
    val = fact(context, 'contribution_b.dollars', type='whole_number', label='Contributions: B. (dollars)')
    if val is None:
        return no_value(evidence=[embedded('13. Contributions:'), embedded('B.')])
    return value(val, evidence=[embedded('13. Contributions:'), embedded('B.')])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_89', type='whole_number', mode='user_entry')
def contribution_b_cents_input(context):
    val = fact(context, 'contribution_b.cents', type='whole_number', label='Contributions: B. (cents)')
    if val is None:
        return no_value(evidence=[embedded('13. Contributions:'), embedded('B.'), embedded('.')])
    return value(val, evidence=[embedded('13. Contributions:'), embedded('B.'), embedded('.')])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_90', type='whole_number', mode='user_entry')
def contribution_c_dollars_input(context):
    val = fact(context, 'contribution_c.dollars', type='whole_number', label='Contributions: C. (dollars)')
    if val is None:
        return no_value(evidence=[embedded('13. Contributions:'), embedded('C.')])
    return value(val, evidence=[embedded('13. Contributions:'), embedded('C.')])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_91', type='whole_number', mode='user_entry')
def contribution_c_cents_input(context):
    val = fact(context, 'contribution_c.cents', type='whole_number', label='Contributions: C. (cents)')
    if val is None:
        return no_value(evidence=[embedded('13. Contributions:'), embedded('C.'), embedded('.')])
    return value(val, evidence=[embedded('13. Contributions:'), embedded('C.'), embedded('.')])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_92', type='whole_number', mode='user_entry')
def contribution_d_dollars_input(context):
    val = fact(context, 'contribution_d.dollars', type='whole_number', label='Contributions: D. (dollars)')
    if val is None:
        return no_value(evidence=[embedded('13. Contributions:'), embedded('D.')])
    return value(val, evidence=[embedded('13. Contributions:'), embedded('D.')])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_93', type='whole_number', mode='user_entry')
def contribution_d_cents_input(context):
    val = fact(context, 'contribution_d.cents', type='whole_number', label='Contributions: D. (cents)')
    if val is None:
        return no_value(evidence=[embedded('13. Contributions:'), embedded('D.'), embedded('.')])
    return value(val, evidence=[embedded('13. Contributions:'), embedded('D.'), embedded('.')])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_94', type='whole_number', mode='user_entry')
def contribution_e_dollars_input(context):
    val = fact(context, 'contribution_e.dollars', type='whole_number', label='Contributions: E. (dollars)')
    if val is None:
        return no_value(evidence=[embedded('13. Contributions:'), embedded('E.')])
    return value(val, evidence=[embedded('13. Contributions:'), embedded('E.')])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_95', type='whole_number', mode='user_entry')
def contribution_e_cents_input(context):
    val = fact(context, 'contribution_e.cents', type='whole_number', label='Contributions: E. (cents)')
    if val is None:
        return no_value(evidence=[embedded('13. Contributions:'), embedded('E.'), embedded('.')])
    return value(val, evidence=[embedded('13. Contributions:'), embedded('E.'), embedded('.')])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_96', type='money', mode='user_entry')
def total_contributions_original_input(context):
    val = fact(context, 'total_contributions_original', type='money', label='Enter total contributions (See Instruction 8.) - As originally reported or as previously adjusted')
    if val is None:
        return no_value(evidence=[embedded('Enter total contributions (See Instruction 8.) . . . . . 13.'), embedded('A.\u2002As originally reported or as pre\xad'), embedded('viously adjusted (See instructions.)')])
    return value(val, evidence=[embedded('Enter total contributions (See Instruction 8.) . . . . . 13.'), embedded('A.\u2002As originally reported or as pre\xad'), embedded('viously adjusted (See instructions.)')])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_97', type='money', mode='user_entry')
def total_contributions_net_change_input(context):
    val = fact(context, 'total_contributions_net_change', type='money', label='Enter total contributions (See Instruction 8.) - Net change–increase or (decrease)')
    if val is None:
        return no_value(evidence=[embedded('Enter total contributions (See Instruction 8.) . . . . . 13.'), embedded('B. Net change–increase or'), embedded('(decrease) – explain on page 4.')])
    return value(val, evidence=[embedded('Enter total contributions (See Instruction 8.) . . . . . 13.'), embedded('B. Net change–increase or'), embedded('(decrease) – explain on page 4.')])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_98', type='money', mode='calculated', provides='total_contributions_corrected')
def total_contributions_corrected_calc(context):
    ev = [embedded('Enter total contributions (See Instruction 8.) . . . . . 13.'), embedded('C. Corrected amount.'), instruction('md.source_documents.2025_form_502x.section_0019', 'Enter\nthe total of your contributions in the appropriate columns.')]
    a_d = field(context, 'md.source_documents.2025_form_502x.page_2.field_86', type='whole_number')
    a_c = field(context, 'md.source_documents.2025_form_502x.page_2.field_87', type='whole_number')
    b_d = field(context, 'md.source_documents.2025_form_502x.page_2.field_88', type='whole_number')
    b_c = field(context, 'md.source_documents.2025_form_502x.page_2.field_89', type='whole_number')
    c_d = field(context, 'md.source_documents.2025_form_502x.page_2.field_90', type='whole_number')
    c_c = field(context, 'md.source_documents.2025_form_502x.page_2.field_91', type='whole_number')
    d_d = field(context, 'md.source_documents.2025_form_502x.page_2.field_92', type='whole_number')
    d_c = field(context, 'md.source_documents.2025_form_502x.page_2.field_93', type='whole_number')
    e_d = field(context, 'md.source_documents.2025_form_502x.page_2.field_94', type='whole_number')
    e_c = field(context, 'md.source_documents.2025_form_502x.page_2.field_95', type='whole_number')
    has_fund = False
    total = dollars(0)
    if a_d is not None or a_c is not None:
        has_fund = True
        if a_d is not None:
            total = total + dollars(a_d)
        if a_c is not None:
            total = total + cents(a_c)
    if b_d is not None or b_c is not None:
        has_fund = True
        if b_d is not None:
            total = total + dollars(b_d)
        if b_c is not None:
            total = total + cents(b_c)
    if c_d is not None or c_c is not None:
        has_fund = True
        if c_d is not None:
            total = total + dollars(c_d)
        if c_c is not None:
            total = total + cents(c_c)
    if d_d is not None or d_c is not None:
        has_fund = True
        if d_d is not None:
            total = total + dollars(d_d)
        if d_c is not None:
            total = total + cents(d_c)
    if e_d is not None or e_c is not None:
        has_fund = True
        if e_d is not None:
            total = total + dollars(e_d)
        if e_c is not None:
            total = total + cents(e_c)
    if has_fund:
        return value(total, evidence=[embedded('Enter total contributions (See Instruction 8.) . . . . . 13.'), embedded('C. Corrected amount.'), instruction('md.source_documents.2025_form_502x.section_0019', 'Enter\nthe total of your contributions in the appropriate columns.')])
    col_a = field(context, 'md.source_documents.2025_form_502x.page_2.field_96', type='money')
    col_b = field(context, 'md.source_documents.2025_form_502x.page_2.field_97', type='money')
    if col_a is not None or col_b is not None:
        val_a = field(context, 'md.source_documents.2025_form_502x.page_2.field_96', type='money', blank='zero')
        val_b = field(context, 'md.source_documents.2025_form_502x.page_2.field_97', type='money', blank='zero')
        return value(val_a + val_b, evidence=[embedded('Enter total contributions (See Instruction 8.) . . . . . 13.'), embedded('C. Corrected amount.'), instruction('md.source_documents.2025_form_502x.section_0019', 'Enter\nthe total of your contributions in the appropriate columns.')])
    return no_value(evidence=[embedded('Enter total contributions (See Instruction 8.) . . . . . 13.'), embedded('C. Corrected amount.'), instruction('md.source_documents.2025_form_502x.section_0019', 'Enter\nthe total of your contributions in the appropriate columns.')])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_99', type='money', mode='calculated', provides='total_tax_and_contributions_original')
def total_tax_and_contributions_original(context):
    ev = [embedded('14. Total Maryland income tax, local income tax, and'), embedded('contributions (Add Lines 12 and 13.). . . . . . . . 14.'), embedded('A.\u2002As originally reported or as pre\xad'), embedded('viously adjusted (See instructions.)')]
    line_12 = field(context, 'md.source_documents.2025_form_502x.page_2.field_84', type='money')
    line_13 = field(context, 'md.source_documents.2025_form_502x.page_2.field_96', type='money')
    if line_12 is None and line_13 is None:
        return no_value(evidence=[embedded('14. Total Maryland income tax, local income tax, and'), embedded('contributions (Add Lines 12 and 13.). . . . . . . . 14.'), embedded('A.\u2002As originally reported or as pre\xad'), embedded('viously adjusted (See instructions.)')])
    val_12 = field(context, 'md.source_documents.2025_form_502x.page_2.field_84', type='money', blank='zero')
    val_13 = field(context, 'md.source_documents.2025_form_502x.page_2.field_96', type='money', blank='zero')
    return value(val_12 + val_13, evidence=[embedded('14. Total Maryland income tax, local income tax, and'), embedded('contributions (Add Lines 12 and 13.). . . . . . . . 14.'), embedded('A.\u2002As originally reported or as pre\xad'), embedded('viously adjusted (See instructions.)')])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_100', type='money', mode='calculated', provides='total_tax_and_contributions_net_change')
def total_tax_and_contributions_net_change(context):
    ev = [embedded('14. Total Maryland income tax, local income tax, and'), embedded('contributions (Add Lines 12 and 13.). . . . . . . . 14.'), embedded('B. Net change–increase or'), embedded('(decrease) – explain on page 4.')]
    line_12_change = field(context, 'md.source_documents.2025_form_502x.page_2.field_83', type='money')
    line_13_change = field(context, 'md.source_documents.2025_form_502x.page_2.field_97', type='money')
    if line_12_change is None and line_13_change is None:
        return no_value(evidence=[embedded('14. Total Maryland income tax, local income tax, and'), embedded('contributions (Add Lines 12 and 13.). . . . . . . . 14.'), embedded('B. Net change–increase or'), embedded('(decrease) – explain on page 4.')])
    val_12 = field(context, 'md.source_documents.2025_form_502x.page_2.field_83', type='money', blank='zero')
    val_13 = field(context, 'md.source_documents.2025_form_502x.page_2.field_97', type='money', blank='zero')
    return value(val_12 + val_13, evidence=[embedded('14. Total Maryland income tax, local income tax, and'), embedded('contributions (Add Lines 12 and 13.). . . . . . . . 14.'), embedded('B. Net change–increase or'), embedded('(decrease) – explain on page 4.')])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_101', type='money', mode='calculated', provides='total_tax_and_contributions_corrected')
def total_tax_and_contributions_corrected(context):
    ev = [embedded('14. Total Maryland income tax, local income tax, and'), embedded('contributions (Add Lines 12 and 13.). . . . . . . . 14.'), embedded('C. Corrected amount.')]
    line_12_corr = field(context, 'md.source_documents.2025_form_502x.page_2.field_85', type='money')
    line_13_corr = field(context, 'md.source_documents.2025_form_502x.page_2.field_98', type='money')
    if line_12_corr is None and line_13_corr is None:
        return no_value(evidence=[embedded('14. Total Maryland income tax, local income tax, and'), embedded('contributions (Add Lines 12 and 13.). . . . . . . . 14.'), embedded('C. Corrected amount.')])
    val_12 = field(context, 'md.source_documents.2025_form_502x.page_2.field_85', type='money', blank='zero')
    val_13 = field(context, 'md.source_documents.2025_form_502x.page_2.field_98', type='money', blank='zero')
    return value(val_12 + val_13, evidence=[embedded('14. Total Maryland income tax, local income tax, and'), embedded('contributions (Add Lines 12 and 13.). . . . . . . . 14.'), embedded('C. Corrected amount.')])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_102', type='money', mode='user_entry')
def total_maryland_tax_withheld_original(context):
    orig = fact(context, 'total_maryland_tax_withheld_original', type='money', label='Total Maryland tax withheld - As originally reported or as previously adjusted')
    return value(orig, evidence=[embedded('15. Total Maryland tax withheld . . . . . . . . . . . . . . . . . . . . .15.'), embedded('A.\u2002As originally reported or as pre\xad'), embedded('viously adjusted (See instructions.)')])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_103', type='money', mode='user_entry')
def total_maryland_tax_withheld_net_change(context):
    change = fact(context, 'total_maryland_tax_withheld_net_change', type='money', label='Total Maryland tax withheld - Net change–increase or (decrease)')
    return value(change, evidence=[embedded('15. Total Maryland tax withheld . . . . . . . . . . . . . . . . . . . . .15.'), embedded('B. Net change–increase or'), embedded('(decrease) – explain on page 4.')])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_104', type='money', mode='calculated', provides='total_maryland_tax_withheld_corrected')
def total_maryland_tax_withheld_corrected(context):
    ev = [embedded('15. Total Maryland tax withheld . . . . . . . . . . . . . . . . . . . . .15.'), embedded('C. Corrected amount.'), instruction('md.source_documents.2025_form_502x.section_0020', 'Enter the correct amounts on Lines 15 through 20 and attach\nany additional or corrected W-2 statements, photocopies of\ncancelled checks or money orders for estimated account\npayments not credited on your original return.')]
    col_a = field(context, 'md.source_documents.2025_form_502x.page_2.field_102', type='money')
    col_b = field(context, 'md.source_documents.2025_form_502x.page_2.field_103', type='money', blank='zero')
    if col_a is None:
        return no_value(evidence=[embedded('15. Total Maryland tax withheld . . . . . . . . . . . . . . . . . . . . .15.'), embedded('C. Corrected amount.'), instruction('md.source_documents.2025_form_502x.section_0020', 'Enter the correct amounts on Lines 15 through 20 and attach\nany additional or corrected W-2 statements, photocopies of\ncancelled checks or money orders for estimated account\npayments not credited on your original return.')])
    return value(col_a + col_b, evidence=[embedded('15. Total Maryland tax withheld . . . . . . . . . . . . . . . . . . . . .15.'), embedded('C. Corrected amount.'), instruction('md.source_documents.2025_form_502x.section_0020', 'Enter the correct amounts on Lines 15 through 20 and attach\nany additional or corrected W-2 statements, photocopies of\ncancelled checks or money orders for estimated account\npayments not credited on your original return.')])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_105', type='money', mode='user_entry')
def estimated_tax_payments_original(context):
    orig = fact(context, 'estimated_tax_payments_original', type='money', label='2025 estimated tax payments, amount applied from 2024 return, and payment made with an extension request. - As originally reported or as previously adjusted')
    return value(orig, evidence=[embedded('16. 2025 estimated tax payments, amount applied from 2024'), embedded('return, and payment made with an extension request. . . . 16.'), embedded('A.\u2002As originally reported or as pre\xad'), embedded('viously adjusted (See instructions.)')])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_106', type='money', mode='user_entry')
def estimated_tax_payments_net_change(context):
    change = fact(context, 'estimated_tax_payments_net_change', type='money', label='2025 estimated tax payments, amount applied from 2024 return, and payment made with an extension request. - Net change–increase or (decrease)')
    return value(change, evidence=[embedded('16. 2025 estimated tax payments, amount applied from 2024'), embedded('return, and payment made with an extension request. . . . 16.'), embedded('B. Net change–increase or'), embedded('(decrease) – explain on page 4.')])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_107', type='money', mode='calculated', provides='estimated_tax_payments_corrected')
def estimated_tax_payments_corrected(context):
    ev = [embedded('16. 2025 estimated tax payments, amount applied from 2024'), embedded('return, and payment made with an extension request. . . . 16.'), embedded('C. Corrected amount.'), instruction('md.source_documents.2025_form_502x.section_0020', 'Enter the correct amounts on Lines 15 through 20 and attach\nany additional or corrected W-2 statements, photocopies of\ncancelled checks or money orders for estimated account\npayments not credited on your original return.')]
    col_a = field(context, 'md.source_documents.2025_form_502x.page_2.field_105', type='money')
    col_b = field(context, 'md.source_documents.2025_form_502x.page_2.field_106', type='money', blank='zero')
    if col_a is None:
        return no_value(evidence=[embedded('16. 2025 estimated tax payments, amount applied from 2024'), embedded('return, and payment made with an extension request. . . . 16.'), embedded('C. Corrected amount.'), instruction('md.source_documents.2025_form_502x.section_0020', 'Enter the correct amounts on Lines 15 through 20 and attach\nany additional or corrected W-2 statements, photocopies of\ncancelled checks or money orders for estimated account\npayments not credited on your original return.')])
    return value(col_a + col_b, evidence=[embedded('16. 2025 estimated tax payments, amount applied from 2024'), embedded('return, and payment made with an extension request. . . . 16.'), embedded('C. Corrected amount.'), instruction('md.source_documents.2025_form_502x.section_0020', 'Enter the correct amounts on Lines 15 through 20 and attach\nany additional or corrected W-2 statements, photocopies of\ncancelled checks or money orders for estimated account\npayments not credited on your original return.')])

@field_rule(target='md.source_documents.2025_form_502x.page_2.field_108', type='money', mode='calculated', provides='maryland_tax_corrected')
def maryland_tax_corrected_calc(context):
    ev_line = embedded('10. Maryland tax (from Tax Table or Computation Worksheet.). . 10.')
    ev_col = embedded('C. Corrected amount.')
    ev_instr = instruction('md.source_documents.2025_form_502x.section_0016', 'LINE\u200810 – COMPUTING THE TAX. Line 9 will be your\nMaryland taxable income. Use the rate schedule.')
    ev_sched = instruction('md.source_documents.2025_form_502x.section_0014', '2025 Tax Rate Schedules')
    ev = [ev_line, ev_col, ev_instr, ev_sched]
    income = field(context, 'md.source_documents.2025_form_502x.page_2.field_42', type='money')
    if income is None:
        return no_value(evidence=[ev_line, ev_col, ev_instr, ev_sched])
    if income <= dollars(0):
        return value(dollars(0), evidence=[ev_line, ev_col, ev_instr, ev_sched])
    status = choice(context, 'amended_filing_status', label='Amended filing status', options={'dependent_taxpayer': 'Dependent taxpayer', 'head_of_household': 'Head of household', 'married_filing_jointly': 'Married filing joint return or spouse had no income', 'married_filing_separately': 'Married filing separately', 'qualifying_surviving_spouse': 'Qualifying Surviving Spouse with dependent child', 'single': 'Single'})
    if status is None:
        status = choice(context, 'original_filing_status', label='Original filing status', options={'dependent_taxpayer': 'Dependent taxpayer', 'head_of_household': 'Head of household', 'married_filing_jointly': 'Married filing joint return or spouse had no income', 'married_filing_separately': 'Married filing separately', 'qualifying_surviving_spouse': 'Qualifying Surviving Spouse with dependent child', 'single': 'Single'})
    if status is None:
        status = choice(context, 'filing_status', label='Filing status', options={'dependent_taxpayer': 'Dependent taxpayer', 'head_of_household': 'Head of household', 'married_filing_jointly': 'Married filing jointly', 'married_filing_separately': 'Married filing separately', 'qualifying_surviving_spouse': 'Qualifying surviving spouse', 'single': 'Single'})
    if status is None:
        return no_value(evidence=[ev_line, ev_col, ev_instr, ev_sched])
    if status == 'dependent_taxpayer':
        lookup_status = 'dependent'
    elif status == 'head_of_household':
        lookup_status = 'head_of_household'
    elif status == 'married_filing_jointly':
        lookup_status = 'married_filing_jointly'
    elif status == 'married_filing_separately':
        lookup_status = 'married_filing_separately'
    elif status == 'qualifying_surviving_spouse':
        lookup_status = 'qualifying_surviving_spouse'
    else:
        lookup_status = 'single'
    base_tax = lookup(context, 'md.form502x.tax_rate_schedules', keys=[lookup_status, income], type='money', column='base_tax')
    rate = lookup(context, 'md.form502x.tax_rate_schedules', keys=[lookup_status, income], type='rate', column='rate')
    excess_over = lookup(context, 'md.form502x.tax_rate_schedules', keys=[lookup_status, income], type='money', column='excess_over')
    if base_tax is None or rate is None or excess_over is None:
        return no_value(evidence=[ev_line, ev_col, ev_instr, ev_sched])
    tax = base_tax + round_dollars((income - excess_over) * rate)
    return value(tax, evidence=[ev_line, ev_col, ev_instr, ev_sched])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_1', type='text', mode='user_entry')
def page_3_name_input(context):
    name = fact(context, 'taxpayer_name', type='text', label='Name')
    return value(name, evidence=[embedded('Name')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_2', type='text', mode='user_entry')
def page_3_ssn_input(context):
    ssn = fact(context, 'taxpayer_ssn', type='text', label='Your Social Security Number')
    return value(ssn, evidence=[embedded('SSN')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_3', type='money', mode='user_entry')
def amount_withheld_on_form_mw506nrs_original(context):
    orig = fact(context, 'amount_withheld_on_form_mw506nrs_original', type='money', label='Amount withheld on Form MW506NRS - As originally reported or as previously adjusted')
    return value(orig, evidence=[embedded('17. Amount withheld on Form MW506NRS . . . . . . . . 17.')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_4', type='money', mode='user_entry')
def amount_withheld_on_form_mw506nrs_net_change(context):
    change = fact(context, 'amount_withheld_on_form_mw506nrs_net_change', type='money', label='Amount withheld on Form MW506NRS - Net change–increase or (decrease)')
    return value(change, evidence=[embedded('17. Amount withheld on Form MW506NRS . . . . . . . . 17.')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_5', type='money', mode='calculated', provides='amount_withheld_on_form_mw506nrs_corrected')
def amount_withheld_on_form_mw506nrs_corrected(context):
    ev = [embedded('17. Amount withheld on Form MW506NRS . . . . . . . . 17.'), embedded('C. Corrected amount.'), instruction('md.source_documents.2025_form_502x.section_0020', 'Enter the correct amounts on Lines 15 through 20 and attach\nany additional or corrected W-2 statements, photocopies of\ncancelled checks or money orders for estimated account\npayments not credited on your original return.')]
    col_a = field(context, 'md.source_documents.2025_form_502x.page_3.field_3', type='money')
    col_b = field(context, 'md.source_documents.2025_form_502x.page_3.field_4', type='money', blank='zero')
    if col_a is None:
        return no_value(evidence=[embedded('17. Amount withheld on Form MW506NRS . . . . . . . . 17.'), embedded('C. Corrected amount.'), instruction('md.source_documents.2025_form_502x.section_0020', 'Enter the correct amounts on Lines 15 through 20 and attach\nany additional or corrected W-2 statements, photocopies of\ncancelled checks or money orders for estimated account\npayments not credited on your original return.')])
    return value(col_a + col_b, evidence=[embedded('17. Amount withheld on Form MW506NRS . . . . . . . . 17.'), embedded('C. Corrected amount.'), instruction('md.source_documents.2025_form_502x.section_0020', 'Enter the correct amounts on Lines 15 through 20 and attach\nany additional or corrected W-2 statements, photocopies of\ncancelled checks or money orders for estimated account\npayments not credited on your original return.')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_6', type='money', mode='user_entry')
def refundable_earned_income_credit_original(context):
    orig = fact(context, 'refundable_earned_income_credit_original', type='money', label='Refundable earned income credit - As originally reported or as previously adjusted')
    return value(orig, evidence=[embedded('18. Refundable earned income credit. . . . . . . . . . 18.')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_7', type='money', mode='user_entry')
def refundable_earned_income_credit_net_change(context):
    change = fact(context, 'refundable_earned_income_credit_net_change', type='money', label='Refundable earned income credit - Net change–increase or (decrease)')
    return value(change, evidence=[embedded('18. Refundable earned income credit. . . . . . . . . . 18.')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_8', type='money', mode='calculated', provides='refundable_earned_income_credit_corrected')
def refundable_earned_income_credit_corrected(context):
    ev = [embedded('18. Refundable earned income credit. . . . . . . . . . 18.'), embedded('C. Corrected amount.'), instruction('md.source_documents.2025_form_502x.section_0020', 'Enter the correct amounts on Lines 15 through 20 and attach\nany additional or corrected W-2 statements, photocopies of\ncancelled checks or money orders for estimated account\npayments not credited on your original return.')]
    col_a = field(context, 'md.source_documents.2025_form_502x.page_3.field_6', type='money')
    col_b = field(context, 'md.source_documents.2025_form_502x.page_3.field_7', type='money', blank='zero')
    if col_a is None:
        return no_value(evidence=[embedded('18. Refundable earned income credit. . . . . . . . . . 18.'), embedded('C. Corrected amount.'), instruction('md.source_documents.2025_form_502x.section_0020', 'Enter the correct amounts on Lines 15 through 20 and attach\nany additional or corrected W-2 statements, photocopies of\ncancelled checks or money orders for estimated account\npayments not credited on your original return.')])
    return value(col_a + col_b, evidence=[embedded('18. Refundable earned income credit. . . . . . . . . . 18.'), embedded('C. Corrected amount.'), instruction('md.source_documents.2025_form_502x.section_0020', 'Enter the correct amounts on Lines 15 through 20 and attach\nany additional or corrected W-2 statements, photocopies of\ncancelled checks or money orders for estimated account\npayments not credited on your original return.')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_9', type='money', mode='user_entry')
def nonresident_tax_paid_by_pass_through_entities_original(context):
    orig = fact(context, 'nonresident_tax_paid_by_pass_through_entities_original', type='money', label='Nonresident tax paid by pass-through entities - As originally reported or as previously adjusted')
    return value(orig, evidence=[embedded('19. Nonresident tax paid by pass-through entities. . . . . 19.'), embedded('A. As originally reported\nor as previously adjusted')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_10', type='money', mode='user_entry')
def nonresident_tax_paid_by_pass_through_entities_net_change(context):
    change = fact(context, 'nonresident_tax_paid_by_pass_through_entities_net_change', type='money', label='Nonresident tax paid by pass-through entities - Net change–increase or (decrease)')
    return value(change, evidence=[embedded('19. Nonresident tax paid by pass-through entities. . . . . 19.'), embedded('B. Net increase or\n(decrease).')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_11', type='money', mode='calculated', provides='nonresident_tax_paid_by_pass_through_entities_corrected')
def nonresident_tax_paid_by_pass_through_entities_corrected(context):
    ev = [embedded('19. Nonresident tax paid by pass-through entities. . . . . 19.'), embedded('C. Corrected amount.'), instruction('md.source_documents.2025_form_502x.section_0020', 'Enter the correct amounts on Lines 15 through 20 and attach\nany additional or corrected W-2 statements, photocopies of\ncancelled checks or money orders for estimated account\npayments not credited on your original return.')]
    col_a = field(context, 'md.source_documents.2025_form_502x.page_3.field_9', type='money')
    col_b = field(context, 'md.source_documents.2025_form_502x.page_3.field_10', type='money', blank='zero')
    if col_a is None:
        return no_value(evidence=[embedded('19. Nonresident tax paid by pass-through entities. . . . . 19.'), embedded('C. Corrected amount.'), instruction('md.source_documents.2025_form_502x.section_0020', 'Enter the correct amounts on Lines 15 through 20 and attach\nany additional or corrected W-2 statements, photocopies of\ncancelled checks or money orders for estimated account\npayments not credited on your original return.')])
    return value(col_a + col_b, evidence=[embedded('19. Nonresident tax paid by pass-through entities. . . . . 19.'), embedded('C. Corrected amount.'), instruction('md.source_documents.2025_form_502x.section_0020', 'Enter the correct amounts on Lines 15 through 20 and attach\nany additional or corrected W-2 statements, photocopies of\ncancelled checks or money orders for estimated account\npayments not credited on your original return.')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_12', type='money', mode='user_entry')
def refundable_income_tax_credits_original(context):
    orig = fact(context, 'refundable_income_tax_credits_original', type='money', label='Refundable income tax credits (Attach Form 502CR and/or 502S.) - As originally reported or as previously adjusted')
    return value(orig, evidence=[embedded('20. Refundable income tax credits (Attach Form 502CR'), embedded('and/or 502S.). . . . . . . . . . . . . . . . . . . . . . . . . . . . .20.'), embedded('A. As originally reported\nor as previously adjusted')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_13', type='money', mode='user_entry')
def refundable_income_tax_credits_net_change(context):
    change = fact(context, 'refundable_income_tax_credits_net_change', type='money', label='Refundable income tax credits (Attach Form 502CR and/or 502S.) - Net change–increase or (decrease)')
    return value(change, evidence=[embedded('20. Refundable income tax credits (Attach Form 502CR'), embedded('and/or 502S.). . . . . . . . . . . . . . . . . . . . . . . . . . . . .20.'), embedded('B. Net increase or\n(decrease).')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_14', type='money', mode='calculated', provides='refundable_income_tax_credits_corrected')
def refundable_income_tax_credits_corrected(context):
    ev = [embedded('20. Refundable income tax credits (Attach Form 502CR'), embedded('and/or 502S.). . . . . . . . . . . . . . . . . . . . . . . . . . . . .20.'), embedded('C. Corrected amount.'), instruction('md.source_documents.2025_form_502x.section_0020', 'Refundable Income Tax Credits. Enter the total of your\nrefundable income tax credits on Line 20. You must attach\nForm 502CR.'), instruction('md.source_documents.2025_form_502x.section_0020', 'Enter the correct amounts on Lines 15 through 20 and attach\nany additional or corrected W-2 statements, photocopies of\ncancelled checks or money orders for estimated account\npayments not credited on your original return.')]
    col_a = field(context, 'md.source_documents.2025_form_502x.page_3.field_12', type='money')
    col_b = field(context, 'md.source_documents.2025_form_502x.page_3.field_13', type='money', blank='zero')
    if col_a is not None:
        return value(col_a + col_b, evidence=[embedded('20. Refundable income tax credits (Attach Form 502CR'), embedded('and/or 502S.). . . . . . . . . . . . . . . . . . . . . . . . . . . . .20.'), embedded('C. Corrected amount.'), instruction('md.source_documents.2025_form_502x.section_0020', 'Refundable Income Tax Credits. Enter the total of your\nrefundable income tax credits on Line 20. You must attach\nForm 502CR.'), instruction('md.source_documents.2025_form_502x.section_0020', 'Enter the correct amounts on Lines 15 through 20 and attach\nany additional or corrected W-2 statements, photocopies of\ncancelled checks or money orders for estimated account\npayments not credited on your original return.')])
    part_cc = semantic_value(context, 'part_cc_total_refundable_credits', type='money')
    if part_cc is not None:
        return value(part_cc, evidence=[embedded('20. Refundable income tax credits (Attach Form 502CR'), embedded('and/or 502S.). . . . . . . . . . . . . . . . . . . . . . . . . . . . .20.'), embedded('C. Corrected amount.'), instruction('md.source_documents.2025_form_502x.section_0020', 'Refundable Income Tax Credits. Enter the total of your\nrefundable income tax credits on Line 20. You must attach\nForm 502CR.'), instruction('md.source_documents.2025_form_502x.section_0020', 'Enter the correct amounts on Lines 15 through 20 and attach\nany additional or corrected W-2 statements, photocopies of\ncancelled checks or money orders for estimated account\npayments not credited on your original return.')])
    return no_value(evidence=[embedded('20. Refundable income tax credits (Attach Form 502CR'), embedded('and/or 502S.). . . . . . . . . . . . . . . . . . . . . . . . . . . . .20.'), embedded('C. Corrected amount.'), instruction('md.source_documents.2025_form_502x.section_0020', 'Refundable Income Tax Credits. Enter the total of your\nrefundable income tax credits on Line 20. You must attach\nForm 502CR.'), instruction('md.source_documents.2025_form_502x.section_0020', 'Enter the correct amounts on Lines 15 through 20 and attach\nany additional or corrected W-2 statements, photocopies of\ncancelled checks or money orders for estimated account\npayments not credited on your original return.')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_15', type='money', mode='calculated', provides='total_payments_and_credits_original')
def total_payments_and_credits_original(context):
    ev = [embedded('21. Total payments and credits (Add lines 15 through 20.). . .21.'), embedded('A. As originally reported\nor as previously adjusted')]
    l15 = field(context, 'md.source_documents.2025_form_502x.page_2.field_102', type='money')
    l16 = field(context, 'md.source_documents.2025_form_502x.page_2.field_105', type='money')
    l17 = field(context, 'md.source_documents.2025_form_502x.page_3.field_3', type='money')
    l18 = field(context, 'md.source_documents.2025_form_502x.page_3.field_6', type='money')
    l19 = field(context, 'md.source_documents.2025_form_502x.page_3.field_9', type='money')
    l20 = field(context, 'md.source_documents.2025_form_502x.page_3.field_12', type='money')
    if l15 is None and l16 is None and (l17 is None) and (l18 is None) and (l19 is None) and (l20 is None):
        return no_value(evidence=[embedded('21. Total payments and credits (Add lines 15 through 20.). . .21.'), embedded('A. As originally reported\nor as previously adjusted')])
    v15 = field(context, 'md.source_documents.2025_form_502x.page_2.field_102', type='money', blank='zero')
    v16 = field(context, 'md.source_documents.2025_form_502x.page_2.field_105', type='money', blank='zero')
    v17 = field(context, 'md.source_documents.2025_form_502x.page_3.field_3', type='money', blank='zero')
    v18 = field(context, 'md.source_documents.2025_form_502x.page_3.field_6', type='money', blank='zero')
    v19 = field(context, 'md.source_documents.2025_form_502x.page_3.field_9', type='money', blank='zero')
    v20 = field(context, 'md.source_documents.2025_form_502x.page_3.field_12', type='money', blank='zero')
    return value(v15 + v16 + v17 + v18 + v19 + v20, evidence=[embedded('21. Total payments and credits (Add lines 15 through 20.). . .21.'), embedded('A. As originally reported\nor as previously adjusted')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_16', type='money', mode='calculated', provides='total_payments_and_credits_net_change')
def total_payments_and_credits_net_change(context):
    ev = [embedded('21. Total payments and credits (Add lines 15 through 20.). . .21.'), embedded('B. Net increase or\n(decrease).')]
    l15 = field(context, 'md.source_documents.2025_form_502x.page_2.field_103', type='money')
    l16 = field(context, 'md.source_documents.2025_form_502x.page_2.field_106', type='money')
    l17 = field(context, 'md.source_documents.2025_form_502x.page_3.field_4', type='money')
    l18 = field(context, 'md.source_documents.2025_form_502x.page_3.field_7', type='money')
    l19 = field(context, 'md.source_documents.2025_form_502x.page_3.field_10', type='money')
    l20 = field(context, 'md.source_documents.2025_form_502x.page_3.field_13', type='money')
    if l15 is None and l16 is None and (l17 is None) and (l18 is None) and (l19 is None) and (l20 is None):
        return no_value(evidence=[embedded('21. Total payments and credits (Add lines 15 through 20.). . .21.'), embedded('B. Net increase or\n(decrease).')])
    v15 = field(context, 'md.source_documents.2025_form_502x.page_2.field_103', type='money', blank='zero')
    v16 = field(context, 'md.source_documents.2025_form_502x.page_2.field_106', type='money', blank='zero')
    v17 = field(context, 'md.source_documents.2025_form_502x.page_3.field_4', type='money', blank='zero')
    v18 = field(context, 'md.source_documents.2025_form_502x.page_3.field_7', type='money', blank='zero')
    v19 = field(context, 'md.source_documents.2025_form_502x.page_3.field_10', type='money', blank='zero')
    v20 = field(context, 'md.source_documents.2025_form_502x.page_3.field_13', type='money', blank='zero')
    return value(v15 + v16 + v17 + v18 + v19 + v20, evidence=[embedded('21. Total payments and credits (Add lines 15 through 20.). . .21.'), embedded('B. Net increase or\n(decrease).')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_17', type='money', mode='calculated', provides='total_payments_and_credits_corrected')
def total_payments_and_credits_corrected(context):
    ev = [embedded('21. Total payments and credits (Add lines 15 through 20.). . .21.'), embedded('C. Corrected amount.')]
    l15 = field(context, 'md.source_documents.2025_form_502x.page_2.field_104', type='money')
    l16 = field(context, 'md.source_documents.2025_form_502x.page_2.field_107', type='money')
    l17 = field(context, 'md.source_documents.2025_form_502x.page_3.field_5', type='money')
    l18 = field(context, 'md.source_documents.2025_form_502x.page_3.field_8', type='money')
    l19 = field(context, 'md.source_documents.2025_form_502x.page_3.field_11', type='money')
    l20 = field(context, 'md.source_documents.2025_form_502x.page_3.field_14', type='money')
    if l15 is None and l16 is None and (l17 is None) and (l18 is None) and (l19 is None) and (l20 is None):
        return no_value(evidence=[embedded('21. Total payments and credits (Add lines 15 through 20.). . .21.'), embedded('C. Corrected amount.')])
    v15 = field(context, 'md.source_documents.2025_form_502x.page_2.field_104', type='money', blank='zero')
    v16 = field(context, 'md.source_documents.2025_form_502x.page_2.field_107', type='money', blank='zero')
    v17 = field(context, 'md.source_documents.2025_form_502x.page_3.field_5', type='money', blank='zero')
    v18 = field(context, 'md.source_documents.2025_form_502x.page_3.field_8', type='money', blank='zero')
    v19 = field(context, 'md.source_documents.2025_form_502x.page_3.field_11', type='money', blank='zero')
    v20 = field(context, 'md.source_documents.2025_form_502x.page_3.field_14', type='money', blank='zero')
    return value(v15 + v16 + v17 + v18 + v19 + v20, evidence=[embedded('21. Total payments and credits (Add lines 15 through 20.). . .21.'), embedded('C. Corrected amount.')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_18', type='money', mode='calculated', provides='balance_due_if_line_14_is_more_than_line_21')
def balance_due_if_line_14_is_more_than_line_21(context):
    ev = [embedded('22. Balance due (if Line 14 is more than Line 21). . . . . . . . . . . . . . . . . . . . . . . . ►\n22.'), instruction('md.source_documents.2025_form_502x.section_0021', 'Calculate the balance due or overpayment by subtracting\nthe total on Line 21 from the amount on Line 14 and\nenter the result on either Line 22 or Line 23.')]
    line_14 = field(context, 'md.source_documents.2025_form_502x.page_2.field_101', type='money')
    if line_14 is None:
        return no_value(evidence=[embedded('22. Balance due (if Line 14 is more than Line 21). . . . . . . . . . . . . . . . . . . . . . . . ►\n22.'), instruction('md.source_documents.2025_form_502x.section_0021', 'Calculate the balance due or overpayment by subtracting\nthe total on Line 21 from the amount on Line 14 and\nenter the result on either Line 22 or Line 23.')])
    line_21 = field(context, 'md.source_documents.2025_form_502x.page_3.field_17', type='money', blank='zero')
    if line_14 > line_21:
        return value(line_14 - line_21, evidence=[embedded('22. Balance due (if Line 14 is more than Line 21). . . . . . . . . . . . . . . . . . . . . . . . ►\n22.'), instruction('md.source_documents.2025_form_502x.section_0021', 'Calculate the balance due or overpayment by subtracting\nthe total on Line 21 from the amount on Line 14 and\nenter the result on either Line 22 or Line 23.')])
    return no_value(evidence=[embedded('22. Balance due (if Line 14 is more than Line 21). . . . . . . . . . . . . . . . . . . . . . . . ►\n22.'), instruction('md.source_documents.2025_form_502x.section_0021', 'Calculate the balance due or overpayment by subtracting\nthe total on Line 21 from the amount on Line 14 and\nenter the result on either Line 22 or Line 23.')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_19', type='money', mode='calculated', provides='overpayment_if_line_14_is_less_than_line_21')
def overpayment_if_line_14_is_less_than_line_21(context):
    ev = [embedded('23. Overpayment (if Line 14 is less than Line 21). . . . . . . . . . . . . . . . . . . . . . . . . . . . . 23.'), instruction('md.source_documents.2025_form_502x.section_0021', 'Calculate the balance due or overpayment by subtracting\nthe total on Line 21 from the amount on Line 14 and\nenter the result on either Line 22 or Line 23.')]
    line_14 = field(context, 'md.source_documents.2025_form_502x.page_2.field_101', type='money')
    line_21 = field(context, 'md.source_documents.2025_form_502x.page_3.field_17', type='money')
    if line_14 is None or line_21 is None:
        return no_value(evidence=[embedded('23. Overpayment (if Line 14 is less than Line 21). . . . . . . . . . . . . . . . . . . . . . . . . . . . . 23.'), instruction('md.source_documents.2025_form_502x.section_0021', 'Calculate the balance due or overpayment by subtracting\nthe total on Line 21 from the amount on Line 14 and\nenter the result on either Line 22 or Line 23.')])
    if line_14 < line_21:
        return value(line_21 - line_14, evidence=[embedded('23. Overpayment (if Line 14 is less than Line 21). . . . . . . . . . . . . . . . . . . . . . . . . . . . . 23.'), instruction('md.source_documents.2025_form_502x.section_0021', 'Calculate the balance due or overpayment by subtracting\nthe total on Line 21 from the amount on Line 14 and\nenter the result on either Line 22 or Line 23.')])
    return no_value(evidence=[embedded('23. Overpayment (if Line 14 is less than Line 21). . . . . . . . . . . . . . . . . . . . . . . . . . . . . 23.'), instruction('md.source_documents.2025_form_502x.section_0021', 'Calculate the balance due or overpayment by subtracting\nthe total on Line 21 from the amount on Line 14 and\nenter the result on either Line 22 or Line 23.')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_20', type='money', mode='user_entry')
def tax_paid_with_original_return_and_additional_tax_paid(context):
    val = fact(context, 'tax_paid_with_original_return_and_additional_tax_paid', type='money', label='Tax paid with original return, plus additional tax paid after it was filed (Do not include any interest or penalty.).')
    if val is None:
        return no_value(evidence=[embedded('24. Tax paid with original return, plus additional tax paid after it was filed (Do not include any interest or penalty.). 24.')])
    return value(val, evidence=[embedded('24. Tax paid with original return, plus additional tax paid after it was filed (Do not include any interest or penalty.). 24.')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_21', type='money', mode='user_entry')
def prior_overpayment(context):
    val = fact(context, 'prior_overpayment', type='money', label='Prior overpayment (Total all refunds previously issued.).')
    if val is None:
        return no_value(evidence=[embedded('25. Prior overpayment (Total all refunds previously issued.). . . . . . . . . . . . . . . . . . . . . . 25.')])
    return value(val, evidence=[embedded('25. Prior overpayment (Total all refunds previously issued.). . . . . . . . . . . . . . . . . . . . . . 25.')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_22', type='money', mode='calculated', provides='refund')
def refund_calc(context):
    ev_1 = embedded('26. REFUND (If Line 22 is less than 24, subtract Line 22 from 24.) (If Line 25 is less than 23,')
    ev_2 = embedded('subtract Line 25 from 23.) .(Add Lines 23 and 24.) (See Instruction 10.). . . . . . . . . . . REFUND ► 26.')
    ev_3 = instruction('md.source_documents.2025_form_502x.section_0021', '• and Line 22 is less than Line 24, you are due a refund. Enter\nthe difference on Line 26.')
    ev_4 = instruction('md.source_documents.2025_form_502x.section_0021', '• and Line 23 is more than Line 25, you are due an additional\nrefund. Enter the difference on Line 26.')
    ev_5 = instruction('md.source_documents.2025_form_502x.section_0021', '• and there is also an amount on Line 24, you are due an\nadditional refund. Add the two together and enter on Line 26.')
    ev = [ev_1, ev_2, ev_3, ev_4, ev_5]
    line_14 = field(context, 'md.source_documents.2025_form_502x.page_2.field_101', type='money')
    line_21 = field(context, 'md.source_documents.2025_form_502x.page_3.field_17', type='money')
    if line_14 is None or line_21 is None:
        return no_value(evidence=[ev_1, ev_2, ev_3, ev_4, ev_5])
    line_22 = field(context, 'md.source_documents.2025_form_502x.page_3.field_18', type='money')
    line_23 = field(context, 'md.source_documents.2025_form_502x.page_3.field_19', type='money')
    line_24 = field(context, 'md.source_documents.2025_form_502x.page_3.field_20', type='money', blank='zero')
    line_25 = field(context, 'md.source_documents.2025_form_502x.page_3.field_21', type='money', blank='zero')
    if line_22 is not None:
        if line_24 > line_22 + line_25:
            return value(line_24 - line_22 - line_25, evidence=[ev_1, ev_2, ev_3, ev_4, ev_5])
        return no_value(evidence=[ev_1, ev_2, ev_3, ev_4, ev_5])
    if line_23 is not None:
        if line_23 + line_24 > line_25:
            return value(line_23 + line_24 - line_25, evidence=[ev_1, ev_2, ev_3, ev_4, ev_5])
        return no_value(evidence=[ev_1, ev_2, ev_3, ev_4, ev_5])
    if line_24 > line_25:
        return value(line_24 - line_25, evidence=[ev_1, ev_2, ev_3, ev_4, ev_5])
    return no_value(evidence=[ev_1, ev_2, ev_3, ev_4, ev_5])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_23', type='money', mode='calculated', provides='net_balance_due')
def net_balance_due_calc(context):
    ev_1 = embedded('27. BALANCE DUE\u2008(If Line 22 is more than 24, subtract Line 24 from 22.) (Add Line 22 to 25.)')
    ev_2 = embedded('(If Line 23 is less than 25, .subtract Line 23 from 25.) (See Instruction 10.) . . . . . . . . . . . . . . 27.')
    ev_3 = instruction('md.source_documents.2025_form_502x.section_0021', '• and Line 22 is more than Line 24, you owe additional tax.\nEnter the difference on Line 27 and compute the interest\ndue using the interest rates in Instruction 11.')
    ev_4 = instruction('md.source_documents.2025_form_502x.section_0021', '• and there is also an amount on Line 25, you owe additional\ntax. Add the two together and enter the total on Line 27.\nCompute the interest due. See Instruction 11.')
    ev_5 = instruction('md.source_documents.2025_form_502x.section_0021', '• and Line 23 is less than Line 25, you owe additional tax.\nEnter the difference on Line 27 and compute the interest due\nusing the interest rates in Instruction 11.')
    ev = [ev_1, ev_2, ev_3, ev_4, ev_5]
    line_14 = field(context, 'md.source_documents.2025_form_502x.page_2.field_101', type='money')
    line_21 = field(context, 'md.source_documents.2025_form_502x.page_3.field_17', type='money')
    if line_14 is None or line_21 is None:
        return no_value(evidence=[ev_1, ev_2, ev_3, ev_4, ev_5])
    line_22 = field(context, 'md.source_documents.2025_form_502x.page_3.field_18', type='money')
    line_23 = field(context, 'md.source_documents.2025_form_502x.page_3.field_19', type='money')
    line_24 = field(context, 'md.source_documents.2025_form_502x.page_3.field_20', type='money', blank='zero')
    line_25 = field(context, 'md.source_documents.2025_form_502x.page_3.field_21', type='money', blank='zero')
    if line_22 is not None:
        if line_22 + line_25 > line_24:
            return value(line_22 + line_25 - line_24, evidence=[ev_1, ev_2, ev_3, ev_4, ev_5])
        return no_value(evidence=[ev_1, ev_2, ev_3, ev_4, ev_5])
    if line_23 is not None:
        if line_25 > line_23 + line_24:
            return value(line_25 - line_23 - line_24, evidence=[ev_1, ev_2, ev_3, ev_4, ev_5])
        return no_value(evidence=[ev_1, ev_2, ev_3, ev_4, ev_5])
    if line_25 > line_24:
        return value(line_25 - line_24, evidence=[ev_1, ev_2, ev_3, ev_4, ev_5])
    return no_value(evidence=[ev_1, ev_2, ev_3, ev_4, ev_5])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_24', type='money', mode='calculated', provides='interest_and_penalty_charges')
def interest_and_penalty_charges_calc(context):
    ev_line = embedded('28. Interest and/or penalty charges on tax due and/or from Form 502UP (See Instruction 11.) . . . . . . . . ► 28.')
    ev_instr = instruction('md.source_documents.2025_form_502x.section_0022', 'Enter any interest due on Line 28 of\nForm 502X.')
    ev = [ev_line, ev_instr]
    up_interest = semantic_value(context, 'md.form502up.total_interest', type='money')
    if up_interest is None or up_interest <= dollars(0):
        return no_value(evidence=[ev_line, ev_instr])
    return value(up_interest, evidence=[ev_line, ev_instr])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_25', type='money', mode='calculated', provides='amended_total_amount_due')
def amended_total_amount_due(context):
    ev = [embedded('29. TOTAL\u2008AMOUNT\u2008DUE\u2008(Add Lines 27, 28, and 28a.). . . . . . . . PAY IN FULL WITH THIS RETURN ► 29.')]
    line_27 = field(context, 'md.source_documents.2025_form_502x.page_3.field_23', type='money')
    line_28 = field(context, 'md.source_documents.2025_form_502x.page_3.field_24', type='money')
    line_28a = field(context, 'md.source_documents.2025_form_502x.page_3.field_78', type='money')
    if line_27 is None and line_28 is None and (line_28a is None):
        return no_value(evidence=[embedded('29. TOTAL\u2008AMOUNT\u2008DUE\u2008(Add Lines 27, 28, and 28a.). . . . . . . . PAY IN FULL WITH THIS RETURN ► 29.')])
    val_27 = field(context, 'md.source_documents.2025_form_502x.page_3.field_23', type='money', blank='zero')
    val_28 = field(context, 'md.source_documents.2025_form_502x.page_3.field_24', type='money', blank='zero')
    val_28a = field(context, 'md.source_documents.2025_form_502x.page_3.field_78', type='money', blank='zero')
    total = val_27 + val_28 + val_28a
    if total > dollars(0):
        return value(total, evidence=[embedded('29. TOTAL\u2008AMOUNT\u2008DUE\u2008(Add Lines 27, 28, and 28a.). . . . . . . . PAY IN FULL WITH THIS RETURN ► 29.')])
    return no_value(evidence=[embedded('29. TOTAL\u2008AMOUNT\u2008DUE\u2008(Add Lines 27, 28, and 28a.). . . . . . . . PAY IN FULL WITH THIS RETURN ► 29.')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_26', type='boolean', mode='user_entry')
def no_changes_to_original_maryland_return_income_input(context):
    no_changes = fact(context, 'no_changes_to_original_maryland_return_income', type='boolean', label='If there are no changes to the amounts claimed on your original Maryland return, check here and complete Column A and Line 17 of Column C.')
    return value(no_changes, evidence=[embedded('are no changes to the amounts claimed on your original Maryland return, check here'), embedded('and complete Column A and Line 17 of Column C.')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_27', type='money', mode='user_entry')
def wages_salaries_tips_original_input(context):
    orig = fact(context, 'wages_salaries_tips_original', type='money', label='Wages, salaries, tips, etc. - As originally reported or as previously adjusted')
    return value(orig, evidence=[embedded('1. Wages, salaries, tips, etc. . . . . . . . . . . . . 1.'), embedded('A. As originally reported'), embedded('or as previously adjusted')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_28', type='money', mode='user_entry')
def wages_salaries_tips_net_change_input(context):
    change = fact(context, 'wages_salaries_tips_net_change', type='money', label='Wages, salaries, tips, etc. - Net increase or (decrease)')
    return value(change, evidence=[embedded('1. Wages, salaries, tips, etc. . . . . . . . . . . . . 1.'), embedded('B. Net increase or'), embedded('(decrease).')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_29', type='money', mode='calculated', provides='wages_salaries_tips_corrected')
def wages_salaries_tips_corrected(context):
    no_changes = field(context, 'md.source_documents.2025_form_502x.page_3.field_26', type='boolean')
    if no_changes:
        return no_value(evidence=[embedded('are no changes to the amounts claimed on your original Maryland return, check here'), instruction('md.source_documents.2025_form_502x.section_0013', 'If you are not making\nany changes to your income as previously reported, complete\nColumn A only and enter the total on Line 17 of Column C.')])
    ev = [embedded('1. Wages, salaries, tips, etc. . . . . . . . . . . . . 1.'), embedded('C. Corrected amount.'), instruction('md.source_documents.2025_form_502x.section_0013', 'Enter your original or previously adjusted amounts of income in\nColumn A. Enter any increase (or decrease) in Column B and\nenter the corrected amounts in Column C.')]
    col_a = field(context, 'md.source_documents.2025_form_502x.page_3.field_27', type='money')
    col_b = field(context, 'md.source_documents.2025_form_502x.page_3.field_28', type='money', blank='zero')
    if col_a is None:
        return no_value(evidence=[embedded('1. Wages, salaries, tips, etc. . . . . . . . . . . . . 1.'), embedded('C. Corrected amount.'), instruction('md.source_documents.2025_form_502x.section_0013', 'Enter your original or previously adjusted amounts of income in\nColumn A. Enter any increase (or decrease) in Column B and\nenter the corrected amounts in Column C.')])
    return value(col_a + col_b, evidence=[embedded('1. Wages, salaries, tips, etc. . . . . . . . . . . . . 1.'), embedded('C. Corrected amount.'), instruction('md.source_documents.2025_form_502x.section_0013', 'Enter your original or previously adjusted amounts of income in\nColumn A. Enter any increase (or decrease) in Column B and\nenter the corrected amounts in Column C.')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_30', type='money', mode='user_entry')
def taxable_interest_income_original_input(context):
    orig = fact(context, 'taxable_interest_income_original', type='money', label='Taxable interest income - As originally reported or as previously adjusted')
    return value(orig, evidence=[embedded('2. Taxable interest income . . . . . . . . . . . . 2.'), embedded('A. As originally reported'), embedded('or as previously adjusted')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_31', type='money', mode='user_entry')
def taxable_interest_income_net_change_input(context):
    change = fact(context, 'taxable_interest_income_net_change', type='money', label='Taxable interest income - Net increase or (decrease)')
    return value(change, evidence=[embedded('2. Taxable interest income . . . . . . . . . . . . 2.'), embedded('B. Net increase or'), embedded('(decrease).')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_32', type='money', mode='calculated', provides='taxable_interest_income_corrected')
def taxable_interest_income_corrected(context):
    no_changes = field(context, 'md.source_documents.2025_form_502x.page_3.field_26', type='boolean')
    if no_changes:
        return no_value(evidence=[embedded('are no changes to the amounts claimed on your original Maryland return, check here'), embedded('and complete Column A and Line 17 of Column C.')])
    ev = [embedded('2. Taxable interest income . . . . . . . . . . . . 2.'), embedded('C. Corrected amount.')]
    col_a = field(context, 'md.source_documents.2025_form_502x.page_3.field_30', type='money')
    col_b = field(context, 'md.source_documents.2025_form_502x.page_3.field_31', type='money', blank='zero')
    if col_a is None:
        return no_value(evidence=[embedded('2. Taxable interest income . . . . . . . . . . . . 2.'), embedded('C. Corrected amount.')])
    return value(col_a + col_b, evidence=[embedded('2. Taxable interest income . . . . . . . . . . . . 2.'), embedded('C. Corrected amount.')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_33', type='money', mode='user_entry')
def dividend_income_original_input(context):
    orig = fact(context, 'dividend_income_original', type='money', label='Dividend income - As originally reported or as previously adjusted')
    return value(orig, evidence=[embedded('3. Dividend income . . . . . . . . . . . . 3.'), embedded('A. As originally reported'), embedded('or as previously adjusted')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_34', type='money', mode='user_entry')
def dividend_income_net_change_input(context):
    change = fact(context, 'dividend_income_net_change', type='money', label='Dividend income - Net increase or (decrease)')
    return value(change, evidence=[embedded('3. Dividend income . . . . . . . . . . . . 3.'), embedded('B. Net increase or'), embedded('(decrease).')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_35', type='money', mode='calculated', provides='dividend_income_corrected')
def dividend_income_corrected(context):
    no_changes = field(context, 'md.source_documents.2025_form_502x.page_3.field_26', type='boolean')
    if no_changes:
        return no_value(evidence=[embedded('are no changes to the amounts claimed on your original Maryland return, check here'), embedded('and complete Column A and Line 17 of Column C.')])
    ev = [embedded('3. Dividend income . . . . . . . . . . . . 3.'), embedded('C. Corrected amount.')]
    col_a = field(context, 'md.source_documents.2025_form_502x.page_3.field_33', type='money')
    col_b = field(context, 'md.source_documents.2025_form_502x.page_3.field_34', type='money', blank='zero')
    if col_a is None:
        return no_value(evidence=[embedded('3. Dividend income . . . . . . . . . . . . 3.'), embedded('C. Corrected amount.')])
    return value(col_a + col_b, evidence=[embedded('3. Dividend income . . . . . . . . . . . . 3.'), embedded('C. Corrected amount.')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_36', type='money', mode='user_entry')
def taxable_refunds_credits_offsets_original_input(context):
    orig = fact(context, 'taxable_refunds_credits_offsets_original', type='money', label='Taxable refunds, credits, or offsets of state and local income taxes. - As originally reported or as previously adjusted')
    return value(orig, evidence=[embedded('4. Taxable refunds, credits, or offsets of state and local'), embedded('income taxes. . . . . . . . . . . . . . . . .'), embedded('4.'), embedded('A. As originally reported'), embedded('or as previously adjusted')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_37', type='money', mode='user_entry')
def taxable_refunds_credits_offsets_net_change_input(context):
    change = fact(context, 'taxable_refunds_credits_offsets_net_change', type='money', label='Taxable refunds, credits, or offsets of state and local income taxes. - Net increase or (decrease)')
    return value(change, evidence=[embedded('4. Taxable refunds, credits, or offsets of state and local'), embedded('income taxes. . . . . . . . . . . . . . . . .'), embedded('4.'), embedded('B. Net increase or'), embedded('(decrease).')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_38', type='money', mode='calculated', provides='taxable_refunds_credits_offsets_corrected')
def taxable_refunds_credits_offsets_corrected(context):
    no_changes = field(context, 'md.source_documents.2025_form_502x.page_3.field_26', type='boolean')
    if no_changes:
        return no_value(evidence=[embedded('are no changes to the amounts claimed on your original Maryland return, check here'), embedded('and complete Column A and Line 17 of Column C.')])
    ev = [embedded('4. Taxable refunds, credits, or offsets of state and local'), embedded('income taxes. . . . . . . . . . . . . . . . .'), embedded('4.'), embedded('C. Corrected amount.')]
    col_a = field(context, 'md.source_documents.2025_form_502x.page_3.field_36', type='money')
    col_b = field(context, 'md.source_documents.2025_form_502x.page_3.field_37', type='money', blank='zero')
    if col_a is None:
        return no_value(evidence=[embedded('4. Taxable refunds, credits, or offsets of state and local'), embedded('income taxes. . . . . . . . . . . . . . . . .'), embedded('4.'), embedded('C. Corrected amount.')])
    return value(col_a + col_b, evidence=[embedded('4. Taxable refunds, credits, or offsets of state and local'), embedded('income taxes. . . . . . . . . . . . . . . . .'), embedded('4.'), embedded('C. Corrected amount.')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_39', type='money', mode='user_entry')
def alimony_received_original_input(context):
    orig = fact(context, 'alimony_received_original', type='money', label='Alimony received - As originally reported or as previously adjusted')
    return value(orig, evidence=[embedded('5. Alimony received . . . . . . . . . . . . . . .'), embedded('5.'), embedded('A. As originally reported'), embedded('or as previously adjusted')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_40', type='money', mode='user_entry')
def alimony_received_net_change_input(context):
    change = fact(context, 'alimony_received_net_change', type='money', label='Alimony received - Net increase or (decrease)')
    return value(change, evidence=[embedded('5. Alimony received . . . . . . . . . . . . . . .'), embedded('5.'), embedded('B. Net increase or'), embedded('(decrease).')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_41', type='money', mode='calculated', provides='alimony_received_corrected')
def alimony_received_corrected(context):
    no_changes = field(context, 'md.source_documents.2025_form_502x.page_3.field_26', type='boolean')
    if no_changes:
        return no_value(evidence=[embedded('are no changes to the amounts claimed on your original Maryland return, check here'), embedded('and complete Column A and Line 17 of Column C.')])
    ev = [embedded('5. Alimony received . . . . . . . . . . . . . . .'), embedded('5.'), embedded('C. Corrected amount.')]
    col_a = field(context, 'md.source_documents.2025_form_502x.page_3.field_39', type='money')
    col_b = field(context, 'md.source_documents.2025_form_502x.page_3.field_40', type='money', blank='zero')
    if col_a is None:
        return no_value(evidence=[embedded('5. Alimony received . . . . . . . . . . . . . . .'), embedded('5.'), embedded('C. Corrected amount.')])
    return value(col_a + col_b, evidence=[embedded('5. Alimony received . . . . . . . . . . . . . . .'), embedded('5.'), embedded('C. Corrected amount.')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_42', type='money', mode='user_entry')
def business_income_or_loss_original_input(context):
    orig = fact(context, 'business_income_or_loss_original', type='money', label='Business income or (loss). - As originally reported or as previously adjusted')
    return value(orig, evidence=[embedded('6. Business income or (loss). . . . . . . . . . . . . . . . .'), embedded('6.'), embedded('A. As originally reported'), embedded('or as previously adjusted')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_43', type='money', mode='user_entry')
def business_income_or_loss_net_change_input(context):
    change = fact(context, 'business_income_or_loss_net_change', type='money', label='Business income or (loss). - Net increase or (decrease)')
    return value(change, evidence=[embedded('6. Business income or (loss). . . . . . . . . . . . . . . . .'), embedded('6.'), embedded('B. Net increase or'), embedded('(decrease).')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_44', type='money', mode='calculated', provides='business_income_or_loss_corrected')
def business_income_or_loss_corrected(context):
    no_changes = field(context, 'md.source_documents.2025_form_502x.page_3.field_26', type='boolean')
    if no_changes:
        return no_value(evidence=[embedded('are no changes to the amounts claimed on your original Maryland return, check here'), embedded('and complete Column A and Line 17 of Column C.')])
    ev = [embedded('6. Business income or (loss). . . . . . . . . . . . . . . . .'), embedded('6.'), embedded('C. Corrected amount.')]
    col_a = field(context, 'md.source_documents.2025_form_502x.page_3.field_42', type='money')
    col_b = field(context, 'md.source_documents.2025_form_502x.page_3.field_43', type='money', blank='zero')
    if col_a is None:
        return no_value(evidence=[embedded('6. Business income or (loss). . . . . . . . . . . . . . . . .'), embedded('6.'), embedded('C. Corrected amount.')])
    return value(col_a + col_b, evidence=[embedded('6. Business income or (loss). . . . . . . . . . . . . . . . .'), embedded('6.'), embedded('C. Corrected amount.')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_45', type='money', mode='user_entry')
def capital_gain_or_loss_original_input(context):
    orig = fact(context, 'capital_gain_or_loss_original', type='money', label='Capital gain or (loss). - As originally reported or as previously adjusted')
    return value(orig, evidence=[embedded('7. Capital gain or (loss). . . . . . . . . . . . . .'), embedded('7.'), embedded('A. As originally reported'), embedded('or as previously adjusted')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_46', type='money', mode='user_entry')
def capital_gain_or_loss_net_change_input(context):
    change = fact(context, 'capital_gain_or_loss_net_change', type='money', label='Capital gain or (loss). - Net increase or (decrease)')
    return value(change, evidence=[embedded('7. Capital gain or (loss). . . . . . . . . . . . . .'), embedded('7.'), embedded('B. Net increase or'), embedded('(decrease).')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_47', type='money', mode='calculated', provides='capital_gain_or_loss_corrected')
def capital_gain_or_loss_corrected(context):
    no_changes = field(context, 'md.source_documents.2025_form_502x.page_3.field_26', type='boolean')
    if no_changes:
        return no_value(evidence=[embedded('are no changes to the amounts claimed on your original Maryland return, check here'), embedded('and complete Column A and Line 17 of Column C.')])
    ev = [embedded('7. Capital gain or (loss). . . . . . . . . . . . . .'), embedded('7.'), embedded('C. Corrected amount.')]
    col_a = field(context, 'md.source_documents.2025_form_502x.page_3.field_45', type='money')
    col_b = field(context, 'md.source_documents.2025_form_502x.page_3.field_46', type='money', blank='zero')
    if col_a is None:
        return no_value(evidence=[embedded('7. Capital gain or (loss). . . . . . . . . . . . . .'), embedded('7.'), embedded('C. Corrected amount.')])
    return value(col_a + col_b, evidence=[embedded('7. Capital gain or (loss). . . . . . . . . . . . . .'), embedded('7.'), embedded('C. Corrected amount.')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_48', type='money', mode='user_entry')
def other_gains_or_losses_original_input(context):
    orig = fact(context, 'other_gains_or_losses_original', type='money', label='Other gains or (losses) (from federal Form 4797). - As originally reported or as previously adjusted')
    return value(orig, evidence=[embedded('8. Other gains or (losses) (from federal Form 4797). . . .'), embedded('8.'), embedded('A. As originally reported'), embedded('or as previously adjusted')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_49', type='money', mode='user_entry')
def other_gains_or_losses_net_change_input(context):
    change = fact(context, 'other_gains_or_losses_net_change', type='money', label='Other gains or (losses) (from federal Form 4797). - Net increase or (decrease)')
    return value(change, evidence=[embedded('8. Other gains or (losses) (from federal Form 4797). . . .'), embedded('8.'), embedded('B. Net increase or'), embedded('(decrease).')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_50', type='money', mode='calculated', provides='other_gains_or_losses_corrected')
def other_gains_or_losses_corrected(context):
    no_changes = field(context, 'md.source_documents.2025_form_502x.page_3.field_26', type='boolean')
    if no_changes:
        return no_value(evidence=[embedded('are no changes to the amounts claimed on your original Maryland return, check here'), embedded('and complete Column A and Line 17 of Column C.')])
    ev = [embedded('8. Other gains or (losses) (from federal Form 4797). . . .'), embedded('8.'), embedded('C. Corrected amount.')]
    col_a = field(context, 'md.source_documents.2025_form_502x.page_3.field_48', type='money')
    col_b = field(context, 'md.source_documents.2025_form_502x.page_3.field_49', type='money', blank='zero')
    if col_a is None:
        return no_value(evidence=[embedded('8. Other gains or (losses) (from federal Form 4797). . . .'), embedded('8.'), embedded('C. Corrected amount.')])
    return value(col_a + col_b, evidence=[embedded('8. Other gains or (losses) (from federal Form 4797). . . .'), embedded('8.'), embedded('C. Corrected amount.')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_51', type='money', mode='user_entry')
def taxable_pensions_ira_annuities_original_input(context):
    orig = fact(context, 'taxable_pensions_ira_annuities_original', type='money', label='Taxable amount of pensions, IRA distributions, and annuities. - As originally reported or as previously adjusted')
    return value(orig, evidence=[embedded('9. Taxable amount of pensions, IRA distributions,'), embedded('and annuities. . . . . . . . . . . . . . . . .'), embedded('9.'), embedded('A. As originally reported'), embedded('or as previously adjusted')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_52', type='money', mode='user_entry')
def taxable_pensions_ira_annuities_net_change_input(context):
    change = fact(context, 'taxable_pensions_ira_annuities_net_change', type='money', label='Taxable amount of pensions, IRA distributions, and annuities. - Net increase or (decrease)')
    return value(change, evidence=[embedded('9. Taxable amount of pensions, IRA distributions,'), embedded('and annuities. . . . . . . . . . . . . . . . .'), embedded('9.'), embedded('B. Net increase or'), embedded('(decrease).')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_53', type='money', mode='calculated', provides='taxable_pensions_ira_annuities_corrected')
def taxable_pensions_ira_annuities_corrected(context):
    no_changes = field(context, 'md.source_documents.2025_form_502x.page_3.field_26', type='boolean')
    if no_changes:
        return no_value(evidence=[embedded('are no changes to the amounts claimed on your original Maryland return, check here'), embedded('and complete Column A and Line 17 of Column C.')])
    ev = [embedded('9. Taxable amount of pensions, IRA distributions,'), embedded('and annuities. . . . . . . . . . . . . . . . .'), embedded('9.'), embedded('C. Corrected amount.')]
    col_a = field(context, 'md.source_documents.2025_form_502x.page_3.field_51', type='money')
    col_b = field(context, 'md.source_documents.2025_form_502x.page_3.field_52', type='money', blank='zero')
    if col_a is None:
        return no_value(evidence=[embedded('9. Taxable amount of pensions, IRA distributions,'), embedded('and annuities. . . . . . . . . . . . . . . . .'), embedded('9.'), embedded('C. Corrected amount.')])
    return value(col_a + col_b, evidence=[embedded('9. Taxable amount of pensions, IRA distributions,'), embedded('and annuities. . . . . . . . . . . . . . . . .'), embedded('9.'), embedded('C. Corrected amount.')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_54', type='money', mode='user_entry')
def rents_royalties_partnerships_estates_trusts_original_input(context):
    orig = fact(context, 'rents_royalties_partnerships_estates_trusts_original', type='money', label='Rents, royalties, partnerships, estates, trusts, etc. (Circle appropriate item.) - As originally reported or as previously adjusted')
    return value(orig, evidence=[embedded('10. Rents, royalties, partnerships, estates, trusts, etc.'), embedded('(Circle appropriate item.) . . . . . . . . . . . . 10.'), embedded('A. As originally reported'), embedded('or as previously adjusted')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_55', type='money', mode='user_entry')
def rents_royalties_partnerships_estates_trusts_net_change_input(context):
    change = fact(context, 'rents_royalties_partnerships_estates_trusts_net_change', type='money', label='Rents, royalties, partnerships, estates, trusts, etc. (Circle appropriate item.) - Net increase or (decrease)')
    return value(change, evidence=[embedded('10. Rents, royalties, partnerships, estates, trusts, etc.'), embedded('(Circle appropriate item.) . . . . . . . . . . . . 10.'), embedded('B. Net increase or'), embedded('(decrease).')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_56', type='money', mode='calculated', provides='rents_royalties_partnerships_estates_trusts_corrected')
def rents_royalties_partnerships_estates_trusts_corrected(context):
    no_changes = field(context, 'md.source_documents.2025_form_502x.page_3.field_26', type='boolean')
    if no_changes:
        return no_value(evidence=[embedded('are no changes to the amounts claimed on your original Maryland return, check here'), embedded('and complete Column A and Line 17 of Column C.')])
    ev = [embedded('10. Rents, royalties, partnerships, estates, trusts, etc.'), embedded('(Circle appropriate item.) . . . . . . . . . . . . 10.'), embedded('C. Corrected amount.')]
    col_a = field(context, 'md.source_documents.2025_form_502x.page_3.field_54', type='money')
    col_b = field(context, 'md.source_documents.2025_form_502x.page_3.field_55', type='money', blank='zero')
    if col_a is None:
        return no_value(evidence=[embedded('10. Rents, royalties, partnerships, estates, trusts, etc.'), embedded('(Circle appropriate item.) . . . . . . . . . . . . 10.'), embedded('C. Corrected amount.')])
    return value(col_a + col_b, evidence=[embedded('10. Rents, royalties, partnerships, estates, trusts, etc.'), embedded('(Circle appropriate item.) . . . . . . . . . . . . 10.'), embedded('C. Corrected amount.')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_57', type='money', mode='user_entry')
def farm_income_or_loss_original_input(context):
    orig = fact(context, 'farm_income_or_loss_original', type='money', label='Farm income or (loss). - As originally reported or as previously adjusted')
    return value(orig, evidence=[embedded('11. Farm income or (loss). . . . . . . . . . . . .'), embedded('11.'), embedded('A. As originally reported'), embedded('or as previously adjusted')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_58', type='money', mode='user_entry')
def farm_income_or_loss_net_change_input(context):
    change = fact(context, 'farm_income_or_loss_net_change', type='money', label='Farm income or (loss). - Net increase or (decrease)')
    return value(change, evidence=[embedded('11. Farm income or (loss). . . . . . . . . . . . .'), embedded('11.'), embedded('B. Net increase or'), embedded('(decrease).')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_59', type='money', mode='calculated', provides='farm_income_or_loss_corrected')
def farm_income_or_loss_corrected(context):
    no_changes = field(context, 'md.source_documents.2025_form_502x.page_3.field_26', type='boolean')
    if no_changes:
        return no_value(evidence=[embedded('are no changes to the amounts claimed on your original Maryland return, check here'), embedded('and complete Column A and Line 17 of Column C.')])
    ev = [embedded('11. Farm income or (loss). . . . . . . . . . . . .'), embedded('11.'), embedded('C. Corrected amount.')]
    col_a = field(context, 'md.source_documents.2025_form_502x.page_3.field_57', type='money')
    col_b = field(context, 'md.source_documents.2025_form_502x.page_3.field_58', type='money', blank='zero')
    if col_a is None:
        return no_value(evidence=[embedded('11. Farm income or (loss). . . . . . . . . . . . .'), embedded('11.'), embedded('C. Corrected amount.')])
    return value(col_a + col_b, evidence=[embedded('11. Farm income or (loss). . . . . . . . . . . . .'), embedded('11.'), embedded('C. Corrected amount.')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_60', type='money', mode='user_entry')
def unemployment_compensation_original_input(context):
    orig = fact(context, 'unemployment_compensation_original', type='money', label='Unemployment compensation. - As originally reported or as previously adjusted')
    return value(orig, evidence=[embedded('12. Unemployment compensation. . . . . . . . . . . . . . . . . . . . .12.'), embedded('A. As originally reported'), embedded('or as previously adjusted')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_61', type='money', mode='user_entry')
def unemployment_compensation_net_change_input(context):
    change = fact(context, 'unemployment_compensation_net_change', type='money', label='Unemployment compensation. - Net increase or (decrease)')
    return value(change, evidence=[embedded('12. Unemployment compensation. . . . . . . . . . . . . . . . . . . . .12.'), embedded('B. Net increase or'), embedded('(decrease).')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_62', type='money', mode='calculated', provides='unemployment_compensation_corrected')
def unemployment_compensation_corrected(context):
    no_changes = field(context, 'md.source_documents.2025_form_502x.page_3.field_26', type='boolean')
    if no_changes:
        return no_value(evidence=[embedded('are no changes to the amounts claimed on your original Maryland return, check here'), embedded('and complete Column A and Line 17 of Column C.')])
    ev = [embedded('12. Unemployment compensation. . . . . . . . . . . . . . . . . . . . .12.'), embedded('C. Corrected amount.')]
    col_a = field(context, 'md.source_documents.2025_form_502x.page_3.field_60', type='money')
    col_b = field(context, 'md.source_documents.2025_form_502x.page_3.field_61', type='money', blank='zero')
    if col_a is None:
        return no_value(evidence=[embedded('12. Unemployment compensation. . . . . . . . . . . . . . . . . . . . .12.'), embedded('C. Corrected amount.')])
    return value(col_a + col_b, evidence=[embedded('12. Unemployment compensation. . . . . . . . . . . . . . . . . . . . .12.'), embedded('C. Corrected amount.')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_63', type='money', mode='user_entry')
def taxable_social_security_and_railroad_benefits_original_input(context):
    orig = fact(context, 'taxable_social_security_and_railroad_benefits_original', type='money', label='Taxable amount of Social Security and Tier I, II, and supplemental Railroad Retirement benefits - As originally reported or as previously adjusted')
    return value(orig, evidence=[embedded('13. Taxable amount of Social Security and Tier I, II, and'), embedded('supplemental Railroad Retirement benefits . . . . . .'), embedded('13.'), embedded('A. As originally reported'), embedded('or as previously adjusted')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_64', type='money', mode='user_entry')
def taxable_social_security_and_railroad_benefits_net_change_input(context):
    change = fact(context, 'taxable_social_security_and_railroad_benefits_net_change', type='money', label='Taxable amount of Social Security and Tier I, II, and supplemental Railroad Retirement benefits - Net increase or (decrease)')
    return value(change, evidence=[embedded('13. Taxable amount of Social Security and Tier I, II, and'), embedded('supplemental Railroad Retirement benefits . . . . . .'), embedded('13.'), embedded('B. Net increase or'), embedded('(decrease).')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_65', type='money', mode='calculated', provides='taxable_social_security_and_railroad_benefits_corrected')
def taxable_social_security_and_railroad_benefits_corrected(context):
    no_changes = field(context, 'md.source_documents.2025_form_502x.page_3.field_26', type='boolean')
    if no_changes:
        return no_value(evidence=[embedded('are no changes to the amounts claimed on your original Maryland return, check here'), embedded('and complete Column A and Line 17 of Column C.')])
    ev = [embedded('13. Taxable amount of Social Security and Tier I, II, and'), embedded('supplemental Railroad Retirement benefits . . . . . .'), embedded('13.'), embedded('C. Corrected amount.')]
    col_a = field(context, 'md.source_documents.2025_form_502x.page_3.field_63', type='money')
    col_b = field(context, 'md.source_documents.2025_form_502x.page_3.field_64', type='money', blank='zero')
    if col_a is None:
        return no_value(evidence=[embedded('13. Taxable amount of Social Security and Tier I, II, and'), embedded('supplemental Railroad Retirement benefits . . . . . .'), embedded('13.'), embedded('C. Corrected amount.')])
    return value(col_a + col_b, evidence=[embedded('13. Taxable amount of Social Security and Tier I, II, and'), embedded('supplemental Railroad Retirement benefits . . . . . .'), embedded('13.'), embedded('C. Corrected amount.')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_66', type='money', mode='user_entry')
def other_income_original_input(context):
    orig = fact(context, 'other_income_original', type='money', label='Other income (including lottery or other gambling winnings). - As originally reported or as previously adjusted')
    return value(orig, evidence=[embedded('14. Other income (including lottery or other'), embedded('gambling winnings). . . . . . . . . . . . . . . 14.'), embedded('A. As originally reported'), embedded('or as previously adjusted')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_67', type='money', mode='user_entry')
def other_income_net_change_input(context):
    change = fact(context, 'other_income_net_change', type='money', label='Other income (including lottery or other gambling winnings). - Net increase or (decrease)')
    return value(change, evidence=[embedded('14. Other income (including lottery or other'), embedded('gambling winnings). . . . . . . . . . . . . . . 14.'), embedded('B. Net increase or'), embedded('(decrease).')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_68', type='money', mode='calculated', provides='other_income_corrected')
def other_income_corrected(context):
    no_changes = field(context, 'md.source_documents.2025_form_502x.page_3.field_26', type='boolean')
    if no_changes:
        return no_value(evidence=[embedded('are no changes to the amounts claimed on your original Maryland return, check here'), embedded('and complete Column A and Line 17 of Column C.')])
    ev = [embedded('14. Other income (including lottery or other'), embedded('gambling winnings). . . . . . . . . . . . . . . 14.'), embedded('C. Corrected amount.')]
    col_a = field(context, 'md.source_documents.2025_form_502x.page_3.field_66', type='money')
    col_b = field(context, 'md.source_documents.2025_form_502x.page_3.field_67', type='money', blank='zero')
    if col_a is None:
        return no_value(evidence=[embedded('14. Other income (including lottery or other'), embedded('gambling winnings). . . . . . . . . . . . . . . 14.'), embedded('C. Corrected amount.')])
    return value(col_a + col_b, evidence=[embedded('14. Other income (including lottery or other'), embedded('gambling winnings). . . . . . . . . . . . . . . 14.'), embedded('C. Corrected amount.')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_69', type='money', mode='calculated', provides='federal_total_income_original')
def federal_total_income_original(context):
    ev = [embedded('15. Total income (Add Lines 1 through 14.). . . . . . . 15.'), embedded('A. As originally reported'), embedded('or as previously adjusted')]
    l1 = field(context, 'md.source_documents.2025_form_502x.page_3.field_27', type='money')
    l2 = field(context, 'md.source_documents.2025_form_502x.page_3.field_30', type='money')
    l3 = field(context, 'md.source_documents.2025_form_502x.page_3.field_33', type='money')
    l4 = field(context, 'md.source_documents.2025_form_502x.page_3.field_36', type='money')
    l5 = field(context, 'md.source_documents.2025_form_502x.page_3.field_39', type='money')
    l6 = field(context, 'md.source_documents.2025_form_502x.page_3.field_42', type='money')
    l7 = field(context, 'md.source_documents.2025_form_502x.page_3.field_45', type='money')
    l8 = field(context, 'md.source_documents.2025_form_502x.page_3.field_48', type='money')
    l9 = field(context, 'md.source_documents.2025_form_502x.page_3.field_51', type='money')
    l10 = field(context, 'md.source_documents.2025_form_502x.page_3.field_54', type='money')
    l11 = field(context, 'md.source_documents.2025_form_502x.page_3.field_57', type='money')
    l12 = field(context, 'md.source_documents.2025_form_502x.page_3.field_60', type='money')
    l13 = field(context, 'md.source_documents.2025_form_502x.page_3.field_63', type='money')
    l14 = field(context, 'md.source_documents.2025_form_502x.page_3.field_66', type='money')
    if l1 is None and l2 is None and (l3 is None) and (l4 is None) and (l5 is None) and (l6 is None) and (l7 is None) and (l8 is None) and (l9 is None) and (l10 is None) and (l11 is None) and (l12 is None) and (l13 is None) and (l14 is None):
        return no_value(evidence=[embedded('15. Total income (Add Lines 1 through 14.). . . . . . . 15.'), embedded('A. As originally reported'), embedded('or as previously adjusted')])
    v1 = field(context, 'md.source_documents.2025_form_502x.page_3.field_27', type='money', blank='zero')
    v2 = field(context, 'md.source_documents.2025_form_502x.page_3.field_30', type='money', blank='zero')
    v3 = field(context, 'md.source_documents.2025_form_502x.page_3.field_33', type='money', blank='zero')
    v4 = field(context, 'md.source_documents.2025_form_502x.page_3.field_36', type='money', blank='zero')
    v5 = field(context, 'md.source_documents.2025_form_502x.page_3.field_39', type='money', blank='zero')
    v6 = field(context, 'md.source_documents.2025_form_502x.page_3.field_42', type='money', blank='zero')
    v7 = field(context, 'md.source_documents.2025_form_502x.page_3.field_45', type='money', blank='zero')
    v8 = field(context, 'md.source_documents.2025_form_502x.page_3.field_48', type='money', blank='zero')
    v9 = field(context, 'md.source_documents.2025_form_502x.page_3.field_51', type='money', blank='zero')
    v10 = field(context, 'md.source_documents.2025_form_502x.page_3.field_54', type='money', blank='zero')
    v11 = field(context, 'md.source_documents.2025_form_502x.page_3.field_57', type='money', blank='zero')
    v12 = field(context, 'md.source_documents.2025_form_502x.page_3.field_60', type='money', blank='zero')
    v13 = field(context, 'md.source_documents.2025_form_502x.page_3.field_63', type='money', blank='zero')
    v14 = field(context, 'md.source_documents.2025_form_502x.page_3.field_66', type='money', blank='zero')
    return value(v1 + v2 + v3 + v4 + v5 + v6 + v7 + v8 + v9 + v10 + v11 + v12 + v13 + v14, evidence=[embedded('15. Total income (Add Lines 1 through 14.). . . . . . . 15.'), embedded('A. As originally reported'), embedded('or as previously adjusted')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_70', type='money', mode='calculated', provides='federal_total_income_net_change')
def federal_total_income_net_change(context):
    no_changes = field(context, 'md.source_documents.2025_form_502x.page_3.field_26', type='boolean')
    if no_changes:
        return no_value(evidence=[embedded('are no changes to the amounts claimed on your original Maryland return, check here'), embedded('and complete Column A and Line 17 of Column C.')])
    ev = [embedded('15. Total income (Add Lines 1 through 14.). . . . . . . 15.'), embedded('B. Net increase or'), embedded('(decrease).')]
    l1 = field(context, 'md.source_documents.2025_form_502x.page_3.field_28', type='money')
    l2 = field(context, 'md.source_documents.2025_form_502x.page_3.field_31', type='money')
    l3 = field(context, 'md.source_documents.2025_form_502x.page_3.field_34', type='money')
    l4 = field(context, 'md.source_documents.2025_form_502x.page_3.field_37', type='money')
    l5 = field(context, 'md.source_documents.2025_form_502x.page_3.field_40', type='money')
    l6 = field(context, 'md.source_documents.2025_form_502x.page_3.field_43', type='money')
    l7 = field(context, 'md.source_documents.2025_form_502x.page_3.field_46', type='money')
    l8 = field(context, 'md.source_documents.2025_form_502x.page_3.field_49', type='money')
    l9 = field(context, 'md.source_documents.2025_form_502x.page_3.field_52', type='money')
    l10 = field(context, 'md.source_documents.2025_form_502x.page_3.field_55', type='money')
    l11 = field(context, 'md.source_documents.2025_form_502x.page_3.field_58', type='money')
    l12 = field(context, 'md.source_documents.2025_form_502x.page_3.field_61', type='money')
    l13 = field(context, 'md.source_documents.2025_form_502x.page_3.field_64', type='money')
    l14 = field(context, 'md.source_documents.2025_form_502x.page_3.field_67', type='money')
    if l1 is None and l2 is None and (l3 is None) and (l4 is None) and (l5 is None) and (l6 is None) and (l7 is None) and (l8 is None) and (l9 is None) and (l10 is None) and (l11 is None) and (l12 is None) and (l13 is None) and (l14 is None):
        return no_value(evidence=[embedded('15. Total income (Add Lines 1 through 14.). . . . . . . 15.'), embedded('B. Net increase or'), embedded('(decrease).')])
    v1 = field(context, 'md.source_documents.2025_form_502x.page_3.field_28', type='money', blank='zero')
    v2 = field(context, 'md.source_documents.2025_form_502x.page_3.field_31', type='money', blank='zero')
    v3 = field(context, 'md.source_documents.2025_form_502x.page_3.field_34', type='money', blank='zero')
    v4 = field(context, 'md.source_documents.2025_form_502x.page_3.field_37', type='money', blank='zero')
    v5 = field(context, 'md.source_documents.2025_form_502x.page_3.field_40', type='money', blank='zero')
    v6 = field(context, 'md.source_documents.2025_form_502x.page_3.field_43', type='money', blank='zero')
    v7 = field(context, 'md.source_documents.2025_form_502x.page_3.field_46', type='money', blank='zero')
    v8 = field(context, 'md.source_documents.2025_form_502x.page_3.field_49', type='money', blank='zero')
    v9 = field(context, 'md.source_documents.2025_form_502x.page_3.field_52', type='money', blank='zero')
    v10 = field(context, 'md.source_documents.2025_form_502x.page_3.field_55', type='money', blank='zero')
    v11 = field(context, 'md.source_documents.2025_form_502x.page_3.field_58', type='money', blank='zero')
    v12 = field(context, 'md.source_documents.2025_form_502x.page_3.field_61', type='money', blank='zero')
    v13 = field(context, 'md.source_documents.2025_form_502x.page_3.field_64', type='money', blank='zero')
    v14 = field(context, 'md.source_documents.2025_form_502x.page_3.field_67', type='money', blank='zero')
    return value(v1 + v2 + v3 + v4 + v5 + v6 + v7 + v8 + v9 + v10 + v11 + v12 + v13 + v14, evidence=[embedded('15. Total income (Add Lines 1 through 14.). . . . . . . 15.'), embedded('B. Net increase or'), embedded('(decrease).')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_71', type='money', mode='calculated', provides='federal_total_income_corrected')
def federal_total_income_corrected(context):
    no_changes = field(context, 'md.source_documents.2025_form_502x.page_3.field_26', type='boolean')
    if no_changes:
        return no_value(evidence=[embedded('are no changes to the amounts claimed on your original Maryland return, check here'), embedded('and complete Column A and Line 17 of Column C.')])
    ev = [embedded('15. Total income (Add Lines 1 through 14.). . . . . . . 15.'), embedded('C. Corrected amount.')]
    l1 = field(context, 'md.source_documents.2025_form_502x.page_3.field_29', type='money')
    l2 = field(context, 'md.source_documents.2025_form_502x.page_3.field_32', type='money')
    l3 = field(context, 'md.source_documents.2025_form_502x.page_3.field_35', type='money')
    l4 = field(context, 'md.source_documents.2025_form_502x.page_3.field_38', type='money')
    l5 = field(context, 'md.source_documents.2025_form_502x.page_3.field_41', type='money')
    l6 = field(context, 'md.source_documents.2025_form_502x.page_3.field_44', type='money')
    l7 = field(context, 'md.source_documents.2025_form_502x.page_3.field_47', type='money')
    l8 = field(context, 'md.source_documents.2025_form_502x.page_3.field_50', type='money')
    l9 = field(context, 'md.source_documents.2025_form_502x.page_3.field_53', type='money')
    l10 = field(context, 'md.source_documents.2025_form_502x.page_3.field_56', type='money')
    l11 = field(context, 'md.source_documents.2025_form_502x.page_3.field_59', type='money')
    l12 = field(context, 'md.source_documents.2025_form_502x.page_3.field_62', type='money')
    l13 = field(context, 'md.source_documents.2025_form_502x.page_3.field_65', type='money')
    l14 = field(context, 'md.source_documents.2025_form_502x.page_3.field_68', type='money')
    if l1 is None and l2 is None and (l3 is None) and (l4 is None) and (l5 is None) and (l6 is None) and (l7 is None) and (l8 is None) and (l9 is None) and (l10 is None) and (l11 is None) and (l12 is None) and (l13 is None) and (l14 is None):
        return no_value(evidence=[embedded('15. Total income (Add Lines 1 through 14.). . . . . . . 15.'), embedded('C. Corrected amount.')])
    v1 = field(context, 'md.source_documents.2025_form_502x.page_3.field_29', type='money', blank='zero')
    v2 = field(context, 'md.source_documents.2025_form_502x.page_3.field_32', type='money', blank='zero')
    v3 = field(context, 'md.source_documents.2025_form_502x.page_3.field_35', type='money', blank='zero')
    v4 = field(context, 'md.source_documents.2025_form_502x.page_3.field_38', type='money', blank='zero')
    v5 = field(context, 'md.source_documents.2025_form_502x.page_3.field_41', type='money', blank='zero')
    v6 = field(context, 'md.source_documents.2025_form_502x.page_3.field_44', type='money', blank='zero')
    v7 = field(context, 'md.source_documents.2025_form_502x.page_3.field_47', type='money', blank='zero')
    v8 = field(context, 'md.source_documents.2025_form_502x.page_3.field_50', type='money', blank='zero')
    v9 = field(context, 'md.source_documents.2025_form_502x.page_3.field_53', type='money', blank='zero')
    v10 = field(context, 'md.source_documents.2025_form_502x.page_3.field_56', type='money', blank='zero')
    v11 = field(context, 'md.source_documents.2025_form_502x.page_3.field_59', type='money', blank='zero')
    v12 = field(context, 'md.source_documents.2025_form_502x.page_3.field_62', type='money', blank='zero')
    v13 = field(context, 'md.source_documents.2025_form_502x.page_3.field_65', type='money', blank='zero')
    v14 = field(context, 'md.source_documents.2025_form_502x.page_3.field_68', type='money', blank='zero')
    return value(v1 + v2 + v3 + v4 + v5 + v6 + v7 + v8 + v9 + v10 + v11 + v12 + v13 + v14, evidence=[embedded('15. Total income (Add Lines 1 through 14.). . . . . . . 15.'), embedded('C. Corrected amount.')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_72', type='money', mode='user_entry')
def total_adjustments_to_income_original_input(context):
    orig = fact(context, 'total_adjustments_to_income_original', type='money', label='Total adjustments to income from federal return (IRA, alimony, etc.) - As originally reported or as previously adjusted')
    return value(orig, evidence=[embedded('16. Total adjustments to income from federal return'), embedded('(IRA, alimony, etc.) . . . . . . . . . . . . . . 16.'), embedded('A. As originally reported'), embedded('or as previously adjusted')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_73', type='money', mode='user_entry')
def total_adjustments_to_income_net_change_input(context):
    change = fact(context, 'total_adjustments_to_income_net_change', type='money', label='Total adjustments to income from federal return (IRA, alimony, etc.) - Net increase or (decrease)')
    return value(change, evidence=[embedded('16. Total adjustments to income from federal return'), embedded('(IRA, alimony, etc.) . . . . . . . . . . . . . . 16.'), embedded('B. Net increase or'), embedded('(decrease).')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_74', type='money', mode='calculated', provides='total_adjustments_to_income_corrected')
def total_adjustments_to_income_corrected(context):
    no_changes = field(context, 'md.source_documents.2025_form_502x.page_3.field_26', type='boolean')
    if no_changes:
        return no_value(evidence=[embedded('are no changes to the amounts claimed on your original Maryland return, check here'), embedded('and complete Column A and Line 17 of Column C.')])
    col_a = field(context, 'md.source_documents.2025_form_502x.page_3.field_72', type='money')
    col_b = field(context, 'md.source_documents.2025_form_502x.page_3.field_73', type='money', blank='zero')
    ev = [embedded('16. Total adjustments to income from federal return'), embedded('(IRA, alimony, etc.) . . . . . . . . . . . . . . 16.'), embedded('C. Corrected amount.')]
    if col_a is None:
        return no_value(evidence=[embedded('16. Total adjustments to income from federal return'), embedded('(IRA, alimony, etc.) . . . . . . . . . . . . . . 16.'), embedded('C. Corrected amount.')])
    return value(col_a + col_b, evidence=[embedded('16. Total adjustments to income from federal return'), embedded('(IRA, alimony, etc.) . . . . . . . . . . . . . . 16.'), embedded('C. Corrected amount.')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_75', type='money', mode='calculated', provides='federal_adjusted_gross_income_part_i_original')
def federal_adjusted_gross_income_part_i_original_calc(context):
    ev = [embedded('17. Adjusted gross income (Subtract Line 16 from 15.)'), embedded('(Enter on page 2, in each appropriate column of Line 1.). 17.'), embedded('A. As originally reported'), embedded('or as previously adjusted')]
    line_15 = field(context, 'md.source_documents.2025_form_502x.page_3.field_69', type='money')
    if line_15 is None:
        return no_value(evidence=[embedded('17. Adjusted gross income (Subtract Line 16 from 15.)'), embedded('(Enter on page 2, in each appropriate column of Line 1.). 17.'), embedded('A. As originally reported'), embedded('or as previously adjusted')])
    line_16 = field(context, 'md.source_documents.2025_form_502x.page_3.field_72', type='money', blank='zero')
    return value(line_15 - line_16, evidence=[embedded('17. Adjusted gross income (Subtract Line 16 from 15.)'), embedded('(Enter on page 2, in each appropriate column of Line 1.). 17.'), embedded('A. As originally reported'), embedded('or as previously adjusted')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_76', type='money', mode='calculated', provides='federal_adjusted_gross_income_part_i_net_change')
def federal_adjusted_gross_income_part_i_net_change_calc(context):
    no_changes = field(context, 'md.source_documents.2025_form_502x.page_3.field_26', type='boolean')
    if no_changes:
        return no_value(evidence=[embedded('are no changes to the amounts claimed on your original Maryland return, check here'), embedded('and complete Column A and Line 17 of Column C.')])
    ev = [embedded('17. Adjusted gross income (Subtract Line 16 from 15.)'), embedded('(Enter on page 2, in each appropriate column of Line 1.). 17.'), embedded('B. Net increase or'), embedded('(decrease).')]
    line_15_change = field(context, 'md.source_documents.2025_form_502x.page_3.field_70', type='money')
    line_16_change = field(context, 'md.source_documents.2025_form_502x.page_3.field_73', type='money')
    if line_15_change is None and line_16_change is None:
        return no_value(evidence=[embedded('17. Adjusted gross income (Subtract Line 16 from 15.)'), embedded('(Enter on page 2, in each appropriate column of Line 1.). 17.'), embedded('B. Net increase or'), embedded('(decrease).')])
    val_15 = field(context, 'md.source_documents.2025_form_502x.page_3.field_70', type='money', blank='zero')
    val_16 = field(context, 'md.source_documents.2025_form_502x.page_3.field_73', type='money', blank='zero')
    return value(val_15 - val_16, evidence=[embedded('17. Adjusted gross income (Subtract Line 16 from 15.)'), embedded('(Enter on page 2, in each appropriate column of Line 1.). 17.'), embedded('B. Net increase or'), embedded('(decrease).')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_77', type='money', mode='calculated', provides='federal_adjusted_gross_income_part_i_corrected')
def federal_adjusted_gross_income_part_i_corrected_calc(context):
    ev = [embedded('17. Adjusted gross income (Subtract Line 16 from 15.)'), embedded('(Enter on page 2, in each appropriate column of Line 1.). 17.'), embedded('C. Corrected amount.'), instruction('md.source_documents.2025_form_502x.section_0013', 'If you are not making\nany changes to your income as previously reported, complete\nColumn A only and enter the total on Line 17 of Column C.')]
    col_a = field(context, 'md.source_documents.2025_form_502x.page_3.field_75', type='money')
    no_changes = field(context, 'md.source_documents.2025_form_502x.page_3.field_26', type='boolean')
    if no_changes:
        if col_a is not None:
            return value(col_a, evidence=[embedded('17. Adjusted gross income (Subtract Line 16 from 15.)'), embedded('(Enter on page 2, in each appropriate column of Line 1.). 17.'), embedded('C. Corrected amount.'), instruction('md.source_documents.2025_form_502x.section_0013', 'If you are not making\nany changes to your income as previously reported, complete\nColumn A only and enter the total on Line 17 of Column C.')])
        return no_value(evidence=[embedded('17. Adjusted gross income (Subtract Line 16 from 15.)'), embedded('(Enter on page 2, in each appropriate column of Line 1.). 17.'), embedded('C. Corrected amount.'), instruction('md.source_documents.2025_form_502x.section_0013', 'If you are not making\nany changes to your income as previously reported, complete\nColumn A only and enter the total on Line 17 of Column C.')])
    line_15_c = field(context, 'md.source_documents.2025_form_502x.page_3.field_71', type='money')
    if line_15_c is not None:
        line_16_c = field(context, 'md.source_documents.2025_form_502x.page_3.field_74', type='money', blank='zero')
        return value(line_15_c - line_16_c, evidence=[embedded('17. Adjusted gross income (Subtract Line 16 from 15.)'), embedded('(Enter on page 2, in each appropriate column of Line 1.). 17.'), embedded('C. Corrected amount.'), instruction('md.source_documents.2025_form_502x.section_0013', 'If you are not making\nany changes to your income as previously reported, complete\nColumn A only and enter the total on Line 17 of Column C.')])
    if col_a is not None:
        col_b = field(context, 'md.source_documents.2025_form_502x.page_3.field_76', type='money', blank='zero')
        return value(col_a + col_b, evidence=[embedded('17. Adjusted gross income (Subtract Line 16 from 15.)'), embedded('(Enter on page 2, in each appropriate column of Line 1.). 17.'), embedded('C. Corrected amount.'), instruction('md.source_documents.2025_form_502x.section_0013', 'If you are not making\nany changes to your income as previously reported, complete\nColumn A only and enter the total on Line 17 of Column C.')])
    return no_value(evidence=[embedded('17. Adjusted gross income (Subtract Line 16 from 15.)'), embedded('(Enter on page 2, in each appropriate column of Line 1.). 17.'), embedded('C. Corrected amount.'), instruction('md.source_documents.2025_form_502x.section_0013', 'If you are not making\nany changes to your income as previously reported, complete\nColumn A only and enter the total on Line 17 of Column C.')])

@field_rule(target='md.source_documents.2025_form_502x.page_3.field_78', type='money', mode='user_entry')
def homebuyer_withdrawal_penalty_input(context):
    val = fact(context, 'homebuyer_withdrawal_penalty', type='money', label='Homebuyer withdrawal penalty (See Instruction 11.)')
    ev = [embedded('28a. Homebuyer withdrawal penalty (See Instruction 11.). . . . . . . . . . . . . . . . . . . . . ► 28a.')]
    if val is None:
        return no_value(evidence=[embedded('28a. Homebuyer withdrawal penalty (See Instruction 11.). . . . . . . . . . . . . . . . . . . . . ► 28a.')])
    return value(val, evidence=[embedded('28a. Homebuyer withdrawal penalty (See Instruction 11.). . . . . . . . . . . . . . . . . . . . . ► 28a.')])

@field_rule(target='md.source_documents.2025_form_502x.page_4.field_1', type='text', mode='user_entry')
def page_4_name_input(context):
    name = fact(context, 'taxpayer_name', type='text', label='Name')
    if name is None:
        return no_value(evidence=[embedded('Name')])
    return value(name, evidence=[embedded('Name')])

@field_rule(target='md.source_documents.2025_form_502x.page_4.field_2', type='text', mode='user_entry')
def page_4_ssn_input(context):
    ssn = fact(context, 'taxpayer_ssn', type='text', label='Your Social Security Number')
    return value(ssn, evidence=[embedded('SSN')])

@field_rule(target='md.source_documents.2025_form_502x.page_4.field_3', type='boolean', mode='user_entry')
def no_changes_to_original_maryland_return_itemized_deductions_input(context):
    no_changes = fact(context, 'no_changes_to_original_maryland_return_itemized_deductions', type='boolean', label='If there are no changes to the amounts claimed on your original Maryland return, check here and complete Column A and Line 11 of Column C.')
    return value(no_changes, evidence=[embedded('amounts claimed on your original Maryland return, check here and complete Column A'), embedded('and Line 11 of Column C.')])

@field_rule(target='md.source_documents.2025_form_502x.page_4.field_4', type='money', mode='user_entry')
def medical_and_dental_expenses_original_input(context):
    orig = fact(context, 'medical_and_dental_expenses_original', type='money', label='Medical and dental expenses - As originally reported or as previously adjusted')
    return value(orig, evidence=[embedded('1. Medical and dental expenses. . . . . . . . . . . . 1.'), embedded('A. As originally reported or'), embedded('as previously adjusted')])

@field_rule(target='md.source_documents.2025_form_502x.page_4.field_5', type='money', mode='user_entry')
def medical_and_dental_expenses_net_change_input(context):
    change = fact(context, 'medical_and_dental_expenses_net_change', type='money', label='Medical and dental expenses - Net increase or (decrease)')
    return value(change, evidence=[embedded('1. Medical and dental expenses. . . . . . . . . . . . 1.'), embedded('B. Net increase or'), embedded('(decrease).')])

@field_rule(target='md.source_documents.2025_form_502x.page_4.field_6', type='money', mode='calculated', provides='medical_and_dental_expenses_corrected')
def medical_and_dental_expenses_corrected(context):
    no_changes = field(context, 'md.source_documents.2025_form_502x.page_4.field_3', type='boolean')
    if no_changes:
        return no_value(evidence=[embedded('amounts claimed on your original Maryland return, check here and complete Column A'), instruction('md.source_documents.2025_form_502x.section_0013', 'If you are not making any changes to your\ndeductions as previously reported, complete Column A only\nand enter the total on Line 11 of Column C.')])
    ev = [embedded('1. Medical and dental expenses. . . . . . . . . . . . 1.'), embedded('C. Corrected amount.'), instruction('md.source_documents.2025_form_502x.section_0013', 'Enter any increase (or\ndecrease) in Column B and enter the corrected amounts in\nColumn C.')]
    col_a = field(context, 'md.source_documents.2025_form_502x.page_4.field_4', type='money')
    col_b = field(context, 'md.source_documents.2025_form_502x.page_4.field_5', type='money', blank='zero')
    if col_a is None:
        return no_value(evidence=[embedded('1. Medical and dental expenses. . . . . . . . . . . . 1.'), embedded('C. Corrected amount.'), instruction('md.source_documents.2025_form_502x.section_0013', 'Enter any increase (or\ndecrease) in Column B and enter the corrected amounts in\nColumn C.')])
    return value(col_a + col_b, evidence=[embedded('1. Medical and dental expenses. . . . . . . . . . . . 1.'), embedded('C. Corrected amount.'), instruction('md.source_documents.2025_form_502x.section_0013', 'Enter any increase (or\ndecrease) in Column B and enter the corrected amounts in\nColumn C.')])

@field_rule(target='md.source_documents.2025_form_502x.page_4.field_7', type='money', mode='user_entry')
def itemized_taxes_original_input(context):
    orig = fact(context, 'itemized_taxes_original', type='money', label='Taxes - As originally reported or as previously adjusted')
    return value(orig, evidence=[embedded('2. Taxes . . . . . . . . . . . . . . . . . . . . 2.'), embedded('A. As originally reported or'), embedded('as previously adjusted')])

@field_rule(target='md.source_documents.2025_form_502x.page_4.field_8', type='money', mode='user_entry')
def itemized_taxes_net_change_input(context):
    change = fact(context, 'itemized_taxes_net_change', type='money', label='Taxes - Net increase or (decrease)')
    return value(change, evidence=[embedded('2. Taxes . . . . . . . . . . . . . . . . . . . . 2.'), embedded('B. Net increase or'), embedded('(decrease).')])

@field_rule(target='md.source_documents.2025_form_502x.page_4.field_9', type='money', mode='calculated', provides='itemized_taxes_corrected')
def itemized_taxes_corrected(context):
    no_changes = field(context, 'md.source_documents.2025_form_502x.page_4.field_3', type='boolean')
    if no_changes:
        return no_value(evidence=[embedded('amounts claimed on your original Maryland return, check here and complete Column A'), embedded('and Line 11 of Column C.')])
    ev = [embedded('2. Taxes . . . . . . . . . . . . . . . . . . . . 2.'), embedded('C. Corrected amount.')]
    col_a = field(context, 'md.source_documents.2025_form_502x.page_4.field_7', type='money')
    col_b = field(context, 'md.source_documents.2025_form_502x.page_4.field_8', type='money', blank='zero')
    if col_a is None:
        return no_value(evidence=[embedded('2. Taxes . . . . . . . . . . . . . . . . . . . . 2.'), embedded('C. Corrected amount.')])
    return value(col_a + col_b, evidence=[embedded('2. Taxes . . . . . . . . . . . . . . . . . . . . 2.'), embedded('C. Corrected amount.')])

@field_rule(target='md.source_documents.2025_form_502x.page_4.field_10', type='money', mode='user_entry')
def itemized_interest_original_input(context):
    orig = fact(context, 'itemized_interest_original', type='money', label='Interest - As originally reported or as previously adjusted')
    return value(orig, evidence=[embedded('3. Interest. . . . . . . . . . . . . . . . . . . 3.'), embedded('A. As originally reported or'), embedded('as previously adjusted')])

@field_rule(target='md.source_documents.2025_form_502x.page_4.field_11', type='money', mode='user_entry')
def itemized_interest_net_change_input(context):
    change = fact(context, 'itemized_interest_net_change', type='money', label='Interest - Net increase or (decrease)')
    return value(change, evidence=[embedded('3. Interest. . . . . . . . . . . . . . . . . . . 3.'), embedded('B. Net increase or'), embedded('(decrease).')])

@field_rule(target='md.source_documents.2025_form_502x.page_4.field_12', type='money', mode='calculated', provides='itemized_interest_corrected')
def itemized_interest_corrected(context):
    no_changes = field(context, 'md.source_documents.2025_form_502x.page_4.field_3', type='boolean')
    if no_changes:
        return no_value(evidence=[embedded('amounts claimed on your original Maryland return, check here and complete Column A'), embedded('and Line 11 of Column C.')])
    ev = [embedded('3. Interest. . . . . . . . . . . . . . . . . . . 3.'), embedded('C. Corrected amount.')]
    col_a = field(context, 'md.source_documents.2025_form_502x.page_4.field_10', type='money')
    col_b = field(context, 'md.source_documents.2025_form_502x.page_4.field_11', type='money', blank='zero')
    if col_a is None:
        return no_value(evidence=[embedded('3. Interest. . . . . . . . . . . . . . . . . . . 3.'), embedded('C. Corrected amount.')])
    return value(col_a + col_b, evidence=[embedded('3. Interest. . . . . . . . . . . . . . . . . . . 3.'), embedded('C. Corrected amount.')])

@field_rule(
    target="md.source_documents.2025_form_502x.page_4.field_13",
    type="money",
    mode="user_entry",
)
def itemized_contributions_original_input(context):
    orig = fact(
        context,
        "itemized_contributions_original",
        type="money",
        label="Contributions - As originally reported or as previously adjusted",
    )
    return value(
        orig,
        evidence=[
            embedded("4. Contributions. . . . . . . . . . . . . . . . . 4."),
            embedded("A. As originally reported or"),
            embedded("as previously adjusted"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502x.page_4.field_14",
    type="money",
    mode="user_entry",
)
def itemized_contributions_net_change_input(context):
    change = fact(
        context,
        "itemized_contributions_net_change",
        type="money",
        label="Contributions - Net increase or (decrease)",
    )
    return value(
        change,
        evidence=[
            embedded("4. Contributions. . . . . . . . . . . . . . . . . 4."),
            embedded("B. Net increase or"),
            embedded("(decrease)."),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502x.page_4.field_15",
    type="money",
    mode="calculated",
    provides="itemized_contributions_corrected",
)
def itemized_contributions_corrected(context):
    no_changes = field(
        context,
        "md.source_documents.2025_form_502x.page_4.field_3",
        type="boolean",
    )
    if no_changes:
        return no_value(
            evidence=[
                embedded(
                    "amounts claimed on your original Maryland return, check here and complete Column A"
                ),
                embedded("and Line 11 of Column C."),
            ]
        )
    col_a = field(
        context,
        "md.source_documents.2025_form_502x.page_4.field_13",
        type="money",
    )
    col_b = field(
        context,
        "md.source_documents.2025_form_502x.page_4.field_14",
        type="money",
        blank="zero",
    )
    if col_a is None:
        return no_value(
            evidence=[
                embedded("4. Contributions. . . . . . . . . . . . . . . . . 4."),
                embedded("C. Corrected amount."),
            ]
        )
    return value(
        col_a + col_b,
        evidence=[
            embedded("4. Contributions. . . . . . . . . . . . . . . . . 4."),
            embedded("C. Corrected amount."),
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_502x.page_4.field_16",
    type="money",
    mode="user_entry",
)
def casualty_or_theft_losses_original_input(context):
    orig = fact(
        context,
        "casualty_or_theft_losses_original",
        type="money",
        label="Casualty or theft losses - As originally reported or as previously adjusted",
    )
    return value(
        orig,
        evidence=[
            embedded("5. Casualty or theft losses. . . . . . . . . . . . . . 5."),
            embedded("A. As originally reported or"),
            embedded("as previously adjusted"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502x.page_4.field_17",
    type="money",
    mode="user_entry",
)
def casualty_or_theft_losses_net_change_input(context):
    change = fact(
        context,
        "casualty_or_theft_losses_net_change",
        type="money",
        label="Casualty or theft losses - Net increase or (decrease)",
    )
    return value(
        change,
        evidence=[
            embedded("5. Casualty or theft losses. . . . . . . . . . . . . . 5."),
            embedded("B. Net increase or"),
            embedded("(decrease)."),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502x.page_4.field_18",
    type="money",
    mode="calculated",
    provides="casualty_or_theft_losses_corrected",
)
def casualty_or_theft_losses_corrected(context):
    no_changes = field(
        context,
        "md.source_documents.2025_form_502x.page_4.field_3",
        type="boolean",
    )
    if no_changes:
        return no_value(
            evidence=[
                embedded(
                    "amounts claimed on your original Maryland return, check here and complete Column A"
                ),
                embedded("and Line 11 of Column C."),
            ]
        )
    col_a = field(
        context,
        "md.source_documents.2025_form_502x.page_4.field_16",
        type="money",
    )
    col_b = field(
        context,
        "md.source_documents.2025_form_502x.page_4.field_17",
        type="money",
        blank="zero",
    )
    if col_a is None:
        return no_value(
            evidence=[
                embedded("5. Casualty or theft losses. . . . . . . . . . . . . . 5."),
                embedded("C. Corrected amount."),
            ]
        )
    return value(
        col_a + col_b,
        evidence=[
            embedded("5. Casualty or theft losses. . . . . . . . . . . . . . 5."),
            embedded("C. Corrected amount."),
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_502x.page_4.field_19",
    type="money",
    mode="user_entry",
)
def miscellaneous_deductions_original_input(context):
    orig = fact(
        context,
        "miscellaneous_deductions_original",
        type="money",
        label="Miscellaneous - As originally reported or as previously adjusted",
    )
    return value(
        orig,
        evidence=[
            embedded("6. Miscellaneous. . . . . . . . . . . . . . . . . 6."),
            embedded("A. As originally reported or"),
            embedded("as previously adjusted"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502x.page_4.field_20",
    type="money",
    mode="user_entry",
)
def miscellaneous_deductions_net_change_input(context):
    change = fact(
        context,
        "miscellaneous_deductions_net_change",
        type="money",
        label="Miscellaneous - Net increase or (decrease)",
    )
    return value(
        change,
        evidence=[
            embedded("6. Miscellaneous. . . . . . . . . . . . . . . . . 6."),
            embedded("B. Net increase or"),
            embedded("(decrease)."),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502x.page_4.field_21",
    type="money",
    mode="calculated",
    provides="miscellaneous_deductions_corrected",
)
def miscellaneous_deductions_corrected(context):
    no_changes = field(
        context,
        "md.source_documents.2025_form_502x.page_4.field_3",
        type="boolean",
    )
    if no_changes:
        return no_value(
            evidence=[
                embedded(
                    "amounts claimed on your original Maryland return, check here and complete Column A"
                ),
                embedded("and Line 11 of Column C."),
            ]
        )
    col_a = field(
        context,
        "md.source_documents.2025_form_502x.page_4.field_19",
        type="money",
    )
    col_b = field(
        context,
        "md.source_documents.2025_form_502x.page_4.field_20",
        type="money",
        blank="zero",
    )
    if col_a is None:
        return no_value(
            evidence=[
                embedded("6. Miscellaneous. . . . . . . . . . . . . . . . . 6."),
                embedded("C. Corrected amount."),
            ]
        )
    return value(
        col_a + col_b,
        evidence=[
            embedded("6. Miscellaneous. . . . . . . . . . . . . . . . . 6."),
            embedded("C. Corrected amount."),
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_502x.page_4.field_22",
    type="money",
    mode="user_entry",
)
def total_federal_itemized_deductions_original_input(context):
    orig = fact(
        context,
        "total_federal_itemized_deductions_original",
        type="money",
        label="Enter total itemized deductions from federal Schedule A. - As originally reported or as previously adjusted",
    )
    return value(
        orig,
        evidence=[
            embedded("7. Enter total itemized deductions from federal Schedule A. ► 7."),
            embedded("A. As originally reported or"),
            embedded("as previously adjusted"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502x.page_4.field_23",
    type="money",
    mode="user_entry",
)
def total_federal_itemized_deductions_net_change_input(context):
    change = fact(
        context,
        "total_federal_itemized_deductions_net_change",
        type="money",
        label="Enter total itemized deductions from federal Schedule A. - Net increase or (decrease)",
    )
    return value(
        change,
        evidence=[
            embedded("7. Enter total itemized deductions from federal Schedule A. ► 7."),
            embedded("B. Net increase or"),
            embedded("(decrease)."),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502x.page_4.field_24",
    type="money",
    mode="calculated",
    provides="total_federal_itemized_deductions_corrected",
)
def total_federal_itemized_deductions_corrected(context):
    no_changes = field(
        context,
        "md.source_documents.2025_form_502x.page_4.field_3",
        type="boolean",
    )
    if no_changes:
        return no_value(
            evidence=[
                embedded(
                    "amounts claimed on your original Maryland return, check here and complete Column A"
                ),
                embedded("and Line 11 of Column C."),
            ]
        )
    col_a = field(
        context,
        "md.source_documents.2025_form_502x.page_4.field_22",
        type="money",
    )
    col_b = field(
        context,
        "md.source_documents.2025_form_502x.page_4.field_23",
        type="money",
        blank="zero",
    )
    if col_a is None:
        return no_value(
            evidence=[
                embedded("7. Enter total itemized deductions from federal Schedule A. ► 7."),
                embedded("C. Corrected amount."),
            ]
        )
    return value(
        col_a + col_b,
        evidence=[
            embedded("7. Enter total itemized deductions from federal Schedule A. ► 7."),
            embedded("C. Corrected amount."),
        ],
    )

@field_rule(target='md.source_documents.2025_form_502x.page_4.field_25', type='money', mode='user_entry')
def itemized_state_and_local_income_taxes_original_input(context):
    orig = fact(context, 'itemized_state_and_local_income_taxes_original', type='money', label='Enter state and local income taxes included on Line 2 or from worksheet (See Instruction 4.). - As originally reported or as previously adjusted')
    return value(orig, evidence=[embedded('8. Enter state and local income taxes included on Line 2'), embedded('or from worksheet (See Instruction 4.). . . . . . . ► 8.'), embedded('A. As originally reported or'), embedded('as previously adjusted')])

@field_rule(target='md.source_documents.2025_form_502x.page_4.field_26', type='money', mode='user_entry')
def itemized_state_and_local_income_taxes_net_change_input(context):
    change = fact(context, 'itemized_state_and_local_income_taxes_net_change', type='money', label='Enter state and local income taxes included on Line 2 or from worksheet (See Instruction 4.). - Net increase or (decrease)')
    return value(change, evidence=[embedded('8. Enter state and local income taxes included on Line 2'), embedded('or from worksheet (See Instruction 4.). . . . . . . ► 8.'), embedded('B. Net increase or'), embedded('(decrease).')])

@field_rule(target='md.source_documents.2025_form_502x.page_4.field_27', type='money', mode='calculated', provides='itemized_state_and_local_income_taxes_corrected')
def itemized_state_and_local_income_taxes_corrected(context):
    no_changes = field(context, 'md.source_documents.2025_form_502x.page_4.field_3', type='boolean')
    if no_changes:
        return no_value(evidence=[embedded('amounts claimed on your original Maryland return, check here and complete Column A'), embedded('and Line 11 of Column C.')])
    col_a = field(context, 'md.source_documents.2025_form_502x.page_4.field_25', type='money')
    col_b = field(context, 'md.source_documents.2025_form_502x.page_4.field_26', type='money', blank='zero')
    ev = [embedded('8. Enter state and local income taxes included on Line 2'), embedded('or from worksheet (See Instruction 4.). . . . . . . ► 8.'), embedded('C. Corrected amount.')]
    if col_a is None:
        return no_value(evidence=[embedded('8. Enter state and local income taxes included on Line 2'), embedded('or from worksheet (See Instruction 4.). . . . . . . ► 8.'), embedded('C. Corrected amount.')])
    return value(col_a + col_b, evidence=[embedded('8. Enter state and local income taxes included on Line 2'), embedded('or from worksheet (See Instruction 4.). . . . . . . ► 8.'), embedded('C. Corrected amount.')])

@field_rule(target='md.source_documents.2025_form_502x.page_4.field_28', type='money', mode='calculated', provides='net_itemized_deductions_original')
def net_itemized_deductions_original(context):
    ev = [embedded('9. Net deductions (Subtract Line 8 from Line 7.). . . . . ► 9.'), embedded('A. As originally reported or'), embedded('as previously adjusted')]
    line_7 = field(context, 'md.source_documents.2025_form_502x.page_4.field_22', type='money')
    if line_7 is None:
        return no_value(evidence=[embedded('9. Net deductions (Subtract Line 8 from Line 7.). . . . . ► 9.'), embedded('A. As originally reported or'), embedded('as previously adjusted')])
    line_8 = field(context, 'md.source_documents.2025_form_502x.page_4.field_25', type='money', blank='zero')
    return value(line_7 - line_8, evidence=[embedded('9. Net deductions (Subtract Line 8 from Line 7.). . . . . ► 9.'), embedded('A. As originally reported or'), embedded('as previously adjusted')])

@field_rule(target='md.source_documents.2025_form_502x.page_4.field_29', type='money', mode='calculated', provides='net_itemized_deductions_net_change')
def net_itemized_deductions_net_change(context):
    no_changes = field(context, 'md.source_documents.2025_form_502x.page_4.field_3', type='boolean')
    if no_changes:
        return no_value(evidence=[embedded('amounts claimed on your original Maryland return, check here and complete Column A'), embedded('and Line 11 of Column C.')])
    ev = [embedded('9. Net deductions (Subtract Line 8 from Line 7.). . . . . ► 9.'), embedded('B. Net increase or'), embedded('(decrease).')]
    line_7_b = field(context, 'md.source_documents.2025_form_502x.page_4.field_23', type='money')
    line_8_b = field(context, 'md.source_documents.2025_form_502x.page_4.field_26', type='money')
    if line_7_b is None and line_8_b is None:
        return no_value(evidence=[embedded('9. Net deductions (Subtract Line 8 from Line 7.). . . . . ► 9.'), embedded('B. Net increase or'), embedded('(decrease).')])
    val_7 = field(context, 'md.source_documents.2025_form_502x.page_4.field_23', type='money', blank='zero')
    val_8 = field(context, 'md.source_documents.2025_form_502x.page_4.field_26', type='money', blank='zero')
    return value(val_7 - val_8, evidence=[embedded('9. Net deductions (Subtract Line 8 from Line 7.). . . . . ► 9.'), embedded('B. Net increase or'), embedded('(decrease).')])

@field_rule(target='md.source_documents.2025_form_502x.page_4.field_30', type='money', mode='calculated', provides='net_itemized_deductions_corrected')
def net_itemized_deductions_corrected(context):
    no_changes = field(context, 'md.source_documents.2025_form_502x.page_4.field_3', type='boolean')
    if no_changes:
        return no_value(evidence=[embedded('amounts claimed on your original Maryland return, check here and complete Column A'), embedded('and Line 11 of Column C.')])
    ev = [embedded('9. Net deductions (Subtract Line 8 from Line 7.). . . . . ► 9.'), embedded('C. Corrected amount.')]
    line_7_c = field(context, 'md.source_documents.2025_form_502x.page_4.field_24', type='money')
    if line_7_c is not None:
        line_8_c = field(context, 'md.source_documents.2025_form_502x.page_4.field_27', type='money', blank='zero')
        return value(line_7_c - line_8_c, evidence=[embedded('9. Net deductions (Subtract Line 8 from Line 7.). . . . . ► 9.'), embedded('C. Corrected amount.')])
    col_a = field(context, 'md.source_documents.2025_form_502x.page_4.field_28', type='money')
    col_b = field(context, 'md.source_documents.2025_form_502x.page_4.field_29', type='money', blank='zero')
    if col_a is not None:
        return value(col_a + col_b, evidence=[embedded('9. Net deductions (Subtract Line 8 from Line 7.). . . . . ► 9.'), embedded('C. Corrected amount.')])
    return no_value(evidence=[embedded('9. Net deductions (Subtract Line 8 from Line 7.). . . . . ► 9.'), embedded('C. Corrected amount.')])

@field_rule(target='md.source_documents.2025_form_502x.page_4.field_31', type='money', mode='user_entry')
def itemized_deduction_phaseout_amount_original_input(context):
    orig = fact(context, 'itemized_deduction_phaseout_amount_original', type='money', label='Itemized deduction phaseout amount - As originally reported or as previously adjusted')
    if orig is None:
        return no_value(evidence=[embedded('10. Itemized deduction phaseout amount. . . . . . . . 10.'), embedded('A. As originally reported or'), embedded('as previously adjusted')])
    return value(orig, evidence=[embedded('10. Itemized deduction phaseout amount. . . . . . . . 10.'), embedded('A. As originally reported or'), embedded('as previously adjusted')])

@field_rule(target='md.source_documents.2025_form_502x.page_4.field_32', type='money', mode='calculated', provides='itemized_deduction_phaseout_amount_corrected')
def itemized_deduction_phaseout_amount_corrected_calc(context):
    ev_line = embedded('10. Itemized deduction phaseout amount. . . . . . . . 10.')
    ev_col = embedded('C. Corrected amount.')
    ev_no_changes = instruction('md.source_documents.2025_form_502x.section_0013', 'If you are not making any changes to your\ndeductions as previously reported, complete Column A only\nand enter the total on Line 11 of Column C.')
    ev_phaseout = instruction('md.source_documents.2025_form_502x.section_0013', 'If your federal adjusted gross income exceeds $200,000\n($100,000 for married individuals filing separately), then your\nitemized deduction is subject to phaseout. Recalculate your\nitemized deduction phaseout by completing Work\xadsheet 14A in\nthe resident booklet and enter the phaseout amount on Line 10.')
    ev = [ev_line, ev_col, ev_phaseout]
    no_changes = field(context, 'md.source_documents.2025_form_502x.page_4.field_3', type='boolean')
    if no_changes:
        return no_value(evidence=[ev_line, ev_col, ev_no_changes])
    status = choice(context, 'amended_filing_status', label='Amended filing status', options={'dependent_taxpayer': 'Dependent taxpayer', 'head_of_household': 'Head of household', 'married_filing_jointly': 'Married filing joint return or spouse had no income', 'married_filing_separately': 'Married filing separately', 'qualifying_surviving_spouse': 'Qualifying Surviving Spouse with dependent child', 'single': 'Single'})
    if status is None:
        status = choice(context, 'original_filing_status', label='Original filing status', options={'dependent_taxpayer': 'Dependent taxpayer', 'head_of_household': 'Head of household', 'married_filing_jointly': 'Married filing joint return or spouse had no income', 'married_filing_separately': 'Married filing separately', 'qualifying_surviving_spouse': 'Qualifying Surviving Spouse with dependent child', 'single': 'Single'})
    if status is None:
        status = choice(context, 'filing_status', label='Filing status', options={'dependent_taxpayer': 'Dependent taxpayer', 'head_of_household': 'Head of household', 'married_filing_jointly': 'Married filing jointly', 'married_filing_separately': 'Married filing separately', 'qualifying_surviving_spouse': 'Qualifying surviving spouse', 'single': 'Single'})
    if status == 'married_filing_separately':
        threshold = dollars(100000)
    else:
        threshold = dollars(200000)
    fagi = field(context, 'md.source_documents.2025_form_502x.page_2.field_5', type='money')
    if fagi is None:
        fagi = field(context, 'md.source_documents.2025_form_502x.page_3.field_77', type='money')
    if fagi is None:
        return no_value(evidence=[ev_line, ev_col, ev_phaseout])
    if fagi <= threshold:
        return value(dollars(0), evidence=[ev_line, ev_col, ev_phaseout])
    phaseout_ws = fact(context, 'worksheet_14a_itemized_deduction_phaseout', type='money', label='Itemized deduction phaseout from Worksheet 14A (Resident Booklet)', description='Enter the itemized deduction phaseout amount calculated on Worksheet 14A in the Maryland resident tax booklet.')
    if phaseout_ws is None:
        phaseout_ws = round_dollars((fagi - threshold) * 0.075)
    net_deductions = field(context, 'md.source_documents.2025_form_502x.page_4.field_30', type='money')
    if net_deductions is not None and phaseout_ws > net_deductions:
        return value(net_deductions, evidence=[ev_line, ev_col, ev_phaseout])
    return value(phaseout_ws, evidence=[ev_line, ev_col, ev_phaseout])
    col_a = field(context, 'md.source_documents.2025_form_502x.page_4.field_31', type='money')
    if col_a is not None:
        return value(col_a, evidence=[ev_line, ev_col, ev_phaseout])
    return no_value(evidence=[ev_line, ev_col, ev_phaseout])

@field_rule(target='md.source_documents.2025_form_502x.page_4.field_33', type='money', mode='calculated', provides='itemized_deduction_phaseout_amount_net_change')
def itemized_deduction_phaseout_amount_net_change_calc(context):
    no_changes = field(context, 'md.source_documents.2025_form_502x.page_4.field_3', type='boolean')
    if no_changes:
        return no_value(evidence=[embedded('amounts claimed on your original Maryland return, check here and complete Column A'), instruction('md.source_documents.2025_form_502x.section_0013', 'If you are not making any changes to your\ndeductions as previously reported, complete Column A only\nand enter the total on Line 11 of Column C.')])
    ev_line = embedded('10. Itemized deduction phaseout amount.')
    ev_col = embedded('(decrease).')
    ev_instr = instruction('md.source_documents.2025_form_502x.section_0013', 'Enter any increase (or\ndecrease) in Column B and enter the corrected amounts in\nColumn C.')
    ev = [ev_line, ev_col, ev_instr]
    col_c = field(context, 'md.source_documents.2025_form_502x.page_4.field_32', type='money')
    if col_c is None:
        return no_value(evidence=[ev_line, ev_col, ev_instr])
    val_a = field(context, 'md.source_documents.2025_form_502x.page_4.field_31', type='money', blank='zero')
    diff = col_c - val_a
    if diff == dollars(0):
        return no_value(evidence=[ev_line, ev_col, ev_instr])
    return value(diff, evidence=[ev_line, ev_col, ev_instr])

@field_rule(target='md.source_documents.2025_form_502x.page_4.field_34', type='money', mode='calculated', provides='total_maryland_deductions_original')
def total_maryland_deductions_original_calc(context):
    ev = [embedded('11. Total Maryland deductions (Subtract Line 10 from Line 9.)'), embedded('A. As originally reported or'), embedded('as previously adjusted')]
    line_9 = field(context, 'md.source_documents.2025_form_502x.page_4.field_28', type='money')
    if line_9 is None:
        return no_value(evidence=[embedded('11. Total Maryland deductions (Subtract Line 10 from Line 9.)'), embedded('A. As originally reported or'), embedded('as previously adjusted')])
    line_10 = field(context, 'md.source_documents.2025_form_502x.page_4.field_31', type='money', blank='zero')
    return value(line_9 - line_10, evidence=[embedded('11. Total Maryland deductions (Subtract Line 10 from Line 9.)'), embedded('A. As originally reported or'), embedded('as previously adjusted')])

@field_rule(target='md.source_documents.2025_form_502x.page_4.field_35', type='money', mode='calculated', provides='total_maryland_deductions_net_change')
def total_maryland_deductions_net_change_calc(context):
    no_changes = field(context, 'md.source_documents.2025_form_502x.page_4.field_3', type='boolean')
    if no_changes:
        return no_value(evidence=[embedded('amounts claimed on your original Maryland return, check here and complete Column A'), instruction('md.source_documents.2025_form_502x.section_0013', 'If you are not making any changes to your\ndeductions as previously reported, complete Column A only\nand enter the total on Line 11 of Column C.')])
    ev_line = embedded('11. Total Maryland deductions (Subtract Line 10 from Line 9.)')
    ev_col1 = embedded('B. Net increase or')
    ev_col2 = embedded('(decrease).')
    ev_instr = instruction('md.source_documents.2025_form_502x.section_0015', 'In Column B, enter the net increase or net decrease for each\nline you are changing.')
    ev = [ev_line, ev_col1, ev_col2, ev_instr]
    col_a = field(context, 'md.source_documents.2025_form_502x.page_4.field_34', type='money')
    col_c = field(context, 'md.source_documents.2025_form_502x.page_4.field_36', type='money')
    if col_a is None or col_c is None:
        return no_value(evidence=[ev_line, ev_col1, ev_col2, ev_instr])
    diff = col_c - col_a
    if diff == dollars(0):
        return no_value(evidence=[ev_line, ev_col1, ev_col2, ev_instr])
    return value(diff, evidence=[ev_line, ev_col1, ev_col2, ev_instr])

@field_rule(target='md.source_documents.2025_form_502x.page_4.field_36', type='money', mode='calculated', provides='total_maryland_deductions_corrected')
def total_maryland_deductions_corrected_calc(context):
    ev_line = embedded('11. Total Maryland deductions (Subtract Line 10 from Line 9.)')
    ev_ref = embedded('(Part-year residents and nonresidents see Instructions 13 & 14.)')
    ev_col = embedded('C. Corrected amount.')
    ev_no_changes = instruction('md.source_documents.2025_form_502x.section_0013', 'If you are not making any changes to your\ndeductions as previously reported, complete Column A only\nand enter the total on Line 11 of Column C.')
    ev_prorate = instruction('md.source_documents.2025_form_502x.section_0024', 'Enter the prorated amount on Line 11 (column c) of Part II, Line\n6 (column c) of Part I, and check the ITEMIZED DEDUCTION\nMETHOD box.')
    ev_factor = instruction('md.source_documents.2025_form_502x.section_0024', 'Divide your Maryland adjusted gross income (Line\n5) by your federal adjusted gross income (Line 1) to figure the\npercentage of Maryland income to total income.')
    ev_factor_rules = instruction('md.source_documents.2025_form_502x.section_0024', 'The factor cannot\nexceed 1 (100%) and cannot be less than zero (0%). If Line 5 is\n0 or less, the factor is 0. If Line 5 is greater than 0 and Line 1\nis 0 or less, the factor is 1.')
    ev = [ev_line, ev_ref, ev_col, ev_no_changes, ev_prorate, ev_factor, ev_factor_rules]
    no_changes = field(context, 'md.source_documents.2025_form_502x.page_4.field_3', type='boolean')
    if no_changes:
        col_a = field(context, 'md.source_documents.2025_form_502x.page_4.field_34', type='money')
        if col_a is not None:
            return value(col_a, evidence=[ev_line, ev_ref, ev_col, ev_no_changes, ev_prorate, ev_factor, ev_factor_rules])
        return no_value(evidence=[ev_line, ev_ref, ev_col, ev_no_changes, ev_prorate, ev_factor, ev_factor_rules])
    line_9_c = field(context, 'md.source_documents.2025_form_502x.page_4.field_30', type='money')
    if line_9_c is None:
        return no_value(evidence=[ev_line, ev_ref, ev_col, ev_no_changes, ev_prorate, ev_factor, ev_factor_rules])
    line_10_c = field(context, 'md.source_documents.2025_form_502x.page_4.field_32', type='money', blank='zero')
    total_deductions = line_9_c - line_10_c
    res_status = choice(context, 'residency_status', label='Residency status', options={'full_year_resident': 'Full-year resident', 'nonresident': 'Nonresident', 'part_year_resident': 'Part-year resident'})
    if res_status in ('part_year_resident', 'nonresident'):
        line_5 = field(context, 'md.source_documents.2025_form_502x.page_2.field_28', type='money')
        line_1 = field(context, 'md.source_documents.2025_form_502x.page_2.field_5', type='money')
        if line_5 is None or line_1 is None:
            return no_value(evidence=[ev_line, ev_ref, ev_col, ev_no_changes, ev_prorate, ev_factor, ev_factor_rules])
        if line_5 <= 0:
            factor = 0.0
        elif line_1 <= 0:
            factor = 1.0
        else:
            factor = min(1.0, line_5 / line_1)
        return value(round_dollars(total_deductions * factor), evidence=[ev_line, ev_ref, ev_col, ev_no_changes, ev_prorate, ev_factor, ev_factor_rules])
    return value(total_deductions, evidence=[ev_line, ev_ref, ev_col, ev_no_changes, ev_prorate, ev_factor, ev_factor_rules])

@field_rule(target='md.source_documents.2025_form_502x.page_4.field_37', type='text', mode='user_entry')
def explanation_of_changes_input(context):
    explanation = fact(context, 'explanation_of_changes', type='text', label='Explanation of changes to income, deductions, and credits')
    return value(explanation, evidence=[embedded('III. EXPLANATION OF CHANGES TO INCOME, DEDUCTIONS AND CREDITS:\u2002 Enter the line number from page 2 for each item you are changing'), embedded('and give the reason for each change. Attach any required supporting forms and schedules for items changed.')])

@field_rule(target='md.source_documents.2025_form_502x.page_4.field_38', type='boolean', mode='user_entry')
def authorize_preparer_to_discuss_input(context):
    auth = fact(context, 'authorize_preparer_to_discuss', type='boolean', label='Authorize preparer to discuss return')
    return value(auth, evidence=[embedded('Check here ► if you authorize your preparer to discuss this return with us.')])

@field_rule(
    target="md.source_documents.2025_form_502x.page_4.field_39",
    type="date",
    mode="user_entry",
)
def taxpayer_signature_date_input(context):
    sig_date = fact(
        context,
        "taxpayer_signature_date",
        type="date",
        label="Your signature Date",
    )
    return value(
        sig_date,
        evidence=[
            embedded("Your signature"),
            embedded("Date"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502x.page_4.field_40",
    type="date",
    mode="user_entry",
)
def spouse_signature_date_input(context):
    sig_date = fact(
        context,
        "spouse_signature_date",
        type="date",
        label="Spouse’s signature Date",
    )
    return value(
        sig_date,
        evidence=[
            embedded("Spouse’s signature"),
            embedded("Date"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502x.page_4.field_41",
    type="text",
    mode="user_entry",
)
def preparer_or_firm_name_input(context):
    name = fact(
        context,
        "preparer_or_firm_name",
        type="text",
        label="Printed name of the preparer/Firm's name",
    )
    return value(
        name,
        evidence=[embedded("Printed name of the preparer/Firm's name")],
    )


@field_rule(
    target="md.source_documents.2025_form_502x.page_4.field_42",
    type="text",
    mode="user_entry",
)
def preparer_or_firm_street_address_input(context):
    address = fact(
        context,
        "preparer_or_firm_street_address",
        type="text",
        label="Street address of preparer/Firm",
    )
    return value(
        address,
        evidence=[embedded("Street address of preparer/Firm")],
    )


@field_rule(
    target="md.source_documents.2025_form_502x.page_4.field_43",
    type="text",
    mode="user_entry",
)
def preparer_city_state_zip_input(context):
    city_state_zip = fact(
        context,
        "preparer_city_state_zip",
        type="text",
        label="City, State, ZIP + 4",
    )
    return value(
        city_state_zip,
        evidence=[embedded("City, State, ZIP + 4")],
    )

@field_rule(
    target="md.source_documents.2025_form_502x.page_4.field_44",
    type="text",
    mode="user_entry",
)
def preparer_phone_number_input(context):
    phone = fact(
        context,
        "preparer_phone_number",
        type="text",
        label="Telephone number of preparer",
    )
    return value(
        phone,
        evidence=[embedded("Telephone number of preparer")],
    )


@field_rule(
    target="md.source_documents.2025_form_502x.page_4.field_45",
    type="text",
    mode="user_entry",
)
def preparer_ptin_input(context):
    ptin = fact(
        context,
        "preparer_ptin",
        type="text",
        label="Preparer’s PTIN (Required by Law)",
    )
    return value(
        ptin,
        evidence=[embedded("Preparer’s PTIN (Required by Law)")],
    )
