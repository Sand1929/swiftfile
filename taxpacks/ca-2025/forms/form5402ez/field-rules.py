@field_rule(target="ca.source_documents.2025_540_2ez.page_1.field_1", type="boolean", mode="user_entry")
def amended_return_checkbox(context):
    amended = fact(
        context,
        "is_amended_return",
        type="boolean",
        label="Check here if this is an AMENDED return.",
    )
    return value(amended, evidence=[embedded("Check here if this is an AMENDED return.")])

@field_rule(target="ca.source_documents.2025_540_2ez.page_1.field_2", type="text", mode="user_entry")
def primary_taxpayer_first_name(context):
    first_name = fact(
        context,
        "taxpayer_first_name",
        type="text",
        label="Your first name",
    )
    return value(first_name, evidence=[embedded("Your first name")])

@field_rule(target="ca.source_documents.2025_540_2ez.page_1.field_3", type="text", mode="user_entry")
def primary_taxpayer_middle_initial(context):
    middle_initial = fact(
        context,
        "middle_initial.primary_taxpayer",
        type="text",
        label="Initial",
    )
    return value(middle_initial, evidence=[embedded("Initial")])

@field_rule(target="ca.source_documents.2025_540_2ez.page_1.field_4", type="text", mode="user_entry")
def primary_taxpayer_last_name(context):
    last_name = fact(
        context,
        "taxpayer_last_name",
        type="text",
        label="Last name",
    )
    return value(last_name, evidence=[embedded("Last name")])

@field_rule(target="ca.source_documents.2025_540_2ez.page_1.field_5", type="text", mode="user_entry")
def primary_taxpayer_name_suffix(context):
    suffix = fact(
        context,
        "name_suffix.primary_taxpayer",
        type="text",
        label="Suffix",
    )
    return value(suffix, evidence=[embedded("Suffix")])

@field_rule(target="ca.source_documents.2025_540_2ez.page_1.field_6", type="text", mode="user_entry")
def primary_taxpayer_ssn_or_itin(context):
    ssn = fact(
        context,
        "ssn_or_itin.occurrence_1",
        type="text",
        label="Your SSN or ITIN",
    )
    return value(ssn, evidence=[embedded("Your SSN or ITIN")])

@field_rule(target="ca.source_documents.2025_540_2ez.page_1.field_7", type="text", mode="user_entry")
def spouse_first_name(context):
    first_name = fact(
        context,
        "spouse_first_name",
        type="text",
        label="If joint tax return, spouse’s/RDP’s first name",
    )
    return value(first_name, evidence=[embedded("If joint tax return, spouse’s/RDP’s first name")])

@field_rule(target="ca.source_documents.2025_540_2ez.page_1.field_8", type="text", mode="user_entry")
def spouse_middle_initial(context):
    middle_initial = fact(
        context,
        "spouse.middle_initial",
        type="text",
        label="Initial",
    )
    return value(middle_initial, evidence=[embedded("Initial")])

@field_rule(target="ca.source_documents.2025_540_2ez.page_1.field_9", type="text", mode="user_entry")
def spouse_last_name(context):
    last_name = fact(
        context,
        "spouse_last_name",
        type="text",
        label="Last name",
    )
    return value(last_name, evidence=[embedded("Last name")])

@field_rule(target="ca.source_documents.2025_540_2ez.page_1.field_10", type="text", mode="user_entry")
def spouse_name_suffix(context):
    suffix = fact(
        context,
        "name_suffix.spouse",
        type="text",
        label="Suffix",
    )
    return value(suffix, evidence=[embedded("Suffix")])

@field_rule(target="ca.source_documents.2025_540_2ez.page_1.field_11", type="text", mode="user_entry")
def spouse_ssn_or_itin(context):
    ssn = fact(
        context,
        "ssn_or_itin.occurrence_2",
        type="text",
        label="Spouse’s/RDP’s SSN or ITIN",
    )
    return value(ssn, evidence=[embedded("Spouse’s/RDP’s SSN or ITIN")])

@field_rule(target="ca.source_documents.2025_540_2ez.page_1.field_12", type="text", mode="user_entry")
def additional_information(context):
    info = fact(
        context,
        "additional_information",
        type="text",
        label="Additional information (see instructions)",
    )
    return value(info, evidence=[embedded("Additional information (see instructions)")])

@field_rule(target="ca.source_documents.2025_540_2ez.page_1.field_13", type="text", mode="user_entry")
def street_address(context):
    addr = fact(
        context,
        "street_address.occurrence_1",
        type="text",
        label="Street address (number and street) or PO box",
    )
    return value(addr, evidence=[embedded("Street address (number and street) or PO box")])

@field_rule(target="ca.source_documents.2025_540_2ez.page_1.field_14", type="text", mode="user_entry")
def apartment_number(context):
    apt = fact(
        context,
        "apartment_number.occurrence_1",
        type="text",
        label="Apt. no/ste. no.",
    )
    return value(apt, evidence=[embedded("Apt. no/ste. no.")])

@field_rule(target="ca.source_documents.2025_540_2ez.page_1.field_15", type="text", mode="user_entry")
def pmb_number(context):
    pmb = fact(
        context,
        "pmb_number",
        type="text",
        label="PMB/private mailbox",
    )
    return value(pmb, evidence=[embedded("PMB/private mailbox")])

@field_rule(target="ca.source_documents.2025_540_2ez.page_1.field_16", type="text", mode="user_entry")
def city(context):
    city_name = fact(
        context,
        "city.occurrence_1",
        type="text",
        label="City (If you have a foreign address, see instructions)",
    )
    return value(city_name, evidence=[embedded("City (If you have a foreign address, see instructions)")])

@field_rule(target="ca.source_documents.2025_540_2ez.page_1.field_17", type="text", mode="user_entry")
def state(context):
    state_code = fact(
        context,
        "state.occurrence_1",
        type="text",
        label="State",
    )
    return value(state_code, evidence=[embedded("State")])

@field_rule(target="ca.source_documents.2025_540_2ez.page_1.field_18", type="text", mode="user_entry")
def zip_code(context):
    postal_code = fact(
        context,
        "zip_code.occurrence_1",
        type="text",
        label="ZIP code",
    )
    return value(postal_code, evidence=[embedded("ZIP code")])

@field_rule(target="ca.source_documents.2025_540_2ez.page_1.field_19", type="text", mode="user_entry")
def foreign_country(context):
    country = fact(
        context,
        "foreign_country",
        type="text",
        label="Foreign country name",
    )
    return value(country, evidence=[embedded("Foreign country name")])

@field_rule(target="ca.source_documents.2025_540_2ez.page_1.field_20", type="text", mode="user_entry")
def foreign_province_or_state(context):
    province = fact(
        context,
        "foreign_province_or_state",
        type="text",
        label="Foreign province/state/county",
    )
    return value(province, evidence=[embedded("Foreign province/state/county")])

@field_rule(target="ca.source_documents.2025_540_2ez.page_1.field_21", type="date", mode="user_entry")
def primary_taxpayer_date_of_birth(context):
    dob = fact(
        context,
        "taxpayer_date_of_birth",
        type="date",
        label="Your date of birth",
        description="Your date of birth (mm/dd/yyyy).",
    )
    return value(
        dob,
        evidence=[
            embedded("Your DOB (mm/dd/yyyy)"),
            instruction(
                "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0011",
                "Enter your DOB (mm/dd/yyyy) in the spaces provided.",
            ),
        ],
    )


@field_rule(target="ca.source_documents.2025_540_2ez.page_1.field_22", type="date", mode="user_entry")
def spouse_date_of_birth(context):
    dob = fact(
        context,
        "spouse_date_of_birth",
        type="date",
        label="Spouse’s/RDP’s date of birth",
        description="Your spouse’s/RDP’s date of birth (mm/dd/yyyy), if filing a joint return.",
    )
    return value(
        dob,
        evidence=[
            embedded("Spouse’s/RDP’s DOB (mm/dd/yyyy)"),
            instruction(
                "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0011",
                "Enter your DOB (mm/dd/yyyy) in the spaces provided. If your ﬁling status is\nmarried/RDP ﬁling jointly or married/RDP ﬁling separately, enter the DOBs in the\nsame order as the names.",
            ),
        ],
    )


@field_rule(target="ca.source_documents.2025_540_2ez.page_1.field_23", type="text", mode="user_entry")
def primary_taxpayer_prior_name(context):
    prior_name = fact(
        context,
        "prior_name.primary_taxpayer",
        type="text",
        label="Your prior last name",
        description="Last name only from your 2024 tax return, if you filed under a different last name.",
    )
    return value(
        prior_name,
        evidence=[
            embedded("Your prior name (see instructions)"),
            instruction(
                "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0012",
                "If you or your spouse/RDP ﬁled your 2024 tax return under a different last name,\nwrite the last name only from the 2024 tax return.",
            ),
        ],
    )


@field_rule(target="ca.source_documents.2025_540_2ez.page_1.field_24", type="text", mode="user_entry")
def spouse_prior_name(context):
    prior_name = fact(
        context,
        "spouse.prior_name",
        type="text",
        label="Spouse’s/RDP’s prior last name",
        description="Last name only from your spouse’s/RDP’s 2024 tax return, if they filed under a different last name.",
    )
    return value(
        prior_name,
        evidence=[
            embedded("Spouse’s/RDP’s prior name (see instructions)"),
            instruction(
                "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0012",
                "If you or your spouse/RDP ﬁled your 2024 tax return under a different last name,\nwrite the last name only from the 2024 tax return.",
            ),
        ],
    )


@field_rule(target="ca.source_documents.2025_540_2ez.page_1.field_25", type="text", mode="user_entry")
def county_at_filing(context):
    dob = field(context, "ca.source_documents.2025_540_2ez.page_1.field_21", type="date")
    blank_rule = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0014",
        "If you are under 18 years old or have not ﬁled a California resident income tax\nreturn in the prior year, then leave the county and principal/physical address ﬁelds\nblank.",
    )
    complete_rule = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0014",
        "Only complete this section if you are age 18 or older and you have ﬁled a California\nresident income tax return in the prior year.",
    )
    county_instr = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0014",
        "County – Enter the county where you have your principal/physical residence\non the date that you ﬁle your Form 540 2EZ. If you reside in a foreign country\nat the time of ﬁling, leave the county ﬁeld blank.",
    )
    form_label = embedded("Enter your county at time of filing (see instructions)")

    if dob is None or dob > date("2008-01-01"):
        return no_value(evidence=[blank_rule, complete_rule])

    filed_prior_year_ca_resident = fact(
        context,
        "filed_ca_resident_return_prior_year",
        type="boolean",
        label="Filed a California resident income tax return in the prior year",
        description="Whether you filed a California resident income tax return for the prior year (2024).",
    )
    if not filed_prior_year_ca_resident:
        return no_value(evidence=[blank_rule, complete_rule])

    county = fact(
        context,
        "county_at_filing",
        type="text",
        label="County at time of filing",
        description="County where you have your principal/physical residence on the date you file Form 540 2EZ. Leave blank if you reside in a foreign country at the time of filing.",
    )
    if county is None:
        return no_value(evidence=[form_label, county_instr])
    return value(county, evidence=[form_label, complete_rule, county_instr])

@field_rule(target="ca.source_documents.2025_540_2ez.page_1.field_26", type="boolean", mode="user_entry")
def principal_residence_same_as_mailing_address(context):
    dob = field(context, "ca.source_documents.2025_540_2ez.page_1.field_21", type="date")
    blank_rule = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0014",
        "If you are under 18 years old or have not ﬁled a California resident income tax\nreturn in the prior year, then leave the county and principal/physical address ﬁelds\nblank.",
    )
    complete_rule = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0014",
        "Only complete this section if you are age 18 or older and you have ﬁled a California\nresident income tax return in the prior year.",
    )
    same_rule = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0014",
        "If your principal/physical residence address at the time of ﬁling is the same as\nthe address you provided at the top of this form, check the box provided on\nthis line.",
    )
    form_label = embedded(
        "If your address above is the same as your principal/physical residence address at the time of filing, check this box"
    )

    if dob is None or dob > date("2008-01-01"):
        return no_value(evidence=[blank_rule, complete_rule])

    filed_prior_year_ca_resident = fact(
        context,
        "filed_ca_resident_return_prior_year",
        type="boolean",
        label="Filed a California resident income tax return in the prior year",
        description="Whether you filed a California resident income tax return for the prior year (2024).",
    )
    if not filed_prior_year_ca_resident:
        return no_value(evidence=[blank_rule, complete_rule])

    same_as_mailing = fact(
        context,
        "is_principal_residence_same_as_mailing_address",
        type="boolean",
        label="Principal residence same as mailing address",
        description="Whether your principal/physical residence address at the time of filing is the same as the address at the top of Form 540 2EZ.",
    )
    if same_as_mailing is None:
        return no_value(evidence=[form_label, same_rule])
    return value(same_as_mailing, evidence=[form_label, complete_rule, same_rule])


@field_rule(target="ca.source_documents.2025_540_2ez.page_1.field_27", type="text", mode="user_entry")
def principal_residence_street_address(context):
    dob = field(context, "ca.source_documents.2025_540_2ez.page_1.field_21", type="date")
    blank_rule = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0014",
        "If you are under 18 years old or have not ﬁled a California resident income tax\nreturn in the prior year, then leave the county and principal/physical address ﬁelds\nblank.",
    )
    complete_rule = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0014",
        "Only complete this section if you are age 18 or older and you have ﬁled a California\nresident income tax return in the prior year.",
    )
    same_rule = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0014",
        "If your principal/physical residence address at the time of ﬁling is the same as\nthe address you provided at the top of this form, check the box provided on\nthis line.",
    )
    diff_rule = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0014",
        "If your principal/physical residence address at the time of ﬁling is different\nfrom the address at the top of this form, provide the address of your\nprincipal/physical residence in the spaces provided.",
    )
    form_label = embedded("Street address (number and street) (If foreign address, see instructions.)")

    if dob is None or dob > date("2008-01-01"):
        return no_value(evidence=[blank_rule, complete_rule])

    filed_prior_year_ca_resident = fact(
        context,
        "filed_ca_resident_return_prior_year",
        type="boolean",
        label="Filed a California resident income tax return in the prior year",
        description="Whether you filed a California resident income tax return for the prior year (2024).",
    )
    if not filed_prior_year_ca_resident:
        return no_value(evidence=[blank_rule, complete_rule])

    same_as_mailing = field(context, "ca.source_documents.2025_540_2ez.page_1.field_26", type="boolean")
    if same_as_mailing is None or same_as_mailing:
        return no_value(evidence=[same_rule, diff_rule])

    street = fact(
        context,
        "street_address.principal_residence",
        type="text",
        label="Principal residence street address",
        description="Street address (number and street) of your principal/physical residence at the time of filing, if different from your mailing address.",
    )
    if street is None:
        return no_value(evidence=[form_label, diff_rule])
    return value(street, evidence=[form_label, complete_rule, diff_rule])


