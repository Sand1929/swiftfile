@field_rule(
    target="md.source_documents.2025_form_505.page_1.field_1",
    type="text",
    mode="user_entry",
)
def fiscal_year_beginning_date(context):
    begin_date = fact(
        context,
        "fiscal_year_begin_date",
        type="text",
        label="Fiscal year beginning date",
    )
    return value(begin_date, evidence=[embedded("OR FISCAL YEAR BEGINNING")])


@field_rule(
    target="md.source_documents.2025_form_505.page_1.field_2",
    type="date",
    mode="user_entry",
)
def fiscal_year_ending_date(context):
    end_date = fact(
        context,
        "fiscal_year_end_date",
        type="date",
        label="Fiscal year ending date",
    )
    return value(end_date, evidence=[embedded("2025, ENDING")])


@field_rule(
    target="md.source_documents.2025_form_505.page_1.field_3",
    type="text",
    mode="user_entry",
)
def taxpayer_social_security_number(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Taxpayer Social Security Number",
    )
    return value(ssn, evidence=[embedded("Social Security Number")])


@field_rule(
    target="md.source_documents.2025_form_505.page_1.field_4",
    type="text",
    mode="user_entry",
)
def spouse_social_security_number(context):
    ssn = fact(
        context,
        "spouse_ssn",
        type="text",
        label="Spouse's Social Security Number",
    )
    return value(ssn, evidence=[embedded("Spouse's Social Security Number")])


@field_rule(
    target="md.source_documents.2025_form_505.page_1.field_5",
    type="text",
    mode="user_entry",
)
def taxpayer_first_name(context):
    first_name = fact(
        context,
        "taxpayer_first_name",
        type="text",
        label="Taxpayer first name",
    )
    return value(first_name, evidence=[embedded("First Name")])

@field_rule(
    target="md.source_documents.2025_form_505.page_1.field_6",
    type="text",
    mode="user_entry",
)
def taxpayer_middle_initial(context):
    middle_initial = fact(
        context,
        "taxpayer_middle_initial",
        type="text",
        label="MI",
    )
    if middle_initial is None:
        return no_value(evidence=[embedded("MI")])
    return value(middle_initial, evidence=[embedded("MI")])


@field_rule(
    target="md.source_documents.2025_form_505.page_1.field_7",
    type="text",
    mode="user_entry",
)
def taxpayer_last_name(context):
    last_name = fact(
        context,
        "taxpayer_last_name",
        type="text",
        label="Last Name",
    )
    if last_name is None:
        return no_value(evidence=[embedded("Last Name")])
    return value(last_name, evidence=[embedded("Last Name")])


@field_rule(
    target="md.source_documents.2025_form_505.page_1.field_8",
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
    target="md.source_documents.2025_form_505.page_1.field_9",
    type="text",
    mode="user_entry",
)
def spouse_middle_initial(context):
    middle_initial = fact(
        context,
        "spouse_middle_initial",
        type="text",
        label="Spouse's MI",
    )
    if middle_initial is None:
        return no_value(evidence=[embedded("MI")])
    return value(middle_initial, evidence=[embedded("MI")])


@field_rule(
    target="md.source_documents.2025_form_505.page_1.field_10",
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
    target="md.source_documents.2025_form_505.page_1.field_11",
    type="text",
    mode="user_entry",
)
def mailing_address_line_1(context):
    address_line_1 = fact(
        context,
        "mailing_address_line_1",
        type="text",
        label="Current Mailing Address Line 1 (Street No. and Street Name or PO Box)",
    )
    if address_line_1 is None:
        return no_value(
            evidence=[
                embedded("Current Mailing Address Line 1 (Street No. and Street Name or PO Box)")
            ]
        )
    return value(
        address_line_1,
        evidence=[
            embedded("Current Mailing Address Line 1 (Street No. and Street Name or PO Box)")
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505.page_1.field_12",
    type="text",
    mode="user_entry",
)
def mailing_address_line_2(context):
    address_line_2 = fact(
        context,
        "mailing_address_line_2",
        type="text",
        label="Current Mailing Address Line 2 (Apt No., Suite No., Floor No.)",
    )
    if address_line_2 is None:
        return no_value(
            evidence=[
                embedded("Current Mailing Address Line 2 (Apt No., Suite No., Floor No.)")
            ]
        )
    return value(
        address_line_2,
        evidence=[
            embedded("Current Mailing Address Line 2 (Apt No., Suite No., Floor No.)")
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505.page_1.field_13",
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
    target="md.source_documents.2025_form_505.page_1.field_14",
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
    target="md.source_documents.2025_form_505.page_1.field_15",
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
    target="md.source_documents.2025_form_505.page_1.field_16",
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
    target="md.source_documents.2025_form_505.page_1.field_17",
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
    target="md.source_documents.2025_form_505.page_1.field_18",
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


@field_rule(
    target="md.source_documents.2025_form_505.page_1.field_19",
    type="text",
    mode="user_entry",
)
def maryland_employment_county(context):
    county = fact(
        context,
        "maryland_employment_county",
        type="text",
        label="Maryland County",
    )
    if county is None:
        return no_value(evidence=[embedded("Maryland County")])
    return value(county, evidence=[embedded("Maryland County")])


@field_rule(
    target="md.source_documents.2025_form_505.page_1.field_20",
    type="text",
    mode="user_entry",
)
def maryland_employment_city_town_taxing_area(context):
    area = fact(
        context,
        "maryland_employment_city_town_taxing_area",
        type="text",
        label="City, Town or Taxing Area",
    )
    if area is None:
        return no_value(evidence=[embedded("City, Town or Taxing Area")])
    return value(area, evidence=[embedded("City, Town or Taxing Area")])

@field_rule(
    target="md.source_documents.2025_form_505.page_1.field_21",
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
            "qualifying_surviving_spouse": "Qualifying Surviving Spouse with dependent child",
            "dependent_taxpayer": "Dependent taxpayer",
        },
    )
    evidence_text = embedded(
        "Single (If you can be claimed on another person’s tax\nreturn, use Filing Status 6.)"
    )
    if status == "single":
        return value("single", evidence=[evidence_text])
    return no_value(evidence=[evidence_text])


@field_rule(
    target="md.source_documents.2025_form_505.page_1.field_22",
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
            "qualifying_surviving_spouse": "Qualifying Surviving Spouse with dependent child",
            "dependent_taxpayer": "Dependent taxpayer",
        },
    )
    evidence_text = embedded("Married filing joint return or spouse had no income")
    if status == "married_filing_jointly":
        return value("married_filing_jointly", evidence=[evidence_text])
    return no_value(evidence=[evidence_text])


@field_rule(
    target="md.source_documents.2025_form_505.page_1.field_23",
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
            "qualifying_surviving_spouse": "Qualifying Surviving Spouse with dependent child",
            "dependent_taxpayer": "Dependent taxpayer",
        },
    )
    evidence_text = embedded("Married filing separately, Spouse's SSN")
    if status == "married_filing_separately":
        return value("married_filing_separately", evidence=[evidence_text])
    return no_value(evidence=[evidence_text])


@field_rule(
    target="md.source_documents.2025_form_505.page_1.field_24",
    type="text",
    mode="user_entry",
)
def mfs_spouse_ssn(context):
    ssn = fact(
        context,
        "mfs_spouse_ssn",
        type="text",
        label="Married filing separately, Spouse's SSN",
    )
    if ssn is None:
        return no_value(evidence=[embedded("Married filing separately, Spouse's SSN")])
    return value(ssn, evidence=[embedded("Married filing separately, Spouse's SSN")])

@field_rule(
    target="md.source_documents.2025_form_505.page_1.field_25",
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
            "qualifying_surviving_spouse": "Qualifying Surviving Spouse with dependent child",
            "dependent_taxpayer": "Dependent taxpayer",
        },
    )
    evidence_text = embedded("Head of household")
    if status == "head_of_household":
        return value("head_of_household", evidence=[evidence_text])
    return no_value(evidence=[evidence_text])


@field_rule(
    target="md.source_documents.2025_form_505.page_1.field_26",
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
            "qualifying_surviving_spouse": "Qualifying Surviving Spouse with dependent child",
            "dependent_taxpayer": "Dependent taxpayer",
        },
    )
    evidence_text = embedded("Qualifying Surviving Spouse with dependent child")
    if status == "qualifying_surviving_spouse":
        return value("qualifying_surviving_spouse", evidence=[evidence_text])
    return no_value(evidence=[evidence_text])


@field_rule(
    target="md.source_documents.2025_form_505.page_1.field_27",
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
            "qualifying_surviving_spouse": "Qualifying Surviving Spouse with dependent child",
            "dependent_taxpayer": "Dependent taxpayer",
        },
    )
    evidence_text = embedded(
        "Dependent taxpayer (Enter 0 in Exemption Box (A)\nSee Instruction 8.)"
    )
    if status == "dependent_taxpayer":
        return value("dependent_taxpayer", evidence=[evidence_text])
    return no_value(evidence=[evidence_text])


