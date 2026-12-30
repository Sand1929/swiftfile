@field_rule(target='md.source_documents.2025_form_502.page_1.field_1', type='text', mode='user_entry')
def fiscal_year_begin_date(context):
    begin_date = fact(context, 'fiscal_year_begin_date', type='text', label='Fiscal year beginning date', description='If filing a fiscal year return, enter the beginning date of the fiscal year that begins during calendar year 2025.')
    ev = [embedded('OR FISCAL YEAR BEGINNING'), instruction('md.source_documents.2025_resident_booklet.section_0122', 'To file a fiscal year return, complete the fiscal year information\nat the top of Form 502, and print “FY” in bold letters in the\nupper left hand corner of the form.')]
    if begin_date is None:
        return no_value(evidence=[embedded('OR FISCAL YEAR BEGINNING'), instruction('md.source_documents.2025_resident_booklet.section_0122', 'To file a fiscal year return, complete the fiscal year information\nat the top of Form 502, and print “FY” in bold letters in the\nupper left hand corner of the form.')])
    return value(begin_date, evidence=[embedded('OR FISCAL YEAR BEGINNING'), instruction('md.source_documents.2025_resident_booklet.section_0122', 'To file a fiscal year return, complete the fiscal year information\nat the top of Form 502, and print “FY” in bold letters in the\nupper left hand corner of the form.')])

@field_rule(target='md.source_documents.2025_form_502.page_1.field_2', type='date', mode='user_entry')
def fiscal_year_end_date(context):
    end_date = fact(context, 'fiscal_year_end_date', type='date', label='Fiscal year ending date', description='If filing a fiscal year return, enter the ending date of the fiscal year.')
    ev = [embedded('2025, ENDING'), instruction('md.source_documents.2025_resident_booklet.section_0122', 'To file a fiscal year return, complete the fiscal year information\nat the top of Form 502, and print “FY” in bold letters in the\nupper left hand corner of the form.')]
    if end_date is None:
        return no_value(evidence=[embedded('2025, ENDING'), instruction('md.source_documents.2025_resident_booklet.section_0122', 'To file a fiscal year return, complete the fiscal year information\nat the top of Form 502, and print “FY” in bold letters in the\nupper left hand corner of the form.')])
    return value(end_date, evidence=[embedded('2025, ENDING'), instruction('md.source_documents.2025_resident_booklet.section_0122', 'To file a fiscal year return, complete the fiscal year information\nat the top of Form 502, and print “FY” in bold letters in the\nupper left hand corner of the form.')])

@field_rule(target='md.source_documents.2025_form_502.page_1.field_3', type='text', mode='user_entry')
def taxpayer_social_security_number(context):
    ssn = fact(context, 'taxpayer_ssn', type='text', label='Your Social Security Number', description='Enter your valid Social Security Number (or ITIN if you do not have and are not eligible for an SSN).')
    ev = [embedded('Your Social Security Number'), instruction('md.source_documents.2025_resident_booklet.section_0034', 'It is important that you enter each digit of your Social\nSecurity number in the space provided at the top of your\ntax return.')]
    if ssn is None:
        return no_value(evidence=[embedded('Your Social Security Number'), instruction('md.source_documents.2025_resident_booklet.section_0034', 'It is important that you enter each digit of your Social\nSecurity number in the space provided at the top of your\ntax return.')])
    return value(ssn, evidence=[embedded('Your Social Security Number'), instruction('md.source_documents.2025_resident_booklet.section_0034', 'It is important that you enter each digit of your Social\nSecurity number in the space provided at the top of your\ntax return.')])

@field_rule(target='md.source_documents.2025_form_502.page_1.field_4', type='text', mode='user_entry')
def spouse_social_security_number(context):
    ssn = fact(context, 'spouse_ssn', type='text', label="Spouse's Social Security Number", description="Enter your spouse's valid Social Security Number or ITIN (or 999-00-9999 if your spouse does not have and is not required to have an SSN or ITIN, for Form 502 only).")
    ev = [embedded("Spouse's Social Security Number"), instruction('md.source_documents.2025_resident_booklet.section_0034', 'It is important that you enter each digit of your Social\nSecurity number in the space provided at the top of your\ntax return.')]
    if ssn is None:
        return no_value(evidence=[embedded("Spouse's Social Security Number"), instruction('md.source_documents.2025_resident_booklet.section_0034', 'It is important that you enter each digit of your Social\nSecurity number in the space provided at the top of your\ntax return.')])
    return value(ssn, evidence=[embedded("Spouse's Social Security Number"), instruction('md.source_documents.2025_resident_booklet.section_0034', 'It is important that you enter each digit of your Social\nSecurity number in the space provided at the top of your\ntax return.')])

@field_rule(target='md.source_documents.2025_form_502.page_1.field_5', type='text', mode='user_entry')
def taxpayer_first_name(context):
    first_name = fact(context, 'taxpayer_first_name', type='text', label='Your first name', description="Enter your first name exactly as entered on your federal tax return (and preceded by 'Estate of' if filed by a personal representative for a decedent).")
    ev = [embedded('Your First Name'), instruction('md.source_documents.2025_resident_booklet.section_0033', 'Enter your name exactly as entered on your federal tax return.')]
    if first_name is None:
        return no_value(evidence=[embedded('Your First Name'), instruction('md.source_documents.2025_resident_booklet.section_0033', 'Enter your name exactly as entered on your federal tax return.')])
    return value(first_name, evidence=[embedded('Your First Name'), instruction('md.source_documents.2025_resident_booklet.section_0033', 'Enter your name exactly as entered on your federal tax return.')])

@field_rule(
    target="md.source_documents.2025_form_502.page_1.field_6",
    type="text",
    mode="user_entry",
)
def taxpayer_middle_initial(context):
    mi = fact(
        context,
        "taxpayer_middle_initial",
        type="text",
        label="Your middle initial",
    )
    if mi is None:
        return no_value(evidence=[embedded("MI")])
    return value(mi, evidence=[embedded("MI")])


@field_rule(
    target="md.source_documents.2025_form_502.page_1.field_7",
    type="text",
    mode="user_entry",
)
def taxpayer_last_name(context):
    last_name = fact(
        context,
        "taxpayer_last_name",
        type="text",
        label="Your Last Name",
    )
    if last_name is None:
        return no_value(evidence=[embedded("Your Last Name")])
    return value(last_name, evidence=[embedded("Your Last Name")])


@field_rule(
    target="md.source_documents.2025_form_502.page_1.field_8",
    type="text",
    mode="user_entry",
)
def spouse_first_name(context):
    first_name = fact(
        context,
        "spouse_first_name",
        type="text",
        label="Spouse's First Name",
    )
    if first_name is None:
        return no_value(evidence=[embedded("Spouse's First Name")])
    return value(first_name, evidence=[embedded("Spouse's First Name")])


@field_rule(
    target="md.source_documents.2025_form_502.page_1.field_9",
    type="text",
    mode="user_entry",
)
def spouse_middle_initial(context):
    mi = fact(
        context,
        "spouse_middle_initial",
        type="text",
        label="Spouse's middle initial",
    )
    if mi is None:
        return no_value(evidence=[embedded("MI")])
    return value(mi, evidence=[embedded("MI")])


@field_rule(
    target="md.source_documents.2025_form_502.page_1.field_10",
    type="text",
    mode="user_entry",
)
def spouse_last_name(context):
    last_name = fact(
        context,
        "spouse_last_name",
        type="text",
        label="Spouse's Last Name",
    )
    if last_name is None:
        return no_value(evidence=[embedded("Spouse's Last Name")])
    return value(last_name, evidence=[embedded("Spouse's Last Name")])

@field_rule(
    target="md.source_documents.2025_form_502.page_1.field_11",
    type="text",
    mode="user_entry",
)
def mailing_address_line_1(context):
    address = fact(
        context,
        "mailing_address_line_1",
        type="text",
        label="Current Mailing Address Line 1 (Street No. and Street Name or PO Box)",
    )
    if address is None:
        return no_value(
            evidence=[
                embedded(
                    "Current Mailing Address Line 1 (Street No. and Street Name or PO Box)"
                )
            ]
        )
    return value(
        address,
        evidence=[
            embedded(
                "Current Mailing Address Line 1 (Street No. and Street Name or PO Box)"
            )
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502.page_1.field_12",
    type="text",
    mode="user_entry",
)
def mailing_address_line_2(context):
    address = fact(
        context,
        "mailing_address_line_2",
        type="text",
        label="Current Mailing Address Line 2 (Apt No., Suite No., Floor No.)",
    )
    if address is None:
        return no_value(
            evidence=[
                embedded(
                    "Current Mailing Address Line 2 (Apt No., Suite No., Floor No.)"
                )
            ]
        )
    return value(
        address,
        evidence=[
            embedded(
                "Current Mailing Address Line 2 (Apt No., Suite No., Floor No.)"
            )
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502.page_1.field_13",
    type="text",
    mode="user_entry",
)
def mailing_address_city(context):
    city = fact(
        context,
        "mailing_address_city",
        type="text",
        label="City or Town",
    )
    if city is None:
        return no_value(evidence=[embedded("City or Town")])
    return value(city, evidence=[embedded("City or Town")])


@field_rule(
    target="md.source_documents.2025_form_502.page_1.field_14",
    type="text",
    mode="user_entry",
)
def mailing_address_state(context):
    state = fact(
        context,
        "mailing_address_state",
        type="text",
        label="State",
    )
    if state is None:
        return no_value(evidence=[embedded("State")])
    return value(state, evidence=[embedded("State")])


@field_rule(
    target="md.source_documents.2025_form_502.page_1.field_15",
    type="text",
    mode="user_entry",
)
def mailing_address_zip(context):
    zip_code = fact(
        context,
        "mailing_address_zip",
        type="text",
        label="ZIP Code + 4",
    )
    if zip_code is None:
        return no_value(evidence=[embedded("ZIP Code + 4")])
    return value(zip_code, evidence=[embedded("ZIP Code + 4")])

@field_rule(
    target="md.source_documents.2025_form_502.page_1.field_16",
    type="text",
    mode="user_entry",
)
def mailing_address_foreign_country(context):
    country = fact(
        context,
        "mailing_address_foreign_country",
        type="text",
        label="Foreign Country Name",
    )
    if country is None:
        return no_value(evidence=[embedded("Foreign Country Name")])
    return value(country, evidence=[embedded("Foreign Country Name")])


@field_rule(
    target="md.source_documents.2025_form_502.page_1.field_17",
    type="text",
    mode="user_entry",
)
def mailing_address_foreign_province(context):
    province = fact(
        context,
        "mailing_address_foreign_province",
        type="text",
        label="Foreign Province/State/County",
    )
    if province is None:
        return no_value(evidence=[embedded("Foreign Province/State/County")])
    return value(province, evidence=[embedded("Foreign Province/State/County")])


@field_rule(
    target="md.source_documents.2025_form_502.page_1.field_18",
    type="text",
    mode="user_entry",
)
def mailing_address_foreign_postal_code(context):
    postal_code = fact(
        context,
        "mailing_address_foreign_postal_code",
        type="text",
        label="Foreign Postal Code",
    )
    if postal_code is None:
        return no_value(evidence=[embedded("Foreign Postal Code")])
    return value(postal_code, evidence=[embedded("Foreign Postal Code")])

@field_rule(target='md.source_documents.2025_form_502.page_1.field_19', type='text', mode='calculated', provides='political_subdivision_code')
def political_subdivision_code(context):
    county = fact(context, 'physical_address_county', type='text', label='Maryland County')
    subdivision = fact(context, 'political_subdivision_name', type='text', label='Maryland Political Subdivision')
    ev = [embedded('4 Digit Political Subdivision Code (See Instruction 6)'), instruction('md.source_documents.2025_resident_booklet.section_0035', 'Find your 4-Digit Political Subdivision Code in the LIST')]
    if county is None or subdivision is None:
        return no_value(evidence=[embedded('4 Digit Political Subdivision Code (See Instruction 6)'), instruction('md.source_documents.2025_resident_booklet.section_0035', 'Find your 4-Digit Political Subdivision Code in the LIST')])
    code = lookup(context, 'md.form502.political_subdivision_codes', keys=[county, subdivision], type='text', column='political_subdivision_code')
    if code is None:
        return no_value(evidence=[embedded('4 Digit Political Subdivision Code (See Instruction 6)'), instruction('md.source_documents.2025_resident_booklet.section_0035', 'Find your 4-Digit Political Subdivision Code in the LIST')])
    return value(code, evidence=[embedded('4 Digit Political Subdivision Code (See Instruction 6)'), instruction('md.source_documents.2025_resident_booklet.section_0035', 'Find your 4-Digit Political Subdivision Code in the LIST')])

@field_rule(
    target="md.source_documents.2025_form_502.page_1.field_20",
    type="text",
    mode="user_entry",
)
def maryland_political_subdivision(context):
    subdivision = fact(
        context,
        "political_subdivision_name",
        type="text",
        label="Maryland Political Subdivision",
    )
    if subdivision is None:
        return no_value(
            evidence=[embedded("Maryland Political Subdivision (See Instruction 6)")]
        )
    return value(
        subdivision,
        evidence=[embedded("Maryland Political Subdivision (See Instruction 6)")],
    )


@field_rule(
    target="md.source_documents.2025_form_502.page_1.field_21",
    type="text",
    mode="user_entry",
)
def maryland_physical_address_line_1(context):
    address_line_1 = fact(
        context,
        "physical_address_line_1",
        type="text",
        label="Maryland Physical Address Line 1 (Street No. and Street Name) (No PO Box)",
    )
    if address_line_1 is None:
        return no_value(
            evidence=[
                embedded(
                    "Maryland Physical Address Line 1 (Street No. and Street Name) (No PO Box)"
                )
            ]
        )
    return value(
        address_line_1,
        evidence=[
            embedded(
                "Maryland Physical Address Line 1 (Street No. and Street Name) (No PO Box)"
            )
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502.page_1.field_22",
    type="text",
    mode="user_entry",
)
def maryland_physical_address_line_2(context):
    address_line_2 = fact(
        context,
        "physical_address_line_2",
        type="text",
        label="Maryland Physical Address Line 2 (Apt No., Suite No., Floor No.) (No PO Box)",
    )
    if address_line_2 is None:
        return no_value(
            evidence=[
                embedded(
                    "Maryland Physical Address Line 2 (Apt No., Suite No., Floor No.) (No PO Box)"
                )
            ]
        )
    return value(
        address_line_2,
        evidence=[
            embedded(
                "Maryland Physical Address Line 2 (Apt No., Suite No., Floor No.) (No PO Box)"
            )
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502.page_1.field_23",
    type="text",
    mode="user_entry",
)
def maryland_physical_address_city(context):
    city = fact(
        context,
        "physical_address_city",
        type="text",
        label="City",
    )
    if city is None:
        return no_value(evidence=[embedded("City")])
    return value(city, evidence=[embedded("City")])


@field_rule(
    target="md.source_documents.2025_form_502.page_1.field_24",
    type="text",
    mode="user_entry",
)
def maryland_physical_address_zip(context):
    zip_code = fact(
        context,
        "physical_address_zip",
        type="text",
        label="ZIP Code + 4",
    )
    if zip_code is None:
        return no_value(evidence=[embedded("ZIP Code + 4")])
    return value(zip_code, evidence=[embedded("ZIP Code + 4")])

@field_rule(
    target="md.source_documents.2025_form_502.page_1.field_25",
    type="text",
    mode="user_entry",
)
def maryland_physical_address_county(context):
    county = fact(
        context,
        "physical_address_county",
        type="text",
        label="Maryland County",
    )
    if county is None:
        return no_value(evidence=[embedded("Maryland County")])
    return value(county, evidence=[embedded("Maryland County")])


@field_rule(
    target="md.source_documents.2025_form_502.page_1.field_26",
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
            "married_filing_jointly": "Married filing joint return or spouse had no income",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse with dependent child",
            "dependent_taxpayer": "Dependent taxpayer",
        },
    )
    if status == "single":
        return value(
            "single",
            evidence=[
                embedded(
                    "Single (If you can be claimed on another person’s tax return, use Filing Status 6.)"
                )
            ],
        )
    return no_value(
        evidence=[
            embedded(
                "Single (If you can be claimed on another person’s tax return, use Filing Status 6.)"
            )
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_502.page_1.field_27",
    type="choice",
    mode="choice",
)
def filing_status_married_filing_jointly(context):
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing joint return or spouse had no income",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse with dependent child",
            "dependent_taxpayer": "Dependent taxpayer",
        },
    )
    if status == "married_filing_jointly":
        return value(
            "married_filing_jointly",
            evidence=[
                embedded("Married filing joint return or spouse had no income")
            ],
        )
    return no_value(
        evidence=[
            embedded("Married filing joint return or spouse had no income")
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_502.page_1.field_28",
    type="choice",
    mode="choice",
)
def filing_status_married_filing_separately(context):
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing joint return or spouse had no income",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse with dependent child",
            "dependent_taxpayer": "Dependent taxpayer",
        },
    )
    if status == "married_filing_separately":
        return value(
            "married_filing_separately",
            evidence=[embedded("Married filing separately, Spouse SSN")],
        )
    return no_value(
        evidence=[embedded("Married filing separately, Spouse SSN")]
    )


@field_rule(
    target="md.source_documents.2025_form_502.page_1.field_29",
    type="text",
    mode="user_entry",
)
def married_filing_separately_spouse_ssn(context):
    ssn = fact(
        context,
        "mfs_spouse_ssn",
        type="text",
        label="Spouse SSN",
    )
    if ssn is None:
        return no_value(evidence=[embedded("Spouse SSN")])
    return value(ssn, evidence=[embedded("Spouse SSN")])

@field_rule(
    target="md.source_documents.2025_form_502.page_1.field_30",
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
            "married_filing_jointly": "Married filing joint return or spouse had no income",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse with dependent child",
            "dependent_taxpayer": "Dependent taxpayer",
        },
    )
    if status == "head_of_household":
        return value(
            "head_of_household",
            evidence=[embedded("Head of household")],
        )
    return no_value(evidence=[embedded("Head of household")])


@field_rule(
    target="md.source_documents.2025_form_502.page_1.field_31",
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
            "married_filing_jointly": "Married filing joint return or spouse had no income",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse with dependent child",
            "dependent_taxpayer": "Dependent taxpayer",
        },
    )
    if status == "qualifying_surviving_spouse":
        return value(
            "qualifying_surviving_spouse",
            evidence=[
                embedded("Qualifying surviving spouse with dependent child")
            ],
        )
    return no_value(
        evidence=[
            embedded("Qualifying surviving spouse with dependent child")
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_502.page_1.field_32",
    type="choice",
    mode="choice",
)
def filing_status_dependent_taxpayer(context):
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing joint return or spouse had no income",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse with dependent child",
            "dependent_taxpayer": "Dependent taxpayer",
        },
    )
    if status == "dependent_taxpayer":
        return value(
            "dependent_taxpayer",
            evidence=[
                embedded(
                    "Dependent taxpayer (Enter 0 in Exemption Box (A) - See Instruction 7.)"
                )
            ],
        )
    return no_value(
        evidence=[
            embedded(
                "Dependent taxpayer (Enter 0 in Exemption Box (A) - See Instruction 7.)"
            )
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_502.page_1.field_33",
    type="date",
    mode="user_entry",
)
def part_year_residence_from_date(context):
    from_date = fact(
        context,
        "maryland_residency_start_date",
        type="date",
        label="Dates of Maryland Residence (MM DD YYYY) FROM",
    )
    if from_date is None:
        return no_value(
            evidence=[
                embedded("Dates of Maryland Residence (MM DD YYYY) FROM")
            ]
        )
    return value(
        from_date,
        evidence=[embedded("Dates of Maryland Residence (MM DD YYYY) FROM")],
    )


@field_rule(
    target="md.source_documents.2025_form_502.page_1.field_34",
    type="date",
    mode="user_entry",
)
def part_year_residence_to_date(context):
    to_date = fact(
        context,
        "maryland_residency_end_date",
        type="date",
        label="TO",
    )
    if to_date is None:
        return no_value(evidence=[embedded("TO")])
    return value(to_date, evidence=[embedded("TO")])

@field_rule(
    target="md.source_documents.2025_form_502.page_1.field_35",
    type="text",
    mode="user_entry",
)
def part_year_other_state(context):
    other_state = fact(
        context,
        "part_year_other_state",
        type="text",
        label="Other state of residence",
    )
    if other_state is None:
        return no_value(evidence=[embedded("Other state of residence:")])
    return value(other_state, evidence=[embedded("Other state of residence:")])


@field_rule(
    target="md.source_documents.2025_form_502.page_1.field_36",
    type="text",
    mode="user_entry",
)
def part_year_or_military_code(context):
    code = fact(
        context,
        "part_year_or_military_code",
        type="text",
        label="Part-year resident (P) or military (M) code",
    )
    if code is None:
        return no_value(
            evidence=[
                embedded(
                    "If you began or ended legal residence in Maryland in 2025 place a P in the box. MILITARY: If you or your"
                )
            ]
        )
    return value(
        code,
        evidence=[
            embedded(
                "If you began or ended legal residence in Maryland in 2025 place a P in the box. MILITARY: If you or your"
            )
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502.page_1.field_37",
    type="money",
    mode="user_entry",
)
def military_income_dollars(context):
    dollars_amt = fact(
        context,
        "military_income.dollars",
        type="money",
        label="Military income (dollars)",
    )
    if dollars_amt is None:
        return no_value(evidence=[embedded("Enter Military Income amount here:")])
    return value(dollars_amt, evidence=[embedded("Enter Military Income amount here:")])


@field_rule(
    target="md.source_documents.2025_form_502.page_1.field_38",
    type="whole_number",
    mode="user_entry",
)
def military_income_cents(context):
    cents_amt = fact(
        context,
        "military_income.cents",
        type="whole_number",
        label="Military income (cents)",
    )
    if cents_amt is None:
        return no_value(evidence=[embedded("Enter Military Income amount here:")])
    return value(cents_amt, evidence=[embedded("Enter Military Income amount here:")])


@field_rule(
    target="md.source_documents.2025_form_502.page_2.field_1",
    type="text",
    mode="copied",
)
def taxpayer_name_page_2(context):
    name = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name of taxpayer(s)",
    )
    if name is None:
        return no_value(evidence=[embedded("Name")])
    return value(name, evidence=[embedded("Name")])

@field_rule(target='md.source_documents.2025_form_502.page_2.field_2', type='text', mode='copied')
def taxpayer_ssn_page_2(context):
    ssn = fact(context, 'taxpayer_ssn', type='text', label='Your Social Security Number')
    if ssn is None:
        return no_value(evidence=[embedded('SSN')])
    return value(ssn, evidence=[embedded('SSN')])

@field_rule(target='md.source_documents.2025_form_502.page_2.field_3', type='boolean', mode='user_entry')
def exemption_personal_taxpayer(context):
    claimed = fact(context, 'exemption_personal_taxpayer', type='boolean', label='Yourself')
    if claimed is None:
        is_dep = fact(context, 'taxpayer_can_be_claimed_as_dependent', type='boolean', label='Taxpayer can be claimed as a dependent on another return')
        if is_dep is True:
            return value(False, evidence=[embedded('Yourself')])
        status = choice(context, 'filing_status', label='Filing status', options={'single': 'Single', 'married_filing_jointly': 'Married filing joint return or spouse had no income', 'married_filing_separately': 'Married filing separately', 'head_of_household': 'Head of household', 'qualifying_surviving_spouse': 'Qualifying surviving spouse with dependent child', 'dependent_taxpayer': 'Dependent taxpayer'})
        if status == 'dependent_taxpayer':
            return value(False, evidence=[embedded('Yourself')])
        if status is not None:
            return value(True, evidence=[embedded('Yourself')])
        return no_value(evidence=[embedded('Yourself')])
    return value(claimed, evidence=[embedded('Yourself')])

@field_rule(target='md.source_documents.2025_form_502.page_2.field_4', type='boolean', mode='user_entry')
def exemption_personal_spouse(context):
    status = choice(context, 'filing_status', label='Filing status', options={'single': 'Single', 'married_filing_jointly': 'Married filing joint return or spouse had no income', 'married_filing_separately': 'Married filing separately', 'head_of_household': 'Head of household', 'qualifying_surviving_spouse': 'Qualifying surviving spouse with dependent child', 'dependent_taxpayer': 'Dependent taxpayer'})
    if status is not None and status != 'married_filing_jointly':
        return value(False, evidence=[embedded('Spouse.')])
    claimed = fact(context, 'exemption_personal_spouse', type='boolean', label='Spouse')
    if claimed is None:
        if status == 'married_filing_jointly':
            sp_dep = fact(context, 'spouse_can_be_claimed_as_dependent', type='boolean', label='Spouse can be claimed as a dependent on another return')
            return value(sp_dep is not True, evidence=[embedded('Spouse.')])
        return no_value(evidence=[embedded('Spouse.')])
    return value(claimed, evidence=[embedded('Spouse.')])

@field_rule(target='md.source_documents.2025_form_502.page_2.field_5', type='whole_number', mode='calculated', provides='exemptions_personal_count')
def exemptions_personal_count(context):
    dep = field(context, 'md.source_documents.2025_form_502.page_1.field_32', type='choice')
    is_dep = fact(context, 'taxpayer_can_be_claimed_as_dependent', type='boolean', label='Taxpayer can be claimed as a dependent on another return')
    if dep == 'dependent_taxpayer' or is_dep is True:
        return value(0, evidence=[embedded('Enter number checked'), instruction('md.source_documents.2025_resident_booklet.section_0040', 'You do not get an exemption for yourself. Put a zero in Exemption Box A.')])
    yourself = field(context, 'md.source_documents.2025_form_502.page_2.field_3', type='boolean')
    spouse = field(context, 'md.source_documents.2025_form_502.page_2.field_4', type='boolean')
    count = 0
    if yourself:
        count = count + 1
    if spouse:
        count = count + 1
    return value(count, evidence=[embedded('Enter number checked'), instruction('md.source_documents.2025_resident_booklet.section_0044', 'Enter the number of exemptions in the appropriate boxes based\nupon your entries in Parts A, B and C of the exemption area of\nthe form.')])

@field_rule(target='md.source_documents.2025_form_502.page_2.field_6', type='money', mode='calculated', provides='exemption_personal_amount')
def exemption_personal_amount(context):
    ev = [embedded('See Instruction 10 A. $'), instruction('md.source_documents.2025_resident_booklet.section_0041', 'Use the chart to determine the allowable exemption amount based upon the filing status.')]
    status = field(context, 'md.source_documents.2025_form_502.page_1.field_26', type='choice')
    if status is None:
        status = field(context, 'md.source_documents.2025_form_502.page_1.field_27', type='choice')
    if status is None:
        status = field(context, 'md.source_documents.2025_form_502.page_1.field_28', type='choice')
    if status is None:
        status = field(context, 'md.source_documents.2025_form_502.page_1.field_30', type='choice')
    if status is None:
        status = field(context, 'md.source_documents.2025_form_502.page_1.field_31', type='choice')
    if status is None:
        status = field(context, 'md.source_documents.2025_form_502.page_1.field_32', type='choice')
    fagi = fact(context, 'federal_adjusted_gross_income', type='money', label='Adjusted gross income from your federal return.')
    if status is None or fagi is None:
        return no_value(evidence=[embedded('See Instruction 10 A. $'), instruction('md.source_documents.2025_resident_booklet.section_0041', 'Use the chart to determine the allowable exemption amount based upon the filing status.')])
    per_exemption = lookup(context, 'md.form502.exemption_amount_chart', keys=[status, fagi], type='money', column='exemption_amount')
    if per_exemption is None:
        return no_value(evidence=[embedded('See Instruction 10 A. $'), instruction('md.source_documents.2025_resident_booklet.section_0041', 'Use the chart to determine the allowable exemption amount based upon the filing status.')])
    count = field(context, 'md.source_documents.2025_form_502.page_2.field_5', type='whole_number', blank='zero')
    return value(count * per_exemption, evidence=[embedded('See Instruction 10 A. $'), instruction('md.source_documents.2025_resident_booklet.section_0041', 'Use the chart to determine the allowable exemption amount based upon the filing status.')])

@field_rule(
    target="md.source_documents.2025_form_502.page_2.field_7",
    type="boolean",
    mode="user_entry",
)
def taxpayer_age_65_or_over(context):
    claimed = fact(
        context,
        "exemption_age_65_or_over_taxpayer",
        type="boolean",
        label="Taxpayer 65 or over",
    )
    if claimed is None:
        dob = fact(
            context,
            "taxpayer_date_of_birth",
            type="date",
            label="Taxpayer date of birth",
        )
        if dob is not None:
            return value(dob <= date("1961-01-01"), evidence=[embedded("65 or over")])
        return no_value(evidence=[embedded("65 or over")])
    return value(claimed, evidence=[embedded("65 or over")])


@field_rule(
    target="md.source_documents.2025_form_502.page_2.field_8",
    type="boolean",
    mode="user_entry",
)
def spouse_age_65_or_over(context):
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing joint return or spouse had no income",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse with dependent child",
            "dependent_taxpayer": "Dependent taxpayer",
        },
    )
    if status is not None and status != "married_filing_jointly":
        return value(False, evidence=[embedded("65 or over")])
    claimed = fact(
        context,
        "exemption_age_65_or_over_spouse",
        type="boolean",
        label="Spouse 65 or over",
    )
    if claimed is None:
        dob = fact(
            context,
            "spouse_date_of_birth",
            type="date",
            label="Spouse date of birth",
        )
        if dob is not None:
            return value(dob <= date("1961-01-01"), evidence=[embedded("65 or over")])
        return no_value(evidence=[embedded("65 or over")])
    return value(claimed, evidence=[embedded("65 or over")])


@field_rule(
    target="md.source_documents.2025_form_502.page_2.field_9",
    type="boolean",
    mode="user_entry",
)
def taxpayer_blind(context):
    claimed = fact(
        context,
        "taxpayer_is_blind",
        type="boolean",
        label="Taxpayer is legally blind",
    )
    if claimed is None:
        claimed = fact(
            context,
            "exemption_blind_taxpayer",
            type="boolean",
            label="Taxpayer blind",
        )
    if claimed is None:
        return no_value(evidence=[embedded("Blind")])
    return value(claimed, evidence=[embedded("Blind")])


@field_rule(
    target="md.source_documents.2025_form_502.page_2.field_10",
    type="boolean",
    mode="user_entry",
)
def spouse_blind(context):
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing joint return or spouse had no income",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse with dependent child",
            "dependent_taxpayer": "Dependent taxpayer",
        },
    )
    if status is not None and status != "married_filing_jointly":
        return value(False, evidence=[embedded("Blind")])
    claimed = fact(
        context,
        "spouse_is_blind",
        type="boolean",
        label="Spouse is legally blind",
    )
    if claimed is None:
        claimed = fact(
            context,
            "exemption_blind_spouse",
            type="boolean",
            label="Spouse blind",
        )
    if claimed is None:
        return no_value(evidence=[embedded("Blind")])
    return value(claimed, evidence=[embedded("Blind")])


