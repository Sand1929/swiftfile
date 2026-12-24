@field_rule(
    target="md.source_documents.2025_form_515.page_1.field_1",
    type="text",
    mode="user_entry"
)
def fiscal_year_begin_date(context):
    val = fact(
        context,
        "fiscal_year_begin_date",
        type="text",
        label="Fiscal year beginning date"
    )
    if val is None:
        return no_value(evidence=[embedded("OR FISCAL YEAR BEGINNING")])
    return value(val, evidence=[embedded("OR FISCAL YEAR BEGINNING")])


@field_rule(
    target="md.source_documents.2025_form_515.page_1.field_2",
    type="date",
    mode="user_entry"
)
def fiscal_year_end_date(context):
    val = fact(
        context,
        "fiscal_year_end_date",
        type="date",
        label="Fiscal year ending date"
    )
    if val is None:
        return no_value(evidence=[embedded("2025, ENDING")])
    return value(val, evidence=[embedded("2025, ENDING")])


@field_rule(
    target="md.source_documents.2025_form_515.page_1.field_3",
    type="text",
    mode="user_entry"
)
def taxpayer_ssn(context):
    val = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Taxpayer Social Security Number"
    )
    if val is None:
        return no_value(evidence=[embedded("Social Security Number")])
    return value(val, evidence=[embedded("Social Security Number")])


@field_rule(
    target="md.source_documents.2025_form_515.page_1.field_4",
    type="text",
    mode="user_entry"
)
def spouse_ssn(context):
    val = fact(
        context,
        "spouse_ssn",
        type="text",
        label="Spouse's Social Security Number"
    )
    if val is None:
        return no_value(evidence=[embedded("Spouse's Social Security Number")])
    return value(val, evidence=[embedded("Spouse's Social Security Number")])


@field_rule(
    target="md.source_documents.2025_form_515.page_1.field_5",
    type="text",
    mode="user_entry"
)
def taxpayer_first_name(context):
    val = fact(
        context,
        "taxpayer_first_name",
        type="text",
        label="Taxpayer First Name"
    )
    if val is None:
        return no_value(evidence=[embedded("First Name")])
    return value(val, evidence=[embedded("First Name")])

@field_rule(
    target="md.source_documents.2025_form_515.page_1.field_6",
    type="text",
    mode="user_entry"
)
def taxpayer_middle_initial(context):
    val = fact(
        context,
        "taxpayer_middle_initial",
        type="text",
        label="Taxpayer Middle Initial"
    )
    if val is None:
        return no_value(evidence=[embedded("MI")])
    return value(val, evidence=[embedded("MI")])


@field_rule(
    target="md.source_documents.2025_form_515.page_1.field_7",
    type="text",
    mode="user_entry"
)
def taxpayer_last_name(context):
    val = fact(
        context,
        "taxpayer_last_name",
        type="text",
        label="Taxpayer Last Name"
    )
    if val is None:
        return no_value(evidence=[embedded("Last Name")])
    return value(val, evidence=[embedded("Last Name")])


@field_rule(
    target="md.source_documents.2025_form_515.page_1.field_8",
    type="text",
    mode="user_entry"
)
def spouse_first_name(context):
    val = fact(
        context,
        "spouse_first_name",
        type="text",
        label="Spouse's First Name"
    )
    if val is None:
        return no_value(evidence=[embedded("Spouse's First Name")])
    return value(val, evidence=[embedded("Spouse's First Name")])


@field_rule(
    target="md.source_documents.2025_form_515.page_1.field_9",
    type="text",
    mode="user_entry"
)
def spouse_middle_initial(context):
    val = fact(
        context,
        "spouse_middle_initial",
        type="text",
        label="Spouse's Middle Initial"
    )
    if val is None:
        return no_value(evidence=[embedded("Spouse's First Name\nMI")])
    return value(val, evidence=[embedded("Spouse's First Name\nMI")])


@field_rule(
    target="md.source_documents.2025_form_515.page_1.field_10",
    type="text",
    mode="user_entry"
)
def spouse_last_name(context):
    val = fact(
        context,
        "spouse_last_name",
        type="text",
        label="Spouse's Last Name"
    )
    if val is None:
        return no_value(evidence=[embedded("Spouse's Last Name")])
    return value(val, evidence=[embedded("Spouse's Last Name")])

@field_rule(
    target="md.source_documents.2025_form_515.page_1.field_11",
    type="text",
    mode="user_entry"
)
def mailing_address_line_1(context):
    val = fact(
        context,
        "mailing_address_line_1",
        type="text",
        label="Current Mailing Address Line 1 (Street No. and Street Name or PO Box)"
    )
    if val is None:
        return no_value(evidence=[embedded("Current Mailing Address Line 1 (Street No. and Street Name or PO Box)")])
    return value(val, evidence=[embedded("Current Mailing Address Line 1 (Street No. and Street Name or PO Box)")])


@field_rule(
    target="md.source_documents.2025_form_515.page_1.field_12",
    type="text",
    mode="user_entry"
)
def maryland_employment_county(context):
    val = fact(
        context,
        "maryland_employment_county",
        type="text",
        label="Maryland County"
    )
    if val is None:
        return no_value(evidence=[embedded("Maryland County")])
    return value(val, evidence=[embedded("Maryland County")])


@field_rule(
    target="md.source_documents.2025_form_515.page_1.field_13",
    type="text",
    mode="user_entry"
)
def mailing_address_line_2(context):
    val = fact(
        context,
        "mailing_address_line_2",
        type="text",
        label="Current Mailing Address Line 2 (Apt No., Suite No., Floor No.)"
    )
    if val is None:
        return no_value(evidence=[embedded("Current Mailing Address Line 2 (Apt No., Suite No., Floor No.)")])
    return value(val, evidence=[embedded("Current Mailing Address Line 2 (Apt No., Suite No., Floor No.)")])


@field_rule(
    target="md.source_documents.2025_form_515.page_1.field_14",
    type="text",
    mode="user_entry"
)
def maryland_employment_city_town_taxing_area(context):
    val = fact(
        context,
        "maryland_employment_city_town_taxing_area",
        type="text",
        label="City, Town or Taxing Area"
    )
    if val is None:
        return no_value(evidence=[embedded("City, Town or Taxing Area")])
    return value(val, evidence=[embedded("City, Town or Taxing Area")])


@field_rule(
    target="md.source_documents.2025_form_515.page_1.field_15",
    type="text",
    mode="user_entry"
)
def mailing_address_city(context):
    val = fact(
        context,
        "mailing_address_city",
        type="text",
        label="City or Town"
    )
    if val is None:
        return no_value(evidence=[embedded("City or Town")])
    return value(val, evidence=[embedded("City or Town")])

@field_rule(
    target="md.source_documents.2025_form_515.page_1.field_16",
    type="text",
    mode="user_entry"
)
def mailing_address_state(context):
    val = fact(
        context,
        "mailing_address_state",
        type="text",
        label="State"
    )
    if val is None:
        return no_value(evidence=[embedded("State")])
    return value(val, evidence=[embedded("State")])


@field_rule(
    target="md.source_documents.2025_form_515.page_1.field_17",
    type="text",
    mode="user_entry"
)
def mailing_address_zip(context):
    val = fact(
        context,
        "mailing_address_zip",
        type="text",
        label="ZIP Code + 4"
    )
    if val is None:
        return no_value(evidence=[embedded("ZIP Code + 4")])
    return value(val, evidence=[embedded("ZIP Code + 4")])


@field_rule(
    target="md.source_documents.2025_form_515.page_1.field_18",
    type="text",
    mode="user_entry"
)
def mailing_address_foreign_country(context):
    val = fact(
        context,
        "mailing_address_foreign_country",
        type="text",
        label="Foreign Country Name"
    )
    if val is None:
        return no_value(evidence=[embedded("Foreign Country Name")])
    return value(val, evidence=[embedded("Foreign Country Name")])


@field_rule(
    target="md.source_documents.2025_form_515.page_1.field_19",
    type="text",
    mode="user_entry"
)
def mailing_address_foreign_province(context):
    val = fact(
        context,
        "mailing_address_foreign_province",
        type="text",
        label="Foreign Province/State/County"
    )
    if val is None:
        return no_value(evidence=[embedded("Foreign Province/State/County")])
    return value(val, evidence=[embedded("Foreign Province/State/County")])


@field_rule(
    target="md.source_documents.2025_form_515.page_1.field_20",
    type="text",
    mode="user_entry"
)
def mailing_address_foreign_postal_code(context):
    val = fact(
        context,
        "mailing_address_foreign_postal_code",
        type="text",
        label="Foreign Postal Code"
    )
    if val is None:
        return no_value(evidence=[embedded("Foreign Postal Code")])
    return value(val, evidence=[embedded("Foreign Postal Code")])

@field_rule(
    target="md.source_documents.2025_form_515.page_1.field_21",
    type="choice",
    mode="choice"
)
def filing_status_single(context):
    selected = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single (If you can be claimed on another person's tax return, use Filing Status 6.)",
            "married_filing_jointly": "Married filing joint return or spouse had no income",
            "married_filing_separately": "Married filing separately, Spouse's SSN",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse with dependent child",
            "dependent_taxpayer": "Dependent taxpayer (Enter 0 in Exemption Box (A) - See Instruction 7.)",
        }
    )
    if selected == "single":
        return value("single", evidence=[embedded("Single (If you can be claimed on another person’s tax")])
    return no_value(evidence=[embedded("Single (If you can be claimed on another person’s tax")])


@field_rule(
    target="md.source_documents.2025_form_515.page_1.field_22",
    type="choice",
    mode="choice"
)
def filing_status_married_filing_jointly(context):
    selected = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single (If you can be claimed on another person's tax return, use Filing Status 6.)",
            "married_filing_jointly": "Married filing joint return or spouse had no income",
            "married_filing_separately": "Married filing separately, Spouse's SSN",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse with dependent child",
            "dependent_taxpayer": "Dependent taxpayer (Enter 0 in Exemption Box (A) - See Instruction 7.)",
        }
    )
    if selected == "married_filing_jointly":
        return value("married_filing_jointly", evidence=[embedded("Married filing joint return or spouse had no income")])
    return no_value(evidence=[embedded("Married filing joint return or spouse had no income")])


@field_rule(
    target="md.source_documents.2025_form_515.page_1.field_23",
    type="choice",
    mode="choice"
)
def filing_status_married_filing_separately(context):
    selected = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single (If you can be claimed on another person's tax return, use Filing Status 6.)",
            "married_filing_jointly": "Married filing joint return or spouse had no income",
            "married_filing_separately": "Married filing separately, Spouse's SSN",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse with dependent child",
            "dependent_taxpayer": "Dependent taxpayer (Enter 0 in Exemption Box (A) - See Instruction 7.)",
        }
    )
    if selected == "married_filing_separately":
        return value("married_filing_separately", evidence=[embedded("Married filing separately, Spouse's SSN")])
    return no_value(evidence=[embedded("Married filing separately, Spouse's SSN")])


@field_rule(
    target="md.source_documents.2025_form_515.page_1.field_24",
    type="text",
    mode="user_entry"
)
def mfs_spouse_ssn(context):
    val = fact(
        context,
        "mfs_spouse_ssn",
        type="text",
        label="Spouse's Social Security Number"
    )
    if val is None:
        return no_value(evidence=[embedded("Married filing separately, Spouse's SSN")])
    return value(val, evidence=[embedded("Married filing separately, Spouse's SSN")])

@field_rule(
    target="md.source_documents.2025_form_515.page_1.field_25",
    type="choice",
    mode="choice"
)
def filing_status_head_of_household(context):
    selected = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single (If you can be claimed on another person's tax return, use Filing Status 6.)",
            "married_filing_jointly": "Married filing joint return or spouse had no income",
            "married_filing_separately": "Married filing separately, Spouse's SSN",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse with dependent child",
            "dependent_taxpayer": "Dependent taxpayer (Enter 0 in Exemption Box (A) - See Instruction 7.)",
        }
    )
    if selected == "head_of_household":
        return value("head_of_household", evidence=[embedded("Head of household")])
    return no_value(evidence=[embedded("Head of household")])


@field_rule(
    target="md.source_documents.2025_form_515.page_1.field_26",
    type="choice",
    mode="choice"
)
def filing_status_qualifying_surviving_spouse(context):
    selected = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single (If you can be claimed on another person's tax return, use Filing Status 6.)",
            "married_filing_jointly": "Married filing joint return or spouse had no income",
            "married_filing_separately": "Married filing separately, Spouse's SSN",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse with dependent child",
            "dependent_taxpayer": "Dependent taxpayer (Enter 0 in Exemption Box (A) - See Instruction 7.)",
        }
    )
    if selected == "qualifying_surviving_spouse":
        return value("qualifying_surviving_spouse", evidence=[embedded("Qualifying surviving spouse with dependent child")])
    return no_value(evidence=[embedded("Qualifying surviving spouse with dependent child")])


@field_rule(
    target="md.source_documents.2025_form_515.page_1.field_27",
    type="choice",
    mode="choice"
)
def filing_status_dependent_taxpayer(context):
    selected = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single (If you can be claimed on another person's tax return, use Filing Status 6.)",
            "married_filing_jointly": "Married filing joint return or spouse had no income",
            "married_filing_separately": "Married filing separately, Spouse's SSN",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse with dependent child",
            "dependent_taxpayer": "Dependent taxpayer (Enter 0 in Exemption Box (A) - See Instruction 7.)",
        }
    )
    if selected == "dependent_taxpayer":
        return value("dependent_taxpayer", evidence=[embedded("Dependent taxpayer (Enter 0 in Exemption Box (A) -")])
    return no_value(evidence=[embedded("Dependent taxpayer (Enter 0 in Exemption Box (A) -")])


@field_rule(
    target="md.source_documents.2025_form_515.page_1.field_28",
    type="text",
    mode="user_entry"
)
def legal_residence_state(context):
    val = fact(
        context,
        "legal_residence_state",
        type="text",
        label="State of legal residence"
    )
    if val is None:
        return no_value(evidence=[embedded("Enter 2-letter state code for your state of legal residence.")])
    return value(val, evidence=[embedded("Enter 2-letter state code for your state of legal residence.")])


@field_rule(
    target="md.source_documents.2025_form_515.page_1.field_29",
    type="text",
    mode="user_entry"
)
def pa_residence_county(context):
    val = fact(
        context,
        "pa_residence_county",
        type="text",
        label="Pennsylvania county of residence"
    )
    if val is None:
        return no_value(evidence=[embedded("If PA resident, enter both County")])
    return value(val, evidence=[embedded("If PA resident, enter both County")])

@field_rule(
    target="md.source_documents.2025_form_515.page_1.field_30",
    type="text",
    mode="user_entry"
)
def pa_residence_city_borough_township(context):
    val = fact(
        context,
        "pa_residence_city_borough_township",
        type="text",
        label="Pennsylvania city, borough or township of residence"
    )
    if val is None:
        return no_value(evidence=[embedded("and City, Borough or Township")])
    return value(val, evidence=[embedded("and City, Borough or Township")])


@field_rule(
    target="md.source_documents.2025_form_515.page_1.field_31",
    type="choice",
    mode="choice"
)
def resident_of_another_state_entire_year_yes(context):
    selected = choice(
        context,
        "resident_of_another_state_entire_year",
        label="Resident of another state for entire year",
        options={
            "yes": "Yes",
            "no": "No",
        }
    )
    if selected == "yes":
        return value("yes", evidence=[embedded("Were you a resident of another state for the entire year of 2025? If no, attach explanation.")])
    return no_value(evidence=[embedded("Were you a resident of another state for the entire year of 2025? If no, attach explanation.")])


@field_rule(
    target="md.source_documents.2025_form_515.page_1.field_32",
    type="choice",
    mode="choice"
)
def resident_of_another_state_entire_year_no(context):
    selected = choice(
        context,
        "resident_of_another_state_entire_year",
        label="Resident of another state for entire year",
        options={
            "yes": "Yes",
            "no": "No",
        }
    )
    if selected == "no":
        return value("no", evidence=[embedded("Were you a resident of another state for the entire year of 2025? If no, attach explanation.")])
    return no_value(evidence=[embedded("Were you a resident of another state for the entire year of 2025? If no, attach explanation.")])


@field_rule(
    target="md.source_documents.2025_form_515.page_1.field_33",
    type="choice",
    mode="choice"
)
def taxpayer_or_spouse_military_member_yes(context):
    selected = choice(
        context,
        "taxpayer_or_spouse_military_member",
        label="Member of the military",
        options={
            "yes": "Yes",
            "no": "No",
        }
    )
    if selected == "yes":
        return value("yes", evidence=[embedded("Are you or your spouse a member of the military?")])
    return no_value(evidence=[embedded("Are you or your spouse a member of the military?")])


@field_rule(
    target="md.source_documents.2025_form_515.page_1.field_34",
    type="choice",
    mode="choice"
)
def taxpayer_or_spouse_military_member_no(context):
    selected = choice(
        context,
        "taxpayer_or_spouse_military_member",
        label="Member of the military",
        options={
            "yes": "Yes",
            "no": "No",
        }
    )
    if selected == "no":
        return value("no", evidence=[embedded("Are you or your spouse a member of the military?")])
    return no_value(evidence=[embedded("Are you or your spouse a member of the military?")])

@field_rule(
    target="md.source_documents.2025_form_515.page_1.field_35",
    type="choice",
    mode="choice"
)
def filed_maryland_return_prior_year_yes(context):
    selected = choice(
        context,
        "filed_maryland_return_prior_year",
        label="Did you file a Maryland income tax return for 2024?",
        options={
            "yes": "Yes",
            "no": "No",
        }
    )
    if selected == "yes":
        return value("yes", evidence=[embedded("Did you file a Maryland income tax return for 2024?")])
    return no_value(evidence=[embedded("Did you file a Maryland income tax return for 2024?")])


@field_rule(
    target="md.source_documents.2025_form_515.page_1.field_36",
    type="choice",
    mode="choice"
)
def filed_maryland_return_prior_year_no(context):
    selected = choice(
        context,
        "filed_maryland_return_prior_year",
        label="Did you file a Maryland income tax return for 2024?",
        options={
            "yes": "Yes",
            "no": "No",
        }
    )
    if selected == "no":
        return value("no", evidence=[embedded("Did you file a Maryland income tax return for 2024?")])
    return no_value(evidence=[embedded("Did you file a Maryland income tax return for 2024?")])