@field_rule(target="ca.source_documents.2025_540_2ez.page_1.field_28", type="text", mode="user_entry")
def principal_residence_apartment_number(context):
    dob = field(context, "ca.source_documents.2025_540_2ez.page_1.field_21", type="date")
    blank_rule = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0014",
        "If you are under 18 years old or have not ﬁled a California resident income tax\nreturn in the prior year, then leave the county and principal/physical address ﬁelds\nblank.",
    )
    complete_rule = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0014",
        "Only complete this section if you are age 18 or older and you have ﬁled a California\nresident income tax return in the prior year.",
    )
    same_rule = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0014",
        "If your principal/physical residence address at the time of ﬁling is the same as\nthe address you provided at the top of this form, check the box provided on\nthis line.",
    )
    diff_rule = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0014",
        "If your principal/physical residence address at the time of ﬁling is different\nfrom the address at the top of this form, provide the address of your\nprincipal/physical residence in the spaces provided.",
    )
    form_label = embedded("Apt. no./ste.no.")

    if dob is None or dob > date("2008-01-01"):
        return no_value(evidence=[blank_rule, complete_rule])

    filed_prior_year_ca_resident = fact(
        context,
        "filed_ca_resident_return_prior_year",
        type="boolean",
        label="Filed a California resident income tax return in the prior year",
        description="Whether you filed a California resident income tax return for the prior year (2024).",
    )
    if not filed_prior_year_ca_resident:
        return no_value(evidence=[blank_rule, complete_rule])

    same_as_mailing = field(context, "ca.source_documents.2025_540_2ez.page_1.field_26", type="boolean")
    if same_as_mailing is None or same_as_mailing:
        return no_value(evidence=[same_rule, diff_rule])

    apt = fact(
        context,
        "apartment_number.principal_residence",
        type="text",
        label="Principal residence apartment or suite number",
        description="Apartment or suite number of your principal/physical residence at the time of filing, if different from your mailing address.",
    )
    if apt is None:
        return no_value(evidence=[form_label, diff_rule])
    return value(apt, evidence=[form_label, complete_rule, diff_rule])


@field_rule(target="ca.source_documents.2025_540_2ez.page_1.field_29", type="text", mode="user_entry")
def principal_residence_city(context):
    dob = field(context, "ca.source_documents.2025_540_2ez.page_1.field_21", type="date")
    blank_rule = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0014",
        "If you are under 18 years old or have not ﬁled a California resident income tax\nreturn in the prior year, then leave the county and principal/physical address ﬁelds\nblank.",
    )
    complete_rule = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0014",
        "Only complete this section if you are age 18 or older and you have ﬁled a California\nresident income tax return in the prior year.",
    )
    same_rule = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0014",
        "If your principal/physical residence address at the time of ﬁling is the same as\nthe address you provided at the top of this form, check the box provided on\nthis line.",
    )
    diff_rule = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0014",
        "If your principal/physical residence address at the time of ﬁling is different\nfrom the address at the top of this form, provide the address of your\nprincipal/physical residence in the spaces provided.",
    )
    foreign_rule = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0014",
        "If you reside in a foreign country at the time of ﬁling, enter the city, province or\nstate, and country in the city ﬁeld. Follow the country's practice for entering\nthe postal code. Do not abbreviate the country name.",
    )
    form_label = embedded("City")

    if dob is None or dob > date("2008-01-01"):
        return no_value(evidence=[blank_rule, complete_rule])

    filed_prior_year_ca_resident = fact(
        context,
        "filed_ca_resident_return_prior_year",
        type="boolean",
        label="Filed a California resident income tax return in the prior year",
        description="Whether you filed a California resident income tax return for the prior year (2024).",
    )
    if not filed_prior_year_ca_resident:
        return no_value(evidence=[blank_rule, complete_rule])

    same_as_mailing = field(context, "ca.source_documents.2025_540_2ez.page_1.field_26", type="boolean")
    if same_as_mailing is None or same_as_mailing:
        return no_value(evidence=[same_rule, diff_rule])

    city_name = fact(
        context,
        "city.principal_residence",
        type="text",
        label="Principal residence city",
        description="City of your principal/physical residence at the time of filing (or city, province or state, and full country name if you reside in a foreign country).",
    )
    if city_name is None:
        return no_value(evidence=[form_label, diff_rule])
    return value(city_name, evidence=[form_label, complete_rule, diff_rule, foreign_rule])


@field_rule(target="ca.source_documents.2025_540_2ez.page_1.field_30", type="text", mode="user_entry")
def principal_residence_state(context):
    dob = field(context, "ca.source_documents.2025_540_2ez.page_1.field_21", type="date")
    blank_rule = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0014",
        "If you are under 18 years old or have not ﬁled a California resident income tax\nreturn in the prior year, then leave the county and principal/physical address ﬁelds\nblank.",
    )
    complete_rule = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0014",
        "Only complete this section if you are age 18 or older and you have ﬁled a California\nresident income tax return in the prior year.",
    )
    same_rule = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0014",
        "If your principal/physical residence address at the time of ﬁling is the same as\nthe address you provided at the top of this form, check the box provided on\nthis line.",
    )
    diff_rule = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0014",
        "If your principal/physical residence address at the time of ﬁling is different\nfrom the address at the top of this form, provide the address of your\nprincipal/physical residence in the spaces provided.",
    )
    form_label = embedded("State")

    if dob is None or dob > date("2008-01-01"):
        return no_value(evidence=[blank_rule, complete_rule])

    filed_prior_year_ca_resident = fact(
        context,
        "filed_ca_resident_return_prior_year",
        type="boolean",
        label="Filed a California resident income tax return in the prior year",
        description="Whether you filed a California resident income tax return for the prior year (2024).",
    )
    if not filed_prior_year_ca_resident:
        return no_value(evidence=[blank_rule, complete_rule])

    same_as_mailing = field(context, "ca.source_documents.2025_540_2ez.page_1.field_26", type="boolean")
    if same_as_mailing is None or same_as_mailing:
        return no_value(evidence=[same_rule, diff_rule])

    state_code = fact(
        context,
        "state.principal_residence",
        type="text",
        label="Principal residence state",
        description="Two-letter state abbreviation for your principal/physical residence at the time of filing, if different from your mailing address.",
    )
    if state_code is None:
        return no_value(evidence=[form_label, diff_rule])
    return value(state_code, evidence=[form_label, complete_rule, diff_rule])

@field_rule(target="ca.source_documents.2025_540_2ez.page_1.field_31", type="text", mode="user_entry")
def principal_residence_zip_code(context):
    dob = field(context, "ca.source_documents.2025_540_2ez.page_1.field_21", type="date")
    blank_rule = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0014",
        "If you are under 18 years old or have not ﬁled a California resident income tax\nreturn in the prior year, then leave the county and principal/physical address ﬁelds\nblank.",
    )
    complete_rule = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0014",
        "Only complete this section if you are age 18 or older and you have ﬁled a California\nresident income tax return in the prior year.",
    )
    same_rule = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0014",
        "If your principal/physical residence address at the time of ﬁling is the same as\nthe address you provided at the top of this form, check the box provided on\nthis line.",
    )
    diff_rule = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0014",
        "If your principal/physical residence address at the time of ﬁling is different\nfrom the address at the top of this form, provide the address of your\nprincipal/physical residence in the spaces provided.",
    )
    form_label = embedded("ZIP code")

    if dob is None or dob > date("2008-01-01"):
        return no_value(evidence=[blank_rule, complete_rule])

    filed_prior_year_ca_resident = fact(
        context,
        "filed_ca_resident_return_prior_year",
        type="boolean",
        label="Filed a California resident income tax return in the prior year",
        description="Whether you filed a California resident income tax return for the prior year (2024).",
    )
    if not filed_prior_year_ca_resident:
        return no_value(evidence=[blank_rule, complete_rule])

    same_as_mailing = field(context, "ca.source_documents.2025_540_2ez.page_1.field_26", type="boolean")
    if same_as_mailing is None or same_as_mailing:
        return no_value(evidence=[same_rule, diff_rule])

    zip_code_value = fact(
        context,
        "zip_code.principal_residence",
        type="text",
        label="Principal residence ZIP code",
        description="ZIP code of your principal/physical residence at the time of filing, if different from your mailing address.",
    )
    if zip_code_value is None:
        return no_value(evidence=[form_label, diff_rule])
    return value(zip_code_value, evidence=[form_label, complete_rule, diff_rule])


@field_rule(target="ca.source_documents.2025_540_2ez.page_1.field_32", type="boolean", mode="user_entry")
def california_filing_status_different_from_federal(context):
    form_label = embedded(
        "If your California filing status is different from your federal filing status, check the box here"
    )
    check_rule = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0015",
        "If your California ﬁling status is different from your federal ﬁling status, check the\nbox above the ﬁling status.",
    )
    rdp_rule = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0074",
        "Your ﬁling status for California must be the same as the ﬁling status you used on\nyour federal income tax return, unless you are in an RDP.",
    )

    different = fact(
        context,
        "is_ca_filing_status_different_from_federal",
        type="boolean",
        label="California filing status different from federal",
        description="Whether your California filing status is different from your federal filing status (for example, if you are in a registered domestic partnership).",
    )
    if different is None:
        return no_value(evidence=[form_label, check_rule])
    return value(different, evidence=[form_label, check_rule, rdp_rule])

@field_rule(target="ca.source_documents.2025_540_2ez.page_1.field_33", type="choice", mode="choice")
def filing_status_single_box(context):
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        description="Check only one filing status box on Form 540 2EZ.",
        options={
            "single": "Single",
            "married_filing_jointly": "Married/RDP filing jointly",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
        },
    )
    source = embedded("Single")
    if status == "single":
        return value("single", evidence=[source])
    return no_value(evidence=[source])

@field_rule(target="ca.source_documents.2025_540_2ez.page_1.field_34", type="choice", mode="choice")
def filing_status_married_jointly_box(context):
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        description="Check only one filing status box on Form 540 2EZ.",
        options={
            "single": "Single",
            "married_filing_jointly": "Married/RDP filing jointly",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
        },
    )
    source = embedded("Married/RDP filing jointly")
    if status == "married_filing_jointly":
        return value("married_filing_jointly", evidence=[source])
    return no_value(evidence=[source])

@field_rule(target="ca.source_documents.2025_540_2ez.page_1.field_35", type="choice", mode="choice")
def filing_status_head_of_household_box(context):
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        description="Check only one filing status box on Form 540 2EZ.",
        options={
            "single": "Single",
            "married_filing_jointly": "Married/RDP filing jointly",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
        },
    )
    source = embedded("Head of household. STOP! See instructions.")
    if status == "head_of_household":
        return value("head_of_household", evidence=[source])
    return no_value(evidence=[source])

@field_rule(target="ca.source_documents.2025_540_2ez.page_1.field_36", type="choice", mode="choice")
def filing_status_qualifying_surviving_spouse_box(context):
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        description="Check only one filing status box on Form 540 2EZ.",
        options={
            "single": "Single",
            "married_filing_jointly": "Married/RDP filing jointly",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
        },
    )
    source = embedded("Qualifying surviving spouse/RDP.")
    if status == "qualifying_surviving_spouse":
        return value("qualifying_surviving_spouse", evidence=[source])
    return no_value(evidence=[source])

@field_rule(target="ca.source_documents.2025_540_2ez.page_1.field_37", type="text", mode="user_entry")
def qualifying_surviving_spouse_death_year(context):
    year = fact(
        context,
        "spouse.death_year",
        type="text",
        label="Year spouse/RDP died",
        description="Qualifying surviving spouse/RDP. Enter the 4-digit year your spouse/RDP died.",
    )
    return value(year, evidence=[
        embedded("Qualifying surviving spouse/RDP. Enter year spouse/RDP died."),
        instruction("ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0015", "Enter the year of your spouse’s/RDP’s death on your tax return."),
    ])

@field_rule(target="ca.source_documents.2025_540_2ez.page_1.field_38", type="text", mode="user_entry")
def qualifying_surviving_spouse_child_name(context):
    name = fact(
        context,
        "qualifying_child_name",
        type="text",
        label="Qualifying child's name (if not claimed as your dependent)",
        description="If the child isn't claimed as your dependent, enter the child's name under the Qualifying surviving spouse/RDP filing status.",
    )
    return value(name, evidence=[
        embedded("See instructions."),
        instruction("ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0015", "If the child isn’t claimed as your dependent, enter the child’s name in the entry"),
    ])

@field_rule(target="ca.source_documents.2025_540_2ez.page_1.field_39", type="boolean", mode="user_entry")
def can_be_claimed_as_dependent_checkbox(context):
    claimed = fact(
        context,
        "taxpayer_can_be_claimed_as_dependent",
        type="boolean",
        label="Can someone claim you (or your spouse/RDP) as a dependent?",
        description="Whether someone else can claim you (or your spouse/RDP) as a dependent on their tax return.",
    )
    return value(
        claimed,
        evidence=[
            embedded("If someone can claim you (or your spouse/RDP) as a dependent, check the box here."),
            instruction(
                "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0016",
                "If you can be claimed as a dependent and can use Form 540 2EZ, check the box on\nline 6 and follow the instructions on line 17.",
            ),
        ],
    )


@field_rule(target="ca.source_documents.2025_540_2ez.page_1.field_40", type="text", mode="user_entry")
def foreign_postal_code(context):
    postal = fact(
        context,
        "foreign_postal_code",
        type="text",
        label="Foreign postal code",
        description="Postal code for your foreign mailing address, if applicable.",
    )
    return value(
        postal,
        evidence=[
            embedded("Foreign postal code"),
            instruction(
                "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0010",
                "If you have a foreign address, follow the country’s practice for entering the city,\ncounty, province, state, country, and postal code, as applicable, in the appropriate\nboxes. Do not abbreviate the country name.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_2ez.page_2.field_1",
    type="text",
    mode="calculated",
    provides="side_2_taxpayer_name",
)
def side_2_taxpayer_name(context):
    first_name = field(context, "ca.source_documents.2025_540_2ez.page_1.field_2", type="text")
    middle_initial = field(context, "ca.source_documents.2025_540_2ez.page_1.field_3", type="text")
    last_name = field(context, "ca.source_documents.2025_540_2ez.page_1.field_4", type="text")
    suffix = field(context, "ca.source_documents.2025_540_2ez.page_1.field_5", type="text")
    source = embedded("Your name:")

    full_name = ""
    for part in (first_name, middle_initial, last_name, suffix):
        if part is not None and part != "":
            if full_name == "":
                full_name = part
            else:
                full_name = full_name + " " + part

    if full_name == "":
        return no_value(evidence=[source])
    return value(full_name, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540_2ez.page_2.field_2",
    type="text",
    mode="calculated",
    provides="side_2_taxpayer_ssn_or_itin",
)
def side_2_taxpayer_ssn_or_itin(context):
    ssn = field(context, "ca.source_documents.2025_540_2ez.page_1.field_6", type="text")
    source = embedded("Your SSN or ITIN:")

    if ssn is None or ssn == "":
        return no_value(evidence=[source])
    return value(ssn, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540_2ez.page_2.field_3",
    type="whole_number",
    mode="calculated",
    provides="senior_exemption_count",
)
def senior_exemption_count(context):
    taxpayer_dob = field(context, "ca.source_documents.2025_540_2ez.page_1.field_21", type="date")
    spouse_dob = field(context, "ca.source_documents.2025_540_2ez.page_1.field_22", type="date")
    married_joint = field(context, "ca.source_documents.2025_540_2ez.page_1.field_34", type="choice")

    form_label = embedded(
        "Senior: If you (or your spouse/RDP) are 65 or older, enter 1; if both are 65 or older, enter 2. See instructions"
    )
    count_rule = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0017",
        "If you (or if married/RDP, your spouse/RDP) are 65 years of age or older, enter 1; if\nboth are 65 years of age or older, enter 2.",
    )
    birthday_rule = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0017",
        "If your (or if married/RDP, your spouse’s/RDP’s) 65th birthday is on January 1, 2026,\nyou are considered to be age 65 on December 31, 2025.",
    )

    is_joint = married_joint == "married_filing_jointly"
    if is_joint:
        if taxpayer_dob is None and spouse_dob is None:
            return no_value(evidence=[form_label, count_rule, birthday_rule])
    else:
        if taxpayer_dob is None:
            return no_value(evidence=[form_label, count_rule, birthday_rule])

    cutoff = date("1961-01-01")
    count = 0
    if taxpayer_dob is not None and taxpayer_dob <= cutoff:
        count = count + 1
    if is_joint and spouse_dob is not None and spouse_dob <= cutoff:
        count = count + 1

    return value(whole_number(count), evidence=[form_label, count_rule, birthday_rule])

