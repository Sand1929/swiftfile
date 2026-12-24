@field_rule(target="md.source_documents.2025_form_505x.page_1.field_1", type="text", mode="user_entry")
def fiscal_year_begin_date(context):
    begin_date = fact(
        context,
        "fiscal_year_begin_date",
        type="text",
        label="Fiscal year beginning date",
        description="Beginning date of taxable fiscal year",
    )
    if begin_date is None:
        return no_value(evidence=[embedded("OR FISCAL YEAR BEGINNING")])
    return value(begin_date, evidence=[embedded("OR FISCAL YEAR BEGINNING")])


@field_rule(target="md.source_documents.2025_form_505x.page_1.field_2", type="date", mode="user_entry")
def fiscal_year_end_date(context):
    end_date = fact(
        context,
        "fiscal_year_end_date",
        type="date",
        label="Fiscal year ending date",
        description="Ending date of taxable fiscal year",
    )
    if end_date is None:
        return no_value(evidence=[embedded("2025, ENDING")])
    return value(end_date, evidence=[embedded("2025, ENDING")])


@field_rule(target="md.source_documents.2025_form_505x.page_1.field_3", type="text", mode="user_entry")
def taxpayer_ssn(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your Social Security Number",
        description="Primary taxpayer's Social Security Number",
    )
    if ssn is None:
        return no_value(evidence=[embedded("Your Social Security Number")])
    return value(ssn, evidence=[embedded("Your Social Security Number")])


@field_rule(target="md.source_documents.2025_form_505x.page_1.field_4", type="text", mode="user_entry")
def spouse_ssn(context):
    ssn = fact(
        context,
        "spouse_ssn",
        type="text",
        label="Spouse's Social Security Number",
        description="Spouse's Social Security Number",
    )
    if ssn is None:
        return no_value(evidence=[embedded("Spouse's Social Security Number")])
    return value(ssn, evidence=[embedded("Spouse's Social Security Number")])


@field_rule(target="md.source_documents.2025_form_505x.page_1.field_5", type="text", mode="user_entry")
def taxpayer_first_name(context):
    first_name = fact(
        context,
        "taxpayer_first_name",
        type="text",
        label="Your First Name",
        description="Primary taxpayer's first name",
    )
    if first_name is None:
        return no_value(evidence=[embedded("Your First Name")])
    return value(first_name, evidence=[embedded("Your First Name")])

@field_rule(target="md.source_documents.2025_form_505x.page_1.field_6", type="text", mode="user_entry")
def taxpayer_middle_initial(context):
    middle_initial = fact(
        context,
        "taxpayer_middle_initial",
        type="text",
        label="Your Middle Initial",
        description="Primary taxpayer's middle initial",
    )
    if middle_initial is None:
        return no_value(evidence=[embedded("MI")])
    return value(middle_initial, evidence=[embedded("MI")])


@field_rule(target="md.source_documents.2025_form_505x.page_1.field_7", type="text", mode="user_entry")
def taxpayer_last_name(context):
    last_name = fact(
        context,
        "taxpayer_last_name",
        type="text",
        label="Your Last Name",
        description="Primary taxpayer's last name",
    )
    if last_name is None:
        return no_value(evidence=[embedded("Your Last Name")])
    return value(last_name, evidence=[embedded("Your Last Name")])


@field_rule(target="md.source_documents.2025_form_505x.page_1.field_8", type="text", mode="user_entry")
def spouse_first_name(context):
    first_name = fact(
        context,
        "spouse_first_name",
        type="text",
        label="Spouse's First Name",
        description="Spouse's first name",
    )
    if first_name is None:
        return no_value(evidence=[embedded("Spouse's First Name")])
    return value(first_name, evidence=[embedded("Spouse's First Name")])


@field_rule(target="md.source_documents.2025_form_505x.page_1.field_9", type="text", mode="user_entry")
def spouse_middle_initial(context):
    middle_initial = fact(
        context,
        "spouse_middle_initial",
        type="text",
        label="Spouse's Middle Initial",
        description="Spouse's middle initial",
    )
    if middle_initial is None:
        return no_value(evidence=[embedded("MI")])
    return value(middle_initial, evidence=[embedded("MI")])


@field_rule(target="md.source_documents.2025_form_505x.page_1.field_10", type="text", mode="user_entry")
def spouse_last_name(context):
    last_name = fact(
        context,
        "spouse_last_name",
        type="text",
        label="Spouse's Last Name",
        description="Spouse's last name",
    )
    if last_name is None:
        return no_value(evidence=[embedded("Spouse's Last Name")])
    return value(last_name, evidence=[embedded("Spouse's Last Name")])

@field_rule(target="md.source_documents.2025_form_505x.page_1.field_11", type="text", mode="user_entry")
def mailing_address_line_1(context):
    address = fact(
        context,
        "mailing_address_line_1",
        type="text",
        label="Current Mailing Address",
        description="Current Mailing Address (PO Box, Number, Street and Apt. No)",
    )
    if address is None:
        return no_value(evidence=[embedded("Current Mailing Address (PO Box, Number, Street and Apt. No)")])
    return value(address, evidence=[embedded("Current Mailing Address (PO Box, Number, Street and Apt. No)")])


@field_rule(target="md.source_documents.2025_form_505x.page_1.field_12", type="text", mode="user_entry")
def maryland_employment_county(context):
    county = fact(
        context,
        "maryland_employment_county",
        type="text",
        label="Maryland County",
        description="Maryland county of employment on the last day of the taxable period",
    )
    if county is None:
        return no_value(evidence=[embedded("Maryland County")])
    return value(county, evidence=[embedded("Maryland County")])


@field_rule(target="md.source_documents.2025_form_505x.page_1.field_13", type="text", mode="user_entry")
def mailing_address_line_2(context):
    address_line_2 = fact(
        context,
        "mailing_address_line_2",
        type="text",
        label="Current Mailing Address Line 2",
        description="Current Mailing Address Line 2 (Apt No., Suite No., Floor No.)",
    )
    if address_line_2 is None:
        return no_value(evidence=[embedded("Current Mailing Address Line 2 (Apt No., Suite No., Floor No.)")])
    return value(address_line_2, evidence=[embedded("Current Mailing Address Line 2 (Apt No., Suite No., Floor No.)")])


@field_rule(target="md.source_documents.2025_form_505x.page_1.field_14", type="text", mode="user_entry")
def maryland_employment_city_town_taxing_area(context):
    taxing_area = fact(
        context,
        "maryland_employment_city_town_taxing_area",
        type="text",
        label="City, Town or Taxing Area",
        description="Incorporated city, town or special taxing area of employment on the last day of the taxable period",
    )
    if taxing_area is None:
        return no_value(evidence=[embedded("City, Town or Taxing Area")])
    return value(taxing_area, evidence=[embedded("City, Town or Taxing Area")])


@field_rule(target="md.source_documents.2025_form_505x.page_1.field_15", type="text", mode="user_entry")
def mailing_address_city(context):
    city = fact(
        context,
        "mailing_address_city",
        type="text",
        label="City or Town",
        description="City or town of current mailing address",
    )
    if city is None:
        return no_value(evidence=[embedded("City or Town")])
    return value(city, evidence=[embedded("City or Town")])

@field_rule(target="md.source_documents.2025_form_505x.page_1.field_16", type="text", mode="user_entry")
def mailing_address_state(context):
    state = fact(
        context,
        "mailing_address_state",
        type="text",
        label="State",
        description="State of current mailing address",
    )
    if state is None:
        return no_value(evidence=[embedded("State")])
    return value(state, evidence=[embedded("State")])


@field_rule(target="md.source_documents.2025_form_505x.page_1.field_17", type="text", mode="user_entry")
def mailing_address_zip(context):
    zip_code = fact(
        context,
        "mailing_address_zip",
        type="text",
        label="ZIP Code + 4",
        description="ZIP code of current mailing address",
    )
    if zip_code is None:
        return no_value(evidence=[embedded("ZIP Code + 4")])
    return value(zip_code, evidence=[embedded("ZIP Code + 4")])


@field_rule(target="md.source_documents.2025_form_505x.page_1.field_18", type="text", mode="user_entry")
def mailing_address_foreign_country(context):
    country = fact(
        context,
        "mailing_address_foreign_country",
        type="text",
        label="Foreign Country Name",
        description="Foreign country name of current mailing address",
    )
    if country is None:
        return no_value(evidence=[embedded("Foreign Country Name")])
    return value(country, evidence=[embedded("Foreign Country Name")])


@field_rule(target="md.source_documents.2025_form_505x.page_1.field_19", type="text", mode="user_entry")
def mailing_address_foreign_province(context):
    province = fact(
        context,
        "mailing_address_foreign_province",
        type="text",
        label="Foreign Province/State/County",
        description="Foreign province, state, or county of current mailing address",
    )
    if province is None:
        return no_value(evidence=[embedded("Foreign Province/State/County")])
    return value(province, evidence=[embedded("Foreign Province/State/County")])


@field_rule(target="md.source_documents.2025_form_505x.page_1.field_20", type="text", mode="user_entry")
def mailing_address_foreign_postal_code(context):
    postal_code = fact(
        context,
        "mailing_address_foreign_postal_code",
        type="text",
        label="Foreign Postal Code",
        description="Foreign postal code of current mailing address",
    )
    if postal_code is None:
        return no_value(evidence=[embedded("Foreign Postal Code")])
    return value(postal_code, evidence=[embedded("Foreign Postal Code")])

@field_rule(target="md.source_documents.2025_form_505x.page_1.field_21", type="boolean", mode="user_entry")
def exemption_age_65_or_over_taxpayer(context):
    is_65_or_over = fact(
        context,
        "exemption_age_65_or_over_taxpayer",
        type="boolean",
        label="Check here if you are: 65 or over",
        description="Taxpayer was 65 or over on the last day of the tax year",
    )
    if is_65_or_over is None:
        return no_value(evidence=[embedded("Check here if you are:"), embedded("65 or over")])
    return value(is_65_or_over, evidence=[embedded("Check here if you are:"), embedded("65 or over")])


@field_rule(target="md.source_documents.2025_form_505x.page_1.field_22", type="boolean", mode="user_entry")
def exemption_blind_taxpayer(context):
    is_blind = fact(
        context,
        "exemption_blind_taxpayer",
        type="boolean",
        label="Check here if you are: Blind",
        description="Taxpayer was legally blind on the last day of the tax year",
    )
    if is_blind is None:
        return no_value(evidence=[embedded("Check here if you are:"), embedded("Blind")])
    return value(is_blind, evidence=[embedded("Check here if you are:"), embedded("Blind")])


@field_rule(target="md.source_documents.2025_form_505x.page_1.field_23", type="boolean", mode="user_entry")
def exemption_age_65_or_over_spouse(context):
    status = choice(context, 'filing_status', label='Filing status', options={'dependent_taxpayer': 'Dependent taxpayer', 'head_of_household': 'Head of household', 'married_filing_jointly': 'Married filing jointly', 'married_filing_separately': 'Married filing separately', 'qualifying_surviving_spouse': 'Qualifying surviving spouse', 'single': 'Single'})
    if status != 'married_filing_jointly':
        return no_value(evidence=[embedded("Check here if your spouse is:"), embedded("65 or over")])
    is_65_or_over = fact(
        context,
        "exemption_age_65_or_over_spouse",
        type="boolean",
        label="Check here if your spouse is: 65 or over",
        description="Spouse was 65 or over on the last day of the tax year",
    )
    if is_65_or_over is None:
        return no_value(evidence=[embedded("Check here if your spouse is:"), embedded("65 or over")])
    return value(is_65_or_over, evidence=[embedded("Check here if your spouse is:"), embedded("65 or over")])


@field_rule(target="md.source_documents.2025_form_505x.page_1.field_24", type="boolean", mode="user_entry")
def exemption_blind_spouse(context):
    status = choice(context, 'filing_status', label='Filing status', options={'dependent_taxpayer': 'Dependent taxpayer', 'head_of_household': 'Head of household', 'married_filing_jointly': 'Married filing jointly', 'married_filing_separately': 'Married filing separately', 'qualifying_surviving_spouse': 'Qualifying surviving spouse', 'single': 'Single'})
    if status != 'married_filing_jointly':
        return no_value(evidence=[embedded("Check here if your spouse is:"), embedded("Blind")])
    is_blind = fact(
        context,
        "exemption_blind_spouse",
        type="boolean",
        label="Check here if your spouse is: Blind",
        description="Spouse was legally blind on the last day of the tax year",
    )
    if is_blind is None:
        return no_value(evidence=[embedded("Check here if your spouse is:"), embedded("Blind")])
    return value(is_blind, evidence=[embedded("Check here if your spouse is:"), embedded("Blind")])

@field_rule(target='md.source_documents.2025_form_505x.page_1.field_25', type='choice', mode='choice')
def net_operating_loss_carryback(context):
    loss_type = choice(context, 'net_operating_loss_type', label='Net operating loss type', options={'carry_back': 'Carryback (farming loss only)', 'carry_forward': 'Carry forward'})
    ev = [embedded('IF THIS IS BEING FILED TO CLAIM A NET OPERATING LOSS, CHECK'), embedded('THE APPROPRIATE BOX:'), embedded('CARRYBACK (farming loss only)')]
    if loss_type == 'carry_back':
        return value('carry_back', evidence=[embedded('IF THIS IS BEING FILED TO CLAIM A NET OPERATING LOSS, CHECK'), embedded('THE APPROPRIATE BOX:'), embedded('CARRYBACK (farming loss only)')])
    return no_value(evidence=[embedded('IF THIS IS BEING FILED TO CLAIM A NET OPERATING LOSS, CHECK'), embedded('THE APPROPRIATE BOX:'), embedded('CARRYBACK (farming loss only)')])

@field_rule(target='md.source_documents.2025_form_505x.page_1.field_26', type='choice', mode='choice')
def net_operating_loss_carry_forward(context):
    loss_type = choice(context, 'net_operating_loss_type', label='Net operating loss type', options={'carry_back': 'Carryback (farming loss only)', 'carry_forward': 'Carry forward'})
    ev = [embedded('IF THIS IS BEING FILED TO CLAIM A NET OPERATING LOSS, CHECK'), embedded('THE APPROPRIATE BOX:'), embedded('CARRY FORWARD')]
    if loss_type == 'carry_forward':
        return value('carry_forward', evidence=[embedded('IF THIS IS BEING FILED TO CLAIM A NET OPERATING LOSS, CHECK'), embedded('THE APPROPRIATE BOX:'), embedded('CARRY FORWARD')])
    return no_value(evidence=[embedded('IF THIS IS BEING FILED TO CLAIM A NET OPERATING LOSS, CHECK'), embedded('THE APPROPRIATE BOX:'), embedded('CARRY FORWARD')])

@field_rule(target='md.source_documents.2025_form_505x.page_1.field_27', type='choice', mode='choice')
def address_different_from_original_return_yes(context):
    is_different = choice(context, 'is_address_different_from_original_return', label='Is this address different from the address on your original return?', options={'yes': 'Yes', 'no': 'No'})
    ev = [embedded('Is this address different from the address on your original return?'), embedded('YES')]
    if is_different == 'yes':
        return value('yes', evidence=[embedded('Is this address different from the address on your original return?'), embedded('YES')])
    return no_value(evidence=[embedded('Is this address different from the address on your original return?'), embedded('YES')])

@field_rule(target='md.source_documents.2025_form_505x.page_1.field_28', type='choice', mode='choice')
def address_different_from_original_return_no(context):
    is_different = choice(context, 'is_address_different_from_original_return', label='Is this address different from the address on your original return?', options={'yes': 'Yes', 'no': 'No'})
    ev = [embedded('Is this address different from the address on your original return?'), embedded('NO')]
    if is_different == 'no':
        return value('no', evidence=[embedded('Is this address different from the address on your original return?'), embedded('NO')])
    return no_value(evidence=[embedded('Is this address different from the address on your original return?'), embedded('NO')])

@field_rule(target='md.source_documents.2025_form_505x.page_1.field_29', type='text', mode='user_entry')
def taxpayer_legal_residence_state(context):
    state = fact(context, 'legal_residence_state', type='text', label='State of legal residence', description='Enter your state of legal residence')
    if state is None:
        return no_value(evidence=[embedded('Enter your state of legal residence:')])
    return value(state, evidence=[embedded('Enter your state of legal residence:')])

@field_rule(target='md.source_documents.2025_form_505x.page_1.field_30', type='text', mode='user_entry')
def taxpayer_legal_residence_local_jurisdiction(context):
    jurisdiction = fact(context, 'taxpayer_legal_residence_local_jurisdiction', type='text', label='Local jurisdiction of residence', description='Enter the local jurisdiction of which you are a resident')
    if jurisdiction is None:
        return no_value(evidence=[embedded('Enter the local jurisdiction of which you are a resident:')])
    return value(jurisdiction, evidence=[embedded('Enter the local jurisdiction of which you are a resident:')])

@field_rule(target='md.source_documents.2025_form_505x.page_1.field_31', type='choice', mode='choice')
def resident_of_local_jurisdiction_imposing_tax_yes(context):
    selected = choice(context, 'resident_of_local_jurisdiction_imposing_tax_on_md_residents', label='Resident of local jurisdiction imposing tax on Maryland residents', description='Are you a resident of a local jurisdiction which imposes an income or earnings tax on Maryland residents?', options={'yes': 'Yes', 'no': 'No'})
    ev = [embedded('Are you a resident of a local jurisdiction which imposes an income or earnings tax on Maryland residents?'), embedded('YES')]
    if selected == 'yes':
        return value('yes', evidence=[embedded('Are you a resident of a local jurisdiction which imposes an income or earnings tax on Maryland residents?'), embedded('YES')])
    return no_value(evidence=[embedded('Are you a resident of a local jurisdiction which imposes an income or earnings tax on Maryland residents?'), embedded('YES')])

@field_rule(target='md.source_documents.2025_form_505x.page_1.field_32', type='choice', mode='choice')
def resident_of_local_jurisdiction_imposing_tax_no(context):
    selected = choice(context, 'resident_of_local_jurisdiction_imposing_tax_on_md_residents', label='Resident of local jurisdiction imposing tax on Maryland residents', description='Are you a resident of a local jurisdiction which imposes an income or earnings tax on Maryland residents?', options={'yes': 'Yes', 'no': 'No'})
    ev = [embedded('Are you a resident of a local jurisdiction which imposes an income or earnings tax on Maryland residents?'), embedded('NO')]
    if selected == 'no':
        return value('no', evidence=[embedded('Are you a resident of a local jurisdiction which imposes an income or earnings tax on Maryland residents?'), embedded('NO')])
    return no_value(evidence=[embedded('Are you a resident of a local jurisdiction which imposes an income or earnings tax on Maryland residents?'), embedded('NO')])

@field_rule(target='md.source_documents.2025_form_505x.page_1.field_33', type='date', mode='user_entry')
def maryland_residency_start_date(context):
    start_date = fact(context, 'maryland_residency_start_date', type='date', label='Dates you resided in Maryland from', description='Enter beginning date you lived in Maryland')
    if start_date is None:
        return no_value(evidence=[embedded('Enter dates you resided in Maryland:')])
    return value(start_date, evidence=[embedded('Enter dates you resided in Maryland:')])

@field_rule(target='md.source_documents.2025_form_505x.page_1.field_34', type='date', mode='user_entry')
def maryland_residency_end_date(context):
    end_date = fact(context, 'maryland_residency_end_date', type='date', label='Dates you resided in Maryland to', description='Enter end date you lived in Maryland')
    if end_date is None:
        return no_value(evidence=[embedded('Enter dates you resided in Maryland:'), embedded('-')])
    return value(end_date, evidence=[embedded('Enter dates you resided in Maryland:'), embedded('-')])

@field_rule(target='md.source_documents.2025_form_505x.page_1.field_35', type='choice', mode='choice')
def extension_requested_original_return_yes(context):
    selected = choice(context, 'extension_requested_original_return', label='Did you request an extension of time to file the original return?', description='Did you request an extension of time to file the original return?', options={'yes': 'Yes', 'no': 'No'})
    ev = [embedded('Did you request an extension of time to file the original return?'), embedded('YES')]
    if selected == 'yes':
        return value('yes', evidence=[embedded('Did you request an extension of time to file the original return?'), embedded('YES')])
    return no_value(evidence=[embedded('Did you request an extension of time to file the original return?'), embedded('YES')])

@field_rule(target='md.source_documents.2025_form_505x.page_1.field_36', type='choice', mode='choice')
def extension_requested_original_return_no(context):
    selected = choice(context, 'extension_requested_original_return', label='Did you request an extension of time to file the original return?', description='Did you request an extension of time to file the original return?', options={'yes': 'Yes', 'no': 'No'})
    ev = [embedded('Did you request an extension of time to file the original return?'), embedded('NO')]
    if selected == 'no':
        return value('no', evidence=[embedded('Did you request an extension of time to file the original return?'), embedded('NO')])
    return no_value(evidence=[embedded('Did you request an extension of time to file the original return?'), embedded('NO')])

@field_rule(target='md.source_documents.2025_form_505x.page_1.field_37', type='date', mode='user_entry')
def original_return_filed_date(context):
    filed_date = fact(context, 'original_return_filed_date', type='date', label='If yes, enter the date the return was filed', description='Date the original return was filed')
    if filed_date is None:
        return no_value(evidence=[embedded('If yes, enter the date the return was filed: _ ______________ .')])
    return value(filed_date, evidence=[embedded('If yes, enter the date the return was filed: _ ______________ .')])

@field_rule(target='md.source_documents.2025_form_505x.page_1.field_38', type='choice', mode='choice')
def federal_amended_return_being_filed_yes(context):
    selected = choice(context, 'federal_amended_return_being_filed', label='Is an amended federal return being filed?', description='Is an amended federal return being filed?', options={'yes': 'Yes', 'no': 'No'})
    ev = [embedded('Is an amended federal return being filed?'), embedded('YES')]
    if selected == 'yes':
        return value('yes', evidence=[embedded('Is an amended federal return being filed?'), embedded('YES')])
    return no_value(evidence=[embedded('Is an amended federal return being filed?'), embedded('YES')])

@field_rule(target='md.source_documents.2025_form_505x.page_1.field_39', type='choice', mode='choice')
def federal_amended_return_being_filed_no(context):
    selected = choice(context, 'federal_amended_return_being_filed', label='Is an amended federal return being filed?', description='Is an amended federal return being filed?', options={'yes': 'Yes', 'no': 'No'})
    ev = [embedded('Is an amended federal return being filed?'), embedded('NO')]
    if selected == 'no':
        return value('no', evidence=[embedded('Is an amended federal return being filed?'), embedded('NO')])
    return no_value(evidence=[embedded('Is an amended federal return being filed?'), embedded('NO')])

@field_rule(target='md.source_documents.2025_form_505x.page_1.field_40', type='choice', mode='choice')
def original_federal_return_changed_by_irs_yes(context):
    selected = choice(context, 'original_federal_return_changed_by_irs', label='Has your original federal return been changed or corrected by the Internal Revenue Service?', description='Has your original federal return been changed or corrected by the Internal Revenue Service?', options={'yes': 'Yes', 'no': 'No'})
    ev = [embedded('Has your original federal return been changed or corrected by the Internal Revenue Service?.'), embedded('YES')]
    if selected == 'yes':
        return value('yes', evidence=[embedded('Has your original federal return been changed or corrected by the Internal Revenue Service?.'), embedded('YES')])
    return no_value(evidence=[embedded('Has your original federal return been changed or corrected by the Internal Revenue Service?.'), embedded('YES')])

@field_rule(target='md.source_documents.2025_form_505x.page_1.field_41', type='choice', mode='choice')
def original_federal_return_changed_by_irs_no(context):
    selected = choice(context, 'original_federal_return_changed_by_irs', label='Has your original federal return been changed or corrected by the Internal Revenue Service?', description='Has your original federal return been changed or corrected by the Internal Revenue Service?', options={'yes': 'Yes', 'no': 'No'})
    ev = [embedded('Has your original federal return been changed or corrected by the Internal Revenue Service?.'), embedded('NO')]
    if selected == 'no':
        return value('no', evidence=[embedded('Has your original federal return been changed or corrected by the Internal Revenue Service?.'), embedded('NO')])
    return no_value(evidence=[embedded('Has your original federal return been changed or corrected by the Internal Revenue Service?.'), embedded('NO')])

@field_rule(target='md.source_documents.2025_form_505x.page_1.field_42', type='choice', mode='choice')
def original_filing_status_single(context):
    selected = choice(context, 'original_filing_status', label='Original filing status', description='Filing status used on original return', options={'single': 'Single', 'married_filing_jointly': 'Married filing joint return or spouse had no income', 'married_filing_separately': 'Married filing separately', 'head_of_household': 'Head of household', 'qualifying_surviving_spouse': 'Qualifying surviving spouse with dependent child', 'dependent_taxpayer': 'Dependent taxpayer'})
    ev = [embedded('Original'), embedded('Single')]
    if selected == 'single':
        return value('single', evidence=[embedded('Original'), embedded('Single')])
    return no_value(evidence=[embedded('Original'), embedded('Single')])

@field_rule(target='md.source_documents.2025_form_505x.page_1.field_43', type='choice', mode='choice')
def amended_filing_status_single(context):
    selected = choice(context, 'amended_filing_status', label='Amended filing status', description='Change of filing status for amended return', options={'single': 'Single', 'married_filing_jointly': 'Married filing joint return or spouse had no income', 'married_filing_separately': 'Married filing separately', 'head_of_household': 'Head of household', 'qualifying_surviving_spouse': 'Qualifying surviving spouse with dependent child', 'dependent_taxpayer': 'Dependent taxpayer'})
    ev = [embedded('Amended'), embedded('Single')]
    if selected == 'single':
        return value('single', evidence=[embedded('Amended'), embedded('Single')])
    return no_value(evidence=[embedded('Amended'), embedded('Single')])

@field_rule(target='md.source_documents.2025_form_505x.page_1.field_44', type='choice', mode='choice')
def original_filing_status_married_filing_jointly(context):
    selected = choice(context, 'original_filing_status', label='Original filing status', description='Filing status used on original return', options={'single': 'Single', 'married_filing_jointly': 'Married filing joint return or spouse had no income', 'married_filing_separately': 'Married filing separately', 'head_of_household': 'Head of household', 'qualifying_surviving_spouse': 'Qualifying surviving spouse with dependent child', 'dependent_taxpayer': 'Dependent taxpayer'})
    ev = [embedded('Original'), embedded('Married filing joint return or spouse had no income')]
    if selected == 'married_filing_jointly':
        return value('married_filing_jointly', evidence=[embedded('Original'), embedded('Married filing joint return or spouse had no income')])
    return no_value(evidence=[embedded('Original'), embedded('Married filing joint return or spouse had no income')])

@field_rule(target='md.source_documents.2025_form_505x.page_1.field_45', type='choice', mode='choice')
def amended_filing_status_married_filing_jointly(context):
    selected = choice(context, 'amended_filing_status', label='Amended filing status', description='Change of filing status for amended return', options={'single': 'Single', 'married_filing_jointly': 'Married filing joint return or spouse had no income', 'married_filing_separately': 'Married filing separately', 'head_of_household': 'Head of household', 'qualifying_surviving_spouse': 'Qualifying surviving spouse with dependent child', 'dependent_taxpayer': 'Dependent taxpayer'})
    ev = [embedded('Amended'), embedded('Married filing joint return or spouse had no income')]
    if selected == 'married_filing_jointly':
        return value('married_filing_jointly', evidence=[embedded('Amended'), embedded('Married filing joint return or spouse had no income')])
    return no_value(evidence=[embedded('Amended'), embedded('Married filing joint return or spouse had no income')])

@field_rule(target='md.source_documents.2025_form_505x.page_1.field_46', type='choice', mode='choice')
def original_filing_status_married_filing_separately(context):
    selected = choice(context, 'original_filing_status', label='Original filing status', description='Filing status used on original return', options={'single': 'Single', 'married_filing_jointly': 'Married filing joint return or spouse had no income', 'married_filing_separately': 'Married filing separately', 'head_of_household': 'Head of household', 'qualifying_surviving_spouse': 'Qualifying surviving spouse with dependent child', 'dependent_taxpayer': 'Dependent taxpayer'})
    ev = [embedded('Original'), embedded('Married filing separately')]
    if selected == 'married_filing_separately':
        return value('married_filing_separately', evidence=[embedded('Original'), embedded('Married filing separately')])
    return no_value(evidence=[embedded('Original'), embedded('Married filing separately')])

@field_rule(target='md.source_documents.2025_form_505x.page_1.field_47', type='choice', mode='choice')
def amended_filing_status_married_filing_separately(context):
    selected = choice(context, 'amended_filing_status', label='Amended filing status', description='Change of filing status for amended return', options={'single': 'Single', 'married_filing_jointly': 'Married filing joint return or spouse had no income', 'married_filing_separately': 'Married filing separately', 'head_of_household': 'Head of household', 'qualifying_surviving_spouse': 'Qualifying surviving spouse with dependent child', 'dependent_taxpayer': 'Dependent taxpayer'})
    ev = [embedded('Amended'), embedded('Married filing separately')]
    if selected == 'married_filing_separately':
        return value('married_filing_separately', evidence=[embedded('Amended'), embedded('Married filing separately')])
    return no_value(evidence=[embedded('Amended'), embedded('Married filing separately')])

@field_rule(target='md.source_documents.2025_form_505x.page_1.field_48', type='text', mode='user_entry')
def mfs_spouse_ssn(context):
    ssn = fact(context, 'mfs_spouse_ssn', type='text', label='Spouse SSN', description="Spouse's Social Security Number if Married Filing Separately")
    if ssn is None:
        return no_value(evidence=[embedded("Spouse's Social Security No.")])
    return value(ssn, evidence=[embedded("Spouse's Social Security No.")])

@field_rule(target='md.source_documents.2025_form_505x.page_1.field_49', type='choice', mode='choice')
def amended_filing_status_head_of_household(context):
    selected = choice(context, 'amended_filing_status', label='Amended filing status', description='Change of filing status for amended return', options={'single': 'Single', 'married_filing_jointly': 'Married filing joint return or spouse had no income', 'married_filing_separately': 'Married filing separately', 'head_of_household': 'Head of household', 'qualifying_surviving_spouse': 'Qualifying surviving spouse with dependent child', 'dependent_taxpayer': 'Dependent taxpayer'})
    ev = [embedded('Amended'), embedded('Head of household')]
    if selected == 'head_of_household':
        return value('head_of_household', evidence=[embedded('Amended'), embedded('Head of household')])
    return no_value(evidence=[embedded('Amended'), embedded('Head of household')])

@field_rule(target="md.source_documents.2025_form_505x.page_1.field_50", type="choice", mode="choice")
def original_filing_status_head_of_household(context):
    selected = choice(
        context,
        "original_filing_status",
        label="Original filing status",
        description="Filing status used on original return",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing joint return or spouse had no income",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse with dependent child",
            "dependent_taxpayer": "Dependent taxpayer",
        },
    )
    if selected == "head_of_household":
        return value("head_of_household", evidence=[embedded("Original"), embedded("Head of household")])
    return no_value(evidence=[embedded("Original"), embedded("Head of household")])


@field_rule(target="md.source_documents.2025_form_505x.page_1.field_51", type="choice", mode="choice")
def amended_filing_status_qualifying_surviving_spouse(context):
    selected = choice(
        context,
        "amended_filing_status",
        label="Amended filing status",
        description="Change of filing status for amended return",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing joint return or spouse had no income",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse with dependent child",
            "dependent_taxpayer": "Dependent taxpayer",
        },
    )
    if selected == "qualifying_surviving_spouse":
        return value(
            "qualifying_surviving_spouse",
            evidence=[embedded("Amended"), embedded("Qualifying surviving spouse with dependent child")],
        )
    return no_value(evidence=[embedded("Amended"), embedded("Qualifying surviving spouse with dependent child")])


@field_rule(target="md.source_documents.2025_form_505x.page_1.field_52", type="choice", mode="choice")
def original_filing_status_qualifying_surviving_spouse(context):
    selected = choice(
        context,
        "original_filing_status",
        label="Original filing status",
        description="Filing status used on original return",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing joint return or spouse had no income",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse with dependent child",
            "dependent_taxpayer": "Dependent taxpayer",
        },
    )
    if selected == "qualifying_surviving_spouse":
        return value(
            "qualifying_surviving_spouse",
            evidence=[embedded("Original"), embedded("Qualifying surviving spouse with dependent child")],
        )
    return no_value(evidence=[embedded("Original"), embedded("Qualifying surviving spouse with dependent child")])


@field_rule(target="md.source_documents.2025_form_505x.page_1.field_53", type="choice", mode="choice")
def amended_filing_status_dependent_taxpayer(context):
    selected = choice(
        context,
        "amended_filing_status",
        label="Amended filing status",
        description="Change of filing status for amended return",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing joint return or spouse had no income",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse with dependent child",
            "dependent_taxpayer": "Dependent taxpayer",
        },
    )
    if selected == "dependent_taxpayer":
        return value("dependent_taxpayer", evidence=[embedded("Amended"), embedded("Dependent taxpayer")])
    return no_value(evidence=[embedded("Amended"), embedded("Dependent taxpayer")])