@field_rule(
    target="md.source_documents.2025_form_515.page_1.field_37",
    type="choice",
    mode="choice"
)
def prior_year_maryland_return_type_resident(context):
    selected = choice(
        context,
        "prior_year_maryland_return_type",
        label="Prior year Maryland return type",
        options={
            "resident": "Resident",
            "nonresident": "Nonresident",
        }
    )
    if selected == "resident":
        return value("resident", evidence=[embedded("Resident or a")])
    return no_value(evidence=[embedded("Resident or a")])


@field_rule(
    target="md.source_documents.2025_form_515.page_1.field_38",
    type="choice",
    mode="choice"
)
def prior_year_maryland_return_type_nonresident(context):
    selected = choice(
        context,
        "prior_year_maryland_return_type",
        label="Prior year Maryland return type",
        options={
            "resident": "Resident",
            "nonresident": "Nonresident",
        }
    )
    if selected == "nonresident":
        return value("nonresident", evidence=[embedded("Nonresident return?")])
    return no_value(evidence=[embedded("Nonresident return?")])


@field_rule(
    target="md.source_documents.2025_form_515.page_1.field_39",
    type="date",
    mode="user_entry"
)
def maryland_residence_prior_year_from_date(context):
    val = fact(
        context,
        "maryland_residence_prior_year_from_date",
        type="date",
        label="Dates you resided in Maryland for 2024: FROM"
    )
    if val is None:
        return no_value(evidence=[embedded('Dates you resided in Maryland for 2024 If none, enter "NONE": FROM')])
    return value(val, evidence=[embedded('Dates you resided in Maryland for 2024 If none, enter "NONE": FROM')])

@field_rule(
    target="md.source_documents.2025_form_515.page_1.field_40",
    type="date",
    mode="user_entry"
)
def maryland_residence_prior_year_to_date(context):
    val = fact(
        context,
        "maryland_residence_prior_year_to_date",
        type="date",
        label="Dates you resided in Maryland for 2024: TO"
    )
    if val is None:
        return no_value(evidence=[embedded("TO")])
    return value(val, evidence=[embedded("TO")])


@field_rule(
    target="md.source_documents.2025_form_515.page_1.field_41",
    type="boolean",
    mode="user_entry"
)
def maryland_taxes_withheld_in_error(context):
    val = fact(
        context,
        "maryland_taxes_withheld_in_error",
        type="boolean",
        label="Check here for Maryland taxes withheld in error. (See Instruction 2.)"
    )
    if val is None:
        return no_value(evidence=[embedded("Check here for Maryland taxes withheld in error. (See Instruction 2.)")])
    return value(val, evidence=[embedded("Check here for Maryland taxes withheld in error. (See Instruction 2.)")])

@field_rule(target='md.source_documents.2025_form_515.page_1.field_42', type='boolean', mode='user_entry')
def exemption_personal_taxpayer(context):
    val = fact(context, 'exemption_personal_taxpayer', type='boolean', label='Exemption for yourself')
    if val is None:
        return no_value(evidence=[embedded('Yourself')])
    return value(val, evidence=[embedded('Yourself')])

@field_rule(target='md.source_documents.2025_form_515.page_1.field_43', type='boolean', mode='user_entry')
def exemption_personal_spouse(context):
    status = choice(context, 'filing_status', label='Filing status', options={'single': "Single (If you can be claimed on another person's tax return, use Filing Status 6.)", 'married_filing_jointly': 'Married filing joint return or spouse had no income', 'married_filing_separately': "Married filing separately, Spouse's SSN", 'head_of_household': 'Head of household', 'qualifying_surviving_spouse': 'Qualifying surviving spouse with dependent child', 'dependent_taxpayer': 'Dependent taxpayer (Enter 0 in Exemption Box (A) - See Instruction 7.)'})
    if status != 'married_filing_jointly':
        return no_value(evidence=[embedded('Spouse')])
    val = fact(context, 'exemption_personal_spouse', type='boolean', label='Exemption for spouse')
    if val is None:
        return no_value(evidence=[embedded('Spouse')])
    return value(val, evidence=[embedded('Spouse')])

@field_rule(target='md.source_documents.2025_form_515.page_1.field_44', type='whole_number', mode='calculated', provides='form_515_exemption_personal_count')
def form_515_exemption_personal_count(context):
    status = choice(context, 'filing_status', label='Filing status', options={'single': "Single (If you can be claimed on another person's tax return, use Filing Status 6.)", 'married_filing_jointly': 'Married filing joint return or spouse had no income', 'married_filing_separately': "Married filing separately, Spouse's SSN", 'head_of_household': 'Head of household', 'qualifying_surviving_spouse': 'Qualifying surviving spouse with dependent child', 'dependent_taxpayer': 'Dependent taxpayer (Enter 0 in Exemption Box (A) - See Instruction 7.)'})
    if status == 'dependent_taxpayer':
        return value(0, evidence=[embedded('Dependent taxpayer (Enter 0 in Exemption Box (A) -')])
    yourself = field(context, 'md.source_documents.2025_form_515.page_1.field_42', type='boolean')
    spouse = field(context, 'md.source_documents.2025_form_515.page_1.field_43', type='boolean')
    count = 0
    if yourself:
        count = count + 1
    if spouse:
        count = count + 1
    return value(count, evidence=[embedded('Enter number checked')])

@field_rule(target='md.source_documents.2025_form_515.page_1.field_45', type='money', mode='calculated', provides='form_515_exemption_personal_amount')
def form_515_exemption_personal_amount(context):
    count = field(context, 'md.source_documents.2025_form_515.page_1.field_44', type='whole_number')
    if count is None:
        return no_value(evidence=[embedded('A. $')])
    if count == 0:
        return value(dollars(0), evidence=[embedded('A. $')])
    status = choice(context, 'filing_status', label='Filing status', options={'single': "Single (If you can be claimed on another person's tax return, use Filing Status 6.)", 'married_filing_jointly': 'Married filing joint return or spouse had no income', 'married_filing_separately': "Married filing separately, Spouse's SSN", 'head_of_household': 'Head of household', 'qualifying_surviving_spouse': 'Qualifying surviving spouse with dependent child', 'dependent_taxpayer': 'Dependent taxpayer (Enter 0 in Exemption Box (A) - See Instruction 7.)'})
    if status is None:
        return no_value(evidence=[embedded('See Instruction 9')])
    fed_agi = field(context, 'md.source_documents.2025_form_515.page_2.field_38', type='money')
    if fed_agi is None:
        return no_value(evidence=[embedded('See Instruction 9')])
    lookup_agi = fed_agi
    if lookup_agi < dollars(0):
        lookup_agi = dollars(0)
    amount_per_exemption = lookup(context, 'md.form515.exemption_amount_chart', keys=[status, lookup_agi], type='money', column='exemption_amount')
    if amount_per_exemption is None:
        return no_value(evidence=[embedded('See Instruction 9')])
    return value(count * amount_per_exemption, evidence=[embedded('See Instruction 9'), embedded('A. $'), instruction('md.source_documents.2025_form_515.section_0020', 'Use\nthe chart to determine the allowable exemption amount based upon the filing status.')])

@field_rule(
    target="md.source_documents.2025_form_515.page_1.field_46",
    type="boolean",
    mode="user_entry"
)
def exemption_age_65_or_over_taxpayer(context):
    val = fact(
        context,
        "exemption_age_65_or_over_taxpayer",
        type="boolean",
        label="Taxpayer is 65 or over"
    )
    if val is None:
        return no_value(evidence=[embedded("65 or over")])
    return value(val, evidence=[embedded("65 or over")])


@field_rule(
    target="md.source_documents.2025_form_515.page_1.field_47",
    type="boolean",
    mode="user_entry"
)
def exemption_age_65_or_over_spouse(context):
    status = choice(context, 'filing_status', label='Filing status', options={'single': "Single (If you can be claimed on another person's tax return, use Filing Status 6.)", 'married_filing_jointly': 'Married filing joint return or spouse had no income', 'married_filing_separately': "Married filing separately, Spouse's SSN", 'head_of_household': 'Head of household', 'qualifying_surviving_spouse': 'Qualifying surviving spouse with dependent child', 'dependent_taxpayer': 'Dependent taxpayer (Enter 0 in Exemption Box (A) - See Instruction 7.)'})
    if status != 'married_filing_jointly':
        return no_value(evidence=[embedded("65 or over")])
    val = fact(
        context,
        "exemption_age_65_or_over_spouse",
        type="boolean",
        label="Spouse is 65 or over"
    )
    if val is None:
        return no_value(evidence=[embedded("65 or over")])
    return value(val, evidence=[embedded("65 or over")])


@field_rule(
    target="md.source_documents.2025_form_515.page_1.field_48",
    type="boolean",
    mode="user_entry"
)
def exemption_blind_taxpayer(context):
    val = fact(
        context,
        "exemption_blind_taxpayer",
        type="boolean",
        label="Taxpayer is blind"
    )
    if val is None:
        return no_value(evidence=[embedded("Blind")])
    return value(val, evidence=[embedded("Blind")])


@field_rule(
    target="md.source_documents.2025_form_515.page_1.field_49",
    type="boolean",
    mode="user_entry"
)
def exemption_blind_spouse(context):
    status = choice(context, 'filing_status', label='Filing status', options={'single': "Single (If you can be claimed on another person's tax return, use Filing Status 6.)", 'married_filing_jointly': 'Married filing joint return or spouse had no income', 'married_filing_separately': "Married filing separately, Spouse's SSN", 'head_of_household': 'Head of household', 'qualifying_surviving_spouse': 'Qualifying surviving spouse with dependent child', 'dependent_taxpayer': 'Dependent taxpayer (Enter 0 in Exemption Box (A) - See Instruction 7.)'})
    if status != 'married_filing_jointly':
        return no_value(evidence=[embedded("Blind")])
    val = fact(
        context,
        "exemption_blind_spouse",
        type="boolean",
        label="Spouse is blind"
    )
    if val is None:
        return no_value(evidence=[embedded("Blind")])
    return value(val, evidence=[embedded("Blind")])


@field_rule(
    target="md.source_documents.2025_form_515.page_1.field_50",
    type="whole_number",
    mode="calculated",
    provides="exemption_age_and_blindness_count"
)
def exemption_age_and_blindness_count(context):
    count = 0
    if field(context, "md.source_documents.2025_form_515.page_1.field_46", type="boolean"):
        count = count + 1
    if field(context, "md.source_documents.2025_form_515.page_1.field_47", type="boolean"):
        count = count + 1
    if field(context, "md.source_documents.2025_form_515.page_1.field_48", type="boolean"):
        count = count + 1
    if field(context, "md.source_documents.2025_form_515.page_1.field_49", type="boolean"):
        count = count + 1
    return value(count, evidence=[embedded("Enter number checked")])


@field_rule(
    target="md.source_documents.2025_form_515.page_1.field_51",
    type="money",
    mode="calculated",
    provides="exemption_age_and_blindness_amount"
)
def exemption_age_and_blindness_amount(context):
    count = field(
        context,
        "md.source_documents.2025_form_515.page_1.field_50",
        type="whole_number"
    )
    if count is None:
        return no_value(evidence=[embedded("B. $")])
    return value(
        count * dollars(1000),
        evidence=[
            embedded("X $1,000"),
            embedded("B. $"),
        ]
    )

@field_rule(
    target="md.source_documents.2025_form_515.page_1.field_52",
    type="whole_number",
    mode="copied"
)
def form_515_dependent_exemptions_count(context):
    val = semantic_value(context, "total_dependent_exemptions", type="whole_number")
    if val is None:
        return no_value(evidence=[embedded("Enter number from line 3 of Dependents Form 502B")])
    return value(val, evidence=[embedded("Enter number from line 3 of Dependents Form 502B")])


@field_rule(
    target="md.source_documents.2025_form_515.page_1.field_53",
    type="money",
    mode="calculated",
    provides="form_515_exemption_dependents_amount"
)
def form_515_exemption_dependents_amount(context):
    count = field(
        context,
        "md.source_documents.2025_form_515.page_1.field_52",
        type="whole_number",
        blank="zero"
    )
    if count == 0:
        return value(dollars(0), evidence=[embedded("C. $")])
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single (If you can be claimed on another person's tax return, use Filing Status 6.)",
            "married_filing_jointly": "Married filing joint return or spouse had no income",
            "married_filing_separately": "Married filing separately, Spouse's SSN",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse with dependent child",
            "dependent_taxpayer": "Dependent taxpayer (Enter 0 in Exemption Box (A) - See Instruction 7.)",
        }
    )
    if status is None:
        return no_value(evidence=[embedded("See Instruction 9")])
    fed_agi = field(
        context,
        "md.source_documents.2025_form_515.page_2.field_38",
        type="money"
    )
    if fed_agi is None:
        return no_value(evidence=[embedded("See Instruction 9")])
    lookup_agi = fed_agi
    if lookup_agi < dollars(0):
        lookup_agi = dollars(0)
    amount_per_exemption = lookup(
        context,
        "md.form515.exemption_amount_chart",
        keys=[status, lookup_agi],
        type="money",
        column="exemption_amount"
    )
    if amount_per_exemption is None:
        return no_value(evidence=[embedded("See Instruction 9")])
    return value(
        count * amount_per_exemption,
        evidence=[
            embedded("See Instruction 9"),
            embedded("C. $"),
            instruction(
                "md.source_documents.2025_form_515.section_0020",
                "This reduction applies to the\nadditional dependency exemptions as well; however, it does not apply to the taxpayer’s age or blindness exemption of $1,000. Use\nthe chart to determine the allowable exemption amount based upon the filing status."
            ),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_1.field_54",
    type="whole_number",
    mode="calculated",
    provides="exemption_total_count"
)
def form_515_exemption_total_count(context):
    count_a = field(
        context,
        "md.source_documents.2025_form_515.page_1.field_44",
        type="whole_number",
        blank="zero"
    )
    count_b = field(
        context,
        "md.source_documents.2025_form_515.page_1.field_50",
        type="whole_number",
        blank="zero"
    )
    count_c = field(
        context,
        "md.source_documents.2025_form_515.page_1.field_52",
        type="whole_number",
        blank="zero"
    )
    return value(
        count_a + count_b + count_c,
        evidence=[embedded("D. Enter Total Exemptions (Add A, B and C.)")]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_1.field_55",
    type="money",
    mode="calculated",
    provides="form_515_exemption_total_amount"
)
def form_515_exemption_total_amount(context):
    amt_a = field(
        context,
        "md.source_documents.2025_form_515.page_1.field_45",
        type="money"
    )
    amt_b = field(
        context,
        "md.source_documents.2025_form_515.page_1.field_51",
        type="money",
        blank="zero"
    )
    amt_c = field(
        context,
        "md.source_documents.2025_form_515.page_1.field_53",
        type="money",
        blank="zero"
    )
    if amt_a is None:
        return no_value(evidence=[embedded("Total Amount"), embedded("D. $")])
    return value(
        amt_a + amt_b + amt_c,
        evidence=[
            embedded("Total Amount"),
            embedded("D. $"),
            embedded("D. Enter Total Exemptions (Add A, B and C.)"),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_2.field_1",
    type="text",
    mode="calculated",
    provides="form_515_taxpayer_full_name"
)
def form_515_taxpayer_full_name(context):
    first = field(
        context,
        "md.source_documents.2025_form_515.page_1.field_5",
        type="text"
    )
    mi = field(
        context,
        "md.source_documents.2025_form_515.page_1.field_6",
        type="text"
    )
    last = field(
        context,
        "md.source_documents.2025_form_515.page_1.field_7",
        type="text"
    )
    if first is None and last is None:
        return no_value(evidence=[embedded("NAME")])
    result = ""
    if first is not None:
        result = first
    if mi is not None:
        if result != "":
            result = result + " " + mi
        else:
            result = mi
    if last is not None:
        if result != "":
            result = result + " " + last
        else:
            result = last
    if result == "":
        return no_value(evidence=[embedded("NAME")])
    return value(result, evidence=[embedded("NAME")])

@field_rule(
    target="md.source_documents.2025_form_515.page_2.field_2",
    type="text",
    mode="copied"
)
def form_515_taxpayer_ssn_page_2(context):
    val = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Taxpayer Social Security Number"
    )
    if val is None:
        return no_value(evidence=[embedded("SSN")])
    return value(val, evidence=[embedded("SSN")])


@field_rule(
    target="md.source_documents.2025_form_515.page_2.field_3",
    type="money",
    mode="user_entry"
)
def form_515_wages_salaries_tips_federal(context):
    val = fact(
        context,
        "wages_salaries_tips",
        type="money",
        label="Wages, salaries, tips, etc. (Federal)"
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("1. Wages, salaries, tips, etc. . . . . . . . . . . . . 1."),
                embedded("(1) FEDERAL INCOME"),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("1. Wages, salaries, tips, etc. . . . . . . . . . . . . 1."),
            embedded("(1) FEDERAL INCOME"),
            instruction(
                "md.source_documents.2025_form_515.section_0018",
                "Complete Lines 1-17 of the Federal Income column using the\nfigures from your federal return."
            ),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_2.field_4",
    type="money",
    mode="user_entry"
)
def form_515_wages_salaries_tips_maryland(context):
    val = fact(
        context,
        "wages_salaries_tips_maryland",
        type="money",
        label="Wages, salaries, tips, etc. (Maryland)"
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("1. Wages, salaries, tips, etc. . . . . . . . . . . . . 1."),
                embedded("(2) MARYLAND INCOME"),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("1. Wages, salaries, tips, etc. . . . . . . . . . . . . 1."),
            embedded("(2) MARYLAND INCOME"),
            instruction(
                "md.source_documents.2025_form_515.section_0018",
                "Enter in the Maryland Wage Income column all salaries or wages\nderived from Maryland sources."
            ),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_2.field_5",
    type="money",
    mode="user_entry"
)
def form_515_wages_salaries_tips_non_maryland(context):
    val = fact(
        context,
        "wages_salaries_tips_non_maryland",
        type="money",
        label="Wages, salaries, tips, etc. (Non-Maryland)"
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("1. Wages, salaries, tips, etc. . . . . . . . . . . . . 1."),
                embedded("(3) NON-MARYLAND"),
                embedded("INCOME (LOSS)"),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("1. Wages, salaries, tips, etc. . . . . . . . . . . . . 1."),
            embedded("(3) NON-MARYLAND"),
            embedded("INCOME (LOSS)"),
            instruction(
                "md.source_documents.2025_form_515.section_0018",
                "Enter in the Non-Maryland\nIncome/Loss column all other income or loss."
            ),
        ]
    )