@field_rule(target="ca.source_documents.2025_540_2ez.page_2.field_4", type="whole_number", mode="user_entry")
def dependents_count(context):
    line_6_checked = field(
        context,
        "ca.source_documents.2025_540_2ez.page_1.field_39",
        type="boolean",
    )
    if line_6_checked:
        return value(
            whole_number(0),
            evidence=[
                embedded("Line 8 . Dependents: (Do not include yourself or your spouse or Registered Domestic Partner.) Enter number of dependents here.")
            ],
        )
    count = fact(
        context,
        "dependents_count",
        type="whole_number",
        label="Dependents: (Do not include yourself or your spouse/RDP) Enter number of dependents here.",
    )
    return value(
        count,
        evidence=[
            embedded("Line 8 . Dependents: (Do not include yourself or your spouse or Registered Domestic Partner.) Enter number of dependents here.")
        ],
    )

@field_rule(target="ca.source_documents.2025_540_2ez.page_2.field_5", type="text", mode="user_entry")
def dependent_1_first_name(context):
    first_name = fact(
        context,
        "first_name.dependent_1",
        type="text",
        label="Dependent 1 First Name",
    )
    return value(
        first_name,
        evidence=[
            embedded("Line 8 . Dependent 1 . First Name.")
        ],
    )

@field_rule(target="ca.source_documents.2025_540_2ez.page_2.field_6", type="text", mode="user_entry")
def dependent_1_last_name(context):
    last_name = fact(
        context,
        "last_name.dependent_1",
        type="text",
        label="Dependent 1 Last Name",
    )
    return value(
        last_name,
        evidence=[
            embedded("Line 8 . Dependent 1 . Last Name.")
        ],
    )

@field_rule(target="ca.source_documents.2025_540_2ez.page_2.field_7", type="text", mode="user_entry")
def dependent_1_ssn(context):
    ssn = fact(
        context,
        "ssn.dependent_1",
        type="text",
        label="Dependent 1 SSN (see instructions)",
    )
    return value(
        ssn,
        evidence=[
            embedded("Line 8 . Dependent 1 . Social Security Number (see instructions).")
        ],
    )

@field_rule(target="ca.source_documents.2025_540_2ez.page_2.field_8", type="text", mode="user_entry")
def dependent_1_relationship(context):
    rel = fact(
        context,
        "relationship.dependent_1",
        type="text",
        label="Dependent 1 Dependent’s relationship to you",
    )
    return value(
        rel,
        evidence=[
            embedded("Line 8 . Dependent 1 . Dependent’s relationship to you.")
        ],
    )

@field_rule(target="ca.source_documents.2025_540_2ez.page_2.field_9", type="text", mode="user_entry")
def dependent_2_first_name(context):
    first_name = fact(
        context,
        "first_name.dependent_2",
        type="text",
        label="Dependent 2 First Name",
    )
    return value(
        first_name,
        evidence=[
            embedded("Line 8 . Dependent 2 . First Name.")
        ],
    )

@field_rule(target="ca.source_documents.2025_540_2ez.page_2.field_10", type="text", mode="user_entry")
def dependent_2_last_name(context):
    last_name = fact(
        context,
        "last_name.dependent_2",
        type="text",
        label="Dependent 2 Last Name",
    )
    return value(
        last_name,
        evidence=[
            embedded("Line 8 . Dependent 2 . Last Name.")
        ],
    )

@field_rule(target="ca.source_documents.2025_540_2ez.page_2.field_11", type="text", mode="user_entry")
def dependent_2_ssn(context):
    ssn = fact(
        context,
        "ssn.dependent_2",
        type="text",
        label="Dependent 2 SSN (see instructions)",
    )
    return value(
        ssn,
        evidence=[
            embedded("Line 8 . Dependent 2 . Social Security Number (see instructions).")
        ],
    )

@field_rule(target="ca.source_documents.2025_540_2ez.page_2.field_12", type="text", mode="user_entry")
def dependent_2_relationship(context):
    rel = fact(
        context,
        "relationship.dependent_2",
        type="text",
        label="Dependent 2 Dependent’s relationship to you",
    )
    return value(
        rel,
        evidence=[
            embedded("Line 8 . Dependent 2 . Dependent’s relationship to you.")
        ],
    )

@field_rule(target="ca.source_documents.2025_540_2ez.page_2.field_13", type="text", mode="user_entry")
def dependent_3_first_name(context):
    first_name = fact(
        context,
        "first_name.dependent_3",
        type="text",
        label="Dependent 3 First Name",
    )
    return value(
        first_name,
        evidence=[
            embedded("Line 8 . Dependent 3 . First Name.")
        ],
    )

@field_rule(target="ca.source_documents.2025_540_2ez.page_2.field_14", type="text", mode="user_entry")
def dependent_3_last_name(context):
    last_name = fact(
        context,
        "last_name.dependent_3",
        type="text",
        label="Dependent 3 Last Name",
    )
    return value(
        last_name,
        evidence=[
            embedded("Line 8 . Dependent 3 . Last Name.")
        ],
    )

@field_rule(target="ca.source_documents.2025_540_2ez.page_2.field_15", type="text", mode="user_entry")
def dependent_3_ssn(context):
    ssn = fact(
        context,
        "ssn.dependent_3",
        type="text",
        label="Dependent 3 SSN (see instructions)",
    )
    return value(
        ssn,
        evidence=[
            embedded("Line 8 . Dependent 3 . Social Security Number (see instructions).")
        ],
    )

@field_rule(target="ca.source_documents.2025_540_2ez.page_2.field_16", type="text", mode="user_entry")
def dependent_3_relationship(context):
    rel = fact(
        context,
        "relationship.dependent_3",
        type="text",
        label="Dependent 3 Dependent’s relationship to you",
    )
    return value(
        rel,
        evidence=[
            embedded("Line 8 . Dependent 3 . Dependent’s relationship to you.")
        ],
    )

@field_rule(target="ca.source_documents.2025_540_2ez.page_2.field_17", type="money", mode="user_entry")
def total_wages(context):
    wages = fact(
        context,
        "total_wages",
        type="money",
        label="9 Total wages (federal Form W-2, box 16). See instructions.",
    )
    if wages is None:
        wages = fact(
            context,
            "wages_salaries_tips",
            type="money",
            label="Wages, salaries, tips (Form W-2)",
        )
    return value(
        wages,
        evidence=[
            embedded("9 Total wages (federal Form W-2, box 16). See instructions.")
        ],
    )

@field_rule(target="ca.source_documents.2025_540_2ez.page_2.field_18", type="money", mode="user_entry")
def total_interest_income(context):
    interest = fact(
        context,
        "total_interest_income",
        type="money",
        label="10 Total interest income (federal Form 1099-INT, box 1). See instructions.",
    )
    if interest is None:
        interest = fact(
            context,
            "taxable_interest",
            type="money",
            label="Taxable interest",
        )
    return value(
        interest,
        evidence=[
            embedded("10 Total interest income (federal Form 1099-INT, box 1). See instructions.")
        ],
    )

@field_rule(target="ca.source_documents.2025_540_2ez.page_2.field_19", type="money", mode="user_entry")
def total_dividend_income(context):
    dividends = fact(
        context,
        "total_dividend_income",
        type="money",
        label="11 Total dividend income (federal Form 1099-DIV, box 1a). See instructions.",
    )
    if dividends is None:
        dividends = fact(
            context,
            "ordinary_dividends",
            type="money",
            label="Ordinary dividends",
        )
    return value(
        dividends,
        evidence=[
            embedded("11 Total dividend income (federal Form 1099-DIV, box 1a). See instructions.")
        ],
    )

@field_rule(target="ca.source_documents.2025_540_2ez.page_2.field_20", type="money", mode="user_entry")
def total_pension_income(context):
    pension = fact(
        context,
        "total_pension_income",
        type="money",
        label="12 Total pension income",
    )
    return value(
        pension,
        evidence=[
            embedded("12 Total pension income")
        ],
    )

@field_rule(target="ca.source_documents.2025_540_2ez.page_2.field_21", type="money", mode="user_entry")
def taxable_pension_income(context):
    taxable_pension = fact(
        context,
        "taxable_pension_income",
        type="money",
        label="12 Taxable amount",
    )
    return value(
        taxable_pension,
        evidence=[
            embedded("See instructions. Taxable amount.")
        ],
    )

@field_rule(target="ca.source_documents.2025_540_2ez.page_2.field_22", type="money", mode="user_entry")
def total_capital_gain_distributions(context):
    distributions = fact(
        context,
        "capital_gain_distributions",
        type="money",
        label="13 Total capital gains distributions from mutual funds (federal Form 1099-DIV, box 2a). See instructions.",
    )
    return value(
        distributions,
        evidence=[
            embedded("Line 13 . Total capital gains distributions from mutual funds (federal Form 1099-DIV, box 2a). See instructions.")
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540_2ez.page_2.field_23",
    type="money",
    mode="calculated",
    provides="total_income",
)
def total_income(context):
    line_9 = field(context, "ca.source_documents.2025_540_2ez.page_2.field_17", type="money", blank="zero")
    line_10 = field(context, "ca.source_documents.2025_540_2ez.page_2.field_18", type="money", blank="zero")
    line_11 = field(context, "ca.source_documents.2025_540_2ez.page_2.field_19", type="money", blank="zero")
    line_12 = field(context, "ca.source_documents.2025_540_2ez.page_2.field_21", type="money", blank="zero")
    line_13 = field(context, "ca.source_documents.2025_540_2ez.page_2.field_22", type="money", blank="zero")
    total = line_9 + line_10 + line_11 + line_12 + line_13
    return value(
        total,
        evidence=[
            embedded("Line 16 . Add line 9, line 10, line 11, line 12, and line 13.")
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540_2ez.page_2.field_24",
    type="money",
    mode="calculated",
    provides="tax_before_credits",
)
def tax_before_credits(context):
    line_16 = field(
        context,
        "ca.source_documents.2025_540_2ez.page_2.field_23",
        type="money",
    )
    if line_16 is None:
        return no_value(
            evidence=[
                embedded("17 Using the 2EZ Table for your filing status, enter the tax for the amount on line 16.")
            ]
        )

    dependents = field(
        context,
        "ca.source_documents.2025_540_2ez.page_2.field_4",
        type="whole_number",
        blank="zero",
    )

    status_single = field(
        context,
        "ca.source_documents.2025_540_2ez.page_1.field_33",
        type="choice",
    )
    status_mfj = field(
        context,
        "ca.source_documents.2025_540_2ez.page_1.field_34",
        type="choice",
    )
    status_hoh = field(
        context,
        "ca.source_documents.2025_540_2ez.page_1.field_35",
        type="choice",
    )
    status_qss = field(
        context,
        "ca.source_documents.2025_540_2ez.page_1.field_36",
        type="choice",
    )

    if status_single == "single":
        tax = lookup(
            context,
            "ca.form5402ez.table.tax_single",
            keys=[line_16, dependents],
            type="money",
            column="tax",
        )
    elif status_mfj == "married_filing_jointly" or status_qss == "qualifying_surviving_spouse":
        tax = lookup(
            context,
            "ca.form5402ez.table.tax_married",
            keys=[line_16, dependents],
            type="money",
            column="tax",
        )
    elif status_hoh == "head_of_household":
        tax = lookup(
            context,
            "ca.form5402ez.table.tax_household",
            keys=[line_16, dependents],
            type="money",
            column="tax",
        )
    else:
        return no_value(
            evidence=[
                embedded("17 Using the 2EZ Table for your filing status, enter the tax for the amount on line 16.")
            ]
        )

    if tax is None:
        return no_value(
            evidence=[
                embedded("17 Using the 2EZ Table for your filing status, enter the tax for the amount on line 16.")
            ]
        )

    line_6_checked = field(
        context,
        "ca.source_documents.2025_540_2ez.page_1.field_39",
        type="boolean",
    )

    if line_6_checked:
        if line_16 <= dollars(1350):
            return value(
                dollars(0),
                evidence=[
                    embedded("17 Using the 2EZ Table for your filing status, enter the tax for the amount on line 16."),
                ],
            )
        if status_single == "single" or status_hoh == "head_of_household":
            add_tax = dollars(153)
            evidence_line_2 = instruction(
                "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0025",
                "If single or head of household, enter $153.",
            )
        elif status_qss == "qualifying_surviving_spouse":
            add_tax = dollars(306)
            evidence_line_2 = instruction(
                "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0025",
                "If qualifying surviving spouse/RDP, enter $306.",
            )
        else:
            both_claimed = fact(
                context,
                "both_spouses_can_be_claimed_as_dependents",
                type="boolean",
                label="Can both you and your spouse/RDP be claimed as dependents?",
            )
            if both_claimed:
                add_tax = dollars(306)
                evidence_line_2 = instruction(
                    "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0025",
                    "by another taxpayer, enter $306.",
                )
            else:
                add_tax = dollars(153)
                evidence_line_2 = instruction(
                    "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0025",
                    "If married/RDP and only one spouse/RDP can be claimed, enter $153.",
                )
        return value(
            tax + add_tax,
            evidence=[
                embedded("17 Using the 2EZ Table for your filing status, enter the tax for the amount on line 16."),
                instruction(
                    "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0025",
                    "3. Add line 1 and line 2. Enter here and include on Form 540 2EZ, line 17.",
                ),
                evidence_line_2,
            ],
        )

    return value(
        tax,
        evidence=[
            embedded("17 Using the 2EZ Table for your filing status, enter the tax for the amount on line 16."),
            instruction(
                "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0024",
                "If you did not check the box on line 6, follow the instructions below.",
            ),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540_2ez.page_2.field_25",
    type="money",
    mode="calculated",
    provides="senior_exemption_amount",
)
def senior_exemption_amount(context):
    line_7 = field(context, "ca.source_documents.2025_540_2ez.page_2.field_3", type="whole_number")
    line_6_checked = field(context, "ca.source_documents.2025_540_2ez.page_1.field_39", type="boolean")
    married_joint = field(context, "ca.source_documents.2025_540_2ez.page_1.field_34", type="choice")

    form_label = embedded(
        "Line 18 . Senior exemption. See instructions. If you are 65 or older and entered 1 in the box on line 7, enter $153 . If you entered 2 in the box on line 7, enter $306."
    )
    instr_amounts = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0026",
        "If you entered 1 in the box on line 7, enter $153. If you entered 2 in the box on line 7,\nenter $306.",
    )
    instr_dep = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0026",
        "You cannot claim this exemption credit if someone else can claim you as a\ndependent on their tax return.",
    )
    instr_birthday = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0017",
        "If your (or if married/RDP, your spouse’s/RDP’s) 65th birthday is on January 1, 2026,\nyou are considered to be age 65 on December 31, 2025.",
    )

    if line_6_checked:
        if married_joint != "married_filing_jointly":
            return value(dollars(0), evidence=[form_label, instr_dep])
        if line_7 is None or line_7 == 0:
            return value(dollars(0), evidence=[form_label, instr_amounts, instr_dep])
        both_claimed = fact(
            context,
            "both_spouses_can_be_claimed_as_dependents",
            type="boolean",
            label="Can both you and your spouse/RDP be claimed as dependents?",
        )
        if both_claimed:
            return value(dollars(0), evidence=[form_label, instr_dep])
        if line_7 == 2:
            return value(dollars(153), evidence=[form_label, instr_amounts, instr_dep])
        if line_7 == 1:
            spouse_claimed = fact(
                context,
                "spouse_can_be_claimed_as_dependent",
                type="boolean",
                label="Is your spouse/RDP (rather than you) the one who can be claimed as a dependent?",
                description="Whether your spouse/RDP (rather than you) is the spouse who can be claimed as a dependent on someone else's tax return.",
            )
            taxpayer_dob = field(context, "ca.source_documents.2025_540_2ez.page_1.field_21", type="date")
            spouse_dob = field(context, "ca.source_documents.2025_540_2ez.page_1.field_22", type="date")
            cutoff = date("1961-01-01")
            if spouse_claimed:
                if taxpayer_dob is not None and taxpayer_dob <= cutoff:
                    return value(dollars(153), evidence=[form_label, instr_amounts, instr_dep, instr_birthday])
                return value(dollars(0), evidence=[form_label, instr_amounts, instr_dep, instr_birthday])
            if spouse_dob is not None and spouse_dob <= cutoff:
                return value(dollars(153), evidence=[form_label, instr_amounts, instr_dep, instr_birthday])
            return value(dollars(0), evidence=[form_label, instr_amounts, instr_dep, instr_birthday])
        return value(dollars(0), evidence=[form_label, instr_amounts, instr_dep])

    if line_7 == 1:
        return value(dollars(153), evidence=[form_label, instr_amounts])
    if line_7 == 2:
        return value(dollars(306), evidence=[form_label, instr_amounts])
    return value(dollars(0), evidence=[form_label, instr_amounts])