@field_rule(target="md.source_documents.2025_form_505x.page_1.field_54", type="choice", mode="choice")
def original_filing_status_dependent_taxpayer(context):
    selected = choice(
        context,
        "original_filing_status",
        label="Original filing status",
        description="Filing status used on original return",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing joint return or spouse had no income",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse with dependent child",
            "dependent_taxpayer": "Dependent taxpayer",
        },
    )
    if selected == "dependent_taxpayer":
        return value("dependent_taxpayer", evidence=[embedded("Original"), embedded("Dependent taxpayer")])
    return no_value(evidence=[embedded("Original"), embedded("Dependent taxpayer")])

@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_1",
    type="text",
    mode="copied",
)
def page_2_taxpayer_last_name(context):
    last_name = field(
        context,
        "md.source_documents.2025_form_505x.page_1.field_7",
        type="text",
    )
    if last_name is None:
        return no_value(evidence=[embedded("Last Name")])
    return value(last_name, evidence=[embedded("Last Name")])


@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_2",
    type="text",
    mode="copied",
)
def page_2_taxpayer_ssn(context):
    ssn = field(
        context,
        "md.source_documents.2025_form_505x.page_1.field_3",
        type="text",
    )
    if ssn is None:
        return no_value(evidence=[embedded("SSN")])
    return value(ssn, evidence=[embedded("SSN")])