@field_rule(
    target="md.source_documents.2025_form_502.page_2.field_11",
    type="whole_number",
    mode="calculated",
    provides="exemptions_age_or_blind_count",
)
def exemptions_age_or_blind_count(context):
    taxpayer_65 = field(
        context,
        "md.source_documents.2025_form_502.page_2.field_7",
        type="boolean",
    )
    spouse_65 = field(
        context,
        "md.source_documents.2025_form_502.page_2.field_8",
        type="boolean",
    )
    taxpayer_is_blind = field(
        context,
        "md.source_documents.2025_form_502.page_2.field_9",
        type="boolean",
    )
    spouse_is_blind = field(
        context,
        "md.source_documents.2025_form_502.page_2.field_10",
        type="boolean",
    )
    count = 0
    if taxpayer_65:
        count = count + 1
    if spouse_65:
        count = count + 1
    if taxpayer_is_blind:
        count = count + 1
    if spouse_is_blind:
        count = count + 1
    return value(
        count,
        evidence=[
            embedded("Blind. . . . Enter number checked."),
            instruction(
                "md.source_documents.2025_resident_booklet.section_0044",
                "Enter the number of exemptions in the appropriate boxes based\nupon your entries in Parts A, B and C of the exemption area of\nthe form.",
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502.page_2.field_12",
    type="money",
    mode="calculated",
    provides="exemption_age_or_blind_amount",
)
def exemption_age_or_blind_amount(context):
    count = field(
        context,
        "md.source_documents.2025_form_502.page_2.field_11",
        type="whole_number",
        blank="zero",
    )
    return value(
        count * dollars(1000),
        evidence=[
            embedded("X $1,000 . . . . . B. $"),
            instruction(
                "md.source_documents.2025_resident_booklet.section_0044",
                "These additional exemptions are in the amount of\n$1,000 each.",
            ),
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_502.page_2.field_13",
    type="whole_number",
    mode="copied",
)
def dependent_exemptions_count(context):
    count = semantic_value(
        context,
        "total_dependent_exemptions",
        type="whole_number",
    )
    if count is None:
        count = fact(
            context,
            "dependents_count",
            type="whole_number",
            label="Number of dependents",
        )
    if count is None:
        return no_value(
            evidence=[
                embedded("C. Enter number from Line 3 of Dependent Form 502B. . . . . .")
            ]
        )
    return value(
        count,
        evidence=[
            embedded("C. Enter number from Line 3 of Dependent Form 502B. . . . . .")
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502.page_2.field_14",
    type="money",
    mode="calculated",
    provides="exemption_dependents_amount",
)
def exemption_dependents_amount(context):
    dep_count = field(
        context,
        "md.source_documents.2025_form_502.page_2.field_13",
        type="whole_number",
    )
    if dep_count is None:
        return no_value(evidence=[embedded("See Instruction 10 C. $")])
    status = field(
        context,
        "md.source_documents.2025_form_502.page_1.field_26",
        type="choice",
    )
    if status is None:
        status = field(
            context,
            "md.source_documents.2025_form_502.page_1.field_27",
            type="choice",
        )
    if status is None:
        status = field(
            context,
            "md.source_documents.2025_form_502.page_1.field_28",
            type="choice",
        )
    if status is None:
        status = field(
            context,
            "md.source_documents.2025_form_502.page_1.field_30",
            type="choice",
        )
    if status is None:
        status = field(
            context,
            "md.source_documents.2025_form_502.page_1.field_31",
            type="choice",
        )
    if status is None:
        status = field(
            context,
            "md.source_documents.2025_form_502.page_1.field_32",
            type="choice",
        )
    fagi = fact(
        context,
        "federal_adjusted_gross_income",
        type="money",
        label="Adjusted gross income from your federal return.",
    )
    if status is None or fagi is None:
        return no_value(evidence=[embedded("See Instruction 10 C. $")])
    per_exemption = lookup(
        context,
        "md.form502.exemption_amount_chart",
        keys=[status, fagi],
        type="money",
        column="exemption_amount",
    )
    if per_exemption is None:
        return no_value(evidence=[embedded("See Instruction 10 C. $")])
    return value(
        dep_count * per_exemption,
        evidence=[
            embedded("See Instruction 10 C. $"),
            instruction(
                "md.source_documents.2025_resident_booklet.section_0041",
                "This reduction applies to the additional dependency\nexemptions as well; however, it does not apply to the taxpayer’s age or blindness exemption of $1,000. Use the chart to determine the\nallowable exemption amount based upon the filing status.",
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502.page_2.field_15",
    type="whole_number",
    mode="calculated",
    provides="exemptions_total_count",
)
def exemptions_total_count(context):
    a = field(
        context,
        "md.source_documents.2025_form_502.page_2.field_5",
        type="whole_number",
        blank="zero",
    )
    b = field(
        context,
        "md.source_documents.2025_form_502.page_2.field_11",
        type="whole_number",
        blank="zero",
    )
    c = field(
        context,
        "md.source_documents.2025_form_502.page_2.field_13",
        type="whole_number",
        blank="zero",
    )
    return value(
        a + b + c,
        evidence=[
            embedded("D. Enter Total Exemptions (Add A, B and C.) . . . . . . ."),
            instruction(
                "md.source_documents.2025_resident_booklet.section_0044",
                "Enter the total number of exemptions in Part D.",
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502.page_2.field_16",
    type="money",
    mode="calculated",
    provides="exemption_total_amount",
)
def exemption_total_amount(context):
    a = field(
        context,
        "md.source_documents.2025_form_502.page_2.field_6",
        type="money",
    )
    if a is None:
        return no_value(evidence=[embedded("Total Amount. . . D. $")])
    b = field(
        context,
        "md.source_documents.2025_form_502.page_2.field_12",
        type="money",
        blank="zero",
    )
    c = field(
        context,
        "md.source_documents.2025_form_502.page_2.field_14",
        type="money",
        blank="zero",
    )
    return value(
        a + b + c,
        evidence=[
            embedded("Total Amount. . . D. $"),
            instruction(
                "md.source_documents.2025_resident_booklet.section_0041",
                "Total the exemption amount on the top of page 2 Form 502 to determine the total exemption allowance to subtract on Line 19 of Form 502.",
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502.page_2.field_17",
    type="boolean",
    mode="user_entry",
)
def taxpayer_no_health_care_coverage(context):
    uninsured = fact(
        context,
        "taxpayer_no_health_care_coverage",
        type="boolean",
        label="Check here if you do not have health care coverage",
    )
    if uninsured is None:
        return no_value(
            evidence=[
                embedded("Check here"),
                embedded("If you do not have health care coverage"),
            ]
        )
    return value(
        uninsured,
        evidence=[
            embedded("Check here"),
            embedded("If you do not have health care coverage"),
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_502.page_2.field_18",
    type="date",
    mode="user_entry",
)
def taxpayer_no_health_care_coverage_dob(context):
    dob = fact(
        context,
        "taxpayer_no_health_care_coverage_dob",
        type="date",
        label="Date of birth if you do not have health care coverage",
    )
    if dob is None:
        return no_value(evidence=[embedded("DOB (mm/dd/yyyy)")])
    return value(dob, evidence=[embedded("DOB (mm/dd/yyyy)")])


@field_rule(
    target="md.source_documents.2025_form_502.page_2.field_19",
    type="boolean",
    mode="user_entry",
)
def spouse_no_health_care_coverage(context):
    uninsured = fact(
        context,
        "spouse_no_health_care_coverage",
        type="boolean",
        label="Check here If your spouse does not have health care coverage",
    )
    if uninsured is None:
        return no_value(
            evidence=[
                embedded("Check here"),
                embedded("If your spouse does not have health care coverage"),
            ]
        )
    return value(
        uninsured,
        evidence=[
            embedded("Check here"),
            embedded("If your spouse does not have health care coverage"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502.page_2.field_20",
    type="date",
    mode="user_entry",
)
def spouse_no_health_care_coverage_dob(context):
    dob = fact(
        context,
        "spouse_no_health_care_coverage_dob",
        type="date",
        label="Date of birth if your spouse does not have health care coverage",
    )
    if dob is None:
        return no_value(evidence=[embedded("DOB (mm/dd/yyyy)")])
    return value(dob, evidence=[embedded("DOB (mm/dd/yyyy)")])


@field_rule(
    target="md.source_documents.2025_form_502.page_2.field_21",
    type="boolean",
    mode="user_entry",
)
def authorize_share_info_maryland_health_connection(context):
    authorized = fact(
        context,
        "authorize_share_info_maryland_health_connection",
        type="boolean",
        label="I authorize the Comptroller of Maryland to share information from this tax return with Maryland Health Connection for the purpose of determining pre-eligibility for no-cost or low-cost health care coverage. Check here",
    )
    if authorized is None:
        return no_value(
            evidence=[
                embedded(
                    "I authorize the Comptroller of Maryland to share information from this tax return with"
                ),
                embedded(
                    "Maryland Health Connection for the purpose of determining pre-eligibility for no-cost or"
                ),
                embedded("low-cost health care coverage."),
                embedded("Check here"),
            ]
        )
    return value(
        authorized,
        evidence=[
            embedded(
                "I authorize the Comptroller of Maryland to share information from this tax return with"
            ),
            embedded(
                "Maryland Health Connection for the purpose of determining pre-eligibility for no-cost or"
            ),
            embedded("low-cost health care coverage."),
            embedded("Check here"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502.page_2.field_22",
    type="text",
    mode="user_entry",
)
def taxpayer_email_address(context):
    email = fact(
        context,
        "taxpayer_email_address",
        type="text",
        label="E-mail address",
    )
    if email is None:
        return no_value(evidence=[embedded("E-mail address")])
    return value(email, evidence=[embedded("E-mail address")])

@field_rule(
    target="md.source_documents.2025_form_502.page_2.field_23",
    type="money",
    mode="user_entry",
)
def federal_adjusted_gross_income(context):
    fagi = fact(
        context,
        "federal_adjusted_gross_income",
        type="money",
        label="Adjusted gross income from your federal return.",
    )
    if fagi is None:
        return no_value(
            evidence=[
                embedded(
                    "Adjusted gross income from your federal return. . . . . . . . . . . . . . . ."
                )
            ]
        )
    return value(
        fagi,
        evidence=[
            embedded(
                "Adjusted gross income from your federal return. . . . . . . . . . . . . . . ."
            )
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502.page_2.field_24",
    type="money",
    mode="user_entry",
)
def wages_salaries_and_tips(context):
    wages = fact(
        context,
        "wages_salaries_tips",
        type="money",
        label="Wages, salaries and/or tips",
    )
    if wages is None:
        return no_value(
            evidence=[embedded("Wages, salaries and/or tips . . . . . . . . . . .")]
        )
    return value(
        wages,
        evidence=[embedded("Wages, salaries and/or tips . . . . . . . . . . .")],
    )


@field_rule(
    target="md.source_documents.2025_form_502.page_2.field_25",
    type="money",
    mode="user_entry",
)
def earned_income(context):
    income = fact(
        context,
        "earned_income",
        type="money",
        label="Earned income",
    )
    if income is None:
        return no_value(
            evidence=[embedded("Earned income . . . . . . . . . . . . .")]
        )
    return value(
        income,
        evidence=[embedded("Earned income . . . . . . . . . . . . .")],
    )


@field_rule(
    target="md.source_documents.2025_form_502.page_2.field_26",
    type="money",
    mode="user_entry",
)
def capital_gain_or_loss(context):
    cap_gain = fact(
        context,
        "capital_gain_or_loss_federal",
        type="money",
        label="Capital Gain or (loss)",
    )
    if cap_gain is None:
        return no_value(
            evidence=[embedded("Capital Gain or (loss) . . . . . . . . . . . . .")]
        )
    return value(
        cap_gain,
        evidence=[embedded("Capital Gain or (loss) . . . . . . . . . . . . .")],
    )


@field_rule(
    target="md.source_documents.2025_form_502.page_2.field_27",
    type="money",
    mode="copied",
)
def taxable_pensions_iras_annuities(context):
    amount = semantic_value(
        context,
        "total_retirement_income",
        type="money",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Taxable Pensions, IRAs, Annuities (Attach Form 502R.)")
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Taxable Pensions, IRAs, Annuities (Attach Form 502R.)")
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502.page_2.field_28",
    type="boolean",
    mode="user_entry",
)
def investment_income_over_limit(context):
    over_limit = fact(
        context,
        "investment_income_over_limit",
        type="boolean",
        label="Place a \"Y\" in this box if the amount of your investment income is more than $11,950",
    )
    if over_limit is None:
        return no_value(
            evidence=[
                embedded(
                    'Place a "Y" in this box if the amount of your investment income is more than $11,950 . .'
                )
            ]
        )
    return value(
        over_limit,
        evidence=[
            embedded(
                'Place a "Y" in this box if the amount of your investment income is more than $11,950 . .'
            )
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_502.page_2.field_29",
    type="money",
    mode="user_entry",
)
def tax_exempt_interest_non_maryland(context):
    amount = fact(
        context,
        "tax_exempt_interest_non_maryland",
        type="money",
        label="Tax-exempt interest on state and local obligations (bonds) other than Maryland",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded(
                    "Tax-exempt interest on state and local obligations (bonds) other than Maryland"
                )
            ]
        )
    return value(
        amount,
        evidence=[
            embedded(
                "Tax-exempt interest on state and local obligations (bonds) other than Maryland"
            )
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502.page_2.field_30",
    type="money",
    mode="user_entry",
)
def state_retirement_pickup(context):
    amount = fact(
        context,
        "state_retirement_pickup",
        type="money",
        label="State retirement pickup.",
    )
    if amount is None:
        return no_value(evidence=[embedded("State retirement pickup.")])
    return value(amount, evidence=[embedded("State retirement pickup.")])

@field_rule(target='md.source_documents.2025_form_502.page_2.field_31', type='money', mode='calculated', provides='lump_sum_distributions')
def lump_sum_distributions(context):
    ev = [embedded('4.'), embedded('Lump sum distributions (from worksheet in Instruction 12.)'), instruction('md.source_documents.2025_resident_booklet.section_0046', 'You\nmust report part of the lump sum distribution as an addition to\nincome if you file federal Form 4972.'), instruction('md.source_documents.2025_resident_booklet.section_0047', '1. Ordinary income portion of distribution from\nForm 1099R reported on federal Form 4972\n(taxable amount less capital gain amount)'), instruction('md.source_documents.2025_resident_booklet.section_0047', '2. 40% of capital gain portion of distribution from\nForm 1099R.'), instruction('md.source_documents.2025_resident_booklet.section_0047', '1. Add Lines 1 and 2..'), instruction('md.source_documents.2025_resident_booklet.section_0047', '2. Enter minimum distribution allowance from\nfederal Form 4972.'), instruction('md.source_documents.2025_resident_booklet.section_0047', 'Subtract Line 4 from Line 3. This is your addition\nto income for your lump sum distribution. Enter\non Form 502, Line 4. If this amount is less than\nzero, enter zero.')]
    filed_form_4972 = fact(context, 'filed_federal_form_4972', type='boolean', label='Did you file federal Form 4972 (Tax on Lump-Sum Distributions)?')
    ordinary_income = fact(context, 'lump_sum_distribution_ordinary_income', type='money', label='Ordinary income portion of distribution from Form 1099R reported on federal Form 4972')
    capital_gain = fact(context, 'lump_sum_distribution_capital_gain', type='money', label='Capital gain portion of distribution from Form 1099R reported on federal Form 4972')
    min_allowance = fact(context, 'federal_form_4972_minimum_distribution_allowance', type='money', label='Minimum distribution allowance from federal Form 4972')
    if filed_form_4972 is False:
        return no_value(evidence=[embedded('4.'), embedded('Lump sum distributions (from worksheet in Instruction 12.)'), instruction('md.source_documents.2025_resident_booklet.section_0046', 'You\nmust report part of the lump sum distribution as an addition to\nincome if you file federal Form 4972.'), instruction('md.source_documents.2025_resident_booklet.section_0047', '1. Ordinary income portion of distribution from\nForm 1099R reported on federal Form 4972\n(taxable amount less capital gain amount)'), instruction('md.source_documents.2025_resident_booklet.section_0047', '2. 40% of capital gain portion of distribution from\nForm 1099R.'), instruction('md.source_documents.2025_resident_booklet.section_0047', '1. Add Lines 1 and 2..'), instruction('md.source_documents.2025_resident_booklet.section_0047', '2. Enter minimum distribution allowance from\nfederal Form 4972.'), instruction('md.source_documents.2025_resident_booklet.section_0047', 'Subtract Line 4 from Line 3. This is your addition\nto income for your lump sum distribution. Enter\non Form 502, Line 4. If this amount is less than\nzero, enter zero.')])
    if ordinary_income is None and capital_gain is None:
        return no_value(evidence=[embedded('4.'), embedded('Lump sum distributions (from worksheet in Instruction 12.)'), instruction('md.source_documents.2025_resident_booklet.section_0046', 'You\nmust report part of the lump sum distribution as an addition to\nincome if you file federal Form 4972.'), instruction('md.source_documents.2025_resident_booklet.section_0047', '1. Ordinary income portion of distribution from\nForm 1099R reported on federal Form 4972\n(taxable amount less capital gain amount)'), instruction('md.source_documents.2025_resident_booklet.section_0047', '2. 40% of capital gain portion of distribution from\nForm 1099R.'), instruction('md.source_documents.2025_resident_booklet.section_0047', '1. Add Lines 1 and 2..'), instruction('md.source_documents.2025_resident_booklet.section_0047', '2. Enter minimum distribution allowance from\nfederal Form 4972.'), instruction('md.source_documents.2025_resident_booklet.section_0047', 'Subtract Line 4 from Line 3. This is your addition\nto income for your lump sum distribution. Enter\non Form 502, Line 4. If this amount is less than\nzero, enter zero.')])
    line_1 = dollars(0) if ordinary_income is None else ordinary_income
    line_2 = dollars(0) if capital_gain is None else round_dollars(capital_gain * 0.4)
    line_3 = line_1 + line_2
    line_4 = dollars(0) if min_allowance is None else min_allowance
    line_5 = line_3 - line_4
    if line_5 < dollars(0):
        result = dollars(0)
    else:
        result = line_5
    return value(result, evidence=[embedded('4.'), embedded('Lump sum distributions (from worksheet in Instruction 12.)'), instruction('md.source_documents.2025_resident_booklet.section_0046', 'You\nmust report part of the lump sum distribution as an addition to\nincome if you file federal Form 4972.'), instruction('md.source_documents.2025_resident_booklet.section_0047', '1. Ordinary income portion of distribution from\nForm 1099R reported on federal Form 4972\n(taxable amount less capital gain amount)'), instruction('md.source_documents.2025_resident_booklet.section_0047', '2. 40% of capital gain portion of distribution from\nForm 1099R.'), instruction('md.source_documents.2025_resident_booklet.section_0047', '1. Add Lines 1 and 2..'), instruction('md.source_documents.2025_resident_booklet.section_0047', '2. Enter minimum distribution allowance from\nfederal Form 4972.'), instruction('md.source_documents.2025_resident_booklet.section_0047', 'Subtract Line 4 from Line 3. This is your addition\nto income for your lump sum distribution. Enter\non Form 502, Line 4. If this amount is less than\nzero, enter zero.')])

@field_rule(
    target="md.source_documents.2025_form_502.page_2.field_32",
    type="text",
    mode="user_entry",
)
def other_additions_code_2(context):
    code = fact(
        context,
        "other_additions_code.code_2",
        type="text",
        label="Other additions (Enter code letter(s) from Instruction 12.)",
    )
    if code is None:
        return no_value(
            evidence=[
                embedded("Other additions (Enter code letter(s) from Instruction 12.)")
            ]
        )
    return value(
        code,
        evidence=[
            embedded("Other additions (Enter code letter(s) from Instruction 12.)")
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502.page_2.field_33",
    type="text",
    mode="user_entry",
)
def other_additions_code_1(context):
    code = fact(
        context,
        "other_additions_code.code_1",
        type="text",
        label="Other additions (Enter code letter(s) from Instruction 12.)",
    )
    if code is None:
        return no_value(
            evidence=[
                embedded("Other additions (Enter code letter(s) from Instruction 12.)")
            ]
        )
    return value(
        code,
        evidence=[
            embedded("Other additions (Enter code letter(s) from Instruction 12.)")
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502.page_2.field_34",
    type="text",
    mode="user_entry",
)
def other_additions_code_3(context):
    code = fact(
        context,
        "other_additions_code.code_3",
        type="text",
        label="Other additions (Enter code letter(s) from Instruction 12.)",
    )
    if code is None:
        return no_value(
            evidence=[
                embedded("Other additions (Enter code letter(s) from Instruction 12.)")
            ]
        )
    return value(
        code,
        evidence=[
            embedded("Other additions (Enter code letter(s) from Instruction 12.)")
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502.page_2.field_35",
    type="text",
    mode="user_entry",
)
def other_additions_code_4(context):
    code = fact(
        context,
        "other_additions_code.code_4",
        type="text",
        label="Other additions (Enter code letter(s) from Instruction 12.)",
    )
    if code is None:
        return no_value(
            evidence=[
                embedded("Other additions (Enter code letter(s) from Instruction 12.)")
            ]
        )
    return value(
        code,
        evidence=[
            embedded("Other additions (Enter code letter(s) from Instruction 12.)")
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502.page_2.field_36",
    type="money",
    mode="user_entry",
)
def other_additions_amount(context):
    amount = fact(
        context,
        "other_additions_amount",
        type="money",
        label="Other additions (Enter code letter(s) from Instruction 12.)",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Other additions (Enter code letter(s) from Instruction 12.)")
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Other additions (Enter code letter(s) from Instruction 12.)")
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_502.page_2.field_37",
    type="money",
    mode="calculated",
    provides="total_additions",
)
def total_additions(context):
    line_2 = field(
        context,
        "md.source_documents.2025_form_502.page_2.field_29",
        type="money",
        blank="zero",
    )
    line_3 = field(
        context,
        "md.source_documents.2025_form_502.page_2.field_30",
        type="money",
        blank="zero",
    )
    line_4 = field(
        context,
        "md.source_documents.2025_form_502.page_2.field_31",
        type="money",
        blank="zero",
    )
    line_5 = field(
        context,
        "md.source_documents.2025_form_502.page_2.field_36",
        type="money",
        blank="zero",
    )
    form_502lu = semantic_value(
        context,
        "total_legislative_update_additions",
        type="money",
        blank="zero",
    )
    total = line_2 + line_3 + line_4 + line_5 + form_502lu
    return value(
        total,
        evidence=[
            embedded("6."),
            embedded("Total additions (Add Lines 2 through 5. See instructions.)."),
            instruction(
                "md.source_documents.2025_resident_booklet.section_0050",
                "Line 6. TOTAL ADDITIONS. Add Lines 2 through 5.",
            ),
            instruction(
                "md.source_documents.2025_resident_booklet.section_0050",
                "The amount on Line 4 of Form 502LU is added to Line 6 Total additions.",
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502.page_2.field_38",
    type="money",
    mode="calculated",
    provides="federal_agi_plus_additions",
)
def total_federal_agi_and_additions(context):
    line_1 = field(
        context,
        "md.source_documents.2025_form_502.page_2.field_23",
        type="money",
    )
    line_6 = field(
        context,
        "md.source_documents.2025_form_502.page_2.field_37",
        type="money",
        blank="zero",
    )
    if line_1 is None:
        return no_value(
            evidence=[
                embedded("7."),
                embedded(
                    "Total federal adjusted gross income and Maryland additions (Add Lines 1 and 6.)"
                ),
            ]
        )
    return value(
        line_1 + line_6,
        evidence=[
            embedded("7."),
            embedded(
                "Total federal adjusted gross income and Maryland additions (Add Lines 1 and 6.)"
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502.page_2.field_39",
    type="money",
    mode="user_entry",
)
def taxable_refunds_credits_offsets_state_local(context):
    amount = fact(
        context,
        "taxable_refunds_credits_offsets_federal",
        type="money",
        label="Taxable refunds, credits or offsets of state and local income taxes included in Line 1.",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("8."),
                embedded(
                    "Taxable refunds, credits or offsets of state and local income taxes included in Line 1."
                ),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("8."),
            embedded(
                "Taxable refunds, credits or offsets of state and local income taxes included in Line 1."
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502.page_2.field_40",
    type="money",
    mode="user_entry",
)
def child_and_dependent_care_expenses(context):
    expenses = fact(
        context,
        "child_and_dependent_care_expenses",
        type="money",
        label="Child and dependent care expenses",
    )
    if expenses is None:
        return no_value(
            evidence=[
                embedded("9."),
                embedded("Child and dependent care expenses"),
            ]
        )
    return value(
        expenses,
        evidence=[
            embedded("9."),
            embedded("Child and dependent care expenses"),
        ],
    )

@field_rule(target='md.source_documents.2025_form_502.page_2.field_41', type='boolean', mode='user_entry')
def pension_exclusion_taxpayer(context):
    claimed = fact(context, 'pension_exclusion_taxpayer', type='boolean', label='Pension exclusion from worksheet (13A) Yourself')
    if claimed is None:
        return no_value(evidence=[embedded('10a.'), embedded('Pension exclusion from worksheet (13A)'), embedded('Yourself')])
    return value(claimed, evidence=[embedded('10a.'), embedded('Pension exclusion from worksheet (13A)'), embedded('Yourself')])

@field_rule(target='md.source_documents.2025_form_502.page_2.field_42', type='boolean', mode='user_entry')
def pension_exclusion_spouse(context):
    status = choice(context, 'filing_status', label='Filing status', options={'single': 'Single', 'married_filing_jointly': 'Married filing joint return or spouse had no income', 'married_filing_separately': 'Married filing separately', 'head_of_household': 'Head of household', 'qualifying_surviving_spouse': 'Qualifying surviving spouse with dependent child', 'dependent_taxpayer': 'Dependent taxpayer'})
    if status is not None and status != 'married_filing_jointly':
        return no_value(evidence=[embedded('10a.'), embedded('Pension exclusion from worksheet (13A)'), embedded('Spouse')])
    claimed = fact(context, 'pension_exclusion_spouse', type='boolean', label='Pension exclusion from worksheet (13A) Spouse')
    if claimed is None:
        return no_value(evidence=[embedded('10a.'), embedded('Pension exclusion from worksheet (13A)'), embedded('Spouse')])
    return value(claimed, evidence=[embedded('10a.'), embedded('Pension exclusion from worksheet (13A)'), embedded('Spouse')])

@field_rule(target='md.source_documents.2025_form_502.page_2.field_43', type='money', mode='calculated', provides='pension_exclusion_amount')
def pension_exclusion_amount(context):
    yourself_checked = field(context, 'md.source_documents.2025_form_502.page_2.field_41', type='boolean')
    spouse_checked = field(context, 'md.source_documents.2025_form_502.page_2.field_42', type='boolean')
    if not yourself_checked and (not spouse_checked):
        return no_value(evidence=[embedded('10a.'), embedded('Pension exclusion from worksheet (13A)'), instruction('md.source_documents.2025_resident_booklet.section_0051', 'On Line 10a, Form 502 check the ap-\nplicable box(es) for yourself and/or spouse.')])
    ev = [embedded('10a.'), embedded('Pension exclusion from worksheet (13A)'), instruction('md.source_documents.2025_resident_booklet.section_0049', '2. Maximum allowable exclusion. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .\t$41,200\t$41,200'), instruction('md.source_documents.2025_resident_booklet.section_0049', '5. Pension Exclusion (Enter the smaller of Line 1 or 4 here and on Line 10a, Form 502.) If you and your\nspouse both qualify for the pension exclusion, combine your allowable exclusions and enter the total\namount on Line 10a, Form 502'), instruction('md.source_documents.2025_resident_booklet.section_0049', 'Line 1.  Enter your qualifying pension and retirement annuity included in your federal adjusted gross income. Do not include any amount\nsubtracted for military retirement income (see code letter u in Instruction 13) or public safety retirement income\n(see code letter v in Instruction 13).'), instruction('md.source_documents.2025_resident_booklet.section_0049', 'Line 4.  Subtract Line 3 from Line 2 to determine your tentative exclusion.'), instruction('md.source_documents.2025_resident_booklet.section_0049', 'Line 5.  Your pension exclusion is the smaller of your net taxable pension (Line 1) or the tentative exclusion (Line 4). Enter the smaller\namount on this line.'), instruction('md.source_documents.2025_resident_booklet.section_0051', 'Complete the PENSION EXCLUSION COMPUTATION WORK-\nSHEET (13A). Copy the amount from Line 5 of the worksheet\nonto Line 10a, Form 502.')]
    excl_you = dollars(0)
    if yourself_checked:
        pension_you = fact(context, 'taxpayer_qualified_employee_retirement_system_income', type='money', label='Retirement income received as a pension, annuity or endowment from an "employee retirement system" qualified under Sections 401(a), 403 or 457(b) of the Internal Revenue Code. Disability retirement pension or annuity included on Line 1z of federal form 1040. - You')
        mil_pub_you = fact(context, 'taxpayer_military_and_public_safety_retirement_subtraction', type='money', label='Amount of military retirement (from code letter u on Form 502SU) and public safety retirement (from code letter v on Form 502SU) income subtracted on Maryland Form 502. - You')
        p_you = dollars(0) if pension_you is None else pension_you
        mp_you = dollars(0) if mil_pub_you is None else mil_pub_you
        line_1_you = max(dollars(0), p_you - mp_you)
        ss_you = fact(context, 'taxpayer_social_security_railroad_retirement_benefits', type='money', label='Total benefits you received from Social Security and/or Railroad Retirement, Tier I and Tier II (See Instructions for Part 5) - You')
        s_you = dollars(0) if ss_you is None else ss_you
        line_4_you = max(dollars(0), dollars(41200) - s_you)
        excl_you = min(line_1_you, line_4_you)
    excl_spouse = dollars(0)
    if spouse_checked:
        pension_spouse = fact(context, 'spouse_qualified_employee_retirement_system_income', type='money', label='Retirement income received as a pension, annuity or endowment from an "employee retirement system" qualified under Sections 401(a), 403 or 457(b) of the Internal Revenue Code. Disability retirement pension or annuity included on Line 1z of federal form 1040. - Spouse')
        mil_pub_spouse = fact(context, 'spouse_military_and_public_safety_retirement_subtraction', type='money', label='Amount of military retirement (from code letter u on Form 502SU) and public safety retirement (from code letter v on Form 502SU) income subtracted on Maryland Form 502. - Spouse')
        p_spouse = dollars(0) if pension_spouse is None else pension_spouse
        mp_spouse = dollars(0) if mil_pub_spouse is None else mil_pub_spouse
        line_1_spouse = max(dollars(0), p_spouse - mp_spouse)
        ss_spouse = fact(context, 'spouse_social_security_railroad_retirement_benefits', type='money', label='Total benefits you received from Social Security and/or Railroad Retirement, Tier I and Tier II (See Instructions for Part 5) - Spouse')
        s_spouse = dollars(0) if ss_spouse is None else ss_spouse
        line_4_spouse = max(dollars(0), dollars(41200) - s_spouse)
        excl_spouse = min(line_1_spouse, line_4_spouse)
    total_exclusion = excl_you + excl_spouse
    return value(total_exclusion, evidence=[embedded('10a.'), embedded('Pension exclusion from worksheet (13A)'), instruction('md.source_documents.2025_resident_booklet.section_0049', '2. Maximum allowable exclusion. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .\t$41,200\t$41,200'), instruction('md.source_documents.2025_resident_booklet.section_0049', '5. Pension Exclusion (Enter the smaller of Line 1 or 4 here and on Line 10a, Form 502.) If you and your\nspouse both qualify for the pension exclusion, combine your allowable exclusions and enter the total\namount on Line 10a, Form 502'), instruction('md.source_documents.2025_resident_booklet.section_0049', 'Line 1.  Enter your qualifying pension and retirement annuity included in your federal adjusted gross income. Do not include any amount\nsubtracted for military retirement income (see code letter u in Instruction 13) or public safety retirement income\n(see code letter v in Instruction 13).'), instruction('md.source_documents.2025_resident_booklet.section_0049', 'Line 4.  Subtract Line 3 from Line 2 to determine your tentative exclusion.'), instruction('md.source_documents.2025_resident_booklet.section_0049', 'Line 5.  Your pension exclusion is the smaller of your net taxable pension (Line 1) or the tentative exclusion (Line 4). Enter the smaller\namount on this line.'), instruction('md.source_documents.2025_resident_booklet.section_0051', 'Complete the PENSION EXCLUSION COMPUTATION WORK-\nSHEET (13A). Copy the amount from Line 5 of the worksheet\nonto Line 10a, Form 502.')])

@field_rule(target='md.source_documents.2025_form_502.page_2.field_44', type='boolean', mode='user_entry')
def ranger_pension_exclusion_taxpayer(context):
    claimed = fact(context, 'ranger_pension_exclusion_taxpayer', type='boolean', label='Ranger pension exclusion from worksheet (13E) Yourself')
    if claimed is None:
        return no_value(evidence=[embedded('10b.'), embedded('Ranger pension exclusion from worksheet (13E)'), embedded('Yourself')])
    return value(claimed, evidence=[embedded('10b.'), embedded('Ranger pension exclusion from worksheet (13E)'), embedded('Yourself')])

@field_rule(target='md.source_documents.2025_form_502.page_2.field_45', type='boolean', mode='user_entry')
def ranger_pension_exclusion_spouse(context):
    status = choice(context, 'filing_status', label='Filing status', options={'single': 'Single', 'married_filing_jointly': 'Married filing joint return or spouse had no income', 'married_filing_separately': 'Married filing separately', 'head_of_household': 'Head of household', 'qualifying_surviving_spouse': 'Qualifying surviving spouse with dependent child', 'dependent_taxpayer': 'Dependent taxpayer'})
    if status is not None and status != 'married_filing_jointly':
        return no_value(evidence=[embedded('10b.'), embedded('Ranger pension exclusion from worksheet (13E)'), embedded('Spouse')])
    claimed = fact(context, 'ranger_pension_exclusion_spouse', type='boolean', label='Ranger pension exclusion from worksheet (13E) Spouse')
    if claimed is None:
        return no_value(evidence=[embedded('10b.'), embedded('Ranger pension exclusion from worksheet (13E)'), embedded('Spouse')])
    return value(claimed, evidence=[embedded('10b.'), embedded('Ranger pension exclusion from worksheet (13E)'), embedded('Spouse')])

@field_rule(target='md.source_documents.2025_form_502.page_2.field_46', type='money', mode='calculated', provides='ranger_pension_exclusion_amount')
def ranger_pension_exclusion_amount(context):
    yourself_checked = field(context, 'md.source_documents.2025_form_502.page_2.field_44', type='boolean')
    spouse_checked = field(context, 'md.source_documents.2025_form_502.page_2.field_45', type='boolean')
    if not yourself_checked and (not spouse_checked):
        return no_value(evidence=[embedded('10b.'), embedded('Ranger pension exclusion from worksheet (13E)'), instruction('md.source_documents.2025_resident_booklet.section_0051', 'On Line 10b, Form 502 check the\napplicable box(es) for yourself and/or spouse.')])
    total = dollars(0)
    if yourself_checked:
        taxpayer_excl = semantic_value(context, 'taxpayer_ranger_pension_exclusion', type='money', blank='zero')
        total = total + taxpayer_excl
    if spouse_checked:
        spouse_excl = semantic_value(context, 'spouse_ranger_pension_exclusion', type='money', blank='zero')
        total = total + spouse_excl
    return value(total, evidence=[embedded('10b.'), embedded('Ranger pension exclusion from worksheet (13E)'), instruction('md.source_documents.2025_resident_booklet.section_0051', 'Combine your allowable exclusions\nfrom Line 8 of the worksheet and enter the total amount\non Line 10b, Form 502.'), instruction('md.source_documents.2025_resident_booklet.section_0056', 'Line 8. Enter smaller amount of Line 4 or Line 7. This is your excludable amount. If you and your spouse both qualify for the\npension exclusion, combine your allowable exclusions and enter the total amount on Line 10b, Form 502.')])

@field_rule(
    target="md.source_documents.2025_form_502.page_2.field_47",
    type="money",
    mode="user_entry",
)
def taxable_social_security_railroad_benefits(context):
    amount = fact(
        context,
        "taxable_social_security_railroad_benefits",
        type="money",
        label="Taxable Social Security and RR benefits (Tier I, II and supplemental) included in Line 1.",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("11."),
                embedded(
                    "Taxable Social Security and RR\u2008benefits (Tier I, II and supplemental) included in Line 1."
                ),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("11."),
            embedded(
                "Taxable Social Security and RR\u2008benefits (Tier I, II and supplemental) included in Line 1."
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502.page_2.field_48",
    type="money",
    mode="user_entry",
)
def income_received_during_nonresidence(context):
    amount = fact(
        context,
        "income_received_during_nonresidence",
        type="money",
        label="Income received during period of nonresidence (See Instruction 26.).",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("12."),
                embedded(
                    "Income received during period of nonresidence (See Instruction 26.)."
                ),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("12."),
            embedded(
                "Income received during period of nonresidence (See Instruction 26.)."
            ),
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_502.page_2.field_49",
    type="text",
    mode="user_entry",
)
def form_502su_subtractions_code_1(context):
    code = fact(
        context,
        "form_502su_subtractions_code.code_1",
        type="text",
        label="Subtractions from attached Form 502SU.",
    )
    if code is None:
        return no_value(
            evidence=[
                embedded("13."),
                embedded("Subtractions from attached Form 502SU."),
            ]
        )
    return value(
        code,
        evidence=[
            embedded("13."),
            embedded("Subtractions from attached Form 502SU."),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502.page_2.field_50",
    type="text",
    mode="user_entry",
)
def form_502su_subtractions_code_2(context):
    code = fact(
        context,
        "form_502su_subtractions_code.code_2",
        type="text",
        label="Subtractions from attached Form 502SU.",
    )
    if code is None:
        return no_value(
            evidence=[
                embedded("13."),
                embedded("Subtractions from attached Form 502SU."),
            ]
        )
    return value(
        code,
        evidence=[
            embedded("13."),
            embedded("Subtractions from attached Form 502SU."),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502.page_2.field_51",
    type="text",
    mode="user_entry",
)
def form_502su_subtractions_code_3(context):
    code = fact(
        context,
        "form_502su_subtractions_code.code_3",
        type="text",
        label="Subtractions from attached Form 502SU.",
    )
    if code is None:
        return no_value(
            evidence=[
                embedded("13."),
                embedded("Subtractions from attached Form 502SU."),
            ]
        )
    return value(
        code,
        evidence=[
            embedded("13."),
            embedded("Subtractions from attached Form 502SU."),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502.page_2.field_52",
    type="text",
    mode="user_entry",
)
def form_502su_subtractions_code_4(context):
    code = fact(
        context,
        "form_502su_subtractions_code.code_4",
        type="text",
        label="Subtractions from attached Form 502SU.",
    )
    if code is None:
        return no_value(
            evidence=[
                embedded("13."),
                embedded("Subtractions from attached Form 502SU."),
            ]
        )
    return value(
        code,
        evidence=[
            embedded("13."),
            embedded("Subtractions from attached Form 502SU."),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502.page_2.field_53",
    type="money",
    mode="copied",
)
def subtractions_from_form_502su(context):
    amount = semantic_value(
        context,
        "subtractions_from_form_502su",
        type="money",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("13."),
                embedded("Subtractions from attached Form 502SU."),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("13."),
            embedded("Subtractions from attached Form 502SU."),
        ],
    )

@field_rule(target='md.source_documents.2025_form_502.page_2.field_54', type='money', mode='calculated', provides='two_income_subtraction')
def two_income_subtraction(context):
    ev = [embedded('14.'), embedded('Two-income subtraction from worksheet in Instruction 13.'), instruction('md.source_documents.2025_resident_booklet.section_0055', '1. ENTER the portion of federal adjusted gross income from Line 1 of Form 502 attributable to each\nspouse.'), instruction('md.source_documents.2025_resident_booklet.section_0055', '2. ENTER the portion of additions to income from Line 6 of Form 502 attributable to each spouse.'), instruction('md.source_documents.2025_resident_booklet.section_0055', '3. ADD Lines 1 and 2.'), instruction('md.source_documents.2025_resident_booklet.section_0055', '4. ENTER the portion of subtractions from income from Lines 8 through 13 of Form 502 attributable to\neach spouse.'), instruction('md.source_documents.2025_resident_booklet.section_0055', '5. SUBTRACT Line 4 from Line 3.'), instruction('md.source_documents.2025_resident_booklet.section_0055', '6. COMPARE the amounts on Lines 5 (a) and (b) and enter the smaller amount here but not less than zero.'), instruction('md.source_documents.2025_resident_booklet.section_0055', '7. ENTER $1,200 or the amount on Line 6, whichever is less. ENTER this amount on Line 14 of Form 502.'), instruction('md.source_documents.2025_resident_booklet.section_0059', 'Line 14. TWO-INCOME SUBTRACTION. You may subtract\nup to $1,200 if both spouses have income subject to Maryland\ntax and you file a joint return. To compute the subtraction,\ncomplete the TWO-INCOME MARRIED COUPLE SUBTRACTION\nWORKSHEET (13D).')]
    is_joint = field(context, 'md.source_documents.2025_form_502.page_1.field_27', type='choice') == 'married_filing_jointly'
    if not is_joint:
        return no_value(evidence=[embedded('14.'), embedded('Two-income subtraction from worksheet in Instruction 13.'), instruction('md.source_documents.2025_resident_booklet.section_0055', '1. ENTER the portion of federal adjusted gross income from Line 1 of Form 502 attributable to each\nspouse.'), instruction('md.source_documents.2025_resident_booklet.section_0055', '2. ENTER the portion of additions to income from Line 6 of Form 502 attributable to each spouse.'), instruction('md.source_documents.2025_resident_booklet.section_0055', '3. ADD Lines 1 and 2.'), instruction('md.source_documents.2025_resident_booklet.section_0055', '4. ENTER the portion of subtractions from income from Lines 8 through 13 of Form 502 attributable to\neach spouse.'), instruction('md.source_documents.2025_resident_booklet.section_0055', '5. SUBTRACT Line 4 from Line 3.'), instruction('md.source_documents.2025_resident_booklet.section_0055', '6. COMPARE the amounts on Lines 5 (a) and (b) and enter the smaller amount here but not less than zero.'), instruction('md.source_documents.2025_resident_booklet.section_0055', '7. ENTER $1,200 or the amount on Line 6, whichever is less. ENTER this amount on Line 14 of Form 502.'), instruction('md.source_documents.2025_resident_booklet.section_0059', 'Line 14. TWO-INCOME SUBTRACTION. You may subtract\nup to $1,200 if both spouses have income subject to Maryland\ntax and you file a joint return. To compute the subtraction,\ncomplete the TWO-INCOME MARRIED COUPLE SUBTRACTION\nWORKSHEET (13D).')])
    fagi_you = fact(context, 'two_income_subtraction.taxpayer_fagi', type='money', label='Portion of federal adjusted gross income attributable to you')
    fagi_spouse = fact(context, 'two_income_subtraction.spouse_fagi', type='money', label='Portion of federal adjusted gross income attributable to spouse')
    additions_you = fact(context, 'two_income_subtraction.taxpayer_additions', type='money', label='Portion of additions to income from Line 6 attributable to you')
    additions_spouse = fact(context, 'two_income_subtraction.spouse_additions', type='money', label='Portion of additions to income from Line 6 attributable to spouse')
    subtractions_you = fact(context, 'two_income_subtraction.taxpayer_subtractions', type='money', label='Portion of subtractions from income from Lines 8 through 13 attributable to you')
    subtractions_spouse = fact(context, 'two_income_subtraction.spouse_subtractions', type='money', label='Portion of subtractions from income from Lines 8 through 13 attributable to spouse')
    if fagi_you is None and fagi_spouse is None and (additions_you is None) and (additions_spouse is None):
        return no_value(evidence=[embedded('14.'), embedded('Two-income subtraction from worksheet in Instruction 13.'), instruction('md.source_documents.2025_resident_booklet.section_0055', '1. ENTER the portion of federal adjusted gross income from Line 1 of Form 502 attributable to each\nspouse.'), instruction('md.source_documents.2025_resident_booklet.section_0055', '2. ENTER the portion of additions to income from Line 6 of Form 502 attributable to each spouse.'), instruction('md.source_documents.2025_resident_booklet.section_0055', '3. ADD Lines 1 and 2.'), instruction('md.source_documents.2025_resident_booklet.section_0055', '4. ENTER the portion of subtractions from income from Lines 8 through 13 of Form 502 attributable to\neach spouse.'), instruction('md.source_documents.2025_resident_booklet.section_0055', '5. SUBTRACT Line 4 from Line 3.'), instruction('md.source_documents.2025_resident_booklet.section_0055', '6. COMPARE the amounts on Lines 5 (a) and (b) and enter the smaller amount here but not less than zero.'), instruction('md.source_documents.2025_resident_booklet.section_0055', '7. ENTER $1,200 or the amount on Line 6, whichever is less. ENTER this amount on Line 14 of Form 502.'), instruction('md.source_documents.2025_resident_booklet.section_0059', 'Line 14. TWO-INCOME SUBTRACTION. You may subtract\nup to $1,200 if both spouses have income subject to Maryland\ntax and you file a joint return. To compute the subtraction,\ncomplete the TWO-INCOME MARRIED COUPLE SUBTRACTION\nWORKSHEET (13D).')])
    line_1_you = dollars(0) if fagi_you is None else fagi_you
    line_1_spouse = dollars(0) if fagi_spouse is None else fagi_spouse
    line_2_you = dollars(0) if additions_you is None else additions_you
    line_2_spouse = dollars(0) if additions_spouse is None else additions_spouse
    line_3_you = line_1_you + line_2_you
    line_3_spouse = line_1_spouse + line_2_spouse
    line_4_you = dollars(0) if subtractions_you is None else subtractions_you
    line_4_spouse = dollars(0) if subtractions_spouse is None else subtractions_spouse
    line_5_you = line_3_you - line_4_you
    line_5_spouse = line_3_spouse - line_4_spouse
    smaller = min(line_5_you, line_5_spouse)
    line_6 = max(dollars(0), smaller)
    line_7 = min(dollars(1200), line_6)
    if line_7 <= dollars(0):
        return no_value(evidence=[embedded('14.'), embedded('Two-income subtraction from worksheet in Instruction 13.'), instruction('md.source_documents.2025_resident_booklet.section_0055', '1. ENTER the portion of federal adjusted gross income from Line 1 of Form 502 attributable to each\nspouse.'), instruction('md.source_documents.2025_resident_booklet.section_0055', '2. ENTER the portion of additions to income from Line 6 of Form 502 attributable to each spouse.'), instruction('md.source_documents.2025_resident_booklet.section_0055', '3. ADD Lines 1 and 2.'), instruction('md.source_documents.2025_resident_booklet.section_0055', '4. ENTER the portion of subtractions from income from Lines 8 through 13 of Form 502 attributable to\neach spouse.'), instruction('md.source_documents.2025_resident_booklet.section_0055', '5. SUBTRACT Line 4 from Line 3.'), instruction('md.source_documents.2025_resident_booklet.section_0055', '6. COMPARE the amounts on Lines 5 (a) and (b) and enter the smaller amount here but not less than zero.'), instruction('md.source_documents.2025_resident_booklet.section_0055', '7. ENTER $1,200 or the amount on Line 6, whichever is less. ENTER this amount on Line 14 of Form 502.'), instruction('md.source_documents.2025_resident_booklet.section_0059', 'Line 14. TWO-INCOME SUBTRACTION. You may subtract\nup to $1,200 if both spouses have income subject to Maryland\ntax and you file a joint return. To compute the subtraction,\ncomplete the TWO-INCOME MARRIED COUPLE SUBTRACTION\nWORKSHEET (13D).')])
    return value(line_7, evidence=[embedded('14.'), embedded('Two-income subtraction from worksheet in Instruction 13.'), instruction('md.source_documents.2025_resident_booklet.section_0055', '1. ENTER the portion of federal adjusted gross income from Line 1 of Form 502 attributable to each\nspouse.'), instruction('md.source_documents.2025_resident_booklet.section_0055', '2. ENTER the portion of additions to income from Line 6 of Form 502 attributable to each spouse.'), instruction('md.source_documents.2025_resident_booklet.section_0055', '3. ADD Lines 1 and 2.'), instruction('md.source_documents.2025_resident_booklet.section_0055', '4. ENTER the portion of subtractions from income from Lines 8 through 13 of Form 502 attributable to\neach spouse.'), instruction('md.source_documents.2025_resident_booklet.section_0055', '5. SUBTRACT Line 4 from Line 3.'), instruction('md.source_documents.2025_resident_booklet.section_0055', '6. COMPARE the amounts on Lines 5 (a) and (b) and enter the smaller amount here but not less than zero.'), instruction('md.source_documents.2025_resident_booklet.section_0055', '7. ENTER $1,200 or the amount on Line 6, whichever is less. ENTER this amount on Line 14 of Form 502.'), instruction('md.source_documents.2025_resident_booklet.section_0059', 'Line 14. TWO-INCOME SUBTRACTION. You may subtract\nup to $1,200 if both spouses have income subject to Maryland\ntax and you file a joint return. To compute the subtraction,\ncomplete the TWO-INCOME MARRIED COUPLE SUBTRACTION\nWORKSHEET (13D).')])

@field_rule(
    target="md.source_documents.2025_form_502.page_2.field_55",
    type="money",
    mode="calculated",
    provides="total_subtractions",
)
def total_subtractions(context):
    line_8 = field(
        context,
        "md.source_documents.2025_form_502.page_2.field_39",
        type="money",
        blank="zero",
    )
    line_9 = field(
        context,
        "md.source_documents.2025_form_502.page_2.field_40",
        type="money",
        blank="zero",
    )
    line_10a = field(
        context,
        "md.source_documents.2025_form_502.page_2.field_43",
        type="money",
        blank="zero",
    )
    line_10b = field(
        context,
        "md.source_documents.2025_form_502.page_2.field_46",
        type="money",
        blank="zero",
    )
    line_11 = field(
        context,
        "md.source_documents.2025_form_502.page_2.field_47",
        type="money",
        blank="zero",
    )
    line_12 = field(
        context,
        "md.source_documents.2025_form_502.page_2.field_48",
        type="money",
        blank="zero",
    )
    line_13 = field(
        context,
        "md.source_documents.2025_form_502.page_2.field_53",
        type="money",
        blank="zero",
    )
    line_14 = field(
        context,
        "md.source_documents.2025_form_502.page_2.field_54",
        type="money",
        blank="zero",
    )
    form_502lu = semantic_value(
        context,
        "total_legislative_update_subtractions",
        type="money",
        blank="zero",
    )
    total = (
        line_8
        + line_9
        + line_10a
        + line_10b
        + line_11
        + line_12
        + line_13
        + line_14
        + form_502lu
    )
    return value(
        total,
        evidence=[
            embedded("15."),
            embedded("Total subtractions (Add Lines 8 through 14. See instructions.)"),
            instruction(
                "md.source_documents.2025_resident_booklet.section_0059",
                "Line 15. TOTAL SUBTRACTIONS. Add Lines 8 through 14.",
            ),
            instruction(
                "md.source_documents.2025_resident_booklet.section_0059",
                "The amount on Line 8 of Form 502LU is added to Line 15 Total subtractions.",
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502.page_2.field_56",
    type="money",
    mode="calculated",
    provides="maryland_adjusted_gross_income",
)
def maryland_adjusted_gross_income(context):
    line_7 = field(
        context,
        "md.source_documents.2025_form_502.page_2.field_38",
        type="money",
    )
    line_15 = field(
        context,
        "md.source_documents.2025_form_502.page_2.field_55",
        type="money",
        blank="zero",
    )
    if line_7 is None:
        return no_value(
            evidence=[
                embedded("16."),
                embedded("Maryland adjusted gross income (Subtract Line 15 from Line 7.)."),
            ]
        )
    return value(
        line_7 - line_15,
        evidence=[
            embedded("16."),
            embedded("Maryland adjusted gross income (Subtract Line 15 from Line 7.)."),
            instruction(
                "md.source_documents.2025_resident_booklet.section_0061",
                "Complete Lines 1–16 on Form 502. Line 16 is your Mary-\nland adjusted gross income.",
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502.page_2.field_57",
    type="choice",
    mode="choice",
)
def deduction_method_standard(context):
    method = choice(
        context,
        "deduction_method",
        label="Deduction method",
        options={
            "standard": "STANDARD DEDUCTION METHOD (Enter amount on Line 17.)",
            "itemized": "ITEMIZED DEDUCTION METHOD (Complete Lines 17a, 17b and 17c.)",
        },
    )
    if method == "standard":
        return value(
            "standard",
            evidence=[
                embedded("STANDARD DEDUCTION METHOD (Enter amount on Line 17.)"),
                instruction(
                    "md.source_documents.2025_resident_booklet.section_0062",
                    "Check one of the deduction\nmethod boxes to indicate which method you will use.",
                ),
            ],
        )
    return no_value(
        evidence=[
            embedded("STANDARD DEDUCTION METHOD (Enter amount on Line 17.)"),
            instruction(
                "md.source_documents.2025_resident_booklet.section_0062",
                "Check one of the deduction\nmethod boxes to indicate which method you will use.",
            ),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_502.page_2.field_58",
    type="choice",
    mode="choice",
)
def deduction_method_itemized(context):
    method = choice(
        context,
        "deduction_method",
        label="Deduction method",
        options={
            "standard": "STANDARD DEDUCTION METHOD (Enter amount on Line 17.)",
            "itemized": "ITEMIZED DEDUCTION METHOD (Complete Lines 17a, 17b and 17c.)",
        },
    )
    if method == "itemized":
        return value(
            "itemized",
            evidence=[
                embedded("ITEMIZED DEDUCTION METHOD (Complete Lines 17a, 17b and 17c.)"),
                instruction(
                    "md.source_documents.2025_resident_booklet.section_0062",
                    "Check one of the deduction\nmethod boxes to indicate which method you will use.",
                ),
            ],
        )
    return no_value(
        evidence=[
            embedded("ITEMIZED DEDUCTION METHOD (Complete Lines 17a, 17b and 17c.)"),
            instruction(
                "md.source_documents.2025_resident_booklet.section_0062",
                "Check one of the deduction\nmethod boxes to indicate which method you will use.",
            ),
        ]
    )

@field_rule(target='md.source_documents.2025_form_502.page_2.field_59', type='money', mode='user_entry')
def federal_itemized_deductions_amount(context):
    deductions = fact(context, 'federal_itemized_deductions', type='money', label='17a. Total federal itemized deductions (from Line 17, federal Schedule A).')
    if deductions is None:
        return no_value(evidence=[embedded('17a. Total federal itemized deductions (from Line 17, federal Schedule A). . . .'), instruction('md.source_documents.2025_resident_booklet.section_0060', 'Copy the amount from federal Form 1040, Schedule A, Line 17,\nTotal Itemized Deductions, on Line 17a of Form 502.')])
    return value(deductions, evidence=[embedded('17a. Total federal itemized deductions (from Line 17, federal Schedule A). . . .'), instruction('md.source_documents.2025_resident_booklet.section_0060', 'Copy the amount from federal Form 1040, Schedule A, Line 17,\nTotal Itemized Deductions, on Line 17a of Form 502.')])

@field_rule(target='md.source_documents.2025_form_502.page_2.field_60', type='money', mode='user_entry')
def state_and_local_income_taxes_deduction_amount(context):
    taxes = fact(context, 'state_and_local_income_taxes_deduction', type='money', label='17b. State and local income taxes (See Instruction 14.)')
    if taxes is None:
        return no_value(evidence=[embedded('17b. State and local income taxes (See Instruction 14.) . . . . . . . . . .'), instruction('md.source_documents.2025_resident_booklet.section_0060', 'State and local\nincome taxes used as a deduction for federal purposes must be\nentered on Line 17b (there are certain limitations on the deduc-\ntion amount of state and local tax. For more information, visit\nmarylandcomptroller.gov). Also, any amounts deducted as\ncontributions of Preservation or Conservation Easements for\nwhich a credit is claimed must be added to Line 17b.')])
    return value(taxes, evidence=[embedded('17b. State and local income taxes (See Instruction 14.) . . . . . . . . . .'), instruction('md.source_documents.2025_resident_booklet.section_0060', 'State and local\nincome taxes used as a deduction for federal purposes must be\nentered on Line 17b (there are certain limitations on the deduc-\ntion amount of state and local tax. For more information, visit\nmarylandcomptroller.gov). Also, any amounts deducted as\ncontributions of Preservation or Conservation Easements for\nwhich a credit is claimed must be added to Line 17b.')])

@field_rule(target='md.source_documents.2025_form_502.page_2.field_61', type='money', mode='calculated', provides='itemized_deduction_phaseout_amount')
def itemized_deduction_phaseout(context):
    ev = [embedded('17c. Itemized deduction phaseout amount (from worksheet in Instruction 14.).. 17c.'), instruction('md.source_documents.2025_resident_booklet.section_0060', 'If your federal adjusted gross income exceeds $200,000\n($100,000 for married individuals filing separately), then\nyour itemized deduction is subject to phaseout. Complete\nWorksheet 14A and input the phaseout amount on Line 17c.'), instruction('md.source_documents.2025_resident_booklet.section_0058', '2. Itemized Deduction Phaseout Income Threshold. . . 2. $100,000'), instruction('md.source_documents.2025_resident_booklet.section_0058', '2. Itemized Deduction Phaseout Income Threshold.. . 2. $200,000'), instruction('md.source_documents.2025_resident_booklet.section_0058', '(multiply Line 3 by .075)'), instruction('md.source_documents.2025_resident_booklet.section_0058', 'Enter the result on Line 17c of Form 502.')]
    method = choice(context, 'deduction_method', label='Deduction method', options={'standard': 'STANDARD DEDUCTION METHOD (Enter amount on Line 17.)', 'itemized': 'ITEMIZED DEDUCTION METHOD (Complete Lines 17a, 17b and 17c.)'})
    if method == 'standard':
        return no_value(evidence=[embedded('17c. Itemized deduction phaseout amount (from worksheet in Instruction 14.).. 17c.'), instruction('md.source_documents.2025_resident_booklet.section_0060', 'If your federal adjusted gross income exceeds $200,000\n($100,000 for married individuals filing separately), then\nyour itemized deduction is subject to phaseout. Complete\nWorksheet 14A and input the phaseout amount on Line 17c.'), instruction('md.source_documents.2025_resident_booklet.section_0058', '2. Itemized Deduction Phaseout Income Threshold. . . 2. $100,000'), instruction('md.source_documents.2025_resident_booklet.section_0058', '2. Itemized Deduction Phaseout Income Threshold.. . 2. $200,000'), instruction('md.source_documents.2025_resident_booklet.section_0058', '(multiply Line 3 by .075)'), instruction('md.source_documents.2025_resident_booklet.section_0058', 'Enter the result on Line 17c of Form 502.')])
    fagi = field(context, 'md.source_documents.2025_form_502.page_2.field_23', type='money')
    if fagi is None:
        return no_value(evidence=[embedded('17c. Itemized deduction phaseout amount (from worksheet in Instruction 14.).. 17c.'), instruction('md.source_documents.2025_resident_booklet.section_0060', 'If your federal adjusted gross income exceeds $200,000\n($100,000 for married individuals filing separately), then\nyour itemized deduction is subject to phaseout. Complete\nWorksheet 14A and input the phaseout amount on Line 17c.'), instruction('md.source_documents.2025_resident_booklet.section_0058', '2. Itemized Deduction Phaseout Income Threshold. . . 2. $100,000'), instruction('md.source_documents.2025_resident_booklet.section_0058', '2. Itemized Deduction Phaseout Income Threshold.. . 2. $200,000'), instruction('md.source_documents.2025_resident_booklet.section_0058', '(multiply Line 3 by .075)'), instruction('md.source_documents.2025_resident_booklet.section_0058', 'Enter the result on Line 17c of Form 502.')])
    status = choice(context, 'filing_status', label='Filing status', options={'single': 'Single', 'married_filing_jointly': 'Married filing joint return or spouse had no income', 'married_filing_separately': 'Married filing separately', 'head_of_household': 'Head of household', 'qualifying_surviving_spouse': 'Qualifying surviving spouse with dependent child', 'dependent_taxpayer': 'Dependent taxpayer'})
    if status == 'married_filing_separately':
        threshold = dollars(100000)
    else:
        threshold = dollars(200000)
    if fagi <= threshold:
        return no_value(evidence=[embedded('17c. Itemized deduction phaseout amount (from worksheet in Instruction 14.).. 17c.'), instruction('md.source_documents.2025_resident_booklet.section_0060', 'If your federal adjusted gross income exceeds $200,000\n($100,000 for married individuals filing separately), then\nyour itemized deduction is subject to phaseout. Complete\nWorksheet 14A and input the phaseout amount on Line 17c.'), instruction('md.source_documents.2025_resident_booklet.section_0058', '2. Itemized Deduction Phaseout Income Threshold. . . 2. $100,000'), instruction('md.source_documents.2025_resident_booklet.section_0058', '2. Itemized Deduction Phaseout Income Threshold.. . 2. $200,000'), instruction('md.source_documents.2025_resident_booklet.section_0058', '(multiply Line 3 by .075)'), instruction('md.source_documents.2025_resident_booklet.section_0058', 'Enter the result on Line 17c of Form 502.')])
    excess = fagi - threshold
    phaseout = round_cents(excess * 0.075)
    return value(phaseout, evidence=[embedded('17c. Itemized deduction phaseout amount (from worksheet in Instruction 14.).. 17c.'), instruction('md.source_documents.2025_resident_booklet.section_0060', 'If your federal adjusted gross income exceeds $200,000\n($100,000 for married individuals filing separately), then\nyour itemized deduction is subject to phaseout. Complete\nWorksheet 14A and input the phaseout amount on Line 17c.'), instruction('md.source_documents.2025_resident_booklet.section_0058', '2. Itemized Deduction Phaseout Income Threshold. . . 2. $100,000'), instruction('md.source_documents.2025_resident_booklet.section_0058', '2. Itemized Deduction Phaseout Income Threshold.. . 2. $200,000'), instruction('md.source_documents.2025_resident_booklet.section_0058', '(multiply Line 3 by .075)'), instruction('md.source_documents.2025_resident_booklet.section_0058', 'Enter the result on Line 17c of Form 502.')])

@field_rule(target='md.source_documents.2025_form_502.page_2.field_62', type='money', mode='calculated', provides='deduction_amount')
def deduction_amount(context):
    ev = [embedded('Subtract Line 17b and Line 17c from Line 17a and enter amount on Line 17'), embedded('17. Deduction amount (Part-year residents see Instruction 26 (l and m.)).. 17. 00'), instruction('md.source_documents.2025_resident_booklet.section_0062', 'If your filing status is single, dependent,\nor married filing separately, your standard deduction\namount is $3,350. If your filing status is married fil-\ning jointly, head of household, or qualifying surviving\nspouse, your standard deduction amount is $6,700. Write\nthe amount on Line 17 of Form 502.'), instruction('md.source_documents.2025_resident_booklet.section_0062', 'Enter the result on Line 17.')]
    method = choice(context, 'deduction_method', label='Deduction method', options={'standard': 'STANDARD DEDUCTION METHOD (Enter amount on Line 17.)', 'itemized': 'ITEMIZED DEDUCTION METHOD (Complete Lines 17a, 17b and 17c.)'})
    status = choice(context, 'filing_status', label='Filing status', options={'single': 'Single', 'married_filing_jointly': 'Married filing joint return or spouse had no income', 'married_filing_separately': 'Married filing separately', 'head_of_household': 'Head of household', 'qualifying_surviving_spouse': 'Qualifying surviving spouse with dependent child', 'dependent_taxpayer': 'Dependent taxpayer'})
    if status == 'single' or status == 'dependent_taxpayer' or status == 'married_filing_separately':
        std_deduction = dollars(3350)
    elif status == 'married_filing_jointly' or status == 'head_of_household' or status == 'qualifying_surviving_spouse':
        std_deduction = dollars(6700)
    else:
        std_deduction = None
    if method == 'itemized':
        line_17a = field(context, 'md.source_documents.2025_form_502.page_2.field_59', type='money')
        if line_17a is None:
            return no_value(evidence=ev)
        line_17b = field(context, 'md.source_documents.2025_form_502.page_2.field_60', type='money', blank='zero')
        line_17c = field(context, 'md.source_documents.2025_form_502.page_2.field_61', type='money', blank='zero')
        raw_deduction = max(dollars(0), line_17a - line_17b - line_17c)
        if std_deduction is not None and std_deduction > raw_deduction:
            raw_deduction = std_deduction
    elif method == 'standard' or method is None:
        if std_deduction is None:
            return no_value(evidence=ev)
        raw_deduction = std_deduction
    else:
        return no_value(evidence=ev)
    py_code = field(context, 'md.source_documents.2025_form_502.page_1.field_36', type='text')
    is_part_year = py_code is not None and ('P' in py_code or 'p' in py_code)
    if is_part_year:
        proration_ev = [instruction('md.source_documents.2025_resident_booklet.section_0123', 'If you itemize deductions, complete Lines 17a, 17b, and 17c.'), instruction('md.source_documents.2025_resident_booklet.section_0123', 'The standard deduction\nmust be prorated using the Maryland income factor.'), instruction('md.source_documents.2025_resident_booklet.section_0124', 'Divide Line 1 above by Line 2. Carry this\namount to six decimal places.'), instruction('md.source_documents.2025_resident_booklet.section_0124', 'The factor cannot exceed 1 (100%)\nand cannot be less than zero (0%).\nIf Line 1 is 0 or less, the factor is 0.')]
        line_16 = field(context, 'md.source_documents.2025_form_502.page_2.field_56', type='money')
        line_1 = field(context, 'md.source_documents.2025_form_502.page_2.field_23', type='money')
        if line_16 is None or line_1 is None:
            return no_value(evidence=[embedded('Subtract Line 17b and Line 17c from Line 17a and enter amount on Line 17'), embedded('17. Deduction amount (Part-year residents see Instruction 26 (l and m.)).. 17. 00'), instruction('md.source_documents.2025_resident_booklet.section_0062', 'If your filing status is single, dependent,\nor married filing separately, your standard deduction\namount is $3,350. If your filing status is married fil-\ning jointly, head of household, or qualifying surviving\nspouse, your standard deduction amount is $6,700. Write\nthe amount on Line 17 of Form 502.'), instruction('md.source_documents.2025_resident_booklet.section_0062', 'Enter the result on Line 17.'), instruction('md.source_documents.2025_resident_booklet.section_0123', 'If you itemize deductions, complete Lines 17a, 17b, and 17c.'), instruction('md.source_documents.2025_resident_booklet.section_0123', 'The standard deduction\nmust be prorated using the Maryland income factor.'), instruction('md.source_documents.2025_resident_booklet.section_0124', 'Divide Line 1 above by Line 2. Carry this\namount to six decimal places.'), instruction('md.source_documents.2025_resident_booklet.section_0124', 'The factor cannot exceed 1 (100%)\nand cannot be less than zero (0%).\nIf Line 1 is 0 or less, the factor is 0.')])
        if line_16 <= dollars(0):
            factor = 0.0
        elif line_1 <= dollars(0):
            factor = 1.0
        else:
            calc_factor = round_rate(line_16 / line_1, 6)
            factor = min(1.0, max(0.0, calc_factor))
        final_deduction = round_cents(raw_deduction * factor)
        return value(final_deduction, evidence=[embedded('Subtract Line 17b and Line 17c from Line 17a and enter amount on Line 17'), embedded('17. Deduction amount (Part-year residents see Instruction 26 (l and m.)).. 17. 00'), instruction('md.source_documents.2025_resident_booklet.section_0062', 'If your filing status is single, dependent,\nor married filing separately, your standard deduction\namount is $3,350. If your filing status is married fil-\ning jointly, head of household, or qualifying surviving\nspouse, your standard deduction amount is $6,700. Write\nthe amount on Line 17 of Form 502.'), instruction('md.source_documents.2025_resident_booklet.section_0062', 'Enter the result on Line 17.'), instruction('md.source_documents.2025_resident_booklet.section_0123', 'If you itemize deductions, complete Lines 17a, 17b, and 17c.'), instruction('md.source_documents.2025_resident_booklet.section_0123', 'The standard deduction\nmust be prorated using the Maryland income factor.'), instruction('md.source_documents.2025_resident_booklet.section_0124', 'Divide Line 1 above by Line 2. Carry this\namount to six decimal places.'), instruction('md.source_documents.2025_resident_booklet.section_0124', 'The factor cannot exceed 1 (100%)\nand cannot be less than zero (0%).\nIf Line 1 is 0 or less, the factor is 0.')])
    return value(raw_deduction, evidence=[embedded('Subtract Line 17b and Line 17c from Line 17a and enter amount on Line 17'), embedded('17. Deduction amount (Part-year residents see Instruction 26 (l and m.)).. 17. 00'), instruction('md.source_documents.2025_resident_booklet.section_0062', 'If your filing status is single, dependent,\nor married filing separately, your standard deduction\namount is $3,350. If your filing status is married fil-\ning jointly, head of household, or qualifying surviving\nspouse, your standard deduction amount is $6,700. Write\nthe amount on Line 17 of Form 502.'), instruction('md.source_documents.2025_resident_booklet.section_0062', 'Enter the result on Line 17.')])

@field_rule(
    target="md.source_documents.2025_form_502.page_2.field_63",
    type="money",
    mode="calculated",
    provides="net_income",
)
def net_income(context):
    line_16 = field(
        context,
        "md.source_documents.2025_form_502.page_2.field_56",
        type="money",
    )
    line_17 = field(
        context,
        "md.source_documents.2025_form_502.page_2.field_62",
        type="money",
        blank="zero",
    )
    if line_16 is None:
        return no_value(
            evidence=[
                embedded("18."),
                embedded(
                    "Net income (Subtract Line 17 from Line 16.). . . . . . . . . . . . . . . . 18."
                ),
            ]
        )
    return value(
        line_16 - line_17,
        evidence=[
            embedded("18."),
            embedded(
                "Net income (Subtract Line 17 from Line 16.). . . . . . . . . . . . . . . . 18."
            ),
        ],
    )

@field_rule(target='md.source_documents.2025_form_502.page_2.field_64', type='money', mode='calculated', provides='allowable_exemption_amount')
def allowable_exemption_amount(context):
    base_ev = [embedded('19.'), embedded('Exemption amount from Exemptions area (See Instruction 10.). . . . . . . . . . . . 19.'), instruction('md.source_documents.2025_resident_booklet.section_0041', 'Use the chart to determine the allowable exemption amount based upon the filing status.'), instruction('md.source_documents.2025_resident_booklet.section_0041', 'Total the exemption amount on the top of page 2 Form 502 to determine the total exemption allowance to subtract on Line 19 of Form 502.'), instruction('md.source_documents.2025_resident_booklet.section_0062', 'After completing the EXEMPTIONS area on your return (page 2),\nenter the total exemption amount on Line 19 of Form 502.')]
    proration_ev = [embedded('19.'), embedded('Exemption amount from Exemptions area (See Instruction 10.). . . . . . . . . . . . 19.'), instruction('md.source_documents.2025_resident_booklet.section_0041', 'Use the chart to determine the allowable exemption amount based upon the filing status.'), instruction('md.source_documents.2025_resident_booklet.section_0041', 'Total the exemption amount on the top of page 2 Form 502 to determine the total exemption allowance to subtract on Line 19 of Form 502.'), instruction('md.source_documents.2025_resident_booklet.section_0062', 'After completing the EXEMPTIONS area on your return (page 2),\nenter the total exemption amount on Line 19 of Form 502.'), instruction('md.source_documents.2025_resident_booklet.section_0123', 'The value of your exemptions (Line 19) must be prorated using the Maryland income factor. Prorate the exemption amount using the following formula:'), instruction('md.source_documents.2025_resident_booklet.section_0124', 'Divide Line 1 above by Line 2. Carry this\namount to six decimal places.'), instruction('md.source_documents.2025_resident_booklet.section_0124', 'The factor cannot exceed 1 (100%)\nand cannot be less than zero (0%).\nIf Line 1 is 0 or less, the factor is 0.')]
    status = field(context, 'md.source_documents.2025_form_502.page_1.field_26', type='choice')
    if status is None:
        status = field(context, 'md.source_documents.2025_form_502.page_1.field_27', type='choice')
    if status is None:
        status = field(context, 'md.source_documents.2025_form_502.page_1.field_28', type='choice')
    if status is None:
        status = field(context, 'md.source_documents.2025_form_502.page_1.field_30', type='choice')
    if status is None:
        status = field(context, 'md.source_documents.2025_form_502.page_1.field_31', type='choice')
    if status is None:
        status = field(context, 'md.source_documents.2025_form_502.page_1.field_32', type='choice')
    if status is None:
        status = choice(context, 'filing_status', label='Filing status', options={'single': 'Single', 'married_filing_jointly': 'Married filing joint return or spouse had no income', 'married_filing_separately': 'Married filing separately', 'head_of_household': 'Head of household', 'qualifying_surviving_spouse': 'Qualifying surviving spouse with dependent child', 'dependent_taxpayer': 'Dependent taxpayer'})
    fagi = field(context, 'md.source_documents.2025_form_502.page_2.field_23', type='money')
    if fagi is None:
        fagi = fact(context, 'federal_adjusted_gross_income', type='money', label='Adjusted gross income from your federal return.')
    if status is None or fagi is None:
        return no_value(evidence=base_ev)
    is_dep_filer = fact(context, 'taxpayer_can_be_claimed_as_dependent', type='boolean', label='Taxpayer can be claimed as a dependent on another return')
    chart_status = 'dependent_taxpayer' if is_dep_filer is True else status
    per_exemption = lookup(context, 'md.form502.exemption_amount_chart', keys=[chart_status, fagi], type='money', column='exemption_amount')
    if per_exemption is None:
        return no_value(evidence=[embedded('19.'), embedded('Exemption amount from Exemptions area (See Instruction 10.). . . . . . . . . . . . 19.'), instruction('md.source_documents.2025_resident_booklet.section_0041', 'Use the chart to determine the allowable exemption amount based upon the filing status.'), instruction('md.source_documents.2025_resident_booklet.section_0041', 'Total the exemption amount on the top of page 2 Form 502 to determine the total exemption allowance to subtract on Line 19 of Form 502.'), instruction('md.source_documents.2025_resident_booklet.section_0062', 'After completing the EXEMPTIONS area on your return (page 2),\nenter the total exemption amount on Line 19 of Form 502.')])
    count_a = field(context, 'md.source_documents.2025_form_502.page_2.field_5', type='whole_number', blank='zero')
    amount_b = field(context, 'md.source_documents.2025_form_502.page_2.field_12', type='money', blank='zero')
    count_c = field(context, 'md.source_documents.2025_form_502.page_2.field_13', type='whole_number', blank='zero')
    total_exemption = (count_a + count_c) * per_exemption + amount_b
    py_code = field(context, 'md.source_documents.2025_form_502.page_1.field_36', type='text')
    is_part_year = py_code is not None and ('P' in py_code or 'p' in py_code)
    if is_part_year:
        line_16 = field(context, 'md.source_documents.2025_form_502.page_2.field_56', type='money')
        line_1 = field(context, 'md.source_documents.2025_form_502.page_2.field_23', type='money')
        if line_16 is None or line_1 is None:
            return no_value(evidence=[embedded('19.'), embedded('Exemption amount from Exemptions area (See Instruction 10.). . . . . . . . . . . . 19.'), instruction('md.source_documents.2025_resident_booklet.section_0041', 'Use the chart to determine the allowable exemption amount based upon the filing status.'), instruction('md.source_documents.2025_resident_booklet.section_0041', 'Total the exemption amount on the top of page 2 Form 502 to determine the total exemption allowance to subtract on Line 19 of Form 502.'), instruction('md.source_documents.2025_resident_booklet.section_0062', 'After completing the EXEMPTIONS area on your return (page 2),\nenter the total exemption amount on Line 19 of Form 502.'), instruction('md.source_documents.2025_resident_booklet.section_0123', 'The value of your exemptions (Line 19) must be prorated using the Maryland income factor. Prorate the exemption amount using the following formula:'), instruction('md.source_documents.2025_resident_booklet.section_0124', 'Divide Line 1 above by Line 2. Carry this\namount to six decimal places.'), instruction('md.source_documents.2025_resident_booklet.section_0124', 'The factor cannot exceed 1 (100%)\nand cannot be less than zero (0%).\nIf Line 1 is 0 or less, the factor is 0.')])
        if line_16 <= dollars(0):
            factor = 0.0
        elif line_1 <= dollars(0):
            factor = 1.0
        else:
            calc_factor = round_rate(line_16 / line_1, 6)
            factor = min(1.0, max(0.0, calc_factor))
        final_exemption = round_cents(total_exemption * factor)
        return value(final_exemption, evidence=[embedded('19.'), embedded('Exemption amount from Exemptions area (See Instruction 10.). . . . . . . . . . . . 19.'), instruction('md.source_documents.2025_resident_booklet.section_0041', 'Use the chart to determine the allowable exemption amount based upon the filing status.'), instruction('md.source_documents.2025_resident_booklet.section_0041', 'Total the exemption amount on the top of page 2 Form 502 to determine the total exemption allowance to subtract on Line 19 of Form 502.'), instruction('md.source_documents.2025_resident_booklet.section_0062', 'After completing the EXEMPTIONS area on your return (page 2),\nenter the total exemption amount on Line 19 of Form 502.'), instruction('md.source_documents.2025_resident_booklet.section_0123', 'The value of your exemptions (Line 19) must be prorated using the Maryland income factor. Prorate the exemption amount using the following formula:'), instruction('md.source_documents.2025_resident_booklet.section_0124', 'Divide Line 1 above by Line 2. Carry this\namount to six decimal places.'), instruction('md.source_documents.2025_resident_booklet.section_0124', 'The factor cannot exceed 1 (100%)\nand cannot be less than zero (0%).\nIf Line 1 is 0 or less, the factor is 0.')])
    return value(total_exemption, evidence=[embedded('19.'), embedded('Exemption amount from Exemptions area (See Instruction 10.). . . . . . . . . . . . 19.'), instruction('md.source_documents.2025_resident_booklet.section_0041', 'Use the chart to determine the allowable exemption amount based upon the filing status.'), instruction('md.source_documents.2025_resident_booklet.section_0041', 'Total the exemption amount on the top of page 2 Form 502 to determine the total exemption allowance to subtract on Line 19 of Form 502.'), instruction('md.source_documents.2025_resident_booklet.section_0062', 'After completing the EXEMPTIONS area on your return (page 2),\nenter the total exemption amount on Line 19 of Form 502.')])

@field_rule(
    target="md.source_documents.2025_form_502.page_2.field_65",
    type="money",
    mode="calculated",
    provides="taxable_net_income",
)
def taxable_net_income(context):
    line_18 = field(
        context,
        "md.source_documents.2025_form_502.page_2.field_63",
        type="money",
    )
    line_19 = field(
        context,
        "md.source_documents.2025_form_502.page_2.field_64",
        type="money",
        blank="zero",
    )
    if line_18 is None:
        return no_value(
            evidence=[
                embedded("20."),
                embedded(
                    "Taxable net income (Subtract Line 19 from Line 18.). . . . . . . . . . . . 20."
                ),
            ]
        )
    return value(
        max(dollars(0), line_18 - line_19),
        evidence=[
            embedded("20."),
            embedded(
                "Taxable net income (Subtract Line 19 from Line 18.). . . . . . . . . . . . 20."
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502.page_2.field_66",
    type="money",
    mode="copied",
)
def net_capital_gain_income_subject_to_additional_tax(context):
    amount = semantic_value(
        context,
        "net_capital_gain_income_subject_to_additional_tax",
        type="money",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded(
                    "20a. Net capital gain income subject to additional tax from Line 9 of Form 502CG (Attach Form 502CG.).. 20a."
                ),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded(
                "20a. Net capital gain income subject to additional tax from Line 9 of Form 502CG (Attach Form 502CG.).. 20a."
            ),
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_502.page_3.field_1",
    type="money",
    mode="calculated",
    provides="maryland_tax",
)
def maryland_tax(context):
    ev_form_num = embedded("21.")
    ev_form_label = embedded(
        "Maryland tax (from Tax Table or Computation Worksheet Schedules I or II). . . . . . . 21."
    )
    ev_sec_63 = instruction(
        "md.source_documents.2025_resident_booklet.section_0063",
        "You must use the tax tables if your taxable income is less\nthan $100,000.",
    )
    ev_sec_64 = instruction(
        "md.source_documents.2025_resident_booklet.section_0064",
        "Find the income range in the tax table that applies to the amount\non Line 20 of Form 502. Find the Maryland tax corresponding to\nyour income range. Enter the tax amount on Line 21 of Form 502.\nIf your taxable income is $100,000 or more, use the MARYLAND\nTAX COMPUTATION WORKSHEET SCHEDULES (17A) at the\nend of the tax table.",
    )
    ev_sec_140 = instruction(
        "md.source_documents.2025_resident_booklet.section_0140",
        "Enter the tax amount on Line 21 of Form 502.",
    )
    ev_sched_1 = instruction(
        "md.source_documents.2025_resident_booklet.section_0141",
        "Tax Rate Schedule I - Use if your filing status is Single, Married Filing Separately, or Dependent Taxpayer.",
    )
    ev_cols_1 = instruction(
        "md.source_documents.2025_resident_booklet.section_0141",
        "Taxable Net Income\t(a)\t(b)\t(c)\t(d)\t(e)\t(f)\tMaryland Tax\nIf Line 20 of Form 502\tEnter the amount\tSubtraction\tSubtract Column\tMultiplication\tMultiply (c) by (d)\tAddition Amount\tAdd (e) to (f). Enter\n\tfrom Line 20 of\tAmount\t(b) from (a) and\tAmount\tenter here\t\tresult here and on\n\tForm 502\t\tenter here\t\t\t\tLine 21 of Form 502",
    )
    ev_sched_2 = instruction(
        "md.source_documents.2025_resident_booklet.section_0142",
        "Tax Rate Schedule II - Use if your filing status is Married Filing Joint, Head of Household, or Qualifying Surviving Spouse with Dependent Child.",
    )
    ev_cols_2 = instruction(
        "md.source_documents.2025_resident_booklet.section_0142",
        "Taxable Net Income\t(a)\t(b)\t(c)\t(d)\t(e)\t(f)\tMaryland Tax\nIf Line 20 of Form 502\tEnter the amount\tSubtraction Amount\tSubtract Column\tMultiplication\tMultiply (c) by (d)\tAddition Amount\tAdd (e) to (f). Enter\n\tfrom Line 20 of\t\t(b) from (a) and\tAmount\tenter here\t\tresult here and on\n\tForm 502\t\tenter here\t\t\t\tLine 21 of Form 502",
    )
    line_20 = field(
        context,
        "md.source_documents.2025_form_502.page_2.field_65",
        type="money",
    )
    if line_20 is None:
        return no_value(evidence=[ev_form_num, ev_form_label, ev_sec_63, ev_sec_64])
    if line_20 <= dollars(0):
        return value(
            dollars(0),
            evidence=[ev_form_num, ev_form_label, ev_sec_63, ev_sec_64],
        )
    if line_20 < dollars(100000):
        table_tax = lookup(
            context,
            "md.form502.maryland_tax_table",
            keys=[line_20],
            type="money",
            column="maryland_tax",
        )
        if table_tax is None:
            return no_value(
                evidence=[ev_form_num, ev_form_label, ev_sec_63, ev_sec_64, ev_sec_140]
            )
        return value(
            table_tax,
            evidence=[ev_form_num, ev_form_label, ev_sec_63, ev_sec_64, ev_sec_140],
        )
    status = field(
        context,
        "md.source_documents.2025_form_502.page_1.field_26",
        type="choice",
    )
    if status is None:
        status = field(
            context,
            "md.source_documents.2025_form_502.page_1.field_27",
            type="choice",
        )
    if status is None:
        status = field(
            context,
            "md.source_documents.2025_form_502.page_1.field_28",
            type="choice",
        )
    if status is None:
        status = field(
            context,
            "md.source_documents.2025_form_502.page_1.field_30",
            type="choice",
        )
    if status is None:
        status = field(
            context,
            "md.source_documents.2025_form_502.page_1.field_31",
            type="choice",
        )
    if status is None:
        status = field(
            context,
            "md.source_documents.2025_form_502.page_1.field_32",
            type="choice",
        )
    if status is None:
        return no_value(
            evidence=[ev_form_num, ev_form_label, ev_sec_63, ev_sec_64]
        )
    if status in ("single", "married_filing_separately", "dependent_taxpayer"):
        ev_sched = ev_sched_1
        ev_cols = ev_cols_1
    else:
        ev_sched = ev_sched_2
        ev_cols = ev_cols_2
    sub_amt = lookup(
        context,
        "md.form502.maryland_tax_computation_schedules",
        keys=[status, line_20],
        type="money",
        column="subtraction_amount",
    )
    mult_rate = lookup(
        context,
        "md.form502.maryland_tax_computation_schedules",
        keys=[status, line_20],
        type="rate",
        column="multiplication_amount",
    )
    add_amt = lookup(
        context,
        "md.form502.maryland_tax_computation_schedules",
        keys=[status, line_20],
        type="money",
        column="addition_amount",
    )
    if sub_amt is None or mult_rate is None or add_amt is None:
        fallback_tax = lookup(
            context,
            "md.form502.maryland_tax_table",
            keys=[line_20],
            type="money",
            column="maryland_tax",
        )
        if fallback_tax is None:
            return no_value(
                evidence=[
                    ev_form_num,
                    ev_form_label,
                    ev_sec_63,
                    ev_sec_64,
                    ev_sched,
                    ev_cols,
                ]
            )
        return value(
            fallback_tax,
            evidence=[ev_form_num, ev_form_label, ev_sec_63, ev_sec_64, ev_sec_140],
        )
    col_c = line_20 - sub_amt
    col_e = round_cents(col_c * mult_rate)
    tax = col_e + add_amt
    return value(
        tax,
        evidence=[
            ev_form_num,
            ev_form_label,
            ev_sec_63,
            ev_sec_64,
            ev_sched,
            ev_cols,
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502.page_3.field_2",
    type="money",
    mode="user_entry",
)
def recaptured_credit_from_form_502cr(context):
    ev_form = embedded(
        "21a. Recaptured credit from Part DD, Line 1 of Form 502CR. (Attach Form 502CR) . . . . . 21a."
    )
    ev_inst = instruction(
        "md.source_documents.2025_resident_booklet.section_0065",
        "Line 21a. Recaptured Credit Recaptured Credit from Part\nDD. Enter the amount of recaptured credit from Part DD, Line\n1 on the 502CR.",
    )
    amount = fact(
        context,
        "recapture_student_loan_debt_relief_tax_credit",
        type="money",
        label="Recaptured credit from Part DD, Line 1 of Form 502CR",
        description="Enter the amount of recaptured credit from Part DD, Line 1 of Form 502CR.",
    )
    if amount is None:
        return no_value(evidence=[ev_form, ev_inst])
    return value(amount, evidence=[ev_form, ev_inst])


@field_rule(
    target="md.source_documents.2025_form_502.page_3.field_3",
    type="money",
    mode="calculated",
    provides="additional_tax_on_net_capital_gain",
)
def additional_tax_on_net_capital_gain(context):
    ev_form = embedded(
        "21b. Additional tax on net capital gain income. Multiply Line 20a by .02. . . . . . . . . . 21b."
    )
    ev_inst = instruction(
        "md.source_documents.2025_resident_booklet.section_0065",
        "Line 21b. Additional Tax on Net Capital Gain Income\nIf you reported federal adjusted gross income of more\nthan $350,000 on Line 1 and capital gain income on Line\n1c, certain net capital gain income is subject to additional tax.\nSee Form 502CG instructions for additional information. Multiply\nthe amount on Line 20a by .02.",
    )
    line_1 = field(
        context,
        "md.source_documents.2025_form_502.page_2.field_23",
        type="money",
    )
    if line_1 is not None and line_1 <= dollars(350000):
        return no_value(evidence=[ev_form, ev_inst])
    line_1c = field(
        context,
        "md.source_documents.2025_form_502.page_2.field_26",
        type="money",
    )
    if line_1c is not None and line_1c <= dollars(0):
        return no_value(evidence=[ev_form, ev_inst])
    line_20a = field(
        context,
        "md.source_documents.2025_form_502.page_2.field_66",
        type="money",
    )
    if line_20a is None:
        return no_value(evidence=[ev_form, ev_inst])
    if line_20a <= dollars(0):
        return value(dollars(0), evidence=[ev_form, ev_inst])
    additional_tax = round_cents(line_20a * 0.02)
    return value(additional_tax, evidence=[ev_form, ev_inst])

@field_rule(
    target="md.source_documents.2025_form_502.page_3.field_4",
    type="money",
    mode="calculated",
    provides="earned_income_credit",
)
def earned_income_credit(context):
    cit_form = embedded(
        "Earned income credit (EIC) (See Instruction 18.). . . . . . . . . . . . . . . . . 22."
    )
    cit_sec66_a = instruction(
        "md.source_documents.2025_resident_booklet.section_0066",
        "• If you are a married couple filing either a joint or separate\nMaryland return or have at least one qualifying child, complete\nthe STATE EARNED INCOME CREDIT WORKSHEET (18A) to cal-\nculate the amount to enter on Line 22 of Form 502.",
    )
    cit_sec66_b = instruction(
        "md.source_documents.2025_resident_booklet.section_0066",
        "• If you are filing as single, head of household, or qualifying\nsurviving spouse and DO NOT have a qualifying child, complete\nthe STATE EARNED INCOME CREDIT/ REFUNDABLE EARNED IN-\nCOME CREDIT WORKSHEET (18A.1) to calculate the amounts to\nenter on Line 22 and Line 44 of Form 502.",
    )
    cit_sec66_c = instruction(
        "md.source_documents.2025_resident_booklet.section_0066",
        "If you are a married\n\ncouple filing either a joint or separate Maryland return, or you\nhave at least one qualifying child, then you may claim one-half\n(50%) of the federal credit on your Maryland return.",
    )
    cit_sec67 = instruction(
        "md.source_documents.2025_resident_booklet.section_0067",
        "2. Federal earned income credit\nx 50%\n(.50). Enter this amount here and on Line 22\nof Form 502. . . . . . . . . . . . . . . . 2.______________",
    )
    cit_sec68 = instruction(
        "md.source_documents.2025_resident_booklet.section_0068",
        "2. Enter your federal earned income credit, here and\non Line 22 of Form 502. . . . . . . . . . . . 2.______________",
    )
    cit_sec123 = instruction(
        "md.source_documents.2025_resident_booklet.section_0123",
        "o. You must prorate your earned income, poverty level, and refundable earned income credits using the Maryland income factor.",
    )
    cit_sec124_a = instruction(
        "md.source_documents.2025_resident_booklet.section_0124",
        "Divide Line 1 above by Line 2. Carry this\namount to six decimal places.",
    )
    cit_sec124_b = instruction(
        "md.source_documents.2025_resident_booklet.section_0124",
        "The factor cannot exceed 1 (100%)\nand cannot be less than zero (0%).\nIf Line 1 is 0 or less, the factor is 0.",
    )
    cit_sec124_c = instruction(
        "md.source_documents.2025_resident_booklet.section_0124",
        "Multiply your federal earned income credit by the Maryland\n\nincome factor from Line 3 of the MARYLAND INCOME\nFACTOR WORKSHEET (26A). Enter the result as the\nfederal earned income credit amount on Line 2 of the\nSTATE\nEARNED\nINCOME\nCREDIT\nWORKSHEET\n(18A)\nin Instruction 18",
    )

    fed_eic = fact(
        context,
        "federal_earned_income_credit",
        type="money",
        label="Federal earned income credit from federal Form 1040",
    )
    if fed_eic is None or fed_eic <= dollars(0):
        return no_value(
            evidence=[
                cit_form,
                cit_sec66_a,
                cit_sec66_b,
                cit_sec66_c,
                cit_sec67,
                cit_sec68,
            ]
        )

    py_code = field(
        context,
        "md.source_documents.2025_form_502.page_1.field_36",
        type="text",
    )
    is_part_year = py_code is not None and ("P" in py_code or "p" in py_code)

    if is_part_year:
        line_16 = field(
            context,
            "md.source_documents.2025_form_502.page_2.field_56",
            type="money",
        )
        line_1 = field(
            context,
            "md.source_documents.2025_form_502.page_2.field_23",
            type="money",
        )
        if line_16 is None or line_1 is None:
            return no_value(
                evidence=[
                    cit_form,
                    cit_sec66_a,
                    cit_sec66_b,
                    cit_sec66_c,
                    cit_sec67,
                    cit_sec68,
                    cit_sec123,
                    cit_sec124_a,
                    cit_sec124_b,
                    cit_sec124_c,
                ]
            )
        if line_16 <= dollars(0):
            factor = 0.0
        elif line_1 <= dollars(0):
            factor = 1.0
        else:
            calc_factor = round_rate(line_16 / line_1, 6)
            factor = min(1.0, max(0.0, calc_factor))
        base_eic = round_cents(fed_eic * factor)
    else:
        base_eic = fed_eic

    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing joint return or spouse had no income",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse with dependent child",
            "dependent_taxpayer": "Dependent taxpayer",
        },
    )
    with_child = fact(
        context,
        "claiming_eic_with_qualifying_child",
        type="boolean",
        label="Check this box if you are claiming the Maryland Earned Income Credit with a qualifying child.",
    )

    if (
        status == "married_filing_jointly"
        or status == "married_filing_separately"
        or with_child
    ):
        credit = round_cents(base_eic * 0.5)
    else:
        credit = base_eic

    if credit <= dollars(0):
        return no_value(
            evidence=[
                cit_form,
                cit_sec66_a,
                cit_sec66_b,
                cit_sec66_c,
                cit_sec67,
                cit_sec68,
                cit_sec123,
                cit_sec124_a,
                cit_sec124_b,
                cit_sec124_c,
            ]
        )
    return value(
        credit,
        evidence=[
            cit_form,
            cit_sec66_a,
            cit_sec66_b,
            cit_sec66_c,
            cit_sec67,
            cit_sec68,
            cit_sec123,
            cit_sec124_a,
            cit_sec124_b,
            cit_sec124_c,
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502.page_3.field_5",
    type="boolean",
    mode="user_entry",
)
def claiming_eic_not_qualifying_federal(context):
    claimed = fact(
        context,
        "claiming_eic_not_qualifying_federal",
        type="boolean",
        label="Check this box if you are claiming the Maryland Earned Income Credit, but do not qualify for the federal Earned Income Credit.",
    )
    if claimed is None:
        return no_value(
            evidence=[
                embedded(
                    "Check this box if you are claiming the Maryland Earned Income Credit,"
                ),
                embedded(
                    "but do not qualify for the federal Earned Income Credit."
                ),
            ]
        )
    return value(
        claimed,
        evidence=[
            embedded(
                "Check this box if you are claiming the Maryland Earned Income Credit,"
            ),
            embedded(
                "but do not qualify for the federal Earned Income Credit."
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502.page_3.field_6",
    type="boolean",
    mode="user_entry",
)
def claiming_eic_with_qualifying_child(context):
    claimed = fact(
        context,
        "claiming_eic_with_qualifying_child",
        type="boolean",
        label="Check this box if you are claiming the Maryland Earned Income Credit with a qualifying child.",
    )
    if claimed is None:
        return no_value(
            evidence=[
                embedded(
                    "Check this box if you are claiming the Maryland Earned Income Credit"
                ),
                embedded("with a qualifying child."),
            ]
        )
    return value(
        claimed,
        evidence=[
            embedded(
                "Check this box if you are claiming the Maryland Earned Income Credit"
            ),
            embedded("with a qualifying child."),
        ],
    )

@field_rule(target='md.source_documents.2025_form_502.page_3.field_7', type='money', mode='calculated', provides='poverty_level_credit')
def poverty_level_credit(context):
    ev_form = embedded('23.')
    ev_form_label = embedded('Poverty level credit (See Instruction 18.). . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 23.')
    ev_sec69_calc = instruction('md.source_documents.2025_resident_booklet.section_0069', 'Complete the STATE POVERTY LEVEL CREDIT WORKSHEET\n(18B) to calculate the amount to enter on Line 23 of Form 502.')
    ev_sec69_dep = instruction('md.source_documents.2025_resident_booklet.section_0069', 'You are not eligible for this credit if you checked filing\nstatus 6 (dependent taxpayer) on your Maryland income tax return.')
    ev_ws_line1 = instruction('md.source_documents.2025_resident_booklet.section_0070', '1. Enter the amount from Line 7 of Form 502.')
    ev_ws_line2 = instruction('md.source_documents.2025_resident_booklet.section_0070', '2. Enter the total of your salary, wages, tips and\nother employee compensation and net profit from\nself-employment here, and on Line 1b of Form\n502, if Line 1b is currently blank.')
    ev_ws_line3 = instruction('md.source_documents.2025_resident_booklet.section_0070', '3. Find the number of persons in your family/\nhousehold from the chart that is the same\nas the number of persons entered on your\nfederal tax return. Enter the income level that\ncorresponds to the number of persons.')
    ev_ws_line4 = instruction('md.source_documents.2025_resident_booklet.section_0070', '4. Enter the amount from Line 1 or 2,\nwhichever is larger. Compare Lines 3 and 4.\nIf Line 4 is greater than or equal to Line 3,\nSTOP HERE. You do not qualify for this\ncredit. If Line 3 is greater than Line 4,\ncontinue to Line 5.')
    ev_ws_line5 = instruction('md.source_documents.2025_resident_booklet.section_0070', '5. Multiply Line 2 by 5% (.05). This is your\nState Poverty Level Credit. Enter that\namount here and on Line 23 of Form 502.\n(Part-year residents or members of the\nmilitary, see Instruction 26(o))')
    ev_prorate_o = instruction('md.source_documents.2025_resident_booklet.section_0123', 'o. You must prorate your earned income, poverty level, and refundable earned income credits using the Maryland income factor.')
    ev_prorate_26a = instruction('md.source_documents.2025_resident_booklet.section_0124', 'Multiply the amount from Line 5 of the STATE POVERTY\nLEVEL CREDIT WORKSHEET (18B) in Instruction 18 by the\nMaryland income factor and enter this amount as the credit\non Line 23 of Form 502.')
    ev_factor_div = instruction('md.source_documents.2025_resident_booklet.section_0124', 'Divide Line 1 above by Line 2. Carry this\namount to six decimal places.')
    ev_factor_bounds = instruction('md.source_documents.2025_resident_booklet.section_0124', 'The factor cannot exceed 1 (100%)\nand cannot be less than zero (0%).\nIf Line 1 is 0 or less, the factor is 0.')
    all_evidence = [ev_form, ev_form_label, ev_sec69_calc, ev_sec69_dep, ev_ws_line1, ev_ws_line2, ev_ws_line3, ev_ws_line4, ev_ws_line5, ev_prorate_o, ev_prorate_26a, ev_factor_div, ev_factor_bounds]
    status = choice(context, 'filing_status', label='Filing status', options={'single': 'Single', 'married_filing_jointly': 'Married filing joint return or spouse had no income', 'married_filing_separately': 'Married filing separately', 'head_of_household': 'Head of household', 'qualifying_surviving_spouse': 'Qualifying surviving spouse with dependent child', 'dependent_taxpayer': 'Dependent taxpayer'})
    if status == 'dependent_taxpayer':
        return no_value(evidence=[ev_form, ev_form_label, ev_sec69_calc, ev_sec69_dep, ev_ws_line1, ev_ws_line2, ev_ws_line3, ev_ws_line4, ev_ws_line5, ev_prorate_o, ev_prorate_26a, ev_factor_div, ev_factor_bounds])
    line_1 = field(context, 'md.source_documents.2025_form_502.page_2.field_38', type='money')
    if line_1 is None:
        return no_value(evidence=[ev_form, ev_form_label, ev_sec69_calc, ev_sec69_dep, ev_ws_line1, ev_ws_line2, ev_ws_line3, ev_ws_line4, ev_ws_line5, ev_prorate_o, ev_prorate_26a, ev_factor_div, ev_factor_bounds])
    line_2 = field(context, 'md.source_documents.2025_form_502.page_2.field_25', type='money')
    if line_2 is None:
        line_2 = field(context, 'md.source_documents.2025_form_502.page_2.field_24', type='money')
    if line_2 is None or line_2 <= dollars(0):
        return no_value(evidence=[ev_form, ev_form_label, ev_sec69_calc, ev_sec69_dep, ev_ws_line1, ev_ws_line2, ev_ws_line3, ev_ws_line4, ev_ws_line5, ev_prorate_o, ev_prorate_26a, ev_factor_div, ev_factor_bounds])
    household_size = fact(context, 'household_size', type='whole_number', label='Number of persons in family/household')
    if household_size is None:
        pers_count = field(context, 'md.source_documents.2025_form_502.page_2.field_5', type='whole_number')
        dep_count = field(context, 'md.source_documents.2025_form_502.page_2.field_13', type='whole_number')
        if pers_count is not None:
            if dep_count is not None:
                household_size = pers_count + dep_count
            else:
                household_size = pers_count
    if household_size is None or household_size < 1:
        return no_value(evidence=[ev_form, ev_form_label, ev_sec69_calc, ev_sec69_dep, ev_ws_line1, ev_ws_line2, ev_ws_line3, ev_ws_line4, ev_ws_line5, ev_prorate_o, ev_prorate_26a, ev_factor_div, ev_factor_bounds])
    if household_size <= 8:
        poverty_guideline = lookup(context, 'md.form502.poverty_income_guidelines', keys=[household_size], type='money', column='income_level')
    else:
        base_8 = lookup(context, 'md.form502.poverty_income_guidelines', keys=[whole_number(8)], type='money', column='income_level')
        poverty_guideline = (base_8 + (household_size - 8) * dollars(5500)) if base_8 is not None else None
    if poverty_guideline is None:
        return no_value(evidence=[ev_form, ev_form_label, ev_sec69_calc, ev_sec69_dep, ev_ws_line1, ev_ws_line2, ev_ws_line3, ev_ws_line4, ev_ws_line5, ev_prorate_o, ev_prorate_26a, ev_factor_div, ev_factor_bounds])
    larger = max(line_1, line_2)
    if larger >= poverty_guideline:
        return no_value(evidence=[ev_form, ev_form_label, ev_sec69_calc, ev_sec69_dep, ev_ws_line1, ev_ws_line2, ev_ws_line3, ev_ws_line4, ev_ws_line5, ev_prorate_o, ev_prorate_26a, ev_factor_div, ev_factor_bounds])
    credit = round_cents(line_2 * 0.05)
    py_code = field(context, 'md.source_documents.2025_form_502.page_1.field_36', type='text')
    is_part_year = py_code is not None and ('P' in py_code or 'p' in py_code)
    if is_part_year:
        line_16 = field(context, 'md.source_documents.2025_form_502.page_2.field_56', type='money')
        line_1_fagi = field(context, 'md.source_documents.2025_form_502.page_2.field_23', type='money')
        if line_16 is None or line_1_fagi is None:
            return no_value(evidence=[ev_form, ev_form_label, ev_sec69_calc, ev_sec69_dep, ev_ws_line1, ev_ws_line2, ev_ws_line3, ev_ws_line4, ev_ws_line5, ev_prorate_o, ev_prorate_26a, ev_factor_div, ev_factor_bounds])
        if line_16 <= dollars(0):
            factor = 0.0
        elif line_1_fagi <= dollars(0):
            factor = 1.0
        else:
            calc_factor = round_rate(line_16 / line_1_fagi, 6)
            factor = min(1.0, max(0.0, calc_factor))
        credit = round_cents(credit * factor)
    if credit <= dollars(0):
        return no_value(evidence=[ev_form, ev_form_label, ev_sec69_calc, ev_sec69_dep, ev_ws_line1, ev_ws_line2, ev_ws_line3, ev_ws_line4, ev_ws_line5, ev_prorate_o, ev_prorate_26a, ev_factor_div, ev_factor_bounds])
    return value(credit, evidence=[ev_form, ev_form_label, ev_sec69_calc, ev_sec69_dep, ev_ws_line1, ev_ws_line2, ev_ws_line3, ev_ws_line4, ev_ws_line5, ev_prorate_o, ev_prorate_26a, ev_factor_div, ev_factor_bounds])

@field_rule(target='md.source_documents.2025_form_502.page_3.field_8', type='money', mode='copied')
def other_income_tax_credits_individuals(context):
    credits = semantic_value(context, 'part_aa_total_credits', type='money')
    ev = [embedded('24.'), embedded('Other income tax credits for individuals from Part AA, Line 14 of Form 502CR (Attach Form 502CR.). . 24.'), instruction('md.source_documents.2025_resident_booklet.section_0072', 'Line 24. OTHER INCOME TAX CREDITS FOR INDIVIDU-\nALS. Enter the total of your income tax credits as listed below.\nComplete and attach Form 502CR with Form 502.')]
    if credits is None:
        return no_value(evidence=[embedded('24.'), embedded('Other income tax credits for individuals from Part AA, Line 14 of Form 502CR (Attach Form 502CR.). . 24.'), instruction('md.source_documents.2025_resident_booklet.section_0072', 'Line 24. OTHER INCOME TAX CREDITS FOR INDIVIDU-\nALS. Enter the total of your income tax credits as listed below.\nComplete and attach Form 502CR with Form 502.')])
    return value(credits, evidence=[embedded('24.'), embedded('Other income tax credits for individuals from Part AA, Line 14 of Form 502CR (Attach Form 502CR.). . 24.'), instruction('md.source_documents.2025_resident_booklet.section_0072', 'Line 24. OTHER INCOME TAX CREDITS FOR INDIVIDU-\nALS. Enter the total of your income tax credits as listed below.\nComplete and attach Form 502CR with Form 502.')])

@field_rule(target='md.source_documents.2025_form_502.page_3.field_9', type='money', mode='calculated', provides='total_credits')
def total_credits(context):
    line_22 = field(context, 'md.source_documents.2025_form_502.page_3.field_4', type='money', blank='zero')
    line_23 = field(context, 'md.source_documents.2025_form_502.page_3.field_7', type='money', blank='zero')
    line_24 = field(context, 'md.source_documents.2025_form_502.page_3.field_8', type='money', blank='zero')
    total = line_22 + line_23 + line_24
    return value(total, evidence=[embedded('26.'), embedded('Total credits (Add Lines 22 through 25.). . . . . . . . . . . . . . . . 26.')])

@field_rule(target='md.source_documents.2025_form_502.page_3.field_10', type='money', mode='calculated', provides='maryland_tax_after_credits')
def maryland_tax_after_credits(context):
    ev = [embedded('27.'), embedded('Maryland tax after credits (Add Lines 21 through 21b, then subtract Line 26.) If less than 0,'), embedded('enter 0 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 27.')]
    line_21 = field(context, 'md.source_documents.2025_form_502.page_3.field_1', type='money')
    if line_21 is None:
        return no_value(evidence=[embedded('27.'), embedded('Maryland tax after credits (Add Lines 21 through 21b, then subtract Line 26.) If less than 0,'), embedded('enter 0 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 27.')])
    line_21a = field(context, 'md.source_documents.2025_form_502.page_3.field_2', type='money', blank='zero')
    line_21b = field(context, 'md.source_documents.2025_form_502.page_3.field_3', type='money', blank='zero')
    line_26 = field(context, 'md.source_documents.2025_form_502.page_3.field_9', type='money', blank='zero')
    tax_after_credits = line_21 + line_21a + line_21b - line_26
    result = max(dollars(0), tax_after_credits)
    return value(result, evidence=[embedded('27.'), embedded('Maryland tax after credits (Add Lines 21 through 21b, then subtract Line 26.) If less than 0,'), embedded('enter 0 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 27.')])

@field_rule(target='md.source_documents.2025_form_502.page_3.field_11', type='rate', mode='calculated', provides='local_tax_rate')
def local_tax_rate_amount(context):
    ev_page = [embedded('28.'), embedded('Local tax (See Instruction 19 for tax rates and worksheet.) Multiply Line 20 by'), embedded('your local tax rate .0')]
    ev_chart = [embedded('28.'), embedded('Local tax (See Instruction 19 for tax rates and worksheet.) Multiply Line 20 by'), embedded('your local tax rate .0'), instruction('md.source_documents.2025_resident_booklet.section_0074', 'Use\nthe LOCAL TAX RATE CHART and the LOCAL TAX WORKSHEET\n(19A) to figure your local income tax.'), instruction('md.source_documents.2025_resident_booklet.section_0076', 'Multiply the taxable net income by your local tax rate from the LOCAL\nTAX RATE CHART for the county in which you were a resident on\nthe last day of the tax year. Enter the result on Line 28 of Form 502.\nThis is your local income tax.')]
    ev_frederick = [embedded('28.'), embedded('Local tax (See Instruction 19 for tax rates and worksheet.) Multiply Line 20 by'), embedded('your local tax rate .0'), instruction('md.source_documents.2025_resident_booklet.section_0075', '** Frederick Co. The local tax rates for taxable year 2025 are\nas follows:'), instruction('md.source_documents.2025_resident_booklet.section_0075', '(1) .0225 for taxpayers who have a taxable net income of at'), instruction('md.source_documents.2025_resident_booklet.section_0075', 'least $1 and not exceeding $25,000;'), instruction('md.source_documents.2025_resident_booklet.section_0075', '(2) .0275 for taxpayers who have a taxable net income of at'), instruction('md.source_documents.2025_resident_booklet.section_0075', 'least $25,001 and not exceeding $50,000;'), instruction('md.source_documents.2025_resident_booklet.section_0075', '(3) .0296 for taxpayers who have a taxable net income of at'), instruction('md.source_documents.2025_resident_booklet.section_0075', 'least $50,001 and not exceeding $150,000; or'), instruction('md.source_documents.2025_resident_booklet.section_0075', '(4) .0320 for taxpayers who have a taxable net income of'), instruction('md.source_documents.2025_resident_booklet.section_0075', '$150,001 or more;'), instruction('md.source_documents.2025_resident_booklet.section_0075', 'least $25,001 and not exceeding $100,000;'), instruction('md.source_documents.2025_resident_booklet.section_0075', 'least $100,001 and not exceeding $250,000; or'), instruction('md.source_documents.2025_resident_booklet.section_0075', '$250,001 or more.')]
    county_raw = field(context, 'md.source_documents.2025_form_502.page_1.field_25', type='text')
    subdiv_raw = field(context, 'md.source_documents.2025_form_502.page_1.field_20', type='text')
    if county_raw is not None:
        name = county_raw
    elif subdiv_raw is not None:
        name = subdiv_raw
    else:
        return no_value(evidence=[embedded('28.'), embedded('Local tax (See Instruction 19 for tax rates and worksheet.) Multiply Line 20 by'), embedded('your local tax rate .0')])
    subdivision = None
    if 'Anne Arundel' in name or 'ANNE ARUNDEL' in name or 'anne arundel' in name:
        subdivision = 'Anne Arundel County'
    elif 'Baltimore City' in name or 'BALTIMORE CITY' in name or 'baltimore city' in name:
        subdivision = 'Baltimore City'
    elif 'Baltimore' in name or 'BALTIMORE' in name or 'baltimore' in name:
        subdivision = 'Baltimore County'
    elif 'Allegany' in name or 'ALLEGANY' in name or 'allegany' in name:
        subdivision = 'Allegany County'
    elif 'Calvert' in name or 'CALVERT' in name or 'calvert' in name:
        subdivision = 'Calvert County'
    elif 'Caroline' in name or 'CAROLINE' in name or 'caroline' in name:
        subdivision = 'Caroline County'
    elif 'Carroll' in name or 'CARROLL' in name or 'carroll' in name:
        subdivision = 'Carroll County'
    elif 'Cecil' in name or 'CECIL' in name or 'cecil' in name:
        subdivision = 'Cecil County'
    elif 'Charles' in name or 'CHARLES' in name or 'charles' in name:
        subdivision = 'Charles County'
    elif 'Dorchester' in name or 'DORCHESTER' in name or 'dorchester' in name:
        subdivision = 'Dorchester County'
    elif 'Frederick' in name or 'FREDERICK' in name or 'frederick' in name:
        subdivision = 'Frederick County'
    elif 'Garrett' in name or 'GARRETT' in name or 'garrett' in name:
        subdivision = 'Garrett County'
    elif 'Harford' in name or 'HARFORD' in name or 'harford' in name:
        subdivision = 'Harford County'
    elif 'Howard' in name or 'HOWARD' in name or 'howard' in name:
        subdivision = 'Howard County'
    elif 'Kent' in name or 'KENT' in name or 'kent' in name:
        subdivision = 'Kent County'
    elif 'Montgomery' in name or 'MONTGOMERY' in name or 'montgomery' in name:
        subdivision = 'Montgomery County'
    elif 'Prince George' in name or 'PRINCE GEORGE' in name or 'prince george' in name:
        subdivision = 'Prince George’s County'
    elif 'Queen Anne' in name or 'QUEEN ANNE' in name or 'queen anne' in name:
        subdivision = 'Queen Anne’s County'
    elif 'Somerset' in name or 'SOMERSET' in name or 'somerset' in name:
        subdivision = 'Somerset County'
    elif 'Mary' in name or 'MARY' in name or 'mary' in name:
        subdivision = 'St. Mary’s County'
    elif 'Talbot' in name or 'TALBOT' in name or 'talbot' in name:
        subdivision = 'Talbot County'
    elif 'Washington' in name or 'WASHINGTON' in name or 'washington' in name:
        subdivision = 'Washington County'
    elif 'Wicomico' in name or 'WICOMICO' in name or 'wicomico' in name:
        subdivision = 'Wicomico County'
    elif 'Worcester' in name or 'WORCESTER' in name or 'worcester' in name:
        subdivision = 'Worcester County'
    else:
        subdivision = name
    if subdivision == 'Anne Arundel County':
        ev_aa = [embedded('28.'), embedded('Local tax (See Instruction 19 for tax rates and worksheet.) Multiply Line 20 by'), embedded('your local tax rate .0'), instruction('md.source_documents.2025_resident_booklet.section_0075', 'Anne Arundel County. . . . . . . . . . . . See below*'), instruction('md.source_documents.2025_resident_booklet.section_0076', '(Anne Arundel County residents use\nthe Anne Arundel County tax table (beginning on p. 34)).')]
        return no_value(evidence=[embedded('28.'), embedded('Local tax (See Instruction 19 for tax rates and worksheet.) Multiply Line 20 by'), embedded('your local tax rate .0'), instruction('md.source_documents.2025_resident_booklet.section_0075', 'Anne Arundel County. . . . . . . . . . . . See below*'), instruction('md.source_documents.2025_resident_booklet.section_0076', '(Anne Arundel County residents use\nthe Anne Arundel County tax table (beginning on p. 34)).')])
    rate = lookup(context, 'md.form502.local_tax_rate_chart', keys=[subdivision], type='rate', column='rate')
    if rate is not None:
        return value(rate, evidence=[embedded('28.'), embedded('Local tax (See Instruction 19 for tax rates and worksheet.) Multiply Line 20 by'), embedded('your local tax rate .0'), instruction('md.source_documents.2025_resident_booklet.section_0074', 'Use\nthe LOCAL TAX RATE CHART and the LOCAL TAX WORKSHEET\n(19A) to figure your local income tax.'), instruction('md.source_documents.2025_resident_booklet.section_0076', 'Multiply the taxable net income by your local tax rate from the LOCAL\nTAX RATE CHART for the county in which you were a resident on\nthe last day of the tax year. Enter the result on Line 28 of Form 502.\nThis is your local income tax.')])
    if subdivision == 'Frederick County':
        status = choice(context, 'filing_status', label='Filing status', options={'single': 'Single', 'married_filing_jointly': 'Married filing joint return or spouse had no income', 'married_filing_separately': 'Married filing separately', 'head_of_household': 'Head of household', 'qualifying_surviving_spouse': 'Qualifying surviving spouse with dependent child', 'dependent_taxpayer': 'Dependent taxpayer'})
        line_20 = field(context, 'md.source_documents.2025_form_502.page_2.field_65', type='money', blank='zero')
        if status == 'single' or status == 'married_filing_separately' or status == 'dependent_taxpayer':
            if line_20 <= dollars(25000):
                f_rate = 0.0225
            elif line_20 <= dollars(50000):
                f_rate = 0.0275
            elif line_20 <= dollars(150000):
                f_rate = 0.0296
            else:
                f_rate = 0.032
        elif line_20 <= dollars(25000):
            f_rate = 0.0225
        elif line_20 <= dollars(100000):
            f_rate = 0.0275
        elif line_20 <= dollars(250000):
            f_rate = 0.0296
        else:
            f_rate = 0.032
        return value(f_rate, evidence=[embedded('28.'), embedded('Local tax (See Instruction 19 for tax rates and worksheet.) Multiply Line 20 by'), embedded('your local tax rate .0'), instruction('md.source_documents.2025_resident_booklet.section_0075', '** Frederick Co. The local tax rates for taxable year 2025 are\nas follows:'), instruction('md.source_documents.2025_resident_booklet.section_0075', '(1) .0225 for taxpayers who have a taxable net income of at'), instruction('md.source_documents.2025_resident_booklet.section_0075', 'least $1 and not exceeding $25,000;'), instruction('md.source_documents.2025_resident_booklet.section_0075', '(2) .0275 for taxpayers who have a taxable net income of at'), instruction('md.source_documents.2025_resident_booklet.section_0075', 'least $25,001 and not exceeding $50,000;'), instruction('md.source_documents.2025_resident_booklet.section_0075', '(3) .0296 for taxpayers who have a taxable net income of at'), instruction('md.source_documents.2025_resident_booklet.section_0075', 'least $50,001 and not exceeding $150,000; or'), instruction('md.source_documents.2025_resident_booklet.section_0075', '(4) .0320 for taxpayers who have a taxable net income of'), instruction('md.source_documents.2025_resident_booklet.section_0075', '$150,001 or more;'), instruction('md.source_documents.2025_resident_booklet.section_0075', 'least $25,001 and not exceeding $100,000;'), instruction('md.source_documents.2025_resident_booklet.section_0075', 'least $100,001 and not exceeding $250,000; or'), instruction('md.source_documents.2025_resident_booklet.section_0075', '$250,001 or more.')])
    return no_value(evidence=[embedded('28.'), embedded('Local tax (See Instruction 19 for tax rates and worksheet.) Multiply Line 20 by'), embedded('your local tax rate .0')])

@field_rule(target='md.source_documents.2025_form_502.page_3.field_12', type='money', mode='calculated', provides='local_tax')
def local_tax_amount(context):
    ev_base = [embedded('28.'), embedded('Local tax (See Instruction 19 for tax rates and worksheet.) Multiply Line 20 by'), embedded('or use the Local Tax Worksheet. . . . . . . . . . . . 28.')]
    ev_ws = [embedded('28.'), embedded('Local tax (See Instruction 19 for tax rates and worksheet.) Multiply Line 20 by'), embedded('or use the Local Tax Worksheet. . . . . . . . . . . . 28.'), instruction('md.source_documents.2025_resident_booklet.section_0074', 'Use\nthe LOCAL TAX RATE CHART and the LOCAL TAX WORKSHEET\n(19A) to figure your local income tax.'), instruction('md.source_documents.2025_resident_booklet.section_0076', 'Multiply the taxable net income by your local tax rate from the LOCAL\nTAX RATE CHART for the county in which you were a resident on\nthe last day of the tax year. Enter the result on Line 28 of Form 502.\nThis is your local income tax.'), instruction('md.source_documents.2025_resident_booklet.section_0076', '3. LOCAL income tax (Multiply Line 1 by Line 2.)\nEnter this amount on Line 28 of Form 502\nrounded to the nearest cent or whole\ndollar.. . . . . . . . . . . . . 3. $ ____________')]
    ev_aa_table = [embedded('28.'), embedded('Local tax (See Instruction 19 for tax rates and worksheet.) Multiply Line 20 by'), embedded('or use the Local Tax Worksheet. . . . . . . . . . . . 28.'), instruction('md.source_documents.2025_resident_booklet.section_0143', 'Enter the tax amount on Line 28 of Form 502.')]
    ev_aa_sched = [embedded('28.'), embedded('Local tax (See Instruction 19 for tax rates and worksheet.) Multiply Line 20 by'), embedded('or use the Local Tax Worksheet. . . . . . . . . . . . 28.'), instruction('md.source_documents.2025_resident_booklet.section_0144', 'Schedule (19D) below if your taxable net income is $100,000 or more.'), instruction('md.source_documents.2025_resident_booklet.section_0144', 'Subtract Column'), instruction('md.source_documents.2025_resident_booklet.section_0144', 'Multiply (c) by (d)'), instruction('md.source_documents.2025_resident_booklet.section_0144', 'Add (e) and (f).')]
    line_20 = field(context, 'md.source_documents.2025_form_502.page_2.field_65', type='money')
    if line_20 is None:
        return no_value(evidence=[embedded('28.'), embedded('Local tax (See Instruction 19 for tax rates and worksheet.) Multiply Line 20 by'), embedded('or use the Local Tax Worksheet. . . . . . . . . . . . 28.')])
    if line_20 <= dollars(0):
        return value(dollars(0), evidence=[embedded('28.'), embedded('Local tax (See Instruction 19 for tax rates and worksheet.) Multiply Line 20 by'), embedded('or use the Local Tax Worksheet. . . . . . . . . . . . 28.')])
    county_raw = field(context, 'md.source_documents.2025_form_502.page_1.field_25', type='text')
    subdiv_raw = field(context, 'md.source_documents.2025_form_502.page_1.field_20', type='text')
    name = ''
    if county_raw is not None:
        name = county_raw
    elif subdiv_raw is not None:
        name = subdiv_raw
    is_anne_arundel = 'Anne Arundel' in name or 'ANNE ARUNDEL' in name or 'anne arundel' in name
    if is_anne_arundel:
        status = choice(context, 'filing_status', label='Filing status', options={'single': 'Single', 'married_filing_jointly': 'Married filing joint return or spouse had no income', 'married_filing_separately': 'Married filing separately', 'head_of_household': 'Head of household', 'qualifying_surviving_spouse': 'Qualifying surviving spouse with dependent child', 'dependent_taxpayer': 'Dependent taxpayer'})
        if line_20 < dollars(100000):
            table_status = 'dependent' if status == 'dependent_taxpayer' else status
            aa_tax = lookup(context, 'md.form502.anne_arundel_county_tax_table', keys=[line_20, table_status], type='money', column='tax')
            if aa_tax is not None:
                return value(aa_tax, evidence=[embedded('28.'), embedded('Local tax (See Instruction 19 for tax rates and worksheet.) Multiply Line 20 by'), embedded('or use the Local Tax Worksheet. . . . . . . . . . . . 28.'), instruction('md.source_documents.2025_resident_booklet.section_0143', 'Enter the tax amount on Line 28 of Form 502.')])
            return no_value(evidence=[embedded('28.'), embedded('Local tax (See Instruction 19 for tax rates and worksheet.) Multiply Line 20 by'), embedded('or use the Local Tax Worksheet. . . . . . . . . . . . 28.'), instruction('md.source_documents.2025_resident_booklet.section_0143', 'Enter the tax amount on Line 28 of Form 502.')])
        else:
            col_b = lookup(context, 'md.form502.anne_arundel_county_tax_computation_schedules', keys=[status, line_20], type='money', column='subtraction_amount')
            col_d = lookup(context, 'md.form502.anne_arundel_county_tax_computation_schedules', keys=[status, line_20], type='rate', column='multiplication_amount')
            col_f = lookup(context, 'md.form502.anne_arundel_county_tax_computation_schedules', keys=[status, line_20], type='money', column='addition_amount')
            if col_b is not None and col_d is not None and (col_f is not None):
                col_c = line_20 - col_b
                col_e = round_cents(col_c * col_d)
                tax = col_e + col_f
                return value(tax, evidence=[embedded('28.'), embedded('Local tax (See Instruction 19 for tax rates and worksheet.) Multiply Line 20 by'), embedded('or use the Local Tax Worksheet. . . . . . . . . . . . 28.'), instruction('md.source_documents.2025_resident_booklet.section_0144', 'Schedule (19D) below if your taxable net income is $100,000 or more.'), instruction('md.source_documents.2025_resident_booklet.section_0144', 'Subtract Column'), instruction('md.source_documents.2025_resident_booklet.section_0144', 'Multiply (c) by (d)'), instruction('md.source_documents.2025_resident_booklet.section_0144', 'Add (e) and (f).')])
            return no_value(evidence=[embedded('28.'), embedded('Local tax (See Instruction 19 for tax rates and worksheet.) Multiply Line 20 by'), embedded('or use the Local Tax Worksheet. . . . . . . . . . . . 28.'), instruction('md.source_documents.2025_resident_booklet.section_0144', 'Schedule (19D) below if your taxable net income is $100,000 or more.'), instruction('md.source_documents.2025_resident_booklet.section_0144', 'Subtract Column'), instruction('md.source_documents.2025_resident_booklet.section_0144', 'Multiply (c) by (d)'), instruction('md.source_documents.2025_resident_booklet.section_0144', 'Add (e) and (f).')])
    rate = field(context, 'md.source_documents.2025_form_502.page_3.field_11', type='rate')
    if rate is not None:
        tax = round_cents(line_20 * rate)
        return value(tax, evidence=[embedded('28.'), embedded('Local tax (See Instruction 19 for tax rates and worksheet.) Multiply Line 20 by'), embedded('or use the Local Tax Worksheet. . . . . . . . . . . . 28.'), instruction('md.source_documents.2025_resident_booklet.section_0074', 'Use\nthe LOCAL TAX RATE CHART and the LOCAL TAX WORKSHEET\n(19A) to figure your local income tax.'), instruction('md.source_documents.2025_resident_booklet.section_0076', 'Multiply the taxable net income by your local tax rate from the LOCAL\nTAX RATE CHART for the county in which you were a resident on\nthe last day of the tax year. Enter the result on Line 28 of Form 502.\nThis is your local income tax.'), instruction('md.source_documents.2025_resident_booklet.section_0076', '3. LOCAL income tax (Multiply Line 1 by Line 2.)\nEnter this amount on Line 28 of Form 502\nrounded to the nearest cent or whole\ndollar.. . . . . . . . . . . . . 3. $ ____________')])
    return no_value(evidence=[embedded('28.'), embedded('Local tax (See Instruction 19 for tax rates and worksheet.) Multiply Line 20 by'), embedded('or use the Local Tax Worksheet. . . . . . . . . . . . 28.')])

@field_rule(target='md.source_documents.2025_form_502.page_3.field_13', type='money', mode='calculated', provides='local_earned_income_credit')
def local_earned_income_credit_amount(context):
    ev = [embedded('29.'), embedded('Local earned income credit (from Local Earned Income Credit Worksheet in Instruction 19.). . 29.'), instruction('md.source_documents.2025_resident_booklet.section_0078', 'If you entered an earned income credit on Line 22 of Form 502,\ncomplete the LOCAL EARNED INCOME CREDIT WORKSHEET (19B).'), instruction('md.source_documents.2025_resident_booklet.section_0079', '1. Enter federal earned income credit from\nyour federal return'), instruction('md.source_documents.2025_resident_booklet.section_0079', '2. Enter your local tax rate from Line 2 of\nthe Local Tax Worksheet (Anne Arundel\nCounty residents use .0270)'), instruction('md.source_documents.2025_resident_booklet.section_0079', '3. Multiply Line 2 by 10 and enter on Line 4.'), instruction('md.source_documents.2025_resident_booklet.section_0079', 'Multiply Line 1 by Line 4. Enter here and\non Line 29 of Form 502')]
    line_22 = field(context, 'md.source_documents.2025_form_502.page_3.field_4', type='money')
    if line_22 is None or line_22 <= dollars(0):
        return no_value(evidence=[embedded('29.'), embedded('Local earned income credit (from Local Earned Income Credit Worksheet in Instruction 19.). . 29.'), instruction('md.source_documents.2025_resident_booklet.section_0078', 'If you entered an earned income credit on Line 22 of Form 502,\ncomplete the LOCAL EARNED INCOME CREDIT WORKSHEET (19B).'), instruction('md.source_documents.2025_resident_booklet.section_0079', '1. Enter federal earned income credit from\nyour federal return'), instruction('md.source_documents.2025_resident_booklet.section_0079', '2. Enter your local tax rate from Line 2 of\nthe Local Tax Worksheet (Anne Arundel\nCounty residents use .0270)'), instruction('md.source_documents.2025_resident_booklet.section_0079', '3. Multiply Line 2 by 10 and enter on Line 4.'), instruction('md.source_documents.2025_resident_booklet.section_0079', 'Multiply Line 1 by Line 4. Enter here and\non Line 29 of Form 502')])
    fed_eic = fact(context, 'federal_earned_income_credit', type='money', label='Federal earned income credit from federal Form 1040')
    if fed_eic is None or fed_eic <= dollars(0):
        return no_value(evidence=[embedded('29.'), embedded('Local earned income credit (from Local Earned Income Credit Worksheet in Instruction 19.). . 29.'), instruction('md.source_documents.2025_resident_booklet.section_0078', 'If you entered an earned income credit on Line 22 of Form 502,\ncomplete the LOCAL EARNED INCOME CREDIT WORKSHEET (19B).'), instruction('md.source_documents.2025_resident_booklet.section_0079', '1. Enter federal earned income credit from\nyour federal return'), instruction('md.source_documents.2025_resident_booklet.section_0079', '2. Enter your local tax rate from Line 2 of\nthe Local Tax Worksheet (Anne Arundel\nCounty residents use .0270)'), instruction('md.source_documents.2025_resident_booklet.section_0079', '3. Multiply Line 2 by 10 and enter on Line 4.'), instruction('md.source_documents.2025_resident_booklet.section_0079', 'Multiply Line 1 by Line 4. Enter here and\non Line 29 of Form 502')])
    county_raw = field(context, 'md.source_documents.2025_form_502.page_1.field_25', type='text')
    subdiv_raw = field(context, 'md.source_documents.2025_form_502.page_1.field_20', type='text')
    name = ''
    if county_raw is not None:
        name = county_raw
    elif subdiv_raw is not None:
        name = subdiv_raw
    is_anne_arundel = 'Anne Arundel' in name or 'ANNE ARUNDEL' in name or 'anne arundel' in name
    if is_anne_arundel:
        local_tax_rate = 0.027
    else:
        local_tax_rate = field(context, 'md.source_documents.2025_form_502.page_3.field_11', type='rate')
    if local_tax_rate is None:
        return no_value(evidence=[embedded('29.'), embedded('Local earned income credit (from Local Earned Income Credit Worksheet in Instruction 19.). . 29.'), instruction('md.source_documents.2025_resident_booklet.section_0078', 'If you entered an earned income credit on Line 22 of Form 502,\ncomplete the LOCAL EARNED INCOME CREDIT WORKSHEET (19B).'), instruction('md.source_documents.2025_resident_booklet.section_0079', '1. Enter federal earned income credit from\nyour federal return'), instruction('md.source_documents.2025_resident_booklet.section_0079', '2. Enter your local tax rate from Line 2 of\nthe Local Tax Worksheet (Anne Arundel\nCounty residents use .0270)'), instruction('md.source_documents.2025_resident_booklet.section_0079', '3. Multiply Line 2 by 10 and enter on Line 4.'), instruction('md.source_documents.2025_resident_booklet.section_0079', 'Multiply Line 1 by Line 4. Enter here and\non Line 29 of Form 502')])
    local_eic_rate = local_tax_rate * 10
    credit = round_cents(fed_eic * local_eic_rate)
    py_code = field(context, 'md.source_documents.2025_form_502.page_1.field_36', type='text')
    is_part_year = py_code is not None and ('P' in py_code or 'p' in py_code)
    if is_part_year:
        line_16 = field(context, 'md.source_documents.2025_form_502.page_2.field_56', type='money')
        line_1_fagi = field(context, 'md.source_documents.2025_form_502.page_2.field_23', type='money')
        if line_16 is None or line_1_fagi is None:
            return no_value(evidence=ev)
        if line_16 <= dollars(0):
            factor = 0.0
        elif line_1_fagi <= dollars(0):
            factor = 1.0
        else:
            factor = round_rate(min(1.0, max(0.0, line_16 / line_1_fagi)), 6)
        credit = round_cents(credit * factor)
    if credit <= dollars(0):
        return no_value(evidence=ev)
    return value(credit, evidence=ev)

@field_rule(target='md.source_documents.2025_form_502.page_3.field_14', type='money', mode='calculated', provides='local_poverty_level_credit')
def local_poverty_level_credit_amount(context):
    ev = [embedded('30.'), embedded('Local poverty level credit (from Local Poverty Level Credit Worksheet in Instruction 19.) . . . 30.'), instruction('md.source_documents.2025_resident_booklet.section_0080', 'If you entered a poverty level\ncredit on Line 23 of Form 502, complete the LOCAL POVERTY\nLEVEL CREDIT WORKSHEET (19C).'), instruction('md.source_documents.2025_resident_booklet.section_0081', 'A. ENTER the amount from Line 2 of the\n\nSTATE\nPOVERTY\nLEVEL\nCREDIT\nWORKSHEET (18B).'), instruction('md.source_documents.2025_resident_booklet.section_0081', 'Arundel County residents use .0270)'), instruction('md.source_documents.2025_resident_booklet.section_0081', 'C. MULTIPLY Line A by Line B. Enter the\n\namount here and on Line 30 of Form 502.'), instruction('md.source_documents.2025_resident_booklet.section_0123', 'o. You must prorate your earned income, poverty level, and refund-\n\nable earned income credits using the Maryland income factor.'), instruction('md.source_documents.2025_resident_booklet.section_0124', 'Divide Line 1 above by Line 2. Carry this\namount to six decimal places.'), instruction('md.source_documents.2025_resident_booklet.section_0124', 'The factor cannot exceed 1 (100%)\nand cannot be less than zero (0%).\nIf Line 1 is 0 or less, the factor is 0.'), instruction('md.source_documents.2025_resident_booklet.section_0124', 'Multiply the amount from Line c of\nthe LOCAL POVERTY LEVEL CREDIT WORKSHEET (19C) in\nInstruction 19 by the Maryland income factor and enter this\namount as the credit on Line 30 of Form 502.')]
    line_23 = field(context, 'md.source_documents.2025_form_502.page_3.field_7', type='money')
    if line_23 is None or line_23 <= dollars(0):
        return no_value(evidence=[embedded('30.'), embedded('Local poverty level credit (from Local Poverty Level Credit Worksheet in Instruction 19.) . . . 30.'), instruction('md.source_documents.2025_resident_booklet.section_0080', 'If you entered a poverty level\ncredit on Line 23 of Form 502, complete the LOCAL POVERTY\nLEVEL CREDIT WORKSHEET (19C).'), instruction('md.source_documents.2025_resident_booklet.section_0081', 'A. ENTER the amount from Line 2 of the\n\nSTATE\nPOVERTY\nLEVEL\nCREDIT\nWORKSHEET (18B).'), instruction('md.source_documents.2025_resident_booklet.section_0081', 'Arundel County residents use .0270)'), instruction('md.source_documents.2025_resident_booklet.section_0081', 'C. MULTIPLY Line A by Line B. Enter the\n\namount here and on Line 30 of Form 502.'), instruction('md.source_documents.2025_resident_booklet.section_0123', 'o. You must prorate your earned income, poverty level, and refund-\n\nable earned income credits using the Maryland income factor.'), instruction('md.source_documents.2025_resident_booklet.section_0124', 'Divide Line 1 above by Line 2. Carry this\namount to six decimal places.'), instruction('md.source_documents.2025_resident_booklet.section_0124', 'The factor cannot exceed 1 (100%)\nand cannot be less than zero (0%).\nIf Line 1 is 0 or less, the factor is 0.'), instruction('md.source_documents.2025_resident_booklet.section_0124', 'Multiply the amount from Line c of\nthe LOCAL POVERTY LEVEL CREDIT WORKSHEET (19C) in\nInstruction 19 by the Maryland income factor and enter this\namount as the credit on Line 30 of Form 502.')])
    line_a = field(context, 'md.source_documents.2025_form_502.page_2.field_25', type='money')
    if line_a is None:
        line_a = field(context, 'md.source_documents.2025_form_502.page_2.field_24', type='money')
    if line_a is None or line_a <= dollars(0):
        return no_value(evidence=[embedded('30.'), embedded('Local poverty level credit (from Local Poverty Level Credit Worksheet in Instruction 19.) . . . 30.'), instruction('md.source_documents.2025_resident_booklet.section_0080', 'If you entered a poverty level\ncredit on Line 23 of Form 502, complete the LOCAL POVERTY\nLEVEL CREDIT WORKSHEET (19C).'), instruction('md.source_documents.2025_resident_booklet.section_0081', 'A. ENTER the amount from Line 2 of the\n\nSTATE\nPOVERTY\nLEVEL\nCREDIT\nWORKSHEET (18B).'), instruction('md.source_documents.2025_resident_booklet.section_0081', 'Arundel County residents use .0270)'), instruction('md.source_documents.2025_resident_booklet.section_0081', 'C. MULTIPLY Line A by Line B. Enter the\n\namount here and on Line 30 of Form 502.'), instruction('md.source_documents.2025_resident_booklet.section_0123', 'o. You must prorate your earned income, poverty level, and refund-\n\nable earned income credits using the Maryland income factor.'), instruction('md.source_documents.2025_resident_booklet.section_0124', 'Divide Line 1 above by Line 2. Carry this\namount to six decimal places.'), instruction('md.source_documents.2025_resident_booklet.section_0124', 'The factor cannot exceed 1 (100%)\nand cannot be less than zero (0%).\nIf Line 1 is 0 or less, the factor is 0.'), instruction('md.source_documents.2025_resident_booklet.section_0124', 'Multiply the amount from Line c of\nthe LOCAL POVERTY LEVEL CREDIT WORKSHEET (19C) in\nInstruction 19 by the Maryland income factor and enter this\namount as the credit on Line 30 of Form 502.')])
    county_raw = field(context, 'md.source_documents.2025_form_502.page_1.field_25', type='text')
    subdiv_raw = field(context, 'md.source_documents.2025_form_502.page_1.field_20', type='text')
    name = ''
    if county_raw is not None:
        name = county_raw
    elif subdiv_raw is not None:
        name = subdiv_raw
    is_anne_arundel = 'Anne Arundel' in name or 'ANNE ARUNDEL' in name or 'anne arundel' in name
    if is_anne_arundel:
        local_tax_rate = 0.027
    else:
        local_tax_rate = field(context, 'md.source_documents.2025_form_502.page_3.field_11', type='rate')
    if local_tax_rate is None:
        return no_value(evidence=[embedded('30.'), embedded('Local poverty level credit (from Local Poverty Level Credit Worksheet in Instruction 19.) . . . 30.'), instruction('md.source_documents.2025_resident_booklet.section_0080', 'If you entered a poverty level\ncredit on Line 23 of Form 502, complete the LOCAL POVERTY\nLEVEL CREDIT WORKSHEET (19C).'), instruction('md.source_documents.2025_resident_booklet.section_0081', 'A. ENTER the amount from Line 2 of the\n\nSTATE\nPOVERTY\nLEVEL\nCREDIT\nWORKSHEET (18B).'), instruction('md.source_documents.2025_resident_booklet.section_0081', 'Arundel County residents use .0270)'), instruction('md.source_documents.2025_resident_booklet.section_0081', 'C. MULTIPLY Line A by Line B. Enter the\n\namount here and on Line 30 of Form 502.'), instruction('md.source_documents.2025_resident_booklet.section_0123', 'o. You must prorate your earned income, poverty level, and refund-\n\nable earned income credits using the Maryland income factor.'), instruction('md.source_documents.2025_resident_booklet.section_0124', 'Divide Line 1 above by Line 2. Carry this\namount to six decimal places.'), instruction('md.source_documents.2025_resident_booklet.section_0124', 'The factor cannot exceed 1 (100%)\nand cannot be less than zero (0%).\nIf Line 1 is 0 or less, the factor is 0.'), instruction('md.source_documents.2025_resident_booklet.section_0124', 'Multiply the amount from Line c of\nthe LOCAL POVERTY LEVEL CREDIT WORKSHEET (19C) in\nInstruction 19 by the Maryland income factor and enter this\namount as the credit on Line 30 of Form 502.')])
    credit = round_cents(line_a * local_tax_rate)
    py_code = field(context, 'md.source_documents.2025_form_502.page_1.field_36', type='text')
    is_part_year = py_code is not None and ('P' in py_code or 'p' in py_code)
    if is_part_year:
        line_16 = field(context, 'md.source_documents.2025_form_502.page_2.field_56', type='money')
        line_1 = field(context, 'md.source_documents.2025_form_502.page_2.field_23', type='money')
        if line_16 is None or line_1 is None:
            return no_value(evidence=[embedded('30.'), embedded('Local poverty level credit (from Local Poverty Level Credit Worksheet in Instruction 19.) . . . 30.'), instruction('md.source_documents.2025_resident_booklet.section_0080', 'If you entered a poverty level\ncredit on Line 23 of Form 502, complete the LOCAL POVERTY\nLEVEL CREDIT WORKSHEET (19C).'), instruction('md.source_documents.2025_resident_booklet.section_0081', 'A. ENTER the amount from Line 2 of the\n\nSTATE\nPOVERTY\nLEVEL\nCREDIT\nWORKSHEET (18B).'), instruction('md.source_documents.2025_resident_booklet.section_0081', 'Arundel County residents use .0270)'), instruction('md.source_documents.2025_resident_booklet.section_0081', 'C. MULTIPLY Line A by Line B. Enter the\n\namount here and on Line 30 of Form 502.'), instruction('md.source_documents.2025_resident_booklet.section_0123', 'o. You must prorate your earned income, poverty level, and refund-\n\nable earned income credits using the Maryland income factor.'), instruction('md.source_documents.2025_resident_booklet.section_0124', 'Divide Line 1 above by Line 2. Carry this\namount to six decimal places.'), instruction('md.source_documents.2025_resident_booklet.section_0124', 'The factor cannot exceed 1 (100%)\nand cannot be less than zero (0%).\nIf Line 1 is 0 or less, the factor is 0.'), instruction('md.source_documents.2025_resident_booklet.section_0124', 'Multiply the amount from Line c of\nthe LOCAL POVERTY LEVEL CREDIT WORKSHEET (19C) in\nInstruction 19 by the Maryland income factor and enter this\namount as the credit on Line 30 of Form 502.')])
        if line_16 <= dollars(0):
            factor = 0.0
        elif line_1 <= dollars(0):
            factor = 1.0
        else:
            calc_factor = round_rate(line_16 / line_1, 6)
            factor = min(1.0, max(0.0, calc_factor))
        credit = round_cents(credit * factor)
    if credit <= dollars(0):
        return no_value(evidence=[embedded('30.'), embedded('Local poverty level credit (from Local Poverty Level Credit Worksheet in Instruction 19.) . . . 30.'), instruction('md.source_documents.2025_resident_booklet.section_0080', 'If you entered a poverty level\ncredit on Line 23 of Form 502, complete the LOCAL POVERTY\nLEVEL CREDIT WORKSHEET (19C).'), instruction('md.source_documents.2025_resident_booklet.section_0081', 'A. ENTER the amount from Line 2 of the\n\nSTATE\nPOVERTY\nLEVEL\nCREDIT\nWORKSHEET (18B).'), instruction('md.source_documents.2025_resident_booklet.section_0081', 'Arundel County residents use .0270)'), instruction('md.source_documents.2025_resident_booklet.section_0081', 'C. MULTIPLY Line A by Line B. Enter the\n\namount here and on Line 30 of Form 502.'), instruction('md.source_documents.2025_resident_booklet.section_0123', 'o. You must prorate your earned income, poverty level, and refund-\n\nable earned income credits using the Maryland income factor.'), instruction('md.source_documents.2025_resident_booklet.section_0124', 'Divide Line 1 above by Line 2. Carry this\namount to six decimal places.'), instruction('md.source_documents.2025_resident_booklet.section_0124', 'The factor cannot exceed 1 (100%)\nand cannot be less than zero (0%).\nIf Line 1 is 0 or less, the factor is 0.'), instruction('md.source_documents.2025_resident_booklet.section_0124', 'Multiply the amount from Line c of\nthe LOCAL POVERTY LEVEL CREDIT WORKSHEET (19C) in\nInstruction 19 by the Maryland income factor and enter this\namount as the credit on Line 30 of Form 502.')])
    return value(credit, evidence=[embedded('30.'), embedded('Local poverty level credit (from Local Poverty Level Credit Worksheet in Instruction 19.) . . . 30.'), instruction('md.source_documents.2025_resident_booklet.section_0080', 'If you entered a poverty level\ncredit on Line 23 of Form 502, complete the LOCAL POVERTY\nLEVEL CREDIT WORKSHEET (19C).'), instruction('md.source_documents.2025_resident_booklet.section_0081', 'A. ENTER the amount from Line 2 of the\n\nSTATE\nPOVERTY\nLEVEL\nCREDIT\nWORKSHEET (18B).'), instruction('md.source_documents.2025_resident_booklet.section_0081', 'Arundel County residents use .0270)'), instruction('md.source_documents.2025_resident_booklet.section_0081', 'C. MULTIPLY Line A by Line B. Enter the\n\namount here and on Line 30 of Form 502.'), instruction('md.source_documents.2025_resident_booklet.section_0123', 'o. You must prorate your earned income, poverty level, and refund-\n\nable earned income credits using the Maryland income factor.'), instruction('md.source_documents.2025_resident_booklet.section_0124', 'Divide Line 1 above by Line 2. Carry this\namount to six decimal places.'), instruction('md.source_documents.2025_resident_booklet.section_0124', 'The factor cannot exceed 1 (100%)\nand cannot be less than zero (0%).\nIf Line 1 is 0 or less, the factor is 0.'), instruction('md.source_documents.2025_resident_booklet.section_0124', 'Multiply the amount from Line c of\nthe LOCAL POVERTY LEVEL CREDIT WORKSHEET (19C) in\nInstruction 19 by the Maryland income factor and enter this\namount as the credit on Line 30 of Form 502.')])

@field_rule(target='md.source_documents.2025_form_502.page_3.field_15', type='money', mode='copied')
def local_tax_credit_part_bb(context):
    credit = semantic_value(context, 'local_credit_for_tax_paid_to_other_state', type='money')
    ev = [embedded('31.'), embedded('Local tax credit from Part BB, Line 1 of Form 502CR (Attach Form 502CR.). . . . . . . 31.')]
    if credit is None:
        return no_value(evidence=[embedded('31.'), embedded('Local tax credit from Part BB, Line 1 of Form 502CR (Attach Form 502CR.). . . . . . . 31.')])
    return value(credit, evidence=[embedded('31.'), embedded('Local tax credit from Part BB, Line 1 of Form 502CR (Attach Form 502CR.). . . . . . . 31.')])

@field_rule(target='md.source_documents.2025_form_502.page_3.field_16', type='money', mode='calculated', provides='total_local_credits')
def total_local_credits(context):
    line_29 = field(context, 'md.source_documents.2025_form_502.page_3.field_13', type='money', blank='zero')
    line_30 = field(context, 'md.source_documents.2025_form_502.page_3.field_14', type='money', blank='zero')
    line_31 = field(context, 'md.source_documents.2025_form_502.page_3.field_15', type='money', blank='zero')
    total = line_29 + line_30 + line_31
    return value(total, evidence=[embedded('32.'), embedded('Total credits (Add Lines 29 through 31.). . . . . . . . . . . . . . . . 32.')])

@field_rule(target='md.source_documents.2025_form_502.page_3.field_17', type='money', mode='calculated', provides='local_tax_after_credits')
def local_tax_after_credits(context):
    ev = [embedded('33.'), embedded('Local tax after credits (Subtract Line 32 from Line 28.) If less than 0, enter 0. . . . . . . 33.')]
    line_28 = field(context, 'md.source_documents.2025_form_502.page_3.field_12', type='money')
    if line_28 is None:
        return no_value(evidence=[embedded('33.'), embedded('Local tax after credits (Subtract Line 32 from Line 28.) If less than 0, enter 0. . . . . . . 33.')])
    line_32 = field(context, 'md.source_documents.2025_form_502.page_3.field_16', type='money', blank='zero')
    result = max(dollars(0), line_28 - line_32)
    return value(result, evidence=[embedded('33.'), embedded('Local tax after credits (Subtract Line 32 from Line 28.) If less than 0, enter 0. . . . . . . 33.')])

@field_rule(target='md.source_documents.2025_form_502.page_3.field_18', type='money', mode='calculated', provides='total_maryland_and_local_tax')
def total_maryland_and_local_tax(context):
    ev = [embedded('34.'), embedded('Total Maryland and local tax (Add Lines 27 and 33.). . . . . . . . . . . . 34.'), instruction('md.source_documents.2025_resident_booklet.section_0082', 'Add your Maryland tax from Line 27 of Form 502 and your\nlocal tax from Line 33 of Form 502. Enter the result on\nLine 34 of Form 502.')]
    line_27 = field(context, 'md.source_documents.2025_form_502.page_3.field_10', type='money')
    line_33 = field(context, 'md.source_documents.2025_form_502.page_3.field_17', type='money')
    if line_27 is None and line_33 is None:
        return no_value(evidence=[embedded('34.'), embedded('Total Maryland and local tax (Add Lines 27 and 33.). . . . . . . . . . . . 34.'), instruction('md.source_documents.2025_resident_booklet.section_0082', 'Add your Maryland tax from Line 27 of Form 502 and your\nlocal tax from Line 33 of Form 502. Enter the result on\nLine 34 of Form 502.')])
    tax_27 = dollars(0) if line_27 is None else line_27
    tax_33 = dollars(0) if line_33 is None else line_33
    return value(tax_27 + tax_33, evidence=[embedded('34.'), embedded('Total Maryland and local tax (Add Lines 27 and 33.). . . . . . . . . . . . 34.'), instruction('md.source_documents.2025_resident_booklet.section_0082', 'Add your Maryland tax from Line 27 of Form 502 and your\nlocal tax from Line 33 of Form 502. Enter the result on\nLine 34 of Form 502.')])

@field_rule(target='md.source_documents.2025_form_502.page_3.field_19', type='money', mode='user_entry')
def contribution_chesapeake_bay_endangered_species_fund(context):
    ev = [embedded('35.'), embedded('Contribution to Chesapeake Bay and Endangered Species Fund. . . . . .'), instruction('md.source_documents.2025_resident_booklet.section_0083', 'You may contribute any amount you wish to this fund. The amount\ncontributed will reduce your refund or increase your balance due.')]
    contribution = fact(context, 'contribution_chesapeake_bay_endangered_species_fund', type='money', label='Contribution to Chesapeake Bay and Endangered Species Fund')
    if contribution is None:
        return no_value(evidence=[embedded('35.'), embedded('Contribution to Chesapeake Bay and Endangered Species Fund. . . . . .'), instruction('md.source_documents.2025_resident_booklet.section_0083', 'You may contribute any amount you wish to this fund. The amount\ncontributed will reduce your refund or increase your balance due.')])
    return value(contribution, evidence=[embedded('35.'), embedded('Contribution to Chesapeake Bay and Endangered Species Fund. . . . . .'), instruction('md.source_documents.2025_resident_booklet.section_0083', 'You may contribute any amount you wish to this fund. The amount\ncontributed will reduce your refund or increase your balance due.')])

@field_rule(target='md.source_documents.2025_form_502.page_3.field_20', type='money', mode='user_entry')
def contribution_developmental_disabilities_services_support_fund(context):
    ev = [embedded('36.'), embedded('Contribution to Developmental Disabilities Services and Support Fund . . .'), instruction('md.source_documents.2025_resident_booklet.section_0084', 'You may contribute any amount you wish to this\nfund. The amount contributed will reduce your refund or increase\nyour balance due.')]
    contribution = fact(context, 'contribution_developmental_disabilities_services_support_fund', type='money', label='Contribution to Developmental Disabilities Services and Support Fund')
    if contribution is None:
        return no_value(evidence=[embedded('36.'), embedded('Contribution to Developmental Disabilities Services and Support Fund . . .'), instruction('md.source_documents.2025_resident_booklet.section_0084', 'You may contribute any amount you wish to this\nfund. The amount contributed will reduce your refund or increase\nyour balance due.')])
    return value(contribution, evidence=[embedded('36.'), embedded('Contribution to Developmental Disabilities Services and Support Fund . . .'), instruction('md.source_documents.2025_resident_booklet.section_0084', 'You may contribute any amount you wish to this\nfund. The amount contributed will reduce your refund or increase\nyour balance due.')])

@field_rule(target='md.source_documents.2025_form_502.page_3.field_21', type='money', mode='user_entry')
def contribution_maryland_cancer_fund(context):
    ev = [embedded('37.'), embedded('Contribution to Maryland Cancer Fund.'), instruction('md.source_documents.2025_resident_booklet.section_0085', 'You may contribute any amount\nyou wish to this fund. The amount contributed will reduce your')]
    contribution = fact(context, 'contribution_maryland_cancer_fund', type='money', label='Contribution to Maryland Cancer Fund')
    if contribution is None:
        return no_value(evidence=[embedded('37.'), embedded('Contribution to Maryland Cancer Fund.'), instruction('md.source_documents.2025_resident_booklet.section_0085', 'You may contribute any amount\nyou wish to this fund. The amount contributed will reduce your')])
    return value(contribution, evidence=[embedded('37.'), embedded('Contribution to Maryland Cancer Fund.'), instruction('md.source_documents.2025_resident_booklet.section_0085', 'You may contribute any amount\nyou wish to this fund. The amount contributed will reduce your')])

@field_rule(target='md.source_documents.2025_form_502.page_3.field_22', type='money', mode='user_entry')
def contribution_fair_campaign_financing_fund(context):
    ev = [embedded('38.'), embedded('Contribution to Fair Campaign Financing Fund.'), instruction('md.source_documents.2025_resident_booklet.section_0086', 'You may contribute any amount you wish to this fund. The\namount contributed will reduce your refund or increase your\nbalance due.')]
    contribution = fact(context, 'contribution_fair_campaign_financing_fund', type='money', label='Contribution to Fair Campaign Financing Fund')
    if contribution is None:
        return no_value(evidence=[embedded('38.'), embedded('Contribution to Fair Campaign Financing Fund.'), instruction('md.source_documents.2025_resident_booklet.section_0086', 'You may contribute any amount you wish to this fund. The\namount contributed will reduce your refund or increase your\nbalance due.')])
    return value(contribution, evidence=[embedded('38.'), embedded('Contribution to Fair Campaign Financing Fund.'), instruction('md.source_documents.2025_resident_booklet.section_0086', 'You may contribute any amount you wish to this fund. The\namount contributed will reduce your refund or increase your\nbalance due.')])

@field_rule(target='md.source_documents.2025_form_502.page_3.field_23', type='money', mode='user_entry')
def contribution_maryland_veterans_trust_fund(context):
    ev = [embedded('39.'), embedded('Contribution to Maryland Veterans Trust Fund'), instruction('md.source_documents.2025_resident_booklet.section_0087', 'You may contribute any amount you wish to this fund.\nThe amount contributed will reduce your refund or increase your\nbalance due.')]
    contribution = fact(context, 'contribution_maryland_veterans_trust_fund', type='money', label='Contribution to Maryland Veterans Trust Fund')
    if contribution is None:
        return no_value(evidence=[embedded('39.'), embedded('Contribution to Maryland Veterans Trust Fund'), instruction('md.source_documents.2025_resident_booklet.section_0087', 'You may contribute any amount you wish to this fund.\nThe amount contributed will reduce your refund or increase your\nbalance due.')])
    return value(contribution, evidence=[embedded('39.'), embedded('Contribution to Maryland Veterans Trust Fund'), instruction('md.source_documents.2025_resident_booklet.section_0087', 'You may contribute any amount you wish to this fund.\nThe amount contributed will reduce your refund or increase your\nbalance due.')])

@field_rule(target='md.source_documents.2025_form_502.page_3.field_24', type='money', mode='calculated', provides='total_maryland_and_local_tax_and_contributions')
def total_maryland_and_local_tax_and_contributions(context):
    ev = [embedded('40.'), embedded('Total Maryland income tax, local income tax and contributions (Add Lines 34 through 39.).'), instruction('md.source_documents.2025_resident_booklet.section_0082', 'Add to your tax any contribution\namounts and enter the total on Line 40 of Form 502.')]
    line_34 = field(context, 'md.source_documents.2025_form_502.page_3.field_18', type='money')
    if line_34 is None:
        return no_value(evidence=[embedded('40.'), embedded('Total Maryland income tax, local income tax and contributions (Add Lines 34 through 39.).'), instruction('md.source_documents.2025_resident_booklet.section_0082', 'Add to your tax any contribution\namounts and enter the total on Line 40 of Form 502.')])
    line_35 = field(context, 'md.source_documents.2025_form_502.page_3.field_19', type='money', blank='zero')
    line_36 = field(context, 'md.source_documents.2025_form_502.page_3.field_20', type='money', blank='zero')
    line_37 = field(context, 'md.source_documents.2025_form_502.page_3.field_21', type='money', blank='zero')
    line_38 = field(context, 'md.source_documents.2025_form_502.page_3.field_22', type='money', blank='zero')
    line_39 = field(context, 'md.source_documents.2025_form_502.page_3.field_23', type='money', blank='zero')
    total = line_34 + line_35 + line_36 + line_37 + line_38 + line_39
    return value(total, evidence=[embedded('40.'), embedded('Total Maryland income tax, local income tax and contributions (Add Lines 34 through 39.).'), instruction('md.source_documents.2025_resident_booklet.section_0082', 'Add to your tax any contribution\namounts and enter the total on Line 40 of Form 502.')])

@field_rule(
    target="md.source_documents.2025_form_502.page_3.field_25",
    type="text",
    mode="copied",
)
def taxpayer_name_page_3(context):
    name = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name of taxpayer(s)",
    )
    ev = embedded("Name")
    if name is None:
        return no_value(evidence=[ev])
    return value(name, evidence=[ev])


@field_rule(
    target="md.source_documents.2025_form_502.page_3.field_26",
    type="text",
    mode="copied",
)
def taxpayer_ssn_page_3(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your Social Security Number",
    )
    ev = embedded("SSN")
    if ssn is None:
        return no_value(evidence=[ev])
    return value(ssn, evidence=[ev])


@field_rule(
    target="md.source_documents.2025_form_502.page_3.field_27",
    type="whole_number",
    mode="user_entry",
)
def total_maryland_and_local_tax_withheld_dollars(context):
    dollars_amount = fact(
        context,
        "total_maryland_and_local_tax_withheld.dollars",
        type="whole_number",
        label="Total Maryland and local tax withheld (dollars)",
        description="Enter the whole-dollar portion of total Maryland and local tax withheld from your Forms W-2, W-2G, and 1099.",
    )
    ev_num = embedded("41.")
    ev_label_1 = embedded(
        "Total Maryland and local tax withheld (Enter total from your W-2 and 1099 forms"
    )
    ev_label_2 = embedded("and attach if MD tax is withheld.).")
    ev_inst = instruction(
        "md.source_documents.2025_resident_booklet.section_0089",
        "Enter the total Maryland\nand local tax withheld as shown on the wage and tax statements\n(Forms W-2, W-2G or 1099(s)) you have received. Add the amounts\nidentified as Maryland and local tax withheld on each form and\nwrite the total on this line.",
    )
    if dollars_amount is None:
        return no_value(evidence=[ev_num, ev_label_1, ev_label_2, ev_inst])
    return value(dollars_amount, evidence=[ev_num, ev_label_1, ev_label_2, ev_inst])


@field_rule(
    target="md.source_documents.2025_form_502.page_3.field_28",
    type="whole_number",
    mode="user_entry",
)
def total_maryland_and_local_tax_withheld_cents(context):
    cents_amount = fact(
        context,
        "total_maryland_and_local_tax_withheld.cents",
        type="whole_number",
        label="Total Maryland and local tax withheld (cents)",
        description="Enter the cents portion of total Maryland and local tax withheld from your Forms W-2, W-2G, and 1099.",
    )
    ev_num = embedded("41.")
    ev_label_1 = embedded(
        "Total Maryland and local tax withheld (Enter total from your W-2 and 1099 forms"
    )
    ev_label_2 = embedded("and attach if MD tax is withheld.).")
    ev_inst = instruction(
        "md.source_documents.2025_resident_booklet.section_0089",
        "Enter the total Maryland\nand local tax withheld as shown on the wage and tax statements\n(Forms W-2, W-2G or 1099(s)) you have received. Add the amounts\nidentified as Maryland and local tax withheld on each form and\nwrite the total on this line.",
    )
    if cents_amount is None:
        return no_value(evidence=[ev_num, ev_label_1, ev_label_2, ev_inst])
    return value(cents_amount, evidence=[ev_num, ev_label_1, ev_label_2, ev_inst])

@field_rule(
    target="md.source_documents.2025_form_502.page_3.field_29",
    type="money",
    mode="user_entry",
)
def amount_withheld_mw506nrs_dollars(context):
    amount = fact(
        context,
        "amount_withheld_mw506nrs.dollars",
        type="money",
        label="Amount withheld on Form MW506NRS (dollars)",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("42."),
                embedded("Amount withheld on Form MW506NRS."),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("42."),
            embedded("Amount withheld on Form MW506NRS."),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502.page_3.field_30",
    type="money",
    mode="user_entry",
)
def amount_withheld_mw506nrs_cents(context):
    amount = fact(
        context,
        "amount_withheld_mw506nrs.cents",
        type="money",
        label="Amount withheld on Form MW506NRS (cents)",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("42."),
                embedded("Amount withheld on Form MW506NRS."),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("42."),
            embedded("Amount withheld on Form MW506NRS."),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502.page_3.field_31",
    type="money",
    mode="user_entry",
)
def estimated_tax_payments_and_extension_payments_dollars(context):
    amount = fact(
        context,
        "estimated_tax_payments_and_extension_payments.dollars",
        type="money",
        label="2025 estimated tax payments, amount applied from 2024 return, and payment made with an extension request (dollars)",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("43."),
                embedded(
                    "2025 estimated tax payments, amount applied from 2024 return, and payment made"
                ),
                embedded("with an extension request."),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("43."),
            embedded(
                "2025 estimated tax payments, amount applied from 2024 return, and payment made"
            ),
            embedded("with an extension request."),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502.page_3.field_32",
    type="money",
    mode="user_entry",
)
def estimated_tax_payments_and_extension_payments_cents(context):
    amount = fact(
        context,
        "estimated_tax_payments_and_extension_payments.cents",
        type="money",
        label="2025 estimated tax payments, amount applied from 2024 return, and payment made with an extension request (cents)",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("43."),
                embedded(
                    "2025 estimated tax payments, amount applied from 2024 return, and payment made"
                ),
                embedded("with an extension request."),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("43."),
            embedded(
                "2025 estimated tax payments, amount applied from 2024 return, and payment made"
            ),
            embedded("with an extension request."),
        ],
    )

@field_rule(target='md.source_documents.2025_form_502.page_3.field_33', type='money', mode='calculated', provides='refundable_earned_income_credit')
def refundable_earned_income_credit_dollars(context):
    cit_form_num = embedded('44.')
    cit_form_label = embedded('Refundable earned income credit (from worksheet in Instruction 21).')
    cit_sec89_a = instruction('md.source_documents.2025_resident_booklet.section_0089', 'Complete the REFUNDABLE EARNED INCOME CREDIT WORK-\nSHEET (21A) and enter the result on this line.')
    cit_sec89_b = instruction('md.source_documents.2025_resident_booklet.section_0089', 'Individual without a qualifying child may refer to Worksheet (18A.1)\nto see if they qualify for the refundable earned income credit.')
    cit_sec90_l1 = instruction('md.source_documents.2025_resident_booklet.section_0090', '1. ENTER your federal earned income credit\n_________ x 45% (.45) (Part- year\nresidents see Instruction 26(o)). . . . . . . . . 1.______________')
    cit_sec90_l2 = instruction('md.source_documents.2025_resident_booklet.section_0090', '2. ENTER your Maryland tax (the sum of Lines\n21 through 21b from Form 502). . . . . . . . . 2.______________')
    cit_sec90_l3 = instruction('md.source_documents.2025_resident_booklet.section_0090', '3. SUBTRACT Line 2 from Line 1. If less than\nzero (0) enter zero (0). This is your\nrefundable earned income credit. . . . . . . . 3.______________')
    cit_sec90_res = instruction('md.source_documents.2025_resident_booklet.section_0090', 'If Line 3 is greater than zero (0), enter the amount on Line 44 of Form 502.')
    cit_sec68_l1 = instruction('md.source_documents.2025_resident_booklet.section_0068', '1. Maryland tax the (sum of Lines 21 through 21b of Form\n502) . . . . . . . . . . . . . . . . . . 1.______________')
    cit_sec68_l2 = instruction('md.source_documents.2025_resident_booklet.section_0068', '2. Enter your federal earned income credit, here and\non Line 22 of Form 502. . . . . . . . . . . . 2.______________')
    cit_sec68_l4 = instruction('md.source_documents.2025_resident_booklet.section_0068', '4. If Line 2 is greater than Line 1, then subtract\nLine 1 from Line 2 and enter the amount here\nand on Line 44 of Form 502. . . . . . . . . . 4.______________')
    cit_sec124_div = instruction('md.source_documents.2025_resident_booklet.section_0124', 'Divide Line 1 above by Line 2. Carry this\namount to six decimal places.')
    cit_sec124_lim = instruction('md.source_documents.2025_resident_booklet.section_0124', 'The factor cannot exceed 1 (100%)\nand cannot be less than zero (0%).\nIf Line 1 is 0 or less, the factor is 0.')
    cit_sec124_ref = instruction('md.source_documents.2025_resident_booklet.section_0124', 'Multiply your federal earned income credit by the Maryland\nincome factor from Line 3 of the MARYLAND INCOME FACTOR\nWORKSHEET (26A). Enter the result as the federal earned\nincome credit amount on Line 1 of the REFUNDABLE EARNED\nINCOME CREDIT WORKSHEET (21A) in Instruction 21.')
    all_evidence = [cit_form_num, cit_form_label, cit_sec89_a, cit_sec89_b, cit_sec90_l1, cit_sec90_l2, cit_sec90_l3, cit_sec90_res, cit_sec68_l1, cit_sec68_l2, cit_sec68_l4, cit_sec124_div, cit_sec124_lim, cit_sec124_ref]
    fed_eic = fact(context, 'federal_earned_income_credit', type='money', label='Federal earned income credit from federal Form 1040')
    if fed_eic is None or fed_eic <= dollars(0):
        return no_value(evidence=[cit_form_num, cit_form_label, cit_sec89_a, cit_sec89_b, cit_sec90_l1, cit_sec90_l2, cit_sec90_l3, cit_sec90_res, cit_sec68_l1, cit_sec68_l2, cit_sec68_l4, cit_sec124_div, cit_sec124_lim, cit_sec124_ref])
    py_code = field(context, 'md.source_documents.2025_form_502.page_1.field_36', type='text')
    is_part_year = py_code is not None and ('P' in py_code or 'p' in py_code)
    if is_part_year:
        line_16 = field(context, 'md.source_documents.2025_form_502.page_2.field_56', type='money')
        line_1 = field(context, 'md.source_documents.2025_form_502.page_2.field_23', type='money')
        if line_16 is None or line_1 is None:
            return no_value(evidence=[cit_form_num, cit_form_label, cit_sec89_a, cit_sec89_b, cit_sec90_l1, cit_sec90_l2, cit_sec90_l3, cit_sec90_res, cit_sec68_l1, cit_sec68_l2, cit_sec68_l4, cit_sec124_div, cit_sec124_lim, cit_sec124_ref])
        if line_16 <= dollars(0):
            factor = 0.0
        elif line_1 <= dollars(0):
            factor = 1.0
        else:
            calc_factor = round_rate(line_16 / line_1, 6)
            factor = min(1.0, max(0.0, calc_factor))
        base_eic = round_cents(fed_eic * factor)
    else:
        base_eic = fed_eic
    line_21 = field(context, 'md.source_documents.2025_form_502.page_3.field_1', type='money', blank='zero')
    line_21a = field(context, 'md.source_documents.2025_form_502.page_3.field_2', type='money', blank='zero')
    line_21b = field(context, 'md.source_documents.2025_form_502.page_3.field_3', type='money', blank='zero')
    md_tax = line_21 + line_21a + line_21b
    status = choice(context, 'filing_status', label='Filing status', options={'single': 'Single', 'married_filing_jointly': 'Married filing joint return or spouse had no income', 'married_filing_separately': 'Married filing separately', 'head_of_household': 'Head of household', 'qualifying_surviving_spouse': 'Qualifying surviving spouse with dependent child', 'dependent_taxpayer': 'Dependent taxpayer'})
    with_child = field(context, 'md.source_documents.2025_form_502.page_3.field_6', type='boolean')
    if status == 'married_filing_jointly' or status == 'married_filing_separately' or with_child:
        line_1_val = round_cents(base_eic * 0.45)
        credit = line_1_val - md_tax
    elif base_eic > md_tax:
        credit = base_eic - md_tax
    else:
        credit = dollars(0)
    if credit <= dollars(0):
        return no_value(evidence=[cit_form_num, cit_form_label, cit_sec89_a, cit_sec89_b, cit_sec90_l1, cit_sec90_l2, cit_sec90_l3, cit_sec90_res, cit_sec68_l1, cit_sec68_l2, cit_sec68_l4, cit_sec124_div, cit_sec124_lim, cit_sec124_ref])
    return value(credit, evidence=[cit_form_num, cit_form_label, cit_sec89_a, cit_sec89_b, cit_sec90_l1, cit_sec90_l2, cit_sec90_l3, cit_sec90_res, cit_sec68_l1, cit_sec68_l2, cit_sec68_l4, cit_sec124_div, cit_sec124_lim, cit_sec124_ref])

@field_rule(target='md.source_documents.2025_form_502.page_3.field_34', type='money', mode='copied')
def refundable_earned_income_credit_cents(context):
    credit = field(context, 'md.source_documents.2025_form_502.page_3.field_33', type='money')
    ev = [embedded('44.'), embedded('Refundable earned income credit (from worksheet in Instruction 21).')]
    if credit is None:
        return no_value(evidence=[embedded('44.'), embedded('Refundable earned income credit (from worksheet in Instruction 21).')])
    return value(credit, evidence=[embedded('44.'), embedded('Refundable earned income credit (from worksheet in Instruction 21).')])

@field_rule(target='md.source_documents.2025_form_502.page_3.field_35', type='money', mode='copied')
def refundable_income_tax_credits_dollars(context):
    credits = semantic_value(context, 'part_cc_total_refundable_credits', type='money')
    ev = [embedded('45.'), embedded('Refundable income tax credits from Part CC, Line 10 of Form 502CR'), embedded('(Attach Form 502CR and/or Schedule K-1 (Forms 510/511), if applicable. See Instruction 21.).45.'), instruction('md.source_documents.2025_resident_booklet.section_0091', 'Line 45. REFUNDABLE INCOME TAX CREDITS. Enter the\ntotal of your income tax credits as listed below:')]
    if credits is None:
        return no_value(evidence=[embedded('45.'), embedded('Refundable income tax credits from Part CC, Line 10 of Form 502CR'), embedded('(Attach Form 502CR and/or Schedule K-1 (Forms 510/511), if applicable. See Instruction 21.).45.'), instruction('md.source_documents.2025_resident_booklet.section_0091', 'Line 45. REFUNDABLE INCOME TAX CREDITS. Enter the\ntotal of your income tax credits as listed below:')])
    return value(credits, evidence=[embedded('45.'), embedded('Refundable income tax credits from Part CC, Line 10 of Form 502CR'), embedded('(Attach Form 502CR and/or Schedule K-1 (Forms 510/511), if applicable. See Instruction 21.).45.'), instruction('md.source_documents.2025_resident_booklet.section_0091', 'Line 45. REFUNDABLE INCOME TAX CREDITS. Enter the\ntotal of your income tax credits as listed below:')])

@field_rule(target='md.source_documents.2025_form_502.page_3.field_36', type='money', mode='copied')
def refundable_income_tax_credits_cents(context):
    credits = semantic_value(context, 'part_cc_total_refundable_credits', type='money')
    ev = [embedded('45.'), embedded('Refundable income tax credits from Part CC, Line 10 of Form 502CR'), embedded('(Attach Form 502CR and/or Schedule K-1 (Forms 510/511), if applicable. See Instruction 21.).45.'), instruction('md.source_documents.2025_resident_booklet.section_0091', 'Line 45. REFUNDABLE INCOME TAX CREDITS. Enter the\ntotal of your income tax credits as listed below:')]
    if credits is None:
        return no_value(evidence=[embedded('45.'), embedded('Refundable income tax credits from Part CC, Line 10 of Form 502CR'), embedded('(Attach Form 502CR and/or Schedule K-1 (Forms 510/511), if applicable. See Instruction 21.).45.'), instruction('md.source_documents.2025_resident_booklet.section_0091', 'Line 45. REFUNDABLE INCOME TAX CREDITS. Enter the\ntotal of your income tax credits as listed below:')])
    return value(credits, evidence=[embedded('45.'), embedded('Refundable income tax credits from Part CC, Line 10 of Form 502CR'), embedded('(Attach Form 502CR and/or Schedule K-1 (Forms 510/511), if applicable. See Instruction 21.).45.'), instruction('md.source_documents.2025_resident_booklet.section_0091', 'Line 45. REFUNDABLE INCOME TAX CREDITS. Enter the\ntotal of your income tax credits as listed below:')])

@field_rule(target='md.source_documents.2025_form_502.page_3.field_37', type='money', mode='calculated', provides='total_payments_and_credits')
def total_payments_and_credits_dollars(context):
    line_41_dollars = field(context, 'md.source_documents.2025_form_502.page_3.field_27', type='whole_number', blank='zero')
    line_41_cents = field(context, 'md.source_documents.2025_form_502.page_3.field_28', type='whole_number', blank='zero')
    line_42_dollars = field(context, 'md.source_documents.2025_form_502.page_3.field_29', type='money', blank='zero')
    line_42_cents = field(context, 'md.source_documents.2025_form_502.page_3.field_30', type='money', blank='zero')
    line_43_dollars = field(context, 'md.source_documents.2025_form_502.page_3.field_31', type='money', blank='zero')
    line_43_cents = field(context, 'md.source_documents.2025_form_502.page_3.field_32', type='money', blank='zero')
    line_44 = field(context, 'md.source_documents.2025_form_502.page_3.field_33', type='money', blank='zero')
    line_45 = field(context, 'md.source_documents.2025_form_502.page_3.field_35', type='money', blank='zero')
    total = dollars(line_41_dollars) + cents(line_41_cents) + line_42_dollars + line_42_cents + line_43_dollars + line_43_cents + line_44 + line_45
    ev = [embedded('46.'), embedded('Total payments and credits (Add Lines 41 through 45.)')]
    return value(total, evidence=[embedded('46.'), embedded('Total payments and credits (Add Lines 41 through 45.)')])

@field_rule(target='md.source_documents.2025_form_502.page_3.field_38', type='money', mode='copied')
def total_payments_and_credits_cents(context):
    total = field(context, 'md.source_documents.2025_form_502.page_3.field_37', type='money')
    ev = [embedded('46.'), embedded('Total payments and credits (Add Lines 41 through 45.)')]
    if total is None:
        return no_value(evidence=[embedded('46.'), embedded('Total payments and credits (Add Lines 41 through 45.)')])
    return value(total, evidence=[embedded('46.'), embedded('Total payments and credits (Add Lines 41 through 45.)')])

@field_rule(target='md.source_documents.2025_form_502.page_3.field_39', type='money', mode='calculated', provides='balance_due')
def balance_due_dollars(context):
    ev = [embedded('47.'), embedded('Balance due (If Line 40 is more than Line 46, subtract Line 46 from Line 40.'), embedded('See Instruction 22.).')]
    line_40 = field(context, 'md.source_documents.2025_form_502.page_3.field_24', type='money')
    line_46 = field(context, 'md.source_documents.2025_form_502.page_3.field_37', type='money', blank='zero')
    if line_40 is None:
        return no_value(evidence=[embedded('47.'), embedded('Balance due (If Line 40 is more than Line 46, subtract Line 46 from Line 40.'), embedded('See Instruction 22.).')])
    if line_40 > line_46:
        return value(line_40 - line_46, evidence=[embedded('47.'), embedded('Balance due (If Line 40 is more than Line 46, subtract Line 46 from Line 40.'), embedded('See Instruction 22.).')])
    return no_value(evidence=[embedded('47.'), embedded('Balance due (If Line 40 is more than Line 46, subtract Line 46 from Line 40.'), embedded('See Instruction 22.).')])

@field_rule(target='md.source_documents.2025_form_502.page_3.field_40', type='money', mode='copied')
def balance_due_cents(context):
    val = field(context, 'md.source_documents.2025_form_502.page_3.field_39', type='money')
    ev = [embedded('47.'), embedded('Balance due (If Line 40 is more than Line 46, subtract Line 46 from Line 40.'), embedded('See Instruction 22.).')]
    if val is None:
        return no_value(evidence=[embedded('47.'), embedded('Balance due (If Line 40 is more than Line 46, subtract Line 46 from Line 40.'), embedded('See Instruction 22.).')])
    return value(val, evidence=[embedded('47.'), embedded('Balance due (If Line 40 is more than Line 46, subtract Line 46 from Line 40.'), embedded('See Instruction 22.).')])

@field_rule(target='md.source_documents.2025_form_502.page_3.field_41', type='money', mode='calculated', provides='overpayment')
def overpayment_dollars(context):
    ev = [embedded('48.'), embedded('Overpayment (If Line 40 is less than Line 46, subtract Line 40 from Line 46.)'), instruction('md.source_documents.2025_resident_booklet.section_0102', 'If you file Form 502 and have an overpayment on Line 48, the\nRevenue Administration Division will refund any amount of\n$1.00 or more.')]
    line_40 = field(context, 'md.source_documents.2025_form_502.page_3.field_24', type='money')
    line_46 = field(context, 'md.source_documents.2025_form_502.page_3.field_37', type='money', blank='zero')
    if line_40 is None:
        return no_value(evidence=[embedded('48.'), embedded('Overpayment (If Line 40 is less than Line 46, subtract Line 40 from Line 46.)'), instruction('md.source_documents.2025_resident_booklet.section_0102', 'If you file Form 502 and have an overpayment on Line 48, the\nRevenue Administration Division will refund any amount of\n$1.00 or more.')])
    if line_40 < line_46:
        return value(line_46 - line_40, evidence=[embedded('48.'), embedded('Overpayment (If Line 40 is less than Line 46, subtract Line 40 from Line 46.)'), instruction('md.source_documents.2025_resident_booklet.section_0102', 'If you file Form 502 and have an overpayment on Line 48, the\nRevenue Administration Division will refund any amount of\n$1.00 or more.')])
    return no_value(evidence=[embedded('48.'), embedded('Overpayment (If Line 40 is less than Line 46, subtract Line 40 from Line 46.)'), instruction('md.source_documents.2025_resident_booklet.section_0102', 'If you file Form 502 and have an overpayment on Line 48, the\nRevenue Administration Division will refund any amount of\n$1.00 or more.')])

@field_rule(target='md.source_documents.2025_form_502.page_3.field_42', type='money', mode='copied')
def overpayment_cents(context):
    val = field(context, 'md.source_documents.2025_form_502.page_3.field_41', type='money')
    ev = [embedded('48.'), embedded('Overpayment (If Line 40 is less than Line 46, subtract Line 40 from Line 46.)'), instruction('md.source_documents.2025_resident_booklet.section_0102', 'If you file Form 502 and have an overpayment on Line 48, the\nRevenue Administration Division will refund any amount of\n$1.00 or more.')]
    if val is None:
        return no_value(evidence=[embedded('48.'), embedded('Overpayment (If Line 40 is less than Line 46, subtract Line 40 from Line 46.)'), instruction('md.source_documents.2025_resident_booklet.section_0102', 'If you file Form 502 and have an overpayment on Line 48, the\nRevenue Administration Division will refund any amount of\n$1.00 or more.')])
    return value(val, evidence=[embedded('48.'), embedded('Overpayment (If Line 40 is less than Line 46, subtract Line 40 from Line 46.)'), instruction('md.source_documents.2025_resident_booklet.section_0102', 'If you file Form 502 and have an overpayment on Line 48, the\nRevenue Administration Division will refund any amount of\n$1.00 or more.')])

@field_rule(target='md.source_documents.2025_form_502.page_3.field_43', type='money', mode='user_entry')
def overpayment_applied_to_estimated_tax_dollars(context):
    amount = fact(context, 'overpayment_applied_to_estimated_tax.dollars', type='money', label='Amount of overpayment TO BE APPLIED TO 2026 ESTIMATED TAX.')
    ev = [embedded('49.'), embedded('Amount of overpayment TO BE APPLIED TO 2026 ESTIMATED TAX.'), instruction('md.source_documents.2025_resident_booklet.section_0102', 'If you want part or all of your overpayment ap-\nplied to your 2026 estimated tax, then write the amount you\nwant applied on Line 49.')]
    if amount is None:
        return no_value(evidence=[embedded('49.'), embedded('Amount of overpayment TO BE APPLIED TO 2026 ESTIMATED TAX.'), instruction('md.source_documents.2025_resident_booklet.section_0102', 'If you want part or all of your overpayment ap-\nplied to your 2026 estimated tax, then write the amount you\nwant applied on Line 49.')])
    return value(amount, evidence=[embedded('49.'), embedded('Amount of overpayment TO BE APPLIED TO 2026 ESTIMATED TAX.'), instruction('md.source_documents.2025_resident_booklet.section_0102', 'If you want part or all of your overpayment ap-\nplied to your 2026 estimated tax, then write the amount you\nwant applied on Line 49.')])

@field_rule(target='md.source_documents.2025_form_502.page_3.field_44', type='money', mode='user_entry')
def overpayment_applied_to_estimated_tax_cents(context):
    amount = fact(context, 'overpayment_applied_to_estimated_tax.cents', type='money', label='Amount of overpayment TO BE APPLIED TO 2026 ESTIMATED TAX.')
    ev = [embedded('49.'), embedded('Amount of overpayment TO BE APPLIED TO 2026 ESTIMATED TAX.'), instruction('md.source_documents.2025_resident_booklet.section_0102', 'If you want part or all of your overpayment ap-\nplied to your 2026 estimated tax, then write the amount you\nwant applied on Line 49.')]
    if amount is None:
        return no_value(evidence=[embedded('49.'), embedded('Amount of overpayment TO BE APPLIED TO 2026 ESTIMATED TAX.'), instruction('md.source_documents.2025_resident_booklet.section_0102', 'If you want part or all of your overpayment ap-\nplied to your 2026 estimated tax, then write the amount you\nwant applied on Line 49.')])
    return value(amount, evidence=[embedded('49.'), embedded('Amount of overpayment TO BE APPLIED TO 2026 ESTIMATED TAX.'), instruction('md.source_documents.2025_resident_booklet.section_0102', 'If you want part or all of your overpayment ap-\nplied to your 2026 estimated tax, then write the amount you\nwant applied on Line 49.')])

@field_rule(target='md.source_documents.2025_form_502.page_3.field_45', type='money', mode='calculated', provides='refund_amount')
def refund_amount_dollars(context):
    ev = [embedded('50.'), embedded('Amount of overpayment TO BE REFUNDED TO YOU'), embedded('(Subtract Line 49 from Line 48.) See Line 53.'), instruction('md.source_documents.2025_resident_booklet.section_0102', 'Subtract Lines 49, 51, and 51a from\nyour overpayment (Line 48). This is the amount of your refund.\nWrite this amount on Line 50.')]
    line_48 = field(context, 'md.source_documents.2025_form_502.page_3.field_41', type='money')
    if line_48 is None:
        return no_value(evidence=[embedded('50.'), embedded('Amount of overpayment TO BE REFUNDED TO YOU'), embedded('(Subtract Line 49 from Line 48.) See Line 53.'), instruction('md.source_documents.2025_resident_booklet.section_0102', 'Subtract Lines 49, 51, and 51a from\nyour overpayment (Line 48). This is the amount of your refund.\nWrite this amount on Line 50.')])
    line_49_dollars = field(context, 'md.source_documents.2025_form_502.page_3.field_43', type='money', blank='zero')
    line_49_cents = field(context, 'md.source_documents.2025_form_502.page_3.field_44', type='money', blank='zero')
    line_49 = line_49_dollars + line_49_cents
    line_51 = field(context, 'md.source_documents.2025_form_502.page_3.field_52', type='money', blank='zero')
    line_51a_dollars = field(context, 'md.source_documents.2025_form_502.page_3.field_54', type='money', blank='zero')
    line_51a_cents = field(context, 'md.source_documents.2025_form_502.page_3.field_55', type='money', blank='zero')
    refund = max(dollars(0), line_48 - line_49 - line_51 - line_51a_dollars - line_51a_cents)
    return value(refund, evidence=[embedded('50.'), embedded('Amount of overpayment TO BE REFUNDED TO YOU'), embedded('(Subtract Line 49 from Line 48.) See Line 53.'), instruction('md.source_documents.2025_resident_booklet.section_0102', 'Subtract Lines 49, 51, and 51a from\nyour overpayment (Line 48). This is the amount of your refund.\nWrite this amount on Line 50.')])

@field_rule(target='md.source_documents.2025_form_502.page_3.field_46', type='money', mode='copied')
def refund_amount_cents(context):
    refund = field(context, 'md.source_documents.2025_form_502.page_3.field_45', type='money')
    ev = [embedded('50.'), embedded('Amount of overpayment TO BE REFUNDED TO YOU'), embedded('(Subtract Line 49 from Line 48.) See Line 53.'), instruction('md.source_documents.2025_resident_booklet.section_0102', 'Subtract Lines 49, 51, and 51a from\nyour overpayment (Line 48). This is the amount of your refund.\nWrite this amount on Line 50.')]
    if refund is None:
        return no_value(evidence=[embedded('50.'), embedded('Amount of overpayment TO BE REFUNDED TO YOU'), embedded('(Subtract Line 49 from Line 48.) See Line 53.'), instruction('md.source_documents.2025_resident_booklet.section_0102', 'Subtract Lines 49, 51, and 51a from\nyour overpayment (Line 48). This is the amount of your refund.\nWrite this amount on Line 50.')])
    return value(refund, evidence=[embedded('50.'), embedded('Amount of overpayment TO BE REFUNDED TO YOU'), embedded('(Subtract Line 49 from Line 48.) See Line 53.'), instruction('md.source_documents.2025_resident_booklet.section_0102', 'Subtract Lines 49, 51, and 51a from\nyour overpayment (Line 48). This is the amount of your refund.\nWrite this amount on Line 50.')])

@field_rule(target='md.source_documents.2025_form_502.page_3.field_47', type='boolean', mode='user_entry')
def attaching_form_502up(context):
    attached = fact(context, 'attaching_form_502up', type='boolean', label='Check here if you are attaching Form 502UP.')
    ev = [embedded('51.'), embedded('Check here'), embedded('if you are attaching Form 502UP.'), instruction('md.source_documents.2025_resident_booklet.section_0097', 'If you owe interest, complete Form 502UP, write the amount of\ninterest (line 18 of Form 502UP) and check the box on Line 51 of\nForm 502. Attach Form 502UP.')]
    if attached is None:
        return no_value(evidence=[embedded('51.'), embedded('Check here'), embedded('if you are attaching Form 502UP.'), instruction('md.source_documents.2025_resident_booklet.section_0097', 'If you owe interest, complete Form 502UP, write the amount of\ninterest (line 18 of Form 502UP) and check the box on Line 51 of\nForm 502. Attach Form 502UP.')])
    return value(attached, evidence=[embedded('51.'), embedded('Check here'), embedded('if you are attaching Form 502UP.'), instruction('md.source_documents.2025_resident_booklet.section_0097', 'If you owe interest, complete Form 502UP, write the amount of\ninterest (line 18 of Form 502UP) and check the box on Line 51 of\nForm 502. Attach Form 502UP.')])

@field_rule(target='md.source_documents.2025_form_502.page_3.field_48', type='money', mode='copied')
def interest_charges_from_form_502up_dollars(context):
    amount = semantic_value(context, 'md.form502up.total_interest', type='money')
    ev = [embedded('Enter interest charges from Line 18'), instruction('md.source_documents.2025_resident_booklet.section_0097', 'If you owe interest, complete Form 502UP, write the amount of\ninterest (line 18 of Form 502UP) and check the box on Line 51 of\nForm 502. Attach Form 502UP.')]
    if amount is None:
        return no_value(evidence=[embedded('Enter interest charges from Line 18'), instruction('md.source_documents.2025_resident_booklet.section_0097', 'If you owe interest, complete Form 502UP, write the amount of\ninterest (line 18 of Form 502UP) and check the box on Line 51 of\nForm 502. Attach Form 502UP.')])
    return value(amount, evidence=[embedded('Enter interest charges from Line 18'), instruction('md.source_documents.2025_resident_booklet.section_0097', 'If you owe interest, complete Form 502UP, write the amount of\ninterest (line 18 of Form 502UP) and check the box on Line 51 of\nForm 502. Attach Form 502UP.')])

@field_rule(target='md.source_documents.2025_form_502.page_3.field_49', type='money', mode='copied')
def interest_charges_from_form_502up_cents(context):
    amount = semantic_value(context, 'md.form502up.total_interest', type='money')
    ev = [embedded('Enter interest charges from Line 18'), instruction('md.source_documents.2025_resident_booklet.section_0097', 'If you owe interest, complete Form 502UP, write the amount of\ninterest (line 18 of Form 502UP) and check the box on Line 51 of\nForm 502. Attach Form 502UP.')]
    if amount is None:
        return no_value(evidence=[embedded('Enter interest charges from Line 18'), instruction('md.source_documents.2025_resident_booklet.section_0097', 'If you owe interest, complete Form 502UP, write the amount of\ninterest (line 18 of Form 502UP) and check the box on Line 51 of\nForm 502. Attach Form 502UP.')])
    return value(amount, evidence=[embedded('Enter interest charges from Line 18'), instruction('md.source_documents.2025_resident_booklet.section_0097', 'If you owe interest, complete Form 502UP, write the amount of\ninterest (line 18 of Form 502UP) and check the box on Line 51 of\nForm 502. Attach Form 502UP.')])

@field_rule(target='md.source_documents.2025_form_502.page_3.field_50', type='money', mode='user_entry')
def late_filing_interest_dollars(context):
    amount = fact(context, 'late_filing_interest.dollars', type='money', label='Interest for late filing (dollars)')
    ev = [embedded('or for late filing'), instruction('md.source_documents.2025_resident_booklet.section_0098', 'Enter any\ninterest due on the appropriate line of your tax return.')]
    if amount is None:
        return no_value(evidence=[embedded('or for late filing'), instruction('md.source_documents.2025_resident_booklet.section_0098', 'Enter any\ninterest due on the appropriate line of your tax return.')])
    return value(amount, evidence=[embedded('or for late filing'), instruction('md.source_documents.2025_resident_booklet.section_0098', 'Enter any\ninterest due on the appropriate line of your tax return.')])

@field_rule(target='md.source_documents.2025_form_502.page_3.field_51', type='money', mode='user_entry')
def late_filing_interest_cents(context):
    amount = fact(context, 'late_filing_interest.cents', type='money', label='Interest for late filing (cents)')
    ev = [embedded('or for late filing'), instruction('md.source_documents.2025_resident_booklet.section_0098', 'Enter any\ninterest due on the appropriate line of your tax return.')]
    if amount is None:
        return no_value(evidence=[embedded('or for late filing'), instruction('md.source_documents.2025_resident_booklet.section_0098', 'Enter any\ninterest due on the appropriate line of your tax return.')])
    return value(amount, evidence=[embedded('or for late filing'), instruction('md.source_documents.2025_resident_booklet.section_0098', 'Enter any\ninterest due on the appropriate line of your tax return.')])

@field_rule(target='md.source_documents.2025_form_502.page_3.field_52', type='money', mode='calculated', provides='total_interest_charges')
def total_interest_charges_dollars(context):
    up_interest = field(context, 'md.source_documents.2025_form_502.page_3.field_48', type='money')
    late_dollars = field(context, 'md.source_documents.2025_form_502.page_3.field_50', type='money')
    late_cents = field(context, 'md.source_documents.2025_form_502.page_3.field_51', type='money')
    ev = [embedded('51.'), embedded('Enter interest charges from Line 18'), embedded('or for late filing'), instruction('md.source_documents.2025_resident_booklet.section_0099', 'Enter the total of interest for underpayment of estimated tax,\nand interest for late filing, on Line 51 of Form 502.')]
    if up_interest is None and late_dollars is None and (late_cents is None):
        return no_value(evidence=[embedded('51.'), embedded('Enter interest charges from Line 18'), embedded('or for late filing'), instruction('md.source_documents.2025_resident_booklet.section_0099', 'Enter the total of interest for underpayment of estimated tax,\nand interest for late filing, on Line 51 of Form 502.')])
    total = dollars(0)
    if up_interest is not None:
        total = total + up_interest
    if late_dollars is not None:
        total = total + late_dollars
    if late_cents is not None:
        total = total + late_cents
    return value(total, evidence=[embedded('51.'), embedded('Enter interest charges from Line 18'), embedded('or for late filing'), instruction('md.source_documents.2025_resident_booklet.section_0099', 'Enter the total of interest for underpayment of estimated tax,\nand interest for late filing, on Line 51 of Form 502.')])

@field_rule(target='md.source_documents.2025_form_502.page_3.field_53', type='money', mode='copied')
def total_interest_charges_cents(context):
    total = field(context, 'md.source_documents.2025_form_502.page_3.field_52', type='money')
    ev = [embedded('51.'), embedded('Enter interest charges from Line 18'), embedded('or for late filing')]
    if total is None:
        return no_value(evidence=[embedded('51.'), embedded('Enter interest charges from Line 18'), embedded('or for late filing')])
    return value(total, evidence=[embedded('51.'), embedded('Enter interest charges from Line 18'), embedded('or for late filing')])

@field_rule(target='md.source_documents.2025_form_502.page_3.field_54', type='money', mode='user_entry')
def homebuyer_withdrawal_penalty_dollars(context):
    amount = fact(context, 'homebuyer_withdrawal_penalty.dollars', type='money', label='Homebuyer withdrawal penalty (dollars)')
    ev = [embedded('51a.'), embedded('51a. Homebuyer withdrawal penalty.'), instruction('md.source_documents.2025_resident_booklet.section_0100', 'Enter 10% of the amount of any addition modification attributed\nto code letter “s”, First Time Homebuyer Savings Account addi-\ntion, for funds withdrawn for an ineligible purpose on Line 51a.')]
    if amount is None:
        return no_value(evidence=[embedded('51a.'), embedded('51a. Homebuyer withdrawal penalty.'), instruction('md.source_documents.2025_resident_booklet.section_0100', 'Enter 10% of the amount of any addition modification attributed\nto code letter “s”, First Time Homebuyer Savings Account addi-\ntion, for funds withdrawn for an ineligible purpose on Line 51a.')])
    return value(amount, evidence=[embedded('51a.'), embedded('51a. Homebuyer withdrawal penalty.'), instruction('md.source_documents.2025_resident_booklet.section_0100', 'Enter 10% of the amount of any addition modification attributed\nto code letter “s”, First Time Homebuyer Savings Account addi-\ntion, for funds withdrawn for an ineligible purpose on Line 51a.')])

@field_rule(target='md.source_documents.2025_form_502.page_3.field_55', type='money', mode='user_entry')
def homebuyer_withdrawal_penalty_cents(context):
    amount = fact(context, 'homebuyer_withdrawal_penalty.cents', type='money', label='Homebuyer withdrawal penalty (cents)')
    ev = [embedded('51a.'), embedded('51a. Homebuyer withdrawal penalty.'), instruction('md.source_documents.2025_resident_booklet.section_0100', 'Enter 10% of the amount of any addition modification attributed\nto code letter “s”, First Time Homebuyer Savings Account addi-\ntion, for funds withdrawn for an ineligible purpose on Line 51a.')]
    if amount is None:
        return no_value(evidence=[embedded('51a.'), embedded('51a. Homebuyer withdrawal penalty.'), instruction('md.source_documents.2025_resident_booklet.section_0100', 'Enter 10% of the amount of any addition modification attributed\nto code letter “s”, First Time Homebuyer Savings Account addi-\ntion, for funds withdrawn for an ineligible purpose on Line 51a.')])
    return value(amount, evidence=[embedded('51a.'), embedded('51a. Homebuyer withdrawal penalty.'), instruction('md.source_documents.2025_resident_booklet.section_0100', 'Enter 10% of the amount of any addition modification attributed\nto code letter “s”, First Time Homebuyer Savings Account addi-\ntion, for funds withdrawn for an ineligible purpose on Line 51a.')])

@field_rule(target='md.source_documents.2025_form_502.page_3.field_56', type='money', mode='calculated', provides='total_amount_due')
def total_amount_due_dollars(context):
    ev = [embedded('52.'), embedded('TOTAL AMOUNT DUE (Add Lines 47, 51, and 51a.)'), embedded('AMOUNT DUE'), embedded('IF $1 OR MORE, PAY IN FULL WITH THIS RETURN. INCLUDE FORM PV.'), instruction('md.source_documents.2025_resident_booklet.section_0101', 'Pay your balance due (unless it is less than $1.00).'), instruction('md.source_documents.2025_resident_booklet.section_0102', 'Then subtract Line 48 from the sum of Lines 51 and 51a and\nenter the result on Line 52.'), instruction('md.source_documents.2025_resident_booklet.section_0103', 'If you have a balance due, add this amount to any amount on\nLine 51 and Line 51a. Enter the total on Line 52.')]
    line_40 = field(context, 'md.source_documents.2025_form_502.page_3.field_24', type='money')
    if line_40 is None:
        return no_value(evidence=[embedded('52.'), embedded('TOTAL AMOUNT DUE (Add Lines 47, 51, and 51a.)'), embedded('AMOUNT DUE'), embedded('IF $1 OR MORE, PAY IN FULL WITH THIS RETURN. INCLUDE FORM PV.'), instruction('md.source_documents.2025_resident_booklet.section_0101', 'Pay your balance due (unless it is less than $1.00).'), instruction('md.source_documents.2025_resident_booklet.section_0102', 'Then subtract Line 48 from the sum of Lines 51 and 51a and\nenter the result on Line 52.'), instruction('md.source_documents.2025_resident_booklet.section_0103', 'If you have a balance due, add this amount to any amount on\nLine 51 and Line 51a. Enter the total on Line 52.')])
    line_47 = field(context, 'md.source_documents.2025_form_502.page_3.field_39', type='money')
    line_48 = field(context, 'md.source_documents.2025_form_502.page_3.field_41', type='money')
    line_51 = field(context, 'md.source_documents.2025_form_502.page_3.field_52', type='money', blank='zero')
    penalty_dollars = field(context, 'md.source_documents.2025_form_502.page_3.field_54', type='money', blank='zero')
    penalty_cents = field(context, 'md.source_documents.2025_form_502.page_3.field_55', type='money', blank='zero')
    line_51a = penalty_dollars + penalty_cents
    if line_47 is not None:
        total_due = line_47 + line_51 + line_51a
    elif line_48 is not None:
        penalties = line_51 + line_51a
        if penalties > line_48:
            total_due = penalties - line_48
        else:
            total_due = dollars(0)
    else:
        total_due = line_51 + line_51a
    if total_due > dollars(0):
        return value(total_due, evidence=[embedded('52.'), embedded('TOTAL AMOUNT DUE (Add Lines 47, 51, and 51a.)'), embedded('AMOUNT DUE'), embedded('IF $1 OR MORE, PAY IN FULL WITH THIS RETURN. INCLUDE FORM PV.'), instruction('md.source_documents.2025_resident_booklet.section_0101', 'Pay your balance due (unless it is less than $1.00).'), instruction('md.source_documents.2025_resident_booklet.section_0102', 'Then subtract Line 48 from the sum of Lines 51 and 51a and\nenter the result on Line 52.'), instruction('md.source_documents.2025_resident_booklet.section_0103', 'If you have a balance due, add this amount to any amount on\nLine 51 and Line 51a. Enter the total on Line 52.')])
    return no_value(evidence=[embedded('52.'), embedded('TOTAL AMOUNT DUE (Add Lines 47, 51, and 51a.)'), embedded('AMOUNT DUE'), embedded('IF $1 OR MORE, PAY IN FULL WITH THIS RETURN. INCLUDE FORM PV.'), instruction('md.source_documents.2025_resident_booklet.section_0101', 'Pay your balance due (unless it is less than $1.00).'), instruction('md.source_documents.2025_resident_booklet.section_0102', 'Then subtract Line 48 from the sum of Lines 51 and 51a and\nenter the result on Line 52.'), instruction('md.source_documents.2025_resident_booklet.section_0103', 'If you have a balance due, add this amount to any amount on\nLine 51 and Line 51a. Enter the total on Line 52.')])

@field_rule(target='md.source_documents.2025_form_502.page_3.field_57', type='money', mode='copied')
def total_amount_due_cents(context):
    total = field(context, 'md.source_documents.2025_form_502.page_3.field_56', type='money')
    ev = [embedded('52.'), embedded('TOTAL AMOUNT DUE (Add Lines 47, 51, and 51a.)'), embedded('AMOUNT DUE'), embedded('IF $1 OR MORE, PAY IN FULL WITH THIS RETURN. INCLUDE FORM PV.')]
    if total is None:
        return no_value(evidence=[embedded('52.'), embedded('TOTAL AMOUNT DUE (Add Lines 47, 51, and 51a.)'), embedded('AMOUNT DUE'), embedded('IF $1 OR MORE, PAY IN FULL WITH THIS RETURN. INCLUDE FORM PV.')])
    return value(total, evidence=[embedded('52.'), embedded('TOTAL AMOUNT DUE (Add Lines 47, 51, and 51a.)'), embedded('AMOUNT DUE'), embedded('IF $1 OR MORE, PAY IN FULL WITH THIS RETURN. INCLUDE FORM PV.')])

@field_rule(target='md.source_documents.2025_form_502.page_4.field_1', type='text', mode='copied')
def taxpayer_name_page_4(context):
    name = fact(context, 'taxpayer_name', type='text', label='Name of taxpayer(s)')
    if name is None:
        return no_value(evidence=[embedded('Name')])
    return value(name, evidence=[embedded('Name')])

@field_rule(target='md.source_documents.2025_form_502.page_4.field_2', type='text', mode='copied')
def taxpayer_ssn_page_4(context):
    ssn = fact(context, 'taxpayer_ssn', type='text', label='Your Social Security Number')
    if ssn is None:
        return no_value(evidence=[embedded('SSN')])
    return value(ssn, evidence=[embedded('SSN')])

@field_rule(target='md.source_documents.2025_form_502.page_4.field_3', type='boolean', mode='user_entry')
def direct_deposit_authorize(context):
    ev = [embedded('Check here if you authorize the State of Maryland to issue your refund by direct deposit.'), instruction('md.source_documents.2025_resident_booklet.section_0103', 'By choosing direct deposit of your refund and checking the ap-\npropriate box, you authorize the State of Maryland to disclose\nto your bank, to the State’s depository bank and their financial\npartners, and NACHA any tax return information necessary to\nmake the deposit, such as your refund amount, your name, and\nthe name(s) as it appears on the bank account.')]
    authorize = fact(context, 'direct_deposit_authorize', type='boolean', label='Check here if you authorize the State of Maryland to issue your refund by direct deposit.')
    if authorize is None:
        return no_value(evidence=[embedded('Check here if you authorize the State of Maryland to issue your refund by direct deposit.'), instruction('md.source_documents.2025_resident_booklet.section_0103', 'By choosing direct deposit of your refund and checking the ap-\npropriate box, you authorize the State of Maryland to disclose\nto your bank, to the State’s depository bank and their financial\npartners, and NACHA any tax return information necessary to\nmake the deposit, such as your refund amount, your name, and\nthe name(s) as it appears on the bank account.')])
    return value(authorize, evidence=[embedded('Check here if you authorize the State of Maryland to issue your refund by direct deposit.'), instruction('md.source_documents.2025_resident_booklet.section_0103', 'By choosing direct deposit of your refund and checking the ap-\npropriate box, you authorize the State of Maryland to disclose\nto your bank, to the State’s depository bank and their financial\npartners, and NACHA any tax return information necessary to\nmake the deposit, such as your refund amount, your name, and\nthe name(s) as it appears on the bank account.')])

@field_rule(target='md.source_documents.2025_form_502.page_4.field_4', type='boolean', mode='user_entry')
def direct_deposit_foreign_account(context):
    ev = [embedded('Check here if this refund will go to an account outside of the United States.'), instruction('md.source_documents.2025_resident_booklet.section_0103', 'we ask you to indicate by\nchecking the appropriate box on your return if the state refund\nis going to an account outside the United States.')]
    foreign = fact(context, 'direct_deposit_foreign_account', type='boolean', label='Check here if this refund will go to an account outside of the United States.')
    if foreign is None:
        return no_value(evidence=[embedded('Check here if this refund will go to an account outside of the United States.'), instruction('md.source_documents.2025_resident_booklet.section_0103', 'we ask you to indicate by\nchecking the appropriate box on your return if the state refund\nis going to an account outside the United States.')])
    return value(foreign, evidence=[embedded('Check here if this refund will go to an account outside of the United States.'), instruction('md.source_documents.2025_resident_booklet.section_0103', 'we ask you to indicate by\nchecking the appropriate box on your return if the state refund\nis going to an account outside the United States.')])

@field_rule(
    target="md.source_documents.2025_form_502.page_4.field_5",
    type="choice",
    mode="choice",
)
def direct_deposit_account_type_checking(context):
    refund = field(context, "md.source_documents.2025_form_502.page_3.field_45", type="money")
    if refund is None or refund <= dollars(0):
        return no_value(evidence=[embedded("53a. Type of account:"), embedded("Checking")])
    account_type = choice(
        context,
        "direct_deposit_account_type",
        label="Type of account",
        options={
            "checking": "Checking",
            "savings": "Savings",
        },
    )
    if account_type == "checking":
        return value(
            "checking",
            evidence=[
                embedded("53a. Type of account:"),
                embedded("Checking"),
            ],
        )
    return no_value(
        evidence=[
            embedded("53a. Type of account:"),
            embedded("Checking"),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_502.page_4.field_6",
    type="choice",
    mode="choice",
)
def direct_deposit_account_type_savings(context):
    refund = field(context, "md.source_documents.2025_form_502.page_3.field_45", type="money")
    if refund is None or refund <= dollars(0):
        return no_value(evidence=[embedded("53a. Type of account:"), embedded("Savings")])
    account_type = choice(
        context,
        "direct_deposit_account_type",
        label="Type of account",
        options={
            "checking": "Checking",
            "savings": "Savings",
        },
    )
    if account_type == "savings":
        return value(
            "savings",
            evidence=[
                embedded("53a. Type of account:"),
                embedded("Savings"),
            ],
        )
    return no_value(
        evidence=[
            embedded("53a. Type of account:"),
            embedded("Savings"),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_502.page_4.field_7",
    type="text",
    mode="user_entry",
)
def direct_deposit_routing_number(context):
    routing_number = fact(
        context,
        "direct_deposit_routing_number",
        type="text",
        label="53b. Routing Number (9-digits)",
    )
    if routing_number is None:
        return no_value(evidence=[embedded("53b. Routing Number (9-digits)")])
    return value(
        routing_number,
        evidence=[embedded("53b. Routing Number (9-digits)")],
    )


@field_rule(
    target="md.source_documents.2025_form_502.page_4.field_8",
    type="text",
    mode="user_entry",
)
def direct_deposit_account_number(context):
    account_number = fact(
        context,
        "direct_deposit_account_number",
        type="text",
        label="53c. Account Number",
    )
    if account_number is None:
        return no_value(evidence=[embedded("53c. Account Number")])
    return value(
        account_number,
        evidence=[embedded("53c. Account Number")],
    )


@field_rule(
    target="md.source_documents.2025_form_502.page_4.field_9",
    type="text",
    mode="user_entry",
)
def direct_deposit_account_holder_name(context):
    name = fact(
        context,
        "direct_deposit_account_holder_name",
        type="text",
        label="53d. Name(s) as it appears on the bank account",
    )
    if name is None:
        return no_value(
            evidence=[embedded("53d. Name(s) as it appears on the bank account")]
        )
    return value(
        name,
        evidence=[embedded("53d. Name(s) as it appears on the bank account")],
    )

@field_rule(
    target="md.source_documents.2025_form_502.page_4.field_10",
    type="text",
    mode="user_entry",
)
def taxpayer_daytime_telephone(context):
    phone = fact(
        context,
        "taxpayer_daytime_phone",
        type="text",
        label="Daytime telephone no.",
    )
    if phone is None:
        return no_value(evidence=[embedded("Daytime telephone no.")])
    return value(phone, evidence=[embedded("Daytime telephone no.")])


@field_rule(
    target="md.source_documents.2025_form_502.page_4.field_11",
    type="text",
    mode="user_entry",
)
def taxpayer_home_telephone(context):
    phone = fact(
        context,
        "taxpayer_home_phone",
        type="text",
        label="Home telephone no.",
    )
    if phone is None:
        return no_value(evidence=[embedded("Home telephone no.")])
    return value(phone, evidence=[embedded("Home telephone no.")])


@field_rule(
    target="md.source_documents.2025_form_502.page_4.field_12",
    type="text",
    mode="calculated",
    provides="code_number_1",
)
def code_number_1(context):
    ev_embedded = embedded("CODE NUMBERS (3 digits per line)")
    ev_300 = instruction(
        "md.source_documents.2025_resident_booklet.section_0108",
        "Enter code 300 if you are a farmer or fish-\nerman",
    )
    ev_301 = instruction(
        "md.source_documents.2025_resident_booklet.section_0108",
        "301 if your income was received unevenly throughout the\nyear",
    )
    ev_302 = instruction(
        "md.source_documents.2025_resident_booklet.section_0108",
        "302 if 90% of your taxable income is taxable by another\nstate and the underpayment is not greater than the local tax.",
    )
    ev_321 = instruction(
        "md.source_documents.2025_resident_booklet.section_0126",
        "Enter code 321 on one of the code number lines located to\nthe right of the telephone number area on page 4 of Form\n502.",
    )
    ev_322 = instruction(
        "md.source_documents.2025_resident_booklet.section_0034",
        "enter code 322 on one of the\ncode number lines located to the right of the telephone number\narea on page 4 of the form",
    )
    ev_506 = instruction(
        "md.source_documents.2025_resident_booklet.section_0089",
        "enter code 506\non the code number line at the bottom of page 4 on Form 502.",
    )
    ev_588 = instruction(
        "md.source_documents.2025_resident_booklet.section_0105",
        "Instead, you must enter code\nnumber 588 on one of the code number lines located to the right\nof the telephone number area on your return; complete, and attach\nForm 588.",
    )
    ev_912 = instruction(
        "md.source_documents.2025_resident_booklet.section_0121",
        "If you are affected by the\nextension enter 912 on one of the code number lines to the right\nof the telephone number area.",
    )
    ev_915 = instruction(
        "md.source_documents.2025_resident_booklet.section_0130",
        "Place code number 915 on one of the lines marked “code\nnumbers” to the right of the telephone number area, if you are\nfiling a return for a taxpayer who was killed in action meeting the\nabove criteria.",
    )

    c_300 = fact(
        context,
        "taxpayer_is_farmer_or_fisherman",
        type="boolean",
        label="Is the taxpayer a farmer or fisherman?",
    )
    c_301 = fact(
        context,
        "income_received_unevenly",
        type="boolean",
        label="Was income received unevenly throughout the year?",
    )
    c_302 = fact(
        context,
        "income_taxable_by_other_state_90_percent",
        type="boolean",
        label="Is 90% of your taxable income taxable by another state?",
    )
    c_321 = fact(
        context,
        "taxpayer_is_deceased",
        type="boolean",
        label="Is this return being filed for a deceased taxpayer?",
    )
    c_322 = fact(
        context,
        "child_born_and_died_in_tax_year",
        type="boolean",
        label="Did a child born and die in this tax year without an SSN or ITIN?",
    )

    mw_dollars = field(
        context,
        "md.source_documents.2025_form_502.page_3.field_29",
        type="money",
    )
    mw_cents = field(
        context,
        "md.source_documents.2025_form_502.page_3.field_30",
        type="money",
    )
    c_506 = False
    if mw_dollars is not None and mw_dollars > dollars(0):
        c_506 = True
    if mw_cents is not None and mw_cents > dollars(0):
        c_506 = True

    f588_split = fact(
        context,
        "split_direct_deposit_multiple_accounts",
        type="boolean",
        label="Are you splitting direct deposit into multiple accounts using Form 588?",
    )
    f588_amt = semantic_value(
        context,
        "total_direct_deposit_amount",
        type="money",
    )
    c_588 = False
    if f588_split:
        c_588 = True
    if f588_amt is not None and f588_amt > dollars(0):
        c_588 = True

    c_912 = fact(
        context,
        "combat_zone_extension_applies",
        type="boolean",
        label="Are you affected by the combat zone extension?",
    )
    c_915 = fact(
        context,
        "taxpayer_killed_in_action",
        type="boolean",
        label="Are you filing for a taxpayer who was killed in action?",
    )

    if c_300:
        return value("300", evidence=[ev_embedded, ev_300])
    if c_301:
        return value("301", evidence=[ev_embedded, ev_301])
    if c_302:
        return value("302", evidence=[ev_embedded, ev_302])
    if c_321:
        return value("321", evidence=[ev_embedded, ev_321])
    if c_322:
        return value("322", evidence=[ev_embedded, ev_322])
    if c_506:
        return value("506", evidence=[ev_embedded, ev_506])
    if c_588:
        return value("588", evidence=[ev_embedded, ev_588])
    if c_912:
        return value("912", evidence=[ev_embedded, ev_912])
    if c_915:
        return value("915", evidence=[ev_embedded, ev_915])
    return no_value(evidence=[ev_embedded])


@field_rule(
    target="md.source_documents.2025_form_502.page_4.field_13",
    type="text",
    mode="calculated",
    provides="code_number_2",
)
def code_number_2(context):
    ev_embedded = embedded("CODE NUMBERS (3 digits per line)")
    ev_301 = instruction(
        "md.source_documents.2025_resident_booklet.section_0108",
        "301 if your income was received unevenly throughout the\nyear",
    )
    ev_302 = instruction(
        "md.source_documents.2025_resident_booklet.section_0108",
        "302 if 90% of your taxable income is taxable by another\nstate and the underpayment is not greater than the local tax.",
    )
    ev_321 = instruction(
        "md.source_documents.2025_resident_booklet.section_0126",
        "Enter code 321 on one of the code number lines located to\nthe right of the telephone number area on page 4 of Form\n502.",
    )
    ev_322 = instruction(
        "md.source_documents.2025_resident_booklet.section_0034",
        "enter code 322 on one of the\ncode number lines located to the right of the telephone number\narea on page 4 of the form",
    )
    ev_506 = instruction(
        "md.source_documents.2025_resident_booklet.section_0089",
        "enter code 506\non the code number line at the bottom of page 4 on Form 502.",
    )
    ev_588 = instruction(
        "md.source_documents.2025_resident_booklet.section_0105",
        "Instead, you must enter code\nnumber 588 on one of the code number lines located to the right\nof the telephone number area on your return; complete, and attach\nForm 588.",
    )
    ev_912 = instruction(
        "md.source_documents.2025_resident_booklet.section_0121",
        "If you are affected by the\nextension enter 912 on one of the code number lines to the right\nof the telephone number area.",
    )
    ev_915 = instruction(
        "md.source_documents.2025_resident_booklet.section_0130",
        "Place code number 915 on one of the lines marked “code\nnumbers” to the right of the telephone number area, if you are\nfiling a return for a taxpayer who was killed in action meeting the\nabove criteria.",
    )

    c_300 = fact(
        context,
        "taxpayer_is_farmer_or_fisherman",
        type="boolean",
        label="Is the taxpayer a farmer or fisherman?",
    )
    c_301 = fact(
        context,
        "income_received_unevenly",
        type="boolean",
        label="Was income received unevenly throughout the year?",
    )
    c_302 = fact(
        context,
        "income_taxable_by_other_state_90_percent",
        type="boolean",
        label="Is 90% of your taxable income taxable by another state?",
    )
    c_321 = fact(
        context,
        "taxpayer_is_deceased",
        type="boolean",
        label="Is this return being filed for a deceased taxpayer?",
    )
    c_322 = fact(
        context,
        "child_born_and_died_in_tax_year",
        type="boolean",
        label="Did a child born and die in this tax year without an SSN or ITIN?",
    )

    mw_dollars = field(
        context,
        "md.source_documents.2025_form_502.page_3.field_29",
        type="money",
    )
    mw_cents = field(
        context,
        "md.source_documents.2025_form_502.page_3.field_30",
        type="money",
    )
    c_506 = False
    if mw_dollars is not None and mw_dollars > dollars(0):
        c_506 = True
    if mw_cents is not None and mw_cents > dollars(0):
        c_506 = True

    f588_split = fact(
        context,
        "split_direct_deposit_multiple_accounts",
        type="boolean",
        label="Are you splitting direct deposit into multiple accounts using Form 588?",
    )
    f588_amt = semantic_value(
        context,
        "total_direct_deposit_amount",
        type="money",
    )
    c_588 = False
    if f588_split:
        c_588 = True
    if f588_amt is not None and f588_amt > dollars(0):
        c_588 = True

    c_912 = fact(
        context,
        "combat_zone_extension_applies",
        type="boolean",
        label="Are you affected by the combat zone extension?",
    )
    c_915 = fact(
        context,
        "taxpayer_killed_in_action",
        type="boolean",
        label="Are you filing for a taxpayer who was killed in action?",
    )

    first_found = False
    if c_300:
        first_found = True
    if c_301:
        if first_found:
            return value("301", evidence=[ev_embedded, ev_301])
        first_found = True
    if c_302:
        if first_found:
            return value("302", evidence=[ev_embedded, ev_302])
        first_found = True
    if c_321:
        if first_found:
            return value("321", evidence=[ev_embedded, ev_321])
        first_found = True
    if c_322:
        if first_found:
            return value("322", evidence=[ev_embedded, ev_322])
        first_found = True
    if c_506:
        if first_found:
            return value("506", evidence=[ev_embedded, ev_506])
        first_found = True
    if c_588:
        if first_found:
            return value("588", evidence=[ev_embedded, ev_588])
        first_found = True
    if c_912:
        if first_found:
            return value("912", evidence=[ev_embedded, ev_912])
        first_found = True
    if c_915:
        if first_found:
            return value("915", evidence=[ev_embedded, ev_915])
        first_found = True
    return no_value(evidence=[ev_embedded])


@field_rule(
    target="md.source_documents.2025_form_502.page_4.field_14",
    type="text",
    mode="calculated",
    provides="code_number_3",
)
def code_number_3(context):
    ev_embedded = embedded("CODE NUMBERS (3 digits per line)")
    ev_302 = instruction(
        "md.source_documents.2025_resident_booklet.section_0108",
        "302 if 90% of your taxable income is taxable by another\nstate and the underpayment is not greater than the local tax.",
    )
    ev_321 = instruction(
        "md.source_documents.2025_resident_booklet.section_0126",
        "Enter code 321 on one of the code number lines located to\nthe right of the telephone number area on page 4 of Form\n502.",
    )
    ev_322 = instruction(
        "md.source_documents.2025_resident_booklet.section_0034",
        "enter code 322 on one of the\ncode number lines located to the right of the telephone number\narea on page 4 of the form",
    )
    ev_506 = instruction(
        "md.source_documents.2025_resident_booklet.section_0089",
        "enter code 506\non the code number line at the bottom of page 4 on Form 502.",
    )
    ev_588 = instruction(
        "md.source_documents.2025_resident_booklet.section_0105",
        "Instead, you must enter code\nnumber 588 on one of the code number lines located to the right\nof the telephone number area on your return; complete, and attach\nForm 588.",
    )
    ev_912 = instruction(
        "md.source_documents.2025_resident_booklet.section_0121",
        "If you are affected by the\nextension enter 912 on one of the code number lines to the right\nof the telephone number area.",
    )
    ev_915 = instruction(
        "md.source_documents.2025_resident_booklet.section_0130",
        "Place code number 915 on one of the lines marked “code\nnumbers” to the right of the telephone number area, if you are\nfiling a return for a taxpayer who was killed in action meeting the\nabove criteria.",
    )

    c_300 = fact(
        context,
        "taxpayer_is_farmer_or_fisherman",
        type="boolean",
        label="Is the taxpayer a farmer or fisherman?",
    )
    c_301 = fact(
        context,
        "income_received_unevenly",
        type="boolean",
        label="Was income received unevenly throughout the year?",
    )
    c_302 = fact(
        context,
        "income_taxable_by_other_state_90_percent",
        type="boolean",
        label="Is 90% of your taxable income taxable by another state?",
    )
    c_321 = fact(
        context,
        "taxpayer_is_deceased",
        type="boolean",
        label="Is this return being filed for a deceased taxpayer?",
    )
    c_322 = fact(
        context,
        "child_born_and_died_in_tax_year",
        type="boolean",
        label="Did a child born and die in this tax year without an SSN or ITIN?",
    )

    mw_dollars = field(
        context,
        "md.source_documents.2025_form_502.page_3.field_29",
        type="money",
    )
    mw_cents = field(
        context,
        "md.source_documents.2025_form_502.page_3.field_30",
        type="money",
    )
    c_506 = False
    if mw_dollars is not None and mw_dollars > dollars(0):
        c_506 = True
    if mw_cents is not None and mw_cents > dollars(0):
        c_506 = True

    f588_split = fact(
        context,
        "split_direct_deposit_multiple_accounts",
        type="boolean",
        label="Are you splitting direct deposit into multiple accounts using Form 588?",
    )
    f588_amt = semantic_value(
        context,
        "total_direct_deposit_amount",
        type="money",
    )
    c_588 = False
    if f588_split:
        c_588 = True
    if f588_amt is not None and f588_amt > dollars(0):
        c_588 = True

    c_912 = fact(
        context,
        "combat_zone_extension_applies",
        type="boolean",
        label="Are you affected by the combat zone extension?",
    )
    c_915 = fact(
        context,
        "taxpayer_killed_in_action",
        type="boolean",
        label="Are you filing for a taxpayer who was killed in action?",
    )

    first_found = False
    second_found = False
    if c_300:
        first_found = True
    if c_301:
        if first_found:
            second_found = True
        else:
            first_found = True
    if c_302:
        if second_found:
            return value("302", evidence=[ev_embedded, ev_302])
        elif first_found:
            second_found = True
        else:
            first_found = True
    if c_321:
        if second_found:
            return value("321", evidence=[ev_embedded, ev_321])
        elif first_found:
            second_found = True
        else:
            first_found = True
    if c_322:
        if second_found:
            return value("322", evidence=[ev_embedded, ev_322])
        elif first_found:
            second_found = True
        else:
            first_found = True
    if c_506:
        if second_found:
            return value("506", evidence=[ev_embedded, ev_506])
        elif first_found:
            second_found = True
        else:
            first_found = True
    if c_588:
        if second_found:
            return value("588", evidence=[ev_embedded, ev_588])
        elif first_found:
            second_found = True
        else:
            first_found = True
    if c_912:
        if second_found:
            return value("912", evidence=[ev_embedded, ev_912])
        elif first_found:
            second_found = True
        else:
            first_found = True
    if c_915:
        if second_found:
            return value("915", evidence=[ev_embedded, ev_915])
        elif first_found:
            second_found = True
        else:
            first_found = True
    return no_value(evidence=[ev_embedded])

@field_rule(
    target="md.source_documents.2025_form_502.page_4.field_15",
    type="boolean",
    mode="user_entry",
)
def authorize_preparer_to_discuss_return(context):
    authorized = fact(
        context,
        "authorize_preparer_to_discuss",
        type="boolean",
        label="Check here if you authorize your preparer to discuss this return with us.",
    )
    if authorized is None:
        return no_value(
            evidence=[
                embedded("Check here"),
                embedded(
                    "if you authorize your preparer to discuss this return with us."
                ),
            ]
        )
    return value(
        authorized,
        evidence=[
            embedded("Check here"),
            embedded(
                "if you authorize your preparer to discuss this return with us."
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502.page_4.field_16",
    type="boolean",
    mode="user_entry",
)
def authorize_paid_preparer_not_to_file_electronically(context):
    authorized = fact(
        context,
        "authorize_paid_preparer_not_to_file_electronically",
        type="boolean",
        label="Check here if you authorize your paid preparer not to file electronically.",
    )
    if authorized is None:
        return no_value(
            evidence=[
                embedded("Check here"),
                embedded("if you authorize your paid"),
                embedded("preparer not to file electronically."),
            ]
        )
    return value(
        authorized,
        evidence=[
            embedded("Check here"),
            embedded("if you authorize your paid"),
            embedded("preparer not to file electronically."),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502.page_4.field_17",
    type="boolean",
    mode="user_entry",
)
def consent_receive_1099g_electronically(context):
    consent = fact(
        context,
        "consent_receive_1099g_electronically",
        type="boolean",
        label="Check here if you agree to receive your 1099G Income Tax Refund statement electronically (See Instruction 24.)",
    )
    if consent is None:
        return no_value(
            evidence=[
                embedded("Check here"),
                embedded(
                    "if you agree to receive your 1099G Income Tax Refund statement"
                ),
                embedded("electronically (See Instruction 24.)"),
            ]
        )
    return value(
        consent,
        evidence=[
            embedded("Check here"),
            embedded(
                "if you agree to receive your 1099G Income Tax Refund statement"
            ),
            embedded("electronically (See Instruction 24.)"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502.page_4.field_18",
    type="date",
    mode="user_entry",
)
def taxpayer_signature_date(context):
    sig_date = fact(
        context,
        "taxpayer_signature_date",
        type="date",
        label="Your signature Date",
    )
    if sig_date is None:
        return no_value(
            evidence=[
                embedded("Your signature"),
                embedded("Date"),
            ]
        )
    return value(
        sig_date,
        evidence=[
            embedded("Your signature"),
            embedded("Date"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502.page_4.field_19",
    type="text",
    mode="user_entry",
)
def preparer_or_firm_name(context):
    name = fact(
        context,
        "preparer_or_firm_name",
        type="text",
        label="Printed name of the preparer / or Firm's name",
    )
    if name is None:
        return no_value(
            evidence=[
                embedded("Printed name of the preparer / or Firm's name")
            ]
        )
    return value(
        name,
        evidence=[
            embedded("Printed name of the preparer / or Firm's name")
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_502.page_4.field_20",
    type="date",
    mode="user_entry",
)
def spouse_signature_date(context):
    sig_date = fact(
        context,
        "spouse_signature_date",
        type="date",
        label="Spouse's signature Date",
    )
    if sig_date is None:
        return no_value(
            evidence=[
                embedded("Spouse's signature"),
                embedded("Date"),
            ]
        )
    return value(
        sig_date,
        evidence=[
            embedded("Spouse's signature"),
            embedded("Date"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502.page_4.field_21",
    type="text",
    mode="user_entry",
)
def preparer_or_firm_street_address(context):
    address = fact(
        context,
        "preparer_or_firm_street_address",
        type="text",
        label="Street address of preparer or Firm's address",
    )
    if address is None:
        return no_value(
            evidence=[
                embedded("Street address of preparer or Firm's address"),
            ]
        )
    return value(
        address,
        evidence=[
            embedded("Street address of preparer or Firm's address"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502.page_4.field_22",
    type="text",
    mode="user_entry",
)
def preparer_city_state_zip(context):
    city_state_zip = fact(
        context,
        "preparer_city_state_zip",
        type="text",
        label="City, State, ZIP Code + 4",
    )
    if city_state_zip is None:
        return no_value(
            evidence=[
                embedded("City, State, ZIP Code + 4"),
            ]
        )
    return value(
        city_state_zip,
        evidence=[
            embedded("City, State, ZIP Code + 4"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502.page_4.field_23",
    type="text",
    mode="user_entry",
)
def preparer_phone_number(context):
    phone = fact(
        context,
        "preparer_phone_number",
        type="text",
        label="Telephone number of preparer",
    )
    if phone is None:
        return no_value(
            evidence=[
                embedded("Telephone number of preparer"),
            ]
        )
    return value(
        phone,
        evidence=[
            embedded("Telephone number of preparer"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502.page_4.field_24",
    type="text",
    mode="user_entry",
)
def preparer_ptin(context):
    ptin = fact(
        context,
        "preparer_ptin",
        type="text",
        label="Preparer’s PTIN (Required by Law)",
    )
    if ptin is None:
        return no_value(
            evidence=[
                embedded("Preparer’s PTIN (Required by Law)"),
            ]
        )
    return value(
        ptin,
        evidence=[
            embedded("Preparer’s PTIN (Required by Law)"),
        ],
    )