@field_rule(
    target="ca.source_documents.2025_540_2ez.page_2.field_26",
    type="money",
    mode="calculated",
    provides="form_540_2ez_nonrefundable_renters_credit",
)
def nonrefundable_renters_credit(context):
    line_16 = field(context, "ca.source_documents.2025_540_2ez.page_2.field_23", type="money")
    status_single = field(context, "ca.source_documents.2025_540_2ez.page_1.field_33", type="choice")
    status_mfj = field(context, "ca.source_documents.2025_540_2ez.page_1.field_34", type="choice")
    status_hoh = field(context, "ca.source_documents.2025_540_2ez.page_1.field_35", type="choice")
    status_qss = field(context, "ca.source_documents.2025_540_2ez.page_1.field_36", type="choice")

    form_label = embedded("Line 19 . Nonrefundable renter’s credit. See instructions.")
    q1_instr = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0059",
        "1. Were you a resident of California for the entire year in 2025?",
    )
    q2_instr = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0059",
        "$53,994 or less if single; or\n$107,988 or less if married/RDP ﬁling jointly, head of household, or\nqualifying surviving spouse/RDP?",
    )
    q3_instr = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0059",
        "3. Did you pay rent, for at least half of 2025, on property (including a mobile\nhome that you owned on rented land) in California, which was your principal\nresidence?",
    )
    q5_instr = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0059",
        "5. For more than half the year in 2025, did you live in the home of the person\nwho can claim you as a dependent?",
    )
    q6_instr = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0059",
        "6. Was the property you rented exempt from property tax in 2025?",
    )
    q7_instr = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0059",
        "7. Did you claim the homeowner’s property tax exemption anytime during\n2025?",
    )
    q8_instr = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0059",
        "8. Were you single in 2025?",
    )
    q9_instr = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0059",
        "9. Did your spouse/RDP claim the homeowner’s property tax exemption\nanytime during 2025?",
    )
    q10_instr = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0059",
        "10. Did you and your spouse/RDP maintain separate residences for the entire\nyear in 2025?",
    )
    q11_instr = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0059",
        "11. If you are:\nSingle, enter $60 on Form 540 2EZ, line 19.\nHead of household or qualifying surviving spouse/RDP, enter $120 on\nForm 540 2EZ, line 19.\nMarried/RDP ﬁling jointly, enter $120 on Form 540 2EZ, line 19.\n(Exception: If one spouse/RDP claimed the homeowner’s tax exemption\nand you lived apart from your spouse/RDP for the entire year, enter $60\non Form 540 2EZ, line 19.)",
    )

    is_single = status_single == "single"
    is_mfj = status_mfj == "married_filing_jointly"
    is_hoh = status_hoh == "head_of_household"
    is_qss = status_qss == "qualifying_surviving_spouse"

    if line_16 is None or not (is_single or is_mfj or is_hoh or is_qss):
        return no_value(evidence=[form_label, q2_instr])

    if is_single:
        if line_16 > dollars(53994):
            return value(dollars(0), evidence=[form_label, q2_instr])
    else:
        if line_16 > dollars(107988):
            return value(dollars(0), evidence=[form_label, q2_instr])

    paid_rent = fact(
        context,
        "renters_credit.paid_rent_at_least_half_year",
        type="boolean",
        label="Did you pay rent for at least half of 2025 on your principal residence in California?",
        description="Whether you paid rent for at least half of 2025 on property (including a mobile home you owned on rented land) in California that was your principal residence.",
    )
    if not paid_rent:
        return value(dollars(0), evidence=[form_label, q3_instr])

    ca_resident = fact(
        context,
        "renters_credit.ca_resident_entire_year",
        type="boolean",
        label="Were you a resident of California for the entire year in 2025?",
        description="Whether you were a resident of California for the entire year in 2025.",
    )
    if ca_resident is False:
        return value(dollars(0), evidence=[form_label, q1_instr])

    line_6_checked = field(context, "ca.source_documents.2025_540_2ez.page_1.field_39", type="boolean")
    if line_6_checked:
        lived_with_claimer = fact(
            context,
            "renters_credit.lived_in_home_of_claiming_person_over_half_year",
            type="boolean",
            label="Did you live for more than half of 2025 in the home of the person who can claim you as a dependent?",
            description="Whether you lived for more than half of 2025 in the home of the parent, foster parent, legal guardian, or other person who can claim you as a dependent.",
        )
        if lived_with_claimer:
            return value(dollars(0), evidence=[form_label, q5_instr])

    property_exempt = fact(
        context,
        "renters_credit.rented_property_exempt_from_property_tax",
        type="boolean",
        label="Was the property you rented exempt from property tax for more than half of 2025?",
        description="Whether the property you rented was exempt from property tax for more than half of 2025. Answer No if you or your landlord paid possessory interest taxes for the property.",
    )
    if property_exempt:
        return value(dollars(0), evidence=[form_label, q6_instr])

    you_claimed = fact(
        context,
        "renters_credit.taxpayer_claimed_homeowner_exemption",
        type="boolean",
        label="Did you claim the homeowner's property tax exemption anytime during 2025?",
        description="Whether you claimed the California homeowner's property tax exemption at any time during 2025.",
    )

    if is_single:
        if you_claimed:
            return value(dollars(0), evidence=[form_label, q7_instr])
        return value(dollars(60), evidence=[form_label, q2_instr, q7_instr, q11_instr])

    if is_qss:
        if you_claimed:
            return value(dollars(0), evidence=[form_label, q7_instr])
        return value(dollars(120), evidence=[form_label, q2_instr, q7_instr, q11_instr])

    if is_hoh:
        if you_claimed:
            return value(dollars(0), evidence=[form_label, q7_instr])
        married_or_rdp = fact(
            context,
            "renters_credit.married_or_rdp_in_2025",
            type="boolean",
            label="Were you married or in a registered domestic partnership (RDP) in 2025?",
            description="Answer No if you were single (unmarried and not in an RDP) in 2025. Answer Yes if you were married or in an RDP and considered unmarried for Head of Household.",
        )
        if not married_or_rdp:
            return value(dollars(120), evidence=[form_label, q2_instr, q8_instr, q11_instr])
        spouse_claimed = fact(
            context,
            "renters_credit.spouse_claimed_homeowner_exemption",
            type="boolean",
            label="Did your spouse/RDP claim the homeowner's property tax exemption anytime during 2025?",
            description="Whether your spouse/RDP claimed the California homeowner's property tax exemption at any time during 2025.",
        )
        if not spouse_claimed:
            return value(dollars(120), evidence=[form_label, q2_instr, q9_instr, q11_instr])
        lived_apart = fact(
            context,
            "lived_apart_from_spouse_all_year",
            type="boolean",
            label="Lived apart from spouse/RDP at all times during the year",
            description="Whether you and your spouse/RDP maintained separate residences for the entire year in 2025.",
        )
        if lived_apart:
            return value(dollars(120), evidence=[form_label, q2_instr, q9_instr, q10_instr, q11_instr])
        return value(dollars(0), evidence=[form_label, q9_instr, q10_instr])

    spouse_claimed = fact(
        context,
        "renters_credit.spouse_claimed_homeowner_exemption",
        type="boolean",
        label="Did your spouse/RDP claim the homeowner's property tax exemption anytime during 2025?",
        description="Whether your spouse/RDP claimed the California homeowner's property tax exemption at any time during 2025.",
    )
    if you_claimed and spouse_claimed:
        return value(dollars(0), evidence=[form_label, q7_instr, q9_instr])
    if not you_claimed and not spouse_claimed:
        return value(dollars(120), evidence=[form_label, q2_instr, q7_instr, q9_instr, q11_instr])
    lived_apart = fact(
        context,
        "lived_apart_from_spouse_all_year",
        type="boolean",
        label="Lived apart from spouse/RDP at all times during the year",
        description="Whether you and your spouse/RDP maintained separate residences for the entire year in 2025.",
    )
    if lived_apart:
        return value(dollars(60), evidence=[form_label, q2_instr, q7_instr, q9_instr, q10_instr, q11_instr])
    return value(dollars(0), evidence=[form_label, q7_instr, q9_instr, q10_instr])


@field_rule(
    target="ca.source_documents.2025_540_2ez.page_2.field_27",
    type="money",
    mode="calculated",
    provides="credits",
)
def total_credits(context):
    line_18 = field(context, "ca.source_documents.2025_540_2ez.page_2.field_25", type="money", blank="zero")
    line_19 = field(context, "ca.source_documents.2025_540_2ez.page_2.field_26", type="money", blank="zero")
    return value(
        line_18 + line_19,
        evidence=[embedded("Line 20 . Credits. Add line 18 and line 19.")],
    )


@field_rule(
    target="ca.source_documents.2025_540_2ez.page_2.field_28",
    type="money",
    mode="calculated",
    provides="tax_after_credits",
)
def tax_after_credits(context):
    line_17 = field(context, "ca.source_documents.2025_540_2ez.page_2.field_24", type="money")
    line_20 = field(context, "ca.source_documents.2025_540_2ez.page_2.field_27", type="money", blank="zero")
    source = embedded("Line 21 . Tax. Subtract line 20 from line 17 . If zero or less, enter 0.")
    if line_17 is None:
        return no_value(evidence=[source])
    return value(max(dollars(0), line_17 - line_20), evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540_2ez.page_2.field_29",
    type="money",
    mode="user_entry",
)
def total_tax_withheld(context):
    withheld = fact(
        context,
        "total_tax_withheld",
        type="money",
        label="22 Total tax withheld (federal Form W-2, box 17 or federal Form 1099-R, box 14).",
        description="Total California income tax withheld from all federal Forms W-2 (box 17) and federal Forms 1099-R (box 14).",
    )
    return value(
        withheld,
        evidence=[
            embedded("Line 22 . Total tax withheld (federal Form W-2, box 17 or federal Form 1099-R, box 14)."),
            instruction(
                "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0028",
                "Enter the amount from federal Form(s) W-2, box 17, or federal Form 1099-R,\nDistributions From Pensions, Annuities, Retirement or Proﬁt-Sharing Plans, IRAs,\nInsurance Contracts, etc., box 14.",
            ),
        ],
    )

@field_rule(target="ca.source_documents.2025_540_2ez.page_2.field_30", type="money", mode="copied")
def earned_income_tax_credit_line_23a(context):
    eitc = semantic_value(context, "california_earned_income_tax_credit", type="money", blank="zero")
    return value(
        eitc,
        evidence=[
            embedded("23 a Earned Income Tax Credit (EITC). See instructions. • 23a"),
            instruction(
                "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0029",
                "Enter your Earned Income Tax Credit from form FTB 3514, California Earned\nIncome Tax Credit, line 20.",
            ),
        ],
    )


@field_rule(target="ca.source_documents.2025_540_2ez.page_2.field_31", type="money", mode="copied")
def young_child_tax_credit_line_23b(context):
    yctc = semantic_value(context, "young_child_tax_credit", type="money", blank="zero")
    return value(
        yctc,
        evidence=[
            embedded("b Young Child Tax Credit (YCTC). See instructions. • 23b"),
            instruction(
                "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0030",
                "Enter your Young Child Tax Credit from form FTB 3514, line 28.",
            ),
        ],
    )