@field_rule(
    target="md.source_documents.2025_form_515.page_2.field_6",
    type="money",
    mode="user_entry"
)
def form_515_taxable_interest_income_federal(context):
    val = fact(
        context,
        "taxable_interest",
        type="money",
        label="Taxable interest income (Federal)"
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("2. Taxable interest income. . . . . . . . . . . . . 2."),
                embedded("(1) FEDERAL INCOME"),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("2. Taxable interest income. . . . . . . . . . . . . 2."),
            embedded("(1) FEDERAL INCOME"),
            instruction(
                "md.source_documents.2025_form_515.section_0018",
                "Complete Lines 1-17 of the Federal Income column using the\nfigures from your federal return."
            ),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_2.field_7",
    type="money",
    mode="user_entry"
)
def form_515_taxable_interest_income_non_maryland(context):
    val = fact(
        context,
        "taxable_interest_non_maryland",
        type="money",
        label="Taxable interest income (Non-Maryland)"
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("2. Taxable interest income. . . . . . . . . . . . . 2."),
                embedded("(3) NON-MARYLAND"),
                embedded("INCOME (LOSS)"),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("2. Taxable interest income. . . . . . . . . . . . . 2."),
            embedded("(3) NON-MARYLAND"),
            embedded("INCOME (LOSS)"),
            instruction(
                "md.source_documents.2025_form_515.section_0018",
                "Enter in the Non-Maryland\nIncome/Loss column all other income or loss."
            ),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_2.field_8",
    type="money",
    mode="user_entry"
)
def form_515_dividend_income_federal(context):
    val = fact(
        context,
        "dividend_income_federal",
        type="money",
        label="Dividend income (Federal)"
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("3. Dividend income . . . . . . . . . . . . . . . . 3."),
                embedded("(1) FEDERAL INCOME"),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("3. Dividend income . . . . . . . . . . . . . . . . 3."),
            embedded("(1) FEDERAL INCOME"),
            instruction(
                "md.source_documents.2025_form_515.section_0018",
                "Complete Lines 1-17 of the Federal Income column using the\nfigures from your federal return."
            ),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_2.field_9",
    type="money",
    mode="user_entry"
)
def form_515_dividend_income_non_maryland(context):
    val = fact(
        context,
        "dividend_income_non_maryland",
        type="money",
        label="Dividend income (Non-Maryland)"
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("3. Dividend income . . . . . . . . . . . . . . . . 3."),
                embedded("(3) NON-MARYLAND"),
                embedded("INCOME (LOSS)"),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("3. Dividend income . . . . . . . . . . . . . . . . 3."),
            embedded("(3) NON-MARYLAND"),
            embedded("INCOME (LOSS)"),
            instruction(
                "md.source_documents.2025_form_515.section_0018",
                "Enter in the Non-Maryland\nIncome/Loss column all other income or loss."
            ),
        ]
    )

@field_rule(
    target="md.source_documents.2025_form_515.page_2.field_10",
    type="money",
    mode="user_entry"
)
def form_515_taxable_refunds_credits_offsets_federal(context):
    val = fact(
        context,
        "taxable_refunds_credits_offsets_federal",
        type="money",
        label="Taxable refunds, credits or offsets of state and local income taxes (Federal)"
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("4. Taxable refunds, credits or offsets of state and local"),
                embedded("income taxes. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .4."),
                embedded("(1) FEDERAL INCOME"),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("4. Taxable refunds, credits or offsets of state and local"),
            embedded("income taxes. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .4."),
            embedded("(1) FEDERAL INCOME"),
            instruction(
                "md.source_documents.2025_form_515.section_0018",
                "Complete Lines 1-17 of the Federal Income column using the\nfigures from your federal return."
            ),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_2.field_11",
    type="money",
    mode="user_entry"
)
def form_515_taxable_refunds_credits_offsets_non_maryland(context):
    val = fact(
        context,
        "taxable_refunds_credits_offsets_non_maryland",
        type="money",
        label="Taxable refunds, credits or offsets of state and local income taxes (Non-Maryland)"
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("4. Taxable refunds, credits or offsets of state and local"),
                embedded("income taxes. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .4."),
                embedded("(3) NON-MARYLAND"),
                embedded("INCOME (LOSS)"),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("4. Taxable refunds, credits or offsets of state and local"),
            embedded("income taxes. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .4."),
            embedded("(3) NON-MARYLAND"),
            embedded("INCOME (LOSS)"),
            instruction(
                "md.source_documents.2025_form_515.section_0018",
                "Enter in the Non-Maryland\nIncome/Loss column all other income or loss."
            ),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_2.field_12",
    type="money",
    mode="user_entry"
)
def form_515_alimony_received_federal(context):
    val = fact(
        context,
        "alimony_received_federal",
        type="money",
        label="Alimony received (Federal)"
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("5. Alimony received. . . . . . . . . . . . . . . . 5."),
                embedded("(1) FEDERAL INCOME"),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("5. Alimony received. . . . . . . . . . . . . . . . 5."),
            embedded("(1) FEDERAL INCOME"),
            instruction(
                "md.source_documents.2025_form_515.section_0018",
                "Complete Lines 1-17 of the Federal Income column using the\nfigures from your federal return."
            ),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_2.field_13",
    type="money",
    mode="user_entry"
)
def form_515_alimony_received_non_maryland(context):
    val = fact(
        context,
        "alimony_received_non_maryland",
        type="money",
        label="Alimony received (Non-Maryland)"
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("5. Alimony received. . . . . . . . . . . . . . . . 5."),
                embedded("(3) NON-MARYLAND"),
                embedded("INCOME (LOSS)"),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("5. Alimony received. . . . . . . . . . . . . . . . 5."),
            embedded("(3) NON-MARYLAND"),
            embedded("INCOME (LOSS)"),
            instruction(
                "md.source_documents.2025_form_515.section_0018",
                "Enter in the Non-Maryland\nIncome/Loss column all other income or loss."
            ),
        ]
    )

@field_rule(
    target="md.source_documents.2025_form_515.page_2.field_14",
    type="money",
    mode="user_entry"
)
def form_515_business_income_or_loss_federal(context):
    val = fact(
        context,
        "business_income_or_loss_federal",
        type="money",
        label="Business income or (loss) (Federal)"
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("6. Business income or (loss). . . . . . . . . . . . . 6."),
                embedded("(1) FEDERAL INCOME"),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("6. Business income or (loss). . . . . . . . . . . . . 6."),
            embedded("(1) FEDERAL INCOME"),
            instruction(
                "md.source_documents.2025_form_515.section_0018",
                "Complete Lines 1-17 of the Federal Income column using the\nfigures from your federal return."
            ),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_2.field_15",
    type="money",
    mode="user_entry"
)
def form_515_business_income_or_loss_non_maryland(context):
    val = fact(
        context,
        "business_income_or_loss_non_maryland",
        type="money",
        label="Business income or (loss) (Non-Maryland)"
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("6. Business income or (loss). . . . . . . . . . . . . 6."),
                embedded("(3) NON-MARYLAND"),
                embedded("INCOME (LOSS)"),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("6. Business income or (loss). . . . . . . . . . . . . 6."),
            embedded("(3) NON-MARYLAND"),
            embedded("INCOME (LOSS)"),
            instruction(
                "md.source_documents.2025_form_515.section_0018",
                "Enter in the Non-Maryland\nIncome/Loss column all other income or loss."
            ),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_2.field_16",
    type="money",
    mode="user_entry"
)
def form_515_capital_gain_or_loss_federal(context):
    val = fact(
        context,
        "capital_gain_or_loss_federal",
        type="money",
        label="Capital gain or (loss) (Federal)"
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("7. Capital gain or (loss). . . . . . . . . . . . . 7."),
                embedded("(1) FEDERAL INCOME"),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("7. Capital gain or (loss). . . . . . . . . . . . . 7."),
            embedded("(1) FEDERAL INCOME"),
            instruction(
                "md.source_documents.2025_form_515.section_0018",
                "Complete Lines 1-17 of the Federal Income column using the\nfigures from your federal return."
            ),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_2.field_17",
    type="money",
    mode="user_entry"
)
def form_515_capital_gain_or_loss_non_maryland(context):
    val = fact(
        context,
        "capital_gain_or_loss_non_maryland",
        type="money",
        label="Capital gain or (loss) (Non-Maryland)"
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("7. Capital gain or (loss). . . . . . . . . . . . . 7."),
                embedded("(3) NON-MARYLAND"),
                embedded("INCOME (LOSS)"),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("7. Capital gain or (loss). . . . . . . . . . . . . 7."),
            embedded("(3) NON-MARYLAND"),
            embedded("INCOME (LOSS)"),
            instruction(
                "md.source_documents.2025_form_515.section_0018",
                "Enter in the Non-Maryland\nIncome/Loss column all other income or loss."
            ),
        ]
    )

@field_rule(
    target="md.source_documents.2025_form_515.page_2.field_18",
    type="money",
    mode="user_entry"
)
def form_515_other_gains_or_losses_federal(context):
    val = fact(
        context,
        "other_gains_or_losses_federal",
        type="money",
        label="Other gains or (losses) (from federal Form 4797) (Federal)"
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("8. Other gains or (losses) (from federal Form 4797). . . . 8."),
                embedded("(1) FEDERAL INCOME"),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("8. Other gains or (losses) (from federal Form 4797). . . . 8."),
            embedded("(1) FEDERAL INCOME"),
            instruction(
                "md.source_documents.2025_form_515.section_0018",
                "Complete Lines 1-17 of the Federal Income column using the\nfigures from your federal return."
            ),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_2.field_19",
    type="money",
    mode="user_entry"
)
def form_515_other_gains_or_losses_non_maryland(context):
    val = fact(
        context,
        "other_gains_or_losses_non_maryland",
        type="money",
        label="Other gains or (losses) (from federal Form 4797) (Non-Maryland)"
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("8. Other gains or (losses) (from federal Form 4797). . . . 8."),
                embedded("(3) NON-MARYLAND"),
                embedded("INCOME (LOSS)"),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("8. Other gains or (losses) (from federal Form 4797). . . . 8."),
            embedded("(3) NON-MARYLAND"),
            embedded("INCOME (LOSS)"),
            instruction(
                "md.source_documents.2025_form_515.section_0018",
                "Enter in the Non-Maryland\nIncome/Loss column all other income or loss."
            ),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_2.field_20",
    type="money",
    mode="user_entry"
)
def form_515_taxable_pensions_ira_annuities_federal(context):
    val = fact(
        context,
        "taxable_pensions_ira_annuities_federal",
        type="money",
        label="Taxable amount of pensions, IRA distributions, and annuities (Federal)"
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("9. Taxable amount of pensions, IRA distributions, and"),
                embedded("(1) FEDERAL INCOME"),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("9. Taxable amount of pensions, IRA distributions, and"),
            embedded("(1) FEDERAL INCOME"),
            instruction(
                "md.source_documents.2025_form_515.section_0018",
                "Complete Lines 1-17 of the Federal Income column using the\nfigures from your federal return."
            ),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_2.field_21",
    type="money",
    mode="user_entry"
)
def form_515_taxable_pensions_ira_annuities_non_maryland(context):
    val = fact(
        context,
        "taxable_pensions_ira_annuities_non_maryland",
        type="money",
        label="Taxable amount of pensions, IRA distributions, and annuities (Non-Maryland)"
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("9. Taxable amount of pensions, IRA distributions, and"),
                embedded("(3) NON-MARYLAND"),
                embedded("INCOME (LOSS)"),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("9. Taxable amount of pensions, IRA distributions, and"),
            embedded("(3) NON-MARYLAND"),
            embedded("INCOME (LOSS)"),
            instruction(
                "md.source_documents.2025_form_515.section_0018",
                "Enter in the Non-Maryland\nIncome/Loss column all other income or loss."
            ),
        ]
    )

@field_rule(
    target="md.source_documents.2025_form_515.page_2.field_22",
    type="money",
    mode="user_entry"
)
def form_515_rents_royalties_partnerships_estates_trusts_federal(context):
    val = fact(
        context,
        "rents_royalties_partnerships_estates_trusts_federal",
        type="money",
        label="Rents, royalties, partnerships, estates, trusts, etc. (Federal)"
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("10. Rents, royalties, partnerships, estates, trusts, etc."),
                embedded("(1) FEDERAL INCOME"),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("10. Rents, royalties, partnerships, estates, trusts, etc."),
            embedded("(1) FEDERAL INCOME"),
            instruction(
                "md.source_documents.2025_form_515.section_0018",
                "Complete Lines 1-17 of the Federal Income column using the\nfigures from your federal return."
            ),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_2.field_23",
    type="money",
    mode="user_entry"
)
def form_515_rents_royalties_partnerships_estates_trusts_non_maryland(context):
    val = fact(
        context,
        "rents_royalties_partnerships_estates_trusts_non_maryland",
        type="money",
        label="Rents, royalties, partnerships, estates, trusts, etc. (Non-Maryland)"
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("10. Rents, royalties, partnerships, estates, trusts, etc."),
                embedded("(3) NON-MARYLAND"),
                embedded("INCOME (LOSS)"),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("10. Rents, royalties, partnerships, estates, trusts, etc."),
            embedded("(3) NON-MARYLAND"),
            embedded("INCOME (LOSS)"),
            instruction(
                "md.source_documents.2025_form_515.section_0018",
                "Enter in the Non-Maryland\nIncome/Loss column all other income or loss."
            ),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_2.field_24",
    type="money",
    mode="user_entry"
)
def form_515_farm_income_or_loss_federal(context):
    val = fact(
        context,
        "farm_income_or_loss_federal",
        type="money",
        label="Farm income or (loss) (Federal)"
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("11. Farm income or (loss) . . . . . . . . . . . . . 11."),
                embedded("(1) FEDERAL INCOME"),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("11. Farm income or (loss) . . . . . . . . . . . . . 11."),
            embedded("(1) FEDERAL INCOME"),
            instruction(
                "md.source_documents.2025_form_515.section_0018",
                "Complete Lines 1-17 of the Federal Income column using the\nfigures from your federal return."
            ),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_2.field_25",
    type="money",
    mode="user_entry"
)
def form_515_farm_income_or_loss_non_maryland(context):
    val = fact(
        context,
        "farm_income_or_loss_non_maryland",
        type="money",
        label="Farm income or (loss) (Non-Maryland)"
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("11. Farm income or (loss) . . . . . . . . . . . . . 11."),
                embedded("(3) NON-MARYLAND"),
                embedded("INCOME (LOSS)"),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("11. Farm income or (loss) . . . . . . . . . . . . . 11."),
            embedded("(3) NON-MARYLAND"),
            embedded("INCOME (LOSS)"),
            instruction(
                "md.source_documents.2025_form_515.section_0018",
                "Enter in the Non-Maryland\nIncome/Loss column all other income or loss."
            ),
        ]
    )

@field_rule(
    target="md.source_documents.2025_form_515.page_2.field_26",
    type="money",
    mode="user_entry"
)
def form_515_unemployment_compensation_federal(context):
    val = fact(
        context,
        "unemployment_compensation_federal",
        type="money",
        label="Unemployment compensation (insurance) (Federal)"
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("12. Unemployment compensation (insurance) . . . . . . 12."),
                embedded("(1) FEDERAL INCOME"),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("12. Unemployment compensation (insurance) . . . . . . 12."),
            embedded("(1) FEDERAL INCOME"),
            instruction(
                "md.source_documents.2025_form_515.section_0018",
                "Complete Lines 1-17 of the Federal Income column using the\nfigures from your federal return."
            ),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_2.field_27",
    type="money",
    mode="user_entry"
)
def form_515_unemployment_compensation_non_maryland(context):
    val = fact(
        context,
        "unemployment_compensation_non_maryland",
        type="money",
        label="Unemployment compensation (insurance) (Non-Maryland)"
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("12. Unemployment compensation (insurance) . . . . . . 12."),
                embedded("(3) NON-MARYLAND"),
                embedded("INCOME (LOSS)"),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("12. Unemployment compensation (insurance) . . . . . . 12."),
            embedded("(3) NON-MARYLAND"),
            embedded("INCOME (LOSS)"),
            instruction(
                "md.source_documents.2025_form_515.section_0018",
                "Enter in the Non-Maryland\nIncome/Loss column all other income or loss."
            ),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_2.field_28",
    type="money",
    mode="user_entry"
)
def form_515_taxable_social_security_railroad_benefits_federal(context):
    val = fact(
        context,
        "taxable_social_security_railroad_benefits",
        type="money",
        label="Taxable amount of Social Security and Tier I, II and supplemental Railroad Retirement benefits (Federal)"
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("13. Taxable amount of Social Security and Tier I, II and"),
                embedded("supplemental Railroad Retirement benefits . . . . . . 13."),
                embedded("(1) FEDERAL INCOME"),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("13. Taxable amount of Social Security and Tier I, II and"),
            embedded("supplemental Railroad Retirement benefits . . . . . . 13."),
            embedded("(1) FEDERAL INCOME"),
            instruction(
                "md.source_documents.2025_form_515.section_0018",
                "Complete Lines 1-17 of the Federal Income column using the\nfigures from your federal return."
            ),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_2.field_29",
    type="money",
    mode="user_entry"
)
def form_515_taxable_social_security_railroad_benefits_non_maryland(context):
    val = fact(
        context,
        "taxable_social_security_railroad_benefits_non_maryland",
        type="money",
        label="Taxable amount of Social Security and Tier I, II and supplemental Railroad Retirement benefits (Non-Maryland)"
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("13. Taxable amount of Social Security and Tier I, II and"),
                embedded("supplemental Railroad Retirement benefits . . . . . . 13."),
                embedded("(3) NON-MARYLAND"),
                embedded("INCOME (LOSS)"),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("13. Taxable amount of Social Security and Tier I, II and"),
            embedded("supplemental Railroad Retirement benefits . . . . . . 13."),
            embedded("(3) NON-MARYLAND"),
            embedded("INCOME (LOSS)"),
            instruction(
                "md.source_documents.2025_form_515.section_0018",
                "Enter in the Non-Maryland\nIncome/Loss column all other income or loss."
            ),
        ]
    )