@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_3",
    type="money",
    mode="user_entry",
)
def original_federal_agi(context):
    orig_agi = fact(
        context,
        "original_federal_agi",
        type="money",
        label="Federal adjusted gross income as originally reported or previously adjusted",
        description="Federal adjusted gross income from Line 1 Column A of Form 505X",
    )
    if orig_agi is None:
        return no_value(
            evidence=[
                embedded("Federal adjusted gross income . . . . . . . . . . 1."),
                embedded("A. As originally reported"),
                embedded("or as previously adjusted"),
            ]
        )
    return value(
        orig_agi,
        evidence=[
            embedded("Federal adjusted gross income . . . . . . . . . . 1."),
            embedded("A. As originally reported"),
            embedded("or as previously adjusted"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_4",
    type="money",
    mode="calculated",
    provides="net_change_federal_agi",
)
def net_change_federal_agi(context):
    original = field(
        context,
        "md.source_documents.2025_form_505x.page_2.field_3",
        type="money",
    )
    corrected = field(
        context,
        "md.source_documents.2025_form_505x.page_2.field_5",
        type="money",
    )
    if original is None or corrected is None:
        return no_value(
            evidence=[
                embedded("Federal adjusted gross income . . . . . . . . . . 1."),
                embedded("B. Net change –"),
                embedded("increase or (-) decrease"),
            ]
        )
    return value(
        corrected - original,
        evidence=[
            embedded("Federal adjusted gross income . . . . . . . . . . 1."),
            embedded("B. Net change –"),
            embedded("increase or (-) decrease"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_5",
    type="money",
    mode="calculated",
    provides="corrected_federal_agi",
)
def corrected_federal_agi(context):
    no_changes = field(
        context,
        "md.source_documents.2025_form_505x.page_3.field_17",
        type="boolean",
    )
    if no_changes:
        original = field(
            context,
            "md.source_documents.2025_form_505x.page_2.field_3",
            type="money",
        )
        if original is None:
            return no_value(
                evidence=[
                    embedded("Federal adjusted gross income . . . . . . . . . . 1."),
                    embedded("C. Corrected amount"),
                ]
            )
        return value(
            original,
            evidence=[
                embedded("Federal adjusted gross income . . . . . . . . . . 1."),
                embedded("C. Corrected amount"),
            ],
        )
    line_17_col_a = field(
        context,
        "md.source_documents.2025_form_505x.page_3.field_66",
        type="money",
    )
    if line_17_col_a is not None:
        return value(
            line_17_col_a,
            evidence=[
                instruction(
                    "md.source_documents.2025_form_505x.section_0012",
                    "LINE 1 – Income and adjustments from federal return. Copy\nthe amounts from your federal amended return or as corrected by\nthe IRS. Be sure to reconcile this figure to Part 1 of Form 505X and\nenter a complete explanation of the changes in Part III.",
                ),
                embedded("Federal adjusted gross income . . . . . . . . . . 1."),
                embedded("C. Corrected amount"),
            ],
        )
    return no_value(
        evidence=[
            embedded("Federal adjusted gross income . . . . . . . . . . 1."),
            embedded("C. Corrected amount"),
        ]
    )

@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_6",
    type="money",
    mode="user_entry",
)
def net_change_additions_to_income(context):
    amount = fact(
        context,
        "additions_to_income_net_change",
        type="money",
        label="Additions to income net change increase or decrease",
        description="Net change increase or (-) decrease in additions to income",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Additions to income. . . . . . . . . . . . . . 2."),
                embedded("B. Net change –"),
                embedded("increase or (-) decrease"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Additions to income. . . . . . . . . . . . . . 2."),
            embedded("B. Net change –"),
            embedded("increase or (-) decrease"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_7",
    type="money",
    mode="user_entry",
)
def original_additions_to_income(context):
    amount = fact(
        context,
        "additions_to_income_original",
        type="money",
        label="Additions to income as originally reported or previously adjusted",
        description="Additions to income as originally reported or as previously adjusted",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Additions to income. . . . . . . . . . . . . . 2."),
                embedded("A. As originally reported"),
                embedded("or as previously adjusted"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Additions to income. . . . . . . . . . . . . . 2."),
            embedded("A. As originally reported"),
            embedded("or as previously adjusted"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_8",
    type="money",
    mode="calculated",
    provides="corrected_additions_to_income",
)
def corrected_additions_to_income(context):
    col_a = field(context, "md.source_documents.2025_form_505x.page_2.field_7", type="money")
    col_b = field(context, "md.source_documents.2025_form_505x.page_2.field_6", type="money")
    if col_a is None and col_b is None:
        return no_value(
            evidence=[
                embedded("Additions to income. . . . . . . . . . . . . . 2."),
                embedded("C. Corrected amount"),
            ]
        )
    orig = field(context, "md.source_documents.2025_form_505x.page_2.field_7", type="money", blank="zero")
    change = field(context, "md.source_documents.2025_form_505x.page_2.field_6", type="money", blank="zero")
    return value(
        orig + change,
        evidence=[
            embedded("Additions to income. . . . . . . . . . . . . . 2."),
            embedded("C. Corrected amount"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_9",
    type="text",
    mode="user_entry",
)
def original_additions_code_1(context):
    code = fact(
        context,
        "additions_original_code.1",
        type="text",
        label="Original additions code 1",
        description="First original addition code letter from Line 19 of Form 505",
    )
    if code is None:
        return no_value(
            evidence=[
                embedded("Enter original code letter(s) ►"),
                embedded("from Line 19 of 505. If corrected, enter new code"),
            ]
        )
    return value(
        code,
        evidence=[
            embedded("Enter original code letter(s) ►"),
            embedded("from Line 19 of 505. If corrected, enter new code"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_10",
    type="text",
    mode="user_entry",
)
def original_additions_code_2(context):
    code = fact(
        context,
        "additions_original_code.2",
        type="text",
        label="Original additions code 2",
        description="Second original addition code letter from Line 19 of Form 505",
    )
    if code is None:
        return no_value(
            evidence=[
                embedded("Enter original code letter(s) ►"),
                embedded("from Line 19 of 505. If corrected, enter new code"),
            ]
        )
    return value(
        code,
        evidence=[
            embedded("Enter original code letter(s) ►"),
            embedded("from Line 19 of 505. If corrected, enter new code"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_11",
    type="text",
    mode="user_entry",
)
def original_additions_code_3(context):
    code = fact(
        context,
        "additions_original_code.3",
        type="text",
        label="Original additions code 3",
        description="Third original addition code letter from Line 19 of Form 505",
    )
    if code is None:
        return no_value(
            evidence=[
                embedded("Enter original code letter(s) ►"),
                embedded("from Line 19 of 505. If corrected, enter new code"),
            ]
        )
    return value(
        code,
        evidence=[
            embedded("Enter original code letter(s) ►"),
            embedded("from Line 19 of 505. If corrected, enter new code"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_12",
    type="text",
    mode="user_entry",
)
def original_additions_code_4(context):
    code = fact(
        context,
        "additions_original_code.4",
        type="text",
        label="Original additions code 4",
        description="Fourth original addition code letter from Line 19 of Form 505",
    )
    if code is None:
        return no_value(
            evidence=[
                embedded("Enter original code letter(s) ►"),
                embedded("from Line 19 of 505. If corrected, enter new code"),
            ]
        )
    return value(
        code,
        evidence=[
            embedded("Enter original code letter(s) ►"),
            embedded("from Line 19 of 505. If corrected, enter new code"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_13",
    type="text",
    mode="user_entry",
)
def corrected_additions_code_1(context):
    code = fact(
        context,
        "additions_corrected_code.1",
        type="text",
        label="Corrected additions code 1",
        description="First corrected addition code letter if applicable",
    )
    if code is None:
        return no_value(
            evidence=[
                embedded("from Line 19 of 505. If corrected, enter new code"),
                embedded("►"),
                embedded("if applicable. See Instruction 5."),
            ]
        )
    return value(
        code,
        evidence=[
            embedded("from Line 19 of 505. If corrected, enter new code"),
            embedded("►"),
            embedded("if applicable. See Instruction 5."),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_14",
    type="text",
    mode="user_entry",
)
def corrected_additions_code_2(context):
    code = fact(
        context,
        "additions_corrected_code.2",
        type="text",
        label="Corrected additions code 2",
        description="Second corrected addition code letter if applicable",
    )
    if code is None:
        return no_value(
            evidence=[
                embedded("from Line 19 of 505. If corrected, enter new code"),
                embedded("►"),
                embedded("if applicable. See Instruction 5."),
            ]
        )
    return value(
        code,
        evidence=[
            embedded("from Line 19 of 505. If corrected, enter new code"),
            embedded("►"),
            embedded("if applicable. See Instruction 5."),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_15",
    type="text",
    mode="user_entry",
)
def corrected_additions_code_3(context):
    code = fact(
        context,
        "additions_corrected_code.3",
        type="text",
        label="Corrected additions code 3",
        description="Third corrected addition code letter if applicable",
    )
    if code is None:
        return no_value(
            evidence=[
                embedded("from Line 19 of 505. If corrected, enter new code"),
                embedded("►"),
                embedded("if applicable. See Instruction 5."),
            ]
        )
    return value(
        code,
        evidence=[
            embedded("from Line 19 of 505. If corrected, enter new code"),
            embedded("►"),
            embedded("if applicable. See Instruction 5."),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_16",
    type="text",
    mode="user_entry",
)
def corrected_additions_code_4(context):
    code = fact(
        context,
        "additions_corrected_code.4",
        type="text",
        label="Corrected additions code 4",
        description="Fourth corrected addition code letter if applicable",
    )
    if code is None:
        return no_value(
            evidence=[
                embedded("from Line 19 of 505. If corrected, enter new code"),
                embedded("►"),
                embedded("if applicable. See Instruction 5."),
            ]
        )
    return value(
        code,
        evidence=[
            embedded("from Line 19 of 505. If corrected, enter new code"),
            embedded("►"),
            embedded("if applicable. See Instruction 5."),
        ],
    )

@field_rule(target='md.source_documents.2025_form_505x.page_2.field_17', type='money', mode='calculated', provides='original_total_income')
def original_total_income(context):
    ev = [embedded('Total (Add Lines 1 and 2.). . . . . . . . . . . . 3.'), embedded('A. As originally reported'), embedded('or as previously adjusted')]
    line_1_a = field(context, 'md.source_documents.2025_form_505x.page_2.field_3', type='money')
    line_2_a = field(context, 'md.source_documents.2025_form_505x.page_2.field_7', type='money', blank='zero')
    if line_1_a is None:
        return no_value(evidence=[embedded('Total (Add Lines 1 and 2.). . . . . . . . . . . . 3.'), embedded('A. As originally reported'), embedded('or as previously adjusted')])
    return value(line_1_a + line_2_a, evidence=[embedded('Total (Add Lines 1 and 2.). . . . . . . . . . . . 3.'), embedded('A. As originally reported'), embedded('or as previously adjusted')])

@field_rule(target='md.source_documents.2025_form_505x.page_2.field_18', type='money', mode='calculated', provides='net_change_total_income')
def net_change_total_income(context):
    ev = [embedded('Total (Add Lines 1 and 2.). . . . . . . . . . . . 3.'), embedded('B. Net change –'), embedded('increase or (-) decrease')]
    line_1_b = field(context, 'md.source_documents.2025_form_505x.page_2.field_4', type='money')
    line_2_b = field(context, 'md.source_documents.2025_form_505x.page_2.field_6', type='money')
    if line_1_b is None and line_2_b is None:
        return no_value(evidence=[embedded('Total (Add Lines 1 and 2.). . . . . . . . . . . . 3.'), embedded('B. Net change –'), embedded('increase or (-) decrease')])
    b1 = field(context, 'md.source_documents.2025_form_505x.page_2.field_4', type='money', blank='zero')
    b2 = field(context, 'md.source_documents.2025_form_505x.page_2.field_6', type='money', blank='zero')
    return value(b1 + b2, evidence=[embedded('Total (Add Lines 1 and 2.). . . . . . . . . . . . 3.'), embedded('B. Net change –'), embedded('increase or (-) decrease')])

@field_rule(target='md.source_documents.2025_form_505x.page_2.field_19', type='money', mode='calculated', provides='corrected_total_income')
def corrected_total_income(context):
    ev = [embedded('Total (Add Lines 1 and 2.). . . . . . . . . . . . 3.'), embedded('C. Corrected amount')]
    line_1_c = field(context, 'md.source_documents.2025_form_505x.page_2.field_5', type='money')
    line_2_c = field(context, 'md.source_documents.2025_form_505x.page_2.field_8', type='money', blank='zero')
    if line_1_c is None:
        return no_value(evidence=[embedded('Total (Add Lines 1 and 2.). . . . . . . . . . . . 3.'), embedded('C. Corrected amount')])
    return value(line_1_c + line_2_c, evidence=[embedded('Total (Add Lines 1 and 2.). . . . . . . . . . . . 3.'), embedded('C. Corrected amount')])

@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_20",
    type="money",
    mode="user_entry",
)
def original_subtractions_from_income(context):
    amount = fact(
        context,
        "subtractions_from_income_original",
        type="money",
        label="Subtractions from income as originally reported or previously adjusted",
        description="Subtractions from income as originally reported or as previously adjusted",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Subtractions from income. . . . . . . . . . . . 4."),
                embedded("A. As originally reported"),
                embedded("or as previously adjusted"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Subtractions from income. . . . . . . . . . . . 4."),
            embedded("A. As originally reported"),
            embedded("or as previously adjusted"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_21",
    type="money",
    mode="user_entry",
)
def net_change_subtractions_from_income(context):
    amount = fact(
        context,
        "subtractions_from_income_net_change",
        type="money",
        label="Subtractions from income net change increase or decrease",
        description="Net change increase or (-) decrease in subtractions from income",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Subtractions from income. . . . . . . . . . . . 4."),
                embedded("B. Net change –"),
                embedded("increase or (-) decrease"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Subtractions from income. . . . . . . . . . . . 4."),
            embedded("B. Net change –"),
            embedded("increase or (-) decrease"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_22",
    type="money",
    mode="calculated",
    provides="corrected_subtractions_from_income",
)
def corrected_subtractions_from_income(context):
    col_a = field(context, "md.source_documents.2025_form_505x.page_2.field_20", type="money")
    col_b = field(context, "md.source_documents.2025_form_505x.page_2.field_21", type="money")
    if col_a is None and col_b is None:
        return no_value(
            evidence=[
                embedded("Subtractions from income. . . . . . . . . . . . 4."),
                embedded("C. Corrected amount"),
            ]
        )
    orig = field(context, "md.source_documents.2025_form_505x.page_2.field_20", type="money", blank="zero")
    change = field(context, "md.source_documents.2025_form_505x.page_2.field_21", type="money", blank="zero")
    return value(
        orig + change,
        evidence=[
            embedded("Subtractions from income. . . . . . . . . . . . 4."),
            embedded("C. Corrected amount"),
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_23",
    type="money",
    mode="calculated",
    provides="original_maryland_agi",
)
def original_maryland_agi(context):
    line_3_a = field(
        context, "md.source_documents.2025_form_505x.page_2.field_17", type="money"
    )
    line_4_a = field(
        context,
        "md.source_documents.2025_form_505x.page_2.field_20",
        type="money",
        blank="zero",
    )
    if line_3_a is None:
        return no_value(
            evidence=[
                embedded("Total Maryland adjusted gross income (Subtract Line 4"),
                embedded("from Line 3.). . . . . . . . . . . . . . . . . 5."),
                embedded("A. As originally reported"),
                embedded("or as previously adjusted"),
            ]
        )
    return value(
        line_3_a - line_4_a,
        evidence=[
            embedded("Total Maryland adjusted gross income (Subtract Line 4"),
            embedded("from Line 3.). . . . . . . . . . . . . . . . . 5."),
            embedded("A. As originally reported"),
            embedded("or as previously adjusted"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_24",
    type="money",
    mode="calculated",
    provides="net_change_maryland_agi",
)
def net_change_maryland_agi(context):
    line_3_b = field(
        context, "md.source_documents.2025_form_505x.page_2.field_18", type="money"
    )
    line_4_b = field(
        context, "md.source_documents.2025_form_505x.page_2.field_21", type="money"
    )
    if line_3_b is None and line_4_b is None:
        return no_value(
            evidence=[
                embedded("Total Maryland adjusted gross income (Subtract Line 4"),
                embedded("from Line 3.). . . . . . . . . . . . . . . . . 5."),
                embedded("B. Net change –"),
                embedded("increase or (-) decrease"),
            ]
        )
    b3 = field(
        context,
        "md.source_documents.2025_form_505x.page_2.field_18",
        type="money",
        blank="zero",
    )
    b4 = field(
        context,
        "md.source_documents.2025_form_505x.page_2.field_21",
        type="money",
        blank="zero",
    )
    return value(
        b3 - b4,
        evidence=[
            embedded("Total Maryland adjusted gross income (Subtract Line 4"),
            embedded("from Line 3.). . . . . . . . . . . . . . . . . 5."),
            embedded("B. Net change –"),
            embedded("increase or (-) decrease"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_25",
    type="money",
    mode="calculated",
    provides="corrected_maryland_agi",
)
def corrected_maryland_agi(context):
    line_3_c = field(
        context, "md.source_documents.2025_form_505x.page_2.field_19", type="money"
    )
    line_4_c = field(
        context,
        "md.source_documents.2025_form_505x.page_2.field_22",
        type="money",
        blank="zero",
    )
    if line_3_c is None:
        return no_value(
            evidence=[
                embedded("Total Maryland adjusted gross income (Subtract Line 4"),
                embedded("from Line 3.). . . . . . . . . . . . . . . . . 5."),
                embedded("C. Corrected amount"),
            ]
        )
    return value(
        line_3_c - line_4_c,
        evidence=[
            embedded("Total Maryland adjusted gross income (Subtract Line 4"),
            embedded("from Line 3.). . . . . . . . . . . . . . . . . 5."),
            embedded("C. Corrected amount"),
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_26",
    type="choice",
    mode="choice",
)
def deduction_method_standard(context):
    selected = choice(
        context,
        "deduction_method",
        label="Deduction method",
        description="Standard or itemized deduction method",
        options={
            "standard": "Standard deduction method",
            "itemized": "Itemized deduction method",
        },
    )
    if selected == "standard":
        return value(
            "standard",
            evidence=[
                embedded("6."),
                embedded("CHECK ONLY ONE METHOD (See Instruction 5.)"),
                embedded("STANDARD DEDUCTION METHOD"),
            ],
        )
    return no_value(
        evidence=[
            embedded("6."),
            embedded("CHECK ONLY ONE METHOD (See Instruction 5.)"),
            embedded("STANDARD DEDUCTION METHOD"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_27",
    type="choice",
    mode="choice",
)
def deduction_method_itemized(context):
    selected = choice(
        context,
        "deduction_method",
        label="Deduction method",
        description="Standard or itemized deduction method",
        options={
            "standard": "Standard deduction method",
            "itemized": "Itemized deduction method",
        },
    )
    if selected == "itemized":
        return value(
            "itemized",
            evidence=[
                embedded("6."),
                embedded("CHECK ONLY ONE METHOD (See Instruction 5.)"),
                embedded("ITEMIZED DEDUCTION METHOD Enter total MD"),
            ],
        )
    return no_value(
        evidence=[
            embedded("6."),
            embedded("CHECK ONLY ONE METHOD (See Instruction 5.)"),
            embedded("ITEMIZED DEDUCTION METHOD Enter total MD"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_28",
    type="money",
    mode="user_entry",
)
def original_deductions(context):
    amount = fact(
        context,
        "original_deductions",
        type="money",
        label="Total MD itemized deductions as originally reported or previously adjusted",
        description="Total Maryland itemized deductions as originally reported or as previously adjusted from Part II on page 3",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("total MD itemized deductions from Part II,on page 3. 6."),
                embedded("A. As originally reported"),
                embedded("or as previously adjusted"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("total MD itemized deductions from Part II,on page 3. 6."),
            embedded("A. As originally reported"),
            embedded("or as previously adjusted"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_29",
    type="money",
    mode="calculated",
    provides="net_change_deductions",
)
def net_change_deductions(context):
    original = field(
        context,
        "md.source_documents.2025_form_505x.page_2.field_28",
        type="money",
    )
    corrected = field(
        context,
        "md.source_documents.2025_form_505x.page_2.field_30",
        type="money",
    )
    if original is None and corrected is None:
        return no_value(
            evidence=[
                embedded("total MD itemized deductions from Part II,on page 3. 6."),
                embedded("B. Net change –"),
                embedded("increase or (-) decrease"),
            ]
        )
    orig_amt = field(
        context,
        "md.source_documents.2025_form_505x.page_2.field_28",
        type="money",
        blank="zero",
    )
    corr_amt = field(
        context,
        "md.source_documents.2025_form_505x.page_2.field_30",
        type="money",
        blank="zero",
    )
    return value(
        corr_amt - orig_amt,
        evidence=[
            embedded("total MD itemized deductions from Part II,on page 3. 6."),
            embedded("B. Net change –"),
            embedded("increase or (-) decrease"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_30",
    type="money",
    mode="calculated",
    provides="corrected_deductions",
)
def corrected_deductions(context):
    no_changes = field(
        context,
        "md.source_documents.2025_form_505x.page_4.field_3",
        type="boolean",
    )
    if no_changes:
        original = field(
            context,
            "md.source_documents.2025_form_505x.page_2.field_28",
            type="money",
        )
        if original is None:
            return no_value(
                evidence=[
                    embedded("total MD itemized deductions from Part II,on page 3. 6."),
                    embedded("C. Corrected amount"),
                ]
            )
        return value(
            original,
            evidence=[
                embedded("total MD itemized deductions from Part II,on page 3. 6."),
                embedded("C. Corrected amount"),
            ],
        )

    method = choice(
        context,
        "deduction_method",
        label="Deduction method",
        description="Standard or itemized deduction method",
        options={
            "standard": "Standard deduction method",
            "itemized": "Itemized deduction method",
        },
    )
    if method == "standard":
        apportioned_std = semantic_value(
            context,
            "apportioned_standard_deduction_amount",
            type="money",
        )
        if apportioned_std is not None:
            return value(
                apportioned_std,
                evidence=[
                    instruction(
                        "md.source_documents.2025_form_505x.section_0012",
                        "Standard deduction. The STANDARD DEDUCTION METHOD\ngives you a standard deduction based on your filing status with-\nout the need to itemize deductions.",
                    ),
                    embedded("6."),
                    embedded("C. Corrected amount"),
                ],
            )

    part_ii_col_c = field(
        context,
        "md.source_documents.2025_form_505x.page_4.field_40",
        type="money",
    )
    if part_ii_col_c is not None:
        return value(
            part_ii_col_c,
            evidence=[
                instruction(
                    "md.source_documents.2025_form_505x.section_0012",
                    "Itemized deduction method. Check the box and enter your\ntotal Maryland itemized deductions.",
                ),
                embedded("total MD itemized deductions from Part II,on page 3. 6."),
                embedded("C. Corrected amount"),
            ],
        )

    return no_value(
        evidence=[
            embedded("total MD itemized deductions from Part II,on page 3. 6."),
            embedded("C. Corrected amount"),
        ]
    )

@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_31",
    type="money",
    mode="calculated",
    provides="original_net_income",
)
def original_net_income(context):
    line_5_a = field(
        context, "md.source_documents.2025_form_505x.page_2.field_23", type="money"
    )
    line_6_a = field(
        context,
        "md.source_documents.2025_form_505x.page_2.field_28",
        type="money",
        blank="zero",
    )
    if line_5_a is None:
        return no_value(
            evidence=[
                embedded("7."),
                embedded("Net income (Subtract Line 6 from Line 5.)."),
                embedded("A. As originally reported"),
                embedded("or as previously adjusted"),
            ]
        )
    return value(
        line_5_a - line_6_a,
        evidence=[
            embedded("7."),
            embedded("Net income (Subtract Line 6 from Line 5.)."),
            embedded("A. As originally reported"),
            embedded("or as previously adjusted"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_32",
    type="money",
    mode="calculated",
    provides="net_change_net_income",
)
def net_change_net_income(context):
    line_5_b = field(
        context, "md.source_documents.2025_form_505x.page_2.field_24", type="money"
    )
    line_6_b = field(
        context, "md.source_documents.2025_form_505x.page_2.field_29", type="money"
    )
    if line_5_b is None and line_6_b is None:
        return no_value(
            evidence=[
                embedded("7."),
                embedded("Net income (Subtract Line 6 from Line 5.)."),
                embedded("B. Net change –"),
                embedded("increase or (-) decrease"),
            ]
        )
    b5 = field(
        context,
        "md.source_documents.2025_form_505x.page_2.field_24",
        type="money",
        blank="zero",
    )
    b6 = field(
        context,
        "md.source_documents.2025_form_505x.page_2.field_29",
        type="money",
        blank="zero",
    )
    return value(
        b5 - b6,
        evidence=[
            embedded("7."),
            embedded("Net income (Subtract Line 6 from Line 5.)."),
            embedded("B. Net change –"),
            embedded("increase or (-) decrease"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_33",
    type="money",
    mode="calculated",
    provides="corrected_net_income",
)
def corrected_net_income(context):
    line_5_c = field(
        context, "md.source_documents.2025_form_505x.page_2.field_25", type="money"
    )
    line_6_c = field(
        context,
        "md.source_documents.2025_form_505x.page_2.field_30",
        type="money",
        blank="zero",
    )
    if line_5_c is None:
        return no_value(
            evidence=[
                embedded("7."),
                embedded("Net income (Subtract Line 6 from Line 5.)."),
                embedded("C. Corrected amount"),
            ]
        )
    return value(
        line_5_c - line_6_c,
        evidence=[
            embedded("7."),
            embedded("Net income (Subtract Line 6 from Line 5.)."),
            embedded("C. Corrected amount"),
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_34",
    type="money",
    mode="calculated",
    provides="corrected_exemption_amount",
)
def corrected_exemption_amount(context):
    exemption_amt = semantic_value(
        context,
        "maryland_exemption_amount",
        type="money",
    )
    if exemption_amt is None:
        return no_value(
            evidence=[
                embedded("8."),
                embedded("Exemption amount (See Instruction 5.)."),
                embedded("C. Corrected amount"),
            ]
        )
    return value(
        exemption_amt,
        evidence=[
            instruction(
                "md.source_documents.2025_form_505x.section_0012",
                "Multiply the exemption amount by the AGI factor in the ADJUSTED\n"
                "GROSS INCOME FACTOR WORKSHEET to calculate the amount of\n"
                "the exemption to enter in column C.",
            ),
            embedded("8."),
            embedded("Exemption amount (See Instruction 5.)."),
            embedded("C. Corrected amount"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_35",
    type="money",
    mode="user_entry",
)
def original_exemption_amount(context):
    orig = fact(
        context,
        "exemption_amount_original",
        type="money",
        label="Exemption amount as originally reported or previously adjusted",
        description="Exemption amount claimed on original return or as previously adjusted",
    )
    if orig is None:
        return no_value(
            evidence=[
                embedded("8."),
                embedded("Exemption amount (See Instruction 5.)."),
                embedded("A. As originally reported"),
                embedded("or as previously adjusted"),
            ]
        )
    return value(
        orig,
        evidence=[
            instruction(
                "md.source_documents.2025_form_505x.section_0012",
                "Use the exemption amount\n"
                "that you had claimed on your original return (or as previously\n"
                "adjusted) in Column A of Line 8.",
            ),
            embedded("8."),
            embedded("Exemption amount (See Instruction 5.)."),
            embedded("A. As originally reported"),
            embedded("or as previously adjusted"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_36",
    type="money",
    mode="calculated",
    provides="net_change_exemption_amount",
)
def net_change_exemption_amount(context):
    col_a = field(
        context,
        "md.source_documents.2025_form_505x.page_2.field_35",
        type="money",
    )
    col_c = field(
        context,
        "md.source_documents.2025_form_505x.page_2.field_34",
        type="money",
    )
    if col_a is None or col_c is None:
        return no_value(
            evidence=[
                embedded("8."),
                embedded("Exemption amount (See Instruction 5.)."),
                embedded("B. Net change –"),
                embedded("increase or (-) decrease"),
            ]
        )
    return value(
        col_c - col_a,
        evidence=[
            instruction(
                "md.source_documents.2025_form_505x.section_0012",
                "The difference between these two\n"
                "figures should be entered in Column B of Line 8.",
            ),
            embedded("8."),
            embedded("Exemption amount (See Instruction 5.)."),
            embedded("B. Net change –"),
            embedded("increase or (-) decrease"),
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_37",
    type="money",
    mode="calculated",
    provides="corrected_taxable_net_income",
)
def corrected_taxable_net_income(context):
    line_7_c = field(
        context,
        "md.source_documents.2025_form_505x.page_2.field_33",
        type="money",
    )
    line_8_c = field(
        context,
        "md.source_documents.2025_form_505x.page_2.field_34",
        type="money",
        blank="zero",
    )
    if line_7_c is None:
        return no_value(
            evidence=[
                embedded("9."),
                embedded("Taxable net income (Subtract Line 8 from Line 7)."),
                embedded("C. Corrected amount"),
            ]
        )
    return value(
        line_7_c - line_8_c,
        evidence=[
            embedded("9."),
            embedded("Taxable net income (Subtract Line 8 from Line 7)."),
            embedded("C. Corrected amount"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_38",
    type="money",
    mode="calculated",
    provides="original_taxable_net_income",
)
def original_taxable_net_income(context):
    line_7_a = field(
        context,
        "md.source_documents.2025_form_505x.page_2.field_31",
        type="money",
    )
    line_8_a = field(
        context,
        "md.source_documents.2025_form_505x.page_2.field_35",
        type="money",
        blank="zero",
    )
    if line_7_a is None:
        return no_value(
            evidence=[
                embedded("9."),
                embedded("Taxable net income (Subtract Line 8 from Line 7)."),
                embedded("A. As originally reported"),
                embedded("or as previously adjusted"),
            ]
        )
    return value(
        line_7_a - line_8_a,
        evidence=[
            embedded("9."),
            embedded("Taxable net income (Subtract Line 8 from Line 7)."),
            embedded("A. As originally reported"),
            embedded("or as previously adjusted"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_39",
    type="money",
    mode="calculated",
    provides="net_change_taxable_net_income",
)
def net_change_taxable_net_income(context):
    col_a = field(
        context,
        "md.source_documents.2025_form_505x.page_2.field_38",
        type="money",
    )
    col_c = field(
        context,
        "md.source_documents.2025_form_505x.page_2.field_37",
        type="money",
    )
    if col_a is None and col_c is None:
        return no_value(
            evidence=[
                embedded("9."),
                embedded("Taxable net income (Subtract Line 8 from Line 7)."),
                embedded("B. Net change –"),
                embedded("increase or (-) decrease"),
            ]
        )
    a_val = field(
        context,
        "md.source_documents.2025_form_505x.page_2.field_38",
        type="money",
        blank="zero",
    )
    c_val = field(
        context,
        "md.source_documents.2025_form_505x.page_2.field_37",
        type="money",
        blank="zero",
    )
    return value(
        c_val - a_val,
        evidence=[
            embedded("9."),
            embedded("Taxable net income (Subtract Line 8 from Line 7)."),
            embedded("B. Net change –"),
            embedded("increase or (-) decrease"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_40",
    type="money",
    mode="calculated",
    provides="net_change_net_capital_gain_income",
)
def net_change_net_capital_gain_income(context):
    col_a = field(
        context,
        "md.source_documents.2025_form_505x.page_2.field_41",
        type="money",
    )
    col_c = field(
        context,
        "md.source_documents.2025_form_505x.page_2.field_42",
        type="money",
    )
    if col_a is None and col_c is None:
        return no_value(
            evidence=[
                embedded("Net capital gain income subject to additional tax from"),
                embedded("B. Net change –"),
                embedded("increase or (-) decrease"),
            ]
        )
    a_val = field(
        context,
        "md.source_documents.2025_form_505x.page_2.field_41",
        type="money",
        blank="zero",
    )
    c_val = field(
        context,
        "md.source_documents.2025_form_505x.page_2.field_42",
        type="money",
        blank="zero",
    )
    return value(
        c_val - a_val,
        evidence=[
            embedded("Net capital gain income subject to additional tax from"),
            embedded("B. Net change –"),
            embedded("increase or (-) decrease"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_41",
    type="money",
    mode="user_entry",
)
def net_capital_gain_income_original(context):
    orig = fact(
        context,
        "net_capital_gain_income_original",
        type="money",
        label="Net capital gain income subject to additional tax as originally reported or previously adjusted",
        description="Net capital gain income subject to additional tax from Line 9 of Form 502CG as originally reported or previously adjusted",
    )
    if orig is None:
        return no_value(
            evidence=[
                embedded("9a."),
                embedded("Net capital gain income subject to additional tax from"),
                embedded("Line 9 of Form 502CG (Attach Form 502CG)."),
                embedded("A. As originally reported"),
                embedded("or as previously adjusted"),
            ]
        )
    return value(
        orig,
        evidence=[
            embedded("9a."),
            embedded("Net capital gain income subject to additional tax from"),
            embedded("Line 9 of Form 502CG (Attach Form 502CG)."),
            embedded("A. As originally reported"),
            embedded("or as previously adjusted"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_42",
    type="money",
    mode="copied",
)
def net_capital_gain_income_corrected(context):
    val = semantic_value(
        context,
        "net_capital_gain_income_subject_to_additional_tax",
        type="money",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("9a."),
                embedded("Net capital gain income subject to additional tax from"),
                embedded("Line 9 of Form 502CG (Attach Form 502CG)."),
                embedded("C. Corrected amount"),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("9a."),
            embedded("Net capital gain income subject to additional tax from"),
            embedded("Line 9 of Form 502CG (Attach Form 502CG)."),
            embedded("C. Corrected amount"),
        ],
    )

@field_rule(target='md.source_documents.2025_form_505x.page_2.field_43', type='money', mode='user_entry')
def maryland_tax_original(context):
    orig = fact(context, 'maryland_tax_original', type='money', label='Maryland tax as originally reported or previously adjusted', description='Maryland tax from Line 16 of revised Form 505NR as originally reported or as previously adjusted')
    if orig is None:
        return no_value(evidence=[embedded('10.'), embedded('Maryland tax from Line 16 of revised'), embedded('Form 505NR'), embedded('A. As originally reported'), embedded('or as previously adjusted')])
    return value(orig, evidence=[embedded('10.'), embedded('Maryland tax from Line 16 of revised'), embedded('Form 505NR'), embedded('A. As originally reported'), embedded('or as previously adjusted')])

@field_rule(target='md.source_documents.2025_form_505x.page_2.field_44', type='money', mode='calculated', provides='net_change_maryland_tax')
def net_change_maryland_tax(context):
    status = choice(context, 'amended_filing_status', label='Amended filing status', description='Change of filing status for amended return', options={'single': 'Single', 'married_filing_jointly': 'Married filing joint return or spouse had no income', 'married_filing_separately': 'Married filing separately', 'head_of_household': 'Head of household', 'qualifying_surviving_spouse': 'Qualifying surviving spouse with dependent child', 'dependent_taxpayer': 'Dependent taxpayer'})
    if status == 'dependent_taxpayer':
        status_key = 'dependent'
    elif status is not None:
        status_key = status
    else:
        status_key = 'single'
    taxable_income = field(context, 'md.source_documents.2025_form_505x.page_2.field_37', type='money', blank='zero')
    if taxable_income < dollars(0):
        income_key = dollars(0)
    else:
        income_key = taxable_income
    base_tax = lookup(context, 'md.form505x.tax_rate_schedules', keys=[status_key, income_key], type='money', column='base_tax')
    tax_rate = lookup(context, 'md.form505x.tax_rate_schedules', keys=[status_key, income_key], type='rate', column='rate')
    excess_over = lookup(context, 'md.form505x.tax_rate_schedules', keys=[status_key, income_key], type='money', column='excess_over')
    if base_tax is not None and tax_rate is not None and (excess_over is not None):
        tax_from_schedule = round_cents(base_tax + tax_rate * (income_key - excess_over))
    else:
        tax_from_schedule = None
    col_a = field(context, 'md.source_documents.2025_form_505x.page_2.field_43', type='money')
    col_c = field(context, 'md.source_documents.2025_form_505x.page_2.field_45', type='money')
    if col_c is not None:
        corrected_tax = col_c
    elif tax_from_schedule is not None:
        corrected_tax = tax_from_schedule
    else:
        corrected_tax = None
    ev = [instruction('md.source_documents.2025_form_505x.section_0014', 'Line 16 of the revised Form 505NR\nis entered on Line 10 of Form 505X.'), embedded('Maryland tax from Line 16 of revised')]
    if col_a is None and corrected_tax is None:
        return no_value(evidence=[instruction('md.source_documents.2025_form_505x.section_0014', 'Line 16 of the revised Form 505NR\nis entered on Line 10 of Form 505X.'), embedded('Maryland tax from Line 16 of revised')])
    orig_amt = field(context, 'md.source_documents.2025_form_505x.page_2.field_43', type='money', blank='zero')
    if corrected_tax is None:
        return no_value(evidence=[instruction('md.source_documents.2025_form_505x.section_0014', 'Line 16 of the revised Form 505NR\nis entered on Line 10 of Form 505X.'), embedded('Maryland tax from Line 16 of revised')])
    return value(corrected_tax - orig_amt, evidence=[instruction('md.source_documents.2025_form_505x.section_0014', 'Line 16 of the revised Form 505NR\nis entered on Line 10 of Form 505X.'), embedded('Maryland tax from Line 16 of revised')])

@field_rule(target='md.source_documents.2025_form_505x.page_2.field_45', type='money', mode='copied')
def maryland_tax_corrected(context):
    tax = semantic_value(context, 'maryland_nonresident_tax', type='money')
    if tax is None:
        return no_value(evidence=[instruction('md.source_documents.2025_form_505x.section_0014', 'Line 16 of the revised Form 505NR\nis entered on Line 10 of Form 505X.'), embedded('10.'), embedded('Maryland tax from Line 16 of revised'), embedded('Form 505NR'), embedded('C. Corrected amount')])
    return value(tax, evidence=[instruction('md.source_documents.2025_form_505x.section_0014', 'Line 16 of the revised Form 505NR\nis entered on Line 10 of Form 505X.'), embedded('10.'), embedded('Maryland tax from Line 16 of revised'), embedded('Form 505NR'), embedded('C. Corrected amount')])

@field_rule(target='md.source_documents.2025_form_505x.page_2.field_46', type='money', mode='calculated', provides='net_change_recaptured_credits')
def net_change_recaptured_credits(context):
    col_a = field(context, 'md.source_documents.2025_form_505x.page_2.field_47', type='money')
    col_c = field(context, 'md.source_documents.2025_form_505x.page_2.field_48', type='money')
    ev = [embedded('10a.'), embedded('Recaptured credits from Part DD, Line 1 of Form 502CR.'), embedded('B. Net change –'), embedded('increase or (-) decrease')]
    if col_a is None and col_c is None:
        return no_value(evidence=[embedded('10a.'), embedded('Recaptured credits from Part DD, Line 1 of Form 502CR.'), embedded('B. Net change –'), embedded('increase or (-) decrease')])
    orig_val = field(context, 'md.source_documents.2025_form_505x.page_2.field_47', type='money', blank='zero')
    corr_val = field(context, 'md.source_documents.2025_form_505x.page_2.field_48', type='money', blank='zero')
    return value(corr_val - orig_val, evidence=[embedded('10a.'), embedded('Recaptured credits from Part DD, Line 1 of Form 502CR.'), embedded('B. Net change –'), embedded('increase or (-) decrease')])

@field_rule(target='md.source_documents.2025_form_505x.page_2.field_47', type='money', mode='user_entry')
def recaptured_credits_original(context):
    amt = fact(context, 'recaptured_credits_original', type='money', label='Recaptured credits as originally reported or previously adjusted', description='Recaptured credits from Part DD, Line 1 of Form 502CR as originally reported or as previously adjusted')
    if amt is None:
        return no_value(evidence=[embedded('10a.'), embedded('Recaptured credits from Part DD, Line 1 of Form 502CR.'), embedded('(Attach Form 502CR.).'), embedded('A. As originally reported'), embedded('or as previously adjusted')])
    return value(amt, evidence=[embedded('10a.'), embedded('Recaptured credits from Part DD, Line 1 of Form 502CR.'), embedded('(Attach Form 502CR.).'), embedded('A. As originally reported'), embedded('or as previously adjusted')])

@field_rule(target='md.source_documents.2025_form_505x.page_2.field_48', type='money', mode='user_entry')
def recaptured_credits_corrected(context):
    amt = fact(context, 'recaptured_credits_corrected', type='money', label='Recaptured credits corrected amount', description='Recaptured credits from Part DD, Line 1 of Form 502CR corrected amount')
    if amt is None:
        return no_value(evidence=[embedded('10a. Recaptured credits from Part DD, Line 1 of Form 502CR.'), embedded('(Attach Form 502CR.)'), embedded('C. Corrected amount')])
    return value(amt, evidence=[embedded('10a. Recaptured credits from Part DD, Line 1 of Form 502CR.'), embedded('(Attach Form 502CR.)'), embedded('C. Corrected amount')])

@field_rule(target='md.source_documents.2025_form_505x.page_2.field_49', type='money', mode='calculated', provides='net_change_additional_tax_net_capital_gain')
def net_change_additional_tax_net_capital_gain(context):
    col_a = field(context, 'md.source_documents.2025_form_505x.page_2.field_50', type='money')
    col_c = field(context, 'md.source_documents.2025_form_505x.page_2.field_51', type='money')
    ev = [embedded('Additional tax on net capital gain income. Multiply')]
    if col_a is None and col_c is None:
        return no_value(evidence=[embedded('Additional tax on net capital gain income. Multiply')])
    orig_val = field(context, 'md.source_documents.2025_form_505x.page_2.field_50', type='money', blank='zero')
    corr_val = field(context, 'md.source_documents.2025_form_505x.page_2.field_51', type='money', blank='zero')
    return value(corr_val - orig_val, evidence=[embedded('Additional tax on net capital gain income. Multiply')])

@field_rule(target='md.source_documents.2025_form_505x.page_2.field_50', type='money', mode='user_entry')
def additional_tax_on_net_capital_gain_income_original(context):
    orig = fact(context, 'additional_tax_on_net_capital_gain_income_original', type='money', label='Additional tax on net capital gain income as originally reported or previously adjusted', description='Additional tax on net capital gain income multiplied Line 9a by .02 as originally reported or as previously adjusted')
    if orig is None:
        return no_value(evidence=[embedded('10b. Additional tax on net capital gain income. Multiply'), embedded('Line 9a by .02.'), embedded('A. As originally reported'), embedded('or as previously adjusted')])
    return value(orig, evidence=[embedded('10b. Additional tax on net capital gain income. Multiply'), embedded('Line 9a by .02.'), embedded('A. As originally reported'), embedded('or as previously adjusted')])

@field_rule(target='md.source_documents.2025_form_505x.page_2.field_51', type='money', mode='calculated', provides='corrected_additional_tax_net_capital_gain')
def corrected_additional_tax_net_capital_gain(context):
    line_9a = field(context, 'md.source_documents.2025_form_505x.page_2.field_42', type='money')
    ev = [instruction('md.source_documents.2025_form_505x.section_0014', 'Multiply the amount on Line 9a by .02.'), embedded('10b. Additional tax on net capital gain income. Multiply'), embedded('Line 9a by .02.'), embedded('C. Corrected amount')]
    if line_9a is None:
        return no_value(evidence=ev)
    fagi = field(context, 'md.source_documents.2025_form_505x.page_2.field_3', type='money')
    if fagi is None:
        fagi = fact(context, 'federal_adjusted_gross_income', type='money', label='Adjusted gross income from your federal return.')
    if fagi is not None and fagi <= dollars(350000):
        return value(dollars(0), evidence=ev)
    return value(round_cents(line_9a * 0.02), evidence=ev)

@field_rule(target='md.source_documents.2025_form_505x.page_2.field_52', type='money', mode='calculated', provides='net_change_special_nonresident_tax')
def net_change_special_nonresident_tax(context):
    col_a = field(context, 'md.source_documents.2025_form_505x.page_2.field_53', type='money')
    col_c = field(context, 'md.source_documents.2025_form_505x.page_2.field_54', type='money')
    ev = [embedded('11.'), embedded('Special Nonresident tax from Line 17 of'), embedded('B. Net change –'), embedded('increase or (-) decrease')]
    if col_a is None and col_c is None:
        return no_value(evidence=[embedded('11.'), embedded('Special Nonresident tax from Line 17 of'), embedded('B. Net change –'), embedded('increase or (-) decrease')])
    orig_val = field(context, 'md.source_documents.2025_form_505x.page_2.field_53', type='money', blank='zero')
    corr_val = field(context, 'md.source_documents.2025_form_505x.page_2.field_54', type='money', blank='zero')
    return value(corr_val - orig_val, evidence=[embedded('11.'), embedded('Special Nonresident tax from Line 17 of'), embedded('B. Net change –'), embedded('increase or (-) decrease')])

@field_rule(target='md.source_documents.2025_form_505x.page_2.field_53', type='money', mode='user_entry')
def original_special_nonresident_tax(context):
    orig = fact(context, 'original_special_nonresident_tax', type='money', label='Special Nonresident tax as originally reported or previously adjusted', description='Special Nonresident tax from Line 17 of revised Form 505NR as originally reported or as previously adjusted')
    ev = [embedded('11.'), embedded('Special Nonresident tax from Line 17 of'), embedded('A. As originally reported'), embedded('or as previously adjusted')]
    if orig is None:
        return no_value(evidence=[embedded('11.'), embedded('Special Nonresident tax from Line 17 of'), embedded('A. As originally reported'), embedded('or as previously adjusted')])
    return value(orig, evidence=[embedded('11.'), embedded('Special Nonresident tax from Line 17 of'), embedded('A. As originally reported'), embedded('or as previously adjusted')])

@field_rule(target='md.source_documents.2025_form_505x.page_2.field_54', type='money', mode='copied')
def special_nonresident_tax_corrected(context):
    tax = semantic_value(context, 'special_nonresident_tax', type='money')
    ev = [instruction('md.source_documents.2025_form_505x.section_0014', 'Line 17 of the revised Form\n505NR is entered on Line 11 of Form 505X.'), embedded('11.'), embedded('Special Nonresident tax from Line 17 of'), embedded('C. Corrected amount')]
    if tax is None:
        return no_value(evidence=[instruction('md.source_documents.2025_form_505x.section_0014', 'Line 17 of the revised Form\n505NR is entered on Line 11 of Form 505X.'), embedded('11.'), embedded('Special Nonresident tax from Line 17 of'), embedded('C. Corrected amount')])
    return value(tax, evidence=[instruction('md.source_documents.2025_form_505x.section_0014', 'Line 17 of the revised Form\n505NR is entered on Line 11 of Form 505X.'), embedded('11.'), embedded('Special Nonresident tax from Line 17 of'), embedded('C. Corrected amount')])

@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_55",
    type="money",
    mode="calculated",
    provides="original_total_maryland_tax",
)
def original_total_maryland_tax(context):
    l10 = field(context, "md.source_documents.2025_form_505x.page_2.field_43", type="money")
    l10a = field(context, "md.source_documents.2025_form_505x.page_2.field_47", type="money")
    l10b = field(context, "md.source_documents.2025_form_505x.page_2.field_50", type="money")
    l11 = field(context, "md.source_documents.2025_form_505x.page_2.field_53", type="money")
    if l10 is None and l10a is None and l10b is None and l11 is None:
        return no_value(
            evidence=[
                embedded("12."),
                embedded("Total Maryland tax (Add Lines 10, 10a, 10b, and 11.)."),
                embedded("A. As originally reported"),
                embedded("or as previously adjusted"),
            ]
        )
    t10 = field(context, "md.source_documents.2025_form_505x.page_2.field_43", type="money", blank="zero")
    t10a = field(context, "md.source_documents.2025_form_505x.page_2.field_47", type="money", blank="zero")
    t10b = field(context, "md.source_documents.2025_form_505x.page_2.field_50", type="money", blank="zero")
    t11 = field(context, "md.source_documents.2025_form_505x.page_2.field_53", type="money", blank="zero")
    return value(
        t10 + t10a + t10b + t11,
        evidence=[
            embedded("12."),
            embedded("Total Maryland tax (Add Lines 10, 10a, 10b, and 11.)."),
            embedded("A. As originally reported"),
            embedded("or as previously adjusted"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_56",
    type="money",
    mode="calculated",
    provides="net_change_total_maryland_tax",
)
def net_change_total_maryland_tax(context):
    b10 = field(context, "md.source_documents.2025_form_505x.page_2.field_44", type="money")
    b10a = field(context, "md.source_documents.2025_form_505x.page_2.field_46", type="money")
    b10b = field(context, "md.source_documents.2025_form_505x.page_2.field_49", type="money")
    b11 = field(context, "md.source_documents.2025_form_505x.page_2.field_52", type="money")
    if b10 is None and b10a is None and b10b is None and b11 is None:
        return no_value(
            evidence=[
                embedded("12."),
                embedded("Total Maryland tax (Add Lines 10, 10a, 10b, and 11.)."),
                embedded("B. Net change –"),
                embedded("increase or (-) decrease"),
            ]
        )
    vb10 = field(context, "md.source_documents.2025_form_505x.page_2.field_44", type="money", blank="zero")
    vb10a = field(context, "md.source_documents.2025_form_505x.page_2.field_46", type="money", blank="zero")
    vb10b = field(context, "md.source_documents.2025_form_505x.page_2.field_49", type="money", blank="zero")
    vb11 = field(context, "md.source_documents.2025_form_505x.page_2.field_52", type="money", blank="zero")
    return value(
        vb10 + vb10a + vb10b + vb11,
        evidence=[
            embedded("12."),
            embedded("Total Maryland tax (Add Lines 10, 10a, 10b, and 11.)."),
            embedded("B. Net change –"),
            embedded("increase or (-) decrease"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_57",
    type="money",
    mode="calculated",
    provides="corrected_total_maryland_tax",
)
def corrected_total_maryland_tax(context):
    l10 = field(context, "md.source_documents.2025_form_505x.page_2.field_45", type="money")
    l10a = field(context, "md.source_documents.2025_form_505x.page_2.field_48", type="money")
    l10b = field(context, "md.source_documents.2025_form_505x.page_2.field_51", type="money")
    l11 = field(context, "md.source_documents.2025_form_505x.page_2.field_54", type="money")
    if l10 is None and l10a is None and l10b is None and l11 is None:
        return no_value(
            evidence=[
                embedded("12."),
                embedded("Total Maryland tax (Add Lines 10, 10a, 10b, and 11.)."),
                embedded("C. Corrected amount"),
            ]
        )
    t10 = field(context, "md.source_documents.2025_form_505x.page_2.field_45", type="money", blank="zero")
    t10a = field(context, "md.source_documents.2025_form_505x.page_2.field_48", type="money", blank="zero")
    t10b = field(context, "md.source_documents.2025_form_505x.page_2.field_51", type="money", blank="zero")
    t11 = field(context, "md.source_documents.2025_form_505x.page_2.field_54", type="money", blank="zero")
    return value(
        t10 + t10a + t10b + t11,
        evidence=[
            embedded("12."),
            embedded("Total Maryland tax (Add Lines 10, 10a, 10b, and 11.)."),
            embedded("C. Corrected amount"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_58",
    type="whole_number",
    mode="user_entry",
)
def poverty_level_credit_dollars(context):
    dollars_amt = fact(
        context,
        "poverty_level_credit.dollars",
        type="whole_number",
        label="Poverty Level Credit (dollars)",
        description="Poverty level credit dollar amount",
    )
    if dollars_amt is None:
        return no_value(
            evidence=[
                embedded("12a. Credits:"),
                embedded("Poverty Level Credit. . ."),
            ]
        )
    return value(
        dollars_amt,
        evidence=[
            embedded("12a. Credits:"),
            embedded("Poverty Level Credit. . ."),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_59",
    type="whole_number",
    mode="user_entry",
)
def poverty_level_credit_cents(context):
    cents_amt = fact(
        context,
        "poverty_level_credit.cents",
        type="whole_number",
        label="Poverty Level Credit (cents)",
        description="Poverty level credit cents amount",
    )
    if cents_amt is None:
        return no_value(
            evidence=[
                embedded("12a. Credits:"),
                embedded("Poverty Level Credit. . ."),
            ]
        )
    return value(
        cents_amt,
        evidence=[
            embedded("12a. Credits:"),
            embedded("Poverty Level Credit. . ."),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_60",
    type="whole_number",
    mode="calculated",
    provides="form_505x_personal_credit.dollars",
)
def form_505x_personal_credit_dollars(context):
    credit = semantic_value(context, "part_aa_total_credits", type="money")
    if credit is None:
        return no_value(
            evidence=[
                instruction(
                    "md.source_documents.2025_form_505x.section_0015",
                    "Personal income tax credits from Form 502CR and business tax\n"
                    "credits from Form 500CR should be entered in the appropriate\n"
                    "field on Line 12a.",
                ),
                embedded("Personal Credit"),
            ]
        )
    return value(
        whole_number(credit / dollars(1)),
        evidence=[
            instruction(
                "md.source_documents.2025_form_505x.section_0015",
                "Personal income tax credits from Form 502CR and business tax\n"
                "credits from Form 500CR should be entered in the appropriate\n"
                "field on Line 12a.",
            ),
            embedded("Personal Credit"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_61",
    type="whole_number",
    mode="calculated",
    provides="form_505x_personal_credit.cents",
)
def form_505x_personal_credit_cents(context):
    credit = semantic_value(context, "part_aa_total_credits", type="money")
    if credit is None:
        return no_value(
            evidence=[
                instruction(
                    "md.source_documents.2025_form_505x.section_0015",
                    "Personal income tax credits from Form 502CR and business tax\n"
                    "credits from Form 500CR should be entered in the appropriate\n"
                    "field on Line 12a.",
                ),
                embedded("Personal Credit"),
            ]
        )
    return value(
        whole_number(0),
        evidence=[
            instruction(
                "md.source_documents.2025_form_505x.section_0015",
                "Personal income tax credits from Form 502CR and business tax\n"
                "credits from Form 500CR should be entered in the appropriate\n"
                "field on Line 12a.",
            ),
            embedded("Personal Credit"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_62",
    type="money",
    mode="user_entry",
)
def total_credits_original(context):
    orig = fact(
        context,
        "total_credits_original",
        type="money",
        label="Total credits as originally reported or previously adjusted",
        description="Enter total credits from Line 12a Column A",
    )
    if orig is None:
        return no_value(
            evidence=[
                embedded("12a. Credits:"),
                embedded("Enter total credits . . . . . . . . . . . . . . 12a."),
                embedded("A. As originally reported\nor as previously adjusted"),
            ]
        )
    return value(
        orig,
        evidence=[
            embedded("12a. Credits:"),
            embedded("Enter total credits . . . . . . . . . . . . . . 12a."),
            embedded("A. As originally reported\nor as previously adjusted"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_63",
    type="money",
    mode="calculated",
    provides="net_change_total_credits",
)
def net_change_total_credits(context):
    col_a = field(context, "md.source_documents.2025_form_505x.page_2.field_62", type="money")
    col_c = field(context, "md.source_documents.2025_form_505x.page_2.field_64", type="money")
    if col_a is None and col_c is None:
        return no_value(
            evidence=[
                embedded("Enter total credits"),
                embedded("B. Net change –"),
                embedded("increase or (-) decrease"),
            ]
        )
    orig_val = field(context, "md.source_documents.2025_form_505x.page_2.field_62", type="money", blank="zero")
    corr_val = field(context, "md.source_documents.2025_form_505x.page_2.field_64", type="money", blank="zero")
    return value(
        corr_val - orig_val,
        evidence=[
            embedded("Enter total credits"),
            embedded("B. Net change –"),
            embedded("increase or (-) decrease"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_64",
    type="money",
    mode="calculated",
    provides="corrected_total_credits",
)
def corrected_total_credits(context):
    pov_d = field(context, "md.source_documents.2025_form_505x.page_2.field_58", type="whole_number")
    pov_c = field(context, "md.source_documents.2025_form_505x.page_2.field_59", type="whole_number")
    pers_d = field(context, "md.source_documents.2025_form_505x.page_2.field_60", type="whole_number")
    pers_c = field(context, "md.source_documents.2025_form_505x.page_2.field_61", type="whole_number")
    if pov_d is None and pov_c is None and pers_d is None and pers_c is None:
        return no_value(
            evidence=[
                embedded("12a. Credits:"),
                embedded("Enter total credits . . . . . . . . . . . . . . 12a."),
                embedded("C. Corrected amount"),
            ]
        )
    total = dollars(0)
    if pov_d is not None:
        total = total + dollars(pov_d)
    if pov_c is not None:
        total = total + cents(pov_c)
    if pers_d is not None:
        total = total + dollars(pers_d)
    if pers_c is not None:
        total = total + cents(pers_c)
    return value(
        total,
        evidence=[
            instruction(
                "md.source_documents.2025_form_505x.section_0015",
                "Enter each credit being claimed on the appropriate line on Line 12a.",
            ),
            embedded("12a. Credits:"),
            embedded("Enter total credits . . . . . . . . . . . . . . 12a."),
            embedded("C. Corrected amount"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_65",
    type="money",
    mode="calculated",
    provides="corrected_maryland_tax_after_credits",
)
def corrected_maryland_tax_after_credits(context):
    line_12_c = field(context, "md.source_documents.2025_form_505x.page_2.field_57", type="money")
    if line_12_c is None:
        return no_value(
            evidence=[
                embedded("12b. Maryland tax after credits (Subtract Line 12a"),
                embedded("from Line 12.) If less than 0, enter 0.. . . . . . . 12b."),
                embedded("C. Corrected amount"),
            ]
        )
    line_12a_c = field(context, "md.source_documents.2025_form_505x.page_2.field_64", type="money", blank="zero")
    result = max(dollars(0), line_12_c - line_12a_c)
    return value(
        result,
        evidence=[
            instruction(
                "md.source_documents.2025_form_505x.section_0015",
                "If the total credits on Line 12a are greater than the tax on Line\n\n12, enter zero on Line 12b.",
            ),
            embedded("12b. Maryland tax after credits (Subtract Line 12a"),
            embedded("from Line 12.) If less than 0, enter 0.. . . . . . . 12b."),
            embedded("C. Corrected amount"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_66",
    type="money",
    mode="calculated",
    provides="original_maryland_tax_after_credits",
)
def original_maryland_tax_after_credits(context):
    line_12_a = field(context, "md.source_documents.2025_form_505x.page_2.field_55", type="money")
    if line_12_a is None:
        return no_value(
            evidence=[
                embedded("12b. Maryland tax after credits (Subtract Line 12a"),
                embedded("from Line 12.) If less than 0, enter 0.. . . . . . . 12b."),
                embedded("A. As originally reported\nor as previously adjusted"),
            ]
        )
    line_12a_a = field(context, "md.source_documents.2025_form_505x.page_2.field_62", type="money", blank="zero")
    result = max(dollars(0), line_12_a - line_12a_a)
    return value(
        result,
        evidence=[
            instruction(
                "md.source_documents.2025_form_505x.section_0015",
                "If the total credits on Line 12a are greater than the tax on Line\n\n12, enter zero on Line 12b.",
            ),
            embedded("12b. Maryland tax after credits (Subtract Line 12a"),
            embedded("from Line 12.) If less than 0, enter 0.. . . . . . . 12b."),
            embedded("A. As originally reported\nor as previously adjusted"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_67",
    type="money",
    mode="calculated",
    provides="net_change_maryland_tax_after_credits",
)
def net_change_maryland_tax_after_credits(context):
    col_a = field(context, "md.source_documents.2025_form_505x.page_2.field_66", type="money")
    col_c = field(context, "md.source_documents.2025_form_505x.page_2.field_65", type="money")
    if col_a is None and col_c is None:
        return no_value(
            evidence=[
                embedded("12b. Maryland tax after credits (Subtract Line 12a"),
                embedded("B. Net change –\nincrease or (-) decrease"),
            ]
        )
    orig_val = field(context, "md.source_documents.2025_form_505x.page_2.field_66", type="money", blank="zero")
    corr_val = field(context, "md.source_documents.2025_form_505x.page_2.field_65", type="money", blank="zero")
    return value(
        corr_val - orig_val,
        evidence=[
            embedded("12b. Maryland tax after credits (Subtract Line 12a"),
            embedded("B. Net change –\nincrease or (-) decrease"),
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_68",
    type="whole_number",
    mode="user_entry",
)
def contribution_a_dollars(context):
    dollars_amt = fact(
        context,
        "contribution_a.dollars",
        type="whole_number",
        label="Contributions: A. (dollars)",
        description="Enter dollar amount Contribution A",
    )
    if dollars_amt is None:
        return no_value(
            evidence=[
                embedded("13."),
                embedded("Contributions:"),
                embedded("►a."),
            ]
        )
    return value(
        dollars_amt,
        evidence=[
            embedded("13."),
            embedded("Contributions:"),
            embedded("►a."),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_69",
    type="whole_number",
    mode="user_entry",
)
def contribution_a_cents(context):
    cents_amt = fact(
        context,
        "contribution_a.cents",
        type="whole_number",
        label="Contributions: A. (cents)",
        description="Enter cent amount Contribution A",
    )
    if cents_amt is None:
        return no_value(
            evidence=[
                embedded("13."),
                embedded("Contributions:"),
                embedded("►a."),
                embedded("."),
            ]
        )
    return value(
        cents_amt,
        evidence=[
            embedded("13."),
            embedded("Contributions:"),
            embedded("►a."),
            embedded("."),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_70",
    type="whole_number",
    mode="user_entry",
)
def contribution_b_dollars(context):
    dollars_amt = fact(
        context,
        "contribution_b.dollars",
        type="whole_number",
        label="Contributions: B. (dollars)",
        description="Enter dollar amount Contribution B",
    )
    if dollars_amt is None:
        return no_value(
            evidence=[
                embedded("13."),
                embedded("Contributions:"),
                embedded("►b."),
            ]
        )
    return value(
        dollars_amt,
        evidence=[
            embedded("13."),
            embedded("Contributions:"),
            embedded("►b."),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_71",
    type="whole_number",
    mode="user_entry",
)
def contribution_b_cents(context):
    cents_amt = fact(
        context,
        "contribution_b.cents",
        type="whole_number",
        label="Contributions: B. (cents)",
        description="Enter cent amount Contribution B",
    )
    if cents_amt is None:
        return no_value(
            evidence=[
                embedded("13."),
                embedded("Contributions:"),
                embedded("►b."),
                embedded("."),
            ]
        )
    return value(
        cents_amt,
        evidence=[
            embedded("13."),
            embedded("Contributions:"),
            embedded("►b."),
            embedded("."),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_72",
    type="whole_number",
    mode="user_entry",
)
def contribution_c_dollars(context):
    dollars_amt = fact(
        context,
        "contribution_c.dollars",
        type="whole_number",
        label="Contributions: C. (dollars)",
        description="Enter dollar amount Contribution C",
    )
    if dollars_amt is None:
        return no_value(
            evidence=[
                embedded("13."),
                embedded("Contributions:"),
                embedded("►c."),
            ]
        )
    return value(
        dollars_amt,
        evidence=[
            embedded("13."),
            embedded("Contributions:"),
            embedded("►c."),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_73",
    type="whole_number",
    mode="user_entry",
)
def contribution_c_cents(context):
    cents_amt = fact(
        context,
        "contribution_c.cents",
        type="whole_number",
        label="Contributions: C. (cents)",
        description="Enter cent amount Contribution C",
    )
    if cents_amt is None:
        return no_value(
            evidence=[
                embedded("13."),
                embedded("Contributions:"),
                embedded("►c."),
                embedded("."),
            ]
        )
    return value(
        cents_amt,
        evidence=[
            embedded("13."),
            embedded("Contributions:"),
            embedded("►c."),
            embedded("."),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_74",
    type="whole_number",
    mode="user_entry",
)
def contribution_d_dollars(context):
    dollars_amt = fact(
        context,
        "contribution_d.dollars",
        type="whole_number",
        label="Contributions: D. (dollars)",
        description="Enter dollar amount Contribution D",
    )
    if dollars_amt is None:
        return no_value(
            evidence=[
                embedded("13."),
                embedded("Contributions:"),
                embedded("►d."),
            ]
        )
    return value(
        dollars_amt,
        evidence=[
            embedded("13."),
            embedded("Contributions:"),
            embedded("►d."),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_75",
    type="whole_number",
    mode="user_entry",
)
def contribution_d_cents(context):
    cents_amt = fact(
        context,
        "contribution_d.cents",
        type="whole_number",
        label="Contributions: D. (cents)",
        description="Enter cent amount Contribution D",
    )
    if cents_amt is None:
        return no_value(
            evidence=[
                embedded("13."),
                embedded("Contributions:"),
                embedded("►d."),
                embedded("."),
            ]
        )
    return value(
        cents_amt,
        evidence=[
            embedded("13."),
            embedded("Contributions:"),
            embedded("►d."),
            embedded("."),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_76",
    type="whole_number",
    mode="user_entry",
)
def contribution_e_dollars(context):
    dollars_amt = fact(
        context,
        "contribution_e.dollars",
        type="whole_number",
        label="Contributions: E. (dollars)",
        description="Enter dollar amount Contribution E",
    )
    if dollars_amt is None:
        return no_value(
            evidence=[
                embedded("13."),
                embedded("Contributions:"),
                embedded("►e."),
            ]
        )
    return value(
        dollars_amt,
        evidence=[
            embedded("13."),
            embedded("Contributions:"),
            embedded("►e."),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_77",
    type="whole_number",
    mode="user_entry",
)
def contribution_e_cents(context):
    cents_amt = fact(
        context,
        "contribution_e.cents",
        type="whole_number",
        label="Contributions: E. (cents)",
        description="Enter cent amount Contribution E",
    )
    if cents_amt is None:
        return no_value(
            evidence=[
                embedded("13."),
                embedded("Contributions:"),
                embedded("►e."),
                embedded("."),
            ]
        )
    return value(
        cents_amt,
        evidence=[
            embedded("13."),
            embedded("Contributions:"),
            embedded("►e."),
            embedded("."),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_78",
    type="money",
    mode="user_entry",
)
def total_contributions_original(context):
    orig = fact(
        context,
        "total_contributions_original",
        type="money",
        label="Total contributions as originally reported or previously adjusted",
        description="Enter total contributions from Line 13 Column A",
    )
    if orig is None:
        return no_value(
            evidence=[
                embedded("Enter total contributions (See Instruction 8.) . . . . . 13."),
                embedded("A. As originally reported\nor as previously adjusted"),
            ]
        )
    return value(
        orig,
        evidence=[
            embedded("Enter total contributions (See Instruction 8.) . . . . . 13."),
            embedded("A. As originally reported\nor as previously adjusted"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_79",
    type="money",
    mode="calculated",
    provides="net_change_total_contributions",
)
def net_change_total_contributions(context):
    col_a = field(context, "md.source_documents.2025_form_505x.page_2.field_78", type="money")
    col_c = field(context, "md.source_documents.2025_form_505x.page_2.field_80", type="money")
    if col_a is None and col_c is None:
        return no_value(
            evidence=[
                embedded("Enter total contributions (See Instruction 8.)"),
                embedded("B. Net change –"),
                embedded("increase or (-) decrease"),
            ]
        )
    orig_val = field(context, "md.source_documents.2025_form_505x.page_2.field_78", type="money", blank="zero")
    corr_val = field(context, "md.source_documents.2025_form_505x.page_2.field_80", type="money", blank="zero")
    return value(
        corr_val - orig_val,
        evidence=[
            instruction(
                "md.source_documents.2025_form_505x.section_0017",
                "Enter\nthe total of your contributions in the appropriate columns.",
            ),
            embedded("Enter total contributions (See Instruction 8.)"),
            embedded("B. Net change –"),
            embedded("increase or (-) decrease"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_80",
    type="money",
    mode="calculated",
    provides="corrected_total_contributions",
)
def corrected_total_contributions(context):
    ad = field(context, "md.source_documents.2025_form_505x.page_2.field_68", type="whole_number")
    ac = field(context, "md.source_documents.2025_form_505x.page_2.field_69", type="whole_number")
    bd = field(context, "md.source_documents.2025_form_505x.page_2.field_70", type="whole_number")
    bc = field(context, "md.source_documents.2025_form_505x.page_2.field_71", type="whole_number")
    cd = field(context, "md.source_documents.2025_form_505x.page_2.field_72", type="whole_number")
    cc = field(context, "md.source_documents.2025_form_505x.page_2.field_73", type="whole_number")
    dd = field(context, "md.source_documents.2025_form_505x.page_2.field_74", type="whole_number")
    dc = field(context, "md.source_documents.2025_form_505x.page_2.field_75", type="whole_number")
    ed = field(context, "md.source_documents.2025_form_505x.page_2.field_76", type="whole_number")
    ec = field(context, "md.source_documents.2025_form_505x.page_2.field_77", type="whole_number")
    has_entry = (
        ad is not None
        or ac is not None
        or bd is not None
        or bc is not None
        or cd is not None
        or cc is not None
        or dd is not None
        or dc is not None
        or ed is not None
        or ec is not None
    )
    if not has_entry:
        col_a = field(context, "md.source_documents.2025_form_505x.page_2.field_78", type="money")
        if col_a is not None:
            return value(
                col_a,
                evidence=[
                    instruction(
                        "md.source_documents.2025_form_505x.section_0017",
                        "Enter\nthe total of your contributions in the appropriate columns.",
                    ),
                    embedded("Enter total contributions (See Instruction 8.) . . . . . 13."),
                    embedded("C. Corrected amount"),
                ],
            )
        return no_value(
            evidence=[
                embedded("Enter total contributions (See Instruction 8.) . . . . . 13."),
                embedded("C. Corrected amount"),
            ]
        )
    total = dollars(0)
    if ad is not None:
        total = total + dollars(ad)
    if ac is not None:
        total = total + cents(ac)
    if bd is not None:
        total = total + dollars(bd)
    if bc is not None:
        total = total + cents(bc)
    if cd is not None:
        total = total + dollars(cd)
    if cc is not None:
        total = total + cents(cc)
    if dd is not None:
        total = total + dollars(dd)
    if dc is not None:
        total = total + cents(dc)
    if ed is not None:
        total = total + dollars(ed)
    if ec is not None:
        total = total + cents(ec)
    return value(
        total,
        evidence=[
            instruction(
                "md.source_documents.2025_form_505x.section_0017",
                "Enter\nthe total of your contributions in the appropriate columns.",
            ),
            embedded("Enter total contributions (See Instruction 8.) . . . . . 13."),
            embedded("C. Corrected amount"),
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_81",
    type="money",
    mode="calculated",
    provides="original_total_maryland_tax_and_contributions",
)
def original_total_maryland_tax_and_contributions(context):
    line_12b_a = field(
        context, "md.source_documents.2025_form_505x.page_2.field_66", type="money"
    )
    line_13_a = field(
        context, "md.source_documents.2025_form_505x.page_2.field_78", type="money"
    )
    if line_12b_a is None and line_13_a is None:
        return no_value(
            evidence=[
                embedded("Total Maryland income tax and contribution (Add Lines"),
                embedded("12b and 13.). . . . . . . . . . . . . . . . . 14."),
                embedded("A. As originally reported\nor as previously adjusted"),
            ]
        )
    a12b = field(
        context,
        "md.source_documents.2025_form_505x.page_2.field_66",
        type="money",
        blank="zero",
    )
    a13 = field(
        context,
        "md.source_documents.2025_form_505x.page_2.field_78",
        type="money",
        blank="zero",
    )
    return value(
        a12b + a13,
        evidence=[
            embedded("Total Maryland income tax and contribution (Add Lines"),
            embedded("12b and 13.). . . . . . . . . . . . . . . . . 14."),
            embedded("A. As originally reported\nor as previously adjusted"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_82",
    type="money",
    mode="calculated",
    provides="net_change_total_maryland_tax_and_contributions",
)
def net_change_total_maryland_tax_and_contributions(context):
    line_12b_b = field(
        context, "md.source_documents.2025_form_505x.page_2.field_67", type="money"
    )
    line_13_b = field(
        context, "md.source_documents.2025_form_505x.page_2.field_79", type="money"
    )
    if line_12b_b is None and line_13_b is None:
        return no_value(
            evidence=[
                embedded("Total Maryland income tax and contribution (Add Lines"),
                embedded("12b and 13.). . . . . . . . . . . . . . . . . 14."),
                embedded("B. Net change –\nincrease or (-) decrease"),
            ]
        )
    b12b = field(
        context,
        "md.source_documents.2025_form_505x.page_2.field_67",
        type="money",
        blank="zero",
    )
    b13 = field(
        context,
        "md.source_documents.2025_form_505x.page_2.field_79",
        type="money",
        blank="zero",
    )
    return value(
        b12b + b13,
        evidence=[
            embedded("Total Maryland income tax and contribution (Add Lines"),
            embedded("12b and 13.). . . . . . . . . . . . . . . . . 14."),
            embedded("B. Net change –\nincrease or (-) decrease"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_83",
    type="money",
    mode="calculated",
    provides="corrected_total_maryland_tax_and_contributions",
)
def corrected_total_maryland_tax_and_contributions(context):
    line_12b_c = field(
        context, "md.source_documents.2025_form_505x.page_2.field_65", type="money"
    )
    line_13_c = field(
        context, "md.source_documents.2025_form_505x.page_2.field_80", type="money"
    )
    if line_12b_c is None and line_13_c is None:
        return no_value(
            evidence=[
                embedded("Total Maryland income tax and contribution (Add Lines"),
                embedded("12b and 13.). . . . . . . . . . . . . . . . . 14."),
                embedded("C. Corrected amount"),
            ]
        )
    c12b = field(
        context,
        "md.source_documents.2025_form_505x.page_2.field_65",
        type="money",
        blank="zero",
    )
    c13 = field(
        context,
        "md.source_documents.2025_form_505x.page_2.field_80",
        type="money",
        blank="zero",
    )
    return value(
        c12b + c13,
        evidence=[
            embedded("Total Maryland income tax and contribution (Add Lines"),
            embedded("12b and 13.). . . . . . . . . . . . . . . . . 14."),
            embedded("C. Corrected amount"),
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_84",
    type="money",
    mode="calculated",
    provides="corrected_total_maryland_tax_withheld",
)
def corrected_total_maryland_tax_withheld(context):
    col_a = field(
        context,
        "md.source_documents.2025_form_505x.page_2.field_85",
        type="money",
    )
    col_b = field(
        context,
        "md.source_documents.2025_form_505x.page_2.field_86",
        type="money",
    )
    if col_a is None and col_b is None:
        return no_value(
            evidence=[
                embedded("15."),
                embedded("Total Maryland tax withheld. . . . . . . . . . 15."),
                embedded("C. Corrected amount"),
            ]
        )
    orig = field(
        context,
        "md.source_documents.2025_form_505x.page_2.field_85",
        type="money",
        blank="zero",
    )
    change = field(
        context,
        "md.source_documents.2025_form_505x.page_2.field_86",
        type="money",
        blank="zero",
    )
    return value(
        orig + change,
        evidence=[
            embedded("15."),
            embedded("Total Maryland tax withheld. . . . . . . . . . 15."),
            embedded("C. Corrected amount"),
            instruction(
                "md.source_documents.2025_form_505x.section_0018",
                "Write your taxes paid and credits on Lines 15-19. Enter the\ncorrect amounts on Lines 15 through 19 and attach any\nadditional or corrected W-2 statements, photocopies of canceled\nchecks or money orders for estimated account payments not\ncredited on your original return.",
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_85",
    type="money",
    mode="user_entry",
)
def original_total_maryland_tax_withheld(context):
    amount = fact(
        context,
        "total_maryland_tax_withheld_original",
        type="money",
        label="15. Total Maryland tax withheld. - A. As originally reported or as previously adjusted",
        description="Total Maryland tax withheld as originally reported or as previously adjusted",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("15."),
                embedded("Total Maryland tax withheld. . . . . . . . . . 15."),
                embedded("A. As originally reported\nor as previously adjusted"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("15."),
            embedded("Total Maryland tax withheld. . . . . . . . . . 15."),
            embedded("A. As originally reported\nor as previously adjusted"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_86",
    type="money",
    mode="user_entry",
)
def net_change_total_maryland_tax_withheld(context):
    amount = fact(
        context,
        "total_maryland_tax_withheld_net_change",
        type="money",
        label="15. Total Maryland tax withheld. - B. Net change increase or (-) decrease",
        description="Net change increase or (-) decrease in total Maryland tax withheld",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("15."),
                embedded("Total Maryland tax withheld. . . . . . . . . . 15."),
                embedded("B. Net change –\nincrease or (-) decrease"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("15."),
            embedded("Total Maryland tax withheld. . . . . . . . . . 15."),
            embedded("B. Net change –\nincrease or (-) decrease"),
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_87",
    type="money",
    mode="user_entry",
)
def original_amount_withheld_form_mw506nrs(context):
    amount = fact(
        context,
        "amount_withheld_on_form_mw506nrs_original",
        type="money",
        label="16. Amount withheld on Form MW506NRS - A. As originally reported or as previously adjusted",
        description="Amount withheld on Form MW506NRS as originally reported or as previously adjusted",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("16."),
                embedded("Amount withheld on Form MW506NRS"),
                embedded("property – See Instruction 9.) . .. . . . . . . . . 16."),
                embedded("A. As originally reported\nor as previously adjusted"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("16."),
            embedded("Amount withheld on Form MW506NRS"),
            embedded("property – See Instruction 9.) . .. . . . . . . . . 16."),
            embedded("A. As originally reported\nor as previously adjusted"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_88",
    type="money",
    mode="user_entry",
)
def net_change_amount_withheld_form_mw506nrs(context):
    amount = fact(
        context,
        "amount_withheld_on_form_mw506nrs_net_change",
        type="money",
        label="16. Amount withheld on Form MW506NRS - B. Net change increase or (-) decrease",
        description="Net change increase or (-) decrease in amount withheld on Form MW506NRS",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("16."),
                embedded("Amount withheld on Form MW506NRS"),
                embedded("property – See Instruction 9.) . .. . . . . . . . . 16."),
                embedded("B. Net change –\nincrease or (-) decrease"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("16."),
            embedded("Amount withheld on Form MW506NRS"),
            embedded("property – See Instruction 9.) . .. . . . . . . . . 16."),
            embedded("B. Net change –\nincrease or (-) decrease"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_89",
    type="money",
    mode="calculated",
    provides="corrected_amount_withheld_form_mw506nrs",
)
def corrected_amount_withheld_form_mw506nrs(context):
    col_a = field(
        context,
        "md.source_documents.2025_form_505x.page_2.field_87",
        type="money",
    )
    col_b = field(
        context,
        "md.source_documents.2025_form_505x.page_2.field_88",
        type="money",
    )
    if col_a is None and col_b is None:
        return no_value(
            evidence=[
                embedded("16."),
                embedded("Amount withheld on Form MW506NRS"),
                embedded("property – See Instruction 9.) . .. . . . . . . . . 16."),
                embedded("C. Corrected amount"),
            ]
        )
    orig = field(
        context,
        "md.source_documents.2025_form_505x.page_2.field_87",
        type="money",
        blank="zero",
    )
    change = field(
        context,
        "md.source_documents.2025_form_505x.page_2.field_88",
        type="money",
        blank="zero",
    )
    return value(
        orig + change,
        evidence=[
            embedded("16."),
            embedded("Amount withheld on Form MW506NRS"),
            embedded("property – See Instruction 9.) . .. . . . . . . . . 16."),
            embedded("C. Corrected amount"),
            instruction(
                "md.source_documents.2025_form_505x.section_0018",
                "If you sold real property in Maryland while a nonresident,\nreport the income tax withheld from the proceeds of the transac-\ntion on Line 16. You must also attach a copy of your federal\nreturn, including all schedules, statements and attachments, a\ncopy of the HUD-1 Settlement Statement for the sale, and Form\nMW506NRS.",
            ),
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_90",
    type="money",
    mode="calculated",
    provides="corrected_estimated_tax_payments",
)
def corrected_estimated_tax_payments(context):
    col_a = field(
        context,
        "md.source_documents.2025_form_505x.page_2.field_91",
        type="money",
    )
    col_b = field(
        context,
        "md.source_documents.2025_form_505x.page_2.field_92",
        type="money",
    )
    if col_a is None and col_b is None:
        return no_value(
            evidence=[
                embedded("17."),
                embedded("2025 estimated tax payments, amount applied from 2024"),
                embedded("return, and payment made with an extension request..17."),
                embedded("C. Corrected amount"),
            ]
        )
    orig = field(
        context,
        "md.source_documents.2025_form_505x.page_2.field_91",
        type="money",
        blank="zero",
    )
    change = field(
        context,
        "md.source_documents.2025_form_505x.page_2.field_92",
        type="money",
        blank="zero",
    )
    return value(
        orig + change,
        evidence=[
            embedded("17."),
            embedded("2025 estimated tax payments, amount applied from 2024"),
            embedded("return, and payment made with an extension request..17."),
            embedded("C. Corrected amount"),
            instruction(
                "md.source_documents.2025_form_505x.section_0018",
                "Write your taxes paid and credits on Lines 15-19. Enter the\ncorrect amounts on Lines 15 through 19 and attach any\nadditional or corrected W-2 statements, photocopies of canceled\nchecks or money orders for estimated account payments not\ncredited on your original return.",
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_91",
    type="money",
    mode="user_entry",
)
def original_estimated_tax_payments(context):
    amount = fact(
        context,
        "estimated_tax_payments_original",
        type="money",
        label="17. 2025 estimated tax payments, amount applied from 2024 return, and payment made with an extension request.. - A. As originally reported or as previously adjusted",
        description="2025 estimated tax payments, amount applied from 2024 return, and payment made with an extension request as originally reported or as previously adjusted",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("17."),
                embedded("2025 estimated tax payments, amount applied from 2024"),
                embedded("return, and payment made with an extension request..17."),
                embedded("A. As originally reported\nor as previously adjusted"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("17."),
            embedded("2025 estimated tax payments, amount applied from 2024"),
            embedded("return, and payment made with an extension request..17."),
            embedded("A. As originally reported\nor as previously adjusted"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_92",
    type="money",
    mode="user_entry",
)
def net_change_estimated_tax_payments(context):
    amount = fact(
        context,
        "estimated_tax_payments_net_change",
        type="money",
        label="17. 2025 estimated tax payments, amount applied from 2024 return, and payment made with an extension request.. - B. Net change increase or (-) decrease",
        description="Net change increase or (-) decrease in 2025 estimated tax payments, amount applied from 2024 return, and payment made with an extension request",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("17."),
                embedded("2025 estimated tax payments, amount applied from 2024"),
                embedded("return, and payment made with an extension request..17."),
                embedded("B. Net change –\nincrease or (-) decrease"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("17."),
            embedded("2025 estimated tax payments, amount applied from 2024"),
            embedded("return, and payment made with an extension request..17."),
            embedded("B. Net change –\nincrease or (-) decrease"),
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_93",
    type="money",
    mode="calculated",
    provides="corrected_nonresident_tax_paid_by_pass_through_entities",
)
def corrected_nonresident_tax_paid_by_pass_through_entities(context):
    col_a = field(
        context,
        "md.source_documents.2025_form_505x.page_2.field_94",
        type="money",
    )
    col_b = field(
        context,
        "md.source_documents.2025_form_505x.page_2.field_95",
        type="money",
    )
    if col_a is None and col_b is None:
        return no_value(
            evidence=[
                embedded("18."),
                embedded("Nonresident tax paid by pass-through entities . . . . 18."),
                embedded("C. Corrected amount"),
            ]
        )
    orig = field(
        context,
        "md.source_documents.2025_form_505x.page_2.field_94",
        type="money",
        blank="zero",
    )
    change = field(
        context,
        "md.source_documents.2025_form_505x.page_2.field_95",
        type="money",
        blank="zero",
    )
    return value(
        orig + change,
        evidence=[
            embedded("18."),
            embedded("Nonresident tax paid by pass-through entities . . . . 18."),
            embedded("C. Corrected amount"),
            instruction(
                "md.source_documents.2025_form_505x.section_0018",
                "Write your taxes paid and credits on Lines 15-19. Enter the\ncorrect amounts on Lines 15 through 19 and attach any\nadditional or corrected W-2 statements, photocopies of canceled\nchecks or money orders for estimated account payments not\ncredited on your original return.",
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_94",
    type="money",
    mode="user_entry",
)
def original_nonresident_tax_paid_by_pass_through_entities(context):
    amount = fact(
        context,
        "nonresident_tax_paid_by_pass_through_entities_original",
        type="money",
        label="18. Nonresident tax paid by pass-through entities - A. As originally reported or as previously adjusted",
        description="Nonresident tax paid by pass-through entities as originally reported or as previously adjusted",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("18."),
                embedded("Nonresident tax paid by pass-through entities . . . . 18."),
                embedded("A. As originally reported\nor as previously adjusted"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("18."),
            embedded("Nonresident tax paid by pass-through entities . . . . 18."),
            embedded("A. As originally reported\nor as previously adjusted"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_2.field_95",
    type="money",
    mode="user_entry",
)
def net_change_nonresident_tax_paid_by_pass_through_entities(context):
    amount = fact(
        context,
        "nonresident_tax_paid_by_pass_through_entities_net_change",
        type="money",
        label="18. Nonresident tax paid by pass-through entities - B. Net change increase or (-) decrease",
        description="Net change increase or (-) decrease in nonresident tax paid by pass-through entities",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("18."),
                embedded("Nonresident tax paid by pass-through entities . . . . 18."),
                embedded("B. Net change –\nincrease or (-) decrease"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("18."),
            embedded("Nonresident tax paid by pass-through entities . . . . 18."),
            embedded("B. Net change –\nincrease or (-) decrease"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_3.field_1",
    type="text",
    mode="copied",
)
def page_3_taxpayer_last_name(context):
    name = fact(
        context,
        "taxpayer_last_name",
        type="text",
        label="Your Last Name",
        description="Primary taxpayer's last name",
    )
    if name is None:
        return no_value(evidence=[embedded("Name")])
    return value(name, evidence=[embedded("Name")])


@field_rule(
    target="md.source_documents.2025_form_505x.page_3.field_2",
    type="text",
    mode="copied",
)
def page_3_taxpayer_ssn(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your Social Security Number",
        description="Primary taxpayer's Social Security Number",
    )
    if ssn is None:
        return no_value(evidence=[embedded("SSN")])
    return value(ssn, evidence=[embedded("SSN")])

@field_rule(target='md.source_documents.2025_form_505x.page_3.field_3', type='money', mode='user_entry')
def original_refundable_income_tax_credits(context):
    amount = fact(context, 'refundable_income_tax_credits_original', type='money', label='19. Refundable income tax credits - A. As originally reported or as previously adjusted', description='Refundable income tax credits as originally reported or as previously adjusted')
    if amount is None:
        return no_value(evidence=[embedded('19.'), embedded('Refundable income tax credits'), embedded('(Attach Form 502CR and/or 502S.)'), embedded('A. As originally reported'), embedded('or as previously adjusted')])
    return value(amount, evidence=[embedded('19.'), embedded('Refundable income tax credits'), embedded('(Attach Form 502CR and/or 502S.)'), embedded('A. As originally reported'), embedded('or as previously adjusted')])

@field_rule(target='md.source_documents.2025_form_505x.page_3.field_4', type='money', mode='calculated', provides='net_change_refundable_income_tax_credits')
def net_change_refundable_income_tax_credits(context):
    col_a = field(context, 'md.source_documents.2025_form_505x.page_3.field_3', type='money')
    col_c = field(context, 'md.source_documents.2025_form_505x.page_3.field_5', type='money')
    ev = [embedded('19.'), embedded('Refundable income tax credits'), embedded('B. Net change –'), embedded('increase or (-) decrease')]
    if col_a is None and col_c is None:
        return no_value(evidence=[embedded('19.'), embedded('Refundable income tax credits'), embedded('B. Net change –'), embedded('increase or (-) decrease')])
    orig_val = field(context, 'md.source_documents.2025_form_505x.page_3.field_3', type='money', blank='zero')
    corr_val = field(context, 'md.source_documents.2025_form_505x.page_3.field_5', type='money', blank='zero')
    return value(corr_val - orig_val, evidence=[embedded('19.'), embedded('Refundable income tax credits'), embedded('B. Net change –'), embedded('increase or (-) decrease')])

@field_rule(target='md.source_documents.2025_form_505x.page_3.field_5', type='money', mode='copied')
def corrected_refundable_income_tax_credits(context):
    val = semantic_value(context, 'part_cc_total_refundable_credits', type='money')
    ev = [instruction('md.source_documents.2025_form_505x.section_0018', 'Refundable Income Tax Credits. Enter the total of your refund-\nable income tax credits on Line 19. Attach Form 502CR and/or 502S.'), embedded('19.'), embedded('Refundable income tax credits'), embedded('(Attach Form 502CR and/or 502S.)'), embedded('C. Corrected amount')]
    if val is None:
        return no_value(evidence=[instruction('md.source_documents.2025_form_505x.section_0018', 'Refundable Income Tax Credits. Enter the total of your refund-\nable income tax credits on Line 19. Attach Form 502CR and/or 502S.'), embedded('19.'), embedded('Refundable income tax credits'), embedded('(Attach Form 502CR and/or 502S.)'), embedded('C. Corrected amount')])
    return value(val, evidence=[instruction('md.source_documents.2025_form_505x.section_0018', 'Refundable Income Tax Credits. Enter the total of your refund-\nable income tax credits on Line 19. Attach Form 502CR and/or 502S.'), embedded('19.'), embedded('Refundable income tax credits'), embedded('(Attach Form 502CR and/or 502S.)'), embedded('C. Corrected amount')])

@field_rule(
    target="md.source_documents.2025_form_505x.page_3.field_6",
    type="money",
    mode="calculated",
    provides="original_total_payments_and_credits",
)
def original_total_payments_and_credits(context):
    line_15_a = field(context, "md.source_documents.2025_form_505x.page_2.field_85", type="money")
    line_16_a = field(context, "md.source_documents.2025_form_505x.page_2.field_87", type="money")
    line_17_a = field(context, "md.source_documents.2025_form_505x.page_2.field_91", type="money")
    line_18_a = field(context, "md.source_documents.2025_form_505x.page_2.field_94", type="money")
    line_19_a = field(context, "md.source_documents.2025_form_505x.page_3.field_3", type="money")
    if (
        line_15_a is None
        and line_16_a is None
        and line_17_a is None
        and line_18_a is None
        and line_19_a is None
    ):
        return no_value(
            evidence=[
                embedded("Total payments and credits (Add Lines 15"),
                embedded("through 19.)."),
                embedded("A. As originally reported"),
                embedded("or as previously adjusted"),
            ]
        )
    a15 = field(context, "md.source_documents.2025_form_505x.page_2.field_85", type="money", blank="zero")
    a16 = field(context, "md.source_documents.2025_form_505x.page_2.field_87", type="money", blank="zero")
    a17 = field(context, "md.source_documents.2025_form_505x.page_2.field_91", type="money", blank="zero")
    a18 = field(context, "md.source_documents.2025_form_505x.page_2.field_94", type="money", blank="zero")
    a19 = field(context, "md.source_documents.2025_form_505x.page_3.field_3", type="money", blank="zero")
    return value(
        a15 + a16 + a17 + a18 + a19,
        evidence=[
            embedded("Total payments and credits (Add Lines 15"),
            embedded("through 19.)."),
            embedded("A. As originally reported"),
            embedded("or as previously adjusted"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_3.field_7",
    type="money",
    mode="calculated",
    provides="net_change_total_payments_and_credits",
)
def net_change_total_payments_and_credits(context):
    line_15_b = field(context, "md.source_documents.2025_form_505x.page_2.field_86", type="money")
    line_16_b = field(context, "md.source_documents.2025_form_505x.page_2.field_88", type="money")
    line_17_b = field(context, "md.source_documents.2025_form_505x.page_2.field_92", type="money")
    line_18_b = field(context, "md.source_documents.2025_form_505x.page_2.field_95", type="money")
    line_19_b = field(context, "md.source_documents.2025_form_505x.page_3.field_4", type="money")
    if (
        line_15_b is None
        and line_16_b is None
        and line_17_b is None
        and line_18_b is None
        and line_19_b is None
    ):
        return no_value(
            evidence=[
                embedded("20."),
                embedded("Total payments and credits (Add Lines 15"),
                embedded("through 19.)."),
                embedded("B. Net change –"),
                embedded("increase or (-) decrease"),
            ]
        )
    b15 = field(context, "md.source_documents.2025_form_505x.page_2.field_86", type="money", blank="zero")
    b16 = field(context, "md.source_documents.2025_form_505x.page_2.field_88", type="money", blank="zero")
    b17 = field(context, "md.source_documents.2025_form_505x.page_2.field_92", type="money", blank="zero")
    b18 = field(context, "md.source_documents.2025_form_505x.page_2.field_95", type="money", blank="zero")
    b19 = field(context, "md.source_documents.2025_form_505x.page_3.field_4", type="money", blank="zero")
    return value(
        b15 + b16 + b17 + b18 + b19,
        evidence=[
            embedded("20."),
            embedded("Total payments and credits (Add Lines 15"),
            embedded("through 19.)."),
            embedded("B. Net change –"),
            embedded("increase or (-) decrease"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_3.field_8",
    type="money",
    mode="calculated",
    provides="corrected_total_payments_and_credits",
)
def corrected_total_payments_and_credits(context):
    line_15_c = field(context, "md.source_documents.2025_form_505x.page_2.field_84", type="money")
    line_16_c = field(context, "md.source_documents.2025_form_505x.page_2.field_89", type="money")
    line_17_c = field(context, "md.source_documents.2025_form_505x.page_2.field_90", type="money")
    line_18_c = field(context, "md.source_documents.2025_form_505x.page_2.field_93", type="money")
    line_19_c = field(context, "md.source_documents.2025_form_505x.page_3.field_5", type="money")
    if (
        line_15_c is None
        and line_16_c is None
        and line_17_c is None
        and line_18_c is None
        and line_19_c is None
    ):
        return no_value(
            evidence=[
                embedded("20."),
                embedded("Total payments and credits (Add Lines 15"),
                embedded("through 19.)."),
                embedded("C. Corrected amount"),
            ]
        )
    c15 = field(context, "md.source_documents.2025_form_505x.page_2.field_84", type="money", blank="zero")
    c16 = field(context, "md.source_documents.2025_form_505x.page_2.field_89", type="money", blank="zero")
    c17 = field(context, "md.source_documents.2025_form_505x.page_2.field_90", type="money", blank="zero")
    c18 = field(context, "md.source_documents.2025_form_505x.page_2.field_93", type="money", blank="zero")
    c19 = field(context, "md.source_documents.2025_form_505x.page_3.field_5", type="money", blank="zero")
    return value(
        c15 + c16 + c17 + c18 + c19,
        evidence=[
            embedded("20."),
            embedded("Total payments and credits (Add Lines 15"),
            embedded("through 19.)."),
            embedded("C. Corrected amount"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_3.field_9",
    type="money",
    mode="calculated",
    provides="corrected_balance_due",
)
def corrected_balance_due(context):
    line_14_c = field(context, "md.source_documents.2025_form_505x.page_2.field_83", type="money")
    line_20_c = field(context, "md.source_documents.2025_form_505x.page_3.field_8", type="money")
    if line_14_c is None and line_20_c is None:
        return no_value(
            evidence=[
                embedded("21."),
                embedded("Balance due (If Line 14 is more than Line 20, subtract Line 20 from Line 14.)."),
            ]
        )
    tax = field(context, "md.source_documents.2025_form_505x.page_2.field_83", type="money", blank="zero")
    payments = field(context, "md.source_documents.2025_form_505x.page_3.field_8", type="money", blank="zero")
    if tax > payments:
        return value(
            tax - payments,
            evidence=[
                embedded("21."),
                embedded("Balance due (If Line 14 is more than Line 20, subtract Line 20 from Line 14.)."),
                instruction(
                    "md.source_documents.2025_form_505x.section_0021",
                    "Calculate the balance due or overpayment by subtracting the\ntotal on Line 20 from the amount on Line 14 and enter the result\non either Line 21 or Line 22.",
                ),
            ],
        )
    return no_value(
        evidence=[
            embedded("21."),
            embedded("Balance due (If Line 14 is more than Line 20, subtract Line 20 from Line 14.)."),
            instruction(
                "md.source_documents.2025_form_505x.section_0021",
                "Calculate the balance due or overpayment by subtracting the\ntotal on Line 20 from the amount on Line 14 and enter the result\non either Line 21 or Line 22.",
            ),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_3.field_10",
    type="money",
    mode="calculated",
    provides="corrected_overpayment",
)
def corrected_overpayment(context):
    line_14_c = field(context, "md.source_documents.2025_form_505x.page_2.field_83", type="money")
    line_20_c = field(context, "md.source_documents.2025_form_505x.page_3.field_8", type="money")
    if line_14_c is None and line_20_c is None:
        return no_value(
            evidence=[
                embedded("22."),
                embedded("Overpayment (If Line 14 is less than Line 20, subtract Line 14 from Line 20.)."),
            ]
        )
    tax = field(context, "md.source_documents.2025_form_505x.page_2.field_83", type="money", blank="zero")
    payments = field(context, "md.source_documents.2025_form_505x.page_3.field_8", type="money", blank="zero")
    if tax < payments:
        return value(
            payments - tax,
            evidence=[
                embedded("22."),
                embedded("Overpayment (If Line 14 is less than Line 20, subtract Line 14 from Line 20.)."),
                instruction(
                    "md.source_documents.2025_form_505x.section_0021",
                    "Calculate the balance due or overpayment by subtracting the\ntotal on Line 20 from the amount on Line 14 and enter the result\non either Line 21 or Line 22.",
                ),
            ],
        )
    return no_value(
        evidence=[
            embedded("22."),
            embedded("Overpayment (If Line 14 is less than Line 20, subtract Line 14 from Line 20.)."),
            instruction(
                "md.source_documents.2025_form_505x.section_0021",
                "Calculate the balance due or overpayment by subtracting the\ntotal on Line 20 from the amount on Line 14 and enter the result\non either Line 21 or Line 22.",
            ),
        ]
    )

@field_rule(target='md.source_documents.2025_form_505x.page_3.field_11', type='money', mode='user_entry')
def tax_paid_with_original_return_and_additional_tax_paid(context):
    amount = fact(context, 'tax_paid_with_original_return_and_additional_tax_paid', type='money', label='23. Tax paid with original return, plus additional tax paid after it was filed', description='Tax paid with original return, plus additional tax paid after it was filed (Do not include any interest or penalty.)')
    if amount is None:
        return no_value(evidence=[embedded('23.'), embedded('Tax paid with original return, plus additional tax paid after it was filed'), embedded('(Do not include any interest or penalty.). . . . . . . . . . . . . . . . . . . . . . . . . . 23.')])
    return value(amount, evidence=[embedded('23.'), embedded('Tax paid with original return, plus additional tax paid after it was filed'), embedded('(Do not include any interest or penalty.). . . . . . . . . . . . . . . . . . . . . . . . . . 23.'), instruction('md.source_documents.2025_form_505x.section_0021', 'Enter the tax paid with the original return plus any additional tax\npaid after filing on Line 23 (do not enter interest or penalty paid)')])

@field_rule(target='md.source_documents.2025_form_505x.page_3.field_12', type='money', mode='user_entry')
def prior_overpayment(context):
    amount = fact(context, 'prior_overpayment', type='money', label='24. Prior overpayment (Total all refunds previously issued.)', description='Prior overpayment (Total all refunds previously issued.)')
    if amount is None:
        return no_value(evidence=[embedded('24.'), embedded('Prior overpayment (Total all refunds previously issued.) . . . . . . . . . . . . . . . . . . . . 24.')])
    return value(amount, evidence=[embedded('24.'), embedded('Prior overpayment (Total all refunds previously issued.) . . . . . . . . . . . . . . . . . . . . 24.'), instruction('md.source_documents.2025_form_505x.section_0021', 'enter the overpayment from your original return plus any\nadditional overpayments from prior amendments or adjustments\non Line 24.')])

@field_rule(target='md.source_documents.2025_form_505x.page_3.field_13', type='money', mode='calculated', provides='amended_refund_amount')
def amended_refund_amount(context):
    l21 = field(context, 'md.source_documents.2025_form_505x.page_3.field_9', type='money')
    l22 = field(context, 'md.source_documents.2025_form_505x.page_3.field_10', type='money')
    l23 = field(context, 'md.source_documents.2025_form_505x.page_3.field_11', type='money')
    l24 = field(context, 'md.source_documents.2025_form_505x.page_3.field_12', type='money')
    ev = [embedded('25.'), embedded('REFUND (If Line 21 is less than Line 23, subtract Line 21 from Line 23) (If Line 24 is less than'), embedded('Line 22, subtract Line 24 from Line 22.) (Add Line 22 to Line 23.) (See Instruction 10.). . . . REFUND ► 25.'), instruction('md.source_documents.2025_form_505x.section_0021', 'and Line 21 is less than Line 23, you are due a refund. Enter\nthe difference on Line 25.')]
    if l21 is None and l22 is None and (l23 is None) and (l24 is None):
        return no_value(evidence=[embedded('25.'), embedded('REFUND (If Line 21 is less than Line 23, subtract Line 21 from Line 23) (If Line 24 is less than'), embedded('Line 22, subtract Line 24 from Line 22.) (Add Line 22 to Line 23.) (See Instruction 10.). . . . REFUND ► 25.'), instruction('md.source_documents.2025_form_505x.section_0021', 'and Line 21 is less than Line 23, you are due a refund. Enter\nthe difference on Line 25.')])
    v21 = field(context, 'md.source_documents.2025_form_505x.page_3.field_9', type='money', blank='zero')
    v22 = field(context, 'md.source_documents.2025_form_505x.page_3.field_10', type='money', blank='zero')
    v23 = field(context, 'md.source_documents.2025_form_505x.page_3.field_11', type='money', blank='zero')
    v24 = field(context, 'md.source_documents.2025_form_505x.page_3.field_12', type='money', blank='zero')
    refund = v22 + v23 - (v21 + v24)
    if refund > dollars(0):
        return value(refund, evidence=[embedded('25.'), embedded('REFUND (If Line 21 is less than Line 23, subtract Line 21 from Line 23) (If Line 24 is less than'), embedded('Line 22, subtract Line 24 from Line 22.) (Add Line 22 to Line 23.) (See Instruction 10.). . . . REFUND ► 25.'), instruction('md.source_documents.2025_form_505x.section_0021', 'and Line 21 is less than Line 23, you are due a refund. Enter\nthe difference on Line 25.')])
    return no_value(evidence=[embedded('25.'), embedded('REFUND (If Line 21 is less than Line 23, subtract Line 21 from Line 23) (If Line 24 is less than'), embedded('Line 22, subtract Line 24 from Line 22.) (Add Line 22 to Line 23.) (See Instruction 10.). . . . REFUND ► 25.'), instruction('md.source_documents.2025_form_505x.section_0021', 'and Line 21 is less than Line 23, you are due a refund. Enter\nthe difference on Line 25.')])

@field_rule(target='md.source_documents.2025_form_505x.page_3.field_14', type='money', mode='calculated', provides='balance_due_after_adjustments')
def balance_due_after_adjustments(context):
    l21 = field(context, 'md.source_documents.2025_form_505x.page_3.field_9', type='money')
    l22 = field(context, 'md.source_documents.2025_form_505x.page_3.field_10', type='money')
    l23 = field(context, 'md.source_documents.2025_form_505x.page_3.field_11', type='money')
    l24 = field(context, 'md.source_documents.2025_form_505x.page_3.field_12', type='money')
    ev = [embedded('26.'), embedded('Line 24.) (If Line 22 is less than Line 24, subtract Line 22 from Line 24.) (See Instruction 10.). . . . . . 26.'), instruction('md.source_documents.2025_form_505x.section_0021', 'and Line 21 is more than Line 23, you owe additional tax.\nEnter the difference on Line 26 and compute the interest due\nusing the interest rates in Instruction 11.')]
    if l21 is None and l22 is None and (l23 is None) and (l24 is None):
        return no_value(evidence=[embedded('26.'), embedded('Line 24.) (If Line 22 is less than Line 24, subtract Line 22 from Line 24.) (See Instruction 10.). . . . . . 26.'), instruction('md.source_documents.2025_form_505x.section_0021', 'and Line 21 is more than Line 23, you owe additional tax.\nEnter the difference on Line 26 and compute the interest due\nusing the interest rates in Instruction 11.')])
    v21 = field(context, 'md.source_documents.2025_form_505x.page_3.field_9', type='money', blank='zero')
    v22 = field(context, 'md.source_documents.2025_form_505x.page_3.field_10', type='money', blank='zero')
    v23 = field(context, 'md.source_documents.2025_form_505x.page_3.field_11', type='money', blank='zero')
    v24 = field(context, 'md.source_documents.2025_form_505x.page_3.field_12', type='money', blank='zero')
    balance_due = v21 + v24 - (v22 + v23)
    if balance_due > dollars(0):
        return value(balance_due, evidence=[embedded('26.'), embedded('Line 24.) (If Line 22 is less than Line 24, subtract Line 22 from Line 24.) (See Instruction 10.). . . . . . 26.'), instruction('md.source_documents.2025_form_505x.section_0021', 'and Line 21 is more than Line 23, you owe additional tax.\nEnter the difference on Line 26 and compute the interest due\nusing the interest rates in Instruction 11.')])
    return no_value(evidence=[embedded('26.'), embedded('Line 24.) (If Line 22 is less than Line 24, subtract Line 22 from Line 24.) (See Instruction 10.). . . . . . 26.'), instruction('md.source_documents.2025_form_505x.section_0021', 'and Line 21 is more than Line 23, you owe additional tax.\nEnter the difference on Line 26 and compute the interest due\nusing the interest rates in Instruction 11.')])

@field_rule(target='md.source_documents.2025_form_505x.page_3.field_15', type='money', mode='calculated', provides='interest_and_penalties')
def interest_and_penalties(context):
    up_interest = semantic_value(context, 'md.form502up.total_interest', type='money')
    ev = [embedded('27.'), embedded('Interest and/or penalty charges on tax due and/or from Form 502UP (See Instruction 11.). . . . . . . ►27.'), instruction('md.source_documents.2025_form_505x.section_0022', 'Complete and attach it to your amended\nreturn. Enter any interest due on Line 27 of Form 505X.')]
    if up_interest is None:
        return no_value(evidence=[embedded('27.'), embedded('Interest and/or penalty charges on tax due and/or from Form 502UP (See Instruction 11.). . . . . . . ►27.'), instruction('md.source_documents.2025_form_505x.section_0022', 'Complete and attach it to your amended\nreturn. Enter any interest due on Line 27 of Form 505X.')])
    return value(up_interest, evidence=[embedded('27.'), embedded('Interest and/or penalty charges on tax due and/or from Form 502UP (See Instruction 11.). . . . . . . ►27.'), instruction('md.source_documents.2025_form_505x.section_0022', 'Complete and attach it to your amended\nreturn. Enter any interest due on Line 27 of Form 505X.')])

@field_rule(target='md.source_documents.2025_form_505x.page_3.field_16', type='money', mode='calculated', provides='nonresident_amended_total_amount_due')
def nonresident_amended_total_amount_due(context):
    line_26 = field(context, 'md.source_documents.2025_form_505x.page_3.field_14', type='money')
    line_27 = field(context, 'md.source_documents.2025_form_505x.page_3.field_15', type='money')
    ev = [embedded('28.'), embedded('TOTAL\u2008AMOUNT\u2008DUE\u2008(Add Line 26 and Line 27.). . . . . . . . PAY IN FULL WITH THIS RETURN ► 28.')]
    if line_26 is None and line_27 is None:
        return no_value(evidence=[embedded('28.'), embedded('TOTAL\u2008AMOUNT\u2008DUE\u2008(Add Line 26 and Line 27.). . . . . . . . PAY IN FULL WITH THIS RETURN ► 28.')])
    due_26 = field(context, 'md.source_documents.2025_form_505x.page_3.field_14', type='money', blank='zero')
    due_27 = field(context, 'md.source_documents.2025_form_505x.page_3.field_15', type='money', blank='zero')
    return value(due_26 + due_27, evidence=[embedded('28.'), embedded('TOTAL\u2008AMOUNT\u2008DUE\u2008(Add Line 26 and Line 27.). . . . . . . . PAY IN FULL WITH THIS RETURN ► 28.')])

@field_rule(target='md.source_documents.2025_form_505x.page_3.field_17', type='boolean', mode='user_entry')
def no_changes_to_original_maryland_return_income(context):
    no_changes = fact(context, 'no_changes_to_original_maryland_return_income', type='boolean', label='No changes to original Maryland return income', description='Check here if there are no changes to the amounts claimed on your original Maryland return')
    ev = [embedded('I. INCOME AND ADJUSTMENTS TO INCOME: You must complete the following using the amounts from your federal income tax return'), embedded('including any supporting schedules. If there are no changes to the amounts claimed on your original Maryland return, check here'), embedded('and')]
    if no_changes is None:
        return no_value(evidence=[embedded('I. INCOME AND ADJUSTMENTS TO INCOME: You must complete the following using the amounts from your federal income tax return'), embedded('including any supporting schedules. If there are no changes to the amounts claimed on your original Maryland return, check here'), embedded('and')])
    return value(no_changes, evidence=[embedded('I. INCOME AND ADJUSTMENTS TO INCOME: You must complete the following using the amounts from your federal income tax return'), embedded('including any supporting schedules. If there are no changes to the amounts claimed on your original Maryland return, check here'), embedded('and')])

@field_rule(target='md.source_documents.2025_form_505x.page_3.field_18', type='money', mode='user_entry')
def corrected_maryland_wages_salaries_tips(context):
    amount = fact(context, 'corrected_maryland_wages_salaries_tips', type='money', label='Corrected Maryland wages, salaries, tips, etc.', description='Wages, salaries, tips, etc. Maryland income or loss as corrected')
    ev = [embedded('1.'), embedded('Wages, salaries, tips, etc. . . . . . . . . . . . . 1.'), embedded('B. Maryland income'), embedded('or loss ( - ) as corrected'), instruction('md.source_documents.2025_form_505x.section_0011', 'Enter the amount of your Maryland\nincome (or loss) as corrected in Column B.')]
    if amount is None:
        return no_value(evidence=[embedded('1.'), embedded('Wages, salaries, tips, etc. . . . . . . . . . . . . 1.'), embedded('B. Maryland income'), embedded('or loss ( - ) as corrected'), instruction('md.source_documents.2025_form_505x.section_0011', 'Enter the amount of your Maryland\nincome (or loss) as corrected in Column B.')])
    return value(amount, evidence=[embedded('1.'), embedded('Wages, salaries, tips, etc. . . . . . . . . . . . . 1.'), embedded('B. Maryland income'), embedded('or loss ( - ) as corrected'), instruction('md.source_documents.2025_form_505x.section_0011', 'Enter the amount of your Maryland\nincome (or loss) as corrected in Column B.')])

@field_rule(target='md.source_documents.2025_form_505x.page_3.field_19', type='money', mode='user_entry')
def corrected_federal_wages_salaries_tips(context):
    amount = fact(context, 'corrected_federal_wages_salaries_tips', type='money', label='Corrected federal wages, salaries, tips, etc.', description='Wages, salaries, tips, etc. federal income or loss as corrected')
    ev = [embedded('1.'), embedded('Wages, salaries, tips, etc. . . . . . . . . . . . . 1.'), embedded('A. Federal income'), embedded('or loss ( - ) as corrected'), instruction('md.source_documents.2025_form_505x.section_0011', 'Enter the amount of income (or loss) from your federal return as\ncorrected in Column A.')]
    if amount is None:
        return no_value(evidence=[embedded('1.'), embedded('Wages, salaries, tips, etc. . . . . . . . . . . . . 1.'), embedded('A. Federal income'), embedded('or loss ( - ) as corrected'), instruction('md.source_documents.2025_form_505x.section_0011', 'Enter the amount of income (or loss) from your federal return as\ncorrected in Column A.')])
    return value(amount, evidence=[embedded('1.'), embedded('Wages, salaries, tips, etc. . . . . . . . . . . . . 1.'), embedded('A. Federal income'), embedded('or loss ( - ) as corrected'), instruction('md.source_documents.2025_form_505x.section_0011', 'Enter the amount of income (or loss) from your federal return as\ncorrected in Column A.')])

@field_rule(target='md.source_documents.2025_form_505x.page_3.field_20', type='money', mode='user_entry')
def corrected_non_maryland_wages_salaries_tips(context):
    amount = fact(context, 'corrected_non_maryland_wages_salaries_tips', type='money', label='Corrected non-Maryland wages, salaries, tips, etc.', description='Wages, salaries, tips, etc. non-Maryland income or loss as corrected')
    ev = [embedded('1.'), embedded('Wages, salaries, tips, etc. . . . . . . . . . . . . 1.'), embedded('C. Non-Maryland income'), embedded('or loss ( - ) as corrected'), instruction('md.source_documents.2025_form_505x.section_0011', 'Enter the amount of\nyour non-Maryland income (or loss) as corrected in Column C.')]
    if amount is None:
        return no_value(evidence=[embedded('1.'), embedded('Wages, salaries, tips, etc. . . . . . . . . . . . . 1.'), embedded('C. Non-Maryland income'), embedded('or loss ( - ) as corrected'), instruction('md.source_documents.2025_form_505x.section_0011', 'Enter the amount of\nyour non-Maryland income (or loss) as corrected in Column C.')])
    return value(amount, evidence=[embedded('1.'), embedded('Wages, salaries, tips, etc. . . . . . . . . . . . . 1.'), embedded('C. Non-Maryland income'), embedded('or loss ( - ) as corrected'), instruction('md.source_documents.2025_form_505x.section_0011', 'Enter the amount of\nyour non-Maryland income (or loss) as corrected in Column C.')])

@field_rule(target='md.source_documents.2025_form_505x.page_3.field_21', type='money', mode='user_entry')
def corrected_federal_taxable_interest_income(context):
    amount = fact(context, 'corrected_federal_taxable_interest_income', type='money', label='Corrected federal taxable interest income', description='Taxable interest income federal income or loss as corrected')
    ev = [embedded('2.'), embedded('Taxable interest income. . . . . . . . . . . . . 2.'), embedded('A. Federal income'), embedded('or loss ( - ) as corrected'), instruction('md.source_documents.2025_form_505x.section_0011', 'Enter the amount of income (or loss) from your federal return as\ncorrected in Column A.')]
    if amount is None:
        return no_value(evidence=[embedded('2.'), embedded('Taxable interest income. . . . . . . . . . . . . 2.'), embedded('A. Federal income'), embedded('or loss ( - ) as corrected'), instruction('md.source_documents.2025_form_505x.section_0011', 'Enter the amount of income (or loss) from your federal return as\ncorrected in Column A.')])
    return value(amount, evidence=[embedded('2.'), embedded('Taxable interest income. . . . . . . . . . . . . 2.'), embedded('A. Federal income'), embedded('or loss ( - ) as corrected'), instruction('md.source_documents.2025_form_505x.section_0011', 'Enter the amount of income (or loss) from your federal return as\ncorrected in Column A.')])

@field_rule(target='md.source_documents.2025_form_505x.page_3.field_22', type='money', mode='user_entry')
def corrected_maryland_taxable_interest_income(context):
    amount = fact(context, 'corrected_maryland_taxable_interest_income', type='money', label='Corrected Maryland taxable interest income', description='Taxable interest income Maryland income or loss as corrected')
    ev = [embedded('2.'), embedded('Taxable interest income. . . . . . . . . . . . . 2.'), embedded('B. Maryland income'), embedded('or loss ( - ) as corrected'), instruction('md.source_documents.2025_form_505x.section_0011', 'Enter the amount of your Maryland\nincome (or loss) as corrected in Column B.')]
    if amount is None:
        return no_value(evidence=[embedded('2.'), embedded('Taxable interest income. . . . . . . . . . . . . 2.'), embedded('B. Maryland income'), embedded('or loss ( - ) as corrected'), instruction('md.source_documents.2025_form_505x.section_0011', 'Enter the amount of your Maryland\nincome (or loss) as corrected in Column B.')])
    return value(amount, evidence=[embedded('2.'), embedded('Taxable interest income. . . . . . . . . . . . . 2.'), embedded('B. Maryland income'), embedded('or loss ( - ) as corrected'), instruction('md.source_documents.2025_form_505x.section_0011', 'Enter the amount of your Maryland\nincome (or loss) as corrected in Column B.')])

@field_rule(target='md.source_documents.2025_form_505x.page_3.field_23', type='money', mode='user_entry')
def corrected_non_maryland_taxable_interest_income(context):
    amount = fact(context, 'corrected_non_maryland_taxable_interest_income', type='money', label='Corrected non-Maryland taxable interest income', description='Taxable interest income non-Maryland income or loss as corrected')
    ev = [embedded('2.'), embedded('Taxable interest income. . . . . . . . . . . . . 2.'), embedded('C. Non-Maryland income'), embedded('or loss ( - ) as corrected'), instruction('md.source_documents.2025_form_505x.section_0011', 'Enter the amount of\nyour non-Maryland income (or loss) as corrected in Column C.')]
    if amount is None:
        return no_value(evidence=[embedded('2.'), embedded('Taxable interest income. . . . . . . . . . . . . 2.'), embedded('C. Non-Maryland income'), embedded('or loss ( - ) as corrected'), instruction('md.source_documents.2025_form_505x.section_0011', 'Enter the amount of\nyour non-Maryland income (or loss) as corrected in Column C.')])
    return value(amount, evidence=[embedded('2.'), embedded('Taxable interest income. . . . . . . . . . . . . 2.'), embedded('C. Non-Maryland income'), embedded('or loss ( - ) as corrected'), instruction('md.source_documents.2025_form_505x.section_0011', 'Enter the amount of\nyour non-Maryland income (or loss) as corrected in Column C.')])

@field_rule(target='md.source_documents.2025_form_505x.page_3.field_24', type='money', mode='user_entry')
def corrected_federal_dividend_income(context):
    amount = fact(context, 'corrected_federal_dividend_income', type='money', label='Corrected federal dividend income', description='Dividend income federal income or loss as corrected')
    ev = [embedded('3.'), embedded('Dividend income'), embedded('A. Federal income'), embedded('or loss ( - ) as corrected'), instruction('md.source_documents.2025_form_505x.section_0011', 'Enter the amount of income (or loss) from your federal return as\ncorrected in Column A.')]
    if amount is None:
        return no_value(evidence=[embedded('3.'), embedded('Dividend income'), embedded('A. Federal income'), embedded('or loss ( - ) as corrected'), instruction('md.source_documents.2025_form_505x.section_0011', 'Enter the amount of income (or loss) from your federal return as\ncorrected in Column A.')])
    return value(amount, evidence=[embedded('3.'), embedded('Dividend income'), embedded('A. Federal income'), embedded('or loss ( - ) as corrected'), instruction('md.source_documents.2025_form_505x.section_0011', 'Enter the amount of income (or loss) from your federal return as\ncorrected in Column A.')])

@field_rule(target='md.source_documents.2025_form_505x.page_3.field_25', type='money', mode='user_entry')
def corrected_maryland_dividend_income(context):
    amount = fact(context, 'corrected_maryland_dividend_income', type='money', label='Corrected Maryland dividend income', description='Dividend income Maryland income or loss as corrected')
    ev = [embedded('3.'), embedded('Dividend income'), embedded('B. Maryland income'), embedded('or loss ( - ) as corrected'), instruction('md.source_documents.2025_form_505x.section_0011', 'Enter the amount of your Maryland\nincome (or loss) as corrected in Column B.')]
    if amount is None:
        return no_value(evidence=[embedded('3.'), embedded('Dividend income'), embedded('B. Maryland income'), embedded('or loss ( - ) as corrected'), instruction('md.source_documents.2025_form_505x.section_0011', 'Enter the amount of your Maryland\nincome (or loss) as corrected in Column B.')])
    return value(amount, evidence=[embedded('3.'), embedded('Dividend income'), embedded('B. Maryland income'), embedded('or loss ( - ) as corrected'), instruction('md.source_documents.2025_form_505x.section_0011', 'Enter the amount of your Maryland\nincome (or loss) as corrected in Column B.')])

@field_rule(target='md.source_documents.2025_form_505x.page_3.field_26', type='money', mode='user_entry')
def corrected_non_maryland_dividend_income(context):
    amount = fact(context, 'corrected_non_maryland_dividend_income', type='money', label='Corrected non-Maryland dividend income', description='Dividend income non-Maryland income or loss as corrected')
    ev = [embedded('3.'), embedded('Dividend income'), embedded('C. Non-Maryland income'), embedded('or loss ( - ) as corrected'), instruction('md.source_documents.2025_form_505x.section_0011', 'Enter the amount of\nyour non-Maryland income (or loss) as corrected in Column C.')]
    if amount is None:
        return no_value(evidence=[embedded('3.'), embedded('Dividend income'), embedded('C. Non-Maryland income'), embedded('or loss ( - ) as corrected'), instruction('md.source_documents.2025_form_505x.section_0011', 'Enter the amount of\nyour non-Maryland income (or loss) as corrected in Column C.')])
    return value(amount, evidence=[embedded('3.'), embedded('Dividend income'), embedded('C. Non-Maryland income'), embedded('or loss ( - ) as corrected'), instruction('md.source_documents.2025_form_505x.section_0011', 'Enter the amount of\nyour non-Maryland income (or loss) as corrected in Column C.')])

@field_rule(target='md.source_documents.2025_form_505x.page_3.field_27', type='money', mode='user_entry')
def corrected_federal_taxable_refunds_credits_offsets(context):
    amount = fact(context, 'corrected_federal_taxable_refunds_credits_offsets', type='money', label='Corrected federal taxable refunds, credits or offsets of state and local income taxes', description='Taxable refunds, credits or offsets of state and local income taxes federal income or loss as corrected')
    ev = [embedded('4.'), embedded('Taxable refunds, credits or offsets of state and local'), embedded('income taxes.'), embedded('A. Federal income'), embedded('or loss ( - ) as corrected'), instruction('md.source_documents.2025_form_505x.section_0011', 'Enter the amount of income (or loss) from your federal return as\ncorrected in Column A.')]
    if amount is None:
        return no_value(evidence=[embedded('4.'), embedded('Taxable refunds, credits or offsets of state and local'), embedded('income taxes.'), embedded('A. Federal income'), embedded('or loss ( - ) as corrected'), instruction('md.source_documents.2025_form_505x.section_0011', 'Enter the amount of income (or loss) from your federal return as\ncorrected in Column A.')])
    return value(amount, evidence=[embedded('4.'), embedded('Taxable refunds, credits or offsets of state and local'), embedded('income taxes.'), embedded('A. Federal income'), embedded('or loss ( - ) as corrected'), instruction('md.source_documents.2025_form_505x.section_0011', 'Enter the amount of income (or loss) from your federal return as\ncorrected in Column A.')])

@field_rule(target='md.source_documents.2025_form_505x.page_3.field_28', type='money', mode='user_entry')
def corrected_maryland_taxable_refunds_credits_offsets(context):
    amount = fact(context, 'corrected_maryland_taxable_refunds_credits_offsets', type='money', label='Corrected Maryland taxable refunds, credits or offsets of state and local income taxes', description='Taxable refunds, credits or offsets of state and local income taxes Maryland income or loss as corrected')
    ev = [embedded('4.'), embedded('Taxable refunds, credits or offsets of state and local'), embedded('income taxes.'), embedded('B. Maryland income'), embedded('or loss ( - ) as corrected'), instruction('md.source_documents.2025_form_505x.section_0011', 'Enter the amount of your Maryland\nincome (or loss) as corrected in Column B.')]
    if amount is None:
        return no_value(evidence=[embedded('4.'), embedded('Taxable refunds, credits or offsets of state and local'), embedded('income taxes.'), embedded('B. Maryland income'), embedded('or loss ( - ) as corrected'), instruction('md.source_documents.2025_form_505x.section_0011', 'Enter the amount of your Maryland\nincome (or loss) as corrected in Column B.')])
    return value(amount, evidence=[embedded('4.'), embedded('Taxable refunds, credits or offsets of state and local'), embedded('income taxes.'), embedded('B. Maryland income'), embedded('or loss ( - ) as corrected'), instruction('md.source_documents.2025_form_505x.section_0011', 'Enter the amount of your Maryland\nincome (or loss) as corrected in Column B.')])

@field_rule(target='md.source_documents.2025_form_505x.page_3.field_29', type='money', mode='user_entry')
def corrected_non_maryland_taxable_refunds_credits_offsets(context):
    amount = fact(context, 'corrected_non_maryland_taxable_refunds_credits_offsets', type='money', label='Corrected non-Maryland taxable refunds, credits or offsets of state and local income taxes', description='Taxable refunds, credits or offsets of state and local income taxes non-Maryland income or loss as corrected')
    ev = [embedded('4.'), embedded('Taxable refunds, credits or offsets of state and local'), embedded('income taxes.'), embedded('C. Non-Maryland income'), embedded('or loss ( - ) as corrected'), instruction('md.source_documents.2025_form_505x.section_0011', 'Enter the amount of\nyour non-Maryland income (or loss) as corrected in Column C.')]
    if amount is None:
        return no_value(evidence=[embedded('4.'), embedded('Taxable refunds, credits or offsets of state and local'), embedded('income taxes.'), embedded('C. Non-Maryland income'), embedded('or loss ( - ) as corrected'), instruction('md.source_documents.2025_form_505x.section_0011', 'Enter the amount of\nyour non-Maryland income (or loss) as corrected in Column C.')])
    return value(amount, evidence=[embedded('4.'), embedded('Taxable refunds, credits or offsets of state and local'), embedded('income taxes.'), embedded('C. Non-Maryland income'), embedded('or loss ( - ) as corrected'), instruction('md.source_documents.2025_form_505x.section_0011', 'Enter the amount of\nyour non-Maryland income (or loss) as corrected in Column C.')])

@field_rule(target='md.source_documents.2025_form_505x.page_3.field_30', type='money', mode='user_entry')
def corrected_maryland_alimony_received(context):
    amount = fact(context, 'corrected_maryland_alimony_received', type='money', label='Corrected Maryland alimony received', description='Alimony received Maryland income or loss as corrected')
    evidence = [embedded('5.'), embedded('Alimony received.'), embedded('B. Maryland income'), embedded('or loss ( - ) as corrected'), instruction('md.source_documents.2025_form_505x.section_0011', 'Enter the amount of your Maryland\nincome (or loss) as corrected in Column B.')]
    if amount is None:
        return no_value(evidence=[embedded('5.'), embedded('Alimony received.'), embedded('B. Maryland income'), embedded('or loss ( - ) as corrected'), instruction('md.source_documents.2025_form_505x.section_0011', 'Enter the amount of your Maryland\nincome (or loss) as corrected in Column B.')])
    return value(amount, evidence=[embedded('5.'), embedded('Alimony received.'), embedded('B. Maryland income'), embedded('or loss ( - ) as corrected'), instruction('md.source_documents.2025_form_505x.section_0011', 'Enter the amount of your Maryland\nincome (or loss) as corrected in Column B.')])

@field_rule(target='md.source_documents.2025_form_505x.page_3.field_31', type='money', mode='user_entry')
def corrected_federal_alimony_received(context):
    amount = fact(context, 'corrected_federal_alimony_received', type='money', label='Corrected federal alimony received', description='Alimony received federal income or loss as corrected')
    evidence = [embedded('5.'), embedded('Alimony received.'), embedded('A. Federal income'), embedded('or loss ( - ) as corrected'), instruction('md.source_documents.2025_form_505x.section_0011', 'Enter the amount of income (or loss) from your federal return as\ncorrected in Column A.')]
    if amount is None:
        return no_value(evidence=[embedded('5.'), embedded('Alimony received.'), embedded('A. Federal income'), embedded('or loss ( - ) as corrected'), instruction('md.source_documents.2025_form_505x.section_0011', 'Enter the amount of income (or loss) from your federal return as\ncorrected in Column A.')])
    return value(amount, evidence=[embedded('5.'), embedded('Alimony received.'), embedded('A. Federal income'), embedded('or loss ( - ) as corrected'), instruction('md.source_documents.2025_form_505x.section_0011', 'Enter the amount of income (or loss) from your federal return as\ncorrected in Column A.')])

@field_rule(target='md.source_documents.2025_form_505x.page_3.field_32', type='money', mode='user_entry')
def corrected_non_maryland_alimony_received(context):
    amount = fact(context, 'corrected_non_maryland_alimony_received', type='money', label='Corrected non-Maryland alimony received', description='Alimony received non-Maryland income or loss as corrected')
    evidence = [embedded('5.'), embedded('Alimony received.'), embedded('C. Non-Maryland income'), embedded('or loss ( - ) as corrected'), instruction('md.source_documents.2025_form_505x.section_0011', 'Enter the amount of\nyour non-Maryland income (or loss) as corrected in Column C.')]
    if amount is None:
        return no_value(evidence=[embedded('5.'), embedded('Alimony received.'), embedded('C. Non-Maryland income'), embedded('or loss ( - ) as corrected'), instruction('md.source_documents.2025_form_505x.section_0011', 'Enter the amount of\nyour non-Maryland income (or loss) as corrected in Column C.')])
    return value(amount, evidence=[embedded('5.'), embedded('Alimony received.'), embedded('C. Non-Maryland income'), embedded('or loss ( - ) as corrected'), instruction('md.source_documents.2025_form_505x.section_0011', 'Enter the amount of\nyour non-Maryland income (or loss) as corrected in Column C.')])

@field_rule(target='md.source_documents.2025_form_505x.page_3.field_33', type='money', mode='user_entry')
def corrected_non_maryland_business_income(context):
    amount = fact(context, 'corrected_non_maryland_business_income', type='money', label='Corrected non-Maryland business income', description='Business income or loss non-Maryland income or loss as corrected')
    evidence = [embedded('6.'), embedded('Business income or loss.'), embedded('C. Non-Maryland income'), embedded('or loss ( - ) as corrected'), instruction('md.source_documents.2025_form_505x.section_0011', 'Enter the amount of\nyour non-Maryland income (or loss) as corrected in Column C.')]
    if amount is None:
        return no_value(evidence=[embedded('6.'), embedded('Business income or loss.'), embedded('C. Non-Maryland income'), embedded('or loss ( - ) as corrected'), instruction('md.source_documents.2025_form_505x.section_0011', 'Enter the amount of\nyour non-Maryland income (or loss) as corrected in Column C.')])
    return value(amount, evidence=[embedded('6.'), embedded('Business income or loss.'), embedded('C. Non-Maryland income'), embedded('or loss ( - ) as corrected'), instruction('md.source_documents.2025_form_505x.section_0011', 'Enter the amount of\nyour non-Maryland income (or loss) as corrected in Column C.')])

@field_rule(target='md.source_documents.2025_form_505x.page_3.field_34', type='money', mode='user_entry')
def corrected_federal_business_income(context):
    amount = fact(context, 'corrected_federal_business_income', type='money', label='Corrected federal business income', description='Business income or loss federal income or loss as corrected')
    evidence = [embedded('6.'), embedded('Business income or loss.'), embedded('A. Federal income'), embedded('or loss ( - ) as corrected'), instruction('md.source_documents.2025_form_505x.section_0011', 'Enter the amount of income (or loss) from your federal return as\ncorrected in Column A.')]
    if amount is None:
        return no_value(evidence=[embedded('6.'), embedded('Business income or loss.'), embedded('A. Federal income'), embedded('or loss ( - ) as corrected'), instruction('md.source_documents.2025_form_505x.section_0011', 'Enter the amount of income (or loss) from your federal return as\ncorrected in Column A.')])
    return value(amount, evidence=[embedded('6.'), embedded('Business income or loss.'), embedded('A. Federal income'), embedded('or loss ( - ) as corrected'), instruction('md.source_documents.2025_form_505x.section_0011', 'Enter the amount of income (or loss) from your federal return as\ncorrected in Column A.')])

@field_rule(target='md.source_documents.2025_form_505x.page_3.field_35', type='money', mode='user_entry')
def corrected_maryland_business_income(context):
    amount = fact(context, 'corrected_maryland_business_income', type='money', label='Corrected Maryland business income', description='Business income or loss Maryland income or loss as corrected')
    evidence = [embedded('6.'), embedded('Business income or loss.'), embedded('B. Maryland income'), embedded('or loss ( - ) as corrected'), instruction('md.source_documents.2025_form_505x.section_0011', 'Enter the amount of your Maryland\nincome (or loss) as corrected in Column B.')]
    if amount is None:
        return no_value(evidence=[embedded('6.'), embedded('Business income or loss.'), embedded('B. Maryland income'), embedded('or loss ( - ) as corrected'), instruction('md.source_documents.2025_form_505x.section_0011', 'Enter the amount of your Maryland\nincome (or loss) as corrected in Column B.')])
    return value(amount, evidence=[embedded('6.'), embedded('Business income or loss.'), embedded('B. Maryland income'), embedded('or loss ( - ) as corrected'), instruction('md.source_documents.2025_form_505x.section_0011', 'Enter the amount of your Maryland\nincome (or loss) as corrected in Column B.')])

@field_rule(
    target="md.source_documents.2025_form_505x.page_3.field_36",
    type="money",
    mode="user_entry",
)
def corrected_federal_capital_gain_or_loss(context):
    amount = fact(
        context,
        "corrected_federal_capital_gain_or_loss",
        type="money",
        label="Corrected federal capital gain or loss",
        description="Capital gain or loss federal income or loss as corrected",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("7."),
                embedded("Capital gain or loss"),
                embedded("A. Federal income"),
                embedded("or loss ( - ) as corrected"),
                instruction(
                    "md.source_documents.2025_form_505x.section_0011",
                    "Enter the amount of income (or loss) from your federal return as\ncorrected in Column A.",
                ),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("7."),
            embedded("Capital gain or loss"),
            embedded("A. Federal income"),
            embedded("or loss ( - ) as corrected"),
            instruction(
                "md.source_documents.2025_form_505x.section_0011",
                "Enter the amount of income (or loss) from your federal return as\ncorrected in Column A.",
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_3.field_37",
    type="money",
    mode="user_entry",
)
def corrected_maryland_capital_gain_or_loss(context):
    amount = fact(
        context,
        "corrected_maryland_capital_gain_or_loss",
        type="money",
        label="Corrected Maryland capital gain or loss",
        description="Capital gain or loss Maryland income or loss as corrected",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("7."),
                embedded("Capital gain or loss"),
                embedded("B. Maryland income"),
                embedded("or loss ( - ) as corrected"),
                instruction(
                    "md.source_documents.2025_form_505x.section_0011",
                    "Enter the amount of your Maryland\nincome (or loss) as corrected in Column B.",
                ),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("7."),
            embedded("Capital gain or loss"),
            embedded("B. Maryland income"),
            embedded("or loss ( - ) as corrected"),
            instruction(
                "md.source_documents.2025_form_505x.section_0011",
                "Enter the amount of your Maryland\nincome (or loss) as corrected in Column B.",
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_3.field_38",
    type="money",
    mode="user_entry",
)
def corrected_non_maryland_capital_gain_or_loss(context):
    amount = fact(
        context,
        "corrected_non_maryland_capital_gain_or_loss",
        type="money",
        label="Corrected non-Maryland capital gain or loss",
        description="Capital gain or loss non-Maryland income or loss as corrected",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("7."),
                embedded("Capital gain or loss"),
                embedded("C. Non-Maryland income"),
                embedded("or loss ( - ) as corrected"),
                instruction(
                    "md.source_documents.2025_form_505x.section_0011",
                    "Enter the amount of\nyour non-Maryland income (or loss) as corrected in Column C.",
                ),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("7."),
            embedded("Capital gain or loss"),
            embedded("C. Non-Maryland income"),
            embedded("or loss ( - ) as corrected"),
            instruction(
                "md.source_documents.2025_form_505x.section_0011",
                "Enter the amount of\nyour non-Maryland income (or loss) as corrected in Column C.",
            ),
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505x.page_3.field_39",
    type="money",
    mode="user_entry",
)
def corrected_non_maryland_other_gains_or_losses(context):
    amount = fact(
        context,
        "corrected_non_maryland_other_gains_or_losses",
        type="money",
        label="Corrected non-Maryland other gains or losses",
        description="Other gains or losses non-Maryland income or loss as corrected",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("8."),
                embedded("Other gains or losses (from federal Form 4797). . . . 8."),
                embedded("C. Non-Maryland income"),
                embedded("or loss ( - ) as corrected"),
                instruction(
                    "md.source_documents.2025_form_505x.section_0011",
                    "Enter the amount of\nyour non-Maryland income (or loss) as corrected in Column C.",
                ),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("8."),
            embedded("Other gains or losses (from federal Form 4797). . . . 8."),
            embedded("C. Non-Maryland income"),
            embedded("or loss ( - ) as corrected"),
            instruction(
                "md.source_documents.2025_form_505x.section_0011",
                "Enter the amount of\nyour non-Maryland income (or loss) as corrected in Column C.",
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_3.field_40",
    type="money",
    mode="user_entry",
)
def corrected_federal_other_gains_or_losses(context):
    amount = fact(
        context,
        "corrected_federal_other_gains_or_losses",
        type="money",
        label="Corrected federal other gains or losses",
        description="Other gains or losses federal income or loss as corrected",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("8."),
                embedded("Other gains or losses (from federal Form 4797). . . . 8."),
                embedded("A. Federal income"),
                embedded("or loss ( - ) as corrected"),
                instruction(
                    "md.source_documents.2025_form_505x.section_0011",
                    "Enter the amount of income (or loss) from your federal return as\ncorrected in Column A.",
                ),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("8."),
            embedded("Other gains or losses (from federal Form 4797). . . . 8."),
            embedded("A. Federal income"),
            embedded("or loss ( - ) as corrected"),
            instruction(
                "md.source_documents.2025_form_505x.section_0011",
                "Enter the amount of income (or loss) from your federal return as\ncorrected in Column A.",
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_3.field_41",
    type="money",
    mode="user_entry",
)
def corrected_maryland_other_gains_or_losses(context):
    amount = fact(
        context,
        "corrected_maryland_other_gains_or_losses",
        type="money",
        label="Corrected Maryland other gains or losses",
        description="Other gains or losses Maryland income or loss as corrected",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("8."),
                embedded("Other gains or losses (from federal Form 4797). . . . 8."),
                embedded("B. Maryland income"),
                embedded("or loss ( - ) as corrected"),
                instruction(
                    "md.source_documents.2025_form_505x.section_0011",
                    "Enter the amount of your Maryland\nincome (or loss) as corrected in Column B.",
                ),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("8."),
            embedded("Other gains or losses (from federal Form 4797). . . . 8."),
            embedded("B. Maryland income"),
            embedded("or loss ( - ) as corrected"),
            instruction(
                "md.source_documents.2025_form_505x.section_0011",
                "Enter the amount of your Maryland\nincome (or loss) as corrected in Column B.",
            ),
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505x.page_3.field_42",
    type="money",
    mode="user_entry",
)
def corrected_non_maryland_taxable_pensions_ira_annuities(context):
    amount = fact(
        context,
        "corrected_non_maryland_taxable_pensions_ira_annuities",
        type="money",
        label="Corrected non-Maryland taxable amount of pensions, IRA distributions, and annuities",
        description="Taxable amount of pensions, IRA distributions, and annuities non-Maryland income or loss as corrected",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Taxable amount of pensions, IRA distributions,"),
                embedded("and annuities. . . . . . . . . . . . . . . . . 9."),
                embedded("C. Non-Maryland income\nor loss ( - ) as corrected"),
                instruction(
                    "md.source_documents.2025_form_505x.section_0011",
                    "Enter the amount of\nyour non-Maryland income (or loss) as corrected in Column C.",
                ),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Taxable amount of pensions, IRA distributions,"),
            embedded("and annuities. . . . . . . . . . . . . . . . . 9."),
            embedded("C. Non-Maryland income\nor loss ( - ) as corrected"),
            instruction(
                "md.source_documents.2025_form_505x.section_0011",
                "Enter the amount of\nyour non-Maryland income (or loss) as corrected in Column C.",
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_3.field_43",
    type="money",
    mode="user_entry",
)
def corrected_federal_taxable_pensions_ira_annuities(context):
    amount = fact(
        context,
        "corrected_federal_taxable_pensions_ira_annuities",
        type="money",
        label="Corrected federal taxable amount of pensions, IRA distributions, and annuities",
        description="Taxable amount of pensions, IRA distributions, and annuities federal income or loss as corrected",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Taxable amount of pensions, IRA distributions,"),
                embedded("and annuities. . . . . . . . . . . . . . . . . 9."),
                embedded("A. Federal income\nor loss ( - ) as corrected"),
                instruction(
                    "md.source_documents.2025_form_505x.section_0011",
                    "Enter the amount of income (or loss) from your federal return as\ncorrected in Column A.",
                ),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Taxable amount of pensions, IRA distributions,"),
            embedded("and annuities. . . . . . . . . . . . . . . . . 9."),
            embedded("A. Federal income\nor loss ( - ) as corrected"),
            instruction(
                "md.source_documents.2025_form_505x.section_0011",
                "Enter the amount of income (or loss) from your federal return as\ncorrected in Column A.",
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_3.field_44",
    type="money",
    mode="user_entry",
)
def corrected_maryland_taxable_pensions_ira_annuities(context):
    amount = fact(
        context,
        "corrected_maryland_taxable_pensions_ira_annuities",
        type="money",
        label="Corrected Maryland taxable amount of pensions, IRA distributions, and annuities",
        description="Taxable amount of pensions, IRA distributions, and annuities Maryland income or loss as corrected",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Taxable amount of pensions, IRA distributions,"),
                embedded("and annuities. . . . . . . . . . . . . . . . . 9."),
                embedded("B. Maryland income\nor loss ( - ) as corrected"),
                instruction(
                    "md.source_documents.2025_form_505x.section_0011",
                    "Enter the amount of your Maryland\nincome (or loss) as corrected in Column B.",
                ),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Taxable amount of pensions, IRA distributions,"),
            embedded("and annuities. . . . . . . . . . . . . . . . . 9."),
            embedded("B. Maryland income\nor loss ( - ) as corrected"),
            instruction(
                "md.source_documents.2025_form_505x.section_0011",
                "Enter the amount of your Maryland\nincome (or loss) as corrected in Column B.",
            ),
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505x.page_3.field_45",
    type="money",
    mode="user_entry",
)
def corrected_maryland_rents_royalties_partnerships_estates_trusts(context):
    amount = fact(
        context,
        "corrected_maryland_rents_royalties_partnerships_estates_trusts",
        type="money",
        label="Corrected Maryland rents, royalties, partnerships, estates, trusts, etc.",
        description="Rents, royalties, partnerships, estates, trusts, etc. Maryland income or loss as corrected",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Rents, royalties, partnerships, estates, trusts, etc. (Circle"),
                embedded("appropriate item.). . . . . . . . . . . . . . 10."),
                embedded("B. Maryland income\nor loss ( - ) as corrected"),
                instruction(
                    "md.source_documents.2025_form_505x.section_0011",
                    "Enter the amount of your Maryland\nincome (or loss) as corrected in Column B.",
                ),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Rents, royalties, partnerships, estates, trusts, etc. (Circle"),
            embedded("appropriate item.). . . . . . . . . . . . . . 10."),
            embedded("B. Maryland income\nor loss ( - ) as corrected"),
            instruction(
                "md.source_documents.2025_form_505x.section_0011",
                "Enter the amount of your Maryland\nincome (or loss) as corrected in Column B.",
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_3.field_46",
    type="money",
    mode="user_entry",
)
def corrected_federal_rents_royalties_partnerships_estates_trusts(context):
    amount = fact(
        context,
        "corrected_federal_rents_royalties_partnerships_estates_trusts",
        type="money",
        label="Corrected federal rents, royalties, partnerships, estates, trusts, etc.",
        description="Rents, royalties, partnerships, estates, trusts, etc. federal income or loss as corrected",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Rents, royalties, partnerships, estates, trusts, etc. (Circle"),
                embedded("appropriate item.). . . . . . . . . . . . . . 10."),
                embedded("A. Federal income\nor loss ( - ) as corrected"),
                instruction(
                    "md.source_documents.2025_form_505x.section_0011",
                    "Enter the amount of income (or loss) from your federal return as\ncorrected in Column A.",
                ),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Rents, royalties, partnerships, estates, trusts, etc. (Circle"),
            embedded("appropriate item.). . . . . . . . . . . . . . 10."),
            embedded("A. Federal income\nor loss ( - ) as corrected"),
            instruction(
                "md.source_documents.2025_form_505x.section_0011",
                "Enter the amount of income (or loss) from your federal return as\ncorrected in Column A.",
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_3.field_47",
    type="money",
    mode="user_entry",
)
def corrected_non_maryland_rents_royalties_partnerships_estates_trusts(context):
    amount = fact(
        context,
        "corrected_non_maryland_rents_royalties_partnerships_estates_trusts",
        type="money",
        label="Corrected non-Maryland rents, royalties, partnerships, estates, trusts, etc.",
        description="Rents, royalties, partnerships, estates, trusts, etc. non-Maryland income or loss as corrected",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Rents, royalties, partnerships, estates, trusts, etc. (Circle"),
                embedded("appropriate item.). . . . . . . . . . . . . . 10."),
                embedded("C. Non-Maryland income\nor loss ( - ) as corrected"),
                instruction(
                    "md.source_documents.2025_form_505x.section_0011",
                    "Enter the amount of\nyour non-Maryland income (or loss) as corrected in Column C.",
                ),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Rents, royalties, partnerships, estates, trusts, etc. (Circle"),
            embedded("appropriate item.). . . . . . . . . . . . . . 10."),
            embedded("C. Non-Maryland income\nor loss ( - ) as corrected"),
            instruction(
                "md.source_documents.2025_form_505x.section_0011",
                "Enter the amount of\nyour non-Maryland income (or loss) as corrected in Column C.",
            ),
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505x.page_3.field_48",
    type="money",
    mode="user_entry",
)
def corrected_federal_farm_income_or_loss(context):
    amount = fact(
        context,
        "corrected_federal_farm_income_or_loss",
        type="money",
        label="Corrected federal farm income or loss",
        description="Farm income or loss federal income or loss as corrected",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("11."),
                embedded("Farm income or loss."),
                embedded("A. Federal income"),
                embedded("or loss ( - ) as corrected"),
                instruction(
                    "md.source_documents.2025_form_505x.section_0011",
                    "Enter the amount of income (or loss) from your federal return as\ncorrected in Column A.",
                ),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("11."),
            embedded("Farm income or loss."),
            embedded("A. Federal income"),
            embedded("or loss ( - ) as corrected"),
            instruction(
                "md.source_documents.2025_form_505x.section_0011",
                "Enter the amount of income (or loss) from your federal return as\ncorrected in Column A.",
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_3.field_49",
    type="money",
    mode="user_entry",
)
def corrected_maryland_farm_income_or_loss(context):
    amount = fact(
        context,
        "corrected_maryland_farm_income_or_loss",
        type="money",
        label="Corrected Maryland farm income or loss",
        description="Farm income or loss Maryland income or loss as corrected",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("11."),
                embedded("Farm income or loss."),
                embedded("B. Maryland income"),
                embedded("or loss ( - ) as corrected"),
                instruction(
                    "md.source_documents.2025_form_505x.section_0011",
                    "Enter the amount of your Maryland\nincome (or loss) as corrected in Column B.",
                ),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("11."),
            embedded("Farm income or loss."),
            embedded("B. Maryland income"),
            embedded("or loss ( - ) as corrected"),
            instruction(
                "md.source_documents.2025_form_505x.section_0011",
                "Enter the amount of your Maryland\nincome (or loss) as corrected in Column B.",
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_3.field_50",
    type="money",
    mode="user_entry",
)
def corrected_non_maryland_farm_income_or_loss(context):
    amount = fact(
        context,
        "corrected_non_maryland_farm_income_or_loss",
        type="money",
        label="Corrected non-Maryland farm income or loss",
        description="Farm income or loss non-Maryland income or loss as corrected",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("11."),
                embedded("Farm income or loss."),
                embedded("C. Non-Maryland income"),
                embedded("or loss ( - ) as corrected"),
                instruction(
                    "md.source_documents.2025_form_505x.section_0011",
                    "Enter the amount of\nyour non-Maryland income (or loss) as corrected in Column C.",
                ),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("11."),
            embedded("Farm income or loss."),
            embedded("C. Non-Maryland income"),
            embedded("or loss ( - ) as corrected"),
            instruction(
                "md.source_documents.2025_form_505x.section_0011",
                "Enter the amount of\nyour non-Maryland income (or loss) as corrected in Column C.",
            ),
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505x.page_3.field_51",
    type="money",
    mode="user_entry",
)
def corrected_non_maryland_unemployment_compensation(context):
    amount = fact(
        context,
        "corrected_non_maryland_unemployment_compensation",
        type="money",
        label="Corrected non-Maryland unemployment compensation",
        description="Unemployment compensation non-Maryland income or loss as corrected",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("12."),
                embedded("Unemployment compensation."),
                embedded("C. Non-Maryland income"),
                embedded("or loss ( - ) as corrected"),
                instruction(
                    "md.source_documents.2025_form_505x.section_0011",
                    "Enter the amount of\nyour non-Maryland income (or loss) as corrected in Column C.",
                ),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("12."),
            embedded("Unemployment compensation."),
            embedded("C. Non-Maryland income"),
            embedded("or loss ( - ) as corrected"),
            instruction(
                "md.source_documents.2025_form_505x.section_0011",
                "Enter the amount of\nyour non-Maryland income (or loss) as corrected in Column C.",
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_3.field_52",
    type="money",
    mode="user_entry",
)
def corrected_federal_unemployment_compensation(context):
    amount = fact(
        context,
        "corrected_federal_unemployment_compensation",
        type="money",
        label="Corrected federal unemployment compensation",
        description="Unemployment compensation federal income or loss as corrected",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("12."),
                embedded("Unemployment compensation."),
                embedded("A. Federal income"),
                embedded("or loss ( - ) as corrected"),
                instruction(
                    "md.source_documents.2025_form_505x.section_0011",
                    "Enter the amount of income (or loss) from your federal return as\ncorrected in Column A.",
                ),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("12."),
            embedded("Unemployment compensation."),
            embedded("A. Federal income"),
            embedded("or loss ( - ) as corrected"),
            instruction(
                "md.source_documents.2025_form_505x.section_0011",
                "Enter the amount of income (or loss) from your federal return as\ncorrected in Column A.",
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_3.field_53",
    type="money",
    mode="user_entry",
)
def corrected_maryland_unemployment_compensation(context):
    amount = fact(
        context,
        "corrected_maryland_unemployment_compensation",
        type="money",
        label="Corrected Maryland unemployment compensation",
        description="Unemployment compensation Maryland income or loss as corrected",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("12."),
                embedded("Unemployment compensation."),
                embedded("B. Maryland income"),
                embedded("or loss ( - ) as corrected"),
                instruction(
                    "md.source_documents.2025_form_505x.section_0011",
                    "Enter the amount of your Maryland\nincome (or loss) as corrected in Column B.",
                ),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("12."),
            embedded("Unemployment compensation."),
            embedded("B. Maryland income"),
            embedded("or loss ( - ) as corrected"),
            instruction(
                "md.source_documents.2025_form_505x.section_0011",
                "Enter the amount of your Maryland\nincome (or loss) as corrected in Column B.",
            ),
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505x.page_3.field_54",
    type="money",
    mode="user_entry",
)
def corrected_federal_taxable_social_security_railroad_benefits(context):
    amount = fact(
        context,
        "corrected_federal_taxable_social_security_railroad_benefits",
        type="money",
        label="Corrected federal taxable Social Security and Railroad Retirement benefits",
        description="Taxable amount of Social Security and Tier I, II and supplemental Railroad Retirement benefits federal income or loss as corrected",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("13."),
                embedded("Taxable amount of Social Security and Tier I, II and"),
                embedded("supplemental Railroad Retirement benefits."),
                embedded("A. Federal income"),
                embedded("or loss ( - ) as corrected"),
                instruction(
                    "md.source_documents.2025_form_505x.section_0011",
                    "Enter the amount of income (or loss) from your federal return as\ncorrected in Column A.",
                ),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("13."),
            embedded("Taxable amount of Social Security and Tier I, II and"),
            embedded("supplemental Railroad Retirement benefits."),
            embedded("A. Federal income"),
            embedded("or loss ( - ) as corrected"),
            instruction(
                "md.source_documents.2025_form_505x.section_0011",
                "Enter the amount of income (or loss) from your federal return as\ncorrected in Column A.",
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_3.field_55",
    type="money",
    mode="user_entry",
)
def corrected_maryland_taxable_social_security_railroad_benefits(context):
    amount = fact(
        context,
        "corrected_maryland_taxable_social_security_railroad_benefits",
        type="money",
        label="Corrected Maryland taxable Social Security and Railroad Retirement benefits",
        description="Taxable amount of Social Security and Tier I, II and supplemental Railroad Retirement benefits Maryland income or loss as corrected",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("13."),
                embedded("Taxable amount of Social Security and Tier I, II and"),
                embedded("supplemental Railroad Retirement benefits."),
                embedded("B. Maryland income"),
                embedded("or loss ( - ) as corrected"),
                instruction(
                    "md.source_documents.2025_form_505x.section_0011",
                    "Enter the amount of your Maryland\nincome (or loss) as corrected in Column B.",
                ),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("13."),
            embedded("Taxable amount of Social Security and Tier I, II and"),
            embedded("supplemental Railroad Retirement benefits."),
            embedded("B. Maryland income"),
            embedded("or loss ( - ) as corrected"),
            instruction(
                "md.source_documents.2025_form_505x.section_0011",
                "Enter the amount of your Maryland\nincome (or loss) as corrected in Column B.",
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_3.field_56",
    type="money",
    mode="user_entry",
)
def corrected_non_maryland_taxable_social_security_railroad_benefits(context):
    amount = fact(
        context,
        "corrected_non_maryland_taxable_social_security_railroad_benefits",
        type="money",
        label="Corrected non-Maryland taxable Social Security and Railroad Retirement benefits",
        description="Taxable amount of Social Security and Tier I, II and supplemental Railroad Retirement benefits non-Maryland income or loss as corrected",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("13."),
                embedded("Taxable amount of Social Security and Tier I, II and"),
                embedded("supplemental Railroad Retirement benefits."),
                embedded("C. Non-Maryland income"),
                embedded("or loss ( - ) as corrected"),
                instruction(
                    "md.source_documents.2025_form_505x.section_0011",
                    "Enter the amount of\nyour non-Maryland income (or loss) as corrected in Column C.",
                ),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("13."),
            embedded("Taxable amount of Social Security and Tier I, II and"),
            embedded("supplemental Railroad Retirement benefits."),
            embedded("C. Non-Maryland income"),
            embedded("or loss ( - ) as corrected"),
            instruction(
                "md.source_documents.2025_form_505x.section_0011",
                "Enter the amount of\nyour non-Maryland income (or loss) as corrected in Column C.",
            ),
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505x.page_3.field_57",
    type="money",
    mode="user_entry",
)
def corrected_federal_other_income(context):
    amount = fact(
        context,
        "corrected_federal_other_income",
        type="money",
        label="Corrected federal other income",
        description="Other income (including lottery or other gambling winnings) federal income or loss as corrected",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("14."),
                embedded("Other income (including lottery or other gambling"),
                embedded("winnings)"),
                embedded("A. Federal income"),
                embedded("or loss ( - ) as corrected"),
                instruction(
                    "md.source_documents.2025_form_505x.section_0011",
                    "Enter the amount of income (or loss) from your federal return as\ncorrected in Column A.",
                ),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("14."),
            embedded("Other income (including lottery or other gambling"),
            embedded("winnings)"),
            embedded("A. Federal income"),
            embedded("or loss ( - ) as corrected"),
            instruction(
                "md.source_documents.2025_form_505x.section_0011",
                "Enter the amount of income (or loss) from your federal return as\ncorrected in Column A.",
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_3.field_58",
    type="money",
    mode="user_entry",
)
def corrected_maryland_other_income(context):
    amount = fact(
        context,
        "corrected_maryland_other_income",
        type="money",
        label="Corrected Maryland other income",
        description="Other income (including lottery or other gambling winnings) Maryland income or loss as corrected",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("14."),
                embedded("Other income (including lottery or other gambling"),
                embedded("winnings)"),
                embedded("B. Maryland income"),
                embedded("or loss ( - ) as corrected"),
                instruction(
                    "md.source_documents.2025_form_505x.section_0011",
                    "Enter the amount of your Maryland\nincome (or loss) as corrected in Column B.",
                ),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("14."),
            embedded("Other income (including lottery or other gambling"),
            embedded("winnings)"),
            embedded("B. Maryland income"),
            embedded("or loss ( - ) as corrected"),
            instruction(
                "md.source_documents.2025_form_505x.section_0011",
                "Enter the amount of your Maryland\nincome (or loss) as corrected in Column B.",
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_3.field_59",
    type="money",
    mode="user_entry",
)
def corrected_non_maryland_other_income(context):
    amount = fact(
        context,
        "corrected_non_maryland_other_income",
        type="money",
        label="Corrected non-Maryland other income",
        description="Other income (including lottery or other gambling winnings) non-Maryland income or loss as corrected",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("14."),
                embedded("Other income (including lottery or other gambling"),
                embedded("winnings)"),
                embedded("C. Non-Maryland income"),
                embedded("or loss ( - ) as corrected"),
                instruction(
                    "md.source_documents.2025_form_505x.section_0011",
                    "Enter the amount of\nyour non-Maryland income (or loss) as corrected in Column C.",
                ),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("14."),
            embedded("Other income (including lottery or other gambling"),
            embedded("winnings)"),
            embedded("C. Non-Maryland income"),
            embedded("or loss ( - ) as corrected"),
            instruction(
                "md.source_documents.2025_form_505x.section_0011",
                "Enter the amount of\nyour non-Maryland income (or loss) as corrected in Column C.",
            ),
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505x.page_3.field_60",
    type="money",
    mode="calculated",
    provides="corrected_federal_total_income",
)
def corrected_federal_total_income(context):
    l1 = field(context, "md.source_documents.2025_form_505x.page_3.field_19", type="money")
    l2 = field(context, "md.source_documents.2025_form_505x.page_3.field_21", type="money")
    l3 = field(context, "md.source_documents.2025_form_505x.page_3.field_24", type="money")
    l4 = field(context, "md.source_documents.2025_form_505x.page_3.field_27", type="money")
    l5 = field(context, "md.source_documents.2025_form_505x.page_3.field_31", type="money")
    l6 = field(context, "md.source_documents.2025_form_505x.page_3.field_34", type="money")
    l7 = field(context, "md.source_documents.2025_form_505x.page_3.field_36", type="money")
    l8 = field(context, "md.source_documents.2025_form_505x.page_3.field_40", type="money")
    l9 = field(context, "md.source_documents.2025_form_505x.page_3.field_43", type="money")
    l10 = field(context, "md.source_documents.2025_form_505x.page_3.field_46", type="money")
    l11 = field(context, "md.source_documents.2025_form_505x.page_3.field_48", type="money")
    l12 = field(context, "md.source_documents.2025_form_505x.page_3.field_52", type="money")
    l13 = field(context, "md.source_documents.2025_form_505x.page_3.field_54", type="money")
    l14 = field(context, "md.source_documents.2025_form_505x.page_3.field_57", type="money")
    if (
        l1 is None
        and l2 is None
        and l3 is None
        and l4 is None
        and l5 is None
        and l6 is None
        and l7 is None
        and l8 is None
        and l9 is None
        and l10 is None
        and l11 is None
        and l12 is None
        and l13 is None
        and l14 is None
    ):
        return no_value(
            evidence=[
                embedded("15."),
                embedded("Total income (Add Lines 1 through 14.)."),
                embedded("A. Federal income"),
                embedded("or loss ( - ) as corrected"),
            ]
        )
    v1 = field(context, "md.source_documents.2025_form_505x.page_3.field_19", type="money", blank="zero")
    v2 = field(context, "md.source_documents.2025_form_505x.page_3.field_21", type="money", blank="zero")
    v3 = field(context, "md.source_documents.2025_form_505x.page_3.field_24", type="money", blank="zero")
    v4 = field(context, "md.source_documents.2025_form_505x.page_3.field_27", type="money", blank="zero")
    v5 = field(context, "md.source_documents.2025_form_505x.page_3.field_31", type="money", blank="zero")
    v6 = field(context, "md.source_documents.2025_form_505x.page_3.field_34", type="money", blank="zero")
    v7 = field(context, "md.source_documents.2025_form_505x.page_3.field_36", type="money", blank="zero")
    v8 = field(context, "md.source_documents.2025_form_505x.page_3.field_40", type="money", blank="zero")
    v9 = field(context, "md.source_documents.2025_form_505x.page_3.field_43", type="money", blank="zero")
    v10 = field(context, "md.source_documents.2025_form_505x.page_3.field_46", type="money", blank="zero")
    v11 = field(context, "md.source_documents.2025_form_505x.page_3.field_48", type="money", blank="zero")
    v12 = field(context, "md.source_documents.2025_form_505x.page_3.field_52", type="money", blank="zero")
    v13 = field(context, "md.source_documents.2025_form_505x.page_3.field_54", type="money", blank="zero")
    v14 = field(context, "md.source_documents.2025_form_505x.page_3.field_57", type="money", blank="zero")
    total = v1 + v2 + v3 + v4 + v5 + v6 + v7 + v8 + v9 + v10 + v11 + v12 + v13 + v14
    return value(
        total,
        evidence=[
            embedded("15."),
            embedded("Total income (Add Lines 1 through 14.)."),
            embedded("A. Federal income"),
            embedded("or loss ( - ) as corrected"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_3.field_61",
    type="money",
    mode="calculated",
    provides="corrected_maryland_total_income",
)
def corrected_maryland_total_income(context):
    l1 = field(context, "md.source_documents.2025_form_505x.page_3.field_18", type="money")
    l2 = field(context, "md.source_documents.2025_form_505x.page_3.field_22", type="money")
    l3 = field(context, "md.source_documents.2025_form_505x.page_3.field_25", type="money")
    l4 = field(context, "md.source_documents.2025_form_505x.page_3.field_28", type="money")
    l5 = field(context, "md.source_documents.2025_form_505x.page_3.field_30", type="money")
    l6 = field(context, "md.source_documents.2025_form_505x.page_3.field_35", type="money")
    l7 = field(context, "md.source_documents.2025_form_505x.page_3.field_37", type="money")
    l8 = field(context, "md.source_documents.2025_form_505x.page_3.field_41", type="money")
    l9 = field(context, "md.source_documents.2025_form_505x.page_3.field_44", type="money")
    l10 = field(context, "md.source_documents.2025_form_505x.page_3.field_45", type="money")
    l11 = field(context, "md.source_documents.2025_form_505x.page_3.field_49", type="money")
    l12 = field(context, "md.source_documents.2025_form_505x.page_3.field_53", type="money")
    l13 = field(context, "md.source_documents.2025_form_505x.page_3.field_55", type="money")
    l14 = field(context, "md.source_documents.2025_form_505x.page_3.field_58", type="money")
    if (
        l1 is None
        and l2 is None
        and l3 is None
        and l4 is None
        and l5 is None
        and l6 is None
        and l7 is None
        and l8 is None
        and l9 is None
        and l10 is None
        and l11 is None
        and l12 is None
        and l13 is None
        and l14 is None
    ):
        return no_value(
            evidence=[
                embedded("15."),
                embedded("Total income (Add Lines 1 through 14.)."),
                embedded("B. Maryland income"),
                embedded("or loss ( - ) as corrected"),
            ]
        )
    v1 = field(context, "md.source_documents.2025_form_505x.page_3.field_18", type="money", blank="zero")
    v2 = field(context, "md.source_documents.2025_form_505x.page_3.field_22", type="money", blank="zero")
    v3 = field(context, "md.source_documents.2025_form_505x.page_3.field_25", type="money", blank="zero")
    v4 = field(context, "md.source_documents.2025_form_505x.page_3.field_28", type="money", blank="zero")
    v5 = field(context, "md.source_documents.2025_form_505x.page_3.field_30", type="money", blank="zero")
    v6 = field(context, "md.source_documents.2025_form_505x.page_3.field_35", type="money", blank="zero")
    v7 = field(context, "md.source_documents.2025_form_505x.page_3.field_37", type="money", blank="zero")
    v8 = field(context, "md.source_documents.2025_form_505x.page_3.field_41", type="money", blank="zero")
    v9 = field(context, "md.source_documents.2025_form_505x.page_3.field_44", type="money", blank="zero")
    v10 = field(context, "md.source_documents.2025_form_505x.page_3.field_45", type="money", blank="zero")
    v11 = field(context, "md.source_documents.2025_form_505x.page_3.field_49", type="money", blank="zero")
    v12 = field(context, "md.source_documents.2025_form_505x.page_3.field_53", type="money", blank="zero")
    v13 = field(context, "md.source_documents.2025_form_505x.page_3.field_55", type="money", blank="zero")
    v14 = field(context, "md.source_documents.2025_form_505x.page_3.field_58", type="money", blank="zero")
    total = v1 + v2 + v3 + v4 + v5 + v6 + v7 + v8 + v9 + v10 + v11 + v12 + v13 + v14
    return value(
        total,
        evidence=[
            embedded("15."),
            embedded("Total income (Add Lines 1 through 14.)."),
            embedded("B. Maryland income"),
            embedded("or loss ( - ) as corrected"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_3.field_62",
    type="money",
    mode="calculated",
    provides="corrected_non_maryland_total_income",
)
def corrected_non_maryland_total_income(context):
    l1 = field(context, "md.source_documents.2025_form_505x.page_3.field_20", type="money")
    l2 = field(context, "md.source_documents.2025_form_505x.page_3.field_23", type="money")
    l3 = field(context, "md.source_documents.2025_form_505x.page_3.field_26", type="money")
    l4 = field(context, "md.source_documents.2025_form_505x.page_3.field_29", type="money")
    l5 = field(context, "md.source_documents.2025_form_505x.page_3.field_32", type="money")
    l6 = field(context, "md.source_documents.2025_form_505x.page_3.field_33", type="money")
    l7 = field(context, "md.source_documents.2025_form_505x.page_3.field_38", type="money")
    l8 = field(context, "md.source_documents.2025_form_505x.page_3.field_39", type="money")
    l9 = field(context, "md.source_documents.2025_form_505x.page_3.field_42", type="money")
    l10 = field(context, "md.source_documents.2025_form_505x.page_3.field_47", type="money")
    l11 = field(context, "md.source_documents.2025_form_505x.page_3.field_50", type="money")
    l12 = field(context, "md.source_documents.2025_form_505x.page_3.field_51", type="money")
    l13 = field(context, "md.source_documents.2025_form_505x.page_3.field_56", type="money")
    l14 = field(context, "md.source_documents.2025_form_505x.page_3.field_59", type="money")
    if (
        l1 is None
        and l2 is None
        and l3 is None
        and l4 is None
        and l5 is None
        and l6 is None
        and l7 is None
        and l8 is None
        and l9 is None
        and l10 is None
        and l11 is None
        and l12 is None
        and l13 is None
        and l14 is None
    ):
        return no_value(
            evidence=[
                embedded("15."),
                embedded("Total income (Add Lines 1 through 14.)."),
                embedded("C. Non-Maryland income"),
                embedded("or loss ( - ) as corrected"),
            ]
        )
    v1 = field(context, "md.source_documents.2025_form_505x.page_3.field_20", type="money", blank="zero")
    v2 = field(context, "md.source_documents.2025_form_505x.page_3.field_23", type="money", blank="zero")
    v3 = field(context, "md.source_documents.2025_form_505x.page_3.field_26", type="money", blank="zero")
    v4 = field(context, "md.source_documents.2025_form_505x.page_3.field_29", type="money", blank="zero")
    v5 = field(context, "md.source_documents.2025_form_505x.page_3.field_32", type="money", blank="zero")
    v6 = field(context, "md.source_documents.2025_form_505x.page_3.field_33", type="money", blank="zero")
    v7 = field(context, "md.source_documents.2025_form_505x.page_3.field_38", type="money", blank="zero")
    v8 = field(context, "md.source_documents.2025_form_505x.page_3.field_39", type="money", blank="zero")
    v9 = field(context, "md.source_documents.2025_form_505x.page_3.field_42", type="money", blank="zero")
    v10 = field(context, "md.source_documents.2025_form_505x.page_3.field_47", type="money", blank="zero")
    v11 = field(context, "md.source_documents.2025_form_505x.page_3.field_50", type="money", blank="zero")
    v12 = field(context, "md.source_documents.2025_form_505x.page_3.field_51", type="money", blank="zero")
    v13 = field(context, "md.source_documents.2025_form_505x.page_3.field_56", type="money", blank="zero")
    v14 = field(context, "md.source_documents.2025_form_505x.page_3.field_59", type="money", blank="zero")
    total = v1 + v2 + v3 + v4 + v5 + v6 + v7 + v8 + v9 + v10 + v11 + v12 + v13 + v14
    return value(
        total,
        evidence=[
            embedded("15."),
            embedded("Total income (Add Lines 1 through 14.)."),
            embedded("C. Non-Maryland income"),
            embedded("or loss ( - ) as corrected"),
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505x.page_3.field_63",
    type="money",
    mode="user_entry",
)
def corrected_federal_total_adjustments_to_income(context):
    amount = fact(
        context,
        "corrected_federal_total_adjustments_to_income",
        type="money",
        label="Corrected federal total adjustments to income",
        description="Total adjustments to income from federal return (IRA, alimony, etc.) federal income or loss as corrected",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("16."),
                embedded("Total adjustments to income from federal return (IRA,"),
                embedded("alimony, etc.)"),
                embedded("A. Federal income"),
                embedded("or loss ( - ) as corrected"),
                instruction(
                    "md.source_documents.2025_form_505x.section_0011",
                    "Enter the amount of income (or loss) from your federal return as\ncorrected in Column A.",
                ),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("16."),
            embedded("Total adjustments to income from federal return (IRA,"),
            embedded("alimony, etc.)"),
            embedded("A. Federal income"),
            embedded("or loss ( - ) as corrected"),
            instruction(
                "md.source_documents.2025_form_505x.section_0011",
                "Enter the amount of income (or loss) from your federal return as\ncorrected in Column A.",
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_3.field_64",
    type="money",
    mode="user_entry",
)
def corrected_maryland_total_adjustments_to_income(context):
    amount = fact(
        context,
        "corrected_maryland_total_adjustments_to_income",
        type="money",
        label="Corrected Maryland total adjustments to income",
        description="Total adjustments to income from federal return (IRA, alimony, etc.) Maryland income or loss as corrected",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("16."),
                embedded("Total adjustments to income from federal return (IRA,"),
                embedded("alimony, etc.)"),
                embedded("B. Maryland income"),
                embedded("or loss ( - ) as corrected"),
                instruction(
                    "md.source_documents.2025_form_505x.section_0011",
                    "Enter the amount of your Maryland\nincome (or loss) as corrected in Column B.",
                ),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("16."),
            embedded("Total adjustments to income from federal return (IRA,"),
            embedded("alimony, etc.)"),
            embedded("B. Maryland income"),
            embedded("or loss ( - ) as corrected"),
            instruction(
                "md.source_documents.2025_form_505x.section_0011",
                "Enter the amount of your Maryland\nincome (or loss) as corrected in Column B.",
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_3.field_65",
    type="money",
    mode="user_entry",
)
def corrected_non_maryland_total_adjustments_to_income(context):
    amount = fact(
        context,
        "corrected_non_maryland_total_adjustments_to_income",
        type="money",
        label="Corrected non-Maryland total adjustments to income",
        description="Total adjustments to income from federal return (IRA, alimony, etc.) non-Maryland income or loss as corrected",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("16."),
                embedded("Total adjustments to income from federal return (IRA,"),
                embedded("alimony, etc.)"),
                embedded("C. Non-Maryland income"),
                embedded("or loss ( - ) as corrected"),
                instruction(
                    "md.source_documents.2025_form_505x.section_0011",
                    "Enter the amount of\nyour non-Maryland income (or loss) as corrected in Column C.",
                ),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("16."),
            embedded("Total adjustments to income from federal return (IRA,"),
            embedded("alimony, etc.)"),
            embedded("C. Non-Maryland income"),
            embedded("or loss ( - ) as corrected"),
            instruction(
                "md.source_documents.2025_form_505x.section_0011",
                "Enter the amount of\nyour non-Maryland income (or loss) as corrected in Column C.",
            ),
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505x.page_3.field_66",
    type="money",
    mode="calculated",
    provides="corrected_federal_adjusted_gross_income",
)
def corrected_federal_adjusted_gross_income(context):
    line_15 = field(
        context,
        "md.source_documents.2025_form_505x.page_3.field_60",
        type="money",
    )
    line_16 = field(
        context,
        "md.source_documents.2025_form_505x.page_3.field_63",
        type="money",
    )
    if line_15 is None and line_16 is None:
        return no_value(
            evidence=[
                embedded("17."),
                embedded("Adjusted gross income (Subtract Line 16 from 15.) (Carry"),
                embedded("the amount from Line 17, column A, to page 1, Line 1,"),
                embedded("column C.) . . . . . . . . . . . . . . . . . 17."),
                embedded("A. Federal income"),
                embedded("or loss ( - ) as corrected"),
            ]
        )
    val_15 = field(
        context,
        "md.source_documents.2025_form_505x.page_3.field_60",
        type="money",
        blank="zero",
    )
    val_16 = field(
        context,
        "md.source_documents.2025_form_505x.page_3.field_63",
        type="money",
        blank="zero",
    )
    return value(
        val_15 - val_16,
        evidence=[
            embedded("17."),
            embedded("Adjusted gross income (Subtract Line 16 from 15.) (Carry"),
            embedded("the amount from Line 17, column A, to page 1, Line 1,"),
            embedded("column C.) . . . . . . . . . . . . . . . . . 17."),
            embedded("A. Federal income"),
            embedded("or loss ( - ) as corrected"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_3.field_67",
    type="money",
    mode="calculated",
    provides="corrected_maryland_adjusted_gross_income",
)
def corrected_maryland_adjusted_gross_income(context):
    line_15 = field(
        context,
        "md.source_documents.2025_form_505x.page_3.field_61",
        type="money",
    )
    line_16 = field(
        context,
        "md.source_documents.2025_form_505x.page_3.field_64",
        type="money",
    )
    if line_15 is None and line_16 is None:
        return no_value(
            evidence=[
                embedded("17."),
                embedded("Adjusted gross income (Subtract Line 16 from 15.) (Carry"),
                embedded("the amount from Line 17, column A, to page 1, Line 1,"),
                embedded("column C.) . . . . . . . . . . . . . . . . . 17."),
                embedded("B. Maryland income"),
                embedded("or loss ( - ) as corrected"),
            ]
        )
    val_15 = field(
        context,
        "md.source_documents.2025_form_505x.page_3.field_61",
        type="money",
        blank="zero",
    )
    val_16 = field(
        context,
        "md.source_documents.2025_form_505x.page_3.field_64",
        type="money",
        blank="zero",
    )
    return value(
        val_15 - val_16,
        evidence=[
            embedded("17."),
            embedded("Adjusted gross income (Subtract Line 16 from 15.) (Carry"),
            embedded("the amount from Line 17, column A, to page 1, Line 1,"),
            embedded("column C.) . . . . . . . . . . . . . . . . . 17."),
            embedded("B. Maryland income"),
            embedded("or loss ( - ) as corrected"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_3.field_68",
    type="money",
    mode="calculated",
    provides="corrected_non_maryland_adjusted_gross_income",
)
def corrected_non_maryland_adjusted_gross_income(context):
    line_15 = field(
        context,
        "md.source_documents.2025_form_505x.page_3.field_62",
        type="money",
    )
    line_16 = field(
        context,
        "md.source_documents.2025_form_505x.page_3.field_65",
        type="money",
    )
    if line_15 is None and line_16 is None:
        return no_value(
            evidence=[
                embedded("17."),
                embedded("Adjusted gross income (Subtract Line 16 from 15.) (Carry"),
                embedded("the amount from Line 17, column A, to page 1, Line 1,"),
                embedded("column C.) . . . . . . . . . . . . . . . . . 17."),
                embedded("C. Non-Maryland income"),
                embedded("or loss ( - ) as corrected"),
            ]
        )
    val_15 = field(
        context,
        "md.source_documents.2025_form_505x.page_3.field_62",
        type="money",
        blank="zero",
    )
    val_16 = field(
        context,
        "md.source_documents.2025_form_505x.page_3.field_65",
        type="money",
        blank="zero",
    )
    return value(
        val_15 - val_16,
        evidence=[
            embedded("17."),
            embedded("Adjusted gross income (Subtract Line 16 from 15.) (Carry"),
            embedded("the amount from Line 17, column A, to page 1, Line 1,"),
            embedded("column C.) . . . . . . . . . . . . . . . . . 17."),
            embedded("C. Non-Maryland income"),
            embedded("or loss ( - ) as corrected"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_4.field_1",
    type="text",
    mode="copied",
)
def page_4_taxpayer_last_name(context):
    name = fact(
        context,
        "taxpayer_last_name",
        type="text",
        label="Your Last Name",
        description="Primary taxpayer's last name",
    )
    if name is None:
        return no_value(evidence=[embedded("Name")])
    return value(name, evidence=[embedded("Name")])


@field_rule(
    target="md.source_documents.2025_form_505x.page_4.field_2",
    type="text",
    mode="copied",
)
def page_4_taxpayer_ssn(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your Social Security Number",
        description="Primary taxpayer's Social Security Number",
    )
    if ssn is None:
        return no_value(evidence=[embedded("SSN")])
    return value(ssn, evidence=[embedded("SSN")])

@field_rule(
    target="md.source_documents.2025_form_505x.page_4.field_3",
    type="boolean",
    mode="user_entry",
)
def no_changes_to_original_maryland_return_itemized_deductions(context):
    no_changes = fact(
        context,
        "no_changes_to_original_maryland_return_itemized_deductions",
        type="boolean",
        label="No changes to original Maryland return itemized deductions",
        description="Check here if there are no changes to the amounts claimed on your original Maryland return itemized deductions",
    )
    if no_changes is None:
        return no_value(
            evidence=[
                embedded(
                    "II. ITEMIZED DEDUCTIONS: If you itemized deductions on your Maryland return, you must complete the following. If there are no changes to the"
                ),
                embedded(
                    "amounts claimed on your original Maryland return, check here and complete Column A and Line 11 of Column C."
                ),
            ]
        )
    return value(
        no_changes,
        evidence=[
            embedded(
                "II. ITEMIZED DEDUCTIONS: If you itemized deductions on your Maryland return, you must complete the following. If there are no changes to the"
            ),
            embedded(
                "amounts claimed on your original Maryland return, check here and complete Column A and Line 11 of Column C."
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_4.field_4",
    type="money",
    mode="user_entry",
)
def original_medical_and_dental_expenses(context):
    amount = fact(
        context,
        "medical_and_dental_expenses_original",
        type="money",
        label="1. Medical and dental expense. - A. As originally reported or as previously adjusted",
        description="Medical and dental expense as originally reported or as previously adjusted",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("1.\tMedical and dental expense. . . . . . . . . . . 1."),
                embedded("A. As originally reported"),
                embedded("or as previously adjusted"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("1.\tMedical and dental expense. . . . . . . . . . . 1."),
            embedded("A. As originally reported"),
            embedded("or as previously adjusted"),
            instruction(
                "md.source_documents.2025_form_505x.section_0011",
                "If you itemized deductions, enter your original or previously\nadjusted amounts in Column A.",
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_4.field_5",
    type="money",
    mode="user_entry",
)
def net_change_medical_and_dental_expenses(context):
    amount = fact(
        context,
        "medical_and_dental_expenses_net_change",
        type="money",
        label="1. Medical and dental expense. - B. Net increase or decrease ( - )",
        description="Net increase or decrease in medical and dental expense",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("1.\tMedical and dental expense. . . . . . . . . . . 1."),
                embedded("B. Net increase"),
                embedded("or decrease ( - )"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("1.\tMedical and dental expense. . . . . . . . . . . 1."),
            embedded("B. Net increase"),
            embedded("or decrease ( - )"),
            instruction(
                "md.source_documents.2025_form_505x.section_0011",
                "Enter any increase (or decrease)\nin Column B",
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_4.field_6",
    type="money",
    mode="calculated",
    provides="corrected_medical_and_dental_expenses",
)
def corrected_medical_and_dental_expenses(context):
    col_a = field(
        context,
        "md.source_documents.2025_form_505x.page_4.field_4",
        type="money",
    )
    col_b = field(
        context,
        "md.source_documents.2025_form_505x.page_4.field_5",
        type="money",
    )
    if col_a is None and col_b is None:
        return no_value(
            evidence=[
                embedded("1.\tMedical and dental expense. . . . . . . . . . . 1."),
                embedded("C. Corrected amount"),
            ]
        )
    orig = field(
        context,
        "md.source_documents.2025_form_505x.page_4.field_4",
        type="money",
        blank="zero",
    )
    change = field(
        context,
        "md.source_documents.2025_form_505x.page_4.field_5",
        type="money",
        blank="zero",
    )
    return value(
        orig + change,
        evidence=[
            embedded("1.\tMedical and dental expense. . . . . . . . . . . 1."),
            embedded("C. Corrected amount"),
            instruction(
                "md.source_documents.2025_form_505x.section_0011",
                "enter the corrected amounts in Column C.",
            ),
            instruction(
                "md.source_documents.2025_form_505x.section_0011",
                "For Column C, add\nthe increase in Column B to the amount in Column A, or subtract\nthe Column B decrease from Column A. For any item you do not\nchange, enter the amount from Column A in Column C.",
            ),
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505x.page_4.field_7",
    type="money",
    mode="calculated",
    provides="corrected_taxes_deduction",
)
def corrected_taxes_deduction(context):
    col_a = field(
        context,
        "md.source_documents.2025_form_505x.page_4.field_8",
        type="money",
    )
    col_b = field(
        context,
        "md.source_documents.2025_form_505x.page_4.field_9",
        type="money",
    )
    if col_a is None and col_b is None:
        return no_value(
            evidence=[
                embedded("2.\tTaxes.. . . . . . . . . . . . . . . . . . . 2."),
                embedded("C. Corrected amount"),
            ]
        )
    orig = field(
        context,
        "md.source_documents.2025_form_505x.page_4.field_8",
        type="money",
        blank="zero",
    )
    change = field(
        context,
        "md.source_documents.2025_form_505x.page_4.field_9",
        type="money",
        blank="zero",
    )
    return value(
        orig + change,
        evidence=[
            embedded("2.\tTaxes.. . . . . . . . . . . . . . . . . . . 2."),
            embedded("C. Corrected amount"),
            instruction(
                "md.source_documents.2025_form_505x.section_0011",
                "enter the corrected amounts in Column C.",
            ),
            instruction(
                "md.source_documents.2025_form_505x.section_0011",
                "For Column C, add\nthe increase in Column B to the amount in Column A, or subtract\nthe Column B decrease from Column A. For any item you do not\nchange, enter the amount from Column A in Column C.",
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_4.field_8",
    type="money",
    mode="user_entry",
)
def original_taxes_deduction(context):
    amount = fact(
        context,
        "itemized_taxes_original",
        type="money",
        label="2. Taxes.. - A. As originally reported or as previously adjusted",
        description="Taxes deduction as originally reported or as previously adjusted",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("2.\tTaxes.. . . . . . . . . . . . . . . . . . . 2."),
                embedded("A. As originally reported"),
                embedded("or as previously adjusted"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("2.\tTaxes.. . . . . . . . . . . . . . . . . . . 2."),
            embedded("A. As originally reported"),
            embedded("or as previously adjusted"),
            instruction(
                "md.source_documents.2025_form_505x.section_0011",
                "If you itemized deductions, enter your original or previously\nadjusted amounts in Column A.",
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_4.field_9",
    type="money",
    mode="user_entry",
)
def net_change_taxes_deduction(context):
    amount = fact(
        context,
        "itemized_taxes_net_change",
        type="money",
        label="2. Taxes.. - B. Net increase or decrease ( - )",
        description="Net increase or decrease in taxes deduction",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("2.\tTaxes.. . . . . . . . . . . . . . . . . . . 2."),
                embedded("B. Net increase"),
                embedded("or decrease ( - )"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("2.\tTaxes.. . . . . . . . . . . . . . . . . . . 2."),
            embedded("B. Net increase"),
            embedded("or decrease ( - )"),
            instruction(
                "md.source_documents.2025_form_505x.section_0011",
                "Enter any increase (or decrease)\nin Column B",
            ),
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505x.page_4.field_10",
    type="money",
    mode="user_entry",
)
def original_interest_deduction(context):
    amount = fact(
        context,
        "itemized_interest_original",
        type="money",
        label="3. Interest - A. As originally reported or as previously adjusted",
        description="Interest deduction as originally reported or as previously adjusted",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("3.\tInterest . . . . . . . . . . . . . . . . . . 3."),
                embedded("A. As originally reported"),
                embedded("or as previously adjusted"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("3.\tInterest . . . . . . . . . . . . . . . . . . 3."),
            embedded("A. As originally reported"),
            embedded("or as previously adjusted"),
            instruction(
                "md.source_documents.2025_form_505x.section_0011",
                "If you itemized deductions, enter your original or previously\nadjusted amounts in Column A.",
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_4.field_11",
    type="money",
    mode="user_entry",
)
def net_change_interest_deduction(context):
    amount = fact(
        context,
        "itemized_interest_net_change",
        type="money",
        label="3. Interest - B. Net increase or decrease ( - )",
        description="Net increase or decrease in interest deduction",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("3.\tInterest . . . . . . . . . . . . . . . . . . 3."),
                embedded("B. Net increase"),
                embedded("or decrease ( - )"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("3.\tInterest . . . . . . . . . . . . . . . . . . 3."),
            embedded("B. Net increase"),
            embedded("or decrease ( - )"),
            instruction(
                "md.source_documents.2025_form_505x.section_0011",
                "Enter any increase (or decrease)\nin Column B",
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_4.field_12",
    type="money",
    mode="calculated",
    provides="corrected_interest_deduction",
)
def corrected_interest_deduction(context):
    col_a = field(
        context,
        "md.source_documents.2025_form_505x.page_4.field_10",
        type="money",
    )
    col_b = field(
        context,
        "md.source_documents.2025_form_505x.page_4.field_11",
        type="money",
    )
    if col_a is None and col_b is None:
        return no_value(
            evidence=[
                embedded("3.\tInterest . . . . . . . . . . . . . . . . . . 3."),
                embedded("C. Corrected amount"),
            ]
        )
    orig = field(
        context,
        "md.source_documents.2025_form_505x.page_4.field_10",
        type="money",
        blank="zero",
    )
    change = field(
        context,
        "md.source_documents.2025_form_505x.page_4.field_11",
        type="money",
        blank="zero",
    )
    return value(
        orig + change,
        evidence=[
            embedded("3.\tInterest . . . . . . . . . . . . . . . . . . 3."),
            embedded("C. Corrected amount"),
            instruction(
                "md.source_documents.2025_form_505x.section_0011",
                "enter the corrected amounts in Column C.",
            ),
            instruction(
                "md.source_documents.2025_form_505x.section_0011",
                "For Column C, add\nthe increase in Column B to the amount in Column A, or subtract\nthe Column B decrease from Column A. For any item you do not\nchange, enter the amount from Column A in Column C.",
            ),
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505x.page_4.field_13",
    type="money",
    mode="user_entry",
)
def original_contributions_deduction(context):
    amount = fact(
        context,
        "itemized_contributions_original",
        type="money",
        label="4. Contributions - A. As originally reported or as previously adjusted",
        description="Contributions deduction as originally reported or as previously adjusted",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("4.\tContributions . . . . . . . . . . . . . . . . 4."),
                embedded("A. As originally reported"),
                embedded("or as previously adjusted"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("4.\tContributions . . . . . . . . . . . . . . . . 4."),
            embedded("A. As originally reported"),
            embedded("or as previously adjusted"),
            instruction(
                "md.source_documents.2025_form_505x.section_0011",
                "If you itemized deductions, enter your original or previously\nadjusted amounts in Column A.",
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_4.field_14",
    type="money",
    mode="user_entry",
)
def net_change_contributions_deduction(context):
    amount = fact(
        context,
        "itemized_contributions_net_change",
        type="money",
        label="4. Contributions - B. Net increase or decrease ( - )",
        description="Net increase or decrease in contributions deduction",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("4.\tContributions . . . . . . . . . . . . . . . . 4."),
                embedded("B. Net increase"),
                embedded("or decrease ( - )"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("4.\tContributions . . . . . . . . . . . . . . . . 4."),
            embedded("B. Net increase"),
            embedded("or decrease ( - )"),
            instruction(
                "md.source_documents.2025_form_505x.section_0011",
                "Enter any increase (or decrease)\nin Column B",
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_4.field_15",
    type="money",
    mode="calculated",
    provides="corrected_contributions_deduction",
)
def corrected_contributions_deduction(context):
    col_a = field(
        context,
        "md.source_documents.2025_form_505x.page_4.field_13",
        type="money",
    )
    col_b = field(
        context,
        "md.source_documents.2025_form_505x.page_4.field_14",
        type="money",
    )
    if col_a is None and col_b is None:
        return no_value(
            evidence=[
                embedded("4.\tContributions . . . . . . . . . . . . . . . . 4."),
                embedded("C. Corrected amount"),
            ]
        )
    orig = field(
        context,
        "md.source_documents.2025_form_505x.page_4.field_13",
        type="money",
        blank="zero",
    )
    change = field(
        context,
        "md.source_documents.2025_form_505x.page_4.field_14",
        type="money",
        blank="zero",
    )
    return value(
        orig + change,
        evidence=[
            embedded("4.\tContributions . . . . . . . . . . . . . . . . 4."),
            embedded("C. Corrected amount"),
            instruction(
                "md.source_documents.2025_form_505x.section_0011",
                "enter the corrected amounts in Column C.",
            ),
            instruction(
                "md.source_documents.2025_form_505x.section_0011",
                "For Column C, add\nthe increase in Column B to the amount in Column A, or subtract\nthe Column B decrease from Column A. For any item you do not\nchange, enter the amount from Column A in Column C.",
            ),
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505x.page_4.field_16",
    type="money",
    mode="user_entry",
)
def original_casualty_or_theft_losses(context):
    amount = fact(
        context,
        "casualty_or_theft_losses_original",
        type="money",
        label="5. Casualty or theft losses.. - A. As originally reported or as previously adjusted",
        description="Casualty or theft losses as originally reported or as previously adjusted",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("5.\tCasualty or theft losses.. . . . . . . . . . . 5."),
                embedded("A. As originally reported"),
                embedded("or as previously adjusted"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("5.\tCasualty or theft losses.. . . . . . . . . . . 5."),
            embedded("A. As originally reported"),
            embedded("or as previously adjusted"),
            instruction(
                "md.source_documents.2025_form_505x.section_0011",
                "If you itemized deductions, enter your original or previously\nadjusted amounts in Column A.",
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_4.field_17",
    type="money",
    mode="user_entry",
)
def net_change_casualty_or_theft_losses(context):
    amount = fact(
        context,
        "casualty_or_theft_losses_net_change",
        type="money",
        label="5. Casualty or theft losses.. - B. Net increase or decrease ( - )",
        description="Net increase or decrease in casualty or theft losses",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("5.\tCasualty or theft losses.. . . . . . . . . . . 5."),
                embedded("B. Net increase"),
                embedded("or decrease ( - )"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("5.\tCasualty or theft losses.. . . . . . . . . . . 5."),
            embedded("B. Net increase"),
            embedded("or decrease ( - )"),
            instruction(
                "md.source_documents.2025_form_505x.section_0011",
                "Enter any increase (or decrease)\nin Column B",
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_4.field_18",
    type="money",
    mode="calculated",
    provides="corrected_casualty_or_theft_losses",
)
def corrected_casualty_or_theft_losses(context):
    col_a = field(
        context,
        "md.source_documents.2025_form_505x.page_4.field_16",
        type="money",
    )
    col_b = field(
        context,
        "md.source_documents.2025_form_505x.page_4.field_17",
        type="money",
    )
    if col_a is None and col_b is None:
        return no_value(
            evidence=[
                embedded("5.\tCasualty or theft losses.. . . . . . . . . . . 5."),
                embedded("C. Corrected amount"),
            ]
        )
    orig = field(
        context,
        "md.source_documents.2025_form_505x.page_4.field_16",
        type="money",
        blank="zero",
    )
    change = field(
        context,
        "md.source_documents.2025_form_505x.page_4.field_17",
        type="money",
        blank="zero",
    )
    return value(
        orig + change,
        evidence=[
            embedded("5.\tCasualty or theft losses.. . . . . . . . . . . 5."),
            embedded("C. Corrected amount"),
            instruction(
                "md.source_documents.2025_form_505x.section_0011",
                "enter the corrected amounts in Column C.",
            ),
            instruction(
                "md.source_documents.2025_form_505x.section_0011",
                "For Column C, add\nthe increase in Column B to the amount in Column A, or subtract\nthe Column B decrease from Column A. For any item you do not\nchange, enter the amount from Column A in Column C.",
            ),
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505x.page_4.field_19",
    type="money",
    mode="calculated",
    provides="corrected_miscellaneous_deductions",
)
def corrected_miscellaneous_deductions(context):
    col_a = field(
        context,
        "md.source_documents.2025_form_505x.page_4.field_20",
        type="money",
    )
    col_b = field(
        context,
        "md.source_documents.2025_form_505x.page_4.field_21",
        type="money",
    )
    if col_a is None and col_b is None:
        return no_value(
            evidence=[
                embedded("6.\tMiscellaneous. . . . . . . . . . . . . . . . 6."),
                embedded("C. Corrected amount"),
            ]
        )
    orig = field(
        context,
        "md.source_documents.2025_form_505x.page_4.field_20",
        type="money",
        blank="zero",
    )
    change = field(
        context,
        "md.source_documents.2025_form_505x.page_4.field_21",
        type="money",
        blank="zero",
    )
    return value(
        orig + change,
        evidence=[
            embedded("6.\tMiscellaneous. . . . . . . . . . . . . . . . 6."),
            embedded("C. Corrected amount"),
            instruction(
                "md.source_documents.2025_form_505x.section_0011",
                "enter the corrected amounts in Column C.",
            ),
            instruction(
                "md.source_documents.2025_form_505x.section_0011",
                "For Column C, add\nthe increase in Column B to the amount in Column A, or subtract\nthe Column B decrease from Column A. For any item you do not\nchange, enter the amount from Column A in Column C.",
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_4.field_20",
    type="money",
    mode="user_entry",
)
def original_miscellaneous_deductions(context):
    amount = fact(
        context,
        "miscellaneous_deductions_original",
        type="money",
        label="6. Miscellaneous. - A. As originally reported or as previously adjusted",
        description="Miscellaneous deductions as originally reported or as previously adjusted",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("6.\tMiscellaneous. . . . . . . . . . . . . . . . 6."),
                embedded("A. As originally reported"),
                embedded("or as previously adjusted"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("6.\tMiscellaneous. . . . . . . . . . . . . . . . 6."),
            embedded("A. As originally reported"),
            embedded("or as previously adjusted"),
            instruction(
                "md.source_documents.2025_form_505x.section_0011",
                "If you itemized deductions, enter your original or previously\nadjusted amounts in Column A.",
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_4.field_21",
    type="money",
    mode="user_entry",
)
def net_change_miscellaneous_deductions(context):
    amount = fact(
        context,
        "miscellaneous_deductions_net_change",
        type="money",
        label="6. Miscellaneous. - B. Net increase or decrease ( - )",
        description="Net increase or decrease in miscellaneous deductions",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("6.\tMiscellaneous. . . . . . . . . . . . . . . . 6."),
                embedded("B. Net increase"),
                embedded("or decrease ( - )"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("6.\tMiscellaneous. . . . . . . . . . . . . . . . 6."),
            embedded("B. Net increase"),
            embedded("or decrease ( - )"),
            instruction(
                "md.source_documents.2025_form_505x.section_0011",
                "Enter any increase (or decrease)\nin Column B",
            ),
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505x.page_4.field_22",
    type="money",
    mode="user_entry",
)
def net_change_total_federal_itemized_deductions(context):
    amount = fact(
        context,
        "total_federal_itemized_deductions_net_change",
        type="money",
        label="7. Enter total itemized deductions from federal Schedule A. - B. Net increase or decrease ( - )",
        description="Net increase or decrease in total itemized deductions from federal Schedule A",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("7.\tEnter total itemized deductions from federal Schedule A.► 7."),
                embedded("B. Net increase"),
                embedded("or decrease ( - )"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("7.\tEnter total itemized deductions from federal Schedule A.► 7."),
            embedded("B. Net increase"),
            embedded("or decrease ( - )"),
            instruction(
                "md.source_documents.2025_form_505x.section_0011",
                "Enter any increase (or decrease)\nin Column B",
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_4.field_23",
    type="money",
    mode="user_entry",
)
def original_total_federal_itemized_deductions(context):
    amount = fact(
        context,
        "total_federal_itemized_deductions_original",
        type="money",
        label="7. Enter total itemized deductions from federal Schedule A. - A. As originally reported or as previously adjusted",
        description="Total itemized deductions from federal Schedule A as originally reported or as previously adjusted",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("7.\tEnter total itemized deductions from federal Schedule A.► 7."),
                embedded("A. As originally reported"),
                embedded("or as previously adjusted"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("7.\tEnter total itemized deductions from federal Schedule A.► 7."),
            embedded("A. As originally reported"),
            embedded("or as previously adjusted"),
            instruction(
                "md.source_documents.2025_form_505x.section_0011",
                "If you itemized deductions, enter your original or previously\nadjusted amounts in Column A.",
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_4.field_24",
    type="money",
    mode="calculated",
    provides="corrected_total_federal_itemized_deductions",
)
def corrected_total_federal_itemized_deductions(context):
    col_a = field(
        context,
        "md.source_documents.2025_form_505x.page_4.field_23",
        type="money",
    )
    col_b = field(
        context,
        "md.source_documents.2025_form_505x.page_4.field_22",
        type="money",
    )
    if col_a is None and col_b is None:
        return no_value(
            evidence=[
                embedded("7.\tEnter total itemized deductions from federal Schedule A.► 7."),
                embedded("C. Corrected amount"),
            ]
        )
    orig = field(
        context,
        "md.source_documents.2025_form_505x.page_4.field_23",
        type="money",
        blank="zero",
    )
    change = field(
        context,
        "md.source_documents.2025_form_505x.page_4.field_22",
        type="money",
        blank="zero",
    )
    return value(
        orig + change,
        evidence=[
            embedded("7.\tEnter total itemized deductions from federal Schedule A.► 7."),
            embedded("C. Corrected amount"),
            instruction(
                "md.source_documents.2025_form_505x.section_0011",
                "enter the corrected amounts in Column C.",
            ),
            instruction(
                "md.source_documents.2025_form_505x.section_0011",
                "For Column C, add\nthe increase in Column B to the amount in Column A, or subtract\nthe Column B decrease from Column A. For any item you do not\nchange, enter the amount from Column A in Column C.",
            ),
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505x.page_4.field_25",
    type="money",
    mode="user_entry",
)
def net_change_state_and_local_taxes_deduction(context):
    amount = fact(
        context,
        "itemized_state_and_local_income_taxes_net_change",
        type="money",
        label="8. Enter state and local income taxes included on Line 2 or from worksheet (See Instruction 4.). - B. Net increase or decrease ( - )",
        description="Net increase or decrease in state and local income taxes included on Line 2 or from worksheet",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("8.\tEnter state and local income taxes included on"),
                embedded("Line 2 or from worksheet (See Instruction 4.). . . . ► 8."),
                embedded("B. Net increase"),
                embedded("or decrease ( - )"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("8.\tEnter state and local income taxes included on"),
            embedded("Line 2 or from worksheet (See Instruction 4.). . . . ► 8."),
            embedded("B. Net increase"),
            embedded("or decrease ( - )"),
            instruction(
                "md.source_documents.2025_form_505x.section_0011",
                "Enter any increase (or decrease)\nin Column B",
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_4.field_26",
    type="money",
    mode="user_entry",
)
def original_state_and_local_taxes_deduction(context):
    amount = fact(
        context,
        "itemized_state_and_local_income_taxes_original",
        type="money",
        label="8. Enter state and local income taxes included on Line 2 or from worksheet (See Instruction 4.). - A. As originally reported or as previously adjusted",
        description="State and local income taxes included on Line 2 or from worksheet as originally reported or as previously adjusted",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("8.\tEnter state and local income taxes included on"),
                embedded("Line 2 or from worksheet (See Instruction 4.). . . . ► 8."),
                embedded("A. As originally reported"),
                embedded("or as previously adjusted"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("8.\tEnter state and local income taxes included on"),
            embedded("Line 2 or from worksheet (See Instruction 4.). . . . ► 8."),
            embedded("A. As originally reported"),
            embedded("or as previously adjusted"),
            instruction(
                "md.source_documents.2025_form_505x.section_0011",
                "If you itemized deductions, enter your original or previously\nadjusted amounts in Column A.",
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_4.field_27",
    type="money",
    mode="calculated",
    provides="corrected_state_and_local_taxes_deduction",
)
def corrected_state_and_local_taxes_deduction(context):
    col_a = field(
        context,
        "md.source_documents.2025_form_505x.page_4.field_26",
        type="money",
    )
    col_b = field(
        context,
        "md.source_documents.2025_form_505x.page_4.field_25",
        type="money",
    )
    if col_a is None and col_b is None:
        return no_value(
            evidence=[
                embedded("8.\tEnter state and local income taxes included on"),
                embedded("Line 2 or from worksheet (See Instruction 4.). . . . ► 8."),
                embedded("C. Corrected amount"),
            ]
        )
    orig = field(
        context,
        "md.source_documents.2025_form_505x.page_4.field_26",
        type="money",
        blank="zero",
    )
    change = field(
        context,
        "md.source_documents.2025_form_505x.page_4.field_25",
        type="money",
        blank="zero",
    )
    return value(
        orig + change,
        evidence=[
            embedded("8.\tEnter state and local income taxes included on"),
            embedded("Line 2 or from worksheet (See Instruction 4.). . . . ► 8."),
            embedded("C. Corrected amount"),
            instruction(
                "md.source_documents.2025_form_505x.section_0011",
                "enter the corrected amounts in Column C.",
            ),
            instruction(
                "md.source_documents.2025_form_505x.section_0011",
                "For Column C, add\nthe increase in Column B to the amount in Column A, or subtract\nthe Column B decrease from Column A. For any item you do not\nchange, enter the amount from Column A in Column C.",
            ),
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505x.page_4.field_28",
    type="money",
    mode="calculated",
    provides="net_change_itemized_deduction_phaseout_amount",
)
def net_change_itemized_deduction_phaseout_amount(context):
    col_a = field(
        context,
        "md.source_documents.2025_form_505x.page_4.field_29",
        type="money",
    )
    col_c = field(
        context,
        "md.source_documents.2025_form_505x.page_4.field_30",
        type="money",
    )
    if col_a is None and col_c is None:
        return no_value(
            evidence=[
                embedded("9.\tItemized deduction phaseout amount"),
                embedded("B. Net increase"),
                embedded("or decrease ( - )"),
            ]
        )
    a_val = field(
        context,
        "md.source_documents.2025_form_505x.page_4.field_29",
        type="money",
        blank="zero",
    )
    c_val = field(
        context,
        "md.source_documents.2025_form_505x.page_4.field_30",
        type="money",
        blank="zero",
    )
    return value(
        c_val - a_val,
        evidence=[
            embedded("9.\tItemized deduction phaseout amount"),
            embedded("B. Net increase"),
            embedded("or decrease ( - )"),
            instruction(
                "md.source_documents.2025_form_505x.section_0011",
                "In Column B, enter the net increase or net decrease for each line\nyou are changing.",
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_4.field_29",
    type="money",
    mode="user_entry",
)
def original_itemized_deduction_phaseout_amount(context):
    amount = fact(
        context,
        "itemized_deduction_phaseout_amount_original",
        type="money",
        label="Itemized deduction phaseout amount as originally reported or previously adjusted",
        description="Itemized deduction phaseout amount as originally reported or as previously adjusted",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("9.\tItemized deduction phaseout amount"),
                embedded("(See Instruction 16 of the nonresident instructions.). . 9."),
                embedded("A. As originally reported"),
                embedded("or as previously adjusted"),
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("9.\tItemized deduction phaseout amount"),
            embedded("(See Instruction 16 of the nonresident instructions.). . 9."),
            embedded("A. As originally reported"),
            embedded("or as previously adjusted"),
            instruction(
                "md.source_documents.2025_form_505x.section_0011",
                "If you itemized deductions, enter your original or previously\nadjusted amounts in Column A.",
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_4.field_30",
    type="money",
    mode="calculated",
    provides="corrected_itemized_deduction_phaseout_amount",
)
def corrected_itemized_deduction_phaseout_amount(context):
    no_changes = field(
        context,
        "md.source_documents.2025_form_505x.page_4.field_3",
        type="boolean",
    )
    if no_changes:
        col_a = field(
            context,
            "md.source_documents.2025_form_505x.page_4.field_29",
            type="money",
        )
        if col_a is None:
            return no_value(
                evidence=[
                    embedded("9.\tItemized deduction phaseout amount"),
                    embedded("C. Corrected amount"),
                ]
            )
        return value(
            col_a,
            evidence=[
                instruction(
                    "md.source_documents.2025_form_505x.section_0011",
                    "For any item you do not\nchange, enter the amount from Column A in Column C.",
                ),
                embedded("9.\tItemized deduction phaseout amount"),
                embedded("C. Corrected amount"),
            ],
        )

    fagi = field(
        context,
        "md.source_documents.2025_form_505x.page_2.field_5",
        type="money",
    )
    if fagi is None:
        return no_value(
            evidence=[
                embedded("9.\tItemized deduction phaseout amount"),
                embedded("C. Corrected amount"),
            ]
        )

    status = choice(
        context,
        "amended_filing_status",
        label="Amended filing status",
        description="Change of filing status for amended return",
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
        threshold = dollars(100000)
        source = instruction(
            "md.source_documents.2025_form_505x.section_0011",
            "($100,000 for married individuals filing separately)",
        )
    else:
        threshold = dollars(200000)
        source = instruction(
            "md.source_documents.2025_form_505x.section_0011",
            "If your federal adjusted gross income exceeds $200,000",
        )

    if fagi <= threshold:
        return value(
            dollars(0),
            evidence=[
                source,
                embedded("9.\tItemized deduction phaseout amount"),
                embedded("C. Corrected amount"),
            ],
        )

    worksheet_phaseout = fact(
        context,
        "worksheet_16a_itemized_deduction_phaseout",
        type="money",
        label="Itemized deduction phaseout from Worksheet 16A (2025 Maryland Nonresident Income Tax Return Instructions)",
        description="Itemized deduction phaseout amount from Worksheet 16A in the 2025 Nonresident Income Tax Return Instructions",
    )
    if worksheet_phaseout is None:
        return no_value(
            evidence=[
                source,
                embedded("9.\tItemized deduction phaseout amount"),
                embedded("C. Corrected amount"),
            ]
        )
    return value(
        max(dollars(0), worksheet_phaseout),
        evidence=[
            source,
            instruction(
                "md.source_documents.2025_form_505x.section_0011",
                "then your\nitemized deduction is subject to phaseout.",
            ),
            embedded("9.\tItemized deduction phaseout amount"),
            embedded("C. Corrected amount"),
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505x.page_4.field_31",
    type="money",
    mode="calculated",
    provides="original_net_itemized_deductions",
)
def original_net_itemized_deductions(context):
    line_7_a = field(
        context,
        "md.source_documents.2025_form_505x.page_4.field_23",
        type="money",
    )
    line_8_a = field(
        context,
        "md.source_documents.2025_form_505x.page_4.field_26",
        type="money",
        blank="zero",
    )
    line_9_a = field(
        context,
        "md.source_documents.2025_form_505x.page_4.field_29",
        type="money",
        blank="zero",
    )
    if line_7_a is None:
        return no_value(
            evidence=[
                embedded("10."),
                embedded("Net deductions (Subtract Lines 8 and 9 from Line 7.)."),
                embedded("A. As originally reported"),
                embedded("or as previously adjusted"),
            ]
        )
    return value(
        line_7_a - line_8_a - line_9_a,
        evidence=[
            embedded("10."),
            embedded("Net deductions (Subtract Lines 8 and 9 from Line 7.)."),
            embedded("A. As originally reported"),
            embedded("or as previously adjusted"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_4.field_32",
    type="money",
    mode="calculated",
    provides="net_change_net_itemized_deductions",
)
def net_change_net_itemized_deductions(context):
    line_7_b = field(
        context,
        "md.source_documents.2025_form_505x.page_4.field_22",
        type="money",
    )
    line_8_b = field(
        context,
        "md.source_documents.2025_form_505x.page_4.field_25",
        type="money",
    )
    line_9_b = field(
        context,
        "md.source_documents.2025_form_505x.page_4.field_28",
        type="money",
    )
    if line_7_b is None and line_8_b is None and line_9_b is None:
        return no_value(
            evidence=[
                embedded("10."),
                embedded("Net deductions (Subtract Lines 8 and 9 from Line 7.)."),
                embedded("B. Net increase"),
                embedded("or decrease ( - )"),
            ]
        )
    b7 = field(
        context,
        "md.source_documents.2025_form_505x.page_4.field_22",
        type="money",
        blank="zero",
    )
    b8 = field(
        context,
        "md.source_documents.2025_form_505x.page_4.field_25",
        type="money",
        blank="zero",
    )
    b9 = field(
        context,
        "md.source_documents.2025_form_505x.page_4.field_28",
        type="money",
        blank="zero",
    )
    return value(
        b7 - b8 - b9,
        evidence=[
            embedded("10."),
            embedded("Net deductions (Subtract Lines 8 and 9 from Line 7.)."),
            embedded("B. Net increase"),
            embedded("or decrease ( - )"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_4.field_33",
    type="money",
    mode="calculated",
    provides="corrected_net_itemized_deductions",
)
def corrected_net_itemized_deductions(context):
    line_7_c = field(
        context,
        "md.source_documents.2025_form_505x.page_4.field_24",
        type="money",
    )
    line_8_c = field(
        context,
        "md.source_documents.2025_form_505x.page_4.field_27",
        type="money",
        blank="zero",
    )
    line_9_c = field(
        context,
        "md.source_documents.2025_form_505x.page_4.field_30",
        type="money",
        blank="zero",
    )
    if line_7_c is None:
        return no_value(
            evidence=[
                embedded("10."),
                embedded("Net deductions (Subtract Lines 8 and 9 from Line 7.)."),
                embedded("C. Corrected amount"),
            ]
        )
    return value(
        line_7_c - line_8_c - line_9_c,
        evidence=[
            embedded("10."),
            embedded("Net deductions (Subtract Lines 8 and 9 from Line 7.)."),
            embedded("C. Corrected amount"),
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505x.page_4.field_34",
    type="text",
    mode="user_entry",
)
def original_agi_factor_integer(context):
    val = fact(
        context,
        "original_agi_factor.integer",
        type="text",
        label="11. AGI factor (See Instruction 14 of the nonresident instructions.) - A. As originally reported or as previously adjusted (integer)",
        description="AGI factor integer as originally reported or as previously adjusted",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("nonresident instructions.) . . . . . . . . . . . 11."),
                embedded("A. As originally reported"),
                embedded("or as previously adjusted"),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("nonresident instructions.) . . . . . . . . . . . 11."),
            embedded("A. As originally reported"),
            embedded("or as previously adjusted"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_4.field_35",
    type="text",
    mode="calculated",
    provides="corrected_agi_factor_integer",
)
def corrected_agi_factor_integer(context):
    no_changes = field(
        context,
        "md.source_documents.2025_form_505x.page_4.field_3",
        type="boolean",
    )
    if no_changes:
        orig = field(
            context,
            "md.source_documents.2025_form_505x.page_4.field_34",
            type="text",
        )
        if orig is not None:
            return value(
                orig,
                evidence=[
                    embedded(
                        "II. ITEMIZED DEDUCTIONS: If you itemized deductions on your Maryland return, you must complete the following. If there are no changes to the"
                    ),
                    embedded(
                        "amounts claimed on your original Maryland return, check here and complete Column A and Line 11 of Column C."
                    ),
                    embedded("nonresident instructions.) . . . . . . . . . . . 11."),
                    embedded("C. Corrected amount"),
                ],
            )

    factor_int = semantic_value(
        context,
        "maryland_income_factor_integer_part",
        type="text",
    )
    if factor_int is not None:
        return value(
            factor_int,
            evidence=[
                instruction(
                    "md.source_documents.2025_form_505x.section_0011",
                    "On Line 11, enter the adjusted gross income factor from the\nworksheet in Instruction 5.",
                ),
                embedded("nonresident instructions.) . . . . . . . . . . . 11."),
                embedded("C. Corrected amount"),
            ],
        )

    return no_value(
        evidence=[
            embedded("nonresident instructions.) . . . . . . . . . . . 11."),
            embedded("C. Corrected amount"),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_4.field_36",
    type="text",
    mode="calculated",
    provides="net_change_agi_factor_decimal",
)
def net_change_agi_factor_decimal(context):
    return no_value(
        evidence=[
            instruction(
                "md.source_documents.2025_form_505x.section_0011",
                "On Line 11, enter the adjusted gross income factor from the\nworksheet in Instruction 5.",
            ),
            embedded("nonresident instructions.) . . . . . . . . . . . 11."),
            embedded("B. Net increase"),
            embedded("or decrease ( - )"),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_4.field_37",
    type="text",
    mode="user_entry",
)
def original_agi_factor_decimal(context):
    val = fact(
        context,
        "original_agi_factor.decimal",
        type="text",
        label="11. AGI factor (See Instruction 14 of the nonresident instructions.) - A. As originally reported or as previously adjusted (decimal)",
        description="AGI factor decimal as originally reported or as previously adjusted",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("nonresident instructions.) . . . . . . . . . . . 11."),
                embedded("A. As originally reported"),
                embedded("or as previously adjusted"),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("nonresident instructions.) . . . . . . . . . . . 11."),
            embedded("A. As originally reported"),
            embedded("or as previously adjusted"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_4.field_38",
    type="text",
    mode="calculated",
    provides="corrected_agi_factor_decimal",
)
def corrected_agi_factor_decimal(context):
    no_changes = field(
        context,
        "md.source_documents.2025_form_505x.page_4.field_3",
        type="boolean",
    )
    if no_changes:
        orig = field(
            context,
            "md.source_documents.2025_form_505x.page_4.field_37",
            type="text",
        )
        if orig is not None:
            return value(
                orig,
                evidence=[
                    embedded(
                        "II. ITEMIZED DEDUCTIONS: If you itemized deductions on your Maryland return, you must complete the following. If there are no changes to the"
                    ),
                    embedded(
                        "amounts claimed on your original Maryland return, check here and complete Column A and Line 11 of Column C."
                    ),
                    embedded("nonresident instructions.) . . . . . . . . . . . 11."),
                    embedded("C. Corrected amount"),
                ],
            )

    factor_dec = semantic_value(
        context,
        "maryland_income_factor_decimal_part",
        type="text",
    )
    if factor_dec is not None:
        return value(
            factor_dec,
            evidence=[
                instruction(
                    "md.source_documents.2025_form_505x.section_0011",
                    "On Line 11, enter the adjusted gross income factor from the\nworksheet in Instruction 5.",
                ),
                embedded("nonresident instructions.) . . . . . . . . . . . 11."),
                embedded("C. Corrected amount"),
            ],
        )

    return no_value(
        evidence=[
            embedded("nonresident instructions.) . . . . . . . . . . . 11."),
            embedded("C. Corrected amount"),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_4.field_39",
    type="text",
    mode="calculated",
    provides="net_change_agi_factor_integer",
)
def net_change_agi_factor_integer(context):
    return no_value(
        evidence=[
            instruction(
                "md.source_documents.2025_form_505x.section_0011",
                "On Line 11, enter the adjusted gross income factor from the\nworksheet in Instruction 5.",
            ),
            embedded("nonresident instructions.) . . . . . . . . . . . 11."),
            embedded("B. Net increase"),
            embedded("or decrease ( - )"),
        ]
    )

@field_rule(
    target="md.source_documents.2025_form_505x.page_4.field_40",
    type="money",
    mode="calculated",
    provides="corrected_total_maryland_deductions",
)
def corrected_total_maryland_deductions(context):
    no_changes = field(
        context,
        "md.source_documents.2025_form_505x.page_4.field_3",
        type="boolean",
    )
    if no_changes:
        col_a = field(
            context,
            "md.source_documents.2025_form_505x.page_2.field_28",
            type="money",
        )
        if col_a is not None:
            return value(
                col_a,
                evidence=[
                    instruction(
                        "md.source_documents.2025_form_505x.section_0011",
                        "For any item you do not\nchange, enter the amount from Column A in Column C.",
                    ),
                    embedded("12. Total Maryland deductions (Multiply Line 10 by Line 11.)"),
                    embedded("(Enter on page 2, in each appropriate column of Line 6.).12."),
                    embedded("C. Corrected amount"),
                ],
            )
    itemized_amt = semantic_value(
        context,
        "itemized_deductions_amount",
        type="money",
    )
    if itemized_amt is not None:
        return value(
            itemized_amt,
            evidence=[
                instruction(
                    "md.source_documents.2025_form_505x.section_0011",
                    "Be sure to attach\nrevised Form 505NR and any other required schedules or forms.",
                ),
                embedded("12. Total Maryland deductions (Multiply Line 10 by Line 11.)"),
                embedded("(Enter on page 2, in each appropriate column of Line 6.).12."),
                embedded("C. Corrected amount"),
            ],
        )
    return no_value(
        evidence=[
            embedded("12. Total Maryland deductions (Multiply Line 10 by Line 11.)"),
            embedded("(Enter on page 2, in each appropriate column of Line 6.).12."),
            embedded("C. Corrected amount"),
        ]
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_4.field_41",
    type="money",
    mode="calculated",
    provides="original_total_maryland_deductions",
)
def original_total_maryland_deductions(context):
    orig = field(
        context,
        "md.source_documents.2025_form_505x.page_2.field_28",
        type="money",
    )
    if orig is None:
        return no_value(
            evidence=[
                embedded("12. Total Maryland deductions (Multiply Line 10 by Line 11.)"),
                embedded("(Enter on page 2, in each appropriate column of Line 6.).12."),
                embedded("A. As originally reported"),
                embedded("or as previously adjusted"),
            ]
        )
    return value(
        orig,
        evidence=[
            embedded("12. Total Maryland deductions (Multiply Line 10 by Line 11.)"),
            embedded("(Enter on page 2, in each appropriate column of Line 6.).12."),
            embedded("A. As originally reported"),
            embedded("or as previously adjusted"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_4.field_42",
    type="money",
    mode="calculated",
    provides="net_change_total_maryland_deductions",
)
def net_change_total_maryland_deductions(context):
    col_a = field(
        context,
        "md.source_documents.2025_form_505x.page_4.field_41",
        type="money",
    )
    col_c = field(
        context,
        "md.source_documents.2025_form_505x.page_4.field_40",
        type="money",
    )
    if col_a is None and col_c is None:
        return no_value(
            evidence=[
                embedded("12. Total Maryland deductions (Multiply Line 10 by Line 11.)"),
                embedded("(Enter on page 2, in each appropriate column of Line 6.).12."),
                embedded("B. Net increase"),
                embedded("or decrease ( - )"),
            ]
        )
    a_val = field(
        context,
        "md.source_documents.2025_form_505x.page_4.field_41",
        type="money",
        blank="zero",
    )
    c_val = field(
        context,
        "md.source_documents.2025_form_505x.page_4.field_40",
        type="money",
        blank="zero",
    )
    return value(
        c_val - a_val,
        evidence=[
            instruction(
                "md.source_documents.2025_form_505x.section_0011",
                "In Column B, enter the net increase or net decrease for each line\nyou are changing.",
            ),
            embedded("12. Total Maryland deductions (Multiply Line 10 by Line 11.)"),
            embedded("(Enter on page 2, in each appropriate column of Line 6.).12."),
            embedded("B. Net increase"),
            embedded("or decrease ( - )"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_4.field_43",
    type="text",
    mode="user_entry",
)
def explanation_of_changes(context):
    explanation = fact(
        context,
        "explanation_of_changes",
        type="text",
        label="Explanation of changes",
        description="Explanation of changes to income, deductions, and credits",
    )
    if explanation is None:
        return no_value(
            evidence=[
                embedded("III. EXPLANATION OF CHANGES TO INCOME, DEDUCTIONS AND CREDITS:"),
                embedded("Enter the line number from page 1 and 2 for each"),
                embedded(
                    "item you are changing and give the reason for each change. Attach any required supporting forms and schedules for items changed."
                ),
            ]
        )
    return value(
        explanation,
        evidence=[
            instruction(
                "md.source_documents.2025_form_505x.section_0011",
                "Use this section to provide a detailed explanation of the changes\nbeing made on the amended return. A filing status change must\nbe fully explained here.",
            ),
            embedded("III. EXPLANATION OF CHANGES TO INCOME, DEDUCTIONS AND CREDITS:"),
            embedded("Enter the line number from page 1 and 2 for each"),
            embedded(
                "item you are changing and give the reason for each change. Attach any required supporting forms and schedules for items changed."
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_4.field_44",
    type="boolean",
    mode="user_entry",
)
def authorize_preparer_to_discuss(context):
    authorized = fact(
        context,
        "authorize_preparer_to_discuss",
        type="boolean",
        label="Authorize preparer to discuss return",
        description="Check here if you authorize your preparer to discuss this return with us",
    )
    if authorized is None:
        return no_value(
            evidence=[
                embedded("Check here ► if you authorize your preparer to discuss this return with us."),
            ]
        )
    return value(
        authorized,
        evidence=[
            embedded("Check here ► if you authorize your preparer to discuss this return with us."),
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505x.page_4.field_45",
    type="date",
    mode="user_entry",
)
def taxpayer_signature_date(context):
    sig_date = fact(
        context,
        "taxpayer_signature_date",
        type="date",
        label="Your signature Date",
        description="Date of taxpayer signature",
    )
    if sig_date is None:
        return no_value(
            evidence=[
                embedded("Your signature Date"),
                instruction(
                    "md.source_documents.2025_form_505x.section_0023",
                    "Sign and date your return on page 4 and attach all required\nforms, schedules and statements.",
                ),
            ]
        )
    return value(
        sig_date,
        evidence=[
            embedded("Your signature Date"),
            instruction(
                "md.source_documents.2025_form_505x.section_0023",
                "Sign and date your return on page 4 and attach all required\nforms, schedules and statements.",
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_4.field_46",
    type="date",
    mode="user_entry",
)
def spouse_signature_date(context):
    sig_date = fact(
        context,
        "spouse_signature_date",
        type="date",
        label="Spouse's signature Date",
        description="Date of spouse's signature",
    )
    if sig_date is None:
        return no_value(
            evidence=[
                embedded("Spouse’s signature"),
                embedded("Date"),
                instruction(
                    "md.source_documents.2025_form_505x.section_0023",
                    "Both spouses must sign a joint\nreturn.",
                ),
            ]
        )
    return value(
        sig_date,
        evidence=[
            embedded("Spouse’s signature"),
            embedded("Date"),
            instruction(
                "md.source_documents.2025_form_505x.section_0023",
                "Both spouses must sign a joint\nreturn.",
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_4.field_47",
    type="text",
    mode="user_entry",
)
def taxpayer_daytime_phone(context):
    phone = fact(
        context,
        "taxpayer_daytime_phone",
        type="text",
        label="Taxpayer(s)' Daytime telephone no.",
        description="Taxpayer's daytime telephone number",
    )
    if phone is None:
        return no_value(
            evidence=[
                embedded("Taxpayer(s)' Daytime telephone no."),
            ]
        )
    return value(
        phone,
        evidence=[
            embedded("Taxpayer(s)' Daytime telephone no."),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_4.field_48",
    type="text",
    mode="user_entry",
)
def preparer_or_firm_name(context):
    name = fact(
        context,
        "preparer_or_firm_name",
        type="text",
        label="Printed name of the preparer/Firm's name",
        description="Printed name of the preparer or firm's name",
    )
    if name is None:
        return no_value(
            evidence=[
                embedded("Printed name of the preparer/Firm's name"),
                instruction(
                    "md.source_documents.2025_form_505x.section_0023",
                    "If another person prepared your return, that person must also\nprint name, sign the return and enter their preparer’s tax identi-\nfication number (PTIN).",
                ),
            ]
        )
    return value(
        name,
        evidence=[
            embedded("Printed name of the preparer/Firm's name"),
            instruction(
                "md.source_documents.2025_form_505x.section_0023",
                "If another person prepared your return, that person must also\nprint name, sign the return and enter their preparer’s tax identi-\nfication number (PTIN).",
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_505x.page_4.field_49",
    type="text",
    mode="user_entry",
)
def preparer_or_firm_street_address(context):
    address = fact(
        context,
        "preparer_or_firm_street_address",
        type="text",
        label="Street address of preparer or Firm's address",
        description="Street address of preparer or firm's address",
    )
    if address is None:
        return no_value(
            evidence=[
                embedded("Street address of preparer or Firm's"),
                embedded("address"),
            ]
        )
    return value(
        address,
        evidence=[
            embedded("Street address of preparer or Firm's"),
            embedded("address"),
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505x.page_4.field_50",
    type="text",
    mode="user_entry",
)
def preparer_city_state_zip(context):
    val = fact(
        context,
        "preparer_city_state_zip",
        type="text",
        label="City, State, ZIP Code + 4",
        description="City, state, and ZIP code of preparer or firm",
    )
    if val is None:
        return no_value(evidence=[embedded("City, State, ZIP Code + 4")])
    return value(val, evidence=[embedded("City, State, ZIP Code + 4")])


@field_rule(
    target="md.source_documents.2025_form_505x.page_4.field_51",
    type="text",
    mode="user_entry",
)
def preparer_phone_number(context):
    phone = fact(
        context,
        "preparer_phone_number",
        type="text",
        label="Telephone number of preparer",
        description="Telephone number of paid preparer",
    )
    if phone is None:
        return no_value(evidence=[embedded("Telephone number of preparer")])
    return value(phone, evidence=[embedded("Telephone number of preparer")])


@field_rule(
    target="md.source_documents.2025_form_505x.page_4.field_52",
    type="text",
    mode="user_entry",
)
def preparer_ptin(context):
    ptin = fact(
        context,
        "preparer_ptin",
        type="text",
        label="Preparer's PTIN",
        description="Preparer's tax identification number (PTIN)",
    )
    if ptin is None:
        return no_value(
            evidence=[
                embedded("Preparer’s PTIN (Required by Law)"),
                instruction(
                    "md.source_documents.2025_form_505x.section_0023",
                    "If another person prepared your return, that person must also\nprint name, sign the return and enter their preparer’s tax identi-\nfication number (PTIN).",
                ),
            ]
        )
    return value(
        ptin,
        evidence=[
            embedded("Preparer’s PTIN (Required by Law)"),
            instruction(
                "md.source_documents.2025_form_505x.section_0023",
                "If another person prepared your return, that person must also\nprint name, sign the return and enter their preparer’s tax identi-\nfication number (PTIN).",
            ),
        ],
    )