@field_rule(target="ca.source_documents.2025_540_2ez.page_2.field_32", type="money", mode="copied")
def foster_youth_tax_credit_line_23c(context):
    fytc = semantic_value(context, "foster_youth_tax_credit", type="money", blank="zero")
    return value(
        fytc,
        evidence=[
            embedded("c Foster Youth Tax Credit (FYTC). See instructions.. • 23c"),
            instruction(
                "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0031",
                "Enter your Foster Youth Tax Credit from form FTB 3514, line 39.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_2ez.page_2.field_33",
    type="money",
    mode="calculated",
    provides="form_540_2ez_total_payments",
)
def total_payments_line_25(context):
    line_22 = field(context, "ca.source_documents.2025_540_2ez.page_2.field_29", type="money", blank="zero")
    line_23a = field(context, "ca.source_documents.2025_540_2ez.page_2.field_30", type="money", blank="zero")
    line_23b = field(context, "ca.source_documents.2025_540_2ez.page_2.field_31", type="money", blank="zero")
    line_23c = field(context, "ca.source_documents.2025_540_2ez.page_2.field_32", type="money", blank="zero")
    total = line_22 + line_23a + line_23b + line_23c
    return value(
        total,
        evidence=[embedded("25 Total payments. Add line 22, line 23a, line 23b, and line 23c.")],
    )

@field_rule(
    target="ca.source_documents.2025_540_2ez.page_2.field_34",
    type="money",
    mode="calculated",
    provides="form_540_2ez_use_tax",
)
def use_tax_line_26(context):
    form_cite = embedded("26 Use tax. Do not leave blank. See instructions.")
    if fact(context, "is_amended_return", type="boolean", label="Amended return"):
        original = fact(context, "use_tax.original_return_amount", type="money", label="Use tax on original return")
        amended = instruction(
            "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0066",
            "Enter the amount from your original return.",
        )
        if original is None:
            return no_value(evidence=[form_cite, amended])
        return value(original, evidence=[form_cite, amended])
    required_cite = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0032",
        "You are required to enter a number on this line.",
    )
    table_cite = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0038",
        "Simply include the use tax liability that\ncorresponds to your California Adjusted Gross Income (found on Line 16) and enter\nit on Line 26.",
    )
    line4_cite = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0034",
        "4. If you choose to estimate the use tax due on individual, non-business items\npurchased for less than $1,000 each, enter the use tax amount due from the\nEstimated Use Tax Lookup Table. If all of your purchases are included in Line 1,\nenter -0-.",
    )
    line3_cite = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0034",
        "3. Multiply Line 1 by the tax rate on Line 2. Enter result here.",
    )
    line5_cite = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0034",
        "5. Add Lines 3 and 4. This is your total use tax.",
    )
    line7_cite = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0034",
        "7. Subtract Line 6 from Line 5. This is the total use tax due. Enter the amount due\non Line 26. If the amount is less than zero, enter -0-.",
    )
    credit_cite = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0037",
        "You\ncannot claim a credit for more than the amount of use tax that is imposed on your\nuse of property in this state.",
    )

    estimate = election(
        context,
        "use_tax.estimate_small_purchases",
        label="Estimate use tax on nonbusiness items under $1,000 each with the lookup table?",
        description="Use the Estimated Use Tax Lookup Table for individual non-business items purchased for less than $1,000 each.",
    )

    line_4 = dollars(0)
    if estimate:
        line_16 = field(context, "ca.source_documents.2025_540_2ez.page_2.field_23", type="money", blank="zero")
        fixed = lookup(
            context,
            "ca.form5402ez.table.use_tax",
            keys=[line_16],
            type="money",
            column="use_tax_liability",
        )
        rate = lookup(
            context,
            "ca.form5402ez.table.use_tax",
            keys=[line_16],
            type="rate",
            column="agi_rate",
        )
        if rate is not None and rate > 0:
            line_4 = round_dollars(line_16 * rate)
        elif fixed is not None:
            line_4 = fixed

    line_1 = record(
        context,
        "use_tax.worksheet_purchases",
        type="money",
        label="Purchases subject to California use tax, from your receipts",
        description="Purchases from out-of-state sellers made without payment of California sales/use tax. If estimating small purchases with the lookup table, include only items of $1,000 or more and business purchases.",
    )
    if line_1 is None or line_1 <= dollars(0):
        if estimate:
            return value(line_4, evidence=[form_cite, required_cite, table_cite])
        return value(dollars(0), evidence=[form_cite, required_cite])

    line_2 = fact(
        context,
        "use_tax.sales_and_use_tax_rate",
        type="rate",
        label="California sales and use tax rate where the property was used",
    )
    if line_2 is None:
        line_2 = 0
    line_3 = round_dollars(line_1 * line_2)
    line_5 = line_3 + line_4

    paid_other = record(
        context,
        "use_tax.sales_tax_paid_other_state",
        type="money",
        label="Sales or use tax paid to another state on these purchases, from your receipts",
    )
    if paid_other is None:
        paid_other = dollars(0)
    line_6 = min(paid_other, line_3)

    line_7 = max(dollars(0), line_5 - line_6)
    return value(
        round_dollars(line_7),
        evidence=[form_cite, required_cite, line3_cite, line4_cite, line5_cite, credit_cite, line7_cite],
    )


@field_rule(target="ca.source_documents.2025_540_2ez.page_2.field_35", type="choice", mode="choice")
def zero_use_tax_no_use_tax_owed_box(context):
    source = embedded("If line 26 is zero, check if: No use tax is owed.")
    note = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0032",
        "If the amount due is zero, you must\n\ncheck the applicable box to indicate that you either owe no use tax, or you paid your\nuse tax obligation directly to the California Department of Tax and Fee\nAdministration.",
    )
    line_26 = field(context, "ca.source_documents.2025_540_2ez.page_2.field_34", type="money")
    if line_26 is None or line_26 != dollars(0):
        return no_value(evidence=[source, note])
    reason = choice(
        context,
        "zero_use_tax_reason",
        label="Why is your use tax zero?",
        description="If line 26 is zero, check the box that applies.",
        options={
            "no_use_tax_owed": "No use tax is owed.",
            "paid_use_tax_directly_to_cdtfa": "You paid your use tax obligation directly to CDTFA.",
        },
    )
    if reason == "no_use_tax_owed":
        return value("no_use_tax_owed", evidence=[source, note])
    return no_value(evidence=[source, note])


@field_rule(target="ca.source_documents.2025_540_2ez.page_2.field_36", type="choice", mode="choice")
def zero_use_tax_paid_cdtfa_box(context):
    source = embedded("You paid your use tax obligation directly to CDTFA.")
    note = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0032",
        "If the amount due is zero, you must\n\ncheck the applicable box to indicate that you either owe no use tax, or you paid your\nuse tax obligation directly to the California Department of Tax and Fee\nAdministration.",
    )
    line_26 = field(context, "ca.source_documents.2025_540_2ez.page_2.field_34", type="money")
    if line_26 is None or line_26 != dollars(0):
        return no_value(evidence=[source, note])
    reason = choice(
        context,
        "zero_use_tax_reason",
        label="Why is your use tax zero?",
        description="If line 26 is zero, check the box that applies.",
        options={
            "no_use_tax_owed": "No use tax is owed.",
            "paid_use_tax_directly_to_cdtfa": "You paid your use tax obligation directly to CDTFA.",
        },
    )
    if reason == "paid_use_tax_directly_to_cdtfa":
        return value("paid_use_tax_directly_to_cdtfa", evidence=[source, note])
    return no_value(evidence=[source, note])

@field_rule(
    target="ca.source_documents.2025_540_2ez.page_3.field_1",
    type="text",
    mode="calculated",
    provides="side_3_taxpayer_name",
)
def side_3_taxpayer_name(context):
    first = field(context, "ca.source_documents.2025_540_2ez.page_1.field_2", type="text")
    middle = field(context, "ca.source_documents.2025_540_2ez.page_1.field_3", type="text")
    last = field(context, "ca.source_documents.2025_540_2ez.page_1.field_4", type="text")
    suffix = field(context, "ca.source_documents.2025_540_2ez.page_1.field_5", type="text")
    source = embedded("Your name:")
    full_name = None
    for part in (first, middle, last, suffix):
        if part is not None and part != "":
            if full_name is None:
                full_name = part
            else:
                full_name = full_name + " " + part
    if full_name is None:
        return no_value(evidence=[source])
    return value(full_name, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540_2ez.page_3.field_2",
    type="text",
    mode="calculated",
    provides="side_3_taxpayer_ssn_or_itin",
)
def side_3_taxpayer_ssn_or_itin(context):
    ssn = field(context, "ca.source_documents.2025_540_2ez.page_1.field_6", type="text")
    source = embedded("Your SSN or ITIN:")
    if ssn is None or ssn == "":
        return no_value(evidence=[source])
    return value(ssn, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540_2ez.page_3.field_3",
    type="boolean",
    mode="user_entry",
)
def full_year_health_care_coverage_checkbox(context):
    form_label = embedded("27 If you and your household had full-year health care coverage, check the box.")
    instr = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0039",
        "Check the box on Form 540 2EZ, line 27, if you, your spouse/RDP (if ﬁling a joint\nreturn), and anyone you can or do claim as a dependent had minimum essential\ncoverage (also referred to as qualifying health care coverage) that covered all of\n2025.",
    )
    covered = fact(
        context,
        "had_full_year_health_care_coverage",
        type="boolean",
        label="Full-year health care coverage for you and your household",
        description="Whether you, your spouse/RDP (if filing a joint return), and anyone you can or do claim as a dependent had minimum essential coverage (including Medicare Part A or C) for all of 2025.",
    )
    if covered is None:
        return no_value(evidence=[form_label, instr])
    return value(covered, evidence=[form_label, instr])


@field_rule(
    target="ca.source_documents.2025_540_2ez.page_3.field_4",
    type="money",
    mode="calculated",
    provides="isr_penalty",
)
def individual_shared_responsibility_penalty(context):
    form_label = embedded("Line 27 . Individual Shared Responsibility (ISR) Penalty. See instructions.")
    no_penalty_instr = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0039",
        "If you check\nthe box on Form 540 2EZ, line 27, you do not owe the individual shared\nresponsibility penalty and do not need to ﬁle form FTB 3853, Health Coverage\nExemptions and Individual Shared Responsibility Penalty.",
    )
    penalty_instr = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0039",
        "If you and your household did not have full-year health care coverage, then go to\nform FTB 3853 to determine if you have an individual shared responsibility penalty.\nEnter your individual shared responsibility penalty from form FTB 3853, Part IV,\nline 1.",
    )
    full_year_coverage = field(
        context,
        "ca.source_documents.2025_540_2ez.page_3.field_3",
        type="boolean",
    )
    if full_year_coverage:
        return value(dollars(0), evidence=[form_label, no_penalty_instr])
    penalty = semantic_value(
        context,
        "individual_shared_responsibility_penalty",
        type="money",
        blank="zero",
    )
    return value(penalty, evidence=[form_label, penalty_instr])


@field_rule(
    target="ca.source_documents.2025_540_2ez.page_3.field_5",
    type="money",
    mode="calculated",
    provides="ca_form5402ez_payments_balance",
)
def payments_balance_line_28(context):
    line_25 = field(
        context,
        "ca.source_documents.2025_540_2ez.page_2.field_33",
        type="money",
        blank="zero",
    )
    line_26 = field(
        context,
        "ca.source_documents.2025_540_2ez.page_2.field_34",
        type="money",
        blank="zero",
    )
    source = embedded("28 Payments balance. If line 25 is more than line 26, subtract line 26 from line 25 . . . . 28")
    if line_25 > line_26:
        return value(line_25 - line_26, evidence=[source])
    return no_value(evidence=[source])

@field_rule(target='ca.source_documents.2025_540_2ez.page_3.field_6', type='money', mode='calculated', provides='ca_form5402ez_use_tax_balance')
def form_540_2ez_use_tax_balance(context):
    line_25 = field(context, 'ca.source_documents.2025_540_2ez.page_2.field_33', type='money', blank='zero')
    line_26 = field(context, 'ca.source_documents.2025_540_2ez.page_2.field_34', type='money', blank='zero')
    evidence = [embedded('Line 29 . Use Tax balance. If line 26 is more than line 25, subtract line 25 from line 26.')]
    if line_26 > line_25:
        return value(line_26 - line_25, evidence=[embedded('Line 29 . Use Tax balance. If line 26 is more than line 25, subtract line 25 from line 26.')])
    return no_value(evidence=[embedded('Line 29 . Use Tax balance. If line 26 is more than line 25, subtract line 25 from line 26.')])

@field_rule(target='ca.source_documents.2025_540_2ez.page_3.field_7', type='money', mode='calculated', provides='ca_form5402ez_payments_after_individual_shared_responsibility_penalty')
def form_540_2ez_payments_after_isr_penalty(context):
    line_27 = field(context, 'ca.source_documents.2025_540_2ez.page_3.field_4', type='money', blank='zero')
    line_28 = field(context, 'ca.source_documents.2025_540_2ez.page_3.field_5', type='money', blank='zero')
    evidence = [embedded('Line 30 . Payments after Individual Shared Responsibility Penalty. If line 28 is more than line 27, subtract line 27 from line 28.')]
    if line_28 > line_27:
        return value(line_28 - line_27, evidence=[embedded('Line 30 . Payments after Individual Shared Responsibility Penalty. If line 28 is more than line 27, subtract line 27 from line 28.')])
    return no_value(evidence=[embedded('Line 30 . Payments after Individual Shared Responsibility Penalty. If line 28 is more than line 27, subtract line 27 from line 28.')])

@field_rule(target='ca.source_documents.2025_540_2ez.page_3.field_8', type='money', mode='calculated', provides='ca_form5402ez_individual_shared_responsibility_penalty_balance')
def form_540_2ez_isr_penalty_balance(context):
    line_27 = field(context, 'ca.source_documents.2025_540_2ez.page_3.field_4', type='money', blank='zero')
    line_28 = field(context, 'ca.source_documents.2025_540_2ez.page_3.field_5', type='money', blank='zero')
    evidence = [embedded('Line 31 . Individual Shared Responsibility Penalty balance. If line 27 is more than line 28, subtract line 28 from line 27.')]
    if line_27 > line_28:
        return value(line_27 - line_28, evidence=[embedded('Line 31 . Individual Shared Responsibility Penalty balance. If line 27 is more than line 28, subtract line 28 from line 27.')])
    return no_value(evidence=[embedded('Line 31 . Individual Shared Responsibility Penalty balance. If line 27 is more than line 28, subtract line 28 from line 27.')])

@field_rule(target='ca.source_documents.2025_540_2ez.page_3.field_9', type='money', mode='calculated', provides='ca_form5402ez_overpaid_tax')
def form_540_2ez_overpaid_tax(context):
    line_21 = field(context, 'ca.source_documents.2025_540_2ez.page_2.field_28', type='money')
    line_30 = field(context, 'ca.source_documents.2025_540_2ez.page_3.field_7', type='money', blank='zero')
    evidence = [embedded('Line 32 . Overpaid tax. If line 30 is more than line 21, subtract line 21 from line 30.'), instruction('ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0040', 'If the amount on line 30 is more than the amount on line 21, your payments and\ncredits are more than your tax. Subtract the amount on line 21 from line 30. Enter\nthe result on line 32.')]
    if line_21 is None:
        return no_value(evidence=[embedded('Line 32 . Overpaid tax. If line 30 is more than line 21, subtract line 21 from line 30.'), instruction('ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0040', 'If the amount on line 30 is more than the amount on line 21, your payments and\ncredits are more than your tax. Subtract the amount on line 21 from line 30. Enter\nthe result on line 32.')])
    if line_30 > line_21:
        return value(line_30 - line_21, evidence=[embedded('Line 32 . Overpaid tax. If line 30 is more than line 21, subtract line 21 from line 30.'), instruction('ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0040', 'If the amount on line 30 is more than the amount on line 21, your payments and\ncredits are more than your tax. Subtract the amount on line 21 from line 30. Enter\nthe result on line 32.')])
    return no_value(evidence=[embedded('Line 32 . Overpaid tax. If line 30 is more than line 21, subtract line 21 from line 30.'), instruction('ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0040', 'If the amount on line 30 is more than the amount on line 21, your payments and\ncredits are more than your tax. Subtract the amount on line 21 from line 30. Enter\nthe result on line 32.')])