@field_rule(
    target="md.source_documents.2025_form_515.page_2.field_30",
    type="money",
    mode="user_entry"
)
def form_515_other_income_federal(context):
    val = fact(
        context,
        "other_income_federal",
        type="money",
        label="Other income (including lottery or other gambling winnings) (Federal)"
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("14. Other income (including lottery or other gambling"),
                embedded("winnings). . . . . . . . . . . . . . . . . . 14."),
                embedded("(1) FEDERAL INCOME"),
                embedded("(LOSS)"),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("14. Other income (including lottery or other gambling"),
            embedded("winnings). . . . . . . . . . . . . . . . . . 14."),
            embedded("(1) FEDERAL INCOME"),
            embedded("(LOSS)"),
            instruction(
                "md.source_documents.2025_form_515.section_0018",
                "Complete Lines 1-17 of the Federal Income column using the\nfigures from your federal return."
            ),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_2.field_31",
    type="money",
    mode="user_entry"
)
def form_515_other_income_non_maryland(context):
    val = fact(
        context,
        "other_income_non_maryland",
        type="money",
        label="Other income (including lottery or other gambling winnings) (Non-Maryland)"
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("14. Other income (including lottery or other gambling"),
                embedded("winnings). . . . . . . . . . . . . . . . . . 14."),
                embedded("(3) NON-MARYLAND"),
                embedded("INCOME (LOSS)"),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("14. Other income (including lottery or other gambling"),
            embedded("winnings). . . . . . . . . . . . . . . . . . 14."),
            embedded("(3) NON-MARYLAND"),
            embedded("INCOME (LOSS)"),
            instruction(
                "md.source_documents.2025_form_515.section_0018",
                "Enter in the Non-Maryland\nIncome/Loss column all other income or loss."
            ),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_2.field_32",
    type="money",
    mode="calculated",
    provides="form_515_total_income_federal"
)
def form_515_total_income_federal(context):
    l1 = field(context, "md.source_documents.2025_form_515.page_2.field_3", type="money", blank="zero")
    l2 = field(context, "md.source_documents.2025_form_515.page_2.field_6", type="money", blank="zero")
    l3 = field(context, "md.source_documents.2025_form_515.page_2.field_8", type="money", blank="zero")
    l4 = field(context, "md.source_documents.2025_form_515.page_2.field_10", type="money", blank="zero")
    l5 = field(context, "md.source_documents.2025_form_515.page_2.field_12", type="money", blank="zero")
    l6 = field(context, "md.source_documents.2025_form_515.page_2.field_14", type="money", blank="zero")
    l7 = field(context, "md.source_documents.2025_form_515.page_2.field_16", type="money", blank="zero")
    l8 = field(context, "md.source_documents.2025_form_515.page_2.field_18", type="money", blank="zero")
    l9 = field(context, "md.source_documents.2025_form_515.page_2.field_20", type="money", blank="zero")
    l10 = field(context, "md.source_documents.2025_form_515.page_2.field_22", type="money", blank="zero")
    l11 = field(context, "md.source_documents.2025_form_515.page_2.field_24", type="money", blank="zero")
    l12 = field(context, "md.source_documents.2025_form_515.page_2.field_26", type="money", blank="zero")
    l13 = field(context, "md.source_documents.2025_form_515.page_2.field_28", type="money", blank="zero")
    l14 = field(context, "md.source_documents.2025_form_515.page_2.field_30", type="money", blank="zero")
    total = l1 + l2 + l3 + l4 + l5 + l6 + l7 + l8 + l9 + l10 + l11 + l12 + l13 + l14
    return value(
        total,
        evidence=[
            embedded("15. Total income (Add Lines 1 through 14.). . . . . . . 15."),
            embedded("(1) FEDERAL INCOME"),
            embedded("(LOSS)"),
            instruction(
                "md.source_documents.2025_form_515.section_0018",
                "Complete Lines 1-17 of the Federal Income column using the\nfigures from your federal return."
            ),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_2.field_33",
    type="money",
    mode="calculated",
    provides="form_515_total_income_maryland"
)
def form_515_total_income_maryland(context):
    l1 = field(context, "md.source_documents.2025_form_515.page_2.field_4", type="money", blank="zero")
    return value(
        l1,
        evidence=[
            embedded("15. Total income (Add Lines 1 through 14.). . . . . . . 15."),
            embedded("(2) MARYLAND INCOME"),
            embedded("(LOSS)"),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_2.field_34",
    type="money",
    mode="calculated",
    provides="form_515_total_income_non_maryland"
)
def form_515_total_income_non_maryland(context):
    l1 = field(context, "md.source_documents.2025_form_515.page_2.field_5", type="money", blank="zero")
    l2 = field(context, "md.source_documents.2025_form_515.page_2.field_7", type="money", blank="zero")
    l3 = field(context, "md.source_documents.2025_form_515.page_2.field_9", type="money", blank="zero")
    l4 = field(context, "md.source_documents.2025_form_515.page_2.field_11", type="money", blank="zero")
    l5 = field(context, "md.source_documents.2025_form_515.page_2.field_13", type="money", blank="zero")
    l6 = field(context, "md.source_documents.2025_form_515.page_2.field_15", type="money", blank="zero")
    l7 = field(context, "md.source_documents.2025_form_515.page_2.field_17", type="money", blank="zero")
    l8 = field(context, "md.source_documents.2025_form_515.page_2.field_19", type="money", blank="zero")
    l9 = field(context, "md.source_documents.2025_form_515.page_2.field_21", type="money", blank="zero")
    l10 = field(context, "md.source_documents.2025_form_515.page_2.field_23", type="money", blank="zero")
    l11 = field(context, "md.source_documents.2025_form_515.page_2.field_25", type="money", blank="zero")
    l12 = field(context, "md.source_documents.2025_form_515.page_2.field_27", type="money", blank="zero")
    l13 = field(context, "md.source_documents.2025_form_515.page_2.field_29", type="money", blank="zero")
    l14 = field(context, "md.source_documents.2025_form_515.page_2.field_31", type="money", blank="zero")
    total = l1 + l2 + l3 + l4 + l5 + l6 + l7 + l8 + l9 + l10 + l11 + l12 + l13 + l14
    return value(
        total,
        evidence=[
            embedded("15. Total income (Add Lines 1 through 14.). . . . . . . 15."),
            embedded("(3) NON-MARYLAND"),
            embedded("INCOME (LOSS)"),
            instruction(
                "md.source_documents.2025_form_515.section_0018",
                "Enter in the Non-Maryland\nIncome/Loss column all other income or loss."
            ),
        ]
    )

@field_rule(
    target="md.source_documents.2025_form_515.page_2.field_35",
    type="money",
    mode="user_entry"
)
def form_515_total_adjustments_to_income_federal(context):
    val = fact(
        context,
        "total_adjustments_to_income_federal",
        type="money",
        label="Total adjustments to income from federal return (Federal)"
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("16. Total adjustments to income from federal return (IRA,"),
                embedded("alimony, etc.). . . . . . . . . . . . . . . . 16."),
                embedded("(1) FEDERAL INCOME"),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("16. Total adjustments to income from federal return (IRA,"),
            embedded("alimony, etc.). . . . . . . . . . . . . . . . 16."),
            embedded("(1) FEDERAL INCOME"),
            instruction(
                "md.source_documents.2025_form_515.section_0018",
                "Complete Lines 1-17 of the Federal Income column using the\nfigures from your federal return."
            ),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_2.field_36",
    type="money",
    mode="user_entry"
)
def form_515_total_adjustments_to_income_maryland(context):
    val = fact(
        context,
        "total_adjustments_to_income_maryland",
        type="money",
        label="Total adjustments to income from federal return (Maryland)"
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("16. Total adjustments to income from federal return (IRA,"),
                embedded("alimony, etc.). . . . . . . . . . . . . . . . 16."),
                embedded("(2) MARYLAND INCOME"),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("16. Total adjustments to income from federal return (IRA,"),
            embedded("alimony, etc.). . . . . . . . . . . . . . . . 16."),
            embedded("(2) MARYLAND INCOME"),
            instruction(
                "md.source_documents.2025_form_515.section_0018",
                "Adjustments to\nfederal gross income are not generally applicable to Maryland\nunless they pertain to compensation for services performed in\nMaryland."
            ),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_2.field_37",
    type="money",
    mode="user_entry"
)
def form_515_total_adjustments_to_income_non_maryland(context):
    val = fact(
        context,
        "total_adjustments_to_income_non_maryland",
        type="money",
        label="Total adjustments to income from federal return (Non-Maryland)"
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("16. Total adjustments to income from federal return (IRA,"),
                embedded("alimony, etc.). . . . . . . . . . . . . . . . 16."),
                embedded("(3) NON-MARYLAND"),
                embedded("INCOME (LOSS)"),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("16. Total adjustments to income from federal return (IRA,"),
            embedded("alimony, etc.). . . . . . . . . . . . . . . . 16."),
            embedded("(3) NON-MARYLAND"),
            embedded("INCOME (LOSS)"),
            instruction(
                "md.source_documents.2025_form_515.section_0018",
                "Enter in the Non-Maryland\nIncome/Loss column all other income or loss."
            ),
        ]
    )

@field_rule(
    target="md.source_documents.2025_form_515.page_2.field_38",
    type="money",
    mode="calculated",
    provides="adjusted_gross_income_federal_form_515"
)
def adjusted_gross_income_federal_form_515(context):
    line_15 = field(context, "md.source_documents.2025_form_515.page_2.field_32", type="money")
    line_16 = field(context, "md.source_documents.2025_form_515.page_2.field_35", type="money", blank="zero")
    if line_15 is None:
        return no_value(
            evidence=[
                embedded("17. Adjusted gross income (Subtract Line 16 from Line 15.)."),
                embedded("(1) FEDERAL INCOME"),
            ]
        )
    return value(
        line_15 - line_16,
        evidence=[
            embedded("17. Adjusted gross income (Subtract Line 16 from Line 15.)."),
            embedded("(1) FEDERAL INCOME"),
            embedded("(LOSS)"),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_2.field_39",
    type="money",
    mode="calculated",
    provides="adjusted_gross_income_maryland_form_515"
)
def adjusted_gross_income_maryland_form_515(context):
    line_15 = field(context, "md.source_documents.2025_form_515.page_2.field_33", type="money")
    line_16 = field(context, "md.source_documents.2025_form_515.page_2.field_36", type="money", blank="zero")
    if line_15 is None:
        return no_value(
            evidence=[
                embedded("17. Adjusted gross income (Subtract Line 16 from Line 15.)."),
                embedded("(2) MARYLAND INCOME"),
            ]
        )
    return value(
        line_15 - line_16,
        evidence=[
            embedded("17. Adjusted gross income (Subtract Line 16 from Line 15.)."),
            embedded("(2) MARYLAND INCOME"),
            embedded("(LOSS)"),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_2.field_40",
    type="money",
    mode="calculated",
    provides="adjusted_gross_income_non_maryland_form_515"
)
def adjusted_gross_income_non_maryland_form_515(context):
    line_15 = field(context, "md.source_documents.2025_form_515.page_2.field_34", type="money")
    line_16 = field(context, "md.source_documents.2025_form_515.page_2.field_37", type="money", blank="zero")
    if line_15 is None:
        return no_value(
            evidence=[
                embedded("17. Adjusted gross income (Subtract Line 16 from Line 15.)."),
                embedded("(3) NON-MARYLAND"),
            ]
        )
    return value(
        line_15 - line_16,
        evidence=[
            embedded("17. Adjusted gross income (Subtract Line 16 from Line 15.)."),
            embedded("(3) NON-MARYLAND"),
            embedded("INCOME (LOSS)"),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_2.field_41",
    type="money",
    mode="user_entry"
)
def non_maryland_loss_and_adjustments(context):
    val = fact(
        context,
        "non_maryland_loss_and_adjustments",
        type="money",
        label="Non-Maryland loss and adjustments"
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("18. Non-Maryland loss and adjustments."),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("18. Non-Maryland loss and adjustments."),
            instruction(
                "md.source_documents.2025_form_515.section_0019",
                "Line 18. NON-MARYLAND LOSS. Enter the total amount of\nnon-Maryland losses and adjustments to Federal income that\nwere realized or paid attributable to a non-Maryland source."
            ),
        ]
    )

@field_rule(
    target="md.source_documents.2025_form_515.page_2.field_42",
    type="text",
    mode="user_entry"
)
def form_515_other_additions_code_1(context):
    val = fact(
        context,
        "other_additions_code.code_1",
        type="text",
        label="Other additions code 1"
    )
    if val is None:
        return no_value(evidence=[embedded("19. Other (Enter code letter(s) from Instruction 11.)")])
    return value(val, evidence=[embedded("19. Other (Enter code letter(s) from Instruction 11.)")])


@field_rule(
    target="md.source_documents.2025_form_515.page_2.field_43",
    type="text",
    mode="user_entry"
)
def form_515_other_additions_code_2(context):
    val = fact(
        context,
        "other_additions_code.code_2",
        type="text",
        label="Other additions code 2"
    )
    if val is None:
        return no_value(evidence=[embedded("19. Other (Enter code letter(s) from Instruction 11.)")])
    return value(val, evidence=[embedded("19. Other (Enter code letter(s) from Instruction 11.)")])


@field_rule(
    target="md.source_documents.2025_form_515.page_2.field_44",
    type="text",
    mode="user_entry"
)
def form_515_other_additions_code_3(context):
    val = fact(
        context,
        "other_additions_code.code_3",
        type="text",
        label="Other additions code 3"
    )
    if val is None:
        return no_value(evidence=[embedded("19. Other (Enter code letter(s) from Instruction 11.)")])
    return value(val, evidence=[embedded("19. Other (Enter code letter(s) from Instruction 11.)")])


@field_rule(
    target="md.source_documents.2025_form_515.page_2.field_45",
    type="text",
    mode="user_entry"
)
def form_515_other_additions_code_4(context):
    val = fact(
        context,
        "other_additions_code.code_4",
        type="text",
        label="Other additions code 4"
    )
    if val is None:
        return no_value(evidence=[embedded("19. Other (Enter code letter(s) from Instruction 11.)")])
    return value(val, evidence=[embedded("19. Other (Enter code letter(s) from Instruction 11.)")])


@field_rule(
    target="md.source_documents.2025_form_515.page_2.field_46",
    type="money",
    mode="user_entry"
)
def form_515_other_additions_amount(context):
    val = fact(
        context,
        "other_additions_amount",
        type="money",
        label="Other additions amount"
    )
    if val is None:
        return no_value(evidence=[embedded("19. Other (Enter code letter(s) from Instruction 11.)")])
    return value(val, evidence=[embedded("19. Other (Enter code letter(s) from Instruction 11.)")])

@field_rule(
    target="md.source_documents.2025_form_515.page_2.field_47",
    type="money",
    mode="calculated",
    provides="form_515_total_additions"
)
def form_515_total_additions(context):
    line_18 = field(
        context,
        "md.source_documents.2025_form_515.page_2.field_41",
        type="money",
        blank="zero"
    )
    line_19 = field(
        context,
        "md.source_documents.2025_form_515.page_2.field_46",
        type="money",
        blank="zero"
    )
    return value(
        line_18 + line_19,
        evidence=[
            embedded("20. Total additions (Add Lines 18 and 19. See instructions.)."),
            instruction(
                "md.source_documents.2025_form_515.section_0021",
                "Line 20 Total Additions. (Add Lines 18 and 19)"
            ),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_2.field_48",
    type="money",
    mode="calculated",
    provides="form_515_total_federal_agi_and_maryland_additions"
)
def form_515_total_federal_agi_and_maryland_additions(context):
    line_17_col_1 = field(
        context,
        "md.source_documents.2025_form_515.page_2.field_38",
        type="money"
    )
    line_20 = field(
        context,
        "md.source_documents.2025_form_515.page_2.field_47",
        type="money",
        blank="zero"
    )
    if line_17_col_1 is None:
        return no_value(
            evidence=[
                embedded("21. Total federal adjusted gross income and Maryland additions (Add Lines 17 (Column 1) and 20.).")
            ]
        )
    return value(
        line_17_col_1 + line_20,
        evidence=[
            embedded("21. Total federal adjusted gross income and Maryland additions (Add Lines 17 (Column 1) and 20.).")
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_2.field_49",
    type="money",
    mode="user_entry"
)
def form_515_taxable_military_income_nonresident(context):
    val = fact(
        context,
        "taxable_military_income_nonresident",
        type="money",
        label="Taxable Military Income of Nonresident"
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("22. Taxable Military Income of Nonresident")
            ]
        )
    return value(
        val,
        evidence=[
            embedded("22. Taxable Military Income of Nonresident"),
            instruction(
                "md.source_documents.2025_form_515.section_0022",
                "Line 22. TAXABLE MILITARY INCOME OF NONRESIDENT.\nEnter the amount of military pay included in your federal adjust-\ned gross income that you received while in the active service of\nany branch of the armed forces of the United States."
            ),
        ]
    )

@field_rule(
    target="md.source_documents.2025_form_515.page_2.field_50",
    type="text",
    mode="user_entry"
)
def form_515_other_subtractions_code_1(context):
    val = fact(
        context,
        "other_subtractions_code_1",
        type="text",
        label="Other subtractions code 1"
    )
    if val is None:
        return no_value(evidence=[embedded("23. Other (Enter code letter(s) from Instruction 12.)")])
    return value(val, evidence=[embedded("23. Other (Enter code letter(s) from Instruction 12.)")])


@field_rule(
    target="md.source_documents.2025_form_515.page_2.field_51",
    type="text",
    mode="user_entry"
)
def form_515_other_subtractions_code_2(context):
    val = fact(
        context,
        "other_subtractions_code_2",
        type="text",
        label="Other subtractions code 2"
    )
    if val is None:
        return no_value(evidence=[embedded("23. Other (Enter code letter(s) from Instruction 12.)")])
    return value(val, evidence=[embedded("23. Other (Enter code letter(s) from Instruction 12.)")])


@field_rule(
    target="md.source_documents.2025_form_515.page_2.field_52",
    type="text",
    mode="user_entry"
)
def form_515_other_subtractions_code_3(context):
    val = fact(
        context,
        "other_subtractions_code_3",
        type="text",
        label="Other subtractions code 3"
    )
    if val is None:
        return no_value(evidence=[embedded("23. Other (Enter code letter(s) from Instruction 12.)")])
    return value(val, evidence=[embedded("23. Other (Enter code letter(s) from Instruction 12.)")])


@field_rule(
    target="md.source_documents.2025_form_515.page_2.field_53",
    type="text",
    mode="user_entry"
)
def form_515_other_subtractions_code_4(context):
    val = fact(
        context,
        "other_subtractions_code_4",
        type="text",
        label="Other subtractions code 4"
    )
    if val is None:
        return no_value(evidence=[embedded("23. Other (Enter code letter(s) from Instruction 12.)")])
    return value(val, evidence=[embedded("23. Other (Enter code letter(s) from Instruction 12.)")])


@field_rule(
    target="md.source_documents.2025_form_515.page_2.field_54",
    type="money",
    mode="user_entry"
)
def form_515_other_subtractions_amount(context):
    val = fact(
        context,
        "other_subtractions_amount",
        type="money",
        label="Other subtractions amount"
    )
    if val is None:
        return no_value(evidence=[embedded("23. Other (Enter code letter(s) from Instruction 12.)")])
    return value(
        val,
        evidence=[
            embedded("23. Other (Enter code letter(s) from Instruction 12.)"),
            instruction(
                "md.source_documents.2025_form_515.section_0022",
                "Line 23. OTHER SUBTRACTIONS FROM INCOME. To the\nextent that one or more of these items have been included in\nyour federal adjusted gross income, enter the total amount on\nLine 23 and identify each item using the code letter."
            ),
        ]
    )

@field_rule(
    target="md.source_documents.2025_form_515.page_2.field_55",
    type="money",
    mode="calculated",
    provides="total_subtractions_from_income"
)
def form_515_total_subtractions(context):
    line_22 = field(
        context,
        "md.source_documents.2025_form_515.page_2.field_49",
        type="money",
        blank="zero"
    )
    line_23 = field(
        context,
        "md.source_documents.2025_form_515.page_2.field_54",
        type="money",
        blank="zero"
    )
    return value(
        line_22 + line_23,
        evidence=[
            embedded("24. Total subtractions (Add Lines 22 and 23. See instructions.)."),
            instruction(
                "md.source_documents.2025_form_515.section_0024",
                "Line 24 Total Subtractions. (Add Lines 22 and 23)"
            ),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_2.field_56",
    type="money",
    mode="calculated",
    provides="maryland_adjusted_gross_income_before_subtraction_of_non_maryland_income"
)
def form_515_maryland_agi_before_non_maryland_subtractions(context):
    line_21 = field(
        context,
        "md.source_documents.2025_form_515.page_2.field_48",
        type="money"
    )
    line_24 = field(
        context,
        "md.source_documents.2025_form_515.page_2.field_55",
        type="money",
        blank="zero"
    )
    if line_21 is None:
        return no_value(
            evidence=[
                embedded("25. Maryland adjusted gross income before subtraction of non-Maryland income. (Subtract Line 24 from Line 21.)")
            ]
        )
    return value(
        line_21 - line_24,
        evidence=[
            embedded("25. Maryland adjusted gross income before subtraction of non-Maryland income. (Subtract Line 24 from Line 21.)")
        ]
    )

@field_rule(
    target="md.source_documents.2025_form_515.page_2.field_57",
    type="choice",
    mode="choice"
)
def deduction_method_standard(context):
    selected = choice(
        context,
        "deduction_method",
        label="Deduction method",
        options={
            "standard": "Standard Deduction Method",
            "itemized": "Itemized Deduction Method",
        }
    )
    if selected == "standard":
        return value(
            "standard",
            evidence=[
                embedded("27."),
                embedded("STANDARD\u2008DEDUCTION\u2008METHOD See Instruction 14 and enter amount"),
            ]
        )
    return no_value(
        evidence=[
            embedded("27."),
            embedded("STANDARD\u2008DEDUCTION\u2008METHOD See Instruction 14 and enter amount"),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_2.field_58",
    type="choice",
    mode="choice"
)
def deduction_method_itemized(context):
    selected = choice(
        context,
        "deduction_method",
        label="Deduction method",
        options={
            "standard": "Standard Deduction Method",
            "itemized": "Itemized Deduction Method",
        }
    )
    if selected == "itemized":
        return value(
            "itemized",
            evidence=[
                embedded("27."),
                embedded("ITEMIZED\u2008DEDUCTION\u2008METHOD See Instruction 15 and enter amount"),
            ]
        )
    return no_value(
        evidence=[
            embedded("27."),
            embedded("ITEMIZED\u2008DEDUCTION\u2008METHOD See Instruction 15 and enter amount"),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_2.field_59",
    type="money",
    mode="calculated",
    provides="nonresident_deduction_amount"
)
def form_515_nonresident_deduction_amount(context):
    ev_line_27 = embedded("27.")
    method = choice(
        context,
        "deduction_method",
        label="Deduction method",
        options={
            "standard": "Standard Deduction Method",
            "itemized": "Itemized Deduction Method",
        }
    )
    if method is None:
        return no_value(evidence=[ev_line_27])

    line_17_col_1 = field(
        context,
        "md.source_documents.2025_form_515.page_2.field_38",
        type="money"
    )
    line_25 = field(
        context,
        "md.source_documents.2025_form_515.page_2.field_56",
        type="money"
    )
    if line_17_col_1 is None or line_25 is None:
        return no_value(evidence=[ev_line_27])

    if line_25 <= dollars(0):
        agi_factor = 0.0
    elif line_17_col_1 <= dollars(0):
        agi_factor = 1.0
    else:
        factor = round_rate(line_25 / line_17_col_1, 6)
        if factor > 1.0:
            agi_factor = 1.0
        elif factor < 0.0:
            agi_factor = 0.0
        else:
            agi_factor = factor

    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single (If you can be claimed on another person's tax return, use Filing Status 6.)",
            "married_filing_jointly": "Married filing joint return or spouse had no income",
            "married_filing_separately": "Married filing separately, Spouse's SSN",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse with dependent child",
            "dependent_taxpayer": "Dependent taxpayer (Enter 0 in Exemption Box (A) - See Instruction 7.)",
        }
    )
    if status is None:
        return no_value(evidence=[ev_line_27])

    if method == "standard":
        ev_std_3350 = instruction(
            "md.source_documents.2025_form_515.section_0027",
            "your standard deduction amount is $3,350."
        )
        ev_std_6700 = instruction(
            "md.source_documents.2025_form_515.section_0027",
            "your standard deduction amount is\n$6,700."
        )
        ev_calc = instruction(
            "md.source_documents.2025_form_515.section_0028",
            "3. Total Maryland standard deduction\n(Multiply Line 1 by Line 2.).\nEnter here and on Line 27."
        )
        if status in ("single", "dependent_taxpayer", "married_filing_separately"):
            std_base = dollars(3350)
            ev_status = ev_std_3350
        else:
            std_base = dollars(6700)
            ev_status = ev_std_6700
        res = round_dollars(std_base * agi_factor)
        return value(res, evidence=[ev_line_27, ev_status, ev_calc])

    if method == "itemized":
        fed_itemized = fact(
            context,
            "federal_itemized_deductions",
            type="money",
            label="Total federal itemized deductions",
            description="From Line 17, federal Schedule A"
        )
        if fed_itemized is None:
            return no_value(evidence=[ev_line_27])

        state_and_local_taxes = fact(
            context,
            "state_and_local_income_taxes_deduction",
            type="money",
            label="State and local income taxes",
            description="State and local income taxes included in federal Schedule A, Line 5"
        )
        if state_and_local_taxes is None:
            state_and_local_taxes = dollars(0)

        ev_phaseout_mfs = instruction(
            "md.source_documents.2025_form_515.section_0034",
            "2. Itemized Deduction Phaseout Income Threshold. . . 2. $100,000"
        )
        ev_phaseout_other = instruction(
            "md.source_documents.2025_form_515.section_0034",
            "2. Itemized Deduction Phaseout Income Threshold.. . 2. $200,000"
        )
        ev_rate = instruction(
            "md.source_documents.2025_form_515.section_0034",
            "(multiply Line 3 by .075)"
        )
        if status == "married_filing_separately":
            threshold = dollars(100000)
            ev_thresh = ev_phaseout_mfs
        else:
            threshold = dollars(200000)
            ev_thresh = ev_phaseout_other

        if line_17_col_1 > threshold:
            excess = line_17_col_1 - threshold
            phaseout = round_dollars(excess * 0.075)
        else:
            phaseout = dollars(0)

        net_deductions = fed_itemized - state_and_local_taxes - phaseout
        if net_deductions < dollars(0):
            net_deductions = dollars(0)

        ev_ws_15a = instruction(
            "md.source_documents.2025_form_515.section_0030",
            "6. Total Maryland itemized deductions\n(Multiply Line 4 by Line 5.)\nEnter here and on Line 27."
        )
        res = round_dollars(net_deductions * agi_factor)
        return value(res, evidence=[ev_line_27, ev_thresh, ev_rate, ev_ws_15a])

    return no_value(evidence=[ev_line_27])

@field_rule(
    target="md.source_documents.2025_form_515.page_2.field_60",
    type="money",
    mode="calculated",
    provides="local_nonresident_net_income"
)
def form_515_net_income(context):
    line_25 = field(
        context,
        "md.source_documents.2025_form_515.page_2.field_56",
        type="money"
    )
    line_27 = field(
        context,
        "md.source_documents.2025_form_515.page_2.field_59",
        type="money"
    )
    if line_25 is None or line_27 is None:
        return no_value(
            evidence=[
                embedded("28. NET INCOME (Subtract Line 27 from Line 25.)")
            ]
        )
    return value(
        line_25 - line_27,
        evidence=[
            embedded("28. NET INCOME (Subtract Line 27 from Line 25.)")
        ]
    )

@field_rule(
    target="md.source_documents.2025_form_515.page_2.field_61",
    type="money",
    mode="calculated",
    provides="total_allowable_exemption_amount"
)
def form_515_total_allowable_exemption_amount(context):
    ev_line_29 = embedded("29. Total exemption amount (from EXEMPTIONS area, page 1) See Instruction 16")
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single (If you can be claimed on another person's tax return, use Filing Status 6.)",
            "married_filing_jointly": "Married filing joint return or spouse had no income",
            "married_filing_separately": "Married filing separately, Spouse's SSN",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse with dependent child",
            "dependent_taxpayer": "Dependent taxpayer (Enter 0 in Exemption Box (A) - See Instruction 7.)",
        }
    )
    if status is None:
        return no_value(evidence=[ev_line_29])

    fed_agi = field(
        context,
        "md.source_documents.2025_form_515.page_2.field_38",
        type="money"
    )
    if fed_agi is None:
        return no_value(evidence=[ev_line_29])

    lookup_agi = fed_agi
    if lookup_agi < dollars(0):
        lookup_agi = dollars(0)

    amount_per_exemption = lookup(
        context,
        "md.form515.exemption_amount_chart",
        keys=[status, lookup_agi],
        type="money",
        column="exemption_amount"
    )
    if amount_per_exemption is None:
        return no_value(evidence=[ev_line_29])

    personal_count = field(
        context,
        "md.source_documents.2025_form_515.page_1.field_44",
        type="whole_number",
        blank="zero"
    )
    dep_count = field(
        context,
        "md.source_documents.2025_form_515.page_1.field_52",
        type="whole_number",
        blank="zero"
    )
    age_blind_amt = field(
        context,
        "md.source_documents.2025_form_515.page_1.field_51",
        type="money",
        blank="zero"
    )

    total = ((personal_count + dep_count) * amount_per_exemption) + age_blind_amt
    return value(
        total,
        evidence=[
            ev_line_29,
            embedded("29."),
            instruction(
                "md.source_documents.2025_form_515.section_0017",
                "Complete the Dependent's Form 502B and the exemption area\non the front of the Form 515 to determine the amount of\nexemption allowance to enter on Line 29."
            ),
            instruction(
                "md.source_documents.2025_form_515.section_0020",
                "Use\nthe chart to determine the allowable exemption amount based upon the filing status."
            ),
        ]
    )

@field_rule(
    target="md.source_documents.2025_form_515.page_2.field_62",
    type="text",
    mode="calculated",
    provides="local_nonresident_agi_factor_integer_part"
)
def form_515_agi_factor_integer_part(context):
    ev_line_30 = embedded("30. Enter your AGI factor (from worksheet in Instruction 13).")
    ev_note = instruction(
        "md.source_documents.2025_form_515.section_0025",
        "NOTE: If Maryland adjusted gross income before subtractions\n(Line 2) is 0 or less, use 0 as your factor. If your federal adjust-\ned gross income (Line 1) is 0 or less and Line 2 is greater (or\nless) than 0, use 1.000000 as your factor."
    )
    ev_ws = instruction(
        "md.source_documents.2025_form_515.section_0026",
        "3. AGI factor. Divide Line 2 by Line 1 and\nenter on Form 515, Line 30. If less than or\ngreater than 1.000000, enter 1.000000."
    )

    line_17_col_1 = field(
        context,
        "md.source_documents.2025_form_515.page_2.field_38",
        type="money"
    )
    line_25 = field(
        context,
        "md.source_documents.2025_form_515.page_2.field_56",
        type="money"
    )
    if line_17_col_1 is None or line_25 is None:
        return no_value(evidence=[ev_line_30])

    if line_25 <= dollars(0):
        return value("0", evidence=[ev_line_30, ev_note, ev_ws])

    if line_17_col_1 <= dollars(0):
        return value("1", evidence=[ev_line_30, ev_note, ev_ws])

    factor = round_rate(line_25 / line_17_col_1, 6)
    if factor >= 1.0:
        return value("1", evidence=[ev_line_30, ev_note, ev_ws])

    return value("0", evidence=[ev_line_30, ev_note, ev_ws])


@field_rule(
    target="md.source_documents.2025_form_515.page_2.field_63",
    type="text",
    mode="calculated",
    provides="agi_factor_decimal_part"
)
def form_515_agi_factor_decimal_part(context):
    ev_line_30 = embedded("30. Enter your AGI factor (from worksheet in Instruction 13).")
    ev_note = instruction(
        "md.source_documents.2025_form_515.section_0025",
        "NOTE: If Maryland adjusted gross income before subtractions\n(Line 2) is 0 or less, use 0 as your factor. If your federal adjust-\ned gross income (Line 1) is 0 or less and Line 2 is greater (or\nless) than 0, use 1.000000 as your factor."
    )
    ev_ws = instruction(
        "md.source_documents.2025_form_515.section_0026",
        "3. AGI factor. Divide Line 2 by Line 1 and\nenter on Form 515, Line 30. If less than or\ngreater than 1.000000, enter 1.000000."
    )
    ev_ten = embedded("10. Rents, royalties, partnerships, estates, trusts, etc.")

    line_17_col_1 = field(
        context,
        "md.source_documents.2025_form_515.page_2.field_38",
        type="money"
    )
    line_25 = field(
        context,
        "md.source_documents.2025_form_515.page_2.field_56",
        type="money"
    )
    if line_17_col_1 is None or line_25 is None:
        return no_value(evidence=[ev_line_30])

    if line_25 <= dollars(0):
        return value("000000", evidence=[ev_line_30, ev_note, ev_ws])

    if line_17_col_1 <= dollars(0):
        return value("000000", evidence=[ev_line_30, ev_note, ev_ws])

    factor = round_rate(line_25 / line_17_col_1, 6)
    if factor >= 1.0 or factor <= 0.0:
        return value("000000", evidence=[ev_line_30, ev_note, ev_ws])

    f1 = factor * 10
    f2 = f1 * 10
    f3 = f2 * 10
    f4 = f3 * 10
    f5 = f4 * 10
    f6 = f5 * 10
    dec_val = whole_number(round_rate(f6, 0))

    d1 = digit(dec_val, 1, 6)
    d2 = digit(dec_val, 2, 6)
    d3 = digit(dec_val, 3, 6)
    d4 = digit(dec_val, 4, 6)
    d5 = digit(dec_val, 5, 6)
    d6 = digit(dec_val, 6, 6)
    dec_str = d1 + d2 + d3 + d4 + d5 + d6

    return value(dec_str, evidence=[ev_line_30, ev_note, ev_ws, ev_ten])

@field_rule(
    target="md.source_documents.2025_form_515.page_2.field_64",
    type="money",
    mode="calculated",
    provides="local_nonresident_maryland_exemption_allowance"
)
def form_515_maryland_exemption_allowance(context):
    ev_line_31 = embedded("31. Maryland exemption allowance (Multiply Line 29 by Line 30.)")
    ev_inst_16 = instruction(
        "md.source_documents.2025_form_515.section_0032",
        "You must adjust the total exemption amount on Line 29 using\nthe AGI\u2008factor from Instruction 13 to figure your Maryland ex-\nemption allowance."
    )
    ev_inst_13 = instruction(
        "md.source_documents.2025_form_515.section_0025",
        "NOTE: If Maryland adjusted gross income before subtractions\n(Line 2) is 0 or less, use 0 as your factor. If your federal adjust-\ned gross income (Line 1) is 0 or less and Line 2 is greater (or\nless) than 0, use 1.000000 as your factor."
    )
    ev_ws_13a = instruction(
        "md.source_documents.2025_form_515.section_0026",
        "3. AGI factor. Divide Line 2 by Line 1 and\nenter on Form 515, Line 30. If less than or\ngreater than 1.000000, enter 1.000000."
    )

    line_29 = field(
        context,
        "md.source_documents.2025_form_515.page_2.field_61",
        type="money"
    )
    line_17_col_1 = field(
        context,
        "md.source_documents.2025_form_515.page_2.field_38",
        type="money"
    )
    line_25 = field(
        context,
        "md.source_documents.2025_form_515.page_2.field_56",
        type="money"
    )
    if line_29 is None or line_17_col_1 is None or line_25 is None:
        return no_value(evidence=[ev_line_31])

    if line_25 <= dollars(0):
        agi_factor = 0.0
    elif line_17_col_1 <= dollars(0):
        agi_factor = 1.0
    else:
        factor = round_rate(line_25 / line_17_col_1, 6)
        if factor > 1.0:
            agi_factor = 1.0
        elif factor < 0.0:
            agi_factor = 0.0
        else:
            agi_factor = factor

    res = round_dollars(line_29 * agi_factor)
    return value(res, evidence=[ev_line_31, ev_inst_16, ev_inst_13, ev_ws_13a])


@field_rule(
    target="md.source_documents.2025_form_515.page_2.field_65",
    type="money",
    mode="calculated",
    provides="local_nonresident_taxable_net_income"
)
def form_515_taxable_net_income(context):
    line_28 = field(
        context,
        "md.source_documents.2025_form_515.page_2.field_60",
        type="money"
    )
    line_31 = field(
        context,
        "md.source_documents.2025_form_515.page_2.field_64",
        type="money"
    )
    if line_28 is None or line_31 is None:
        return no_value(
            evidence=[
                embedded("32. Taxable net income (Subtract Line 31 from Line 28.) Figure tax on Form 505NR.")
            ]
        )
    return value(
        line_28 - line_31,
        evidence=[
            embedded("32. Taxable net income (Subtract Line 31 from Line 28.) Figure tax on Form 505NR."),
            instruction(
                "md.source_documents.2025_form_515.section_0033",
                "Subtract Line 31 from Line 28, and enter this amount on Line 32."
            ),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_2.field_66",
    type="money",
    mode="copied"
)
def form_515_maryland_tax_from_form_505nr(context):
    val = semantic_value(
        context,
        "maryland_nonresident_tax",
        type="money"
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("33. Maryland tax from Line 16 of Form 505NR. (Attach Form 505NR.).")
            ]
        )
    return value(
        val,
        evidence=[
            embedded("33. Maryland tax from Line 16 of Form 505NR. (Attach Form 505NR.)."),
            instruction(
                "md.source_documents.2025_form_515.section_0035",
                "Line 16. Multiply Line 14 by Line 15 to arrive at your Maryland\ntax. Enter this amount on Line 16 and on Form 515, Line 33."
            ),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_2.field_67",
    type="money",
    mode="user_entry"
)
def form_515_recaptured_credit(context):
    val = fact(
        context,
        "recapture_student_loan_debt_relief_tax_credit",
        type="money",
        label="Recaptured credit from Part DD, Line 1 of Form 502CR"
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("33a. Recaptured credit from Part DD, Line 1 of Form 502CR. (Attach Form 502CR.)")
            ]
        )
    return value(
        val,
        evidence=[
            embedded("33a. Recaptured credit from Part DD, Line 1 of Form 502CR. (Attach Form 502CR.)"),
            instruction(
                "md.source_documents.2025_form_515.section_0037",
                "Line 33a. Recaptured Credit.Recaptured Credit from Part DD.\nEnter the amount of recaptured credit from Part DD, Line 1 on\nthe Form 502CR."
            ),
        ]
    )

@field_rule(
    target="md.source_documents.2025_form_515.page_2.field_68",
    type="money",
    mode="calculated",
    provides="form_515_poverty_level_credit"
)
def form_515_poverty_level_credit(context):
    ev_line_34 = embedded("34. Poverty level credit (See Instruction 19.).")
    ev_ineligible = instruction(
        "md.source_documents.2025_form_515.section_0038",
        "If you checked filing status 6 on your Maryland return, you are not eligible for this credit."
    )
    ev_condition = instruction(
        "md.source_documents.2025_form_515.section_0039",
        "if your income is less\nthan or equal to the poverty income guideLines."
    )
    ev_rate = instruction(
        "md.source_documents.2025_form_515.section_0039",
        "5% of your earned income"
    )
    ev_factor = instruction(
        "md.source_documents.2025_form_515.section_0038",
        "(from Line 9 of Form 505NR). Enter that amount here and on Line 34 of Form 515."
    )
    ev_eight = embedded("8. Other gains or (losses) (from federal Form 4797). . . . 8.")

    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single (If you can be claimed on another person's tax return, use Filing Status 6.)",
            "married_filing_jointly": "Married filing joint return or spouse had no income",
            "married_filing_separately": "Married filing separately, Spouse's SSN",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse with dependent child",
            "dependent_taxpayer": "Dependent taxpayer (Enter 0 in Exemption Box (A) - See Instruction 7.)",
        }
    )
    if status == "dependent_taxpayer":
        return no_value(evidence=[ev_line_34, ev_ineligible])

    personal_persons = field(
        context,
        "md.source_documents.2025_form_515.page_1.field_44",
        type="whole_number"
    )
    if personal_persons is None:
        personal_persons = 1

    dep_count = semantic_value(context, "regular_dependents_count", type="whole_number")
    if dep_count is None:
        dep_count = fact(
            context,
            "dependents_count",
            type="whole_number",
            label="Number of dependents"
        )
    if dep_count is None:
        dep_count = field(
            context,
            "md.source_documents.2025_form_515.page_1.field_52",
            type="whole_number",
            blank="zero"
        )

    household_size = personal_persons + dep_count
    if household_size < 1:
        household_size = 1

    if household_size <= 8:
        poverty_guideline = lookup(
            context,
            "md.form515.poverty_income_guidelines",
            keys=[household_size],
            type="money",
            column="income_level"
        )
    else:
        base_8 = lookup(
            context,
            "md.form515.poverty_income_guidelines",
            keys=[whole_number(8)],
            type="money",
            column="income_level"
        )
        poverty_guideline = (base_8 + (household_size - 8) * dollars(5500)) if base_8 is not None else None
    if poverty_guideline is None:
        return no_value(evidence=[ev_line_34, ev_eight])

    line_21 = field(
        context,
        "md.source_documents.2025_form_515.page_2.field_48",
        type="money"
    )
    if line_21 is None:
        return no_value(evidence=[ev_line_34, ev_eight])

    ei = fact(context, "earned_income", type="money", label="Earned income")
    if ei is None:
        ei = field(
            context,
            "md.source_documents.2025_form_515.page_2.field_3",
            type="money"
        )
    if ei is None or ei <= dollars(0):
        return no_value(evidence=[ev_line_34, ev_condition, ev_eight])
    if max(line_21, ei) > poverty_guideline:
        return no_value(evidence=[ev_line_34, ev_condition, ev_eight])
        return no_value(evidence=[ev_line_34, ev_eight])

    md_agi = semantic_value(
        context,
        "nonresident_maryland_adjusted_gross_income",
        type="money"
    )
    if md_agi is None:
        md_agi = field(
            context,
            "md.source_documents.2025_form_515.page_2.field_56",
            type="money"
        )
    fed_agi = field(
        context,
        "md.source_documents.2025_form_515.page_2.field_38",
        type="money"
    )
    if md_agi is None or fed_agi is None:
        return no_value(evidence=[ev_line_34, ev_eight])

    if md_agi <= dollars(0):
        factor = 0.0
    elif fed_agi <= dollars(0):
        factor = 1.0
    else:
        calc_factor = round_rate(md_agi / fed_agi, 6)
        if calc_factor > 1.0:
            factor = 1.0
        elif calc_factor < 0.0:
            factor = 0.0
        else:
            factor = calc_factor

    credit_base = round_dollars(ei * 0.05)
    credit = round_dollars(credit_base * factor)
    if credit <= dollars(0):
        return no_value(evidence=[ev_line_34, ev_rate, ev_factor, ev_eight])

    return value(credit, evidence=[ev_line_34, ev_rate, ev_factor, ev_eight])

@field_rule(
    target="md.source_documents.2025_form_515.page_2.field_69",
    type="money",
    mode="copied"
)
def form_515_income_tax_credits_part_aa(context):
    val = semantic_value(
        context,
        "part_aa_total_credits",
        type="money"
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("35. Income tax credits from Part AA, Line 14 of Form 502CR. (Attach Form 502CR. See instructions.)."),
                embedded("35."),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("35. Income tax credits from Part AA, Line 14 of Form 502CR. (Attach Form 502CR. See instructions.)."),
            embedded("35."),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_3.field_1",
    type="text",
    mode="copied"
)
def form_515_taxpayer_name_page_3(context):
    val = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name of taxpayer(s)"
    )
    if val is None:
        return no_value(evidence=[embedded("NAME")])
    return value(val, evidence=[embedded("NAME")])


@field_rule(
    target="md.source_documents.2025_form_515.page_3.field_2",
    type="text",
    mode="copied"
)
def form_515_taxpayer_ssn_page_3(context):
    val = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Taxpayer Social Security Number"
    )
    if val is None:
        return no_value(evidence=[embedded("SSN")])
    return value(val, evidence=[embedded("SSN")])


@field_rule(
    target="md.source_documents.2025_form_515.page_3.field_3",
    type="money",
    mode="calculated",
    provides="form_515_total_credits"
)
def form_515_total_credits(context):
    line_34 = field(
        context,
        "md.source_documents.2025_form_515.page_2.field_68",
        type="money",
        blank="zero"
    )
    line_35 = field(
        context,
        "md.source_documents.2025_form_515.page_2.field_69",
        type="money",
        blank="zero"
    )
    total = line_34 + line_35
    return value(
        total,
        evidence=[
            embedded("37. Total credits (Add Lines 34 through 36.)"),
            embedded("37."),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_3.field_4",
    type="money",
    mode="calculated",
    provides="form_515_maryland_tax_after_credits"
)
def form_515_maryland_tax_after_credits(context):
    line_33 = field(
        context,
        "md.source_documents.2025_form_515.page_2.field_66",
        type="money"
    )
    if line_33 is None:
        return no_value(
            evidence=[
                embedded("38. Maryland tax after credits (Subtract Line 37 from the sum of Line 33 and 33a) If less than 0, enter 0."),
                embedded("38."),
            ]
        )
    line_33a = field(
        context,
        "md.source_documents.2025_form_515.page_2.field_67",
        type="money",
        blank="zero"
    )
    line_37 = field(
        context,
        "md.source_documents.2025_form_515.page_3.field_3",
        type="money",
        blank="zero"
    )
    tax_after_credits = (line_33 + line_33a) - line_37
    if tax_after_credits < dollars(0):
        tax_after_credits = dollars(0)
    return value(
        tax_after_credits,
        evidence=[
            embedded("38. Maryland tax after credits (Subtract Line 37 from the sum of Line 33 and 33a) If less than 0, enter 0."),
            embedded("38."),
        ]
    )

@field_rule(
    target="md.source_documents.2025_form_515.page_3.field_5",
    type="rate",
    mode="calculated",
    provides="form_515_local_tax_rate"
)
def form_515_local_tax_rate(context):
    ev = [
        embedded("Enter local tax rate used. See Instruction 20."),
        instruction(
            "md.source_documents.2025_form_515.section_0040",
            "Use the LO-\nCAL TAX RATE CHART and Form 505NR to figure your local in-\ncome tax. Use the Maryland county (or Baltimore City) in which\nyou were employed on the last day of the tax year and\nwhich you showed in the box at the top of Form 515."
        ),
    ]
    county = field(
        context,
        "md.source_documents.2025_form_515.page_1.field_12",
        type="text"
    )
    if county is None:
        return no_value(evidence=ev)

    c_norm = county
    if c_norm in ("Prince George's", "Prince George's County"):
        c_norm = "Prince George’s County"
    elif c_norm in ("Queen Anne's", "Queen Anne's County"):
        c_norm = "Queen Anne’s County"
    elif c_norm in ("St. Mary's", "St. Mary's County"):
        c_norm = "St. Mary’s County"

    if "Frederick" in c_norm or "frederick" in c_norm:
        status = choice(context, 'filing_status', label='Filing status', options={'single': "Single (If you can be claimed on another person's tax return, use Filing Status 6.)", 'married_filing_jointly': 'Married filing joint return or spouse had no income', 'married_filing_separately': "Married filing separately, Spouse's SSN", 'head_of_household': 'Head of household', 'qualifying_surviving_spouse': 'Qualifying surviving spouse with dependent child', 'dependent_taxpayer': 'Dependent taxpayer (Enter 0 in Exemption Box (A) - See Instruction 7.)'})
        ti = semantic_value(context, 'maryland_taxable_net_income', type='money')
        if ti is None:
            ti = field(context, 'md.source_documents.2025_form_515.page_2.field_65', type='money', blank='zero')
        if status in ('married_filing_jointly', 'head_of_household', 'qualifying_surviving_spouse'):
            f_rate = 0.0225 if ti <= dollars(25000) else (0.0275 if ti <= dollars(100000) else (0.0296 if ti <= dollars(250000) else 0.032))
        else:
            f_rate = 0.0225 if ti <= dollars(25000) else (0.0275 if ti <= dollars(50000) else (0.0296 if ti <= dollars(150000) else 0.032))
        return value(f_rate, evidence=ev)

    if "Anne Arundel" in c_norm or "anne arundel" in c_norm:
        status = choice(context, 'filing_status', label='Filing status', options={'single': "Single (If you can be claimed on another person's tax return, use Filing Status 6.)", 'married_filing_jointly': 'Married filing joint return or spouse had no income', 'married_filing_separately': "Married filing separately, Spouse's SSN", 'head_of_household': 'Head of household', 'qualifying_surviving_spouse': 'Qualifying surviving spouse with dependent child', 'dependent_taxpayer': 'Dependent taxpayer (Enter 0 in Exemption Box (A) - See Instruction 7.)'})
        ti = semantic_value(context, 'maryland_taxable_net_income', type='money')
        if ti is None:
            ti = field(context, 'md.source_documents.2025_form_515.page_2.field_65', type='money', blank='zero')
        if ti <= dollars(0):
            return value(0.027, evidence=ev)
        if status in ('married_filing_jointly', 'head_of_household', 'qualifying_surviving_spouse'):
            aa_tax = ti * 0.027 if ti <= dollars(75000) else (dollars(2025) + (ti - dollars(75000)) * 0.0294 if ti <= dollars(480000) else dollars(13932) + (ti - dollars(480000)) * 0.032)
        else:
            aa_tax = ti * 0.027 if ti <= dollars(50000) else (dollars(1350) + (ti - dollars(50000)) * 0.0294 if ti <= dollars(400000) else dollars(11640) + (ti - dollars(400000)) * 0.032)
        return value(round_rate(aa_tax / ti, 6), evidence=ev)

    rate = lookup(
        context,
        "md.form515.local_tax_rate_chart",
        keys=[c_norm],
        type="rate",
        column="rate"
    )
    if rate is None:
        county_with_county = c_norm + " County"
        rate = lookup(
            context,
            "md.form515.local_tax_rate_chart",
            keys=[county_with_county],
            type="rate",
            column="rate"
        )

    if rate is None:
        return no_value(evidence=ev)

    return value(rate, evidence=ev)


@field_rule(
    target="md.source_documents.2025_form_515.page_3.field_6",
    type="money",
    mode="copied"
)
def form_515_local_tax_from_line_18_form_505nr(context):
    val = semantic_value(
        context,
        "local_income_tax",
        type="money"
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("39. Local tax from Line 18 of Form 505NR."),
                embedded("39."),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("39. Local tax from Line 18 of Form 505NR."),
            embedded("39."),
            instruction(
                "md.source_documents.2025_form_515.section_0035",
                "Multiply Line 13 by this local tax rate\nand enter this amount on Line 18 and on\u2008Form 515, Line 39. If\nLine 13 is 0 or less, enter 0 on Line 18 and on Form 515 Line 39."
            ),
        ]
    )

@field_rule(
    target="md.source_documents.2025_form_515.page_3.field_7",
    type="money",
    mode="calculated",
    provides="form_515_local_poverty_level_credit"
)
def form_515_local_poverty_level_credit(context):
    ev_line_40 = embedded("40. Local poverty level credit (from Local Poverty Level Credit Worksheet in Instruction 20.).")
    ev_line_40_num = embedded("40.")
    ev_inst_rule = instruction(
        "md.source_documents.2025_form_515.section_0040",
        "Local poverty level credit. If you calculated a poverty level\ncredit on Line 34 of Form 515, complete the LOCAL POVERTY\nLEVEL CREDIT WORKSHEET (20)."
    )
    ev_line_a = instruction(
        "md.source_documents.2025_form_515.section_0040",
        "A. Enter the amount from Line 2 of the\n\nSTATE POVERTY LEVEL CREDIT\nWORKSHEET (19A). . . . . . . . . . A._________"
    )
    ev_line_b = instruction(
        "md.source_documents.2025_form_515.section_0040",
        "Anne Arundel County\nresidents use .0270"
    )
    ev_line_c = instruction(
        "md.source_documents.2025_form_515.section_0040",
        "C. MULTIPLY Line A by Line B. . . . . . . . C._________"
    )
    ev_line_d = instruction(
        "md.source_documents.2025_form_515.section_0040",
        "D. Multiply Line C by the Maryland income\n\nfactor\n(from Line 9 of\nForm 505NR).Enter the amount here and on\n\nLine 40 of Form 515 . . . . . . . . D._________"
    )
    ev_factor_inst = instruction(
        "md.source_documents.2025_form_515.section_0035",
        "Line 9. Compute your Maryland income factor by dividing Line\n8 by Line 3. Carry the factor to six decimal places. The factor\ncannot exceed 1 (100%) and cannot be less than zero (0%). If\nLine 8 is 0 or less, the factor is 0. If Line 8 is greater than 0 and\nLine 3 is 0 or less, the factor is 1."
    )

    line_34 = field(
        context,
        "md.source_documents.2025_form_515.page_2.field_68",
        type="money"
    )
    if line_34 is None or line_34 <= dollars(0):
        return no_value(evidence=[ev_line_40, ev_line_40_num, ev_inst_rule])

    ei = fact(context, "earned_income", type="money", label="Earned income")
    if ei is None:
        ei = field(
            context,
            "md.source_documents.2025_form_515.page_2.field_3",
            type="money"
        )
    if ei is None or ei <= dollars(0):
        return no_value(evidence=[ev_line_40, ev_line_40_num, ev_line_a])

    rate = field(
        context,
        "md.source_documents.2025_form_515.page_3.field_5",
        type="rate"
    )
    if rate is None:
        county = field(
            context,
            "md.source_documents.2025_form_515.page_1.field_12",
            type="text"
        )
        if county in ("Anne Arundel", "Anne Arundel County"):
            rate = 0.0270

    if rate is None:
        return no_value(evidence=[ev_line_40, ev_line_40_num, ev_line_b])

    md_agi = semantic_value(
        context,
        "nonresident_maryland_adjusted_gross_income",
        type="money"
    )
    if md_agi is None:
        md_agi = field(
            context,
            "md.source_documents.2025_form_515.page_2.field_56",
            type="money"
        )
    fed_agi = field(
        context,
        "md.source_documents.2025_form_515.page_2.field_38",
        type="money"
    )
    if md_agi is None or fed_agi is None:
        return no_value(evidence=[ev_line_40, ev_line_40_num, ev_factor_inst])

    if md_agi <= dollars(0):
        factor = 0.0
    elif fed_agi <= dollars(0):
        factor = 1.0
    else:
        calc_factor = round_rate(md_agi / fed_agi, 6)
        if calc_factor > 1.0:
            factor = 1.0
        elif calc_factor < 0.0:
            factor = 0.0
        else:
            factor = calc_factor

    line_c = round_dollars(ei * rate)
    credit = round_dollars(line_c * factor)
    if credit <= dollars(0):
        return no_value(evidence=[ev_line_40, ev_line_40_num, ev_line_d])

    return value(
        credit,
        evidence=[
            ev_line_40,
            ev_line_40_num,
            ev_inst_rule,
            ev_line_a,
            ev_line_b,
            ev_line_c,
            ev_line_d,
            ev_factor_inst,
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_3.field_8",
    type="money",
    mode="calculated",
    provides="form_515_local_tax_after_credits"
)
def form_515_local_tax_after_credits(context):
    ev_line_41 = embedded("41. Local tax after credits (Subtract Line 40 from Line 39.) If less than 0, enter 0")
    ev_line_41_num = embedded("41.")

    line_39 = field(
        context,
        "md.source_documents.2025_form_515.page_3.field_6",
        type="money"
    )
    if line_39 is None:
        return no_value(evidence=[ev_line_41, ev_line_41_num])

    line_40 = field(
        context,
        "md.source_documents.2025_form_515.page_3.field_7",
        type="money",
        blank="zero"
    )
    tax_after_credits = line_39 - line_40
    if tax_after_credits < dollars(0):
        tax_after_credits = dollars(0)

    return value(
        tax_after_credits,
        evidence=[ev_line_41, ev_line_41_num]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_3.field_9",
    type="money",
    mode="calculated",
    provides="form_515_total_maryland_and_local_tax"
)
def form_515_total_maryland_and_local_tax(context):
    ev_line_42 = embedded("42. Total Maryland and local tax (Add Lines 38 and 41.).")
    ev_line_42_num = embedded("42.")

    raw_38 = field(
        context,
        "md.source_documents.2025_form_515.page_3.field_4",
        type="money"
    )
    raw_41 = field(
        context,
        "md.source_documents.2025_form_515.page_3.field_8",
        type="money"
    )
    if raw_38 is None and raw_41 is None:
        return no_value(evidence=[ev_line_42, ev_line_42_num])

    line_38 = field(
        context,
        "md.source_documents.2025_form_515.page_3.field_4",
        type="money",
        blank="zero"
    )
    line_41 = field(
        context,
        "md.source_documents.2025_form_515.page_3.field_8",
        type="money",
        blank="zero"
    )
    return value(
        line_38 + line_41,
        evidence=[ev_line_42, ev_line_42_num]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_3.field_10",
    type="money",
    mode="user_entry"
)
def form_515_contribution_chesapeake_bay_fund(context):
    val = fact(
        context,
        "contribution_chesapeake_bay_endangered_species_fund",
        type="money",
        label="Contribution to Chesapeake Bay and Endangered Species Fund"
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("43. Contribution to Chesapeake Bay and Endangered Species Fund"),
                embedded("43."),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("43. Contribution to Chesapeake Bay and Endangered Species Fund"),
            embedded("43."),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_3.field_11",
    type="money",
    mode="user_entry"
)
def form_515_contribution_developmental_disabilities_fund(context):
    val = fact(
        context,
        "contribution_developmental_disabilities_services_support_fund",
        type="money",
        label="Contribution to Developmental Disabilities Services and Support Fund"
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("44. Contribution to Developmental Disabilities Services and Support Fund."),
                embedded("44."),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("44. Contribution to Developmental Disabilities Services and Support Fund."),
            embedded("44."),
        ]
    )

@field_rule(
    target="md.source_documents.2025_form_515.page_3.field_12",
    type="money",
    mode="user_entry"
)
def form_515_contribution_maryland_cancer_fund(context):
    val = fact(
        context,
        "contribution_maryland_cancer_fund",
        type="money",
        label="Contribution to Maryland Cancer Fund"
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("45. Contribution to Maryland Cancer Fund."),
                embedded("45."),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("45. Contribution to Maryland Cancer Fund."),
            embedded("45."),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_3.field_13",
    type="money",
    mode="user_entry"
)
def form_515_contribution_fair_campaign_financing_fund(context):
    val = fact(
        context,
        "contribution_fair_campaign_financing_fund",
        type="money",
        label="Contribution to Fair Campaign Financing Fund"
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("46. Contribution to Fair Campaign Financing Fund."),
                embedded("46."),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("46. Contribution to Fair Campaign Financing Fund."),
            embedded("46."),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_3.field_14",
    type="money",
    mode="user_entry"
)
def form_515_contribution_maryland_veterans_trust_fund(context):
    val = fact(
        context,
        "contribution_maryland_veterans_trust_fund",
        type="money",
        label="Contribution to Maryland Veterans Trust Fund"
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("47. Contribution to Maryland Veterans Trust Fund."),
                embedded("47."),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("47. Contribution to Maryland Veterans Trust Fund."),
            embedded("47."),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_3.field_15",
    type="money",
    mode="calculated",
    provides="form_515_total_maryland_and_local_tax_and_contributions"
)
def form_515_total_maryland_and_local_tax_and_contributions(context):
    ev_line_48 = embedded("48. Total Maryland income tax, local income tax and contributions (Add Lines 42 through 47.).")
    ev_line_48_num = embedded("48.")

    raw_42 = field(
        context,
        "md.source_documents.2025_form_515.page_3.field_9",
        type="money"
    )
    if raw_42 is None:
        return no_value(evidence=[ev_line_48, ev_line_48_num])

    line_43 = field(
        context,
        "md.source_documents.2025_form_515.page_3.field_10",
        type="money",
        blank="zero"
    )
    line_44 = field(
        context,
        "md.source_documents.2025_form_515.page_3.field_11",
        type="money",
        blank="zero"
    )
    line_45 = field(
        context,
        "md.source_documents.2025_form_515.page_3.field_12",
        type="money",
        blank="zero"
    )
    line_46 = field(
        context,
        "md.source_documents.2025_form_515.page_3.field_13",
        type="money",
        blank="zero"
    )
    line_47 = field(
        context,
        "md.source_documents.2025_form_515.page_3.field_14",
        type="money",
        blank="zero"
    )

    total = raw_42 + line_43 + line_44 + line_45 + line_46 + line_47
    return value(
        total,
        evidence=[ev_line_48, ev_line_48_num]
    )

@field_rule(
    target="md.source_documents.2025_form_515.page_3.field_16",
    type="whole_number",
    mode="user_entry"
)
def form_515_total_maryland_and_local_tax_withheld_dollars(context):
    val = fact(
        context,
        "total_maryland_and_local_tax_withheld.dollars",
        type="whole_number",
        label="Total Maryland and local tax withheld (dollars)"
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("49. Total Maryland and local tax withheld (Enter total from your W-2 and 1099 forms and attach"),
                embedded("49."),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("49. Total Maryland and local tax withheld (Enter total from your W-2 and 1099 forms and attach"),
            embedded("49."),
            instruction(
                "md.source_documents.2025_form_515.section_0041",
                "Line 49. Write the total Maryland and local tax withheld as shown\non the wage and tax statements (Forms W-2, W-2G or 1099) you\nhave received. Add up the amounts identified as Maryland and\nlocal tax withheld on each form and write the total on Line 49."
            ),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_3.field_17",
    type="whole_number",
    mode="user_entry"
)
def form_515_total_maryland_and_local_tax_withheld_cents(context):
    val = fact(
        context,
        "total_maryland_and_local_tax_withheld.cents",
        type="whole_number",
        label="Total Maryland and local tax withheld (cents)"
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("49. Total Maryland and local tax withheld (Enter total from your W-2 and 1099 forms and attach"),
                embedded("49."),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("49. Total Maryland and local tax withheld (Enter total from your W-2 and 1099 forms and attach"),
            embedded("49."),
            instruction(
                "md.source_documents.2025_form_515.section_0041",
                "Line 49. Write the total Maryland and local tax withheld as shown\non the wage and tax statements (Forms W-2, W-2G or 1099) you\nhave received. Add up the amounts identified as Maryland and\nlocal tax withheld on each form and write the total on Line 49."
            ),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_3.field_18",
    type="whole_number",
    mode="user_entry"
)
def form_515_estimated_tax_payments_and_extension_dollars(context):
    val = fact(
        context,
        "estimated_tax_payments_and_credits.dollars",
        type="whole_number",
        label="2025 estimated tax payments, amount applied from 2024 return and payments made with an extension request (dollars)"
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("50. 2025 estimated tax payments, amount applied from 2024 return and payments made with an"),
                embedded("extension request."),
                embedded("50."),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("50. 2025 estimated tax payments, amount applied from 2024 return and payments made with an"),
            embedded("extension request."),
            embedded("50."),
            instruction(
                "md.source_documents.2025_form_515.section_0041",
                "Line 50. Enter on Line 50 the total of:\n\na. Maryland estimated tax payments;\n\nb. amount applied from 2024 return; AND\n\nc. payment made with a request for an automatic extension of\n\ntime to file your return."
            ),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_3.field_19",
    type="whole_number",
    mode="user_entry"
)
def form_515_estimated_tax_payments_and_extension_cents(context):
    val = fact(
        context,
        "estimated_tax_payments_and_credits.cents",
        type="whole_number",
        label="2025 estimated tax payments, amount applied from 2024 return and payments made with an extension request (cents)"
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("50. 2025 estimated tax payments, amount applied from 2024 return and payments made with an"),
                embedded("extension request."),
                embedded("50."),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("50. 2025 estimated tax payments, amount applied from 2024 return and payments made with an"),
            embedded("extension request."),
            embedded("50."),
            instruction(
                "md.source_documents.2025_form_515.section_0041",
                "Line 50. Enter on Line 50 the total of:\n\na. Maryland estimated tax payments;\n\nb. amount applied from 2024 return; AND\n\nc. payment made with a request for an automatic extension of\n\ntime to file your return."
            ),
        ]
    )

@field_rule(
    target="md.source_documents.2025_form_515.page_3.field_20",
    type="money",
    mode="calculated",
    provides="form_515_pa_resident_maryland_tax_credit"
)
def form_515_pa_resident_maryland_tax_credit(context):
    state = field(
        context,
        "md.source_documents.2025_form_515.page_1.field_28",
        type="text"
    )
    pa_county = field(
        context,
        "md.source_documents.2025_form_515.page_1.field_29",
        type="text"
    )
    is_pa = False
    if state is not None:
        if state == "PA" or state == "pa" or state == "Pennsylvania":
            is_pa = True
    if pa_county is not None:
        is_pa = True

    if not is_pa:
        return no_value(
            evidence=[
                embedded("51. Enter amount of Maryland tax from Line 38 if Pennsylvania resident"),
                instruction(
                    "md.source_documents.2025_form_515.section_0041",
                    "Line 51. Complete this Line only if you are a Pennsylvania resi-\ndent. Residents of local jurisdictions that impose a local income\nor earnings tax on Maryland residents are subject to both the\nState and the local tax on wages earned in Maryland."
                ),
            ]
        )

    line_38 = field(
        context,
        "md.source_documents.2025_form_515.page_3.field_4",
        type="money"
    )
    if line_38 is None:
        return no_value(
            evidence=[
                embedded("51. Enter amount of Maryland tax from Line 38 if Pennsylvania resident")
            ]
        )

    return value(
        line_38,
        evidence=[
            embedded("51. Enter amount of Maryland tax from Line 38 if Pennsylvania resident"),
            instruction(
                "md.source_documents.2025_form_515.section_0041",
                "Line 51. Complete this Line only if you are a Pennsylvania resi-\ndent. Residents of local jurisdictions that impose a local income\nor earnings tax on Maryland residents are subject to both the\nState and the local tax on wages earned in Maryland."
            ),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_3.field_21",
    type="whole_number",
    mode="calculated",
    provides="form_515_pa_resident_maryland_tax_credit_cents"
)
def form_515_pa_resident_maryland_tax_credit_cents(context):
    dollars_val = field(
        context,
        "md.source_documents.2025_form_515.page_3.field_20",
        type="money"
    )
    if dollars_val is None:
        return no_value(
            evidence=[
                embedded("51. Enter amount of Maryland tax from Line 38 if Pennsylvania resident")
            ]
        )

    return value(
        0,
        evidence=[
            embedded("51. Enter amount of Maryland tax from Line 38 if Pennsylvania resident"),
            embedded("38. Maryland tax after credits (Subtract Line 37 from the sum of Line 33 and 33a) If less than 0, enter 0. . . . . 38.	00"),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_3.field_22",
    type="money",
    mode="copied"
)
def form_515_refundable_personal_income_tax_credits(context):
    val = semantic_value(
        context,
        "part_cc_total_refundable_credits",
        type="money"
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("52. Refundable personal income tax credits from Part CC, Line 10 of Form 502CR (Attach Form 502CR."),
                embedded("See Instruction 21.)."),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("52. Refundable personal income tax credits from Part CC, Line 10 of Form 502CR (Attach Form 502CR."),
            embedded("See Instruction 21.)."),
            instruction(
                "md.source_documents.2025_form_515.section_0041",
                "Line 52. REFUNDABLE INCOME TAX CREDITS. Enter the amount\nfrom Line 10, Part CC of Form 502CR."
            ),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_3.field_23",
    type="whole_number",
    mode="calculated",
    provides="form_515_refundable_credits_cents"
)
def form_515_refundable_personal_income_tax_credits_cents(context):
    dollars_val = field(
        context,
        "md.source_documents.2025_form_515.page_3.field_22",
        type="money"
    )
    if dollars_val is None:
        return no_value(
            evidence=[
                embedded("52. Refundable personal income tax credits from Part CC, Line 10 of Form 502CR (Attach Form 502CR.")
            ]
        )
    return value(
        0,
        evidence=[
            embedded("52. Refundable personal income tax credits from Part CC, Line 10 of Form 502CR (Attach Form 502CR."),
            instruction(
                "md.source_documents.2025_form_515.section_0041",
                "Line 52. REFUNDABLE INCOME TAX CREDITS. Enter the amount\nfrom Line 10, Part CC of Form 502CR."
            ),
        ]
    )

@field_rule(
    target="md.source_documents.2025_form_515.page_3.field_24",
    type="money",
    mode="calculated",
    provides="form_515_total_payments_and_credits"
)
def form_515_total_payments_and_credits(context):
    d49 = field(
        context,
        "md.source_documents.2025_form_515.page_3.field_16",
        type="whole_number",
        blank="zero"
    )
    c49 = field(
        context,
        "md.source_documents.2025_form_515.page_3.field_17",
        type="whole_number",
        blank="zero"
    )
    d50 = field(
        context,
        "md.source_documents.2025_form_515.page_3.field_18",
        type="whole_number",
        blank="zero"
    )
    c50 = field(
        context,
        "md.source_documents.2025_form_515.page_3.field_19",
        type="whole_number",
        blank="zero"
    )
    d51 = field(
        context,
        "md.source_documents.2025_form_515.page_3.field_20",
        type="money",
        blank="zero"
    )
    c51 = field(
        context,
        "md.source_documents.2025_form_515.page_3.field_21",
        type="whole_number",
        blank="zero"
    )
    d52 = field(
        context,
        "md.source_documents.2025_form_515.page_3.field_22",
        type="money",
        blank="zero"
    )
    c52 = field(
        context,
        "md.source_documents.2025_form_515.page_3.field_23",
        type="whole_number",
        blank="zero"
    )

    total = (
        dollars(d49)
        + cents(c49)
        + dollars(d50)
        + cents(c50)
        + d51
        + cents(c51)
        + d52
        + cents(c52)
    )
    return value(
        total,
        evidence=[
            embedded("53. Total payments and credits (Add Lines 49 through 52.)."),
            instruction(
                "md.source_documents.2025_form_515.section_0041",
                "Write your taxes paid and credits on Lines 49-52."
            ),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_3.field_25",
    type="whole_number",
    mode="calculated",
    provides="form_515_total_payments_and_credits_cents"
)
def form_515_total_payments_and_credits_cents(context):
    c49 = field(
        context,
        "md.source_documents.2025_form_515.page_3.field_17",
        type="whole_number",
        blank="zero"
    )
    c50 = field(
        context,
        "md.source_documents.2025_form_515.page_3.field_19",
        type="whole_number",
        blank="zero"
    )
    c51 = field(
        context,
        "md.source_documents.2025_form_515.page_3.field_21",
        type="whole_number",
        blank="zero"
    )
    c52 = field(
        context,
        "md.source_documents.2025_form_515.page_3.field_23",
        type="whole_number",
        blank="zero"
    )

    total_cents = c49 + c50 + c51 + c52
    return value(
        total_cents,
        evidence=[
            embedded("53. Total payments and credits (Add Lines 49 through 52.)."),
            instruction(
                "md.source_documents.2025_form_515.section_0041",
                "Write your taxes paid and credits on Lines 49-52."
            ),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_3.field_26",
    type="money",
    mode="calculated",
    provides="form_515_balance_due"
)
def form_515_balance_due(context):
    ev_line_54 = embedded("54. Balance due (If Line 48 is more than Line 53, subtract Line 53 from Line 48.).")
    ev_inst_22 = instruction(
        "md.source_documents.2025_form_515.section_0042",
        "Calculate the balance due (Line 54) or overpayment (Line 55)."
    )
    line_48 = field(
        context,
        "md.source_documents.2025_form_515.page_3.field_15",
        type="money"
    )
    line_53 = field(
        context,
        "md.source_documents.2025_form_515.page_3.field_24",
        type="money",
        blank="zero"
    )
    if line_48 is None:
        return no_value(evidence=[ev_line_54, ev_inst_22])

    if line_48 > line_53:
        return value(
            line_48 - line_53,
            evidence=[ev_line_54, ev_inst_22]
        )
    return no_value(evidence=[ev_line_54, ev_inst_22])


@field_rule(
    target="md.source_documents.2025_form_515.page_3.field_27",
    type="whole_number",
    mode="calculated",
    provides="form_515_balance_due_cents"
)
def form_515_balance_due_cents(context):
    ev_line_54 = embedded("54. Balance due (If Line 48 is more than Line 53, subtract Line 53 from Line 48.).")
    ev_inst_22 = instruction(
        "md.source_documents.2025_form_515.section_0042",
        "Calculate the balance due (Line 54) or overpayment (Line 55)."
    )
    balance_due = field(
        context,
        "md.source_documents.2025_form_515.page_3.field_26",
        type="money"
    )
    if balance_due is None:
        return no_value(evidence=[ev_line_54, ev_inst_22])

    return value(
        0,
        evidence=[
            ev_line_54,
            ev_inst_22,
            embedded("48. Total Maryland income tax, local income tax and contributions (Add Lines 42 through 47.). . . . . . . 48.\t00"),
        ]
    )

@field_rule(
    target="md.source_documents.2025_form_515.page_3.field_28",
    type="money",
    mode="calculated",
    provides="form_515_overpayment"
)
def form_515_overpayment(context):
    ev_line_55 = embedded("55. Overpayment (If Line 48 is less than Line 53, subtract Line 48 from Line 53.).")
    ev_inst_22 = instruction(
        "md.source_documents.2025_form_515.section_0042",
        "Calculate the balance due (Line 54) or overpayment (Line 55)."
    )
    line_48 = field(
        context,
        "md.source_documents.2025_form_515.page_3.field_15",
        type="money"
    )
    line_53 = field(
        context,
        "md.source_documents.2025_form_515.page_3.field_24",
        type="money",
        blank="zero"
    )
    if line_48 is None:
        return no_value(evidence=[ev_line_55, ev_inst_22])

    if line_48 < line_53:
        return value(
            line_53 - line_48,
            evidence=[ev_line_55, ev_inst_22]
        )
    return no_value(evidence=[ev_line_55, ev_inst_22])


@field_rule(
    target="md.source_documents.2025_form_515.page_3.field_29",
    type="whole_number",
    mode="calculated",
    provides="form_515_overpayment_cents"
)
def form_515_overpayment_cents(context):
    ev_line_55 = embedded("55. Overpayment (If Line 48 is less than Line 53, subtract Line 48 from Line 53.).")
    ev_inst_22 = instruction(
        "md.source_documents.2025_form_515.section_0042",
        "Calculate the balance due (Line 54) or overpayment (Line 55)."
    )
    overpayment = field(
        context,
        "md.source_documents.2025_form_515.page_3.field_28",
        type="money"
    )
    if overpayment is None:
        return no_value(evidence=[ev_line_55, ev_inst_22])

    return value(
        0,
        evidence=[
            ev_line_55,
            ev_inst_22,
            embedded("48. Total Maryland income tax, local income tax and contributions (Add Lines 42 through 47.). . . . . . . 48.\t00"),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_3.field_30",
    type="money",
    mode="user_entry"
)
def form_515_overpayment_applied_to_estimated_tax_dollars(context):
    val = fact(
        context,
        "overpayment_applied_to_estimated_tax.dollars",
        type="money",
        label="Amount of overpayment to be applied to 2026 estimated tax (dollars)"
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("56. Amount of overpayment TO BE APPLIED TO 2026 ESTIMATED"),
                embedded("56."),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("56. Amount of overpayment TO BE APPLIED TO 2026 ESTIMATED"),
            embedded("56."),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_3.field_31",
    type="money",
    mode="user_entry"
)
def form_515_overpayment_applied_to_estimated_tax_cents(context):
    val = fact(
        context,
        "overpayment_applied_to_estimated_tax.cents",
        type="money",
        label="Amount of overpayment to be applied to 2026 estimated tax (cents)"
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("56. Amount of overpayment TO BE APPLIED TO 2026 ESTIMATED"),
                embedded("56."),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("56. Amount of overpayment TO BE APPLIED TO 2026 ESTIMATED"),
            embedded("56."),
        ]
    )

@field_rule(
    target="md.source_documents.2025_form_515.page_3.field_32",
    type="money",
    mode="calculated",
    provides="form_515_refund_amount"
)
def form_515_refund_amount(context):
    ev_line_57 = embedded("57. Amount of overpayment TO BE REFUNDED TO YOU (Subtract Line 56 from Line 55.).")
    ev_refund_57 = embedded("REFUND 57.")
    ev_inst_22 = instruction(
        "md.source_documents.2025_form_515.section_0042",
        "Subtract Lines 56 and 58 from your overpayment (Line 55). This\nis the amount of your refund. Write this amount on Line 57."
    )
    line_55 = field(
        context,
        "md.source_documents.2025_form_515.page_3.field_28",
        type="money"
    )
    if line_55 is None:
        return no_value(evidence=[ev_line_57, ev_refund_57, ev_inst_22])

    line_56 = field(
        context,
        "md.source_documents.2025_form_515.page_3.field_30",
        type="money",
        blank="zero"
    )
    if line_56 < line_55:
        return value(
            line_55 - line_56,
            evidence=[ev_line_57, ev_refund_57, ev_inst_22]
        )
    return no_value(evidence=[ev_line_57, ev_refund_57, ev_inst_22])


@field_rule(
    target="md.source_documents.2025_form_515.page_3.field_33",
    type="whole_number",
    mode="calculated",
    provides="form_515_refund_amount_cents"
)
def form_515_refund_amount_cents(context):
    ev_line_57 = embedded("57. Amount of overpayment TO BE REFUNDED TO YOU (Subtract Line 56 from Line 55.).")
    ev_inst_22 = instruction(
        "md.source_documents.2025_form_515.section_0042",
        "Subtract Lines 56 and 58 from your overpayment (Line 55). This\nis the amount of your refund. Write this amount on Line 57."
    )
    refund = field(
        context,
        "md.source_documents.2025_form_515.page_3.field_32",
        type="money"
    )
    if refund is None:
        return no_value(evidence=[ev_line_57, ev_inst_22])

    return value(
        0,
        evidence=[
            ev_line_57,
            ev_inst_22,
            embedded("48. Total Maryland income tax, local income tax and contributions (Add Lines 42 through 47.). . . . . . . 48.\t00"),
        ]
    )

@field_rule(
    target="md.source_documents.2025_form_515.page_3.field_34",
    type="money",
    mode="copied"
)
def form_515_interest_charges_from_form_502up(context):
    val = semantic_value(
        context,
        "md.form502up.total_interest",
        type="money"
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("58. Interest charges from Form 502UP")
            ]
        )
    return value(
        val,
        evidence=[
            embedded("58. Interest charges from Form 502UP"),
            instruction(
                "md.source_documents.2025_form_515.section_0042",
                "If\nyou must pay interest for underpayment of estimated tax, enter\nthe amount of interest from Line 18 of Form 502UP on Line 58."
            ),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_3.field_35",
    type="whole_number",
    mode="calculated",
    provides="form_515_interest_charges_502up_cents"
)
def form_515_interest_charges_502up_cents(context):
    val = field(
        context,
        "md.source_documents.2025_form_515.page_3.field_34",
        type="money"
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("58. Interest charges from Form 502UP")
            ]
        )
    return value(
        0,
        evidence=[
            embedded("58. Interest charges from Form 502UP"),
            instruction(
                "md.source_documents.2025_form_515.section_0042",
                "If\nyou must pay interest for underpayment of estimated tax, enter\nthe amount of interest from Line 18 of Form 502UP on Line 58."
            ),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_3.field_36",
    type="money",
    mode="user_entry"
)
def form_515_late_filing_interest_dollars(context):
    val = fact(
        context,
        "late_filing_interest.dollars",
        type="money",
        label="Interest charges for late filing (dollars)"
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("or for late filing")
            ]
        )
    return value(
        val,
        evidence=[
            embedded("or for late filing")
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_3.field_37",
    type="money",
    mode="user_entry"
)
def form_515_late_filing_interest_cents(context):
    val = fact(
        context,
        "late_filing_interest.cents",
        type="money",
        label="Interest charges for late filing (cents)"
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("or for late filing")
            ]
        )
    return value(
        val,
        evidence=[
            embedded("or for late filing")
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_3.field_38",
    type="money",
    mode="calculated",
    provides="form_515_total_interest_charges"
)
def form_515_total_interest_charges(context):
    ev_total = embedded("Total 58.")
    ev_inst = instruction(
        "md.source_documents.2025_form_515.section_0042",
        "If you prefer, you may leave Line 58\nblank and the Revenue Administration Division will calculate the\ninterest charges and send you a bill."
    )

    amt_up = field(
        context,
        "md.source_documents.2025_form_515.page_3.field_34",
        type="money"
    )
    cents_up = field(
        context,
        "md.source_documents.2025_form_515.page_3.field_35",
        type="whole_number",
        blank="zero"
    )
    amt_late = field(
        context,
        "md.source_documents.2025_form_515.page_3.field_36",
        type="money"
    )
    cents_late = field(
        context,
        "md.source_documents.2025_form_515.page_3.field_37",
        type="money",
        blank="zero"
    )

    if amt_up is None and amt_late is None and cents_late == dollars(0):
        return no_value(evidence=[ev_total, ev_inst])

    total_up = dollars(0)
    if amt_up is not None:
        total_up = amt_up + cents(cents_up)

    total_late = dollars(0)
    if amt_late is not None:
        total_late = amt_late + cents_late
    elif cents_late > dollars(0):
        total_late = cents_late

    return value(
        total_up + total_late,
        evidence=[ev_total, ev_inst]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_3.field_39",
    type="money",
    mode="copied"
)
def form_515_total_interest_charges_cents_copy(context):
    val = field(
        context,
        "md.source_documents.2025_form_515.page_3.field_38",
        type="money"
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("58. Interest charges from Form 502UP"),
                embedded("Total"),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("58. Interest charges from Form 502UP"),
            embedded("Total"),
        ]
    )

@field_rule(
    target="md.source_documents.2025_form_515.page_3.field_40",
    type="money",
    mode="calculated",
    provides="form_515_total_amount_due"
)
def form_515_total_amount_due(context):
    ev_line_59 = embedded("59. TOTAL AMOUNT DUE (Add Line 54 and Line 58.) IF $1 OR MORE, PAY IN FULL WITH THIS RETURN.")
    ev_inst_22 = instruction(
        "md.source_documents.2025_form_515.section_0042",
        "Then subtract Line 55 from Line 58 and\nenter the result on Line 59."
    )
    line_54 = field(
        context,
        "md.source_documents.2025_form_515.page_3.field_26",
        type="money"
    )
    line_55 = field(
        context,
        "md.source_documents.2025_form_515.page_3.field_28",
        type="money"
    )
    line_58 = field(
        context,
        "md.source_documents.2025_form_515.page_3.field_38",
        type="money"
    )

    if line_54 is None and line_55 is None and line_58 is None:
        return no_value(evidence=[ev_line_59, ev_inst_22])

    if line_54 is not None:
        due = line_54
        if line_58 is not None:
            due = due + line_58
        return value(due, evidence=[ev_line_59, ev_inst_22])

    if line_55 is not None:
        if line_58 is not None and line_58 > line_55:
            return value(line_58 - line_55, evidence=[ev_line_59, ev_inst_22])
        return no_value(evidence=[ev_line_59, ev_inst_22])

    if line_58 is not None and line_58 > dollars(0):
        return value(line_58, evidence=[ev_line_59, ev_inst_22])

    return no_value(evidence=[ev_line_59, ev_inst_22])


@field_rule(
    target="md.source_documents.2025_form_515.page_3.field_41",
    type="whole_number",
    mode="calculated",
    provides="form_515_total_amount_due_cents"
)
def form_515_total_amount_due_cents(context):
    ev_line_59 = embedded("59. TOTAL AMOUNT DUE (Add Line 54 and Line 58.) IF $1 OR MORE, PAY IN FULL WITH THIS RETURN.")
    ev_inst_22 = instruction(
        "md.source_documents.2025_form_515.section_0042",
        "Then subtract Line 55 from Line 58 and\nenter the result on Line 59."
    )
    total_due = field(
        context,
        "md.source_documents.2025_form_515.page_3.field_40",
        type="money"
    )
    if total_due is None:
        return no_value(evidence=[ev_line_59, ev_inst_22])

    return value(
        0,
        evidence=[
            ev_line_59,
            ev_inst_22,
            embedded("48. Total Maryland income tax, local income tax and contributions (Add Lines 42 through 47.). . . . . . . 48.\t00"),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_3.field_42",
    type="text",
    mode="user_entry"
)
def form_515_code_number_1(context):
    val = fact(
        context,
        "code_number.1",
        type="text",
        label="Special condition code 1"
    )
    if val is None:
        return no_value(evidence=[embedded("CODE NUMBERS (3 digits per line)")])
    return value(val, evidence=[embedded("CODE NUMBERS (3 digits per line)")])


@field_rule(
    target="md.source_documents.2025_form_515.page_3.field_43",
    type="text",
    mode="user_entry"
)
def form_515_code_number_2(context):
    val = fact(
        context,
        "code_number.2",
        type="text",
        label="Special condition code 2"
    )
    if val is None:
        return no_value(evidence=[embedded("CODE NUMBERS (3 digits per line)")])
    return value(val, evidence=[embedded("CODE NUMBERS (3 digits per line)")])


@field_rule(
    target="md.source_documents.2025_form_515.page_3.field_44",
    type="text",
    mode="user_entry"
)
def form_515_code_number_3(context):
    val = fact(
        context,
        "code_number.3",
        type="text",
        label="Special condition code 3"
    )
    if val is None:
        return no_value(evidence=[embedded("CODE NUMBERS (3 digits per line)")])
    return value(val, evidence=[embedded("CODE NUMBERS (3 digits per line)")])

@field_rule(
    target="md.source_documents.2025_form_515.page_3.field_45",
    type="boolean",
    mode="user_entry"
)
def form_515_third_party_designee_authorization(context):
    val = fact(
        context,
        "third_party_designee_authorization",
        type="boolean",
        label="Authorize preparer to discuss return"
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("Check here if you authorize your preparer to discuss this return with us.")
            ]
        )
    return value(
        val,
        evidence=[
            embedded("Check here if you authorize your preparer to discuss this return with us.")
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_3.field_46",
    type="boolean",
    mode="user_entry"
)
def form_515_consent_receive_1099g_electronically(context):
    val = fact(
        context,
        "consent_receive_1099g_electronically",
        type="boolean",
        label="Agree to receive 1099G electronically"
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("Check here if you agree to receive your 1099G"),
                embedded("Income Tax Refund statement electronically."),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("Check here if you agree to receive your 1099G"),
            embedded("Income Tax Refund statement electronically."),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_3.field_47",
    type="date",
    mode="user_entry"
)
def form_515_taxpayer_signature_date(context):
    val = fact(
        context,
        "taxpayer_signature_date",
        type="date",
        label="Taxpayer signature date"
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("Your signature Date"),
                instruction(
                    "md.source_documents.2025_form_515.section_0043",
                    "Enter your telephone numbers, and sign and date your return."
                ),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("Your signature Date"),
            instruction(
                "md.source_documents.2025_form_515.section_0043",
                "Enter your telephone numbers, and sign and date your return."
            ),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_3.field_48",
    type="text",
    mode="user_entry"
)
def form_515_preparer_or_firm_name(context):
    val = fact(
        context,
        "preparer_or_firm_name",
        type="text",
        label="Printed name of preparer or firm"
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("Printed name of the preparer / or Firm's name"),
                instruction(
                    "md.source_documents.2025_form_515.section_0043",
                    "If another person prepared your return, that person also must\nprint name, sign the return and enter their Preparer’s Tax Iden-\ntification Number (PTIN)."
                ),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("Printed name of the preparer / or Firm's name"),
            instruction(
                "md.source_documents.2025_form_515.section_0043",
                "If another person prepared your return, that person also must\nprint name, sign the return and enter their Preparer’s Tax Iden-\ntification Number (PTIN)."
            ),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_3.field_49",
    type="text",
    mode="user_entry"
)
def form_515_taxpayer_daytime_phone(context):
    val = fact(
        context,
        "taxpayer_daytime_phone",
        type="text",
        label="Taxpayer daytime telephone number"
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("Daytime telephone no."),
                instruction(
                    "md.source_documents.2025_form_515.section_0043",
                    "Enter your telephone numbers, and sign and date your return."
                ),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("Daytime telephone no."),
            instruction(
                "md.source_documents.2025_form_515.section_0043",
                "Enter your telephone numbers, and sign and date your return."
            ),
        ]
    )

@field_rule(
    target="md.source_documents.2025_form_515.page_3.field_50",
    type="text",
    mode="user_entry"
)
def form_515_taxpayer_home_phone(context):
    val = fact(
        context,
        "taxpayer_home_phone",
        type="text",
        label="Taxpayer home telephone number"
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("Home telephone no."),
                instruction(
                    "md.source_documents.2025_form_515.section_0043",
                    "Enter your telephone numbers, and sign and date your return."
                ),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("Home telephone no."),
            instruction(
                "md.source_documents.2025_form_515.section_0043",
                "Enter your telephone numbers, and sign and date your return."
            ),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_3.field_51",
    type="date",
    mode="user_entry"
)
def form_515_spouse_signature_date(context):
    val = fact(
        context,
        "spouse_signature_date",
        type="date",
        label="Spouse's signature date"
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("Spouse’s signature"),
                embedded("Date"),
                instruction(
                    "md.source_documents.2025_form_515.section_0043",
                    "Both spouses must sign a joint return."
                ),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("Spouse’s signature"),
            embedded("Date"),
            instruction(
                "md.source_documents.2025_form_515.section_0043",
                "Both spouses must sign a joint return."
            ),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_3.field_52",
    type="text",
    mode="user_entry"
)
def form_515_preparer_or_firm_street_address(context):
    val = fact(
        context,
        "preparer_or_firm_street_address",
        type="text",
        label="Street address of preparer or firm"
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("Street address of preparer or Firm's address"),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("Street address of preparer or Firm's address"),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_3.field_53",
    type="text",
    mode="user_entry"
)
def form_515_preparer_city_state_zip(context):
    val = fact(
        context,
        "preparer_city_state_zip",
        type="text",
        label="City, State, ZIP code + 4 of preparer"
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("City, State, ZIP code +4"),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("City, State, ZIP code +4"),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_515.page_3.field_54",
    type="text",
    mode="user_entry"
)
def form_515_preparer_phone_number(context):
    val = fact(
        context,
        "preparer_phone_number",
        type="text",
        label="Telephone number of preparer"
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("Telephone number of preparer"),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("Telephone number of preparer"),
        ]
    )

@field_rule(
    target="md.source_documents.2025_form_515.page_3.field_55",
    type="text",
    mode="user_entry"
)
def form_515_preparer_ptin(context):
    val = fact(
        context,
        "preparer_ptin",
        type="text",
        label="Preparer's PTIN"
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("Preparer’s PTIN (Required by Law)"),
                instruction(
                    "md.source_documents.2025_form_515.section_0043",
                    "If another person prepared your return, that person also must\nprint name, sign the return and enter their Preparer’s Tax Iden-\ntification Number (PTIN)."
                ),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("Preparer’s PTIN (Required by Law)"),
            instruction(
                "md.source_documents.2025_form_515.section_0043",
                "If another person prepared your return, that person also must\nprint name, sign the return and enter their Preparer’s Tax Iden-\ntification Number (PTIN)."
            ),
        ]
    )