@field_rule(
    target="md.source_documents.2025_form_505.page_1.field_28",
    type="text",
    mode="user_entry",
)
def legal_residence_state(context):
    state_code = fact(
        context,
        "legal_residence_state",
        type="text",
        label="Enter 2-letter state code for your state of legal residence.",
    )
    if state_code is None:
        return no_value(
            evidence=[
                embedded("Enter 2-letter state code for your state of legal residence.")
            ]
        )
    return value(
        state_code,
        evidence=[
            embedded("Enter 2-letter state code for your state of legal residence.")
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505.page_1.field_29",
    type="text",
    mode="user_entry",
)
def pa_residence_county(context):
    county = fact(
        context,
        "pa_residence_county",
        type="text",
        label="If PA resident, enter both County",
    )
    if county is None:
        return no_value(evidence=[embedded("If PA resident, enter both County")])
    return value(county, evidence=[embedded("If PA resident, enter both County")])

@field_rule(target='md.source_documents.2025_form_505.page_1.field_30', type='text', mode='user_entry')
def pa_residence_city_borough_township(context):
    city_borough_township = fact(context, 'pa_residence_city_borough_township', type='text', label='and City, Borough or Township')
    if city_borough_township is None:
        return no_value(evidence=[embedded('and City, Borough or Township')])
    return value(city_borough_township, evidence=[embedded('and City, Borough or Township')])

@field_rule(target='md.source_documents.2025_form_505.page_1.field_31', type='choice', mode='choice')
def resident_of_another_state_entire_year_yes(context):
    residence = choice(context, 'resident_of_another_state_entire_year', label='Were you a resident of another state for the entire year of 2025?', options={'yes': 'Yes', 'no': 'No'})
    evidence = [embedded('Were you a resident of another state for the entire year of 2025? If no, attach explanation.'), embedded('Yes')]
    if residence == 'yes':
        return value('yes', evidence=[embedded('Were you a resident of another state for the entire year of 2025? If no, attach explanation.'), embedded('Yes')])
    return no_value(evidence=[embedded('Were you a resident of another state for the entire year of 2025? If no, attach explanation.'), embedded('Yes')])

@field_rule(target='md.source_documents.2025_form_505.page_1.field_32', type='choice', mode='choice')
def resident_of_another_state_entire_year_no(context):
    residence = choice(context, 'resident_of_another_state_entire_year', label='Were you a resident of another state for the entire year of 2025?', options={'yes': 'Yes', 'no': 'No'})
    evidence = [embedded('Were you a resident of another state for the entire year of 2025? If no, attach explanation.'), embedded('No')]
    if residence == 'no':
        return value('no', evidence=[embedded('Were you a resident of another state for the entire year of 2025? If no, attach explanation.'), embedded('No')])
    return no_value(evidence=[embedded('Were you a resident of another state for the entire year of 2025? If no, attach explanation.'), embedded('No')])

@field_rule(target='md.source_documents.2025_form_505.page_1.field_33', type='choice', mode='choice')
def military_member_yes(context):
    member = choice(context, 'military_member', label='Are you or your spouse a member of the military?', options={'yes': 'Yes', 'no': 'No'})
    evidence = [embedded('Are you or your spouse a member of the military?'), embedded('Yes')]
    if member == 'yes':
        return value('yes', evidence=[embedded('Are you or your spouse a member of the military?'), embedded('Yes')])
    return no_value(evidence=[embedded('Are you or your spouse a member of the military?'), embedded('Yes')])

@field_rule(target='md.source_documents.2025_form_505.page_1.field_34', type='choice', mode='choice')
def military_member_no(context):
    member = choice(context, 'military_member', label='Are you or your spouse a member of the military?', options={'yes': 'Yes', 'no': 'No'})
    evidence = [embedded('Are you or your spouse a member of the military?'), embedded('No')]
    if member == 'no':
        return value('no', evidence=[embedded('Are you or your spouse a member of the military?'), embedded('No')])
    return no_value(evidence=[embedded('Are you or your spouse a member of the military?'), embedded('No')])

@field_rule(target='md.source_documents.2025_form_505.page_1.field_35', type='choice', mode='choice')
def filed_maryland_return_prior_year_yes(context):
    filed = choice(context, 'filed_maryland_return_prior_year', label='Did you file a Maryland income tax return for 2024?', options={'yes': 'Yes', 'no': 'No'})
    evidence_text = [embedded('Did you file a Maryland income tax return for 2024?'), embedded('Yes')]
    if filed == 'yes':
        return value('yes', evidence=[embedded('Did you file a Maryland income tax return for 2024?'), embedded('Yes')])
    return no_value(evidence=[embedded('Did you file a Maryland income tax return for 2024?'), embedded('Yes')])

@field_rule(target='md.source_documents.2025_form_505.page_1.field_36', type='choice', mode='choice')
def filed_maryland_return_prior_year_no(context):
    filed = choice(context, 'filed_maryland_return_prior_year', label='Did you file a Maryland income tax return for 2024?', options={'yes': 'Yes', 'no': 'No'})
    evidence_text = [embedded('Did you file a Maryland income tax return for 2024?'), embedded('No If “Yes,” was it a')]
    if filed == 'no':
        return value('no', evidence=[embedded('Did you file a Maryland income tax return for 2024?'), embedded('No If “Yes,” was it a')])
    return no_value(evidence=[embedded('Did you file a Maryland income tax return for 2024?'), embedded('No If “Yes,” was it a')])

@field_rule(target='md.source_documents.2025_form_505.page_1.field_37', type='choice', mode='choice')
def prior_year_maryland_return_type_resident(context):
    filed = choice(context, 'filed_maryland_return_prior_year', label='Did you file a Maryland income tax return for 2024?', options={'yes': 'Yes', 'no': 'No'})
    if filed != 'yes':
        return no_value(evidence=[embedded('Resident or a')])
    return_type = choice(context, 'prior_year_maryland_return_type', label='If “Yes,” was it a Resident return?', options={'resident': 'Resident', 'nonresident': 'Nonresident'})
    if return_type == 'resident':
        return value('resident', evidence=[embedded('Resident or a')])
    return no_value(evidence=[embedded('Resident or a')])

@field_rule(target='md.source_documents.2025_form_505.page_1.field_38', type='choice', mode='choice')
def prior_year_maryland_return_type_nonresident(context):
    filed = choice(context, 'filed_maryland_return_prior_year', label='Did you file a Maryland income tax return for 2024?', options={'yes': 'Yes', 'no': 'No'})
    if filed != 'yes':
        return no_value(evidence=[embedded('Nonresident return?')])
    return_type = choice(context, 'prior_year_maryland_return_type', label='If “Yes,” was it a Nonresident return?', options={'resident': 'Resident', 'nonresident': 'Nonresident'})
    if return_type == 'nonresident':
        return value('nonresident', evidence=[embedded('Nonresident return?')])
    return no_value(evidence=[embedded('Nonresident return?')])

@field_rule(target='md.source_documents.2025_form_505.page_1.field_39', type='text', mode='user_entry')
def maryland_residence_start_date(context):
    start_date = fact(context, 'maryland_residence_start_date', type='text', label='Dates you resided in Maryland for 2025. If none, enter "NONE": FROM')
    if start_date is None:
        return no_value(evidence=[embedded('Dates you resided in Maryland for 2025. If none, enter "NONE": FROM')])
    return value(start_date, evidence=[embedded('Dates you resided in Maryland for 2025. If none, enter "NONE": FROM')])

@field_rule(
    target="md.source_documents.2025_form_505.page_1.field_40",
    type="text",
    mode="user_entry",
)
def maryland_residence_end_date(context):
    end_date = fact(
        context,
        "maryland_residence_end_date",
        type="text",
        label="Dates you resided in Maryland for 2025. TO (MMDDYYYY)",
    )
    if end_date is None:
        return no_value(evidence=[embedded("TO\n(MMDDYYYY).")])
    return value(end_date, evidence=[embedded("TO\n(MMDDYYYY).")])


@field_rule(
    target="md.source_documents.2025_form_505.page_1.field_41",
    type="boolean",
    mode="user_entry",
)
def maryland_taxes_withheld_in_error(context):
    withheld_in_error = fact(
        context,
        "maryland_taxes_withheld_in_error",
        type="boolean",
        label="Check here for Maryland taxes withheld in error. (See Instruction 4.)",
    )
    if withheld_in_error is None:
        return no_value(
            evidence=[
                embedded(
                    "Check here for Maryland taxes withheld in error. (See Instruction 4.)"
                )
            ]
        )
    return value(
        withheld_in_error,
        evidence=[
            embedded(
                "Check here for Maryland taxes withheld in error. (See Instruction 4.)"
            )
        ],
    )

@field_rule(target='md.source_documents.2025_form_505.page_1.field_42', type='boolean', mode='user_entry')
def exemption_personal_taxpayer(context):
    yourself = fact(context, 'exemption_personal_taxpayer', type='boolean', label='A. Yourself')
    if yourself is None:
        return no_value(evidence=[embedded('Yourself')])
    return value(yourself, evidence=[embedded('A.'), embedded('Yourself')])

@field_rule(target='md.source_documents.2025_form_505.page_1.field_43', type='boolean', mode='user_entry')
def exemption_personal_spouse(context):
    status = choice(
        context,
        'filing_status',
        label='Filing Status',
        options={
            'single': '1. Single',
            'married_filing_jointly': '2. Married filing joint return or spouse had no income',
            'married_filing_separately': '3. Married filing separately',
            'head_of_household': '4. Head of household',
            'qualifying_surviving_spouse': '5. Qualifying surviving spouse with dependent child',
            'dependent_taxpayer': '6. Dependent taxpayer',
        },
    )
    if status != 'married_filing_jointly':
        return no_value(evidence=[embedded('Spouse')])
    spouse = fact(context, 'exemption_personal_spouse', type='boolean', label='Spouse')
    if spouse is None:
        return no_value(evidence=[embedded('Spouse')])
    return value(spouse, evidence=[embedded('Spouse')])

@field_rule(target='md.source_documents.2025_form_505.page_1.field_44', type='whole_number', mode='calculated', provides='exemption_personal_count')
def exemption_personal_count(context):
    dependent_status = field(context, 'md.source_documents.2025_form_505.page_1.field_27', type='choice')
    if dependent_status == 'dependent_taxpayer':
        return value(whole_number(0), evidence=[embedded('Dependent taxpayer (Enter 0 in Exemption Box (A)\nSee Instruction 8.)')])
    yourself = field(context, 'md.source_documents.2025_form_505.page_1.field_42', type='boolean')
    spouse = field(context, 'md.source_documents.2025_form_505.page_1.field_43', type='boolean')
    if yourself is None and spouse is None:
        return no_value(evidence=[embedded('Enter number checked')])
    count = 0
    if yourself:
        count = count + 1
    if spouse:
        count = count + 1
    return value(whole_number(count), evidence=[embedded('Enter number checked'), instruction('md.source_documents.2025_nonresident_booklet.section_0026', 'Enter the number of exemptions in the appropriate boxes based\nupon your entries in parts A, B, and C of the exemption area of\nthe form.')])

@field_rule(target='md.source_documents.2025_form_505.page_1.field_45', type='money', mode='calculated', provides='nonresident_exemption_personal_amount')
def nonresident_exemption_personal_amount(context):
    count = field(context, 'md.source_documents.2025_form_505.page_1.field_44', type='whole_number')
    if count is None:
        return no_value(evidence=[embedded('See Instruction 10'), embedded('A. $')])
    status = None
    if field(context, 'md.source_documents.2025_form_505.page_1.field_21', type='choice') is not None:
        status = 'single'
    elif field(context, 'md.source_documents.2025_form_505.page_1.field_22', type='choice') is not None:
        status = 'married_filing_jointly'
    elif field(context, 'md.source_documents.2025_form_505.page_1.field_23', type='choice') is not None:
        status = 'married_filing_separately'
    elif field(context, 'md.source_documents.2025_form_505.page_1.field_25', type='choice') is not None:
        status = 'head_of_household'
    elif field(context, 'md.source_documents.2025_form_505.page_1.field_26', type='choice') is not None:
        status = 'qualifying_surviving_spouse'
    elif field(context, 'md.source_documents.2025_form_505.page_1.field_27', type='choice') is not None:
        status = 'dependent_taxpayer'
    if status is None:
        return no_value(evidence=[embedded('See Instruction 10'), embedded('A. $')])
    if status == 'dependent_taxpayer':
        table_status = 'dependent'
    else:
        table_status = status
    fagi = field(context, 'md.source_documents.2025_form_505.page_2.field_47', type='money')
    if fagi is None:
        return no_value(evidence=[embedded('See Instruction 10'), embedded('A. $')])
    lookup_fagi = max(dollars(0), fagi)
    exemption_rate = lookup(context, 'md.form505.exemption_amount_chart', keys=[lookup_fagi, table_status], type='money', column='exemption_amount')
    if exemption_rate is None:
        return no_value(evidence=[embedded('See Instruction 10'), embedded('A. $')])
    amount = count * exemption_rate
    return value(amount, evidence=[embedded('See Instruction 10'), embedded('A. $'), instruction('md.source_documents.2025_nonresident_booklet.section_0027', 'Use the chart to\ndetermine the allowable exemption amount based upon the filing status.')])

@field_rule(target='md.source_documents.2025_form_505.page_1.field_46', type='boolean', mode='user_entry')
def exemption_age_65_or_over_taxpayer(context):
    is_65 = fact(context, 'exemption_age_65_or_over_taxpayer', type='boolean', label='65 or over')
    if is_65 is None:
        return no_value(evidence=[embedded('65 or over')])
    return value(is_65, evidence=[embedded('B.'), embedded('65 or over')])

@field_rule(target='md.source_documents.2025_form_505.page_1.field_47', type='boolean', mode='user_entry')
def exemption_age_65_or_over_spouse(context):
    status = choice(
        context,
        'filing_status',
        label='Filing Status',
        options={
            'single': '1. Single',
            'married_filing_jointly': '2. Married filing joint return or spouse had no income',
            'married_filing_separately': '3. Married filing separately',
            'head_of_household': '4. Head of household',
            'qualifying_surviving_spouse': '5. Qualifying surviving spouse with dependent child',
            'dependent_taxpayer': '6. Dependent taxpayer',
        },
    )
    if status != 'married_filing_jointly':
        return no_value(evidence=[embedded('65 or over')])
    is_65 = fact(context, 'exemption_age_65_or_over_spouse', type='boolean', label='Spouse 65 or over')
    if is_65 is None:
        return no_value(evidence=[embedded('65 or over')])
    return value(is_65, evidence=[embedded('65 or over')])

@field_rule(target='md.source_documents.2025_form_505.page_1.field_48', type='boolean', mode='user_entry')
def exemption_blind_taxpayer(context):
    blind = fact(context, 'exemption_blind_taxpayer', type='boolean', label='Blind')
    if blind is None:
        return no_value(evidence=[embedded('Blind')])
    return value(blind, evidence=[embedded('Blind')])

@field_rule(target='md.source_documents.2025_form_505.page_1.field_49', type='boolean', mode='user_entry')
def exemption_blind_spouse(context):
    status = choice(
        context,
        'filing_status',
        label='Filing Status',
        options={
            'single': '1. Single',
            'married_filing_jointly': '2. Married filing joint return or spouse had no income',
            'married_filing_separately': '3. Married filing separately',
            'head_of_household': '4. Head of household',
            'qualifying_surviving_spouse': '5. Qualifying surviving spouse with dependent child',
            'dependent_taxpayer': '6. Dependent taxpayer',
        },
    )
    if status != 'married_filing_jointly':
        return no_value(evidence=[embedded('Blind')])
    blind = fact(context, 'exemption_blind_spouse', type='boolean', label='Spouse Blind')
    if blind is None:
        return no_value(evidence=[embedded('Blind')])
    return value(blind, evidence=[embedded('Blind')])

@field_rule(target='md.source_documents.2025_form_505.page_1.field_50', type='whole_number', mode='calculated', provides='exemption_special_count')
def exemption_special_count(context):
    t_65 = field(context, 'md.source_documents.2025_form_505.page_1.field_46', type='boolean')
    s_65 = field(context, 'md.source_documents.2025_form_505.page_1.field_47', type='boolean')
    t_blind = field(context, 'md.source_documents.2025_form_505.page_1.field_48', type='boolean')
    s_blind = field(context, 'md.source_documents.2025_form_505.page_1.field_49', type='boolean')
    evidence = [embedded('Enter number checked'), instruction('md.source_documents.2025_nonresident_booklet.section_0026', 'Enter the number of exemptions in the appropriate boxes based\nupon your entries in parts A, B, and C of the exemption area of\nthe form.')]
    if t_65 is None and s_65 is None and (t_blind is None) and (s_blind is None):
        return no_value(evidence=[embedded('Enter number checked')])
    count = 0
    if t_65:
        count = count + 1
    if s_65:
        count = count + 1
    if t_blind:
        count = count + 1
    if s_blind:
        count = count + 1
    return value(whole_number(count), evidence=[embedded('Enter number checked'), instruction('md.source_documents.2025_nonresident_booklet.section_0026', 'Enter the number of exemptions in the appropriate boxes based\nupon your entries in parts A, B, and C of the exemption area of\nthe form.')])

@field_rule(target='md.source_documents.2025_form_505.page_1.field_51', type='money', mode='calculated', provides='exemption_special_amount')
def exemption_special_amount(context):
    count = field(context, 'md.source_documents.2025_form_505.page_1.field_50', type='whole_number')
    evidence = [embedded('X $1,000'), embedded('B. $'), instruction('md.source_documents.2025_nonresident_booklet.section_0026', 'These additional exemptions are in the amount\nof $1,000 each.')]
    if count is None:
        return no_value(evidence=[embedded('X $1,000'), embedded('B. $'), instruction('md.source_documents.2025_nonresident_booklet.section_0026', 'These additional exemptions are in the amount\nof $1,000 each.')])
    return value(count * dollars(1000), evidence=[embedded('X $1,000'), embedded('B. $'), instruction('md.source_documents.2025_nonresident_booklet.section_0026', 'These additional exemptions are in the amount\nof $1,000 each.')])

@field_rule(target='md.source_documents.2025_form_505.page_1.field_52', type='whole_number', mode='copied')
def total_dependent_exemptions(context):
    val = semantic_value(context, 'total_dependent_exemptions', type='whole_number')
    evidence_text = [embedded('C. Enter number from Line 3 of Dependent Form 502B'), instruction('md.source_documents.2025_nonresident_booklet.section_0026', 'For\nForm 505, the number of exemptions for Part C is from\nTotal Dependent Exemptions, Line 3 of Form 502B.')]
    if val is None:
        return no_value(evidence=[embedded('C. Enter number from Line 3 of Dependent Form 502B'), instruction('md.source_documents.2025_nonresident_booklet.section_0026', 'For\nForm 505, the number of exemptions for Part C is from\nTotal Dependent Exemptions, Line 3 of Form 502B.')])
    return value(val, evidence=[embedded('C. Enter number from Line 3 of Dependent Form 502B'), instruction('md.source_documents.2025_nonresident_booklet.section_0026', 'For\nForm 505, the number of exemptions for Part C is from\nTotal Dependent Exemptions, Line 3 of Form 502B.')])

@field_rule(target='md.source_documents.2025_form_505.page_1.field_53', type='money', mode='calculated', provides='dependent_exemptions_amount')
def dependent_exemptions_amount(context):
    count = field(context, 'md.source_documents.2025_form_505.page_1.field_52', type='whole_number')
    evidence_text = [embedded('See Instruction 10'), embedded('C. $'), instruction('md.source_documents.2025_nonresident_booklet.section_0027', 'Use the chart to\ndetermine the allowable exemption amount based upon the filing status.')]
    if count is None:
        return no_value(evidence=[embedded('See Instruction 10'), embedded('C. $'), instruction('md.source_documents.2025_nonresident_booklet.section_0027', 'Use the chart to\ndetermine the allowable exemption amount based upon the filing status.')])
    status = None
    if field(context, 'md.source_documents.2025_form_505.page_1.field_21', type='choice') is not None:
        status = 'single'
    elif field(context, 'md.source_documents.2025_form_505.page_1.field_22', type='choice') is not None:
        status = 'married_filing_jointly'
    elif field(context, 'md.source_documents.2025_form_505.page_1.field_23', type='choice') is not None:
        status = 'married_filing_separately'
    elif field(context, 'md.source_documents.2025_form_505.page_1.field_25', type='choice') is not None:
        status = 'head_of_household'
    elif field(context, 'md.source_documents.2025_form_505.page_1.field_26', type='choice') is not None:
        status = 'qualifying_surviving_spouse'
    elif field(context, 'md.source_documents.2025_form_505.page_1.field_27', type='choice') is not None:
        status = 'dependent_taxpayer'
    if status is None:
        return no_value(evidence=[embedded('See Instruction 10'), embedded('C. $'), instruction('md.source_documents.2025_nonresident_booklet.section_0027', 'Use the chart to\ndetermine the allowable exemption amount based upon the filing status.')])
    if status == 'dependent_taxpayer':
        table_status = 'dependent'
    else:
        table_status = status
    fagi = field(context, 'md.source_documents.2025_form_505.page_2.field_47', type='money')
    if fagi is None:
        return no_value(evidence=[embedded('See Instruction 10'), embedded('C. $'), instruction('md.source_documents.2025_nonresident_booklet.section_0027', 'Use the chart to\ndetermine the allowable exemption amount based upon the filing status.')])
    lookup_fagi = max(dollars(0), fagi)
    exemption_rate = lookup(context, 'md.form505.exemption_amount_chart', keys=[lookup_fagi, table_status], type='money', column='exemption_amount')
    if exemption_rate is None:
        return no_value(evidence=[embedded('See Instruction 10'), embedded('C. $'), instruction('md.source_documents.2025_nonresident_booklet.section_0027', 'Use the chart to\ndetermine the allowable exemption amount based upon the filing status.')])
    amount = count * exemption_rate
    return value(amount, evidence=[embedded('See Instruction 10'), embedded('C. $'), instruction('md.source_documents.2025_nonresident_booklet.section_0027', 'Use the chart to\ndetermine the allowable exemption amount based upon the filing status.')])

@field_rule(target='md.source_documents.2025_form_505.page_1.field_54', type='whole_number', mode='calculated', provides='total_exemptions_count')
def total_exemptions_count(context):
    raw_a = field(context, 'md.source_documents.2025_form_505.page_1.field_44', type='whole_number')
    raw_b = field(context, 'md.source_documents.2025_form_505.page_1.field_50', type='whole_number')
    raw_c = field(context, 'md.source_documents.2025_form_505.page_1.field_52', type='whole_number')
    evidence_text = [embedded('D. Enter Total Exemptions (Add A, B and C.)'), instruction('md.source_documents.2025_nonresident_booklet.section_0026', 'Enter the total number of exemptions in Part D.')]
    if raw_a is None and raw_b is None and (raw_c is None):
        return no_value(evidence=[embedded('D. Enter Total Exemptions (Add A, B and C.)'), instruction('md.source_documents.2025_nonresident_booklet.section_0026', 'Enter the total number of exemptions in Part D.')])
    count_a = field(context, 'md.source_documents.2025_form_505.page_1.field_44', type='whole_number', blank='zero')
    count_b = field(context, 'md.source_documents.2025_form_505.page_1.field_50', type='whole_number', blank='zero')
    count_c = field(context, 'md.source_documents.2025_form_505.page_1.field_52', type='whole_number', blank='zero')
    total = count_a + count_b + count_c
    return value(total, evidence=[embedded('D. Enter Total Exemptions (Add A, B and C.)'), instruction('md.source_documents.2025_nonresident_booklet.section_0026', 'Enter the total number of exemptions in Part D.')])

@field_rule(target='md.source_documents.2025_form_505.page_1.field_55', type='money', mode='calculated', provides='total_exemptions_amount')
def total_exemptions_amount(context):
    raw_a = field(context, 'md.source_documents.2025_form_505.page_1.field_45', type='money')
    raw_b = field(context, 'md.source_documents.2025_form_505.page_1.field_51', type='money')
    raw_c = field(context, 'md.source_documents.2025_form_505.page_1.field_53', type='money')
    evidence_text = [embedded('Total Amount'), embedded('D. $'), embedded('D. Enter Total Exemptions (Add A, B and C.)')]
    if raw_a is None and raw_b is None and (raw_c is None):
        return no_value(evidence=[embedded('Total Amount'), embedded('D. $'), embedded('D. Enter Total Exemptions (Add A, B and C.)')])
    amt_a = field(context, 'md.source_documents.2025_form_505.page_1.field_45', type='money', blank='zero')
    amt_b = field(context, 'md.source_documents.2025_form_505.page_1.field_51', type='money', blank='zero')
    amt_c = field(context, 'md.source_documents.2025_form_505.page_1.field_53', type='money', blank='zero')
    total = amt_a + amt_b + amt_c
    return value(total, evidence=[embedded('Total Amount'), embedded('D. $'), embedded('D. Enter Total Exemptions (Add A, B and C.)')])

@field_rule(
    target="md.source_documents.2025_form_505.page_2.field_1",
    type="money",
    mode="user_entry",
)
def wages_salaries_tips(context):
    wages = fact(
        context,
        "wages_salaries_tips",
        type="money",
        label="Wages, salaries, tips, etc. (1) FEDERAL INCOME (LOSS)",
    )
    if wages is None:
        return no_value(
            evidence=[
                embedded("Wages, salaries, tips, etc. . . . . . . . . . . . . 1."),
                embedded("(1) FEDERAL INCOME"),
            ]
        )
    return value(
        wages,
        evidence=[
            embedded("Wages, salaries, tips, etc. . . . . . . . . . . . . 1."),
            embedded("(1) FEDERAL INCOME"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505.page_2.field_2",
    type="money",
    mode="user_entry",
)
def wages_salaries_tips_maryland(context):
    wages = fact(
        context,
        "wages_salaries_tips_maryland",
        type="money",
        label="Wages, salaries, tips, etc. (2) MARYLAND INCOME (LOSS)",
    )
    if wages is None:
        return no_value(
            evidence=[
                embedded("Wages, salaries, tips, etc. . . . . . . . . . . . . 1."),
                embedded("(2) MARYLAND INCOME"),
            ]
        )
    return value(
        wages,
        evidence=[
            embedded("Wages, salaries, tips, etc. . . . . . . . . . . . . 1."),
            embedded("(2) MARYLAND INCOME"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505.page_2.field_3",
    type="money",
    mode="user_entry",
)
def wages_salaries_tips_non_maryland(context):
    ev = [
        embedded("Wages, salaries, tips, etc. . . . . . . . . . . . . 1."),
        embedded("(3) NON-MARYLAND"),
    ]
    wages = fact(
        context,
        "wages_salaries_tips_non_maryland",
        type="money",
        label="Wages, salaries, tips, etc. (3) NON-MARYLAND INCOME (LOSS)",
    )
    if wages is not None:
        return value(wages, evidence=ev)
    fed_wages = field(context, "md.source_documents.2025_form_505.page_2.field_1", type="money")
    md_wages = field(context, "md.source_documents.2025_form_505.page_2.field_2", type="money")
    if fed_wages is not None and md_wages is not None:
        return value(max(dollars(0), fed_wages - md_wages), evidence=ev)
    return no_value(evidence=ev)

@field_rule(
    target="md.source_documents.2025_form_505.page_2.field_4",
    type="money",
    mode="user_entry",
)
def taxable_interest_federal(context):
    amount = fact(
        context,
        "taxable_interest",
        type="money",
        label="Taxable interest income (1) FEDERAL INCOME (LOSS)",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Taxable interest income. . . . . . . . . . . . . 2."),
                embedded("(1) FEDERAL INCOME"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Taxable interest income. . . . . . . . . . . . . 2."),
            embedded("(1) FEDERAL INCOME"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505.page_2.field_5",
    type="money",
    mode="user_entry",
)
def taxable_interest_maryland(context):
    amount = fact(
        context,
        "taxable_interest_maryland",
        type="money",
        label="Taxable interest income (2) MARYLAND INCOME (LOSS)",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Taxable interest income. . . . . . . . . . . . . 2."),
                embedded("(2) MARYLAND INCOME"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Taxable interest income. . . . . . . . . . . . . 2."),
            embedded("(2) MARYLAND INCOME"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505.page_2.field_6",
    type="money",
    mode="user_entry",
)
def taxable_interest_non_maryland(context):
    amount = fact(
        context,
        "taxable_interest_non_maryland",
        type="money",
        label="Taxable interest income (3) NON-MARYLAND INCOME (LOSS)",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Taxable interest income. . . . . . . . . . . . . 2."),
                embedded("(3) NON-MARYLAND"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Taxable interest income. . . . . . . . . . . . . 2."),
            embedded("(3) NON-MARYLAND"),
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505.page_2.field_7",
    type="money",
    mode="user_entry",
)
def dividend_income_federal(context):
    amount = fact(
        context,
        "dividend_income_federal",
        type="money",
        label="Dividend income (1) FEDERAL INCOME (LOSS)",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Dividend income . . . . . . . . . . . . . . . . 3."),
                embedded("(1) FEDERAL INCOME"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Dividend income . . . . . . . . . . . . . . . . 3."),
            embedded("(1) FEDERAL INCOME"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505.page_2.field_8",
    type="money",
    mode="user_entry",
)
def dividend_income_maryland(context):
    amount = fact(
        context,
        "dividend_income_maryland",
        type="money",
        label="Dividend income (2) MARYLAND INCOME (LOSS)",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Dividend income . . . . . . . . . . . . . . . . 3."),
                embedded("(2) MARYLAND INCOME"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Dividend income . . . . . . . . . . . . . . . . 3."),
            embedded("(2) MARYLAND INCOME"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505.page_2.field_9",
    type="money",
    mode="user_entry",
)
def dividend_income_non_maryland(context):
    amount = fact(
        context,
        "dividend_income_non_maryland",
        type="money",
        label="Dividend income (3) NON-MARYLAND INCOME (LOSS)",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Dividend income . . . . . . . . . . . . . . . . 3."),
                embedded("(3) NON-MARYLAND"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Dividend income . . . . . . . . . . . . . . . . 3."),
            embedded("(3) NON-MARYLAND"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505.page_2.field_10",
    type="money",
    mode="user_entry",
)
def taxable_refunds_credits_offsets_federal(context):
    amount = fact(
        context,
        "taxable_refunds_credits_offsets_federal",
        type="money",
        label="Taxable refunds, credits or offsets of state and local income taxes (1) FEDERAL INCOME (LOSS)",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Taxable refunds, credits or offsets of state and"),
                embedded("local income taxes. . . . . . . . . . . . . . . 4."),
                embedded("(1) FEDERAL INCOME"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Taxable refunds, credits or offsets of state and"),
            embedded("local income taxes. . . . . . . . . . . . . . . 4."),
            embedded("(1) FEDERAL INCOME"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505.page_2.field_11",
    type="money",
    mode="user_entry",
)
def taxable_refunds_credits_offsets_non_maryland(context):
    amount = fact(
        context,
        "taxable_refunds_credits_offsets_non_maryland",
        type="money",
        label="Taxable refunds, credits or offsets of state and local income taxes (3) NON-MARYLAND INCOME (LOSS)",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Taxable refunds, credits or offsets of state and"),
                embedded("local income taxes. . . . . . . . . . . . . . . 4."),
                embedded("(3) NON-MARYLAND"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Taxable refunds, credits or offsets of state and"),
            embedded("local income taxes. . . . . . . . . . . . . . . 4."),
            embedded("(3) NON-MARYLAND"),
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505.page_2.field_12",
    type="money",
    mode="user_entry",
)
def alimony_received_federal(context):
    amount = fact(
        context,
        "alimony_received_federal",
        type="money",
        label="Alimony received (1) FEDERAL INCOME (LOSS)",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Alimony received. . . . . . . . . . . . . . . . 5."),
                embedded("(1) FEDERAL INCOME"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Alimony received. . . . . . . . . . . . . . . . 5."),
            embedded("(1) FEDERAL INCOME"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505.page_2.field_13",
    type="money",
    mode="user_entry",
)
def alimony_received_maryland(context):
    amount = fact(
        context,
        "alimony_received_maryland",
        type="money",
        label="Alimony received (2) MARYLAND INCOME (LOSS)",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Alimony received. . . . . . . . . . . . . . . . 5."),
                embedded("(2) MARYLAND INCOME"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Alimony received. . . . . . . . . . . . . . . . 5."),
            embedded("(2) MARYLAND INCOME"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505.page_2.field_14",
    type="money",
    mode="user_entry",
)
def alimony_received_non_maryland(context):
    amount = fact(
        context,
        "alimony_received_non_maryland",
        type="money",
        label="Alimony received (3) NON-MARYLAND INCOME (LOSS)",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Alimony received. . . . . . . . . . . . . . . . 5."),
                embedded("(3) NON-MARYLAND"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Alimony received. . . . . . . . . . . . . . . . 5."),
            embedded("(3) NON-MARYLAND"),
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505.page_2.field_15",
    type="money",
    mode="user_entry",
)
def business_income_or_loss_federal(context):
    amount = fact(
        context,
        "business_income_or_loss_federal",
        type="money",
        label="Business income or (loss) (1) FEDERAL INCOME (LOSS)",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Business income or (loss). . . . . . . . . . . . . 6."),
                embedded("(1) FEDERAL INCOME"),
                embedded("(LOSS)"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Business income or (loss). . . . . . . . . . . . . 6."),
            embedded("(1) FEDERAL INCOME"),
            embedded("(LOSS)"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505.page_2.field_16",
    type="money",
    mode="user_entry",
)
def business_income_or_loss_maryland(context):
    amount = fact(
        context,
        "business_income_or_loss_maryland",
        type="money",
        label="Business income or (loss) (2) MARYLAND INCOME (LOSS)",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Business income or (loss). . . . . . . . . . . . . 6."),
                embedded("(2) MARYLAND INCOME"),
                embedded("(LOSS)"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Business income or (loss). . . . . . . . . . . . . 6."),
            embedded("(2) MARYLAND INCOME"),
            embedded("(LOSS)"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505.page_2.field_17",
    type="money",
    mode="user_entry",
)
def business_income_or_loss_non_maryland(context):
    amount = fact(
        context,
        "business_income_or_loss_non_maryland",
        type="money",
        label="Business income or (loss) (3) NON-MARYLAND INCOME (LOSS)",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Business income or (loss). . . . . . . . . . . . . 6."),
                embedded("(3) NON-MARYLAND"),
                embedded("INCOME (LOSS)"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Business income or (loss). . . . . . . . . . . . . 6."),
            embedded("(3) NON-MARYLAND"),
            embedded("INCOME (LOSS)"),
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505.page_2.field_18",
    type="money",
    mode="user_entry",
)
def capital_gain_or_loss_federal(context):
    amount = fact(
        context,
        "capital_gain_or_loss_federal",
        type="money",
        label="Capital gain or (loss) (1) FEDERAL INCOME (LOSS)",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Capital gain or (loss). . . . . . . . . . . . . 7."),
                embedded("(1) FEDERAL INCOME"),
                embedded("(LOSS)"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Capital gain or (loss). . . . . . . . . . . . . 7."),
            embedded("(1) FEDERAL INCOME"),
            embedded("(LOSS)"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505.page_2.field_19",
    type="money",
    mode="user_entry",
)
def capital_gain_or_loss_maryland(context):
    amount = fact(
        context,
        "capital_gain_or_loss_maryland",
        type="money",
        label="Capital gain or (loss) (2) MARYLAND INCOME (LOSS)",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Capital gain or (loss). . . . . . . . . . . . . 7."),
                embedded("(2) MARYLAND INCOME"),
                embedded("(LOSS)"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Capital gain or (loss). . . . . . . . . . . . . 7."),
            embedded("(2) MARYLAND INCOME"),
            embedded("(LOSS)"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505.page_2.field_20",
    type="money",
    mode="user_entry",
)
def capital_gain_or_loss_non_maryland(context):
    amount = fact(
        context,
        "capital_gain_or_loss_non_maryland",
        type="money",
        label="Capital gain or (loss) (3) NON-MARYLAND INCOME (LOSS)",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Capital gain or (loss). . . . . . . . . . . . . 7."),
                embedded("(3) NON-MARYLAND"),
                embedded("INCOME (LOSS)"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Capital gain or (loss). . . . . . . . . . . . . 7."),
            embedded("(3) NON-MARYLAND"),
            embedded("INCOME (LOSS)"),
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505.page_2.field_21",
    type="money",
    mode="user_entry",
)
def other_gains_or_losses_federal(context):
    amount = fact(
        context,
        "other_gains_or_losses_federal",
        type="money",
        label="Other gains or (losses) (from federal Form 4797). (1) FEDERAL INCOME (LOSS)",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Other gains or (losses) (from federal Form 4797). . . . 8."),
                embedded("(1) FEDERAL INCOME"),
                embedded("(LOSS)"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Other gains or (losses) (from federal Form 4797). . . . 8."),
            embedded("(1) FEDERAL INCOME"),
            embedded("(LOSS)"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505.page_2.field_22",
    type="money",
    mode="user_entry",
)
def other_gains_or_losses_maryland(context):
    amount = fact(
        context,
        "other_gains_or_losses_maryland",
        type="money",
        label="Other gains or (losses) (from federal Form 4797). (2) MARYLAND INCOME (LOSS)",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Other gains or (losses) (from federal Form 4797). . . . 8."),
                embedded("(2) MARYLAND INCOME"),
                embedded("(LOSS)"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Other gains or (losses) (from federal Form 4797). . . . 8."),
            embedded("(2) MARYLAND INCOME"),
            embedded("(LOSS)"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505.page_2.field_23",
    type="money",
    mode="user_entry",
)
def other_gains_or_losses_non_maryland(context):
    amount = fact(
        context,
        "other_gains_or_losses_non_maryland",
        type="money",
        label="Other gains or (losses) (from federal Form 4797). (3) NON-MARYLAND INCOME (LOSS)",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Other gains or (losses) (from federal Form 4797). . . . 8."),
                embedded("(3) NON-MARYLAND"),
                embedded("INCOME (LOSS)"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Other gains or (losses) (from federal Form 4797). . . . 8."),
            embedded("(3) NON-MARYLAND"),
            embedded("INCOME (LOSS)"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505.page_2.field_24",
    type="money",
    mode="user_entry",
)
def taxable_pensions_ira_annuities_federal(context):
    amount = fact(
        context,
        "taxable_pensions_ira_annuities_federal",
        type="money",
        label="Taxable amount of pensions, IRA distributions, and annuities. (1) FEDERAL INCOME (LOSS)",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Taxable amount of pensions, IRA distributions,"),
                embedded("and annuities. . . . . . . . . . . . . . . . . 9."),
                embedded("(1) FEDERAL INCOME"),
                embedded("(LOSS)"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Taxable amount of pensions, IRA distributions,"),
            embedded("and annuities. . . . . . . . . . . . . . . . . 9."),
            embedded("(1) FEDERAL INCOME"),
            embedded("(LOSS)"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505.page_2.field_25",
    type="money",
    mode="user_entry",
)
def taxable_pensions_ira_annuities_non_maryland(context):
    amount = fact(
        context,
        "taxable_pensions_ira_annuities_non_maryland",
        type="money",
        label="Taxable amount of pensions, IRA distributions, and annuities. (3) NON-MARYLAND INCOME (LOSS)",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Taxable amount of pensions, IRA distributions,"),
                embedded("and annuities. . . . . . . . . . . . . . . . . 9."),
                embedded("(3) NON-MARYLAND"),
                embedded("INCOME (LOSS)"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Taxable amount of pensions, IRA distributions,"),
            embedded("and annuities. . . . . . . . . . . . . . . . . 9."),
            embedded("(3) NON-MARYLAND"),
            embedded("INCOME (LOSS)"),
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505.page_2.field_26",
    type="money",
    mode="user_entry",
)
def rents_royalties_partnerships_estates_trusts_federal(context):
    amount = fact(
        context,
        "rents_royalties_partnerships_estates_trusts_federal",
        type="money",
        label="Rents, royalties, partnerships, estates, trusts, etc. (Circle appropriate item.).. (1) FEDERAL INCOME (LOSS)",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("10. Rents, royalties, partnerships, estates, trusts, etc."),
                embedded("(Circle appropriate item.).. . . . . . . . . . . . 10."),
                embedded("(1) FEDERAL INCOME"),
                embedded("(LOSS)"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("10. Rents, royalties, partnerships, estates, trusts, etc."),
            embedded("(Circle appropriate item.).. . . . . . . . . . . . 10."),
            embedded("(1) FEDERAL INCOME"),
            embedded("(LOSS)"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505.page_2.field_27",
    type="money",
    mode="user_entry",
)
def rents_royalties_partnerships_estates_trusts_maryland(context):
    amount = fact(
        context,
        "rents_royalties_partnerships_estates_trusts_maryland",
        type="money",
        label="Rents, royalties, partnerships, estates, trusts, etc. (Circle appropriate item.).. (2) MARYLAND INCOME (LOSS)",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("10. Rents, royalties, partnerships, estates, trusts, etc."),
                embedded("(Circle appropriate item.).. . . . . . . . . . . . 10."),
                embedded("(2) MARYLAND INCOME"),
                embedded("(LOSS)"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("10. Rents, royalties, partnerships, estates, trusts, etc."),
            embedded("(Circle appropriate item.).. . . . . . . . . . . . 10."),
            embedded("(2) MARYLAND INCOME"),
            embedded("(LOSS)"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505.page_2.field_28",
    type="money",
    mode="user_entry",
)
def rents_royalties_partnerships_estates_trusts_non_maryland(context):
    amount = fact(
        context,
        "rents_royalties_partnerships_estates_trusts_non_maryland",
        type="money",
        label="Rents, royalties, partnerships, estates, trusts, etc. (Circle appropriate item.).. (3) NON-MARYLAND INCOME (LOSS)",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("10. Rents, royalties, partnerships, estates, trusts, etc."),
                embedded("(Circle appropriate item.).. . . . . . . . . . . . 10."),
                embedded("(3) NON-MARYLAND"),
                embedded("INCOME (LOSS)"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("10. Rents, royalties, partnerships, estates, trusts, etc."),
            embedded("(Circle appropriate item.).. . . . . . . . . . . . 10."),
            embedded("(3) NON-MARYLAND"),
            embedded("INCOME (LOSS)"),
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505.page_2.field_29",
    type="money",
    mode="user_entry",
)
def farm_income_or_loss_federal(context):
    amount = fact(
        context,
        "farm_income_or_loss_federal",
        type="money",
        label="Farm income or (loss) (1) FEDERAL INCOME (LOSS)",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("11. Farm income or (loss) . . . . . . . . . . . . . 11."),
                embedded("(1) FEDERAL INCOME"),
                embedded("(LOSS)"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("11. Farm income or (loss) . . . . . . . . . . . . . 11."),
            embedded("(1) FEDERAL INCOME"),
            embedded("(LOSS)"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505.page_2.field_30",
    type="money",
    mode="user_entry",
)
def farm_income_or_loss_maryland(context):
    amount = fact(
        context,
        "farm_income_or_loss_maryland",
        type="money",
        label="Farm income or (loss) (2) MARYLAND INCOME (LOSS)",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("11. Farm income or (loss) . . . . . . . . . . . . . 11."),
                embedded("(2) MARYLAND INCOME"),
                embedded("(LOSS)"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("11. Farm income or (loss) . . . . . . . . . . . . . 11."),
            embedded("(2) MARYLAND INCOME"),
            embedded("(LOSS)"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505.page_2.field_31",
    type="money",
    mode="user_entry",
)
def farm_income_or_loss_non_maryland(context):
    amount = fact(
        context,
        "farm_income_or_loss_non_maryland",
        type="money",
        label="Farm income or (loss) (3) NON-MARYLAND INCOME (LOSS)",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("11. Farm income or (loss) . . . . . . . . . . . . . 11."),
                embedded("(3) NON-MARYLAND"),
                embedded("INCOME (LOSS)"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("11. Farm income or (loss) . . . . . . . . . . . . . 11."),
            embedded("(3) NON-MARYLAND"),
            embedded("INCOME (LOSS)"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505.page_2.field_32",
    type="money",
    mode="user_entry",
)
def unemployment_compensation_federal(context):
    amount = fact(
        context,
        "unemployment_compensation_federal",
        type="money",
        label="Unemployment compensation (insurance) (1) FEDERAL INCOME (LOSS)",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("12. Unemployment compensation (insurance) . . . . . . 12."),
                embedded("(1) FEDERAL INCOME"),
                embedded("(LOSS)"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("12. Unemployment compensation (insurance) . . . . . . 12."),
            embedded("(1) FEDERAL INCOME"),
            embedded("(LOSS)"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505.page_2.field_33",
    type="money",
    mode="user_entry",
)
def unemployment_compensation_non_maryland(context):
    amount = fact(
        context,
        "unemployment_compensation_non_maryland",
        type="money",
        label="Unemployment compensation (insurance) (3) NON-MARYLAND INCOME (LOSS)",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("12. Unemployment compensation (insurance) . . . . . . 12."),
                embedded("(3) NON-MARYLAND"),
                embedded("INCOME (LOSS)"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("12. Unemployment compensation (insurance) . . . . . . 12."),
            embedded("(3) NON-MARYLAND"),
            embedded("INCOME (LOSS)"),
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505.page_2.field_34",
    type="money",
    mode="user_entry",
)
def taxable_social_security_railroad_benefits_federal(context):
    amount = fact(
        context,
        "taxable_social_security_railroad_benefits",
        type="money",
        label="Taxable amount of Social Security and Tier I, II and supplemental benefits. (1) FEDERAL INCOME (LOSS)",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("13. Taxable amount of Social Security and"),
                embedded("Tier I, II and supplemental benefits. . . . . . . . 13."),
                embedded("(1) FEDERAL INCOME"),
                embedded("(LOSS)"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("13. Taxable amount of Social Security and"),
            embedded("Tier I, II and supplemental benefits. . . . . . . . 13."),
            embedded("(1) FEDERAL INCOME"),
            embedded("(LOSS)"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505.page_2.field_35",
    type="money",
    mode="user_entry",
)
def taxable_social_security_railroad_benefits_non_maryland(context):
    amount = fact(
        context,
        "taxable_social_security_railroad_benefits_non_maryland",
        type="money",
        label="Taxable amount of Social Security and Tier I, II and supplemental benefits. (3) NON-MARYLAND INCOME (LOSS)",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("13. Taxable amount of Social Security and"),
                embedded("Tier I, II and supplemental benefits. . . . . . . . 13."),
                embedded("(3) NON-MARYLAND"),
                embedded("INCOME (LOSS)"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("13. Taxable amount of Social Security and"),
            embedded("Tier I, II and supplemental benefits. . . . . . . . 13."),
            embedded("(3) NON-MARYLAND"),
            embedded("INCOME (LOSS)"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505.page_2.field_36",
    type="money",
    mode="user_entry",
)
def other_income_federal(context):
    amount = fact(
        context,
        "other_income_federal",
        type="money",
        label="Other income (including lottery or other gambling winnings) (1) FEDERAL INCOME (LOSS)",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("14. Other income (including lottery or other gambling"),
                embedded("winnings) . . . . . . . . . . . . . . . . . . 14."),
                embedded("(1) FEDERAL INCOME"),
                embedded("(LOSS)"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("14. Other income (including lottery or other gambling"),
            embedded("winnings) . . . . . . . . . . . . . . . . . . 14."),
            embedded("(1) FEDERAL INCOME"),
            embedded("(LOSS)"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505.page_2.field_37",
    type="money",
    mode="user_entry",
)
def other_income_maryland(context):
    amount = fact(
        context,
        "other_income_maryland",
        type="money",
        label="Other income (including lottery or other gambling winnings) (2) MARYLAND INCOME (LOSS)",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("14. Other income (including lottery or other gambling"),
                embedded("winnings) . . . . . . . . . . . . . . . . . . 14."),
                embedded("(2) MARYLAND INCOME"),
                embedded("(LOSS)"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("14. Other income (including lottery or other gambling"),
            embedded("winnings) . . . . . . . . . . . . . . . . . . 14."),
            embedded("(2) MARYLAND INCOME"),
            embedded("(LOSS)"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505.page_2.field_38",
    type="money",
    mode="user_entry",
)
def other_income_non_maryland(context):
    amount = fact(
        context,
        "other_income_non_maryland",
        type="money",
        label="Other income (including lottery or other gambling winnings) (3) NON-MARYLAND INCOME (LOSS)",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("14. Other income (including lottery or other gambling"),
                embedded("winnings) . . . . . . . . . . . . . . . . . . 14."),
                embedded("(3) NON-MARYLAND"),
                embedded("INCOME (LOSS)"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("14. Other income (including lottery or other gambling"),
            embedded("winnings) . . . . . . . . . . . . . . . . . . 14."),
            embedded("(3) NON-MARYLAND"),
            embedded("INCOME (LOSS)"),
        ],
    )

@field_rule(target='md.source_documents.2025_form_505.page_2.field_39', type='money', mode='calculated', provides='total_income_federal')
def total_income_federal(context):
    raw_1 = field(context, 'md.source_documents.2025_form_505.page_2.field_1', type='money')
    raw_2 = field(context, 'md.source_documents.2025_form_505.page_2.field_4', type='money')
    raw_3 = field(context, 'md.source_documents.2025_form_505.page_2.field_7', type='money')
    raw_4 = field(context, 'md.source_documents.2025_form_505.page_2.field_10', type='money')
    raw_5 = field(context, 'md.source_documents.2025_form_505.page_2.field_12', type='money')
    raw_6 = field(context, 'md.source_documents.2025_form_505.page_2.field_15', type='money')
    raw_7 = field(context, 'md.source_documents.2025_form_505.page_2.field_18', type='money')
    raw_8 = field(context, 'md.source_documents.2025_form_505.page_2.field_21', type='money')
    raw_9 = field(context, 'md.source_documents.2025_form_505.page_2.field_24', type='money')
    raw_10 = field(context, 'md.source_documents.2025_form_505.page_2.field_26', type='money')
    raw_11 = field(context, 'md.source_documents.2025_form_505.page_2.field_29', type='money')
    raw_12 = field(context, 'md.source_documents.2025_form_505.page_2.field_32', type='money')
    raw_13 = field(context, 'md.source_documents.2025_form_505.page_2.field_34', type='money')
    raw_14 = field(context, 'md.source_documents.2025_form_505.page_2.field_36', type='money')
    evidence_text = [embedded('15. Total income (Add Lines 1 through 14.). . . . . . . 15.'), embedded('(1) FEDERAL INCOME'), embedded('(LOSS)')]
    if raw_1 is None and raw_2 is None and (raw_3 is None) and (raw_4 is None) and (raw_5 is None) and (raw_6 is None) and (raw_7 is None) and (raw_8 is None) and (raw_9 is None) and (raw_10 is None) and (raw_11 is None) and (raw_12 is None) and (raw_13 is None) and (raw_14 is None):
        return no_value(evidence=[embedded('15. Total income (Add Lines 1 through 14.). . . . . . . 15.'), embedded('(1) FEDERAL INCOME'), embedded('(LOSS)')])
    amt_1 = field(context, 'md.source_documents.2025_form_505.page_2.field_1', type='money', blank='zero')
    amt_2 = field(context, 'md.source_documents.2025_form_505.page_2.field_4', type='money', blank='zero')
    amt_3 = field(context, 'md.source_documents.2025_form_505.page_2.field_7', type='money', blank='zero')
    amt_4 = field(context, 'md.source_documents.2025_form_505.page_2.field_10', type='money', blank='zero')
    amt_5 = field(context, 'md.source_documents.2025_form_505.page_2.field_12', type='money', blank='zero')
    amt_6 = field(context, 'md.source_documents.2025_form_505.page_2.field_15', type='money', blank='zero')
    amt_7 = field(context, 'md.source_documents.2025_form_505.page_2.field_18', type='money', blank='zero')
    amt_8 = field(context, 'md.source_documents.2025_form_505.page_2.field_21', type='money', blank='zero')
    amt_9 = field(context, 'md.source_documents.2025_form_505.page_2.field_24', type='money', blank='zero')
    amt_10 = field(context, 'md.source_documents.2025_form_505.page_2.field_26', type='money', blank='zero')
    amt_11 = field(context, 'md.source_documents.2025_form_505.page_2.field_29', type='money', blank='zero')
    amt_12 = field(context, 'md.source_documents.2025_form_505.page_2.field_32', type='money', blank='zero')
    amt_13 = field(context, 'md.source_documents.2025_form_505.page_2.field_34', type='money', blank='zero')
    amt_14 = field(context, 'md.source_documents.2025_form_505.page_2.field_36', type='money', blank='zero')
    total = amt_1 + amt_2 + amt_3 + amt_4 + amt_5 + amt_6 + amt_7 + amt_8 + amt_9 + amt_10 + amt_11 + amt_12 + amt_13 + amt_14
    return value(total, evidence=[embedded('15. Total income (Add Lines 1 through 14.). . . . . . . 15.'), embedded('(1) FEDERAL INCOME'), embedded('(LOSS)')])

@field_rule(target='md.source_documents.2025_form_505.page_2.field_40', type='money', mode='calculated', provides='total_income_maryland')
def total_income_maryland(context):
    raw_1 = field(context, 'md.source_documents.2025_form_505.page_2.field_2', type='money')
    raw_2 = field(context, 'md.source_documents.2025_form_505.page_2.field_5', type='money')
    raw_3 = field(context, 'md.source_documents.2025_form_505.page_2.field_8', type='money')
    raw_5 = field(context, 'md.source_documents.2025_form_505.page_2.field_13', type='money')
    raw_6 = field(context, 'md.source_documents.2025_form_505.page_2.field_16', type='money')
    raw_7 = field(context, 'md.source_documents.2025_form_505.page_2.field_19', type='money')
    raw_8 = field(context, 'md.source_documents.2025_form_505.page_2.field_22', type='money')
    raw_10 = field(context, 'md.source_documents.2025_form_505.page_2.field_27', type='money')
    raw_11 = field(context, 'md.source_documents.2025_form_505.page_2.field_30', type='money')
    raw_14 = field(context, 'md.source_documents.2025_form_505.page_2.field_37', type='money')
    evidence_text = [embedded('15. Total income (Add Lines 1 through 14.). . . . . . . 15.'), embedded('(2) MARYLAND INCOME'), embedded('(LOSS)')]
    if raw_1 is None and (raw_2 is None) and (raw_3 is None) and (raw_5 is None) and (raw_6 is None) and (raw_7 is None) and (raw_8 is None) and (raw_10 is None) and (raw_11 is None) and (raw_14 is None):
        return no_value(evidence=[embedded('15. Total income (Add Lines 1 through 14.). . . . . . . 15.'), embedded('(2) MARYLAND INCOME'), embedded('(LOSS)')])
    amt_1 = field(context, 'md.source_documents.2025_form_505.page_2.field_2', type='money', blank='zero')
    amt_2 = field(context, 'md.source_documents.2025_form_505.page_2.field_5', type='money', blank='zero')
    amt_3 = field(context, 'md.source_documents.2025_form_505.page_2.field_8', type='money', blank='zero')
    amt_5 = field(context, 'md.source_documents.2025_form_505.page_2.field_13', type='money', blank='zero')
    amt_6 = field(context, 'md.source_documents.2025_form_505.page_2.field_16', type='money', blank='zero')
    amt_7 = field(context, 'md.source_documents.2025_form_505.page_2.field_19', type='money', blank='zero')
    amt_8 = field(context, 'md.source_documents.2025_form_505.page_2.field_22', type='money', blank='zero')
    amt_10 = field(context, 'md.source_documents.2025_form_505.page_2.field_27', type='money', blank='zero')
    amt_11 = field(context, 'md.source_documents.2025_form_505.page_2.field_30', type='money', blank='zero')
    amt_14 = field(context, 'md.source_documents.2025_form_505.page_2.field_37', type='money', blank='zero')
    total = amt_1 + amt_2 + amt_3 + amt_5 + amt_6 + amt_7 + amt_8 + amt_10 + amt_11 + amt_14
    return value(total, evidence=[embedded('15. Total income (Add Lines 1 through 14.). . . . . . . 15.'), embedded('(2) MARYLAND INCOME'), embedded('(LOSS)')])

@field_rule(target='md.source_documents.2025_form_505.page_2.field_41', type='money', mode='calculated', provides='total_income_non_maryland')
def total_income_non_maryland(context):
    federal_total = field(context, 'md.source_documents.2025_form_505.page_2.field_39', type='money')
    raw_1 = field(context, 'md.source_documents.2025_form_505.page_2.field_3', type='money')
    raw_2 = field(context, 'md.source_documents.2025_form_505.page_2.field_6', type='money')
    raw_3 = field(context, 'md.source_documents.2025_form_505.page_2.field_9', type='money')
    raw_4 = field(context, 'md.source_documents.2025_form_505.page_2.field_11', type='money')
    raw_5 = field(context, 'md.source_documents.2025_form_505.page_2.field_14', type='money')
    raw_6 = field(context, 'md.source_documents.2025_form_505.page_2.field_17', type='money')
    raw_7 = field(context, 'md.source_documents.2025_form_505.page_2.field_20', type='money')
    raw_8 = field(context, 'md.source_documents.2025_form_505.page_2.field_23', type='money')
    raw_9 = field(context, 'md.source_documents.2025_form_505.page_2.field_25', type='money')
    raw_10 = field(context, 'md.source_documents.2025_form_505.page_2.field_28', type='money')
    raw_11 = field(context, 'md.source_documents.2025_form_505.page_2.field_31', type='money')
    raw_12 = field(context, 'md.source_documents.2025_form_505.page_2.field_33', type='money')
    raw_13 = field(context, 'md.source_documents.2025_form_505.page_2.field_35', type='money')
    raw_14 = field(context, 'md.source_documents.2025_form_505.page_2.field_38', type='money')
    evidence_text = [embedded('15. Total income (Add Lines 1 through 14.). . . . . . . 15.'), embedded('(3) NON-MARYLAND'), embedded('INCOME (LOSS)')]
    if federal_total is None and raw_1 is None and (raw_2 is None) and (raw_3 is None) and (raw_4 is None) and (raw_5 is None) and (raw_6 is None) and (raw_7 is None) and (raw_8 is None) and (raw_9 is None) and (raw_10 is None) and (raw_11 is None) and (raw_12 is None) and (raw_13 is None) and (raw_14 is None):
        return no_value(evidence=[embedded('15. Total income (Add Lines 1 through 14.). . . . . . . 15.'), embedded('(3) NON-MARYLAND'), embedded('INCOME (LOSS)')])
    amt_1 = field(context, 'md.source_documents.2025_form_505.page_2.field_3', type='money', blank='zero')
    amt_2 = field(context, 'md.source_documents.2025_form_505.page_2.field_6', type='money', blank='zero')
    amt_3 = field(context, 'md.source_documents.2025_form_505.page_2.field_9', type='money', blank='zero')
    amt_4 = field(context, 'md.source_documents.2025_form_505.page_2.field_11', type='money', blank='zero')
    amt_5 = field(context, 'md.source_documents.2025_form_505.page_2.field_14', type='money', blank='zero')
    amt_6 = field(context, 'md.source_documents.2025_form_505.page_2.field_17', type='money', blank='zero')
    amt_7 = field(context, 'md.source_documents.2025_form_505.page_2.field_20', type='money', blank='zero')
    amt_8 = field(context, 'md.source_documents.2025_form_505.page_2.field_23', type='money', blank='zero')
    amt_9 = field(context, 'md.source_documents.2025_form_505.page_2.field_25', type='money', blank='zero')
    amt_10 = field(context, 'md.source_documents.2025_form_505.page_2.field_28', type='money', blank='zero')
    amt_11 = field(context, 'md.source_documents.2025_form_505.page_2.field_31', type='money', blank='zero')
    amt_12 = field(context, 'md.source_documents.2025_form_505.page_2.field_33', type='money', blank='zero')
    amt_13 = field(context, 'md.source_documents.2025_form_505.page_2.field_35', type='money', blank='zero')
    amt_14 = field(context, 'md.source_documents.2025_form_505.page_2.field_38', type='money', blank='zero')
    total = amt_1 + amt_2 + amt_3 + amt_4 + amt_5 + amt_6 + amt_7 + amt_8 + amt_9 + amt_10 + amt_11 + amt_12 + amt_13 + amt_14
    return value(total, evidence=[embedded('15. Total income (Add Lines 1 through 14.). . . . . . . 15.'), embedded('(3) NON-MARYLAND'), embedded('INCOME (LOSS)')])

@field_rule(
    target="md.source_documents.2025_form_505.page_2.field_42",
    type="money",
    mode="user_entry",
)
def total_adjustments_to_income_federal(context):
    amount = fact(
        context,
        "total_adjustments_to_income_federal",
        type="money",
        label="Total adjustments to income from federal return (IRA, alimony, etc.). (1) FEDERAL INCOME (LOSS)",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("16. Total adjustments to income from federal return"),
                embedded("(IRA, alimony, etc.). . . . . . . . . . . . . . 16."),
                embedded("(1) FEDERAL INCOME"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("16. Total adjustments to income from federal return"),
            embedded("(IRA, alimony, etc.). . . . . . . . . . . . . . 16."),
            embedded("(1) FEDERAL INCOME"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505.page_2.field_43",
    type="money",
    mode="user_entry",
)
def total_adjustments_to_income_maryland(context):
    amount = fact(
        context,
        "total_adjustments_to_income_maryland",
        type="money",
        label="Total adjustments to income from federal return (IRA, alimony, etc.). (2) MARYLAND INCOME (LOSS)",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("16. Total adjustments to income from federal return"),
                embedded("(IRA, alimony, etc.). . . . . . . . . . . . . . 16."),
                embedded("(2) MARYLAND INCOME"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("16. Total adjustments to income from federal return"),
            embedded("(IRA, alimony, etc.). . . . . . . . . . . . . . 16."),
            embedded("(2) MARYLAND INCOME"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505.page_2.field_44",
    type="money",
    mode="user_entry",
)
def total_adjustments_to_income_non_maryland(context):
    amount = fact(
        context,
        "total_adjustments_to_income_non_maryland",
        type="money",
        label="Total adjustments to income from federal return (IRA, alimony, etc.). (3) NON-MARYLAND INCOME (LOSS)",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("16. Total adjustments to income from federal return"),
                embedded("(IRA, alimony, etc.). . . . . . . . . . . . . . 16."),
                embedded("(3) NON-MARYLAND"),
                embedded("INCOME (LOSS)"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("16. Total adjustments to income from federal return"),
            embedded("(IRA, alimony, etc.). . . . . . . . . . . . . . 16."),
            embedded("(3) NON-MARYLAND"),
            embedded("INCOME (LOSS)"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505.page_2.field_45",
    type="text",
    mode="copied",
)
def page_2_primary_name(context):
    name = fact(
        context,
        "primary_name",
        type="text",
        label="Name",
    )
    if name is None:
        return no_value(evidence=[embedded("Name")])
    return value(name, evidence=[embedded("Name")])


@field_rule(
    target="md.source_documents.2025_form_505.page_2.field_46",
    type="text",
    mode="copied",
)
def page_2_primary_ssn(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="SSN",
    )
    if ssn is None:
        return no_value(evidence=[embedded("SSN")])
    return value(ssn, evidence=[embedded("SSN")])

@field_rule(target='md.source_documents.2025_form_505.page_2.field_47', type='money', mode='calculated', provides='adjusted_gross_income_federal')
def adjusted_gross_income_federal(context):
    raw_15 = field(context, 'md.source_documents.2025_form_505.page_2.field_39', type='money')
    raw_16 = field(context, 'md.source_documents.2025_form_505.page_2.field_42', type='money')
    evidence_text = [embedded('17. Adjusted gross income (Subtract Line 16 from Line 15.). 17.'), embedded('(1) FEDERAL INCOME'), embedded('(LOSS)')]
    if raw_15 is None and raw_16 is None:
        return no_value(evidence=[embedded('17. Adjusted gross income (Subtract Line 16 from Line 15.). 17.'), embedded('(1) FEDERAL INCOME'), embedded('(LOSS)')])
    amt_15 = field(context, 'md.source_documents.2025_form_505.page_2.field_39', type='money', blank='zero')
    amt_16 = field(context, 'md.source_documents.2025_form_505.page_2.field_42', type='money', blank='zero')
    return value(amt_15 - amt_16, evidence=[embedded('17. Adjusted gross income (Subtract Line 16 from Line 15.). 17.'), embedded('(1) FEDERAL INCOME'), embedded('(LOSS)')])

@field_rule(target='md.source_documents.2025_form_505.page_2.field_48', type='money', mode='calculated', provides='adjusted_gross_income_maryland')
def adjusted_gross_income_maryland(context):
    raw_15 = field(context, 'md.source_documents.2025_form_505.page_2.field_40', type='money')
    raw_16 = field(context, 'md.source_documents.2025_form_505.page_2.field_43', type='money')
    evidence_text = [embedded('17. Adjusted gross income (Subtract Line 16 from Line 15.). 17.'), embedded('(2) MARYLAND INCOME'), embedded('(LOSS)')]
    if raw_15 is None and raw_16 is None:
        return no_value(evidence=[embedded('17. Adjusted gross income (Subtract Line 16 from Line 15.). 17.'), embedded('(2) MARYLAND INCOME'), embedded('(LOSS)')])
    amt_15 = field(context, 'md.source_documents.2025_form_505.page_2.field_40', type='money', blank='zero')
    amt_16 = field(context, 'md.source_documents.2025_form_505.page_2.field_43', type='money', blank='zero')
    return value(amt_15 - amt_16, evidence=[embedded('17. Adjusted gross income (Subtract Line 16 from Line 15.). 17.'), embedded('(2) MARYLAND INCOME'), embedded('(LOSS)')])

@field_rule(target='md.source_documents.2025_form_505.page_2.field_49', type='money', mode='calculated', provides='adjusted_gross_income_non_maryland')
def adjusted_gross_income_non_maryland(context):
    withheld_in_error = field(context, 'md.source_documents.2025_form_505.page_1.field_41', type='boolean')
    raw_15 = field(context, 'md.source_documents.2025_form_505.page_2.field_41', type='money')
    raw_16 = field(context, 'md.source_documents.2025_form_505.page_2.field_44', type='money')
    evidence_text = [embedded('17. Adjusted gross income (Subtract Line 16 from Line 15.). 17.'), embedded('(3) NON-MARYLAND'), embedded('INCOME (LOSS)')]
    if withheld_in_error and raw_15 is None and (raw_16 is None):
        fagi = field(context, 'md.source_documents.2025_form_505.page_2.field_47', type='money')
        if fagi is not None:
            return value(fagi, evidence=[instruction('md.source_documents.2025_nonresident_booklet.section_0018', 'Enter your federal adjusted gross income on Line 17 in both columns 1 and 3 and Line 24.'), embedded('17. Adjusted gross income (Subtract Line 16 from Line 15.). 17.'), embedded('(3) NON-MARYLAND'), embedded('INCOME (LOSS)')])
    if raw_15 is None and raw_16 is None:
        return no_value(evidence=[embedded('17. Adjusted gross income (Subtract Line 16 from Line 15.). 17.'), embedded('(3) NON-MARYLAND'), embedded('INCOME (LOSS)')])
    amt_15 = field(context, 'md.source_documents.2025_form_505.page_2.field_41', type='money', blank='zero')
    amt_16 = field(context, 'md.source_documents.2025_form_505.page_2.field_44', type='money', blank='zero')
    return value(amt_15 - amt_16, evidence=[embedded('17. Adjusted gross income (Subtract Line 16 from Line 15.). 17.'), embedded('(3) NON-MARYLAND'), embedded('INCOME (LOSS)')])

@field_rule(target='md.source_documents.2025_form_505.page_2.field_50', type='money', mode='user_entry')
def non_maryland_loss_and_adjustments(context):
    loss_and_adjustments = fact(context, 'non_maryland_loss_and_adjustments', type='money', label='Non-Maryland loss and adjustments')
    if loss_and_adjustments is None:
        return no_value(evidence=[embedded('18. Non-Maryland loss and adjustments . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 18.')])
    return value(loss_and_adjustments, evidence=[embedded('18. Non-Maryland loss and adjustments . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 18.')])

@field_rule(
    target="md.source_documents.2025_form_505.page_2.field_51",
    type="text",
    mode="user_entry",
)
def other_additions_code_1(context):
    code = fact(
        context,
        "other_additions_code.code_1",
        type="text",
        label="Other additions code 1",
    )
    if code is None:
        return no_value(
            evidence=[embedded("19. Other (Enter code letter(s) from Instruction 12.)")]
        )
    return value(
        code,
        evidence=[embedded("19. Other (Enter code letter(s) from Instruction 12.)")],
    )


@field_rule(
    target="md.source_documents.2025_form_505.page_2.field_52",
    type="text",
    mode="user_entry",
)
def other_additions_code_2(context):
    code = fact(
        context,
        "other_additions_code.code_2",
        type="text",
        label="Other additions code 2",
    )
    if code is None:
        return no_value(
            evidence=[embedded("19. Other (Enter code letter(s) from Instruction 12.)")]
        )
    return value(
        code,
        evidence=[embedded("19. Other (Enter code letter(s) from Instruction 12.)")],
    )


@field_rule(
    target="md.source_documents.2025_form_505.page_2.field_53",
    type="text",
    mode="user_entry",
)
def other_additions_code_3(context):
    code = fact(
        context,
        "other_additions_code.code_3",
        type="text",
        label="Other additions code 3",
    )
    if code is None:
        return no_value(
            evidence=[embedded("19. Other (Enter code letter(s) from Instruction 12.)")]
        )
    return value(
        code,
        evidence=[embedded("19. Other (Enter code letter(s) from Instruction 12.)")],
    )


@field_rule(
    target="md.source_documents.2025_form_505.page_2.field_54",
    type="text",
    mode="user_entry",
)
def other_additions_code_4(context):
    code = fact(
        context,
        "other_additions_code.code_4",
        type="text",
        label="Other additions code 4",
    )
    if code is None:
        return no_value(
            evidence=[embedded("19. Other (Enter code letter(s) from Instruction 12.)")]
        )
    return value(
        code,
        evidence=[embedded("19. Other (Enter code letter(s) from Instruction 12.)")],
    )


@field_rule(
    target="md.source_documents.2025_form_505.page_2.field_55",
    type="money",
    mode="user_entry",
)
def other_additions_amount(context):
    amount = fact(
        context,
        "other_additions_amount",
        type="money",
        label="Other additions amount",
    )
    if amount is None:
        return no_value(
            evidence=[embedded("19. Other (Enter code letter(s) from Instruction 12.)")]
        )
    return value(
        amount,
        evidence=[embedded("19. Other (Enter code letter(s) from Instruction 12.)")],
    )

@field_rule(target='md.source_documents.2025_form_505.page_2.field_56', type='money', mode='calculated', provides='nonresident_total_additions')
def nonresident_total_additions(context):
    raw_18 = field(context, 'md.source_documents.2025_form_505.page_2.field_50', type='money')
    raw_19 = field(context, 'md.source_documents.2025_form_505.page_2.field_55', type='money')
    evidence_text = [embedded('20. Total additions (Add Lines 18 and 19. See instructions.)'), instruction('md.source_documents.2025_nonresident_booklet.section_0029', 'Line 20. TOTAL ADDITIONS. Add Lines 18 and 19.')]
    if raw_18 is None and raw_19 is None:
        return no_value(evidence=[embedded('20. Total additions (Add Lines 18 and 19. See instructions.)'), instruction('md.source_documents.2025_nonresident_booklet.section_0029', 'Line 20. TOTAL ADDITIONS. Add Lines 18 and 19.')])
    amt_18 = field(context, 'md.source_documents.2025_form_505.page_2.field_50', type='money', blank='zero')
    amt_19 = field(context, 'md.source_documents.2025_form_505.page_2.field_55', type='money', blank='zero')
    return value(amt_18 + amt_19, evidence=[embedded('20. Total additions (Add Lines 18 and 19. See instructions.)'), instruction('md.source_documents.2025_nonresident_booklet.section_0029', 'Line 20. TOTAL ADDITIONS. Add Lines 18 and 19.')])

@field_rule(target='md.source_documents.2025_form_505.page_2.field_57', type='money', mode='calculated', provides='total_federal_agi_and_maryland_additions')
def total_federal_agi_and_maryland_additions(context):
    fagi = field(context, 'md.source_documents.2025_form_505.page_2.field_47', type='money')
    evidence_text = [embedded('21. Total federal adjusted gross income and Maryland additions (Add Lines 17 (Column 1) and 20.)')]
    if fagi is None:
        return no_value(evidence=[embedded('21. Total federal adjusted gross income and Maryland additions (Add Lines 17 (Column 1) and 20.)')])
    additions = field(context, 'md.source_documents.2025_form_505.page_2.field_56', type='money', blank='zero')
    return value(fagi + additions, evidence=[embedded('21. Total federal adjusted gross income and Maryland additions (Add Lines 17 (Column 1) and 20.)')])

@field_rule(target='md.source_documents.2025_form_505.page_2.field_58', type='money', mode='user_entry')
def taxable_military_income_nonresident(context):
    amount = fact(context, 'taxable_military_income_nonresident', type='money', label='Taxable Military Income of Nonresident.')
    evidence_text = [embedded('22. Taxable Military Income of Nonresident.'), instruction('md.source_documents.2025_nonresident_booklet.section_0030', 'Line 22. TAXABLE MILITARY INCOME OF NONRESIDENT.\nEnter the amount of military pay included in your federal\nadjusted gross income that you received while in the active\nservice of any branch of the armed forces of the United States.')]
    if amount is None:
        return no_value(evidence=[embedded('22. Taxable Military Income of Nonresident.'), instruction('md.source_documents.2025_nonresident_booklet.section_0030', 'Line 22. TAXABLE MILITARY INCOME OF NONRESIDENT.\nEnter the amount of military pay included in your federal\nadjusted gross income that you received while in the active\nservice of any branch of the armed forces of the United States.')])
    return value(amount, evidence=[embedded('22. Taxable Military Income of Nonresident.'), instruction('md.source_documents.2025_nonresident_booklet.section_0030', 'Line 22. TAXABLE MILITARY INCOME OF NONRESIDENT.\nEnter the amount of military pay included in your federal\nadjusted gross income that you received while in the active\nservice of any branch of the armed forces of the United States.')])

@field_rule(
    target="md.source_documents.2025_form_505.page_2.field_59",
    type="text",
    mode="user_entry",
)
def other_subtractions_code_1(context):
    code = fact(
        context,
        "other_subtractions_code_1",
        type="text",
        label="Other subtractions code 1",
    )
    if code is None:
        return no_value(
            evidence=[embedded("23. Other (Enter code letter(s) from Instruction 13.).")]
        )
    return value(
        code,
        evidence=[embedded("23. Other (Enter code letter(s) from Instruction 13.).")],
    )


@field_rule(
    target="md.source_documents.2025_form_505.page_2.field_60",
    type="text",
    mode="user_entry",
)
def other_subtractions_code_2(context):
    code = fact(
        context,
        "other_subtractions_code_2",
        type="text",
        label="Other subtractions code 2",
    )
    if code is None:
        return no_value(
            evidence=[embedded("23. Other (Enter code letter(s) from Instruction 13.).")]
        )
    return value(
        code,
        evidence=[embedded("23. Other (Enter code letter(s) from Instruction 13.).")],
    )


@field_rule(
    target="md.source_documents.2025_form_505.page_2.field_61",
    type="text",
    mode="user_entry",
)
def other_subtractions_code_3(context):
    code = fact(
        context,
        "other_subtractions_code_3",
        type="text",
        label="Other subtractions code 3",
    )
    if code is None:
        return no_value(
            evidence=[embedded("23. Other (Enter code letter(s) from Instruction 13.).")]
        )
    return value(
        code,
        evidence=[embedded("23. Other (Enter code letter(s) from Instruction 13.).")],
    )


@field_rule(
    target="md.source_documents.2025_form_505.page_2.field_62",
    type="text",
    mode="user_entry",
)
def other_subtractions_code_4(context):
    code = fact(
        context,
        "other_subtractions_code_4",
        type="text",
        label="Other subtractions code 4",
    )
    if code is None:
        return no_value(
            evidence=[embedded("23. Other (Enter code letter(s) from Instruction 13.).")]
        )
    return value(
        code,
        evidence=[embedded("23. Other (Enter code letter(s) from Instruction 13.).")],
    )


@field_rule(
    target="md.source_documents.2025_form_505.page_2.field_63",
    type="money",
    mode="user_entry",
)
def other_subtractions_amount(context):
    su_amount = semantic_value(context, "subtractions.total_subtractions", type="money")
    if su_amount is not None:
        return value(
            su_amount,
            evidence=[
                embedded("23. Other (Enter code letter(s) from Instruction 13.)."),
                instruction(
                    "md.source_documents.2025_nonresident_booklet.section_0030",
                    "Enter the sum of all\napplicable subtractions from Form 505SU on Line 23 of Form\n505",
                ),
            ],
        )
    amount = fact(
        context,
        "other_subtractions_amount",
        type="money",
        label="Other subtractions amount",
    )
    if amount is None:
        return no_value(
            evidence=[embedded("23. Other (Enter code letter(s) from Instruction 13.).")]
        )
    return value(
        amount,
        evidence=[embedded("23. Other (Enter code letter(s) from Instruction 13.).")],
    )

@field_rule(target='md.source_documents.2025_form_505.page_2.field_64', type='money', mode='calculated', provides='nonresident_total_subtractions')
def nonresident_total_subtractions(context):
    raw_22 = field(context, 'md.source_documents.2025_form_505.page_2.field_58', type='money')
    raw_23 = field(context, 'md.source_documents.2025_form_505.page_2.field_63', type='money')
    evidence_text = [embedded('24. Total subtractions (Add Lines 22 and 23. See instructions.).'), instruction('md.source_documents.2025_nonresident_booklet.section_0032', 'Line 24. TOTAL SUBTRACTIONS. Add Lines 22 and 23.')]
    if raw_22 is None and raw_23 is None:
        return no_value(evidence=[embedded('24. Total subtractions (Add Lines 22 and 23. See instructions.).'), instruction('md.source_documents.2025_nonresident_booklet.section_0032', 'Line 24. TOTAL SUBTRACTIONS. Add Lines 22 and 23.')])
    amt_22 = field(context, 'md.source_documents.2025_form_505.page_2.field_58', type='money', blank='zero')
    amt_23 = field(context, 'md.source_documents.2025_form_505.page_2.field_63', type='money', blank='zero')
    return value(amt_22 + amt_23, evidence=[embedded('24. Total subtractions (Add Lines 22 and 23. See instructions.).'), instruction('md.source_documents.2025_nonresident_booklet.section_0032', 'Line 24. TOTAL SUBTRACTIONS. Add Lines 22 and 23.')])

@field_rule(target='md.source_documents.2025_form_505.page_2.field_65', type='money', mode='calculated', provides='maryland_agi_before_subtraction_of_non_maryland_income')
def maryland_agi_before_subtraction_of_non_maryland_income(context):
    line_21 = field(context, 'md.source_documents.2025_form_505.page_2.field_57', type='money')
    evidence_text = [embedded('25. Maryland adjusted gross income before subtraction of non-Maryland income. (Subtract Line 24 from Line 21.).')]
    if line_21 is None:
        return no_value(evidence=[embedded('25. Maryland adjusted gross income before subtraction of non-Maryland income. (Subtract Line 24 from Line 21.).')])
    line_24 = field(context, 'md.source_documents.2025_form_505.page_2.field_64', type='money', blank='zero')
    return value(line_21 - line_24, evidence=[embedded('25. Maryland adjusted gross income before subtraction of non-Maryland income. (Subtract Line 24 from Line 21.).')])

@field_rule(target='md.source_documents.2025_form_505.page_2.field_66', type='choice', mode='choice')
def deduction_method_standard(context):
    method = choice(context, 'deduction_method', label='Deduction method', options={'standard': 'Standard deduction method', 'itemized': 'Itemized deduction method'})
    evidence_text = embedded('26. a. STANDARD\u2008DEDUCTION\u2008METHOD (Enter amount on Line 26a.)')
    if method == 'standard':
        return value('standard', evidence=[evidence_text])
    return no_value(evidence=[evidence_text])

@field_rule(target='md.source_documents.2025_form_505.page_2.field_67', type='money', mode='calculated', provides='standard_deduction_amount')
def standard_deduction_amount(context):
    is_standard = field(context, 'md.source_documents.2025_form_505.page_2.field_66', type='choice')
    is_itemized = field(context, 'md.source_documents.2025_form_505.page_2.field_68', type='choice')
    evidence_calc = instruction('md.source_documents.2025_nonresident_booklet.section_0034', 'If your filing status is single, dependent, or\nmarried filing separately, your standard deduction amount\nis $3,350. If your filing status is married filing jointly, head\nof household, or qualifying surviving spouse, your standard\ndeduction amount is $6,700. Write the amount on Line 26a of\nForm 505.')
    evidence_text = [embedded('26a.'), embedded('26. a. STANDARD\u2008DEDUCTION\u2008METHOD (Enter amount on Line 26a.)'), evidence_calc]
    if is_itemized == 'itemized' or is_standard is None:
        return no_value(evidence=[embedded('26a.'), embedded('26. a. STANDARD\u2008DEDUCTION\u2008METHOD (Enter amount on Line 26a.)'), evidence_calc])
    status = None
    if field(context, 'md.source_documents.2025_form_505.page_1.field_21', type='choice') is not None:
        status = 'single'
    elif field(context, 'md.source_documents.2025_form_505.page_1.field_22', type='choice') is not None:
        status = 'married_filing_jointly'
    elif field(context, 'md.source_documents.2025_form_505.page_1.field_23', type='choice') is not None:
        status = 'married_filing_separately'
    elif field(context, 'md.source_documents.2025_form_505.page_1.field_25', type='choice') is not None:
        status = 'head_of_household'
    elif field(context, 'md.source_documents.2025_form_505.page_1.field_26', type='choice') is not None:
        status = 'qualifying_surviving_spouse'
    elif field(context, 'md.source_documents.2025_form_505.page_1.field_27', type='choice') is not None:
        status = 'dependent_taxpayer'
    if status in ('single', 'dependent_taxpayer', 'married_filing_separately'):
        return value(dollars(3350), evidence=[embedded('26a.'), embedded('26. a. STANDARD\u2008DEDUCTION\u2008METHOD (Enter amount on Line 26a.)'), evidence_calc])
    if status in ('married_filing_jointly', 'head_of_household', 'qualifying_surviving_spouse'):
        return value(dollars(6700), evidence=[embedded('26a.'), embedded('26. a. STANDARD\u2008DEDUCTION\u2008METHOD (Enter amount on Line 26a.)'), evidence_calc])
    return no_value(evidence=[embedded('26a.'), embedded('26. a. STANDARD\u2008DEDUCTION\u2008METHOD (Enter amount on Line 26a.)'), evidence_calc])

@field_rule(target='md.source_documents.2025_form_505.page_2.field_68', type='choice', mode='choice')
def deduction_method_itemized(context):
    method = choice(context, 'deduction_method', label='Deduction method', options={'standard': 'Standard deduction method', 'itemized': 'Itemized deduction method'})
    evidence_text = embedded('ITEMIZED\u2008DEDUCTION\u2008METHOD (Complete Lines 26b, c, d, and e.)')
    if method == 'itemized':
        return value('itemized', evidence=[evidence_text])
    return no_value(evidence=[evidence_text])

@field_rule(target='md.source_documents.2025_form_505.page_2.field_69', type='money', mode='user_entry')
def federal_itemized_deductions(context):
    deductions = fact(context, 'federal_itemized_deductions', type='money', label='Total federal itemized deductions (from Line 17, federal Schedule A)')
    evidence_text = [embedded('b. Total federal itemized deductions (from Line 17, federal Schedule A). . . . .'), embedded('26b.')]
    if deductions is None:
        return no_value(evidence=[embedded('b. Total federal itemized deductions (from Line 17, federal Schedule A). . . . .'), embedded('26b.')])
    return value(deductions, evidence=[embedded('b. Total federal itemized deductions (from Line 17, federal Schedule A). . . . .'), embedded('26b.')])

@field_rule(target='md.source_documents.2025_form_505.page_2.field_70', type='money', mode='user_entry')
def state_and_local_income_taxes(context):
    taxes = fact(context, 'state_and_local_income_taxes_deduction', type='money', label='State and local income taxes')
    evidence_text = [embedded('c . State and local income taxes (See Instruction 16.). . . . . . . . . . .'), embedded('26c.')]
    if taxes is None:
        return no_value(evidence=[embedded('c . State and local income taxes (See Instruction 16.). . . . . . . . . . .'), embedded('26c.')])
    return value(taxes, evidence=[embedded('c . State and local income taxes (See Instruction 16.). . . . . . . . . . .'), embedded('26c.')])

@field_rule(target='md.source_documents.2025_form_505.page_2.field_71', type='money', mode='calculated', provides='net_itemized_deductions')
def net_itemized_deductions(context):
    line_26b = field(context, 'md.source_documents.2025_form_505.page_2.field_69', type='money')
    evidence_text = [embedded('e. Net itemized deductions (Subtract Lines 26c and 26d from Line 26b.) . . . . .'), embedded('26e.')]
    if line_26b is None:
        return no_value(evidence=[embedded('e. Net itemized deductions (Subtract Lines 26c and 26d from Line 26b.) . . . . .'), embedded('26e.')])
    line_26c = field(context, 'md.source_documents.2025_form_505.page_2.field_70', type='money', blank='zero')
    line_26d = field(context, 'md.source_documents.2025_form_505.page_2.field_81', type='money', blank='zero')
    net_amount = max(dollars(0), line_26b - line_26c - line_26d)
    return value(net_amount, evidence=[embedded('e. Net itemized deductions (Subtract Lines 26c and 26d from Line 26b.) . . . . .'), embedded('26e.')])

@field_rule(target='md.source_documents.2025_form_505.page_2.field_72', type='text', mode='calculated', provides='deduction_agi_factor_fractional_part')
def deduction_agi_factor_fractional_part(context):
    line_17 = field(context, 'md.source_documents.2025_form_505.page_2.field_47', type='money')
    line_25 = field(context, 'md.source_documents.2025_form_505.page_2.field_65', type='money')
    evidence_text = [embedded('f. Deduction amount (Multiply Lines 26a or 26e by the AGI factor.) 26f.'), embedded('(from worksheet in Instruction 14) .'), embedded('10. Rents, royalties, partnerships, estates, trusts, etc.'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', 'Carry this amount\nto six decimal places.'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', 'NOTE: If Maryland adjusted gross income before subtractions\n(Line 2) is 0 or less, use 0 as your factor. If your federal adjusted\ngross income (Line 1) is 0 or less and Line 2 is greater than 0,\nuse 1 as your factor.'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', '3. AGI factor. Divide Line 2 by Line 1 and\nenter on Form 505, Line 26e.\nIf greater than 1.000000, enter 1.000000')]
    if line_17 is None or line_25 is None:
        return no_value(evidence=[embedded('f. Deduction amount (Multiply Lines 26a or 26e by the AGI factor.) 26f.'), embedded('(from worksheet in Instruction 14) .'), embedded('10. Rents, royalties, partnerships, estates, trusts, etc.'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', 'Carry this amount\nto six decimal places.'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', 'NOTE: If Maryland adjusted gross income before subtractions\n(Line 2) is 0 or less, use 0 as your factor. If your federal adjusted\ngross income (Line 1) is 0 or less and Line 2 is greater than 0,\nuse 1 as your factor.'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', '3. AGI factor. Divide Line 2 by Line 1 and\nenter on Form 505, Line 26e.\nIf greater than 1.000000, enter 1.000000')])
    if line_25 <= dollars(0):
        factor = 0.0
    elif line_17 <= dollars(0) and line_25 > dollars(0):
        factor = 1.0
    else:
        raw_factor = line_25 / line_17
        if raw_factor >= 1.0:
            factor = 1.0
        elif raw_factor <= 0.0:
            factor = 0.0
        else:
            factor = round_rate(raw_factor, 6)
    if factor >= 1.0 or factor <= 0.0:
        return value(text('000000'), evidence=[embedded('f. Deduction amount (Multiply Lines 26a or 26e by the AGI factor.) 26f.'), embedded('(from worksheet in Instruction 14) .'), embedded('10. Rents, royalties, partnerships, estates, trusts, etc.'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', 'Carry this amount\nto six decimal places.'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', 'NOTE: If Maryland adjusted gross income before subtractions\n(Line 2) is 0 or less, use 0 as your factor. If your federal adjusted\ngross income (Line 1) is 0 or less and Line 2 is greater than 0,\nuse 1 as your factor.'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', '3. AGI factor. Divide Line 2 by Line 1 and\nenter on Form 505, Line 26e.\nIf greater than 1.000000, enter 1.000000')])
    ten = 10
    rem = factor
    rem = rem * ten
    d1 = whole_number(rem)
    rem = round_rate(rem - d1, 6)
    rem = rem * ten
    d2 = whole_number(rem)
    rem = round_rate(rem - d2, 6)
    rem = rem * ten
    d3 = whole_number(rem)
    rem = round_rate(rem - d3, 6)
    rem = rem * ten
    d4 = whole_number(rem)
    rem = round_rate(rem - d4, 6)
    rem = rem * ten
    d5 = whole_number(rem)
    rem = round_rate(rem - d5, 6)
    rem = rem * ten
    d6 = whole_number(round_rate(rem, 0))
    frac_str = digit(d1, 1, 1) + digit(d2, 1, 1) + digit(d3, 1, 1) + digit(d4, 1, 1) + digit(d5, 1, 1) + digit(d6, 1, 1)
    return value(text(frac_str), evidence=[embedded('f. Deduction amount (Multiply Lines 26a or 26e by the AGI factor.) 26f.'), embedded('(from worksheet in Instruction 14) .'), embedded('10. Rents, royalties, partnerships, estates, trusts, etc.'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', 'Carry this amount\nto six decimal places.'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', 'NOTE: If Maryland adjusted gross income before subtractions\n(Line 2) is 0 or less, use 0 as your factor. If your federal adjusted\ngross income (Line 1) is 0 or less and Line 2 is greater than 0,\nuse 1 as your factor.'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', '3. AGI factor. Divide Line 2 by Line 1 and\nenter on Form 505, Line 26e.\nIf greater than 1.000000, enter 1.000000')])

@field_rule(target='md.source_documents.2025_form_505.page_2.field_73', type='text', mode='calculated', provides='deduction_agi_factor_integer_part')
def deduction_agi_factor_integer_part(context):
    line_17 = field(context, 'md.source_documents.2025_form_505.page_2.field_47', type='money')
    line_25 = field(context, 'md.source_documents.2025_form_505.page_2.field_65', type='money')
    evidence_text = [embedded('f. Deduction amount (Multiply Lines 26a or 26e by the AGI factor.) 26f.'), embedded('(from worksheet in Instruction 14) .'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', 'NOTE: If Maryland adjusted gross income before subtractions\n(Line 2) is 0 or less, use 0 as your factor. If your federal adjusted\ngross income (Line 1) is 0 or less and Line 2 is greater than 0,\nuse 1 as your factor.'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', '3. AGI factor. Divide Line 2 by Line 1 and\nenter on Form 505, Line 26e.\nIf greater than 1.000000, enter 1.000000')]
    if line_17 is None or line_25 is None:
        return no_value(evidence=[embedded('f. Deduction amount (Multiply Lines 26a or 26e by the AGI factor.) 26f.'), embedded('(from worksheet in Instruction 14) .'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', 'NOTE: If Maryland adjusted gross income before subtractions\n(Line 2) is 0 or less, use 0 as your factor. If your federal adjusted\ngross income (Line 1) is 0 or less and Line 2 is greater than 0,\nuse 1 as your factor.'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', '3. AGI factor. Divide Line 2 by Line 1 and\nenter on Form 505, Line 26e.\nIf greater than 1.000000, enter 1.000000')])
    if line_25 <= dollars(0):
        return value(text('0'), evidence=[embedded('f. Deduction amount (Multiply Lines 26a or 26e by the AGI factor.) 26f.'), embedded('(from worksheet in Instruction 14) .'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', 'NOTE: If Maryland adjusted gross income before subtractions\n(Line 2) is 0 or less, use 0 as your factor. If your federal adjusted\ngross income (Line 1) is 0 or less and Line 2 is greater than 0,\nuse 1 as your factor.'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', '3. AGI factor. Divide Line 2 by Line 1 and\nenter on Form 505, Line 26e.\nIf greater than 1.000000, enter 1.000000')])
    if line_17 <= dollars(0) and line_25 > dollars(0):
        return value(text('1'), evidence=[embedded('f. Deduction amount (Multiply Lines 26a or 26e by the AGI factor.) 26f.'), embedded('(from worksheet in Instruction 14) .'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', 'NOTE: If Maryland adjusted gross income before subtractions\n(Line 2) is 0 or less, use 0 as your factor. If your federal adjusted\ngross income (Line 1) is 0 or less and Line 2 is greater than 0,\nuse 1 as your factor.'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', '3. AGI factor. Divide Line 2 by Line 1 and\nenter on Form 505, Line 26e.\nIf greater than 1.000000, enter 1.000000')])
    raw_factor = line_25 / line_17
    factor = round_rate(raw_factor, 6)
    if factor >= 1.0:
        return value(text('1'), evidence=[embedded('f. Deduction amount (Multiply Lines 26a or 26e by the AGI factor.) 26f.'), embedded('(from worksheet in Instruction 14) .'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', 'NOTE: If Maryland adjusted gross income before subtractions\n(Line 2) is 0 or less, use 0 as your factor. If your federal adjusted\ngross income (Line 1) is 0 or less and Line 2 is greater than 0,\nuse 1 as your factor.'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', '3. AGI factor. Divide Line 2 by Line 1 and\nenter on Form 505, Line 26e.\nIf greater than 1.000000, enter 1.000000')])
    return value(text('0'), evidence=[embedded('f. Deduction amount (Multiply Lines 26a or 26e by the AGI factor.) 26f.'), embedded('(from worksheet in Instruction 14) .'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', 'NOTE: If Maryland adjusted gross income before subtractions\n(Line 2) is 0 or less, use 0 as your factor. If your federal adjusted\ngross income (Line 1) is 0 or less and Line 2 is greater than 0,\nuse 1 as your factor.'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', '3. AGI factor. Divide Line 2 by Line 1 and\nenter on Form 505, Line 26e.\nIf greater than 1.000000, enter 1.000000')])

@field_rule(target='md.source_documents.2025_form_505.page_2.field_74', type='money', mode='calculated', provides='apportioned_deduction_amount')
def apportioned_deduction_amount(context):
    ws_line_1 = field(context, 'md.source_documents.2025_form_505.page_2.field_47', type='money')
    ws_line_2 = field(context, 'md.source_documents.2025_form_505.page_2.field_65', type='money')
    evidence_text = [embedded('f. Deduction amount (Multiply Lines 26a or 26e by the AGI factor.) 26f.'), embedded('26.'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', 'ADJUSTED GROSS INCOME FACTOR WORKSHEET (14A)'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', '1. Enter your federal adjusted gross\nincome (from Line 17, column 1) . . . $_ _____________'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', '2. Enter your Maryland adjusted gross\nincome before subtraction of\nnon-Maryland income (from Line 25) . . $_ _____________'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', '3. AGI factor. Divide Line 2 by Line 1 and\nenter on Form 505, Line 26e.\nIf greater than 1.000000, enter 1.000000'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', 'NOTE: If Maryland adjusted gross income before subtractions\n(Line 2) is 0 or less, use 0 as your factor. If your federal adjusted\ngross income (Line 1) is 0 or less and Line 2 is greater than 0,\nuse 1 as your factor.'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', 'Carry this amount\nto six decimal places.')]
    if ws_line_1 is None or ws_line_2 is None:
        return no_value(evidence=[embedded('f. Deduction amount (Multiply Lines 26a or 26e by the AGI factor.) 26f.'), embedded('26.'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', 'ADJUSTED GROSS INCOME FACTOR WORKSHEET (14A)'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', '1. Enter your federal adjusted gross\nincome (from Line 17, column 1) . . . $_ _____________'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', '2. Enter your Maryland adjusted gross\nincome before subtraction of\nnon-Maryland income (from Line 25) . . $_ _____________'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', '3. AGI factor. Divide Line 2 by Line 1 and\nenter on Form 505, Line 26e.\nIf greater than 1.000000, enter 1.000000'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', 'NOTE: If Maryland adjusted gross income before subtractions\n(Line 2) is 0 or less, use 0 as your factor. If your federal adjusted\ngross income (Line 1) is 0 or less and Line 2 is greater than 0,\nuse 1 as your factor.'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', 'Carry this amount\nto six decimal places.')])
    if ws_line_2 <= dollars(0):
        factor = 0.0
    elif ws_line_1 <= dollars(0) and ws_line_2 > dollars(0):
        factor = 1.0
    else:
        raw_factor = ws_line_2 / ws_line_1
        if raw_factor >= 1.0:
            factor = 1.0
        elif raw_factor <= 0.0:
            factor = 0.0
        else:
            factor = round_rate(raw_factor, 6)
    method_standard = field(context, 'md.source_documents.2025_form_505.page_2.field_66', type='choice')
    method_itemized = field(context, 'md.source_documents.2025_form_505.page_2.field_68', type='choice')
    if method_standard == 'standard':
        deduction_base = field(context, 'md.source_documents.2025_form_505.page_2.field_67', type='money')
    elif method_itemized == 'itemized':
        deduction_base = field(context, 'md.source_documents.2025_form_505.page_2.field_71', type='money')
    else:
        deduction_base = field(context, 'md.source_documents.2025_form_505.page_2.field_67', type='money')
        if deduction_base is None:
            deduction_base = field(context, 'md.source_documents.2025_form_505.page_2.field_71', type='money')
    if deduction_base is None:
        return no_value(evidence=[embedded('f. Deduction amount (Multiply Lines 26a or 26e by the AGI factor.) 26f.'), embedded('26.'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', 'ADJUSTED GROSS INCOME FACTOR WORKSHEET (14A)'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', '1. Enter your federal adjusted gross\nincome (from Line 17, column 1) . . . $_ _____________'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', '2. Enter your Maryland adjusted gross\nincome before subtraction of\nnon-Maryland income (from Line 25) . . $_ _____________'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', '3. AGI factor. Divide Line 2 by Line 1 and\nenter on Form 505, Line 26e.\nIf greater than 1.000000, enter 1.000000'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', 'NOTE: If Maryland adjusted gross income before subtractions\n(Line 2) is 0 or less, use 0 as your factor. If your federal adjusted\ngross income (Line 1) is 0 or less and Line 2 is greater than 0,\nuse 1 as your factor.'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', 'Carry this amount\nto six decimal places.')])
    apportioned = round_dollars(deduction_base * factor)
    return value(apportioned, evidence=[embedded('f. Deduction amount (Multiply Lines 26a or 26e by the AGI factor.) 26f.'), embedded('26.'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', 'ADJUSTED GROSS INCOME FACTOR WORKSHEET (14A)'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', '1. Enter your federal adjusted gross\nincome (from Line 17, column 1) . . . $_ _____________'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', '2. Enter your Maryland adjusted gross\nincome before subtraction of\nnon-Maryland income (from Line 25) . . $_ _____________'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', '3. AGI factor. Divide Line 2 by Line 1 and\nenter on Form 505, Line 26e.\nIf greater than 1.000000, enter 1.000000'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', 'NOTE: If Maryland adjusted gross income before subtractions\n(Line 2) is 0 or less, use 0 as your factor. If your federal adjusted\ngross income (Line 1) is 0 or less and Line 2 is greater than 0,\nuse 1 as your factor.'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', 'Carry this amount\nto six decimal places.')])

@field_rule(target='md.source_documents.2025_form_505.page_2.field_75', type='money', mode='calculated', provides='nonresident_net_income')
def nonresident_net_income(context):
    line_25 = field(context, 'md.source_documents.2025_form_505.page_2.field_65', type='money')
    evidence_text = [embedded('27. Net income (Subtract Line 26 from Line 25.). . . . . . . . . . . . . . . . . . . . 27.')]
    if line_25 is None:
        return no_value(evidence=[embedded('27. Net income (Subtract Line 26 from Line 25.). . . . . . . . . . . . . . . . . . . . 27.')])
    line_26 = field(context, 'md.source_documents.2025_form_505.page_2.field_74', type='money', blank='zero')
    return value(line_25 - line_26, evidence=[embedded('27. Net income (Subtract Line 26 from Line 25.). . . . . . . . . . . . . . . . . . . . 27.')])

@field_rule(target='md.source_documents.2025_form_505.page_2.field_76', type='money', mode='calculated', provides='total_exemption_amount')
def total_exemption_amount_line_28(context):
    raw_a = field(context, 'md.source_documents.2025_form_505.page_1.field_44', type='whole_number')
    raw_b = field(context, 'md.source_documents.2025_form_505.page_1.field_50', type='whole_number')
    raw_c = field(context, 'md.source_documents.2025_form_505.page_1.field_52', type='whole_number')
    evidence_text = [embedded('28. Total exemption amount (from EXEMPTIONS area, page 1) See Instruction 10. . . . . . . . . . . . . . 28.'), instruction('md.source_documents.2025_nonresident_booklet.section_0038', 'You must adjust the total exemption amount on Line 28\nusing the AGI factor from the ADJUSTED GROSS INCOME\nFACTOR WORKSHEET (14A) in Instruction 14 to figure\nyour Maryland exemption allowance.')]
    if raw_a is None and raw_b is None and (raw_c is None):
        return no_value(evidence=[embedded('28. Total exemption amount (from EXEMPTIONS area, page 1) See Instruction 10. . . . . . . . . . . . . . 28.'), instruction('md.source_documents.2025_nonresident_booklet.section_0038', 'You must adjust the total exemption amount on Line 28\nusing the AGI factor from the ADJUSTED GROSS INCOME\nFACTOR WORKSHEET (14A) in Instruction 14 to figure\nyour Maryland exemption allowance.')])
    status = None
    if field(context, 'md.source_documents.2025_form_505.page_1.field_21', type='choice') is not None:
        status = 'single'
    elif field(context, 'md.source_documents.2025_form_505.page_1.field_22', type='choice') is not None:
        status = 'married_filing_jointly'
    elif field(context, 'md.source_documents.2025_form_505.page_1.field_23', type='choice') is not None:
        status = 'married_filing_separately'
    elif field(context, 'md.source_documents.2025_form_505.page_1.field_25', type='choice') is not None:
        status = 'head_of_household'
    elif field(context, 'md.source_documents.2025_form_505.page_1.field_26', type='choice') is not None:
        status = 'qualifying_surviving_spouse'
    elif field(context, 'md.source_documents.2025_form_505.page_1.field_27', type='choice') is not None:
        status = 'dependent_taxpayer'
    if status is None:
        return no_value(evidence=[embedded('28. Total exemption amount (from EXEMPTIONS area, page 1) See Instruction 10. . . . . . . . . . . . . . 28.'), instruction('md.source_documents.2025_nonresident_booklet.section_0038', 'You must adjust the total exemption amount on Line 28\nusing the AGI factor from the ADJUSTED GROSS INCOME\nFACTOR WORKSHEET (14A) in Instruction 14 to figure\nyour Maryland exemption allowance.')])
    if status == 'dependent_taxpayer':
        table_status = 'dependent'
    else:
        table_status = status
    fagi = field(context, 'md.source_documents.2025_form_505.page_2.field_47', type='money')
    if fagi is None:
        return no_value(evidence=[embedded('28. Total exemption amount (from EXEMPTIONS area, page 1) See Instruction 10. . . . . . . . . . . . . . 28.'), instruction('md.source_documents.2025_nonresident_booklet.section_0038', 'You must adjust the total exemption amount on Line 28\nusing the AGI factor from the ADJUSTED GROSS INCOME\nFACTOR WORKSHEET (14A) in Instruction 14 to figure\nyour Maryland exemption allowance.')])
    lookup_fagi = max(dollars(0), fagi)
    exemption_rate = lookup(context, 'md.form505.exemption_amount_chart', keys=[lookup_fagi, table_status], type='money', column='exemption_amount')
    if exemption_rate is None:
        return no_value(evidence=[embedded('28. Total exemption amount (from EXEMPTIONS area, page 1) See Instruction 10. . . . . . . . . . . . . . 28.'), instruction('md.source_documents.2025_nonresident_booklet.section_0038', 'You must adjust the total exemption amount on Line 28\nusing the AGI factor from the ADJUSTED GROSS INCOME\nFACTOR WORKSHEET (14A) in Instruction 14 to figure\nyour Maryland exemption allowance.')])
    count_a = field(context, 'md.source_documents.2025_form_505.page_1.field_44', type='whole_number', blank='zero')
    amt_b = field(context, 'md.source_documents.2025_form_505.page_1.field_51', type='money', blank='zero')
    count_c = field(context, 'md.source_documents.2025_form_505.page_1.field_52', type='whole_number', blank='zero')
    total = (count_a + count_c) * exemption_rate + amt_b
    return value(total, evidence=[embedded('28. Total exemption amount (from EXEMPTIONS area, page 1) See Instruction 10. . . . . . . . . . . . . . 28.'), instruction('md.source_documents.2025_nonresident_booklet.section_0038', 'You must adjust the total exemption amount on Line 28\nusing the AGI factor from the ADJUSTED GROSS INCOME\nFACTOR WORKSHEET (14A) in Instruction 14 to figure\nyour Maryland exemption allowance.')])

@field_rule(target='md.source_documents.2025_form_505.page_2.field_77', type='text', mode='calculated', provides='agi_factor_fractional_part')
def agi_factor_fractional_part(context):
    line_17 = field(context, 'md.source_documents.2025_form_505.page_2.field_47', type='money')
    line_25 = field(context, 'md.source_documents.2025_form_505.page_2.field_65', type='money')
    evidence_text = [embedded('29. Enter your AGI factor (from worksheet in Instruction 14) . . . . . . . . . . . . . . . . . . . .'), embedded('29.'), embedded('10. Rents, royalties, partnerships, estates, trusts, etc.'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', 'Carry this amount\nto six decimal places.'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', 'NOTE: If Maryland adjusted gross income before subtractions\n(Line 2) is 0 or less, use 0 as your factor. If your federal adjusted\ngross income (Line 1) is 0 or less and Line 2 is greater than 0,\nuse 1 as your factor.'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', '3. AGI factor. Divide Line 2 by Line 1 and\nenter on Form 505, Line 26e.\nIf greater than 1.000000, enter 1.000000')]
    if line_17 is None or line_25 is None:
        return no_value(evidence=[embedded('29. Enter your AGI factor (from worksheet in Instruction 14) . . . . . . . . . . . . . . . . . . . .'), embedded('29.'), embedded('10. Rents, royalties, partnerships, estates, trusts, etc.'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', 'Carry this amount\nto six decimal places.'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', 'NOTE: If Maryland adjusted gross income before subtractions\n(Line 2) is 0 or less, use 0 as your factor. If your federal adjusted\ngross income (Line 1) is 0 or less and Line 2 is greater than 0,\nuse 1 as your factor.'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', '3. AGI factor. Divide Line 2 by Line 1 and\nenter on Form 505, Line 26e.\nIf greater than 1.000000, enter 1.000000')])
    if line_25 <= dollars(0):
        factor = 0.0
    elif line_17 <= dollars(0) and line_25 > dollars(0):
        factor = 1.0
    else:
        raw_factor = line_25 / line_17
        if raw_factor >= 1.0:
            factor = 1.0
        elif raw_factor <= 0.0:
            factor = 0.0
        else:
            factor = round_rate(raw_factor, 6)
    if factor >= 1.0 or factor <= 0.0:
        return value(text('000000'), evidence=[embedded('29. Enter your AGI factor (from worksheet in Instruction 14) . . . . . . . . . . . . . . . . . . . .'), embedded('29.'), embedded('10. Rents, royalties, partnerships, estates, trusts, etc.'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', 'Carry this amount\nto six decimal places.'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', 'NOTE: If Maryland adjusted gross income before subtractions\n(Line 2) is 0 or less, use 0 as your factor. If your federal adjusted\ngross income (Line 1) is 0 or less and Line 2 is greater than 0,\nuse 1 as your factor.'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', '3. AGI factor. Divide Line 2 by Line 1 and\nenter on Form 505, Line 26e.\nIf greater than 1.000000, enter 1.000000')])
    ten = 10
    rem = factor
    rem = rem * ten
    d1 = whole_number(rem)
    rem = round_rate(rem - d1, 6)
    rem = rem * ten
    d2 = whole_number(rem)
    rem = round_rate(rem - d2, 6)
    rem = rem * ten
    d3 = whole_number(rem)
    rem = round_rate(rem - d3, 6)
    rem = rem * ten
    d4 = whole_number(rem)
    rem = round_rate(rem - d4, 6)
    rem = rem * ten
    d5 = whole_number(rem)
    rem = round_rate(rem - d5, 6)
    rem = rem * ten
    d6 = whole_number(round_rate(rem, 0))
    frac_str = digit(d1, 1, 1) + digit(d2, 1, 1) + digit(d3, 1, 1) + digit(d4, 1, 1) + digit(d5, 1, 1) + digit(d6, 1, 1)
    return value(text(frac_str), evidence=[embedded('29. Enter your AGI factor (from worksheet in Instruction 14) . . . . . . . . . . . . . . . . . . . .'), embedded('29.'), embedded('10. Rents, royalties, partnerships, estates, trusts, etc.'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', 'Carry this amount\nto six decimal places.'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', 'NOTE: If Maryland adjusted gross income before subtractions\n(Line 2) is 0 or less, use 0 as your factor. If your federal adjusted\ngross income (Line 1) is 0 or less and Line 2 is greater than 0,\nuse 1 as your factor.'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', '3. AGI factor. Divide Line 2 by Line 1 and\nenter on Form 505, Line 26e.\nIf greater than 1.000000, enter 1.000000')])

@field_rule(target='md.source_documents.2025_form_505.page_2.field_78', type='text', mode='calculated', provides='agi_factor_integer_part')
def agi_factor_integer_part(context):
    line_17 = field(context, 'md.source_documents.2025_form_505.page_2.field_47', type='money')
    line_25 = field(context, 'md.source_documents.2025_form_505.page_2.field_65', type='money')
    evidence_text = [embedded('29. Enter your AGI factor (from worksheet in Instruction 14) . . . . . . . . . . . . . . . . . . . .'), embedded('29.'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', 'NOTE: If Maryland adjusted gross income before subtractions\n(Line 2) is 0 or less, use 0 as your factor. If your federal adjusted\ngross income (Line 1) is 0 or less and Line 2 is greater than 0,\nuse 1 as your factor.'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', '3. AGI factor. Divide Line 2 by Line 1 and\nenter on Form 505, Line 26e.\nIf greater than 1.000000, enter 1.000000')]
    if line_17 is None or line_25 is None:
        return no_value(evidence=[embedded('29. Enter your AGI factor (from worksheet in Instruction 14) . . . . . . . . . . . . . . . . . . . .'), embedded('29.'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', 'NOTE: If Maryland adjusted gross income before subtractions\n(Line 2) is 0 or less, use 0 as your factor. If your federal adjusted\ngross income (Line 1) is 0 or less and Line 2 is greater than 0,\nuse 1 as your factor.'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', '3. AGI factor. Divide Line 2 by Line 1 and\nenter on Form 505, Line 26e.\nIf greater than 1.000000, enter 1.000000')])
    if line_25 <= dollars(0):
        return value(text('0'), evidence=[embedded('29. Enter your AGI factor (from worksheet in Instruction 14) . . . . . . . . . . . . . . . . . . . .'), embedded('29.'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', 'NOTE: If Maryland adjusted gross income before subtractions\n(Line 2) is 0 or less, use 0 as your factor. If your federal adjusted\ngross income (Line 1) is 0 or less and Line 2 is greater than 0,\nuse 1 as your factor.'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', '3. AGI factor. Divide Line 2 by Line 1 and\nenter on Form 505, Line 26e.\nIf greater than 1.000000, enter 1.000000')])
    if line_17 <= dollars(0) and line_25 > dollars(0):
        return value(text('1'), evidence=[embedded('29. Enter your AGI factor (from worksheet in Instruction 14) . . . . . . . . . . . . . . . . . . . .'), embedded('29.'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', 'NOTE: If Maryland adjusted gross income before subtractions\n(Line 2) is 0 or less, use 0 as your factor. If your federal adjusted\ngross income (Line 1) is 0 or less and Line 2 is greater than 0,\nuse 1 as your factor.'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', '3. AGI factor. Divide Line 2 by Line 1 and\nenter on Form 505, Line 26e.\nIf greater than 1.000000, enter 1.000000')])
    raw_factor = line_25 / line_17
    factor = round_rate(raw_factor, 6)
    if factor >= 1.0:
        return value(text('1'), evidence=[embedded('29. Enter your AGI factor (from worksheet in Instruction 14) . . . . . . . . . . . . . . . . . . . .'), embedded('29.'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', 'NOTE: If Maryland adjusted gross income before subtractions\n(Line 2) is 0 or less, use 0 as your factor. If your federal adjusted\ngross income (Line 1) is 0 or less and Line 2 is greater than 0,\nuse 1 as your factor.'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', '3. AGI factor. Divide Line 2 by Line 1 and\nenter on Form 505, Line 26e.\nIf greater than 1.000000, enter 1.000000')])
    return value(text('0'), evidence=[embedded('29. Enter your AGI factor (from worksheet in Instruction 14) . . . . . . . . . . . . . . . . . . . .'), embedded('29.'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', 'NOTE: If Maryland adjusted gross income before subtractions\n(Line 2) is 0 or less, use 0 as your factor. If your federal adjusted\ngross income (Line 1) is 0 or less and Line 2 is greater than 0,\nuse 1 as your factor.'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', '3. AGI factor. Divide Line 2 by Line 1 and\nenter on Form 505, Line 26e.\nIf greater than 1.000000, enter 1.000000')])

@field_rule(target='md.source_documents.2025_form_505.page_2.field_79', type='money', mode='calculated', provides='maryland_exemption_allowance')
def maryland_exemption_allowance(context):
    ws_line_1 = field(context, 'md.source_documents.2025_form_505.page_2.field_47', type='money')
    ws_line_2 = field(context, 'md.source_documents.2025_form_505.page_2.field_65', type='money')
    evidence_text = [embedded('30. Maryland exemption allowance (Multiply Line 28 by Line 29.).'), embedded('30.'), instruction('md.source_documents.2025_nonresident_booklet.section_0038', 'You must adjust the total exemption amount on Line 28\nusing the AGI factor from the ADJUSTED GROSS INCOME\nFACTOR WORKSHEET (14A) in Instruction 14 to figure\nyour Maryland exemption allowance.'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', 'ADJUSTED GROSS INCOME FACTOR WORKSHEET (14A)'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', '1. Enter your federal adjusted gross\nincome (from Line 17, column 1) . . . $_ _____________'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', '2. Enter your Maryland adjusted gross\nincome before subtraction of\nnon-Maryland income (from Line 25) . . $_ _____________'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', '3. AGI factor. Divide Line 2 by Line 1 and\nenter on Form 505, Line 26e.\nIf greater than 1.000000, enter 1.000000'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', 'NOTE: If Maryland adjusted gross income before subtractions\n(Line 2) is 0 or less, use 0 as your factor. If your federal adjusted\ngross income (Line 1) is 0 or less and Line 2 is greater than 0,\nuse 1 as your factor.'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', 'Carry this amount\nto six decimal places.')]
    if ws_line_1 is None or ws_line_2 is None:
        return no_value(evidence=[embedded('30. Maryland exemption allowance (Multiply Line 28 by Line 29.).'), embedded('30.'), instruction('md.source_documents.2025_nonresident_booklet.section_0038', 'You must adjust the total exemption amount on Line 28\nusing the AGI factor from the ADJUSTED GROSS INCOME\nFACTOR WORKSHEET (14A) in Instruction 14 to figure\nyour Maryland exemption allowance.'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', 'ADJUSTED GROSS INCOME FACTOR WORKSHEET (14A)'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', '1. Enter your federal adjusted gross\nincome (from Line 17, column 1) . . . $_ _____________'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', '2. Enter your Maryland adjusted gross\nincome before subtraction of\nnon-Maryland income (from Line 25) . . $_ _____________'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', '3. AGI factor. Divide Line 2 by Line 1 and\nenter on Form 505, Line 26e.\nIf greater than 1.000000, enter 1.000000'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', 'NOTE: If Maryland adjusted gross income before subtractions\n(Line 2) is 0 or less, use 0 as your factor. If your federal adjusted\ngross income (Line 1) is 0 or less and Line 2 is greater than 0,\nuse 1 as your factor.'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', 'Carry this amount\nto six decimal places.')])
    if ws_line_2 <= dollars(0):
        factor = 0.0
    elif ws_line_1 <= dollars(0) and ws_line_2 > dollars(0):
        factor = 1.0
    else:
        raw_factor = ws_line_2 / ws_line_1
        if raw_factor >= 1.0:
            factor = 1.0
        elif raw_factor <= 0.0:
            factor = 0.0
        else:
            factor = round_rate(raw_factor, 6)
    line_28 = field(context, 'md.source_documents.2025_form_505.page_2.field_76', type='money')
    if line_28 is None:
        return no_value(evidence=[embedded('30. Maryland exemption allowance (Multiply Line 28 by Line 29.).'), embedded('30.'), instruction('md.source_documents.2025_nonresident_booklet.section_0038', 'You must adjust the total exemption amount on Line 28\nusing the AGI factor from the ADJUSTED GROSS INCOME\nFACTOR WORKSHEET (14A) in Instruction 14 to figure\nyour Maryland exemption allowance.'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', 'ADJUSTED GROSS INCOME FACTOR WORKSHEET (14A)'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', '1. Enter your federal adjusted gross\nincome (from Line 17, column 1) . . . $_ _____________'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', '2. Enter your Maryland adjusted gross\nincome before subtraction of\nnon-Maryland income (from Line 25) . . $_ _____________'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', '3. AGI factor. Divide Line 2 by Line 1 and\nenter on Form 505, Line 26e.\nIf greater than 1.000000, enter 1.000000'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', 'NOTE: If Maryland adjusted gross income before subtractions\n(Line 2) is 0 or less, use 0 as your factor. If your federal adjusted\ngross income (Line 1) is 0 or less and Line 2 is greater than 0,\nuse 1 as your factor.'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', 'Carry this amount\nto six decimal places.')])
    allowance = round_dollars(line_28 * factor)
    return value(allowance, evidence=[embedded('30. Maryland exemption allowance (Multiply Line 28 by Line 29.).'), embedded('30.'), instruction('md.source_documents.2025_nonresident_booklet.section_0038', 'You must adjust the total exemption amount on Line 28\nusing the AGI factor from the ADJUSTED GROSS INCOME\nFACTOR WORKSHEET (14A) in Instruction 14 to figure\nyour Maryland exemption allowance.'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', 'ADJUSTED GROSS INCOME FACTOR WORKSHEET (14A)'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', '1. Enter your federal adjusted gross\nincome (from Line 17, column 1) . . . $_ _____________'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', '2. Enter your Maryland adjusted gross\nincome before subtraction of\nnon-Maryland income (from Line 25) . . $_ _____________'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', '3. AGI factor. Divide Line 2 by Line 1 and\nenter on Form 505, Line 26e.\nIf greater than 1.000000, enter 1.000000'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', 'NOTE: If Maryland adjusted gross income before subtractions\n(Line 2) is 0 or less, use 0 as your factor. If your federal adjusted\ngross income (Line 1) is 0 or less and Line 2 is greater than 0,\nuse 1 as your factor.'), instruction('md.source_documents.2025_nonresident_booklet.section_0033', 'Carry this amount\nto six decimal places.')])

@field_rule(target='md.source_documents.2025_form_505.page_2.field_80', type='money', mode='calculated', provides='nonresident_taxable_net_income')
def nonresident_taxable_net_income(context):
    line_27 = field(context, 'md.source_documents.2025_form_505.page_2.field_75', type='money')
    evidence_text = [embedded('31. Taxable net income (Subtract Line 30 from Line 27.) Figure tax on Form 505NR'), embedded('31.'), instruction('md.source_documents.2025_nonresident_booklet.section_0039', 'Line 31. MARYLAND TAXABLE NET INCOME. Subtract Line\n30 from Line 27 to compute your Maryland taxable income.')]
    if line_27 is None:
        return no_value(evidence=[embedded('31. Taxable net income (Subtract Line 30 from Line 27.) Figure tax on Form 505NR'), embedded('31.'), instruction('md.source_documents.2025_nonresident_booklet.section_0039', 'Line 31. MARYLAND TAXABLE NET INCOME. Subtract Line\n30 from Line 27 to compute your Maryland taxable income.')])
    line_30 = field(context, 'md.source_documents.2025_form_505.page_2.field_79', type='money', blank='zero')
    return value(line_27 - line_30, evidence=[embedded('31. Taxable net income (Subtract Line 30 from Line 27.) Figure tax on Form 505NR'), embedded('31.'), instruction('md.source_documents.2025_nonresident_booklet.section_0039', 'Line 31. MARYLAND TAXABLE NET INCOME. Subtract Line\n30 from Line 27 to compute your Maryland taxable income.')])

@field_rule(
    target="md.source_documents.2025_form_505.page_2.field_81",
    type="money",
    mode="calculated",
    provides="nonresident_itemized_deduction_phaseout_amount",
)
def nonresident_itemized_deduction_phaseout_amount(context):
    is_standard = field(
        context,
        "md.source_documents.2025_form_505.page_2.field_66",
        type="choice",
    )
    is_itemized = field(
        context,
        "md.source_documents.2025_form_505.page_2.field_68",
        type="choice",
    )
    line_26b = field(
        context,
        "md.source_documents.2025_form_505.page_2.field_69",
        type="money",
    )
    phaseout_instruction = instruction(
        "md.source_documents.2025_nonresident_booklet.section_0036",
        "If your federal adjusted gross income exceeds\n$200,000 ($100,000 for married individuals filing\nseparately), then your itemized deduction is subject\nto phaseout. Complete Worksheet 16A and input the\nphaseout amount on Line 26d.",
    )
    form_label = embedded(
        "d. Itemized deduction phaseout amount (from worksheet in Instruction 16.)."
    )

    if is_standard == "standard":
        return no_value(evidence=[form_label, phaseout_instruction])
    if is_itemized is None and line_26b is None:
        return no_value(evidence=[form_label, phaseout_instruction])

    fagi = field(
        context,
        "md.source_documents.2025_form_505.page_2.field_47",
        type="money",
    )
    if fagi is None:
        return no_value(evidence=[form_label, phaseout_instruction])

    status = None
    if (
        field(
            context,
            "md.source_documents.2025_form_505.page_1.field_21",
            type="choice",
        )
        is not None
    ):
        status = "single"
    elif (
        field(
            context,
            "md.source_documents.2025_form_505.page_1.field_22",
            type="choice",
        )
        is not None
    ):
        status = "married_filing_jointly"
    elif (
        field(
            context,
            "md.source_documents.2025_form_505.page_1.field_23",
            type="choice",
        )
        is not None
    ):
        status = "married_filing_separately"
    elif (
        field(
            context,
            "md.source_documents.2025_form_505.page_1.field_25",
            type="choice",
        )
        is not None
    ):
        status = "head_of_household"
    elif (
        field(
            context,
            "md.source_documents.2025_form_505.page_1.field_26",
            type="choice",
        )
        is not None
    ):
        status = "qualifying_surviving_spouse"
    elif (
        field(
            context,
            "md.source_documents.2025_form_505.page_1.field_27",
            type="choice",
        )
        is not None
    ):
        status = "dependent_taxpayer"

    if status is None:
        return no_value(evidence=[form_label, phaseout_instruction])

    if status == "married_filing_separately":
        threshold = dollars(100000)
        threshold_quote = instruction(
            "md.source_documents.2025_nonresident_booklet.section_0036",
            "2. Itemized Deduction Phaseout Income Threshold. . . 2. $100,000",
        )
    else:
        threshold = dollars(200000)
        threshold_quote = instruction(
            "md.source_documents.2025_nonresident_booklet.section_0036",
            "2. Itemized Deduction Phaseout Income Threshold.. . 2. $200,000",
        )

    if fagi <= threshold:
        return no_value(evidence=[form_label, phaseout_instruction, threshold_quote])

    excess = fagi - threshold
    phaseout_amount = round_dollars(excess * 0.075)

    return value(
        phaseout_amount,
        evidence=[
            form_label,
            phaseout_instruction,
            threshold_quote,
            instruction(
                "md.source_documents.2025_nonresident_booklet.section_0036",
                "3. Income in excess of threshold (subtract Line 2\nfrom Line 1, if less than 0 enter 0).. . . . . . 3.",
            ),
            instruction(
                "md.source_documents.2025_nonresident_booklet.section_0036",
                "4. Itemized Deduction Phaseout Amount\n(multiply Line 3 by .075). . . . . . . . . . . . 4.",
            ),
            instruction(
                "md.source_documents.2025_nonresident_booklet.section_0036",
                "Enter the result on Line 26d of Form 505.",
            ),
        ],
    )

@field_rule(target='md.source_documents.2025_form_505.page_2.field_82', type='money', mode='copied')
def net_capital_gain_income_subject_to_additional_tax(context):
    amount = semantic_value(context, 'net_capital_gain_income_subject_to_additional_tax', type='money')
    evidence_text = [embedded('31a. Net capital gain income subject to additional tax from Line 9 of Form 502CG (Attach Form 502CG).'), embedded('31a.')]
    if amount is None:
        return no_value(evidence=[embedded('31a. Net capital gain income subject to additional tax from Line 9 of Form 502CG (Attach Form 502CG).'), embedded('31a.')])
    return value(amount, evidence=[embedded('31a. Net capital gain income subject to additional tax from Line 9 of Form 502CG (Attach Form 502CG).'), embedded('31a.')])

@field_rule(target='md.source_documents.2025_form_505.page_3.field_1', type='money', mode='copied')
def maryland_nonresident_tax(context):
    tax = semantic_value(context, 'maryland_nonresident_tax', type='money')
    evidence_text = [embedded('32. a. Maryland tax from Line 16 of Form 505NR (Attach Form 505NR.).'), embedded('32a.'), instruction('md.source_documents.2025_nonresident_booklet.section_0040', 'Complete Form 505NR to figure your tax.')]
    if tax is None:
        return no_value(evidence=[embedded('32. a. Maryland tax from Line 16 of Form 505NR (Attach Form 505NR.).'), embedded('32a.'), instruction('md.source_documents.2025_nonresident_booklet.section_0040', 'Complete Form 505NR to figure your tax.')])
    return value(tax, evidence=[embedded('32. a. Maryland tax from Line 16 of Form 505NR (Attach Form 505NR.).'), embedded('32a.'), instruction('md.source_documents.2025_nonresident_booklet.section_0040', 'Complete Form 505NR to figure your tax.')])

@field_rule(target='md.source_documents.2025_form_505.page_3.field_2', type='money', mode='copied')
def special_nonresident_tax(context):
    tax = semantic_value(context, 'special_nonresident_tax', type='money')
    evidence_text = [embedded('b. Special nonresident tax from Line 17 of Form 505NR (Attach Form 505NR.).'), embedded('32b.')]
    if tax is None:
        return no_value(evidence=[embedded('b. Special nonresident tax from Line 17 of Form 505NR (Attach Form 505NR.).'), embedded('32b.')])
    return value(tax, evidence=[embedded('b. Special nonresident tax from Line 17 of Form 505NR (Attach Form 505NR.).'), embedded('32b.')])

@field_rule(target='md.source_documents.2025_form_505.page_3.field_3', type='money', mode='user_entry')
def recapture_student_loan_debt_relief_tax_credit(context):
    recapture = fact(context, 'recapture_student_loan_debt_relief_tax_credit', type='money', label='Recaptured credit from Part DD, Line 1 of Form 502CR. (Attach Form 502CR.)')
    evidence_text = [embedded('c. Recaptured credit from Part DD, Line 1 of Form 502CR. (Attach Form 502CR.).'), embedded('32c.'), instruction('md.source_documents.2025_nonresident_booklet.section_0040', 'Line 32c. RECAPTURED CREDIT Recaptured Credit from\nPart DD. Enter the amount of recaptured credit from Part\nDD, Line 1 on the 502CR.')]
    if recapture is None:
        return no_value(evidence=[embedded('c. Recaptured credit from Part DD, Line 1 of Form 502CR. (Attach Form 502CR.).'), embedded('32c.'), instruction('md.source_documents.2025_nonresident_booklet.section_0040', 'Line 32c. RECAPTURED CREDIT Recaptured Credit from\nPart DD. Enter the amount of recaptured credit from Part\nDD, Line 1 on the 502CR.')])
    return value(recapture, evidence=[embedded('c. Recaptured credit from Part DD, Line 1 of Form 502CR. (Attach Form 502CR.).'), embedded('32c.'), instruction('md.source_documents.2025_nonresident_booklet.section_0040', 'Line 32c. RECAPTURED CREDIT Recaptured Credit from\nPart DD. Enter the amount of recaptured credit from Part\nDD, Line 1 on the 502CR.')])

@field_rule(target='md.source_documents.2025_form_505.page_3.field_4', type='money', mode='calculated', provides='additional_tax_on_net_capital_gain_income')
def additional_tax_on_net_capital_gain_income(context):
    line_31a = field(context, 'md.source_documents.2025_form_505.page_2.field_82', type='money')
    ev = [embedded('d. Additional tax on net capital gain income. Multiply Line 31a by .02'), embedded('32d.'), instruction('md.source_documents.2025_nonresident_booklet.section_0040', 'Multiply the amount on\nLine 31a by .02.')]
    if line_31a is None:
        return no_value(evidence=ev)
    fagi = field(context, 'md.source_documents.2025_form_505.page_2.field_47', type='money')
    if fagi is not None and fagi <= dollars(350000):
        return value(dollars(0), evidence=ev)
    tax = round_dollars(line_31a * 0.02)
    return value(tax, evidence=ev)

@field_rule(target='md.source_documents.2025_form_505.page_3.field_5', type='money', mode='calculated', provides='total_maryland_tax')
def total_maryland_tax(context):
    raw_32a = field(context, 'md.source_documents.2025_form_505.page_3.field_1', type='money')
    raw_32b = field(context, 'md.source_documents.2025_form_505.page_3.field_2', type='money')
    raw_32c = field(context, 'md.source_documents.2025_form_505.page_3.field_3', type='money')
    raw_32d = field(context, 'md.source_documents.2025_form_505.page_3.field_4', type='money')
    evidence_text = [embedded('e. Total Maryland tax (Add Lines 32a through 32d.)'), embedded('32e.')]
    if raw_32a is None and raw_32b is None and (raw_32c is None) and (raw_32d is None):
        return no_value(evidence=[embedded('e. Total Maryland tax (Add Lines 32a through 32d.)'), embedded('32e.')])
    amt_32a = field(context, 'md.source_documents.2025_form_505.page_3.field_1', type='money', blank='zero')
    amt_32b = field(context, 'md.source_documents.2025_form_505.page_3.field_2', type='money', blank='zero')
    amt_32c = field(context, 'md.source_documents.2025_form_505.page_3.field_3', type='money', blank='zero')
    amt_32d = field(context, 'md.source_documents.2025_form_505.page_3.field_4', type='money', blank='zero')
    total = amt_32a + amt_32b + amt_32c + amt_32d
    return value(total, evidence=[embedded('e. Total Maryland tax (Add Lines 32a through 32d.)'), embedded('32e.')])

@field_rule(
    target="md.source_documents.2025_form_505.page_3.field_6",
    type="money",
    mode="calculated",
    provides="nonresident_poverty_level_credit",
)
def nonresident_poverty_level_credit(context):
    dep_status = field(
        context,
        "md.source_documents.2025_form_505.page_1.field_27",
        type="choice",
    )
    status_6_quote = instruction(
        "md.source_documents.2025_nonresident_booklet.section_0041",
        "If you checked filing status 6 on your Maryland return, you are not"
        " eligible for this credit.",
    )
    if dep_status == "dependent_taxpayer":
        return no_value(evidence=[status_6_quote])

    form_label = embedded(
        "33. Poverty level credit from worksheet in Instruction 20.."
    )
    ws_title = instruction(
        "md.source_documents.2025_nonresident_booklet.section_0041",
        "POVERTY LEVEL CREDIT WORKSHEET (20A)",
    )

    line_1 = field(
        context,
        "md.source_documents.2025_form_505.page_2.field_57",
        type="money",
    )
    line_1_quote = instruction(
        "md.source_documents.2025_nonresident_booklet.section_0041",
        "1. Enter the amount from Line 21, of Form 505.",
    )
    if line_1 is None:
        return no_value(evidence=[form_label, ws_title, line_1_quote])

    line_2 = fact(
        context,
        "earned_income",
        type="money",
        label="Earned income",
    )
    if line_2 is None:
        line_2 = field(
            context,
            "md.source_documents.2025_form_505.page_2.field_1",
            type="money",
        )
    line_2_quote = instruction(
        "md.source_documents.2025_nonresident_booklet.section_0041",
        "2. Enter the total of your salary, wages, tips and other employee"
        " compensation\nand net profit from self-employment here, and on Line"
        " 3a of Form 505NR,\nif Line 3a is currently blank.",
    )
    if line_2 is None or line_2 <= dollars(0):
        return no_value(evidence=[form_label, ws_title, line_2_quote])

    deps = semantic_value(
        context,
        "regular_dependents_count",
        type="whole_number",
    )
    if deps is None:
        deps = field(
            context,
            "md.source_documents.2025_form_505.page_1.field_52",
            type="whole_number",
        )
    if deps is None:
        deps = fact(
            context,
            "dependents_count",
            type="whole_number",
            label="Number of dependents",
        )
    if deps is None:
        deps = 0

    is_mfj = (
        field(
            context,
            "md.source_documents.2025_form_505.page_1.field_22",
            type="choice",
        )
        is not None
    )
    personal_count = 1
    if is_mfj:
        personal_count = personal_count + 1
    household_size = personal_count + deps

    line_3_quote = instruction(
        "md.source_documents.2025_nonresident_booklet.section_0041",
        "3. Find the number of persons in your family/household from the chart"
        " that is the\nsame as the number of persons entered on your federal"
        " tax return. Enter\nthe income level that corresponds to the number"
        " of persons in\nyour family/household",
    )
    more_than_8_quote = instruction(
        "md.source_documents.2025_nonresident_booklet.section_0041",
        "For families/households with more\nthan 8 persons, add $5,500 for"
        " each\nadditional person.",
    )

    if household_size <= 8:
        income_level = lookup(
            context,
            "md.form505.poverty_income_guidelines",
            keys=[whole_number(household_size)],
            type="money",
            column="income_level",
        )
    else:
        base_8 = lookup(
            context,
            "md.form505.poverty_income_guidelines",
            keys=[whole_number(8)],
            type="money",
            column="income_level",
        )
        if base_8 is None:
            return no_value(
                evidence=[form_label, ws_title, line_3_quote, more_than_8_quote]
            )
        income_level = base_8 + (household_size - 8) * dollars(5500)

    if income_level is None:
        return no_value(evidence=[form_label, ws_title, line_3_quote])

    line_4 = max(line_1, line_2)
    line_4_quote = instruction(
        "md.source_documents.2025_nonresident_booklet.section_0041",
        "4. Enter the amount from Line 1 or 2, whichever is larger.",
    )
    compare_quote = instruction(
        "md.source_documents.2025_nonresident_booklet.section_0041",
        "Compare Lines 3 and 4. If Line 4 is greater than Line 3, STOP HERE."
        " You do not qualify for this\ncredit. If Line 3 is greater than or"
        " equal to Line 4, continue to Line 5.",
    )

    if line_4 > income_level:
        return no_value(
            evidence=[form_label, ws_title, line_4_quote, compare_quote]
        )

    line_5_quote = instruction(
        "md.source_documents.2025_nonresident_booklet.section_0041",
        "5. Multiply Line 2 by 5% (.05)",
    )
    line_5 = line_2 * 0.05

    nr_md_agi = semantic_value(
        context,
        "nonresident_maryland_adjusted_gross_income",
        type="money",
    )
    int_part = semantic_value(
        context,
        "maryland_income_factor_integer_part",
        type="text",
    )

    fagi_17 = field(context, "md.source_documents.2025_form_505.page_2.field_47", type="money")
    denom = fagi_17 if (fagi_17 is not None and fagi_17 > dollars(0)) else line_1
    if int_part == "1":
        factor = 1.0
    elif nr_md_agi is not None and denom > dollars(0):
        if nr_md_agi <= dollars(0):
            factor = 0.0
        else:
            raw_factor = nr_md_agi / denom
            if raw_factor >= 1.0:
                factor = 1.0
            elif raw_factor <= 0.0:
                factor = 0.0
            else:
                factor = round_rate(raw_factor, 6)
    else:
        factor = 0.0

    line_6_quote = instruction(
        "md.source_documents.2025_nonresident_booklet.section_0041",
        "6. Multiply Line 5 by the Maryland income factor\n(from Line 9\nof"
        " Form 505NR).",
    )
    result_quote = instruction(
        "md.source_documents.2025_nonresident_booklet.section_0041",
        "Enter that amount here and on Line 33 of Form 505.",
    )

    line_6 = round_dollars(line_5 * factor)
    if line_6 <= dollars(0):
        return no_value(
            evidence=[
                form_label,
                ws_title,
                line_5_quote,
                line_6_quote,
                result_quote,
            ]
        )

    return value(
        line_6,
        evidence=[
            form_label,
            embedded("33."),
            ws_title,
            line_1_quote,
            line_2_quote,
            line_3_quote,
            line_4_quote,
            compare_quote,
            line_5_quote,
            line_6_quote,
            result_quote,
        ],
    )

@field_rule(target='md.source_documents.2025_form_505.page_3.field_7', type='money', mode='copied')
def other_income_tax_credits_part_aa(context):
    credit_amount = semantic_value(context, 'part_aa_total_credits', type='money')
    evidence_text = [embedded('34. Other income tax credits for individuals from Part AA, Line 14 of Form 502CR (Attach Form 502CR.).'), embedded('34.'), instruction('md.source_documents.2025_nonresident_booklet.section_0042', 'Line 34. OTHER INCOME TAX CREDITS FOR INDIVIDU\xad\nALS. Enter the total of your personal income tax credits as\nlisted below. Complete and submit Form 502CR with Form 505.')]
    if credit_amount is None:
        return no_value(evidence=[embedded('34. Other income tax credits for individuals from Part AA, Line 14 of Form 502CR (Attach Form 502CR.).'), embedded('34.'), instruction('md.source_documents.2025_nonresident_booklet.section_0042', 'Line 34. OTHER INCOME TAX CREDITS FOR INDIVIDU\xad\nALS. Enter the total of your personal income tax credits as\nlisted below. Complete and submit Form 502CR with Form 505.')])
    return value(credit_amount, evidence=[embedded('34. Other income tax credits for individuals from Part AA, Line 14 of Form 502CR (Attach Form 502CR.).'), embedded('34.'), instruction('md.source_documents.2025_nonresident_booklet.section_0042', 'Line 34. OTHER INCOME TAX CREDITS FOR INDIVIDU\xad\nALS. Enter the total of your personal income tax credits as\nlisted below. Complete and submit Form 502CR with Form 505.')])

@field_rule(target='md.source_documents.2025_form_505.page_3.field_8', type='money', mode='calculated', provides='nonresident_total_credits')
def nonresident_total_credits(context):
    raw_33 = field(context, 'md.source_documents.2025_form_505.page_3.field_6', type='money')
    raw_34 = field(context, 'md.source_documents.2025_form_505.page_3.field_7', type='money')
    evidence_text = [embedded('36. Total credits (Add Lines 33 through 35.).'), embedded('36.')]
    if raw_33 is None and raw_34 is None:
        return no_value(evidence=[embedded('36. Total credits (Add Lines 33 through 35.).'), embedded('36.')])
    amt_33 = field(context, 'md.source_documents.2025_form_505.page_3.field_6', type='money', blank='zero')
    amt_34 = field(context, 'md.source_documents.2025_form_505.page_3.field_7', type='money', blank='zero')
    total = amt_33 + amt_34
    return value(total, evidence=[embedded('36. Total credits (Add Lines 33 through 35.).'), embedded('36.')])

@field_rule(target='md.source_documents.2025_form_505.page_3.field_9', type='money', mode='calculated', provides='nonresident_maryland_tax_after_credits')
def nonresident_maryland_tax_after_credits(context):
    line_32e = field(context, 'md.source_documents.2025_form_505.page_3.field_5', type='money')
    evidence_text = [embedded('37. Maryland tax after credits (Subtract Line 36 from Line 32e.) If less than 0, enter 0.'), embedded('37.')]
    if line_32e is None:
        return no_value(evidence=[embedded('37. Maryland tax after credits (Subtract Line 36 from Line 32e.) If less than 0, enter 0.'), embedded('37.')])
    line_36 = field(context, 'md.source_documents.2025_form_505.page_3.field_8', type='money', blank='zero')
    tax_after_credits = max(dollars(0), line_32e - line_36)
    return value(tax_after_credits, evidence=[embedded('37. Maryland tax after credits (Subtract Line 36 from Line 32e.) If less than 0, enter 0.'), embedded('37.')])

@field_rule(target='md.source_documents.2025_form_505.page_3.field_10', type='money', mode='user_entry')
def contribution_chesapeake_bay_endangered_species_fund(context):
    amount = fact(context, 'contribution_chesapeake_bay_endangered_species_fund', type='money', label='Contribution to Chesapeake Bay and Endangered Species Fund')
    evidence_text = [embedded('38. Contribution to Chesapeake Bay and Endangered Species Fund (See Instruction 21.)'), embedded('38.'), instruction('md.source_documents.2025_nonresident_booklet.section_0043', 'CHESAPEAKE BAY AND ENDANGERED SPECIES FUND\nYou may contribute any amount you wish to this fund. The\namount contributed will reduce your refund or increase your\nbalance due.')]
    if amount is None:
        return no_value(evidence=[embedded('38. Contribution to Chesapeake Bay and Endangered Species Fund (See Instruction 21.)'), embedded('38.'), instruction('md.source_documents.2025_nonresident_booklet.section_0043', 'CHESAPEAKE BAY AND ENDANGERED SPECIES FUND\nYou may contribute any amount you wish to this fund. The\namount contributed will reduce your refund or increase your\nbalance due.')])
    return value(amount, evidence=[embedded('38. Contribution to Chesapeake Bay and Endangered Species Fund (See Instruction 21.)'), embedded('38.'), instruction('md.source_documents.2025_nonresident_booklet.section_0043', 'CHESAPEAKE BAY AND ENDANGERED SPECIES FUND\nYou may contribute any amount you wish to this fund. The\namount contributed will reduce your refund or increase your\nbalance due.')])

@field_rule(target='md.source_documents.2025_form_505.page_3.field_11', type='money', mode='user_entry')
def contribution_developmental_disabilities_services_support_fund(context):
    amount = fact(context, 'contribution_developmental_disabilities_services_support_fund', type='money', label='Contribution to Developmental Disabilities Services and Support Fund')
    evidence_text = [embedded('39. Contribution to Developmental Disabilities Services and Support Fund (See Instruction 21.).'), embedded('39.'), instruction('md.source_documents.2025_nonresident_booklet.section_0043', 'DEVELOPMENTAL DISABILITIES SERVICES AND\nSUPPORT FUND\nYou may contribute any amount you wish to this fund. The\namount contributed will reduce your refund or increase your\nbalance due.')]
    if amount is None:
        return no_value(evidence=[embedded('39. Contribution to Developmental Disabilities Services and Support Fund (See Instruction 21.).'), embedded('39.'), instruction('md.source_documents.2025_nonresident_booklet.section_0043', 'DEVELOPMENTAL DISABILITIES SERVICES AND\nSUPPORT FUND\nYou may contribute any amount you wish to this fund. The\namount contributed will reduce your refund or increase your\nbalance due.')])
    return value(amount, evidence=[embedded('39. Contribution to Developmental Disabilities Services and Support Fund (See Instruction 21.).'), embedded('39.'), instruction('md.source_documents.2025_nonresident_booklet.section_0043', 'DEVELOPMENTAL DISABILITIES SERVICES AND\nSUPPORT FUND\nYou may contribute any amount you wish to this fund. The\namount contributed will reduce your refund or increase your\nbalance due.')])

@field_rule(target='md.source_documents.2025_form_505.page_3.field_12', type='money', mode='user_entry')
def contribution_maryland_cancer_fund(context):
    amount = fact(context, 'contribution_maryland_cancer_fund', type='money', label='Contribution to Maryland Cancer Fund')
    evidence_text = [embedded('40. Contribution to Maryland Cancer Fund (See Instruction 21.). . . . . . . . . . . . 40.'), instruction('md.source_documents.2025_nonresident_booklet.section_0043', 'MARYLAND CANCER FUND\nYou may contribute any amount you wish to this fund. The\namount contributed will reduce your refund or increase your\nbalance due.')]
    if amount is None:
        return no_value(evidence=[embedded('40. Contribution to Maryland Cancer Fund (See Instruction 21.). . . . . . . . . . . . 40.'), instruction('md.source_documents.2025_nonresident_booklet.section_0043', 'MARYLAND CANCER FUND\nYou may contribute any amount you wish to this fund. The\namount contributed will reduce your refund or increase your\nbalance due.')])
    return value(amount, evidence=[embedded('40. Contribution to Maryland Cancer Fund (See Instruction 21.). . . . . . . . . . . . 40.'), instruction('md.source_documents.2025_nonresident_booklet.section_0043', 'MARYLAND CANCER FUND\nYou may contribute any amount you wish to this fund. The\namount contributed will reduce your refund or increase your\nbalance due.')])

@field_rule(target='md.source_documents.2025_form_505.page_3.field_13', type='money', mode='user_entry')
def contribution_fair_campaign_financing_fund(context):
    amount = fact(context, 'contribution_fair_campaign_financing_fund', type='money', label='Contribution to Fair Campaign Financing Fund')
    evidence_text = [embedded('41. Contribution to Fair Campaign Financing Fund (See Instruction 21.). . . . . . . . . . 41.'), instruction('md.source_documents.2025_nonresident_booklet.section_0043', 'FAIR CAMPAIGN FINANCING FUND\nYou may contribute any amount you wish to this fund. The\namount contributed will reduce your refund or increase your\nbalance due.')]
    if amount is None:
        return no_value(evidence=[embedded('41. Contribution to Fair Campaign Financing Fund (See Instruction 21.). . . . . . . . . . 41.'), instruction('md.source_documents.2025_nonresident_booklet.section_0043', 'FAIR CAMPAIGN FINANCING FUND\nYou may contribute any amount you wish to this fund. The\namount contributed will reduce your refund or increase your\nbalance due.')])
    return value(amount, evidence=[embedded('41. Contribution to Fair Campaign Financing Fund (See Instruction 21.). . . . . . . . . . 41.'), instruction('md.source_documents.2025_nonresident_booklet.section_0043', 'FAIR CAMPAIGN FINANCING FUND\nYou may contribute any amount you wish to this fund. The\namount contributed will reduce your refund or increase your\nbalance due.')])

@field_rule(target='md.source_documents.2025_form_505.page_3.field_14', type='money', mode='user_entry')
def contribution_maryland_veterans_trust_fund(context):
    amount = fact(context, 'contribution_maryland_veterans_trust_fund', type='money', label='Contribution to Maryland Veterans Trust Fund')
    evidence_text = [embedded('42. Contribution to Maryland Veterans Trust Fund (See Instruction 21). . . . . . . . . 42.'), instruction('md.source_documents.2025_nonresident_booklet.section_0043', 'MARYLAND VETERANS TRUST FUND\nYou may contribute any amount you wish to this fund. The\namount contributed will reduce your refund or increase your\nbalance due')]
    if amount is None:
        return no_value(evidence=[embedded('42. Contribution to Maryland Veterans Trust Fund (See Instruction 21). . . . . . . . . 42.'), instruction('md.source_documents.2025_nonresident_booklet.section_0043', 'MARYLAND VETERANS TRUST FUND\nYou may contribute any amount you wish to this fund. The\namount contributed will reduce your refund or increase your\nbalance due')])
    return value(amount, evidence=[embedded('42. Contribution to Maryland Veterans Trust Fund (See Instruction 21). . . . . . . . . 42.'), instruction('md.source_documents.2025_nonresident_booklet.section_0043', 'MARYLAND VETERANS TRUST FUND\nYou may contribute any amount you wish to this fund. The\namount contributed will reduce your refund or increase your\nbalance due')])

@field_rule(target='md.source_documents.2025_form_505.page_3.field_15', type='money', mode='calculated', provides='total_maryland_income_tax_and_contributions')
def total_maryland_income_tax_and_contributions(context):
    line_37 = field(context, 'md.source_documents.2025_form_505.page_3.field_9', type='money')
    line_38 = field(context, 'md.source_documents.2025_form_505.page_3.field_10', type='money', blank='zero')
    line_39 = field(context, 'md.source_documents.2025_form_505.page_3.field_11', type='money', blank='zero')
    line_40 = field(context, 'md.source_documents.2025_form_505.page_3.field_12', type='money', blank='zero')
    line_41 = field(context, 'md.source_documents.2025_form_505.page_3.field_13', type='money', blank='zero')
    line_42 = field(context, 'md.source_documents.2025_form_505.page_3.field_14', type='money', blank='zero')
    evidence_text = [embedded('43. Total Maryland income tax and contributions (Add Lines 37 through 42.). . . . . . . . . . . . . . 43.'), instruction('md.source_documents.2025_nonresident_booklet.section_0043', 'Add any contribution amounts from Lines 38 through 42\nto your Maryland tax on Line 37 and enter the total on\nLine 43.')]
    if line_37 is None:
        return no_value(evidence=[embedded('43. Total Maryland income tax and contributions (Add Lines 37 through 42.). . . . . . . . . . . . . . 43.'), instruction('md.source_documents.2025_nonresident_booklet.section_0043', 'Add any contribution amounts from Lines 38 through 42\nto your Maryland tax on Line 37 and enter the total on\nLine 43.')])
    total = line_37 + line_38 + line_39 + line_40 + line_41 + line_42
    return value(total, evidence=[embedded('43. Total Maryland income tax and contributions (Add Lines 37 through 42.). . . . . . . . . . . . . . 43.'), instruction('md.source_documents.2025_nonresident_booklet.section_0043', 'Add any contribution amounts from Lines 38 through 42\nto your Maryland tax on Line 37 and enter the total on\nLine 43.')])

@field_rule(
    target="md.source_documents.2025_form_505.page_3.field_16",
    type="money",
    mode="user_entry",
)
def total_maryland_tax_withheld_dollars(context):
    dollars_val = fact(
        context,
        "total_maryland_tax_withheld.dollars",
        type="money",
        label="Total Maryland tax withheld (Enter total from your W-2 and 1099 forms and attach if MD tax is withheld.).",
    )
    if dollars_val is None:
        return no_value(
            evidence=[
                embedded(
                    "44. Total Maryland tax withheld (Enter total from your W-2 and 1099 forms and attach if MD tax is withheld.). 44."
                )
            ]
        )
    return value(
        dollars_val,
        evidence=[
            embedded(
                "44. Total Maryland tax withheld (Enter total from your W-2 and 1099 forms and attach if MD tax is withheld.). 44."
            )
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505.page_3.field_17",
    type="whole_number",
    mode="user_entry",
)
def total_maryland_tax_withheld_cents(context):
    cents_val = fact(
        context,
        "total_maryland_tax_withheld.cents",
        type="whole_number",
        label="Total Maryland tax withheld (Enter total from your W-2 and 1099 forms and attach if MD tax is withheld.).",
    )
    if cents_val is None:
        return no_value(
            evidence=[
                embedded(
                    "44. Total Maryland tax withheld (Enter total from your W-2 and 1099 forms and attach if MD tax is withheld.). 44."
                )
            ]
        )
    return value(
        cents_val,
        evidence=[
            embedded(
                "44. Total Maryland tax withheld (Enter total from your W-2 and 1099 forms and attach if MD tax is withheld.). 44."
            )
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505.page_3.field_18",
    type="money",
    mode="user_entry",
)
def amount_withheld_on_mw506nrs_dollars(context):
    dollars_val = fact(
        context,
        "amount_withheld_mw506nrs.dollars",
        type="money",
        label="Amount withheld on MW506NRS (Additional documentation required for sale of real property – See Instruction 9.).",
    )
    if dollars_val is None:
        return no_value(
            evidence=[
                embedded(
                    "45. Amount withheld on MW506NRS (Additional documentation required for sale of real property – See Instruction 9.). . ."
                ),
                embedded("45."),
            ]
        )
    return value(
        dollars_val,
        evidence=[
            embedded(
                "45. Amount withheld on MW506NRS (Additional documentation required for sale of real property – See Instruction 9.). . ."
            ),
            embedded("45."),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505.page_3.field_19",
    type="whole_number",
    mode="user_entry",
)
def amount_withheld_on_mw506nrs_cents(context):
    cents_val = fact(
        context,
        "amount_withheld_on_mw506nrs.cents",
        type="whole_number",
        label="Amount withheld on MW506NRS (Additional documentation required for sale of real property – See Instruction 9.).",
    )
    if cents_val is None:
        return no_value(
            evidence=[
                embedded(
                    "45. Amount withheld on MW506NRS (Additional documentation required for sale of real property – See Instruction 9.). . ."
                ),
                embedded("45."),
            ]
        )
    return value(
        cents_val,
        evidence=[
            embedded(
                "45. Amount withheld on MW506NRS (Additional documentation required for sale of real property – See Instruction 9.). . ."
            ),
            embedded("45."),
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505.page_3.field_20",
    type="whole_number",
    mode="user_entry",
)
def estimated_tax_payments_and_credits_dollars(context):
    dollars_val = fact(
        context,
        "estimated_tax_payments_and_credits.dollars",
        type="whole_number",
        label="2025 Estimated tax payments, amount applied from 2024 return, and payments made with an extension request",
    )
    if dollars_val is None:
        return no_value(
            evidence=[
                embedded(
                    "46. 2025 Estimated tax payments, amount applied from 2024 return, and payments made with an extension request ."
                ),
                embedded("46."),
            ]
        )
    return value(
        dollars_val,
        evidence=[
            embedded(
                "46. 2025 Estimated tax payments, amount applied from 2024 return, and payments made with an extension request ."
            ),
            embedded("46."),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505.page_3.field_21",
    type="whole_number",
    mode="user_entry",
)
def estimated_tax_payments_and_credits_cents(context):
    cents_val = fact(
        context,
        "estimated_tax_payments_and_credits.cents",
        type="whole_number",
        label="2025 Estimated tax payments, amount applied from 2024 return, and payments made with an extension request",
    )
    if cents_val is None:
        return no_value(
            evidence=[
                embedded(
                    "46. 2025 Estimated tax payments, amount applied from 2024 return, and payments made with an extension request ."
                ),
                embedded("46."),
            ]
        )
    return value(
        cents_val,
        evidence=[
            embedded(
                "46. 2025 Estimated tax payments, amount applied from 2024 return, and payments made with an extension request ."
            ),
            embedded("46."),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505.page_3.field_22",
    type="whole_number",
    mode="user_entry",
)
def nonresident_tax_paid_by_pass_through_entities_dollars(context):
    dollars_val = fact(
        context,
        "nonresident_tax_paid_by_pass_through_entities.dollars",
        type="whole_number",
        label="Nonresident tax paid by pass-through entities (Attach Maryland Schedule K-1 (510/511).",
    )
    if dollars_val is None:
        return no_value(
            evidence=[
                embedded(
                    "47. Nonresident tax paid by pass-through entities (Attach Maryland Schedule K-1 (510/511)."
                ),
                embedded("47."),
            ]
        )
    return value(
        dollars_val,
        evidence=[
            embedded(
                "47. Nonresident tax paid by pass-through entities (Attach Maryland Schedule K-1 (510/511)."
            ),
            embedded("47."),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505.page_3.field_23",
    type="whole_number",
    mode="user_entry",
)
def nonresident_tax_paid_by_pass_through_entities_cents(context):
    cents_val = fact(
        context,
        "nonresident_tax_paid_by_pass_through_entities.cents",
        type="whole_number",
        label="Nonresident tax paid by pass-through entities (Attach Maryland Schedule K-1 (510/511).",
    )
    if cents_val is None:
        return no_value(
            evidence=[
                embedded(
                    "47. Nonresident tax paid by pass-through entities (Attach Maryland Schedule K-1 (510/511)."
                ),
                embedded("47."),
            ]
        )
    return value(
        cents_val,
        evidence=[
            embedded(
                "47. Nonresident tax paid by pass-through entities (Attach Maryland Schedule K-1 (510/511)."
            ),
            embedded("47."),
        ],
    )

@field_rule(target='md.source_documents.2025_form_505.page_3.field_24', type='whole_number', mode='copied')
def refundable_income_tax_credits_cents(context):
    ev = [embedded('48. Refundable income tax credits from Part CC, Line 10 of Form 502CR (Attach Form 502CR. See Instruction 22.). 48.'), instruction('md.source_documents.2025_nonresident_booklet.section_0044', 'Line 48. REFUNDABLE INCOME TAX CREDITS. Enter the\namount from Line 10, Part CC of Form 502CR.')]
    credit_money = semantic_value(context, 'part_cc_total_refundable_credits', type='money')
    if credit_money is not None:
        d = whole_number(credit_money / dollars(1))
        c = whole_number(round_cents(credit_money - dollars(d)) / cents(1))
        return value(c, evidence=ev)
    credit = fact(context, 'refundable_income_tax_credits', type='whole_number', label='Refundable income tax credits from Part CC, Line 10 of Form 502CR')
    if credit is None:
        return no_value(evidence=ev)
    return value(credit, evidence=ev)

@field_rule(target='md.source_documents.2025_form_505.page_3.field_25', type='whole_number', mode='copied')
def refundable_income_tax_credits_dollars(context):
    ev = [embedded('48. Refundable income tax credits from Part CC, Line 10 of Form 502CR (Attach Form 502CR. See Instruction 22.). 48.'), instruction('md.source_documents.2025_nonresident_booklet.section_0044', 'Line 48. REFUNDABLE INCOME TAX CREDITS. Enter the\namount from Line 10, Part CC of Form 502CR.')]
    credit_money = semantic_value(context, 'part_cc_total_refundable_credits', type='money')
    if credit_money is not None:
        return value(whole_number(credit_money / dollars(1)), evidence=ev)
    credit = fact(context, 'refundable_income_tax_credits', type='whole_number', label='Refundable income tax credits from Part CC, Line 10 of Form 502CR')
    if credit is None:
        return no_value(evidence=ev)
    return value(credit, evidence=ev)

@field_rule(target='md.source_documents.2025_form_505.page_3.field_26', type='whole_number', mode='calculated', provides='nonresident_total_payments_and_credits')
def nonresident_total_payments_and_credits(context):
    raw_16 = field(context, 'md.source_documents.2025_form_505.page_3.field_16', type='money')
    raw_17 = field(context, 'md.source_documents.2025_form_505.page_3.field_17', type='whole_number')
    raw_18 = field(context, 'md.source_documents.2025_form_505.page_3.field_18', type='money')
    raw_19 = field(context, 'md.source_documents.2025_form_505.page_3.field_19', type='whole_number')
    raw_20 = field(context, 'md.source_documents.2025_form_505.page_3.field_20', type='whole_number')
    raw_21 = field(context, 'md.source_documents.2025_form_505.page_3.field_21', type='whole_number')
    raw_22 = field(context, 'md.source_documents.2025_form_505.page_3.field_22', type='whole_number')
    raw_23 = field(context, 'md.source_documents.2025_form_505.page_3.field_23', type='whole_number')
    raw_24 = field(context, 'md.source_documents.2025_form_505.page_3.field_24', type='whole_number')
    raw_25 = field(context, 'md.source_documents.2025_form_505.page_3.field_25', type='whole_number')
    evidence_text = [embedded('49. Total payments and credits (Add Lines 44 through 48.). . . . . . . . . . . . . . . . . . 49.'), instruction('md.source_documents.2025_nonresident_booklet.section_0045', 'Penalty up to 10% may be assessed')]
    if raw_16 is None and raw_17 is None and (raw_18 is None) and (raw_19 is None) and (raw_20 is None) and (raw_21 is None) and (raw_22 is None) and (raw_23 is None) and (raw_24 is None) and (raw_25 is None):
        return no_value(evidence=evidence_text)
    f16 = field(context, 'md.source_documents.2025_form_505.page_3.field_16', type='money', blank='zero')
    c17 = field(context, 'md.source_documents.2025_form_505.page_3.field_17', type='whole_number', blank='zero')
    f18 = field(context, 'md.source_documents.2025_form_505.page_3.field_18', type='money', blank='zero')
    c19 = field(context, 'md.source_documents.2025_form_505.page_3.field_19', type='whole_number', blank='zero')
    d20 = field(context, 'md.source_documents.2025_form_505.page_3.field_20', type='whole_number', blank='zero')
    c21 = field(context, 'md.source_documents.2025_form_505.page_3.field_21', type='whole_number', blank='zero')
    d22 = field(context, 'md.source_documents.2025_form_505.page_3.field_22', type='whole_number', blank='zero')
    c23 = field(context, 'md.source_documents.2025_form_505.page_3.field_23', type='whole_number', blank='zero')
    c24 = field(context, 'md.source_documents.2025_form_505.page_3.field_24', type='whole_number', blank='zero')
    d25 = field(context, 'md.source_documents.2025_form_505.page_3.field_25', type='whole_number', blank='zero')
    d16 = whole_number(f16 / dollars(1))
    d18 = whole_number(f18 / dollars(1))
    dollars_sum = d16 + d18 + d20 + d22 + d25
    cents_sum = c17 + c19 + c21 + c23 + c24
    ten = 10
    hundred = ten * ten
    carry = cents_sum // hundred
    total_dollars = dollars_sum + carry
    return value(whole_number(total_dollars), evidence=evidence_text)

@field_rule(target='md.source_documents.2025_form_505.page_3.field_27', type='whole_number', mode='calculated', provides='total_payments_and_credits_cents')
def total_payments_and_credits_cents(context):
    raw_16 = field(context, 'md.source_documents.2025_form_505.page_3.field_16', type='money')
    raw_17 = field(context, 'md.source_documents.2025_form_505.page_3.field_17', type='whole_number')
    raw_18 = field(context, 'md.source_documents.2025_form_505.page_3.field_18', type='money')
    raw_19 = field(context, 'md.source_documents.2025_form_505.page_3.field_19', type='whole_number')
    raw_20 = field(context, 'md.source_documents.2025_form_505.page_3.field_20', type='whole_number')
    raw_21 = field(context, 'md.source_documents.2025_form_505.page_3.field_21', type='whole_number')
    raw_22 = field(context, 'md.source_documents.2025_form_505.page_3.field_22', type='whole_number')
    raw_23 = field(context, 'md.source_documents.2025_form_505.page_3.field_23', type='whole_number')
    raw_24 = field(context, 'md.source_documents.2025_form_505.page_3.field_24', type='whole_number')
    raw_25 = field(context, 'md.source_documents.2025_form_505.page_3.field_25', type='whole_number')
    evidence_text = [embedded('49. Total payments and credits (Add Lines 44 through 48.). . . . . . . . . . . . . . . . . . 49.'), instruction('md.source_documents.2025_nonresident_booklet.section_0045', 'Penalty up to 10% may be assessed')]
    if raw_16 is None and raw_17 is None and (raw_18 is None) and (raw_19 is None) and (raw_20 is None) and (raw_21 is None) and (raw_22 is None) and (raw_23 is None) and (raw_24 is None) and (raw_25 is None):
        return no_value(evidence=evidence_text)
    c17 = field(context, 'md.source_documents.2025_form_505.page_3.field_17', type='whole_number', blank='zero')
    c19 = field(context, 'md.source_documents.2025_form_505.page_3.field_19', type='whole_number', blank='zero')
    c21 = field(context, 'md.source_documents.2025_form_505.page_3.field_21', type='whole_number', blank='zero')
    c23 = field(context, 'md.source_documents.2025_form_505.page_3.field_23', type='whole_number', blank='zero')
    c24 = field(context, 'md.source_documents.2025_form_505.page_3.field_24', type='whole_number', blank='zero')
    cents_sum = c17 + c19 + c21 + c23 + c24
    ten = 10
    hundred = ten * ten
    rem_cents = cents_sum % hundred
    return value(whole_number(rem_cents), evidence=[embedded('49. Total payments and credits (Add Lines 44 through 48.). . . . . . . . . . . . . . . . . . 49.'), instruction('md.source_documents.2025_nonresident_booklet.section_0045', 'Penalty up to 10% may be assessed')])

@field_rule(target='md.source_documents.2025_form_505.page_3.field_28', type='whole_number', mode='calculated', provides='balance_due_cents')
def balance_due_cents(context):
    evidence_text = [embedded('50. Balance due (If Line 43 is more than Line 49, subtract Line 49 from Line 43.).'), embedded('50.'), instruction('md.source_documents.2025_nonresident_booklet.section_0045', 'Calculate the Balance Due (Line 50) or Overpayment\n(Line 51).')]
    line_43 = field(context, 'md.source_documents.2025_form_505.page_3.field_15', type='money')
    if line_43 is None:
        return no_value(evidence=[embedded('50. Balance due (If Line 43 is more than Line 49, subtract Line 49 from Line 43.).'), embedded('50.'), instruction('md.source_documents.2025_nonresident_booklet.section_0045', 'Calculate the Balance Due (Line 50) or Overpayment\n(Line 51).')])
    line_49_dollars = field(context, 'md.source_documents.2025_form_505.page_3.field_26', type='whole_number', blank='zero')
    line_49_cents = field(context, 'md.source_documents.2025_form_505.page_3.field_27', type='whole_number', blank='zero')
    line_49 = dollars(line_49_dollars) + cents(line_49_cents)
    if line_43 <= line_49:
        return no_value(evidence=[embedded('50. Balance due (If Line 43 is more than Line 49, subtract Line 49 from Line 43.).'), embedded('50.'), instruction('md.source_documents.2025_nonresident_booklet.section_0045', 'Calculate the Balance Due (Line 50) or Overpayment\n(Line 51).')])
    diff = line_43 - line_49
    diff_dollars = whole_number(diff / dollars(1))
    cents_money = diff - dollars(diff_dollars)
    diff_cents = whole_number(round_rate(cents_money / cents(1), 0))
    return value(whole_number(diff_cents), evidence=[embedded('50. Balance due (If Line 43 is more than Line 49, subtract Line 49 from Line 43.).'), embedded('50.'), instruction('md.source_documents.2025_nonresident_booklet.section_0045', 'Calculate the Balance Due (Line 50) or Overpayment\n(Line 51).')])

@field_rule(target='md.source_documents.2025_form_505.page_3.field_29', type='whole_number', mode='calculated', provides='nonresident_balance_due')
def nonresident_balance_due(context):
    evidence_text = [embedded('50. Balance due (If Line 43 is more than Line 49, subtract Line 49 from Line 43.).'), embedded('50.'), instruction('md.source_documents.2025_nonresident_booklet.section_0045', 'Calculate the Balance Due (Line 50) or Overpayment\n(Line 51).')]
    line_43 = field(context, 'md.source_documents.2025_form_505.page_3.field_15', type='money')
    if line_43 is None:
        return no_value(evidence=[embedded('50. Balance due (If Line 43 is more than Line 49, subtract Line 49 from Line 43.).'), embedded('50.'), instruction('md.source_documents.2025_nonresident_booklet.section_0045', 'Calculate the Balance Due (Line 50) or Overpayment\n(Line 51).')])
    line_49_dollars = field(context, 'md.source_documents.2025_form_505.page_3.field_26', type='whole_number', blank='zero')
    line_49_cents = field(context, 'md.source_documents.2025_form_505.page_3.field_27', type='whole_number', blank='zero')
    line_49 = dollars(line_49_dollars) + cents(line_49_cents)
    if line_43 <= line_49:
        return no_value(evidence=[embedded('50. Balance due (If Line 43 is more than Line 49, subtract Line 49 from Line 43.).'), embedded('50.'), instruction('md.source_documents.2025_nonresident_booklet.section_0045', 'Calculate the Balance Due (Line 50) or Overpayment\n(Line 51).')])
    diff = line_43 - line_49
    diff_dollars = whole_number(diff / dollars(1))
    return value(whole_number(diff_dollars), evidence=[embedded('50. Balance due (If Line 43 is more than Line 49, subtract Line 49 from Line 43.).'), embedded('50.'), instruction('md.source_documents.2025_nonresident_booklet.section_0045', 'Calculate the Balance Due (Line 50) or Overpayment\n(Line 51).')])

@field_rule(target='md.source_documents.2025_form_505.page_3.field_30', type='money', mode='calculated', provides='nonresident_overpayment')
def nonresident_overpayment(context):
    evidence_text = [embedded('51. Overpayment (If Line 43 is less than Line 49, subtract Line 43 from Line 49.).'), embedded('51.'), instruction('md.source_documents.2025_nonresident_booklet.section_0045', 'Calculate the Balance Due (Line 50) or Overpayment\n(Line 51).')]
    line_43 = field(context, 'md.source_documents.2025_form_505.page_3.field_15', type='money')
    if line_43 is None:
        return no_value(evidence=[embedded('51. Overpayment (If Line 43 is less than Line 49, subtract Line 43 from Line 49.).'), embedded('51.'), instruction('md.source_documents.2025_nonresident_booklet.section_0045', 'Calculate the Balance Due (Line 50) or Overpayment\n(Line 51).')])
    line_49_dollars = field(context, 'md.source_documents.2025_form_505.page_3.field_26', type='whole_number', blank='zero')
    line_49_cents = field(context, 'md.source_documents.2025_form_505.page_3.field_27', type='whole_number', blank='zero')
    line_49 = dollars(line_49_dollars) + cents(line_49_cents)
    if line_43 >= line_49:
        return no_value(evidence=[embedded('51. Overpayment (If Line 43 is less than Line 49, subtract Line 43 from Line 49.).'), embedded('51.'), instruction('md.source_documents.2025_nonresident_booklet.section_0045', 'Calculate the Balance Due (Line 50) or Overpayment\n(Line 51).')])
    diff = line_49 - line_43
    diff_dollars = whole_number(diff / dollars(1))
    return value(dollars(diff_dollars), evidence=[embedded('51. Overpayment (If Line 43 is less than Line 49, subtract Line 43 from Line 49.).'), embedded('51.'), instruction('md.source_documents.2025_nonresident_booklet.section_0045', 'Calculate the Balance Due (Line 50) or Overpayment\n(Line 51).')])

@field_rule(target='md.source_documents.2025_form_505.page_3.field_31', type='money', mode='calculated', provides='overpayment_cents')
def overpayment_cents(context):
    evidence_text = [embedded('51. Overpayment (If Line 43 is less than Line 49, subtract Line 43 from Line 49.).'), embedded('51.'), instruction('md.source_documents.2025_nonresident_booklet.section_0045', 'Calculate the Balance Due (Line 50) or Overpayment\n(Line 51).')]
    line_43 = field(context, 'md.source_documents.2025_form_505.page_3.field_15', type='money')
    if line_43 is None:
        return no_value(evidence=[embedded('51. Overpayment (If Line 43 is less than Line 49, subtract Line 43 from Line 49.).'), embedded('51.'), instruction('md.source_documents.2025_nonresident_booklet.section_0045', 'Calculate the Balance Due (Line 50) or Overpayment\n(Line 51).')])
    line_49_dollars = field(context, 'md.source_documents.2025_form_505.page_3.field_26', type='whole_number', blank='zero')
    line_49_cents = field(context, 'md.source_documents.2025_form_505.page_3.field_27', type='whole_number', blank='zero')
    line_49 = dollars(line_49_dollars) + cents(line_49_cents)
    if line_43 >= line_49:
        return no_value(evidence=[embedded('51. Overpayment (If Line 43 is less than Line 49, subtract Line 43 from Line 49.).'), embedded('51.'), instruction('md.source_documents.2025_nonresident_booklet.section_0045', 'Calculate the Balance Due (Line 50) or Overpayment\n(Line 51).')])
    diff = line_49 - line_43
    diff_dollars = whole_number(diff / dollars(1))
    cents_money = diff - dollars(diff_dollars)
    return value(cents_money, evidence=[embedded('51. Overpayment (If Line 43 is less than Line 49, subtract Line 43 from Line 49.).'), embedded('51.'), instruction('md.source_documents.2025_nonresident_booklet.section_0045', 'Calculate the Balance Due (Line 50) or Overpayment\n(Line 51).')])

@field_rule(target='md.source_documents.2025_form_505.page_3.field_32', type='money', mode='user_entry')
def overpayment_applied_to_estimated_tax_dollars(context):
    val = fact(context, 'overpayment_applied_to_estimated_tax.dollars', type='money', label='Amount of overpayment TO BE APPLIED TO 2026 ESTIMATED TAX')
    evidence_text = [embedded('52. Amount of overpayment TO\u2008BE\u2008APPLIED\u2008TO 2026 ESTIMATED\u2008TAX'), embedded('52.')]
    if val is None:
        return no_value(evidence=[embedded('52. Amount of overpayment TO\u2008BE\u2008APPLIED\u2008TO 2026 ESTIMATED\u2008TAX'), embedded('52.')])
    return value(val, evidence=[embedded('52. Amount of overpayment TO\u2008BE\u2008APPLIED\u2008TO 2026 ESTIMATED\u2008TAX'), embedded('52.')])

@field_rule(target='md.source_documents.2025_form_505.page_3.field_33', type='money', mode='user_entry')
def overpayment_applied_to_estimated_tax_cents(context):
    val = fact(context, 'overpayment_applied_to_estimated_tax.cents', type='money', label='Amount of overpayment TO BE APPLIED TO 2026 ESTIMATED TAX')
    evidence_text = [embedded('52. Amount of overpayment TO\u2008BE\u2008APPLIED\u2008TO 2026 ESTIMATED\u2008TAX'), embedded('52.')]
    if val is None:
        return no_value(evidence=[embedded('52. Amount of overpayment TO\u2008BE\u2008APPLIED\u2008TO 2026 ESTIMATED\u2008TAX'), embedded('52.')])
    return value(val, evidence=[embedded('52. Amount of overpayment TO\u2008BE\u2008APPLIED\u2008TO 2026 ESTIMATED\u2008TAX'), embedded('52.')])

@field_rule(target='md.source_documents.2025_form_505.page_3.field_34', type='money', mode='calculated', provides='form_505_refund_amount')
def form_505_refund_amount(context):
    evidence_text = [embedded('53. Amount of overpayment TO\u2008BE\u2008REFUNDED\u2008TO\u2008YOU\u2008(Subtract Line 52 from Line 51.) See Line 56 . REFUND 53.'), embedded('53.'), instruction('md.source_documents.2025_nonresident_booklet.section_0045', 'Subtract Lines 52 and 54 from your over\xadpayment (Line 51). This\nis the amount of your refund. Write this amount on Line 53.')]
    raw_51_dollars = field(context, 'md.source_documents.2025_form_505.page_3.field_30', type='money')
    raw_51_cents = field(context, 'md.source_documents.2025_form_505.page_3.field_31', type='money')
    if raw_51_dollars is None and raw_51_cents is None:
        return no_value(evidence=[embedded('53. Amount of overpayment TO\u2008BE\u2008REFUNDED\u2008TO\u2008YOU\u2008(Subtract Line 52 from Line 51.) See Line 56 . REFUND 53.'), embedded('53.'), instruction('md.source_documents.2025_nonresident_booklet.section_0045', 'Subtract Lines 52 and 54 from your over\xadpayment (Line 51). This\nis the amount of your refund. Write this amount on Line 53.')])
    line_51_dollars = field(context, 'md.source_documents.2025_form_505.page_3.field_30', type='money', blank='zero')
    line_51_cents = field(context, 'md.source_documents.2025_form_505.page_3.field_31', type='money', blank='zero')
    total_line_51 = line_51_dollars + line_51_cents
    line_52_dollars = field(context, 'md.source_documents.2025_form_505.page_3.field_32', type='money', blank='zero')
    line_52_cents = field(context, 'md.source_documents.2025_form_505.page_3.field_33', type='money', blank='zero')
    total_line_52 = line_52_dollars + line_52_cents
    line_54_dollars = field(context, 'md.source_documents.2025_form_505.page_3.field_40', type='money', blank='zero')
    line_54_cents = field(context, 'md.source_documents.2025_form_505.page_3.field_41', type='money', blank='zero')
    total_deduct = total_line_52 + line_54_dollars + line_54_cents
    if total_line_51 < total_deduct:
        diff = dollars(0)
    else:
        diff = total_line_51 - total_deduct
    diff_dollars = whole_number(diff / dollars(1))
    return value(dollars(diff_dollars), evidence=[embedded('53. Amount of overpayment TO\u2008BE\u2008REFUNDED\u2008TO\u2008YOU\u2008(Subtract Line 52 from Line 51.) See Line 56 . REFUND 53.'), embedded('53.'), instruction('md.source_documents.2025_nonresident_booklet.section_0045', 'Subtract Lines 52 and 54 from your over\xadpayment (Line 51). This\nis the amount of your refund. Write this amount on Line 53.')])

@field_rule(target='md.source_documents.2025_form_505.page_3.field_35', type='money', mode='calculated', provides='refund_amount_cents')
def refund_amount_cents(context):
    evidence_text = [embedded('53. Amount of overpayment TO\u2008BE\u2008REFUNDED\u2008TO\u2008YOU\u2008(Subtract Line 52 from Line 51.) See Line 56 . REFUND 53.'), embedded('53.'), instruction('md.source_documents.2025_nonresident_booklet.section_0045', 'Subtract Lines 52 and 54 from your over\xadpayment (Line 51). This\nis the amount of your refund. Write this amount on Line 53.')]
    raw_51_dollars = field(context, 'md.source_documents.2025_form_505.page_3.field_30', type='money')
    raw_51_cents = field(context, 'md.source_documents.2025_form_505.page_3.field_31', type='money')
    if raw_51_dollars is None and raw_51_cents is None:
        return no_value(evidence=[embedded('53. Amount of overpayment TO\u2008BE\u2008REFUNDED\u2008TO\u2008YOU\u2008(Subtract Line 52 from Line 51.) See Line 56 . REFUND 53.'), embedded('53.'), instruction('md.source_documents.2025_nonresident_booklet.section_0045', 'Subtract Lines 52 and 54 from your over\xadpayment (Line 51). This\nis the amount of your refund. Write this amount on Line 53.')])
    line_51_dollars = field(context, 'md.source_documents.2025_form_505.page_3.field_30', type='money', blank='zero')
    line_51_cents = field(context, 'md.source_documents.2025_form_505.page_3.field_31', type='money', blank='zero')
    total_line_51 = line_51_dollars + line_51_cents
    line_52_dollars = field(context, 'md.source_documents.2025_form_505.page_3.field_32', type='money', blank='zero')
    line_52_cents = field(context, 'md.source_documents.2025_form_505.page_3.field_33', type='money', blank='zero')
    total_line_52 = line_52_dollars + line_52_cents
    line_54_dollars = field(context, 'md.source_documents.2025_form_505.page_3.field_40', type='money', blank='zero')
    line_54_cents = field(context, 'md.source_documents.2025_form_505.page_3.field_41', type='money', blank='zero')
    total_deduct = total_line_52 + line_54_dollars + line_54_cents
    if total_line_51 < total_deduct:
        diff = dollars(0)
    else:
        diff = total_line_51 - total_deduct
    diff_dollars = whole_number(diff / dollars(1))
    cents_money = diff - dollars(diff_dollars)
    return value(cents_money, evidence=[embedded('53. Amount of overpayment TO\u2008BE\u2008REFUNDED\u2008TO\u2008YOU\u2008(Subtract Line 52 from Line 51.) See Line 56 . REFUND 53.'), embedded('53.'), instruction('md.source_documents.2025_nonresident_booklet.section_0045', 'Subtract Lines 52 and 54 from your over\xadpayment (Line 51). This\nis the amount of your refund. Write this amount on Line 53.')])

@field_rule(target='md.source_documents.2025_form_505.page_3.field_36', type='money', mode='copied')
def interest_charges_from_form_502up_cents(context):
    total_interest = semantic_value(context, 'md.form502up.total_interest', type='money')
    evidence_text = [embedded('54. Interest charges from Form 502UP'), instruction('md.source_documents.2025_nonresident_booklet.section_0045', 'If you owe interest, then complete Form 502UP and write the\namount of interest (Line 18 of Form 502UP) on Line 54 in the\nappropriate box.')]
    if total_interest is None:
        return no_value(evidence=[embedded('54. Interest charges from Form 502UP'), instruction('md.source_documents.2025_nonresident_booklet.section_0045', 'If you owe interest, then complete Form 502UP and write the\namount of interest (Line 18 of Form 502UP) on Line 54 in the\nappropriate box.')])
    dollars_val = dollars(whole_number(total_interest / dollars(1)))
    cents_val = total_interest - dollars_val
    return value(cents_val, evidence=[embedded('54. Interest charges from Form 502UP'), instruction('md.source_documents.2025_nonresident_booklet.section_0045', 'If you owe interest, then complete Form 502UP and write the\namount of interest (Line 18 of Form 502UP) on Line 54 in the\nappropriate box.')])

@field_rule(target='md.source_documents.2025_form_505.page_3.field_37', type='money', mode='copied')
def interest_charges_from_form_502up_dollars(context):
    total_interest = semantic_value(context, 'md.form502up.total_interest', type='money')
    evidence_text = [embedded('54. Interest charges from Form 502UP'), instruction('md.source_documents.2025_nonresident_booklet.section_0045', 'If you owe interest, then complete Form 502UP and write the\namount of interest (Line 18 of Form 502UP) on Line 54 in the\nappropriate box.')]
    if total_interest is None:
        return no_value(evidence=[embedded('54. Interest charges from Form 502UP'), instruction('md.source_documents.2025_nonresident_booklet.section_0045', 'If you owe interest, then complete Form 502UP and write the\namount of interest (Line 18 of Form 502UP) on Line 54 in the\nappropriate box.')])
    dollars_val = dollars(whole_number(total_interest / dollars(1)))
    return value(dollars_val, evidence=[embedded('54. Interest charges from Form 502UP'), instruction('md.source_documents.2025_nonresident_booklet.section_0045', 'If you owe interest, then complete Form 502UP and write the\namount of interest (Line 18 of Form 502UP) on Line 54 in the\nappropriate box.')])

@field_rule(target='md.source_documents.2025_form_505.page_3.field_38', type='money', mode='user_entry')
def interest_charges_for_late_filing_dollars(context):
    amount = fact(context, 'late_filing_interest.dollars', type='money', label='or for late filing')
    evidence_text = [embedded('or for late filing'), instruction('md.source_documents.2025_nonresident_booklet.section_0045', 'INTEREST FOR LATE FILING\nInterest is due at the rate of 10.8133% annually or 0.9011% per\nmonth for any month or part of a month that a tax is paid after\nthe original due date of the 2025 return but before January 1,\n2027.')]
    if amount is None:
        return no_value(evidence=[embedded('or for late filing'), instruction('md.source_documents.2025_nonresident_booklet.section_0045', 'INTEREST FOR LATE FILING\nInterest is due at the rate of 10.8133% annually or 0.9011% per\nmonth for any month or part of a month that a tax is paid after\nthe original due date of the 2025 return but before January 1,\n2027.')])
    return value(amount, evidence=[embedded('or for late filing'), instruction('md.source_documents.2025_nonresident_booklet.section_0045', 'INTEREST FOR LATE FILING\nInterest is due at the rate of 10.8133% annually or 0.9011% per\nmonth for any month or part of a month that a tax is paid after\nthe original due date of the 2025 return but before January 1,\n2027.')])

@field_rule(target='md.source_documents.2025_form_505.page_3.field_39', type='money', mode='user_entry')
def interest_charges_for_late_filing_cents(context):
    amount = fact(context, 'late_filing_interest.cents', type='money', label='or for late filing')
    evidence_text = [embedded('or for late filing'), instruction('md.source_documents.2025_nonresident_booklet.section_0045', 'INTEREST FOR LATE FILING\nInterest is due at the rate of 10.8133% annually or 0.9011% per\nmonth for any month or part of a month that a tax is paid after\nthe original due date of the 2025 return but before January 1,\n2027.')]
    if amount is None:
        return no_value(evidence=[embedded('or for late filing'), instruction('md.source_documents.2025_nonresident_booklet.section_0045', 'INTEREST FOR LATE FILING\nInterest is due at the rate of 10.8133% annually or 0.9011% per\nmonth for any month or part of a month that a tax is paid after\nthe original due date of the 2025 return but before January 1,\n2027.')])
    return value(amount, evidence=[embedded('or for late filing'), instruction('md.source_documents.2025_nonresident_booklet.section_0045', 'INTEREST FOR LATE FILING\nInterest is due at the rate of 10.8133% annually or 0.9011% per\nmonth for any month or part of a month that a tax is paid after\nthe original due date of the 2025 return but before January 1,\n2027.')])

@field_rule(target='md.source_documents.2025_form_505.page_3.field_40', type='money', mode='calculated', provides='form_505_total_interest_charges')
def form_505_total_interest_charges_dollars(context):
    raw_up_cents = field(context, 'md.source_documents.2025_form_505.page_3.field_36', type='money')
    raw_up_dollars = field(context, 'md.source_documents.2025_form_505.page_3.field_37', type='money')
    raw_late_dollars = field(context, 'md.source_documents.2025_form_505.page_3.field_38', type='money')
    raw_late_cents = field(context, 'md.source_documents.2025_form_505.page_3.field_39', type='money')
    evidence_text = [embedded('54. Interest charges from Form 502UP'), embedded('or for late filing'), embedded('54.'), instruction('md.source_documents.2025_nonresident_booklet.section_0045', 'TOTAL INTEREST\nEnter the total of interest for underpayment of estimated tax\nand interest for late filing on Line 54 of Form 505.')]
    if raw_up_cents is None and raw_up_dollars is None and (raw_late_dollars is None) and (raw_late_cents is None):
        return no_value(evidence=[embedded('54. Interest charges from Form 502UP'), embedded('or for late filing'), embedded('54.'), instruction('md.source_documents.2025_nonresident_booklet.section_0045', 'TOTAL INTEREST\nEnter the total of interest for underpayment of estimated tax\nand interest for late filing on Line 54 of Form 505.')])
    up_cents = field(context, 'md.source_documents.2025_form_505.page_3.field_36', type='money', blank='zero')
    up_dollars = field(context, 'md.source_documents.2025_form_505.page_3.field_37', type='money', blank='zero')
    late_dollars = field(context, 'md.source_documents.2025_form_505.page_3.field_38', type='money', blank='zero')
    late_cents = field(context, 'md.source_documents.2025_form_505.page_3.field_39', type='money', blank='zero')
    total_interest = up_dollars + up_cents + late_dollars + late_cents
    total_dollars = dollars(whole_number(total_interest / dollars(1)))
    return value(total_dollars, evidence=[embedded('54. Interest charges from Form 502UP'), embedded('or for late filing'), embedded('54.'), instruction('md.source_documents.2025_nonresident_booklet.section_0045', 'TOTAL INTEREST\nEnter the total of interest for underpayment of estimated tax\nand interest for late filing on Line 54 of Form 505.')])

@field_rule(target='md.source_documents.2025_form_505.page_3.field_41', type='money', mode='calculated', provides='total_interest_charges_cents')
def total_interest_charges_cents(context):
    raw_up_cents = field(context, 'md.source_documents.2025_form_505.page_3.field_36', type='money')
    raw_up_dollars = field(context, 'md.source_documents.2025_form_505.page_3.field_37', type='money')
    raw_late_dollars = field(context, 'md.source_documents.2025_form_505.page_3.field_38', type='money')
    raw_late_cents = field(context, 'md.source_documents.2025_form_505.page_3.field_39', type='money')
    evidence_text = [embedded('54. Interest charges from Form 502UP'), embedded('or for late filing'), embedded('54.'), instruction('md.source_documents.2025_nonresident_booklet.section_0045', 'TOTAL INTEREST\nEnter the total of interest for underpayment of estimated tax\nand interest for late filing on Line 54 of Form 505.')]
    if raw_up_cents is None and raw_up_dollars is None and (raw_late_dollars is None) and (raw_late_cents is None):
        return no_value(evidence=[embedded('54. Interest charges from Form 502UP'), embedded('or for late filing'), embedded('54.'), instruction('md.source_documents.2025_nonresident_booklet.section_0045', 'TOTAL INTEREST\nEnter the total of interest for underpayment of estimated tax\nand interest for late filing on Line 54 of Form 505.')])
    up_cents = field(context, 'md.source_documents.2025_form_505.page_3.field_36', type='money', blank='zero')
    up_dollars = field(context, 'md.source_documents.2025_form_505.page_3.field_37', type='money', blank='zero')
    late_dollars = field(context, 'md.source_documents.2025_form_505.page_3.field_38', type='money', blank='zero')
    late_cents = field(context, 'md.source_documents.2025_form_505.page_3.field_39', type='money', blank='zero')
    total_interest = up_dollars + up_cents + late_dollars + late_cents
    total_dollars = dollars(whole_number(total_interest / dollars(1)))
    cents_money = total_interest - total_dollars
    return value(cents_money, evidence=[embedded('54. Interest charges from Form 502UP'), embedded('or for late filing'), embedded('54.'), instruction('md.source_documents.2025_nonresident_booklet.section_0045', 'TOTAL INTEREST\nEnter the total of interest for underpayment of estimated tax\nand interest for late filing on Line 54 of Form 505.')])

@field_rule(target='md.source_documents.2025_form_505.page_3.field_42', type='boolean', mode='user_entry')
def attaching_form_502up(context):
    attached = fact(context, 'attaching_form_502up', type='boolean', label='Check here if you are attaching Form 502UP.')
    evidence_text = [embedded('Check here'), embedded('if you are attaching Form 502UP.'), instruction('md.source_documents.2025_nonresident_booklet.section_0045', 'Attach Form 502UP.')]
    if attached is None:
        return no_value(evidence=[embedded('Check here'), embedded('if you are attaching Form 502UP.'), instruction('md.source_documents.2025_nonresident_booklet.section_0045', 'Attach Form 502UP.')])
    return value(attached, evidence=[embedded('Check here'), embedded('if you are attaching Form 502UP.'), instruction('md.source_documents.2025_nonresident_booklet.section_0045', 'Attach Form 502UP.')])

@field_rule(target='md.source_documents.2025_form_505.page_3.field_43', type='money', mode='calculated', provides='nonresident_total_amount_due')
def nonresident_total_amount_due(context):
    evidence_text = [embedded('55. TOTAL AMOUNT DUE (Add Line 50 and Line 54.)'), embedded('55.'), instruction('md.source_documents.2025_nonresident_booklet.section_0045', 'BALANCE DUE\nIf you have a balance due on Line 50, add this amount to any\namount on Line 54. Enter the total on Line 55.')]
    line_50_d = field(context, 'md.source_documents.2025_form_505.page_3.field_29', type='whole_number')
    line_50_c = field(context, 'md.source_documents.2025_form_505.page_3.field_28', type='whole_number')
    line_54_d = field(context, 'md.source_documents.2025_form_505.page_3.field_40', type='money')
    line_54_c = field(context, 'md.source_documents.2025_form_505.page_3.field_41', type='money')
    if line_50_d is None and line_50_c is None and (line_54_d is None) and (line_54_c is None):
        return no_value(evidence=[embedded('55. TOTAL AMOUNT DUE (Add Line 50 and Line 54.)'), embedded('55.'), instruction('md.source_documents.2025_nonresident_booklet.section_0045', 'BALANCE DUE\nIf you have a balance due on Line 50, add this amount to any\namount on Line 54. Enter the total on Line 55.')])
    if line_50_d is not None or line_50_c is not None:
        amt_50 = dollars(field(context, 'md.source_documents.2025_form_505.page_3.field_29', type='whole_number', blank='zero')) + cents(field(context, 'md.source_documents.2025_form_505.page_3.field_28', type='whole_number', blank='zero'))
        amt_54 = field(context, 'md.source_documents.2025_form_505.page_3.field_40', type='money', blank='zero') + field(context, 'md.source_documents.2025_form_505.page_3.field_41', type='money', blank='zero')
        total_due = amt_50 + amt_54
    else:
        amt_54 = field(context, 'md.source_documents.2025_form_505.page_3.field_40', type='money', blank='zero') + field(context, 'md.source_documents.2025_form_505.page_3.field_41', type='money', blank='zero')
        amt_51 = field(context, 'md.source_documents.2025_form_505.page_3.field_30', type='money', blank='zero') + field(context, 'md.source_documents.2025_form_505.page_3.field_31', type='money', blank='zero')
        if amt_54 > amt_51:
            total_due = amt_54 - amt_51
        else:
            return no_value(evidence=[embedded('55. TOTAL AMOUNT DUE (Add Line 50 and Line 54.)'), embedded('55.'), instruction('md.source_documents.2025_nonresident_booklet.section_0045', 'BALANCE DUE\nIf you have a balance due on Line 50, add this amount to any\namount on Line 54. Enter the total on Line 55.')])
    if total_due <= dollars(0):
        return no_value(evidence=[embedded('55. TOTAL AMOUNT DUE (Add Line 50 and Line 54.)'), embedded('55.'), instruction('md.source_documents.2025_nonresident_booklet.section_0045', 'BALANCE DUE\nIf you have a balance due on Line 50, add this amount to any\namount on Line 54. Enter the total on Line 55.')])
    diff_dollars = whole_number(total_due / dollars(1))
    return value(dollars(diff_dollars), evidence=[embedded('55. TOTAL AMOUNT DUE (Add Line 50 and Line 54.)'), embedded('55.'), instruction('md.source_documents.2025_nonresident_booklet.section_0045', 'BALANCE DUE\nIf you have a balance due on Line 50, add this amount to any\namount on Line 54. Enter the total on Line 55.')])

@field_rule(target='md.source_documents.2025_form_505.page_3.field_44', type='money', mode='calculated', provides='total_amount_due_cents')
def total_amount_due_cents(context):
    evidence_text = [embedded('55. TOTAL AMOUNT DUE (Add Line 50 and Line 54.)'), embedded('55.'), instruction('md.source_documents.2025_nonresident_booklet.section_0045', 'BALANCE DUE\nIf you have a balance due on Line 50, add this amount to any\namount on Line 54. Enter the total on Line 55.')]
    line_50_d = field(context, 'md.source_documents.2025_form_505.page_3.field_29', type='whole_number')
    line_50_c = field(context, 'md.source_documents.2025_form_505.page_3.field_28', type='whole_number')
    line_54_d = field(context, 'md.source_documents.2025_form_505.page_3.field_40', type='money')
    line_54_c = field(context, 'md.source_documents.2025_form_505.page_3.field_41', type='money')
    if line_50_d is None and line_50_c is None and (line_54_d is None) and (line_54_c is None):
        return no_value(evidence=[embedded('55. TOTAL AMOUNT DUE (Add Line 50 and Line 54.)'), embedded('55.'), instruction('md.source_documents.2025_nonresident_booklet.section_0045', 'BALANCE DUE\nIf you have a balance due on Line 50, add this amount to any\namount on Line 54. Enter the total on Line 55.')])
    if line_50_d is not None or line_50_c is not None:
        amt_50 = dollars(field(context, 'md.source_documents.2025_form_505.page_3.field_29', type='whole_number', blank='zero')) + cents(field(context, 'md.source_documents.2025_form_505.page_3.field_28', type='whole_number', blank='zero'))
        amt_54 = field(context, 'md.source_documents.2025_form_505.page_3.field_40', type='money', blank='zero') + field(context, 'md.source_documents.2025_form_505.page_3.field_41', type='money', blank='zero')
        total_due = amt_50 + amt_54
    else:
        amt_54 = field(context, 'md.source_documents.2025_form_505.page_3.field_40', type='money', blank='zero') + field(context, 'md.source_documents.2025_form_505.page_3.field_41', type='money', blank='zero')
        amt_51 = field(context, 'md.source_documents.2025_form_505.page_3.field_30', type='money', blank='zero') + field(context, 'md.source_documents.2025_form_505.page_3.field_31', type='money', blank='zero')
        if amt_54 > amt_51:
            total_due = amt_54 - amt_51
        else:
            return no_value(evidence=[embedded('55. TOTAL AMOUNT DUE (Add Line 50 and Line 54.)'), embedded('55.'), instruction('md.source_documents.2025_nonresident_booklet.section_0045', 'BALANCE DUE\nIf you have a balance due on Line 50, add this amount to any\namount on Line 54. Enter the total on Line 55.')])
    if total_due <= dollars(0):
        return no_value(evidence=[embedded('55. TOTAL AMOUNT DUE (Add Line 50 and Line 54.)'), embedded('55.'), instruction('md.source_documents.2025_nonresident_booklet.section_0045', 'BALANCE DUE\nIf you have a balance due on Line 50, add this amount to any\namount on Line 54. Enter the total on Line 55.')])
    diff_dollars = whole_number(total_due / dollars(1))
    cents_money = total_due - dollars(diff_dollars)
    return value(cents_money, evidence=[embedded('55. TOTAL AMOUNT DUE (Add Line 50 and Line 54.)'), embedded('55.'), instruction('md.source_documents.2025_nonresident_booklet.section_0045', 'BALANCE DUE\nIf you have a balance due on Line 50, add this amount to any\namount on Line 54. Enter the total on Line 55.')])

@field_rule(target='md.source_documents.2025_form_505.page_3.field_45', type='text', mode='copied')
def page_3_primary_name(context):
    name = fact(context, 'primary_name', type='text', label='Name')
    if name is None:
        return no_value(evidence=[embedded('Name')])
    return value(name, evidence=[embedded('Name')])

@field_rule(target='md.source_documents.2025_form_505.page_3.field_46', type='text', mode='copied')
def page_3_primary_ssn(context):
    ssn = fact(context, 'taxpayer_ssn', type='text', label='SSN')
    if ssn is None:
        return no_value(evidence=[embedded('SSN')])
    return value(ssn, evidence=[embedded('SSN')])

@field_rule(target='md.source_documents.2025_form_505.page_3.field_47', type='boolean', mode='user_entry')
def direct_deposit_authorize(context):
    auth = fact(context, 'direct_deposit_authorize', type='boolean', label='Check here if you authorize the State of Maryland to issue your refund by direct deposit.')
    evidence_text = [embedded('Check here if you authorize the State of Maryland to issue your refund by direct deposit.')]
    if auth is None:
        return no_value(evidence=[embedded('Check here if you authorize the State of Maryland to issue your refund by direct deposit.')])
    return value(auth, evidence=[embedded('Check here if you authorize the State of Maryland to issue your refund by direct deposit.')])

@field_rule(target='md.source_documents.2025_form_505.page_3.field_48', type='boolean', mode='user_entry')
def direct_deposit_foreign_account(context):
    foreign_account = fact(context, 'direct_deposit_foreign_account', type='boolean', label='Check here if this refund will go to an account outside of the United States.')
    evidence_text = [embedded('Check here if this refund will go to an account outside of the United States.'), instruction('md.source_documents.2025_nonresident_booklet.section_0046', 'To comply with banking and National Automated Clearing\nHouse Association (NACHA) rules, we ask you to indicate by\nchecking the appropriate box on your return if the state refund\nis going to an account outside the United States.')]
    if foreign_account is None:
        return no_value(evidence=[embedded('Check here if this refund will go to an account outside of the United States.'), instruction('md.source_documents.2025_nonresident_booklet.section_0046', 'To comply with banking and National Automated Clearing\nHouse Association (NACHA) rules, we ask you to indicate by\nchecking the appropriate box on your return if the state refund\nis going to an account outside the United States.')])
    return value(foreign_account, evidence=[embedded('Check here if this refund will go to an account outside of the United States.'), instruction('md.source_documents.2025_nonresident_booklet.section_0046', 'To comply with banking and National Automated Clearing\nHouse Association (NACHA) rules, we ask you to indicate by\nchecking the appropriate box on your return if the state refund\nis going to an account outside the United States.')])

@field_rule(target='md.source_documents.2025_form_505.page_3.field_49', type='choice', mode='choice')
def direct_deposit_account_type_checking(context):
    refund_amt = field(context, "md.source_documents.2025_form_505.page_3.field_34", type="money")
    if refund_amt is None or refund_amt <= dollars(0):
        return no_value()
    account_type = choice(context, 'direct_deposit_account_type', label='Type of account', options={'checking': 'Checking', 'savings': 'Savings'})
    evidence_text = [embedded('56a. Type of account:'), embedded('Checking')]
    if account_type == 'checking':
        return value('checking', evidence=[embedded('56a. Type of account:'), embedded('Checking')])
    return no_value(evidence=[embedded('56a. Type of account:'), embedded('Checking')])

@field_rule(target='md.source_documents.2025_form_505.page_3.field_50', type='choice', mode='choice')
def direct_deposit_account_type_savings(context):
    refund_amt = field(context, "md.source_documents.2025_form_505.page_3.field_34", type="money")
    if refund_amt is None or refund_amt <= dollars(0):
        return no_value()
    account_type = choice(context, 'direct_deposit_account_type', label='Type of account', options={'checking': 'Checking', 'savings': 'Savings'})
    evidence_text = [embedded('56a. Type of account:'), embedded('Savings')]
    if account_type == 'savings':
        return value('savings', evidence=[embedded('56a. Type of account:'), embedded('Savings')])
    return no_value(evidence=[embedded('56a. Type of account:'), embedded('Savings')])

@field_rule(target='md.source_documents.2025_form_505.page_3.field_51', type='text', mode='user_entry')
def direct_deposit_routing_number(context):
    routing = fact(context, 'direct_deposit_routing_number', type='text', label='56b. Routing Number (9-digits)')
    evidence_text = [embedded('56b. Routing Number (9-digits)')]
    if routing is None:
        return no_value(evidence=[embedded('56b. Routing Number (9-digits)')])
    return value(routing, evidence=[embedded('56b. Routing Number (9-digits)')])

@field_rule(target='md.source_documents.2025_form_505.page_3.field_52', type='text', mode='user_entry')
def direct_deposit_account_number(context):
    account_num = fact(context, 'direct_deposit_account_number', type='text', label='56c. Account Number:')
    evidence_text = [embedded('56c. Account Number:')]
    if account_num is None:
        return no_value(evidence=[embedded('56c. Account Number:')])
    return value(account_num, evidence=[embedded('56c. Account Number:')])

@field_rule(target='md.source_documents.2025_form_505.page_3.field_53', type='text', mode='user_entry')
def direct_deposit_account_holder_name(context):
    holder_name = fact(context, 'direct_deposit_account_holder_name', type='text', label='56d. Name(s) NAME AS IT APPEARS ON THE BANK ACCOUNT')
    evidence_text = [embedded('56d. Name(s)'), embedded('NAME AS IT APPEARS ON THE BANK ACCOUNT')]
    if holder_name is None:
        return no_value(evidence=[embedded('56d. Name(s)'), embedded('NAME AS IT APPEARS ON THE BANK ACCOUNT')])
    return value(holder_name, evidence=[embedded('56d. Name(s)'), embedded('NAME AS IT APPEARS ON THE BANK ACCOUNT')])

@field_rule(target='md.source_documents.2025_form_505.page_3.field_54', type='boolean', mode='user_entry')
def authorize_preparer_to_discuss(context):
    authorized = fact(context, 'authorize_preparer_to_discuss', type='boolean', label='Check here if you authorize your preparer to discuss this return with us.')
    evidence_text = [embedded('Check here'), embedded('if you authorize your preparer to discuss this return with us.'), instruction('md.source_documents.2025_nonresident_booklet.section_0047', 'At the bottom of the return at the signature area, we have\nprovided a check box for you to authorize your preparer to\ndiscuss your return with us.')]
    if authorized is None:
        return no_value(evidence=[embedded('Check here'), embedded('if you authorize your preparer to discuss this return with us.'), instruction('md.source_documents.2025_nonresident_booklet.section_0047', 'At the bottom of the return at the signature area, we have\nprovided a check box for you to authorize your preparer to\ndiscuss your return with us.')])
    return value(authorized, evidence=[embedded('Check here'), embedded('if you authorize your preparer to discuss this return with us.'), instruction('md.source_documents.2025_nonresident_booklet.section_0047', 'At the bottom of the return at the signature area, we have\nprovided a check box for you to authorize your preparer to\ndiscuss your return with us.')])

@field_rule(target='md.source_documents.2025_form_505.page_3.field_55', type='boolean', mode='user_entry')
def authorize_paid_preparer_not_to_file_electronically(context):
    authorized = fact(context, 'authorize_paid_preparer_not_to_file_electronically', type='boolean', label='Check here If you authorize your paid preparer not to file electronically.')
    evidence_text = [embedded('Check here'), embedded('If you authorize your paid preparer not to file'), embedded('electronically.'), instruction('md.source_documents.2025_nonresident_booklet.section_0047', 'Another check box is provided\nfor you to authorize your preparer to not file your return\nelectronically.')]
    if authorized is None:
        return no_value(evidence=[embedded('Check here'), embedded('If you authorize your paid preparer not to file'), embedded('electronically.'), instruction('md.source_documents.2025_nonresident_booklet.section_0047', 'Another check box is provided\nfor you to authorize your preparer to not file your return\nelectronically.')])
    return value(authorized, evidence=[embedded('Check here'), embedded('If you authorize your paid preparer not to file'), embedded('electronically.'), instruction('md.source_documents.2025_nonresident_booklet.section_0047', 'Another check box is provided\nfor you to authorize your preparer to not file your return\nelectronically.')])

@field_rule(target='md.source_documents.2025_form_505.page_3.field_56', type='boolean', mode='user_entry')
def consent_receive_1099g_electronically(context):
    consent = fact(context, 'consent_receive_1099g_electronically', type='boolean', label='Check here if you agree to receive your 1099G Income Tax Refund statement electronically (See Instruction 25).')
    evidence_text = [embedded('Check here'), embedded('if you agree to receive your 1099G Income Tax Refund statement electronically (See Instruction 25).'), instruction('md.source_documents.2025_nonresident_booklet.section_0048', 'provided a check-box just above the signature for you to indicate\nthat you agree to receive your statement of refund (Form 1099G)\nelectronically.')]
    if consent is None:
        return no_value(evidence=[embedded('Check here'), embedded('if you agree to receive your 1099G Income Tax Refund statement electronically (See Instruction 25).'), instruction('md.source_documents.2025_nonresident_booklet.section_0048', 'provided a check-box just above the signature for you to indicate\nthat you agree to receive your statement of refund (Form 1099G)\nelectronically.')])
    return value(consent, evidence=[embedded('Check here'), embedded('if you agree to receive your 1099G Income Tax Refund statement electronically (See Instruction 25).'), instruction('md.source_documents.2025_nonresident_booklet.section_0048', 'provided a check-box just above the signature for you to indicate\nthat you agree to receive your statement of refund (Form 1099G)\nelectronically.')])

@field_rule(target='md.source_documents.2025_form_505.page_3.field_57', type='date', mode='user_entry')
def taxpayer_signature_date(context):
    sig_date = fact(context, 'taxpayer_signature_date', type='date', label='Your signature Date')
    evidence_text = [embedded('Your signature'), embedded('Date'), instruction('md.source_documents.2025_nonresident_booklet.section_0047', 'Sign and date your return, and enter your telephone\nnumbers.')]
    if sig_date is None:
        return no_value(evidence=[embedded('Your signature'), embedded('Date'), instruction('md.source_documents.2025_nonresident_booklet.section_0047', 'Sign and date your return, and enter your telephone\nnumbers.')])
    return value(sig_date, evidence=[embedded('Your signature'), embedded('Date'), instruction('md.source_documents.2025_nonresident_booklet.section_0047', 'Sign and date your return, and enter your telephone\nnumbers.')])

@field_rule(target='md.source_documents.2025_form_505.page_3.field_58', type='text', mode='user_entry')
def taxpayer_daytime_phone(context):
    phone = fact(context, 'taxpayer_daytime_phone', type='text', label='Taxpayer(s) daytime phone number')
    evidence_text = [embedded('Taxpayer(s) daytime phone number'), instruction('md.source_documents.2025_nonresident_booklet.section_0047', 'Sign and date your return, and enter your telephone\nnumbers.')]
    if phone is None:
        return no_value(evidence=[embedded('Taxpayer(s) daytime phone number'), instruction('md.source_documents.2025_nonresident_booklet.section_0047', 'Sign and date your return, and enter your telephone\nnumbers.')])
    return value(phone, evidence=[embedded('Taxpayer(s) daytime phone number'), instruction('md.source_documents.2025_nonresident_booklet.section_0047', 'Sign and date your return, and enter your telephone\nnumbers.')])

@field_rule(target='md.source_documents.2025_form_505.page_3.field_59', type='text', mode='user_entry')
def preparer_or_firm_street_address(context):
    address = fact(context, 'preparer_or_firm_street_address', type='text', label='Street address of preparer/Firm')
    if address is None:
        return no_value(evidence=[embedded('Street address of preparer/Firm')])
    return value(address, evidence=[embedded('Street address of preparer/Firm')])

@field_rule(target='md.source_documents.2025_form_505.page_3.field_60', type='text', mode='user_entry')
def preparer_city_state_zip(context):
    city_state_zip = fact(context, 'preparer_city_state_zip', type='text', label='City, State, ZIP Code + 4')
    if city_state_zip is None:
        return no_value(evidence=[embedded('City, State, ZIP Code + 4')])
    return value(city_state_zip, evidence=[embedded('City, State, ZIP Code + 4')])

@field_rule(target='md.source_documents.2025_form_505.page_3.field_61', type='date', mode='user_entry')
def spouse_signature_date(context):
    sig_date = fact(context, 'spouse_signature_date', type='date', label='Spouse’s signature Date')
    evidence_text = [embedded('Spouse’s signature'), embedded('Date'), instruction('md.source_documents.2025_nonresident_booklet.section_0047', 'Both spouses must sign a joint return.')]
    if sig_date is None:
        return no_value(evidence=[embedded('Spouse’s signature'), embedded('Date'), instruction('md.source_documents.2025_nonresident_booklet.section_0047', 'Both spouses must sign a joint return.')])
    return value(sig_date, evidence=[embedded('Spouse’s signature'), embedded('Date'), instruction('md.source_documents.2025_nonresident_booklet.section_0047', 'Both spouses must sign a joint return.')])

@field_rule(target='md.source_documents.2025_form_505.page_3.field_62', type='text', mode='user_entry')
def preparer_or_firm_name(context):
    name = fact(context, 'preparer_or_firm_name', type='text', label="Printed name of the preparer/Firm's name")
    evidence_text = [embedded("Printed name of the preparer/Firm's name"), instruction('md.source_documents.2025_nonresident_booklet.section_0047', 'If another person prepared your return, that person must also print\nname, sign the return and enter their Preparer’s Tax Identification\nNumber (PTIN).')]
    if name is None:
        return no_value(evidence=[embedded("Printed name of the preparer/Firm's name"), instruction('md.source_documents.2025_nonresident_booklet.section_0047', 'If another person prepared your return, that person must also print\nname, sign the return and enter their Preparer’s Tax Identification\nNumber (PTIN).')])
    return value(name, evidence=[embedded("Printed name of the preparer/Firm's name"), instruction('md.source_documents.2025_nonresident_booklet.section_0047', 'If another person prepared your return, that person must also print\nname, sign the return and enter their Preparer’s Tax Identification\nNumber (PTIN).')])

@field_rule(target='md.source_documents.2025_form_505.page_3.field_63', type='text', mode='user_entry')
def preparer_phone_number(context):
    phone = fact(context, 'preparer_phone_number', type='text', label='Telephone number of preparer')
    if phone is None:
        return no_value(evidence=[embedded('Telephone number of preparer')])
    return value(phone, evidence=[embedded('Telephone number of preparer')])

@field_rule(target='md.source_documents.2025_form_505.page_3.field_64', type='text', mode='user_entry')
def preparer_ptin(context):
    ptin = fact(context, 'preparer_ptin', type='text', label="Preparer's PTIN (Required by law)")
    evidence_text = [embedded("Preparer's PTIN (Required by law)"), instruction('md.source_documents.2025_nonresident_booklet.section_0047', 'If another person prepared your return, that person must also print\nname, sign the return and enter their Preparer’s Tax Identification\nNumber (PTIN).')]
    if ptin is None:
        return no_value(evidence=[embedded("Preparer's PTIN (Required by law)"), instruction('md.source_documents.2025_nonresident_booklet.section_0047', 'If another person prepared your return, that person must also print\nname, sign the return and enter their Preparer’s Tax Identification\nNumber (PTIN).')])
    return value(ptin, evidence=[embedded("Preparer's PTIN (Required by law)"), instruction('md.source_documents.2025_nonresident_booklet.section_0047', 'If another person prepared your return, that person must also print\nname, sign the return and enter their Preparer’s Tax Identification\nNumber (PTIN).')])

@field_rule(target='md.source_documents.2025_form_505.page_3.field_65', type='text', mode='user_entry')
def code_number_3(context):
    code = fact(context, 'code_number.3', type='text', label='CODE NUMBERS (3 digits per line)')
    evidence_text = [embedded('CODE NUMBERS (3 digits per line)'), instruction('md.source_documents.2025_nonresident_booklet.section_0047', 'Enter the applicable code number in one\nof the code number lines on page 3 of your return. Enter code\n300 if you are a farmer or fisherman or 301 if your income was\nreceived unevenly throughout the year.')]
    if code is None:
        return no_value(evidence=[embedded('CODE NUMBERS (3 digits per line)'), instruction('md.source_documents.2025_nonresident_booklet.section_0047', 'Enter the applicable code number in one\nof the code number lines on page 3 of your return. Enter code\n300 if you are a farmer or fisherman or 301 if your income was\nreceived unevenly throughout the year.')])
    return value(code, evidence=[embedded('CODE NUMBERS (3 digits per line)'), instruction('md.source_documents.2025_nonresident_booklet.section_0047', 'Enter the applicable code number in one\nof the code number lines on page 3 of your return. Enter code\n300 if you are a farmer or fisherman or 301 if your income was\nreceived unevenly throughout the year.')])

@field_rule(target='md.source_documents.2025_form_505.page_3.field_66', type='text', mode='user_entry')
def code_number_1(context):
    code = fact(context, 'code_number.1', type='text', label='CODE NUMBERS (3 digits per line)')
    evidence_text = [embedded('CODE NUMBERS (3 digits per line)'), instruction('md.source_documents.2025_nonresident_booklet.section_0047', 'Enter the applicable code number in one\nof the code number lines on page 3 of your return. Enter code\n300 if you are a farmer or fisherman or 301 if your income was\nreceived unevenly throughout the year.')]
    if code is None:
        return no_value(evidence=[embedded('CODE NUMBERS (3 digits per line)'), instruction('md.source_documents.2025_nonresident_booklet.section_0047', 'Enter the applicable code number in one\nof the code number lines on page 3 of your return. Enter code\n300 if you are a farmer or fisherman or 301 if your income was\nreceived unevenly throughout the year.')])
    return value(code, evidence=[embedded('CODE NUMBERS (3 digits per line)'), instruction('md.source_documents.2025_nonresident_booklet.section_0047', 'Enter the applicable code number in one\nof the code number lines on page 3 of your return. Enter code\n300 if you are a farmer or fisherman or 301 if your income was\nreceived unevenly throughout the year.')])

@field_rule(target='md.source_documents.2025_form_505.page_3.field_67', type='text', mode='user_entry')
def code_number_2(context):
    code = fact(context, 'code_number.2', type='text', label='CODE NUMBERS (3 digits per line)')
    evidence_text = [embedded('CODE NUMBERS (3 digits per line)'), instruction('md.source_documents.2025_nonresident_booklet.section_0047', 'Enter the applicable code number in one\nof the code number lines on page 3 of your return. Enter code\n300 if you are a farmer or fisherman or 301 if your income was\nreceived unevenly throughout the year.')]
    if code is None:
        return no_value(evidence=[embedded('CODE NUMBERS (3 digits per line)'), instruction('md.source_documents.2025_nonresident_booklet.section_0047', 'Enter the applicable code number in one\nof the code number lines on page 3 of your return. Enter code\n300 if you are a farmer or fisherman or 301 if your income was\nreceived unevenly throughout the year.')])
    return value(code, evidence=[embedded('CODE NUMBERS (3 digits per line)'), instruction('md.source_documents.2025_nonresident_booklet.section_0047', 'Enter the applicable code number in one\nof the code number lines on page 3 of your return. Enter code\n300 if you are a farmer or fisherman or 301 if your income was\nreceived unevenly throughout the year.')])