@field_rule(target='ca.source_documents.2025_540_2ez.page_3.field_10', type='money', mode='calculated', provides='ca_form5402ez_tax_due')
def form_540_2ez_tax_due(context):
    line_21 = field(context, 'ca.source_documents.2025_540_2ez.page_2.field_28', type='money')
    line_30 = field(context, 'ca.source_documents.2025_540_2ez.page_3.field_7', type='money', blank='zero')
    evidence = [embedded('Line 33 . Tax due. If line 30 is less than line 21, subtract line 30 from line 21 . See instructions.'), instruction('ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0040', 'If the amount on line 30 is less than the amount on line 21, subtract the amount on\nline 30 from the amount on line 21. Enter the result on line 33.')]
    if line_21 is None:
        return no_value(evidence=[embedded('Line 33 . Tax due. If line 30 is less than line 21, subtract line 30 from line 21 . See instructions.'), instruction('ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0040', 'If the amount on line 30 is less than the amount on line 21, subtract the amount on\nline 30 from the amount on line 21. Enter the result on line 33.')])
    if line_30 < line_21:
        return value(line_21 - line_30, evidence=[embedded('Line 33 . Tax due. If line 30 is less than line 21, subtract line 30 from line 21 . See instructions.'), instruction('ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0040', 'If the amount on line 30 is less than the amount on line 21, subtract the amount on\nline 30 from the amount on line 21. Enter the result on line 33.')])
    return no_value(evidence=[embedded('Line 33 . Tax due. If line 30 is less than line 21, subtract line 30 from line 21 . See instructions.'), instruction('ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0040', 'If the amount on line 30 is less than the amount on line 21, subtract the amount on\nline 30 from the amount on line 21. Enter the result on line 33.')])

@field_rule(
    target="ca.source_documents.2025_540_2ez.page_3.field_11",
    type="money",
    mode="calculated",
    provides="voluntary_contribution_california_seniors_special_fund",
)
def voluntary_contribution_california_seniors_special_fund(context):
    form_label = embedded("California Seniors Special Fund. See instructions")
    whole_dollar_instr = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0060",
        "Make voluntary contributions of $1 or more in whole dollar amounts to the funds\nlisted below.",
    )
    code_400_instr = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0060",
        "Code 400, California Seniors Special Fund\nIf you and/or your spouse/RDP are 65 years of age or older as of January 1, 2026,\nand claim the Senior Exemption Credit, you may make a combined total\ncontribution of up to $306 or $153 per spouse/RDP.",
    )

    line_18 = field(
        context,
        "ca.source_documents.2025_540_2ez.page_2.field_25",
        type="money",
    )
    if line_18 is None or line_18 <= dollars(0):
        return no_value(evidence=[form_label, code_400_instr])

    desired = fact(
        context,
        "contributions.california_seniors_special_fund",
        type="money",
        label="California Seniors Special Fund voluntary contribution (Code 400)",
        description="Desired whole-dollar voluntary contribution ($1 or more) to the California Seniors Special Fund, up to your Senior Exemption Credit on line 18 ($153 for 1 senior or $306 for 2 seniors).",
    )
    if desired is None or desired <= dollars(0):
        return no_value(evidence=[form_label, whole_dollar_instr, code_400_instr])

    whole_dollar_contribution = round_dollars(desired)
    if whole_dollar_contribution <= dollars(0):
        return no_value(evidence=[form_label, whole_dollar_instr, code_400_instr])

    capped_contribution = min(whole_dollar_contribution, line_18)
    return value(
        capped_contribution,
        evidence=[form_label, whole_dollar_instr, code_400_instr],
    )


@field_rule(
    target="ca.source_documents.2025_540_2ez.page_3.field_12",
    type="money",
    mode="user_entry",
)
def voluntary_contribution_alzheimers_disease_and_related_dementia(context):
    form_label = embedded("Alzheimer’s Disease and Related Dementia Voluntary Tax Contribution Fund")
    whole_dollar_instr = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0060",
        "Make voluntary contributions of $1 or more in whole dollar amounts to the funds\nlisted below.",
    )
    code_401_instr = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0060",
        "Code 401, Alzheimer’s Disease and Related Dementia Voluntary Tax Contribution\nFund\nContributions will be used to provide grants to California scientists to study\nAlzheimer’s disease and related disorders.",
    )

    contribution = fact(
        context,
        "voluntary_contribution_alzheimers_disease_and_related_dementia",
        type="money",
        label="Alzheimer’s Disease and Related Dementia Voluntary Tax Contribution Fund (Code 401)",
        description="Voluntary whole-dollar contribution ($1 or more) to the Alzheimer’s Disease and Related Dementia Voluntary Tax Contribution Fund.",
    )
    if contribution is None:
        return no_value(evidence=[form_label, whole_dollar_instr, code_401_instr])
    return value(contribution, evidence=[form_label, whole_dollar_instr, code_401_instr])


@field_rule(
    target="ca.source_documents.2025_540_2ez.page_3.field_13",
    type="money",
    mode="user_entry",
)
def voluntary_contribution_rare_and_endangered_species(context):
    form_label = embedded("Rare and Endangered Species Preservation Voluntary Tax Contribution Program")
    whole_dollar_instr = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0060",
        "Make voluntary contributions of $1 or more in whole dollar amounts to the funds\nlisted below.",
    )
    code_403_instr = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0060",
        "Code 403, Rare and Endangered Species Preservation Voluntary Tax\nContribution Program\nContributions will be used to help protect and conserve California’s many\nthreatened and endangered species and the wild lands that they need to survive,\nfor the enjoyment and beneﬁt of you and future generations of Californians.",
    )

    contribution = fact(
        context,
        "voluntary_contribution_rare_and_endangered_species",
        type="money",
        label="Rare and Endangered Species Preservation Voluntary Tax Contribution Program (Code 403)",
        description="Voluntary whole-dollar contribution ($1 or more) to the Rare and Endangered Species Preservation Voluntary Tax Contribution Program.",
    )
    if contribution is None:
        return no_value(evidence=[form_label, whole_dollar_instr, code_403_instr])
    return value(contribution, evidence=[form_label, whole_dollar_instr, code_403_instr])


@field_rule(
    target="ca.source_documents.2025_540_2ez.page_3.field_14",
    type="money",
    mode="user_entry",
)
def voluntary_contribution_california_breast_cancer_research(context):
    form_label = embedded("California Breast Cancer Research Voluntary Tax Contribution Fund.")
    whole_dollar_instr = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0060",
        "Make voluntary contributions of $1 or more in whole dollar amounts to the funds\nlisted below.",
    )
    code_405_instr = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0060",
        "Code 405, California Breast Cancer Research Voluntary Tax Contribution Fund\nContributions will fund research toward preventing and curing breast cancer.",
    )

    contribution = fact(
        context,
        "voluntary_contribution_california_breast_cancer_research",
        type="money",
        label="California Breast Cancer Research Voluntary Tax Contribution Fund (Code 405)",
        description="Voluntary whole-dollar contribution ($1 or more) to the California Breast Cancer Research Voluntary Tax Contribution Fund.",
    )
    if contribution is None:
        return no_value(evidence=[form_label, whole_dollar_instr, code_405_instr])
    return value(contribution, evidence=[form_label, whole_dollar_instr, code_405_instr])


@field_rule(
    target="ca.source_documents.2025_540_2ez.page_3.field_15",
    type="money",
    mode="user_entry",
)
def voluntary_contribution_california_firefighters_memorial(context):
    form_label = embedded("California Firefighters’ Memorial Voluntary Tax Contribution Fund.")
    whole_dollar_instr = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0060",
        "Make voluntary contributions of $1 or more in whole dollar amounts to the funds\nlisted below.",
    )
    code_406_instr = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0060",
        "Code 406, California Fireﬁghters’ Memorial Voluntary Tax Contribution Fund\nContributions will be used for the repair and maintenance of the California\nFireﬁghters’ Memorial on the grounds of the State Capitol, ceremonies to honor the\nmemory of fallen ﬁreﬁghters and to assist surviving loved ones, and for an\ninformational guide detailing survivor beneﬁts to assist the spouses/RDPs and\nchildren of fallen ﬁreﬁghters.",
    )

    contribution = fact(
        context,
        "voluntary_contribution_california_firefighters_memorial",
        type="money",
        label="California Firefighters’ Memorial Voluntary Tax Contribution Fund (Code 406)",
        description="Voluntary whole-dollar contribution ($1 or more) to the California Firefighters’ Memorial Voluntary Tax Contribution Fund.",
    )
    if contribution is None:
        return no_value(evidence=[form_label, whole_dollar_instr, code_406_instr])
    return value(contribution, evidence=[form_label, whole_dollar_instr, code_406_instr])

@field_rule(
    target="ca.source_documents.2025_540_2ez.page_3.field_16",
    type="money",
    mode="user_entry",
)
def voluntary_contribution_emergency_food_for_families(context):
    contribution = fact(
        context,
        "voluntary_contribution_emergency_food_for_families",
        type="money",
        label="Emergency Food for Families Voluntary Tax Contribution Fund.",
    )
    return value(
        contribution,
        evidence=[
            embedded("Emergency Food for Families Voluntary Tax Contribution Fund."),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540_2ez.page_3.field_17",
    type="money",
    mode="user_entry",
)
def voluntary_contribution_peace_officer_memorial_foundation(context):
    contribution = fact(
        context,
        "voluntary_contribution_peace_officer_memorial_foundation",
        type="money",
        label="California Peace Officer Memorial Foundation Voluntary Tax Contribution Fund.",
    )
    return value(
        contribution,
        evidence=[
            embedded("California Peace Officer Memorial Foundation Voluntary Tax Contribution Fund."),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540_2ez.page_3.field_18",
    type="money",
    mode="user_entry",
)
def voluntary_contribution_california_cancer_research(context):
    contribution = fact(
        context,
        "voluntary_contribution_california_cancer_research",
        type="money",
        label="California Cancer Research Voluntary Tax Contribution Fund.",
    )
    return value(
        contribution,
        evidence=[
            embedded("California Cancer Research Voluntary Tax Contribution Fund."),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540_2ez.page_3.field_19",
    type="money",
    mode="user_entry",
)
def voluntary_contribution_school_supplies_for_homeless_children(context):
    contribution = fact(
        context,
        "voluntary_contribution_school_supplies_for_homeless_children",
        type="money",
        label="School Supplies for Homeless Children Voluntary Tax Contribution Fund",
    )
    return value(
        contribution,
        evidence=[
            embedded("School Supplies for Homeless Children Voluntary Tax Contribution Fund"),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540_2ez.page_3.field_20",
    type="money",
    mode="user_entry",
)
def voluntary_contribution_state_parks_protection_fund(context):
    contribution = fact(
        context,
        "voluntary_contribution_state_parks_protection_fund",
        type="money",
        label="State Parks Protection Fund/Parks Pass Purchase",
    )
    return value(
        contribution,
        evidence=[
            embedded("State Parks Protection Fund/Parks Pass Purchase"),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540_2ez.page_3.field_21",
    type="money",
    mode="user_entry",
)
def voluntary_contribution_protect_our_coast_and_oceans(context):
    form_label = embedded("Protect Our Coast and Oceans Voluntary Tax Contribution Fund")
    whole_dollar_instr = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0060",
        "Make voluntary contributions of $1 or more in whole dollar amounts to the funds\nlisted below.",
    )
    code_424_instr = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0060",
        "Code 424, Protect Our Coast and Oceans Voluntary Tax Contribution Fund\nContributions will be used to provide grants to community organizations working to\nprotect, restore, and enhance the California coast and ocean.",
    )
    contribution = fact(
        context,
        "voluntary_contribution_protect_our_coast_and_oceans",
        type="money",
        label="Protect Our Coast and Oceans Voluntary Tax Contribution Fund (Code 424)",
        description="Voluntary whole-dollar contribution ($1 or more) to the Protect Our Coast and Oceans Voluntary Tax Contribution Fund.",
    )
    if contribution is None:
        return no_value(evidence=[form_label, whole_dollar_instr, code_424_instr])
    return value(contribution, evidence=[form_label, whole_dollar_instr, code_424_instr])


@field_rule(
    target="ca.source_documents.2025_540_2ez.page_3.field_22",
    type="money",
    mode="user_entry",
)
def voluntary_contribution_prevention_of_animal_homelessness_and_cruelty(context):
    form_label = embedded(
        "Prevention of Animal Homelessness and Cruelty Voluntary Tax Contribution Fund"
    )
    whole_dollar_instr = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0060",
        "Make voluntary contributions of $1 or more in whole dollar amounts to the funds\nlisted below.",
    )
    code_431_instr = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0060",
        "Code 431, Prevention of Animal Homelessness and Cruelty Voluntary Tax\nContribution Fund\nContributions will be used to fund programs designed to prevent and eliminate cat\nand dog homelessness, including spay and neuter programs.",
    )
    contribution = fact(
        context,
        "voluntary_contribution_prevention_of_animal_homelessness_and_cruelty",
        type="money",
        label="Prevention of Animal Homelessness and Cruelty Voluntary Tax Contribution Fund (Code 431)",
        description="Voluntary whole-dollar contribution ($1 or more) to the Prevention of Animal Homelessness and Cruelty Voluntary Tax Contribution Fund.",
    )
    if contribution is None:
        return no_value(evidence=[form_label, whole_dollar_instr, code_431_instr])
    return value(contribution, evidence=[form_label, whole_dollar_instr, code_431_instr])


@field_rule(
    target="ca.source_documents.2025_540_2ez.page_3.field_23",
    type="money",
    mode="user_entry",
)
def voluntary_contribution_california_senior_citizen_advocacy(context):
    form_label = embedded(
        "California Senior Citizen Advocacy Voluntary Tax Contribution Fund"
    )
    whole_dollar_instr = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0060",
        "Make voluntary contributions of $1 or more in whole dollar amounts to the funds\nlisted below.",
    )
    code_438_instr = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0060",
        "Code 438, California Senior Citizen Advocacy Voluntary Tax Contribution Fund\nContributions will be used to conduct the sessions of the California Senior\nLegislature and to support its ongoing activities on behalf of older persons.",
    )
    contribution = fact(
        context,
        "voluntary_contribution_california_senior_citizen_advocacy",
        type="money",
        label="California Senior Citizen Advocacy Voluntary Tax Contribution Fund (Code 438)",
        description="Voluntary whole-dollar contribution ($1 or more) to the California Senior Citizen Advocacy Voluntary Tax Contribution Fund.",
    )
    if contribution is None:
        return no_value(evidence=[form_label, whole_dollar_instr, code_438_instr])
    return value(contribution, evidence=[form_label, whole_dollar_instr, code_438_instr])


@field_rule(
    target="ca.source_documents.2025_540_2ez.page_3.field_24",
    type="money",
    mode="user_entry",
)
def voluntary_contribution_native_california_wildlife_rehabilitation(context):
    form_label = embedded(
        "Native California Wildlife Rehabilitation Voluntary Tax Contribution Fund"
    )
    whole_dollar_instr = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0060",
        "Make voluntary contributions of $1 or more in whole dollar amounts to the funds\nlisted below.",
    )
    code_439_instr = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0060",
        "Code 439, Native California Wildlife Rehabilitation Voluntary Tax Contribution\nFund\nContributions will be used to support the rehabilitation of injured, sick, or orphaned\nnative wildlife and for wildlife conservation education.",
    )
    contribution = fact(
        context,
        "voluntary_contribution_native_california_wildlife_rehabilitation",
        type="money",
        label="Native California Wildlife Rehabilitation Voluntary Tax Contribution Fund (Code 439)",
        description="Voluntary whole-dollar contribution ($1 or more) to the Native California Wildlife Rehabilitation Voluntary Tax Contribution Fund.",
    )
    if contribution is None:
        return no_value(evidence=[form_label, whole_dollar_instr, code_439_instr])
    return value(contribution, evidence=[form_label, whole_dollar_instr, code_439_instr])


@field_rule(
    target="ca.source_documents.2025_540_2ez.page_4.field_1",
    type="text",
    mode="calculated",
    provides="side_4_taxpayer_name",
)
def side_4_taxpayer_name(context):
    first = field(context, "ca.source_documents.2025_540_2ez.page_1.field_2", type="text")
    middle = field(context, "ca.source_documents.2025_540_2ez.page_1.field_3", type="text")
    last = field(context, "ca.source_documents.2025_540_2ez.page_1.field_4", type="text")
    suffix = field(context, "ca.source_documents.2025_540_2ez.page_1.field_5", type="text")
    source = embedded("Your name:")
    full_name = None
    for part in (first, middle, last, suffix):
        if part is not None and part != "":
            if full_name is None:
                full_name = part
            else:
                full_name = full_name + " " + part
    if full_name is None:
        return no_value(evidence=[source])
    return value(full_name, evidence=[source])

@field_rule(
    target="ca.source_documents.2025_540_2ez.page_4.field_2",
    type="text",
    mode="calculated",
    provides="side_4_taxpayer_ssn_or_itin",
)
def side_4_taxpayer_ssn_or_itin(context):
    ssn = field(context, "ca.source_documents.2025_540_2ez.page_1.field_6", type="text")
    source = embedded("Your SSN or ITIN:")
    if ssn is None or ssn == "":
        return no_value(evidence=[source])
    return value(ssn, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540_2ez.page_4.field_3",
    type="money",
    mode="user_entry",
)
def voluntary_contribution_mental_health_crisis_prevention(context):
    form_label = embedded(
        "Mental Health Crisis Prevention Voluntary Tax Contribution Fund"
    )
    whole_dollar_instr = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0060",
        "Make voluntary contributions of $1 or more in whole dollar amounts to the funds\nlisted below.",
    )
    code_445_instr = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0060",
        "Code 445, Mental Health Crisis Prevention Voluntary Tax Contribution Fund\nContributions will be used to fund the Crisis Intervention Team program that trains\npeace ofﬁcers to assist and engage safely with persons living with mental illness.",
    )
    contribution = fact(
        context,
        "voluntary_contribution_mental_health_crisis_prevention",
        type="money",
        label="Mental Health Crisis Prevention Voluntary Tax Contribution Fund (Code 445)",
        description="Voluntary whole-dollar contribution ($1 or more) to the Mental Health Crisis Prevention Voluntary Tax Contribution Fund.",
    )
    if contribution is None:
        return no_value(evidence=[form_label, whole_dollar_instr, code_445_instr])
    return value(contribution, evidence=[form_label, whole_dollar_instr, code_445_instr])


@field_rule(
    target="ca.source_documents.2025_540_2ez.page_4.field_4",
    type="money",
    mode="user_entry",
)
def voluntary_contribution_california_als_research_network(context):
    form_label = embedded(
        "California ALS Research Network Voluntary Tax Contribution Fund"
    )
    whole_dollar_instr = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0060",
        "Make voluntary contributions of $1 or more in whole dollar amounts to the funds\nlisted below.",
    )
    code_447_instr = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0060",
        "Code 447, California ALS Research Network Voluntary Tax Contribution Fund\nContributions will be used to support the collaboration of clinicians, scientists, and\nacademic and industry research organizations relating to the cure, screening, and\ntreatment of amyotrophic lateral sclerosis (ALS).",
    )
    contribution = fact(
        context,
        "voluntary_contribution_california_als_research_network",
        type="money",
        label="California ALS Research Network Voluntary Tax Contribution Fund (Code 447)",
        description="Voluntary whole-dollar contribution ($1 or more) to the California ALS Research Network Voluntary Tax Contribution Fund.",
    )
    if contribution is None:
        return no_value(evidence=[form_label, whole_dollar_instr, code_447_instr])
    return value(contribution, evidence=[form_label, whole_dollar_instr, code_447_instr])


@field_rule(
    target="ca.source_documents.2025_540_2ez.page_4.field_5",
    type="money",
    mode="user_entry",
)
def voluntary_contribution_california_pediatric_cancer_research(context):
    form_label = embedded(
        "California Pediatric Cancer Research Voluntary Tax Contribution Fund"
    )
    whole_dollar_instr = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0060",
        "Make voluntary contributions of $1 or more in whole dollar amounts to the funds\nlisted below.",
    )
    code_448_instr = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0060",
        "Code 448, California Pediatric Cancer Research Voluntary Tax Contribution Fund\nContributions will be used to support research relating to the cure, screening, and\ntreatment of pediatric cancers.",
    )
    contribution = fact(
        context,
        "voluntary_contribution_california_pediatric_cancer_research",
        type="money",
        label="California Pediatric Cancer Research Voluntary Tax Contribution Fund (Code 448)",
        description="Voluntary whole-dollar contribution ($1 or more) to the California Pediatric Cancer Research Voluntary Tax Contribution Fund.",
    )
    if contribution is None:
        return no_value(evidence=[form_label, whole_dollar_instr, code_448_instr])
    return value(contribution, evidence=[form_label, whole_dollar_instr, code_448_instr])


@field_rule(
    target="ca.source_documents.2025_540_2ez.page_4.field_6",
    type="money",
    mode="user_entry",
)
def voluntary_contribution_parkinsons_disease_research(context):
    form_label = embedded(
        "Parkinson’s Disease Research Voluntary Tax Contribution Fund"
    )
    whole_dollar_instr = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0060",
        "Make voluntary contributions of $1 or more in whole dollar amounts to the funds\nlisted below.",
    )
    code_449_instr = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0060",
        "Code 449, Parkinson’s Disease Research Voluntary Tax Contribution Fund\nContributions will be used to support the Richard Paul Hemann Parkinson’s Disease\nProgram.",
    )
    contribution = fact(
        context,
        "voluntary_contribution_parkinsons_disease_research",
        type="money",
        label="Parkinson’s Disease Research Voluntary Tax Contribution Fund (Code 449)",
        description="Voluntary whole-dollar contribution ($1 or more) to the Parkinson’s Disease Research Voluntary Tax Contribution Fund.",
    )
    if contribution is None:
        return no_value(evidence=[form_label, whole_dollar_instr, code_449_instr])
    return value(contribution, evidence=[form_label, whole_dollar_instr, code_449_instr])

@field_rule(
    target="ca.source_documents.2025_540_2ez.page_4.field_7",
    type="money",
    mode="calculated",
    provides="total_voluntary_contributions",
)
def total_voluntary_contributions(context):
    c400 = field(context, "ca.source_documents.2025_540_2ez.page_3.field_11", type="money", blank="zero")
    c401 = field(context, "ca.source_documents.2025_540_2ez.page_3.field_12", type="money", blank="zero")
    c403 = field(context, "ca.source_documents.2025_540_2ez.page_3.field_13", type="money", blank="zero")
    c405 = field(context, "ca.source_documents.2025_540_2ez.page_3.field_14", type="money", blank="zero")
    c406 = field(context, "ca.source_documents.2025_540_2ez.page_3.field_15", type="money", blank="zero")
    c407 = field(context, "ca.source_documents.2025_540_2ez.page_3.field_16", type="money", blank="zero")
    c408 = field(context, "ca.source_documents.2025_540_2ez.page_3.field_17", type="money", blank="zero")
    c413 = field(context, "ca.source_documents.2025_540_2ez.page_3.field_18", type="money", blank="zero")
    c422 = field(context, "ca.source_documents.2025_540_2ez.page_3.field_19", type="money", blank="zero")
    c423 = field(context, "ca.source_documents.2025_540_2ez.page_3.field_20", type="money", blank="zero")
    c424 = field(context, "ca.source_documents.2025_540_2ez.page_3.field_21", type="money", blank="zero")
    c431 = field(context, "ca.source_documents.2025_540_2ez.page_3.field_22", type="money", blank="zero")
    c438 = field(context, "ca.source_documents.2025_540_2ez.page_3.field_23", type="money", blank="zero")
    c439 = field(context, "ca.source_documents.2025_540_2ez.page_3.field_24", type="money", blank="zero")
    c445 = field(context, "ca.source_documents.2025_540_2ez.page_4.field_3", type="money", blank="zero")
    c447 = field(context, "ca.source_documents.2025_540_2ez.page_4.field_4", type="money", blank="zero")
    c448 = field(context, "ca.source_documents.2025_540_2ez.page_4.field_5", type="money", blank="zero")
    c449 = field(context, "ca.source_documents.2025_540_2ez.page_4.field_6", type="money", blank="zero")

    total = (
        c400 + c401 + c403 + c405 + c406 + c407 + c408 + c413 + c422
        + c423 + c424 + c431 + c438 + c439 + c445 + c447 + c448 + c449
    )
    if total > dollars(0):
        return value(
            total,
            evidence=[
                embedded("Add amounts in code 400 through code 449. This is your total contribution"),
                instruction(
                    "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0041",
                    "Add amounts in code 400 through code 449. Enter the result on line 34.",
                ),
            ],
        )
    return no_value(
        evidence=[
            embedded("Add amounts in code 400 through code 449. This is your total contribution"),
            instruction(
                "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0041",
                "Add amounts in code 400 through code 449. Enter the result on line 34.",
            ),
        ]
    )

@field_rule(
    target="ca.source_documents.2025_540_2ez.page_4.field_8",
    type="money",
    mode="calculated",
    provides="amount_you_owe_540_2ez",
)
def amount_you_owe_540_2ez(context):
    line_21 = field(context, "ca.source_documents.2025_540_2ez.page_2.field_28", type="money")
    if line_21 is None:
        return no_value(
            evidence=[
                embedded("AMOUNT YOU OWE. Add line 29, line 31, line 33, and line 34. See instructions. Do not send cash."),
            ]
        )

    line_32 = field(context, "ca.source_documents.2025_540_2ez.page_3.field_9", type="money")
    line_34 = field(context, "ca.source_documents.2025_540_2ez.page_4.field_7", type="money", blank="zero")

    if line_32 is not None:
        if line_34 > line_32:
            return value(
                line_34 - line_32,
                evidence=[
                    embedded("AMOUNT YOU OWE. Add line 29, line 31, line 33, and line 34. See instructions. Do not send cash."),
                    instruction(
                        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0042",
                        "If you have an amount on line 32 and the amount on line 34 is more than line 32,\nsubtract line 32 from line 34. Enter the difference on line 35.",
                    ),
                ],
            )
        return no_value(
            evidence=[
                embedded("AMOUNT YOU OWE. Add line 29, line 31, line 33, and line 34. See instructions. Do not send cash."),
                instruction(
                    "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0042",
                    "If you have an amount on line 32 and the amount on line 34 is more than line 32,\nsubtract line 32 from line 34. Enter the difference on line 35.",
                ),
            ]
        )

    line_29 = field(context, "ca.source_documents.2025_540_2ez.page_3.field_6", type="money", blank="zero")
    line_31 = field(context, "ca.source_documents.2025_540_2ez.page_3.field_8", type="money", blank="zero")
    line_33 = field(context, "ca.source_documents.2025_540_2ez.page_3.field_10", type="money", blank="zero")
    total_owe = line_29 + line_31 + line_33 + line_34
    if total_owe > dollars(0):
        return value(
            total_owe,
            evidence=[
                embedded("AMOUNT YOU OWE. Add line 29, line 31, line 33, and line 34. See instructions. Do not send cash."),
                instruction(
                    "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0042",
                    "If you do not have an amount on line 32, add the amount on line 29, line 31, line 33,\nand line 34. Enter the result on line 35.",
                ),
            ],
        )
    return no_value(
        evidence=[
            embedded("AMOUNT YOU OWE. Add line 29, line 31, line 33, and line 34. See instructions. Do not send cash."),
            instruction(
                "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0042",
                "If you do not have an amount on line 32, add the amount on line 29, line 31, line 33,\nand line 34. Enter the result on line 35.",
            ),
        ]
    )

@field_rule(
    target="ca.source_documents.2025_540_2ez.page_4.field_9",
    type="money",
    mode="calculated",
    provides="refund_or_no_amount_due_540_2ez",
)
def refund_or_no_amount_due_540_2ez(context):
    line_32 = field(context, "ca.source_documents.2025_540_2ez.page_3.field_9", type="money")
    if line_32 is None:
        return no_value(
            evidence=[
                embedded("REFUND OR NO AMOUNT DUE. Subtract line 34 from line 32. See instructions."),
            ]
        )

    line_34 = field(context, "ca.source_documents.2025_540_2ez.page_4.field_7", type="money")
    if line_34 is None:
        return value(
            line_32,
            evidence=[
                embedded("REFUND OR NO AMOUNT DUE. Subtract line 34 from line 32. See instructions."),
                instruction(
                    "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0049",
                    "Enter the amount from line 32 on line 36. This is your refund amount.",
                ),
            ],
        )

    if line_34 > line_32:
        return value(
            dollars(0),
            evidence=[
                embedded("REFUND OR NO AMOUNT DUE. Subtract line 34 from line 32. See instructions."),
                instruction(
                    "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0049",
                    "More than the amount on line 32, enter zero on line 36.",
                ),
            ],
        )

    return value(
        line_32 - line_34,
        evidence=[
            embedded("REFUND OR NO AMOUNT DUE. Subtract line 34 from line 32. See instructions."),
            instruction(
                "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0049",
                "Less than the amount on line 32, subtract line 34 from line 32 and enter the\ndifference on line 36. This is your refund amount.",
            ),
        ],
    )

@field_rule(target="ca.source_documents.2025_540_2ez.page_4.field_10", type="money", mode="user_entry")
def direct_deposit_amount_account_1(context):
    amount = fact(
        context,
        "direct_deposit_amount.direct_deposit_account_1",
        type="money",
        label="37 Direct deposit amount",
        description="Enter the portion of your refund you want directly deposited into the first account.",
    )
    return value(
        amount,
        evidence=[
            embedded("Line 37. First Account Direct deposit amount."),
            instruction(
                "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0050",
                "Enter the portion of your refund you want directly deposited into each account.",
            ),
        ],
    )


@field_rule(target="ca.source_documents.2025_540_2ez.page_4.field_11", type="text", mode="user_entry")
def routing_number_account_1(context):
    routing = fact(
        context,
        "routing_number.direct_deposit_account_1",
        type="text",
        label="Routing number (first account)",
        description="The routing number must be nine digits.",
    )
    return value(
        routing,
        evidence=[
            embedded("Line 37. First Account. Routing number."),
            instruction(
                "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0050",
                "The routing number must be nine digits. The ﬁrst two digits must be 01 through 12\nor 21 through 32.",
            ),
        ],
    )


@field_rule(target="ca.source_documents.2025_540_2ez.page_4.field_12", type="choice", mode="choice")
def account_type_account_1_checking_box(context):
    refund_amt = field(context, "ca.source_documents.2025_540_2ez.page_4.field_9", type="money")
    if refund_amt is None or refund_amt <= dollars(0):
        return no_value()
    account_type = choice(
        context,
        "account_type.direct_deposit_account_1",
        label="Account type (first account)",
        description="Check the appropriate box for the type of account.",
        options={"checking": "Checking", "savings": "Savings"},
    )
    source = embedded("Checking")
    note = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0050",
        "Check the appropriate box for the type of account. Do not check more than one box\nfor each line.",
    )
    if account_type == "checking":
        return value("checking", evidence=[source, note])
    return no_value(evidence=[source, note])


@field_rule(target="ca.source_documents.2025_540_2ez.page_4.field_13", type="choice", mode="choice")
def account_type_account_1_savings_box(context):
    refund_amt = field(context, "ca.source_documents.2025_540_2ez.page_4.field_9", type="money")
    if refund_amt is None or refund_amt <= dollars(0):
        return no_value()
    account_type = choice(
        context,
        "account_type.direct_deposit_account_1",
        label="Account type (first account)",
        description="Check the appropriate box for the type of account.",
        options={"checking": "Checking", "savings": "Savings"},
    )
    source = embedded("Savings")
    note = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0050",
        "Check the appropriate box for the type of account. Do not check more than one box\nfor each line.",
    )
    if account_type == "savings":
        return value("savings", evidence=[source, note])
    return no_value(evidence=[source, note])


@field_rule(target="ca.source_documents.2025_540_2ez.page_4.field_14", type="text", mode="user_entry")
def account_number_account_1(context):
    account = fact(
        context,
        "account_number.direct_deposit_account_1",
        type="text",
        label="Account number (first account)",
        description="Up to 17 characters; include hyphens but omit spaces and special symbols.",
    )
    return value(
        account,
        evidence=[
            embedded("Line 37 . First Account number."),
            instruction(
                "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0050",
                "The\naccount number can be up to 17 characters and can include numbers and letters.\nInclude hyphens, but omit spaces and special symbols.",
            ),
        ],
    )

@field_rule(target="ca.source_documents.2025_540_2ez.page_4.field_15", type="money", mode="user_entry")
def direct_deposit_amount_account_2(context):
    amount = fact(
        context,
        "direct_deposit_amount.direct_deposit_account_2",
        type="money",
        label="38 Direct deposit amount",
        description="Enter the portion of your refund you want directly deposited into the second account.",
    )
    return value(
        amount,
        evidence=[
            embedded("Line 38. Second Account. Direct deposit amount."),
            instruction(
                "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0050",
                "Enter the portion of your refund you want directly deposited into each account.",
            ),
        ],
    )


@field_rule(target="ca.source_documents.2025_540_2ez.page_4.field_16", type="text", mode="user_entry")
def routing_number_account_2(context):
    routing = fact(
        context,
        "routing_number.direct_deposit_account_2",
        type="text",
        label="Routing number (second account)",
        description="The routing number must be nine digits.",
    )
    return value(
        routing,
        evidence=[
            embedded("Line 38. Second Account Routing number"),
            instruction(
                "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0050",
                "The routing number must be nine digits. The ﬁrst two digits must be 01 through 12\nor 21 through 32.",
            ),
        ],
    )


@field_rule(target="ca.source_documents.2025_540_2ez.page_4.field_17", type="choice", mode="choice")
def account_type_account_2_checking_box(context):
    refund_amt = field(context, "ca.source_documents.2025_540_2ez.page_4.field_9", type="money")
    if refund_amt is None or refund_amt <= dollars(0):
        return no_value()
    account_type = choice(
        context,
        "account_type.direct_deposit_account_2",
        label="Account type (second account)",
        description="Check the appropriate box for the type of account.",
        options={"checking": "Checking", "savings": "Savings"},
    )
    source = embedded("Checking")
    note = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0050",
        "Check the appropriate box for the type of account. Do not check more than one box\nfor each line.",
    )
    if account_type == "checking":
        return value("checking", evidence=[source, note])
    return no_value(evidence=[source, note])


@field_rule(target="ca.source_documents.2025_540_2ez.page_4.field_18", type="choice", mode="choice")
def account_type_account_2_savings_box(context):
    refund_amt = field(context, "ca.source_documents.2025_540_2ez.page_4.field_9", type="money")
    if refund_amt is None or refund_amt <= dollars(0):
        return no_value()
    account_type = choice(
        context,
        "account_type.direct_deposit_account_2",
        label="Account type (second account)",
        description="Check the appropriate box for the type of account.",
        options={"checking": "Checking", "savings": "Savings"},
    )
    source = embedded("Savings")
    note = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0050",
        "Check the appropriate box for the type of account. Do not check more than one box\nfor each line.",
    )
    if account_type == "savings":
        return value("savings", evidence=[source, note])
    return no_value(evidence=[source, note])


@field_rule(target="ca.source_documents.2025_540_2ez.page_4.field_19", type="text", mode="user_entry")
def account_number_account_2(context):
    account = fact(
        context,
        "account_number.direct_deposit_account_2",
        type="text",
        label="Account number (second account)",
        description="Up to 17 characters; include hyphens but omit spaces and special symbols.",
    )
    return value(
        account,
        evidence=[
            embedded("Line 38. Second Account number."),
            instruction(
                "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0050",
                "The\naccount number can be up to 17 characters and can include numbers and letters.\nInclude hyphens, but omit spaces and special symbols.",
            ),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540_2ez.page_4.field_20",
    type="boolean",
    mode="user_entry",
)
def voter_registration_information_checkbox(context):
    form_label = embedded(
        "For voter registration information, check the box and go to sos.ca.gov/elections. See instructions"
    )
    instr = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0051",
        "For information on voter registration, check the box on Form 540 2EZ, Side 4, and\ngo to the California Secretary of State website at sos.ca.gov/elections",
    )
    wants_info = fact(
        context,
        "wants_voter_registration_information",
        type="boolean",
        label="Request voter registration information",
        description="Check the box if you want voter registration information.",
    )
    if wants_info is None:
        return no_value(evidence=[form_label, instr])
    return value(wants_info, evidence=[form_label, instr])


@field_rule(
    target="ca.source_documents.2025_540_2ez.page_4.field_21",
    type="choice",
    mode="choice",
)
def health_care_coverage_information_yes_box(context):
    option_label = embedded("Yes")
    question_label = embedded(
        "Do you want information on no-cost or low-cost health care coverage?"
    )
    instr = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0052",
        "If you are interested in no-cost or low-cost health care coverage information, check\n\nthe “Yes” box on Form 540 2EZ, Side 4.",
    )
    selection = choice(
        context,
        "wants_health_care_coverage_information",
        label="Request no-cost or low-cost health care coverage information",
        description="Do you want information on no-cost or low-cost health care coverage? Choosing Yes authorizes the Franchise Tax Board to share limited information from your tax return with Covered California.",
        options={"yes": "Yes", "no": "No"},
    )
    if selection == "yes":
        return value("yes", evidence=[question_label, option_label, instr])
    return no_value(evidence=[question_label, option_label, instr])


@field_rule(
    target="ca.source_documents.2025_540_2ez.page_4.field_22",
    type="choice",
    mode="choice",
)
def health_care_coverage_information_no_box(context):
    option_label = embedded("No")
    question_label = embedded(
        "Do you want information on no-cost or low-cost health care coverage?"
    )
    instr = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0052",
        "If you are interested in no-cost or low-cost health care coverage information, check\n\nthe “Yes” box on Form 540 2EZ, Side 4.",
    )
    selection = choice(
        context,
        "wants_health_care_coverage_information",
        label="Request no-cost or low-cost health care coverage information",
        description="Do you want information on no-cost or low-cost health care coverage? Choosing Yes authorizes the Franchise Tax Board to share limited information from your tax return with Covered California.",
        options={"yes": "Yes", "no": "No"},
    )
    if selection == "no":
        return value("no", evidence=[question_label, option_label, instr])
    return no_value(evidence=[question_label, option_label, instr])


@field_rule(
    target="ca.source_documents.2025_540_2ez.page_5.field_1",
    type="text",
    mode="calculated",
    provides="side_5_taxpayer_name",
)
def side_5_taxpayer_name(context):
    first = field(context, "ca.source_documents.2025_540_2ez.page_1.field_2", type="text")
    middle = field(context, "ca.source_documents.2025_540_2ez.page_1.field_3", type="text")
    last = field(context, "ca.source_documents.2025_540_2ez.page_1.field_4", type="text")
    suffix = field(context, "ca.source_documents.2025_540_2ez.page_1.field_5", type="text")
    source = embedded("Your name:")
    full_name = None
    for part in (first, middle, last, suffix):
        if part is not None and part != "":
            if full_name is None:
                full_name = part
            else:
                full_name = full_name + " " + part
    if full_name is None:
        return no_value(evidence=[source])
    return value(full_name, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540_2ez.page_5.field_2",
    type="text",
    mode="calculated",
    provides="side_5_taxpayer_ssn_or_itin",
)
def side_5_taxpayer_ssn_or_itin(context):
    ssn = field(context, "ca.source_documents.2025_540_2ez.page_1.field_6", type="text")
    source = embedded("Your SSN or ITIN:")
    if ssn is None or ssn == "":
        return no_value(evidence=[source])
    return value(ssn, evidence=[source])

@field_rule(
    target="ca.source_documents.2025_540_2ez.page_5.field_3",
    type="date",
    mode="user_entry",
)
def page_5_signature_date(context):
    sig_date = fact(
        context,
        "signature_date",
        type="date",
        label="Date",
    )
    return value(sig_date, evidence=[embedded("Date")])

@field_rule(
    target="ca.source_documents.2025_540_2ez.page_5.field_4",
    type="text",
    mode="user_entry",
)
def page_5_taxpayer_email_address(context):
    email = fact(
        context,
        "email_address",
        type="text",
        label="Your email address. Enter only one email address.",
    )
    return value(
        email,
        evidence=[embedded("Your email address. Enter only one email address.")],
    )

@field_rule(
    target="ca.source_documents.2025_540_2ez.page_5.field_5",
    type="text",
    mode="user_entry",
)
def page_5_taxpayer_phone_number(context):
    phone = fact(
        context,
        "phone_number.primary_taxpayer",
        type="text",
        label="Preferred phone number",
    )
    return value(phone, evidence=[embedded("Preferred phone number")])

@field_rule(
    target="ca.source_documents.2025_540_2ez.page_5.field_6",
    type="text",
    mode="user_entry",
)
def page_5_preparer_name(context):
    name = fact(
        context,
        "preparer.name",
        type="text",
        label="Print paid preparer’s name",
    )
    return value(name, evidence=[embedded("Print paid preparer’s name")])

@field_rule(
    target="ca.source_documents.2025_540_2ez.page_5.field_7",
    type="text",
    mode="user_entry",
)
def page_5_preparer_phone_number(context):
    phone = fact(
        context,
        "phone_number.paid_preparer",
        type="text",
        label="Paid preparer’s phone number",
    )
    return value(phone, evidence=[embedded("Paid preparer’s phone number")])

@field_rule(
    target="ca.source_documents.2025_540_2ez.page_5.field_8",
    type="text",
    mode="user_entry",
)
def page_5_preparer_firm_name(context):
    name = fact(
        context,
        "firm_name",
        type="text",
        label="Firm’s name (or yours, if self-employed)",
    )
    return value(
        name,
        evidence=[embedded("Firm’s name (or yours, if self-employed)")],
    )

@field_rule(
    target="ca.source_documents.2025_540_2ez.page_5.field_9",
    type="text",
    mode="user_entry",
)
def page_5_preparer_ptin(context):
    ptin_val = fact(
        context,
        "ptin",
        type="text",
        label="PTIN",
    )
    return value(
        ptin_val,
        evidence=[embedded("PTIN")],
    )

@field_rule(
    target="ca.source_documents.2025_540_2ez.page_5.field_10",
    type="text",
    mode="user_entry",
)
def page_5_preparer_firm_address(context):
    address = fact(
        context,
        "firm_address",
        type="text",
        label="Firm’s address",
    )
    return value(
        address,
        evidence=[embedded("Firm’s address")],
    )

@field_rule(
    target="ca.source_documents.2025_540_2ez.page_5.field_11",
    type="text",
    mode="user_entry",
)
def page_5_preparer_fein(context):
    fein_val = fact(
        context,
        "fein",
        type="text",
        label="Firm’s FEIN",
    )
    return value(
        fein_val,
        evidence=[embedded("Firm’s FEIN")],
    )

@field_rule(
    target="ca.source_documents.2025_540_2ez.page_5.field_12",
    type="choice",
    mode="choice",
)
def allow_third_party_discussion_yes(context):
    selected = choice(
        context,
        "allow_third_party_discussion",
        label="Do you want to allow another person to discuss this tax return with us? See instructions.",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "yes":
        return value("yes", evidence=[embedded("Yes")])
    return no_value(evidence=[embedded("Yes")])

@field_rule(
    target="ca.source_documents.2025_540_2ez.page_5.field_13",
    type="choice",
    mode="choice",
)
def allow_third_party_discussion_no(context):
    selected = choice(
        context,
        "allow_third_party_discussion",
        label="Do you want to allow another person to discuss this tax return with us? See instructions.",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "no":
        return value("no", evidence=[embedded("No")])
    return no_value(evidence=[embedded("No")])

@field_rule(
    target="ca.source_documents.2025_540_2ez.page_5.field_14",
    type="text",
    mode="user_entry",
)
def third_party_designee_name(context):
    name = fact(
        context,
        "name.occurrence_5",
        type="text",
        label="Print Third Party Designee’s Name",
    )
    return value(
        name,
        evidence=[
            embedded("Print Third Party Designee’s Name"),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540_2ez.page_5.field_15",
    type="text",
    mode="user_entry",
)
def third_party_designee_phone_number(context):
    phone = fact(
        context,
        "phone_number.third_party_designee",
        type="text",
        label="Telephone Number",
    )
    return value(
        phone,
        evidence=[
            embedded("Telephone Number"),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540_2ez.page_5.field_16",
    type="boolean",
    mode="user_entry",
)
def organ_donor_election_primary_taxpayer(context):
    elected = fact(
        context,
        "organ_donor_election.primary_taxpayer",
        type="boolean",
        label="Organ Donor Election - Primary taxpayer",
    )
    return value(
        elected,
        evidence=[
            embedded("Primary taxpayer"),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540_2ez.page_5.field_17",
    type="boolean",
    mode="user_entry",
)
def organ_donor_election_spouse(context):
    elected = fact(
        context,
        "spouse.organ_donor_election",
        type="boolean",
        label="Organ Donor Election - Spouse/RDP (if joint tax return)",
    )
    return value(
        elected,
        evidence=[
            embedded("Spouse/RDP"),
            embedded("(if joint tax return)"),
        ],
    )
