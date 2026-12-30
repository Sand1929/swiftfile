@field_rule(target="federal.source_documents.f1040.page_1.field_1", type="text", mode="user_entry")
def fiscal_tax_year_beginning(context):
    val = fact(
        context,
        "fiscal_tax_year_begin_month_day",
        type="text",
        label="For the year Jan. 1–Dec. 31, 2025, or other tax year beginning",
    )
    return value(val, evidence=[embedded("For the year Jan. 1–Dec. 31, 2025, or other tax year beginning")])

@field_rule(target="federal.source_documents.f1040.page_1.field_2", type="text", mode="user_entry")
def fiscal_tax_year_ending_month_day(context):
    val = fact(
        context,
        "fiscal_tax_year_end_month_day",
        type="text",
        label="ending",
    )
    return value(val, evidence=[embedded(", 2025, ending")])

@field_rule(target="federal.source_documents.f1040.page_1.field_3", type="text", mode="user_entry")
def fiscal_tax_year_ending_year(context):
    val = fact(
        context,
        "fiscal_tax_year_end_year",
        type="text",
        label=", 20",
    )
    return value(val, evidence=[embedded(", 20")])

@field_rule(target="federal.source_documents.f1040.page_1.field_4", type="boolean", mode="user_entry")
def filed_pursuant_to_section_301_9100_2_box(context):
    val = fact(
        context,
        "filed_pursuant_to_section_301_9100_2",
        type="boolean",
        label="Filed pursuant to section 301.9100-2",
    )
    return value(val, evidence=[embedded("Filed pursuant to section 301.9100-2")])

@field_rule(target="federal.source_documents.f1040.page_1.field_5", type="boolean", mode="user_entry")
def combat_zone_box(context):
    val = fact(
        context,
        "combat_zone_indicator",
        type="boolean",
        label="Combat zone",
    )
    return value(val, evidence=[embedded("Combat zone")])

@field_rule(target="federal.source_documents.f1040.page_1.field_6", type="text", mode="user_entry")
def combat_zone_name(context):
    val = fact(
        context,
        "combat_zone_name",
        type="text",
        label="Combat zone",
    )
    return value(val, evidence=[embedded("Combat zone")])

@field_rule(target="federal.source_documents.f1040.page_1.field_7", type="boolean", mode="user_entry")
def taxpayer_deceased_box(context):
    val = fact(
        context,
        "taxpayer_deceased_indicator",
        type="boolean",
        label="Deceased",
    )
    return value(val, evidence=[embedded("Deceased")])

@field_rule(target="federal.source_documents.f1040.page_1.field_8", type="text", mode="user_entry")
def taxpayer_deceased_month(context):
    val = fact(
        context,
        "taxpayer_deceased_date_month",
        type="text",
        label="Deceased MM",
    )
    return value(val, evidence=[embedded("MM")])

@field_rule(target="federal.source_documents.f1040.page_1.field_9", type="text", mode="user_entry")
def taxpayer_deceased_day(context):
    val = fact(
        context,
        "taxpayer_deceased_date_day",
        type="text",
        label="Deceased DD",
    )
    return value(val, evidence=[embedded("DD")])

@field_rule(target="federal.source_documents.f1040.page_1.field_10", type="text", mode="user_entry")
def taxpayer_deceased_year(context):
    val = fact(
        context,
        "taxpayer_deceased_date_year",
        type="text",
        label="Deceased YYYY",
    )
    return value(val, evidence=[embedded("YYYY")])

@field_rule(target="federal.source_documents.f1040.page_1.field_11", type="text", mode="user_entry")
def spouse_deceased_month(context):
    val = fact(
        context,
        "spouse_deceased_date_month",
        type="text",
        label="Spouse MM",
    )
    return value(val, evidence=[embedded("Spouse")])

@field_rule(target="federal.source_documents.f1040.page_1.field_12", type="text", mode="user_entry")
def spouse_deceased_day(context):
    val = fact(
        context,
        "spouse_deceased_date_day",
        type="text",
        label="Spouse DD",
    )
    return value(val, evidence=[embedded("DD")])

@field_rule(target="federal.source_documents.f1040.page_1.field_13", type="text", mode="user_entry")
def spouse_deceased_year(context):
    val = fact(
        context,
        "spouse_deceased_date_year",
        type="text",
        label="Spouse YYYY",
    )
    return value(val, evidence=[embedded("YYYY")])

@field_rule(target="federal.source_documents.f1040.page_1.field_14", type="boolean", mode="user_entry")
def other_special_condition_box(context):
    val = fact(
        context,
        "other_special_condition_indicator",
        type="boolean",
        label="Other",
    )
    return value(val, evidence=[embedded("Other")])

@field_rule(target="federal.source_documents.f1040.page_1.field_15", type="text", mode="user_entry")
def other_special_condition_1_text(context):
    val = fact(
        context,
        "other_special_condition_1",
        type="text",
        label="Other",
    )
    return value(val, evidence=[embedded("Other")])

@field_rule(target="federal.source_documents.f1040.page_1.field_16", type="text", mode="user_entry")
def other_special_condition_2_text(context):
    val = fact(
        context,
        "other_special_condition_2",
        type="text",
        label="Other",
    )
    return value(val, evidence=[embedded("Other")])

@field_rule(target="federal.source_documents.f1040.page_1.field_17", type="text", mode="user_entry")
def other_special_condition_3_text(context):
    val = fact(
        context,
        "other_special_condition_3",
        type="text",
        label="Other",
    )
    return value(val, evidence=[embedded("Other")])

@field_rule(target="federal.source_documents.f1040.page_1.field_18", type="text", mode="user_entry")
def taxpayer_first_name_and_middle_initial(context):
    val = fact(
        context,
        "taxpayer_first_name",
        type="text",
        label="Your first name and middle initial",
    )
    return value(val, evidence=[embedded("Your first name and middle initial")])

@field_rule(target="federal.source_documents.f1040.page_1.field_19", type="text", mode="user_entry")
def taxpayer_last_name(context):
    val = fact(
        context,
        "taxpayer_last_name",
        type="text",
        label="Last name",
    )
    return value(val, evidence=[embedded("Last name")])

@field_rule(target="federal.source_documents.f1040.page_1.field_20", type="text", mode="user_entry")
def taxpayer_ssn(context):
    val = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your social security number",
    )
    return value(val, evidence=[embedded("Your social security number")])

@field_rule(target="federal.source_documents.f1040.page_1.field_21", type="text", mode="user_entry")
def spouse_first_name_and_middle_initial(context):
    val = fact(
        context,
        "spouse_first_name_and_middle_initial",
        type="text",
        label="If joint return, spouse’s first name and middle initial",
    )
    return value(val, evidence=[embedded("If joint return, spouse’s first name and middle initial")])

@field_rule(target="federal.source_documents.f1040.page_1.field_22", type="text", mode="user_entry")
def spouse_last_name(context):
    val = fact(
        context,
        "spouse_last_name",
        type="text",
        label="Last name",
    )
    return value(val, evidence=[embedded("Last name")])

@field_rule(target="federal.source_documents.f1040.page_1.field_23", type="text", mode="user_entry")
def spouse_ssn(context):
    val = fact(
        context,
        "spouse_ssn",
        type="text",
        label="Spouse’s social security number",
    )
    return value(val, evidence=[embedded("Spouse’s social security number")])

@field_rule(target="federal.source_documents.f1040.page_1.field_24", type="text", mode="user_entry")
def taxpayer_home_address_street(context):
    val = fact(
        context,
        "taxpayer_home_address_street",
        type="text",
        label="Home address (number and street). If you have a P.O. box, see instructions.",
    )
    return value(val, evidence=[embedded("Home address (number and street). If you have a P.O. box, see instructions.")])

@field_rule(target="federal.source_documents.f1040.page_1.field_25", type="text", mode="user_entry")
def taxpayer_home_address_apartment_number(context):
    val = fact(
        context,
        "taxpayer_home_address_apartment_number",
        type="text",
        label="Apt. no.",
    )
    return value(val, evidence=[embedded("Apt. no.")])

@field_rule(target="federal.source_documents.f1040.page_1.field_26", type="text", mode="user_entry")
def taxpayer_home_address_city(context):
    val = fact(
        context,
        "taxpayer_home_address_city",
        type="text",
        label="City, town, or post office. If you have a foreign address, also complete spaces below.",
    )
    return value(
        val,
        evidence=[
            embedded("City, town, or post office. If you have a foreign address, also complete spaces below.")
        ],
    )

@field_rule(target="federal.source_documents.f1040.page_1.field_27", type="text", mode="user_entry")
def taxpayer_home_address_state(context):
    val = fact(
        context,
        "taxpayer_home_address_state",
        type="text",
        label="State",
    )
    return value(val, evidence=[embedded("State")])

@field_rule(target="federal.source_documents.f1040.page_1.field_28", type="text", mode="user_entry")
def taxpayer_home_address_zip_code(context):
    val = fact(
        context,
        "taxpayer_home_address_zip_code",
        type="text",
        label="ZIP code",
    )
    return value(val, evidence=[embedded("ZIP code")])

@field_rule(target="federal.source_documents.f1040.page_1.field_29", type="text", mode="user_entry")
def taxpayer_home_address_foreign_country_name(context):
    val = fact(
        context,
        "taxpayer_home_address_foreign_country_name",
        type="text",
        label="Foreign country name",
    )
    return value(val, evidence=[embedded("Foreign country name")])

@field_rule(target="federal.source_documents.f1040.page_1.field_30", type="text", mode="user_entry")
def taxpayer_home_address_foreign_province_state_county(context):
    val = fact(
        context,
        "taxpayer_home_address_foreign_province_state_county",
        type="text",
        label="Foreign province/state/county",
    )
    return value(val, evidence=[embedded("Foreign province/state/county")])

@field_rule(target="federal.source_documents.f1040.page_1.field_31", type="text", mode="user_entry")
def taxpayer_home_address_foreign_postal_code(context):
    val = fact(
        context,
        "taxpayer_home_address_foreign_postal_code",
        type="text",
        label="Foreign postal code",
    )
    return value(val, evidence=[embedded("Foreign postal code")])

@field_rule(target="federal.source_documents.f1040.page_1.field_32", type="boolean", mode="user_entry")
def main_home_in_us_more_than_half_year_box(context):
    val = fact(
        context,
        "main_home_in_us_more_than_half_year_indicator",
        type="boolean",
        label="Check here if your main home, and your spouse’s if filing a joint return, was in the U.S. for more than half of 2025.",
    )
    return value(val, evidence=[embedded("the U.S. for more than half of 2025.")])

@field_rule(target="federal.source_documents.f1040.page_1.field_33", type="boolean", mode="user_entry")
def presidential_election_campaign_taxpayer_box(context):
    val = fact(
        context,
        "presidential_election_campaign_taxpayer_indicator",
        type="boolean",
        label="Presidential Election Campaign: You",
    )
    return value(val, evidence=[embedded("You")])

@field_rule(target="federal.source_documents.f1040.page_1.field_34", type="boolean", mode="user_entry")
def presidential_election_campaign_spouse_box(context):
    val = fact(
        context,
        "presidential_election_campaign_spouse_indicator",
        type="boolean",
        label="Presidential Election Campaign: Spouse",
    )
    return value(val, evidence=[embedded("Spouse")])

@field_rule(target="federal.source_documents.f1040.page_1.field_35", type="choice", mode="choice")
def filing_status_single(context):
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
        },
    )
    if status == 'single':
        return value('single', evidence=[embedded("Single")])
    return no_value(evidence=[embedded("Single")])

@field_rule(target="federal.source_documents.f1040.page_1.field_36", type="choice", mode="choice")
def filing_status_married_filing_jointly(context):
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
        },
    )
    if status == 'married_filing_jointly':
        return value('married_filing_jointly', evidence=[embedded("Married filing jointly (even if only one had income)")])
    return no_value(evidence=[embedded("Married filing jointly (even if only one had income)")])

@field_rule(target="federal.source_documents.f1040.page_1.field_37", type="choice", mode="choice")
def filing_status_married_filing_separately(context):
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
        },
    )
    if status == 'married_filing_separately':
        return value('married_filing_separately', evidence=[embedded("Married filing separately (MFS). Enter spouse’s SSN above")])
    return no_value(evidence=[embedded("Married filing separately (MFS). Enter spouse’s SSN above")])

@field_rule(target="federal.source_documents.f1040.page_1.field_38", type="text", mode="user_entry")
def married_filing_separately_spouse_name(context):
    val = fact(
        context,
        "married_filing_separately_spouse_full_name",
        type="text",
        label="Married filing separately (MFS). Enter spouse’s SSN above and full name here:",
    )
    return value(val, evidence=[embedded("and full name here:")])

@field_rule(target="federal.source_documents.f1040.page_1.field_39", type="choice", mode="choice")
def filing_status_head_of_household(context):
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
        },
    )
    if status == 'head_of_household':
        return value('head_of_household', evidence=[embedded("Head of household (HOH)")])
    return no_value(evidence=[embedded("Head of household (HOH)")])

@field_rule(target="federal.source_documents.f1040.page_1.field_40", type="choice", mode="choice")
def filing_status_qualifying_surviving_spouse(context):
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
        },
    )
    if status == 'qualifying_surviving_spouse':
        return value('qualifying_surviving_spouse', evidence=[embedded("Qualifying surviving spouse (QSS)")])
    return no_value(evidence=[embedded("Qualifying surviving spouse (QSS)")])

@field_rule(target="federal.source_documents.f1040.page_1.field_41", type="text", mode="user_entry")
def qualifying_child_name_not_dependent(context):
    val = fact(
        context,
        "qualifying_child_name_not_dependent",
        type="text",
        label="If you checked the HOH or QSS box, enter the child’s name if the qualifying person is a child but not your dependent:",
    )
    return value(val, evidence=[embedded("if the qualifying person is a child but not your dependent:")])

@field_rule(target="federal.source_documents.f1040.page_1.field_42", type="boolean", mode="user_entry")
def treat_nonresident_alien_spouse_as_us_resident_indicator(context):
    val = fact(
        context,
        "treat_nonresident_alien_spouse_as_us_resident_indicator",
        type="boolean",
        label="If treating a nonresident alien or dual-status alien spouse as a U.S. resident for the entire tax year, check the box",
    )
    return value(
        val,
        evidence=[
            embedded("If treating a nonresident alien or dual-status alien spouse as a U.S. resident for the entire tax year, check the box")
        ],
    )

@field_rule(target="federal.source_documents.f1040.page_1.field_43", type="text", mode="user_entry")
def treat_nonresident_alien_spouse_as_us_resident_spouse_name(context):
    val = fact(
        context,
        "treat_nonresident_alien_spouse_as_us_resident_spouse_name",
        type="text",
        label="If treating a nonresident alien or dual-status alien spouse as a U.S. resident for the entire tax year, check the box and enter their name (see instructions and attach statement if required):",
    )
    return value(val, evidence=[embedded("name (see instructions and attach statement if required):")])

@field_rule(target="federal.source_documents.f1040.page_1.field_44", type="choice", mode="choice")
def digital_assets_yes(context):
    val = choice(
        context,
        "digital_assets_indicator",
        label="Digital assets",
        options={"no": "No", "yes": "Yes"},
    )
    if val == 'yes':
        return value('yes', evidence=[embedded("Yes")])
    return no_value(evidence=[embedded("Yes")])

@field_rule(target="federal.source_documents.f1040.page_1.field_45", type="choice", mode="choice")
def digital_assets_no(context):
    val = choice(
        context,
        "digital_assets_indicator",
        label="Digital assets",
        options={"no": "No", "yes": "Yes"},
    )
    if val == 'no':
        return value('no', evidence=[embedded("No")])
    return no_value(evidence=[embedded("No")])

@field_rule(target="federal.source_documents.f1040.page_1.field_46", type="boolean", mode="user_entry")
def more_than_four_dependents_box(context):
    val = fact(
        context,
        "more_than_four_dependents_indicator",
        type="boolean",
        label="If more than four dependents, see instructions and check here",
    )
    return value(
        val,
        evidence=[
            embedded("here"),
            instruction(
                "federal.source_documents.i1040gi.section_0027",
                "If you have more than four dependents, check\nthe box under Dependents on page 1 of Form 1040 or 1040-SR\nand include a statement showing the information requested in\nthe Dependents section.",
            ),
        ],
    )

@field_rule(target="federal.source_documents.f1040.page_1.field_47", type="text", mode="user_entry")
def dependent_1_first_name(context):
    val = fact(
        context,
        "dependent_first_name.dependent_1",
        type="text",
        label="Dependents: Dependent 1 (1) First name",
    )
    return value(val, evidence=[embedded("(1) First name")])

@field_rule(target="federal.source_documents.f1040.page_1.field_48", type="text", mode="user_entry")
def dependent_2_first_name(context):
    val = fact(
        context,
        "dependent_first_name.dependent_2",
        type="text",
        label="Dependents: Dependent 2 (1) First name",
    )
    return value(val, evidence=[embedded("(1) First name")])

@field_rule(target="federal.source_documents.f1040.page_1.field_49", type="text", mode="user_entry")
def dependent_3_first_name(context):
    val = fact(
        context,
        "dependent_first_name.dependent_3",
        type="text",
        label="Dependents: Dependent 3 (1) First name",
    )
    return value(val, evidence=[embedded("(1) First name")])

@field_rule(target="federal.source_documents.f1040.page_1.field_50", type="text", mode="user_entry")
def dependent_4_first_name(context):
    val = fact(
        context,
        "dependent_first_name.dependent_4",
        type="text",
        label="Dependents: Dependent 4 (1) First name",
    )
    return value(val, evidence=[embedded("(1) First name")])

@field_rule(target="federal.source_documents.f1040.page_1.field_51", type="text", mode="user_entry")
def dependent_1_last_name(context):
    val = fact(
        context,
        "dependent_last_name.dependent_1",
        type="text",
        label="Dependents: Dependent 1 (2) Last name",
    )
    return value(val, evidence=[embedded("(2) Last name")])

@field_rule(target="federal.source_documents.f1040.page_1.field_52", type="text", mode="user_entry")
def dependent_2_last_name(context):
    val = fact(
        context,
        "dependent_last_name.dependent_2",
        type="text",
        label="Dependents: Dependent 2 (2) Last name",
    )
    return value(val, evidence=[embedded("(2) Last name")])

@field_rule(target="federal.source_documents.f1040.page_1.field_53", type="text", mode="user_entry")
def dependent_3_last_name(context):
    val = fact(
        context,
        "dependent_last_name.dependent_3",
        type="text",
        label="Dependents: Dependent 3 (2) Last name",
    )
    return value(val, evidence=[embedded("(2) Last name")])

@field_rule(target="federal.source_documents.f1040.page_1.field_54", type="text", mode="user_entry")
def dependent_4_last_name(context):
    val = fact(
        context,
        "dependent_last_name.dependent_4",
        type="text",
        label="Dependents: Dependent 4 (2) Last name",
    )
    return value(val, evidence=[embedded("(2) Last name")])

@field_rule(target="federal.source_documents.f1040.page_1.field_55", type="text", mode="user_entry")
def dependent_1_ssn(context):
    val = fact(
        context,
        "dependent_ssn.dependent_1",
        type="text",
        label="Dependents: Dependent 1 (3) SSN",
    )
    return value(val, evidence=[embedded("(3) SSN")])

@field_rule(target="federal.source_documents.f1040.page_1.field_56", type="text", mode="user_entry")
def dependent_2_ssn(context):
    val = fact(
        context,
        "dependent_ssn.dependent_2",
        type="text",
        label="Dependents: Dependent 2 (3) SSN",
    )
    return value(val, evidence=[embedded("(3) SSN")])

@field_rule(target="federal.source_documents.f1040.page_1.field_57", type="text", mode="user_entry")
def dependent_3_ssn(context):
    val = fact(
        context,
        "dependent_ssn.dependent_3",
        type="text",
        label="Dependents: Dependent 3 (3) SSN",
    )
    return value(val, evidence=[embedded("(3) SSN")])

@field_rule(target="federal.source_documents.f1040.page_1.field_58", type="text", mode="user_entry")
def dependent_4_ssn(context):
    val = fact(
        context,
        "dependent_ssn.dependent_4",
        type="text",
        label="Dependents: Dependent 4 (3) SSN",
    )
    return value(val, evidence=[embedded("(3) SSN")])

@field_rule(target="federal.source_documents.f1040.page_1.field_59", type="text", mode="user_entry")
def dependent_1_relationship(context):
    val = fact(
        context,
        "dependent_relationship.dependent_1",
        type="text",
        label="Dependents: Dependent 1 (4) Relationship",
    )
    return value(val, evidence=[embedded("(4) Relationship")])

@field_rule(target="federal.source_documents.f1040.page_1.field_60", type="text", mode="user_entry")
def dependent_2_relationship(context):
    val = fact(
        context,
        "dependent_relationship.dependent_2",
        type="text",
        label="Dependents: Dependent 2 (4) Relationship",
    )
    return value(val, evidence=[embedded("(4) Relationship")])

@field_rule(target="federal.source_documents.f1040.page_1.field_61", type="text", mode="user_entry")
def dependent_3_relationship(context):
    val = fact(
        context,
        "dependent_relationship.dependent_3",
        type="text",
        label="Dependents: Dependent 3 (4) Relationship",
    )
    return value(val, evidence=[embedded("(4) Relationship")])

@field_rule(target="federal.source_documents.f1040.page_1.field_62", type="text", mode="user_entry")
def dependent_4_relationship(context):
    val = fact(
        context,
        "dependent_relationship.dependent_4",
        type="text",
        label="Dependents: Dependent 4 (4) Relationship",
    )
    return value(val, evidence=[embedded("(4) Relationship")])

@field_rule(target="federal.source_documents.f1040.page_1.field_63", type="boolean", mode="user_entry")
def dependent_1_lived_with_taxpayer_more_than_half_year(context):
    val = fact(
        context,
        "dependent_lived_with_taxpayer_more_than_half_year_indicator.dependent_1",
        type="boolean",
        label="Dependents: Dependent 1 (5) Check if lived with you more than half of 2025: (a) Yes",
    )
    return value(val, evidence=[embedded("(a) Yes")])

@field_rule(target="federal.source_documents.f1040.page_1.field_64", type="boolean", mode="user_entry")
def dependent_1_lived_in_us_more_than_half_year(context):
    val = fact(
        context,
        "dependent_lived_in_us_more_than_half_year_indicator.dependent_1",
        type="boolean",
        label="Dependents: Dependent 1 (5) Check if lived with you more than half of 2025: (b) And in the U.S.",
    )
    return value(val, evidence=[embedded("(b) And in the U.S.")])

@field_rule(target="federal.source_documents.f1040.page_1.field_65", type="boolean", mode="user_entry")
def dependent_2_lived_with_taxpayer_more_than_half_year(context):
    val = fact(
        context,
        "dependent_lived_with_taxpayer_more_than_half_year_indicator.dependent_2",
        type="boolean",
        label="Dependents: Dependent 2 (5) Check if lived with you more than half of 2025: (a) Yes",
    )
    return value(val, evidence=[embedded("(a) Yes")])

@field_rule(target="federal.source_documents.f1040.page_1.field_66", type="boolean", mode="user_entry")
def dependent_2_lived_in_us_more_than_half_year(context):
    val = fact(
        context,
        "dependent_lived_in_us_more_than_half_year_indicator.dependent_2",
        type="boolean",
        label="Dependents: Dependent 2 (5) Check if lived with you more than half of 2025: (b) And in the U.S.",
    )
    return value(val, evidence=[embedded("(b) And in the U.S.")])

@field_rule(target="federal.source_documents.f1040.page_1.field_67", type="boolean", mode="user_entry")
def dependent_3_lived_with_taxpayer_more_than_half_year(context):
    val = fact(
        context,
        "dependent_lived_with_taxpayer_more_than_half_year_indicator.dependent_3",
        type="boolean",
        label="Dependents: Dependent 3 (5) Check if lived with you more than half of 2025: (a) Yes",
    )
    return value(val, evidence=[embedded("(a) Yes")])

@field_rule(target="federal.source_documents.f1040.page_1.field_68", type="boolean", mode="user_entry")
def dependent_3_lived_in_us_more_than_half_year(context):
    val = fact(
        context,
        "dependent_lived_in_us_more_than_half_year_indicator.dependent_3",
        type="boolean",
        label="Dependents: Dependent 3 (5) Check if lived with you more than half of 2025: (b) And in the U.S.",
    )
    return value(val, evidence=[embedded("(b) And in the U.S.")])

@field_rule(target="federal.source_documents.f1040.page_1.field_69", type="boolean", mode="user_entry")
def dependent_4_lived_with_taxpayer_more_than_half_year(context):
    val = fact(
        context,
        "dependent_lived_with_taxpayer_more_than_half_year_indicator.dependent_4",
        type="boolean",
        label="Dependents: Dependent 4 (5) Check if lived with you more than half of 2025: (a) Yes",
    )
    return value(val, evidence=[embedded("(a) Yes")])

@field_rule(target="federal.source_documents.f1040.page_1.field_70", type="boolean", mode="user_entry")
def dependent_4_lived_in_us_more_than_half_year(context):
    val = fact(
        context,
        "dependent_lived_in_us_more_than_half_year_indicator.dependent_4",
        type="boolean",
        label="Dependents: Dependent 4 (5) Check if lived with you more than half of 2025: (b) And in the U.S.",
    )
    return value(val, evidence=[embedded("(b) And in the U.S.")])

@field_rule(target="federal.source_documents.f1040.page_1.field_71", type="boolean", mode="user_entry")
def dependent_1_full_time_student(context):
    val = fact(
        context,
        "dependent_full_time_student_indicator.dependent_1",
        type="boolean",
        label="Dependents: Dependent 1 (6) Check if: Full-time student",
    )
    return value(val, evidence=[embedded("Full-time")])

@field_rule(target="federal.source_documents.f1040.page_1.field_72", type="boolean", mode="user_entry")
def dependent_1_permanently_and_totally_disabled(context):
    val = fact(
        context,
        "dependent_permanently_and_totally_disabled_indicator.dependent_1",
        type="boolean",
        label="Dependents: Dependent 1 (6) Check if: Permanently and totally disabled",
    )
    return value(val, evidence=[embedded("Permanently")])

@field_rule(target="federal.source_documents.f1040.page_1.field_73", type="boolean", mode="user_entry")
def dependent_2_full_time_student(context):
    val = fact(
        context,
        "dependent_full_time_student_indicator.dependent_2",
        type="boolean",
        label="Dependents: Dependent 2 (6) Check if: Full-time student",
    )
    return value(val, evidence=[embedded("Full-time")])

@field_rule(target="federal.source_documents.f1040.page_1.field_74", type="boolean", mode="user_entry")
def dependent_2_permanently_and_totally_disabled(context):
    val = fact(
        context,
        "dependent_permanently_and_totally_disabled_indicator.dependent_2",
        type="boolean",
        label="Dependents: Dependent 2 (6) Check if: Permanently and totally disabled",
    )
    return value(val, evidence=[embedded("Permanently")])

@field_rule(target="federal.source_documents.f1040.page_1.field_75", type="boolean", mode="user_entry")
def dependent_3_full_time_student(context):
    val = fact(
        context,
        "dependent_full_time_student_indicator.dependent_3",
        type="boolean",
        label="Dependents: Dependent 3 (6) Check if: Full-time student",
    )
    return value(val, evidence=[embedded("Full-time")])

@field_rule(target="federal.source_documents.f1040.page_1.field_76", type="boolean", mode="user_entry")
def dependent_3_permanently_and_totally_disabled(context):
    val = fact(
        context,
        "dependent_permanently_and_totally_disabled_indicator.dependent_3",
        type="boolean",
        label="Dependents: Dependent 3 (6) Check if: Permanently and totally disabled",
    )
    return value(val, evidence=[embedded("Permanently")])

@field_rule(target="federal.source_documents.f1040.page_1.field_77", type="boolean", mode="user_entry")
def dependent_4_full_time_student(context):
    val = fact(
        context,
        "dependent_full_time_student_indicator.dependent_4",
        type="boolean",
        label="Dependents: Dependent 4 (6) Check if: Full-time student",
    )
    return value(val, evidence=[embedded("Full-time")])

@field_rule(target="federal.source_documents.f1040.page_1.field_78", type="boolean", mode="user_entry")
def dependent_4_permanently_and_totally_disabled(context):
    val = fact(
        context,
        "dependent_permanently_and_totally_disabled_indicator.dependent_4",
        type="boolean",
        label="Dependents: Dependent 4 (6) Check if: Permanently and totally disabled",
    )
    return value(val, evidence=[embedded("Permanently")])

@field_rule(target="federal.source_documents.f1040.page_1.field_79", type="choice", mode="choice")
def dependent_1_credit_child_tax_credit(context):
    val = choice(
        context,
        "dependent_credit.dependent_1",
        label="Dependent 1 credit",
        description="Which credit dependent 1 qualifies you for (row (7) of the Dependents section).",
        options={
            "child_tax_credit": "Child tax credit",
            "credit_for_other_dependents": "Credit for other dependents",
        },
    )
    if val == 'child_tax_credit':
        return value('child_tax_credit', evidence=[
            embedded("Child tax credit"),
            instruction(
                "federal.source_documents.i1040gi.section_0027",
                "Check the\n“Child tax credit” box\non row (7) of the\nDependents section on\npage 1 of Form 1040 or\n1040-SR for this\nperson.",
            ),
        ])
    return no_value(evidence=[
            embedded("Child tax credit"),
            instruction(
                "federal.source_documents.i1040gi.section_0027",
                "Check the\n“Child tax credit” box\non row (7) of the\nDependents section on\npage 1 of Form 1040 or\n1040-SR for this\nperson.",
            ),
        ])

@field_rule(target="federal.source_documents.f1040.page_1.field_80", type="choice", mode="choice")
def dependent_1_credit_other_dependents(context):
    val = choice(
        context,
        "dependent_credit.dependent_1",
        label="Dependent 1 credit",
        description="Which credit dependent 1 qualifies you for (row (7) of the Dependents section).",
        options={
            "child_tax_credit": "Child tax credit",
            "credit_for_other_dependents": "Credit for other dependents",
        },
    )
    if val == 'credit_for_other_dependents':
        return value('credit_for_other_dependents', evidence=[
            embedded("Credit for other dependents"),
            instruction(
                "federal.source_documents.i1040gi.section_0027",
                "Check the “Credit for\nother dependents” box on\nrow (7) of the\nDependents section on\npage 1 of Form 1040 or\n1040-SR for this person.",
            ),
        ])
    return no_value(evidence=[
            embedded("Credit for other dependents"),
            instruction(
                "federal.source_documents.i1040gi.section_0027",
                "Check the “Credit for\nother dependents” box on\nrow (7) of the\nDependents section on\npage 1 of Form 1040 or\n1040-SR for this person.",
            ),
        ])

@field_rule(target="federal.source_documents.f1040.page_1.field_81", type="choice", mode="choice")
def dependent_2_credit_child_tax_credit(context):
    val = choice(
        context,
        "dependent_credit.dependent_2",
        label="Dependent 2 credit",
        description="Which credit dependent 2 qualifies you for (row (7) of the Dependents section).",
        options={
            "child_tax_credit": "Child tax credit",
            "credit_for_other_dependents": "Credit for other dependents",
        },
    )
    if val == 'child_tax_credit':
        return value('child_tax_credit', evidence=[
            embedded("Child tax credit"),
            instruction(
                "federal.source_documents.i1040gi.section_0027",
                "Check the\n“Child tax credit” box\non row (7) of the\nDependents section on\npage 1 of Form 1040 or\n1040-SR for this\nperson.",
            ),
        ])
    return no_value(evidence=[
            embedded("Child tax credit"),
            instruction(
                "federal.source_documents.i1040gi.section_0027",
                "Check the\n“Child tax credit” box\non row (7) of the\nDependents section on\npage 1 of Form 1040 or\n1040-SR for this\nperson.",
            ),
        ])

@field_rule(target="federal.source_documents.f1040.page_1.field_82", type="choice", mode="choice")
def dependent_2_credit_other_dependents(context):
    val = choice(
        context,
        "dependent_credit.dependent_2",
        label="Dependent 2 credit",
        description="Which credit dependent 2 qualifies you for (row (7) of the Dependents section).",
        options={
            "child_tax_credit": "Child tax credit",
            "credit_for_other_dependents": "Credit for other dependents",
        },
    )
    if val == 'credit_for_other_dependents':
        return value('credit_for_other_dependents', evidence=[
            embedded("Credit for other dependents"),
            instruction(
                "federal.source_documents.i1040gi.section_0027",
                "Check the “Credit for\nother dependents” box on\nrow (7) of the\nDependents section on\npage 1 of Form 1040 or\n1040-SR for this person.",
            ),
        ])
    return no_value(evidence=[
            embedded("Credit for other dependents"),
            instruction(
                "federal.source_documents.i1040gi.section_0027",
                "Check the “Credit for\nother dependents” box on\nrow (7) of the\nDependents section on\npage 1 of Form 1040 or\n1040-SR for this person.",
            ),
        ])

@field_rule(target="federal.source_documents.f1040.page_1.field_83", type="choice", mode="choice")
def dependent_3_credit_child_tax_credit(context):
    val = choice(
        context,
        "dependent_credit.dependent_3",
        label="Dependent 3 credit",
        description="Which credit dependent 3 qualifies you for (row (7) of the Dependents section).",
        options={
            "child_tax_credit": "Child tax credit",
            "credit_for_other_dependents": "Credit for other dependents",
        },
    )
    if val == 'child_tax_credit':
        return value('child_tax_credit', evidence=[
            embedded("Child tax credit"),
            instruction(
                "federal.source_documents.i1040gi.section_0027",
                "Check the\n“Child tax credit” box\non row (7) of the\nDependents section on\npage 1 of Form 1040 or\n1040-SR for this\nperson.",
            ),
        ])
    return no_value(evidence=[
            embedded("Child tax credit"),
            instruction(
                "federal.source_documents.i1040gi.section_0027",
                "Check the\n“Child tax credit” box\non row (7) of the\nDependents section on\npage 1 of Form 1040 or\n1040-SR for this\nperson.",
            ),
        ])

@field_rule(target="federal.source_documents.f1040.page_1.field_84", type="choice", mode="choice")
def dependent_3_credit_other_dependents(context):
    val = choice(
        context,
        "dependent_credit.dependent_3",
        label="Dependent 3 credit",
        description="Which credit dependent 3 qualifies you for (row (7) of the Dependents section).",
        options={
            "child_tax_credit": "Child tax credit",
            "credit_for_other_dependents": "Credit for other dependents",
        },
    )
    if val == 'credit_for_other_dependents':
        return value('credit_for_other_dependents', evidence=[
            embedded("Credit for other dependents"),
            instruction(
                "federal.source_documents.i1040gi.section_0027",
                "Check the “Credit for\nother dependents” box on\nrow (7) of the\nDependents section on\npage 1 of Form 1040 or\n1040-SR for this person.",
            ),
        ])
    return no_value(evidence=[
            embedded("Credit for other dependents"),
            instruction(
                "federal.source_documents.i1040gi.section_0027",
                "Check the “Credit for\nother dependents” box on\nrow (7) of the\nDependents section on\npage 1 of Form 1040 or\n1040-SR for this person.",
            ),
        ])

@field_rule(target="federal.source_documents.f1040.page_1.field_85", type="choice", mode="choice")
def dependent_4_credit_child_tax_credit(context):
    val = choice(
        context,
        "dependent_credit.dependent_4",
        label="Dependent 4 credit",
        description="Which credit dependent 4 qualifies you for (row (7) of the Dependents section).",
        options={
            "child_tax_credit": "Child tax credit",
            "credit_for_other_dependents": "Credit for other dependents",
        },
    )
    if val == 'child_tax_credit':
        return value('child_tax_credit', evidence=[
            embedded("Child tax credit"),
            instruction(
                "federal.source_documents.i1040gi.section_0027",
                "Check the\n“Child tax credit” box\non row (7) of the\nDependents section on\npage 1 of Form 1040 or\n1040-SR for this\nperson.",
            ),
        ])
    return no_value(evidence=[
            embedded("Child tax credit"),
            instruction(
                "federal.source_documents.i1040gi.section_0027",
                "Check the\n“Child tax credit” box\non row (7) of the\nDependents section on\npage 1 of Form 1040 or\n1040-SR for this\nperson.",
            ),
        ])

@field_rule(target="federal.source_documents.f1040.page_1.field_86", type="choice", mode="choice")
def dependent_4_credit_other_dependents(context):
    val = choice(
        context,
        "dependent_credit.dependent_4",
        label="Dependent 4 credit",
        description="Which credit dependent 4 qualifies you for (row (7) of the Dependents section).",
        options={
            "child_tax_credit": "Child tax credit",
            "credit_for_other_dependents": "Credit for other dependents",
        },
    )
    if val == 'credit_for_other_dependents':
        return value('credit_for_other_dependents', evidence=[
            embedded("Credit for other dependents"),
            instruction(
                "federal.source_documents.i1040gi.section_0027",
                "Check the “Credit for\nother dependents” box on\nrow (7) of the\nDependents section on\npage 1 of Form 1040 or\n1040-SR for this person.",
            ),
        ])
    return no_value(evidence=[
            embedded("Credit for other dependents"),
            instruction(
                "federal.source_documents.i1040gi.section_0027",
                "Check the “Credit for\nother dependents” box on\nrow (7) of the\nDependents section on\npage 1 of Form 1040 or\n1040-SR for this person.",
            ),
        ])

@field_rule(target="federal.source_documents.f1040.page_1.field_87", type="boolean", mode="user_entry")
def mfs_or_hoh_lived_apart_from_spouse_box(context):
    val = fact(
        context,
        "mfs_or_hoh_lived_apart_from_spouse_indicator",
        type="boolean",
        label="MFS or HOH and lived apart from spouse (or legally separated)",
        description="Check if your filing status is MFS or HOH and you lived apart from your spouse for the last 6 months of 2025, or you are legally separated according to your state law under a written separation agreement or a decree of separate maintenance and you did not live in the same household as your spouse at the end of 2025.",
    )
    return value(val, evidence=[embedded("Check if your filing status is MFS or HOH and you lived apart from your spouse for the last 6 months of 2025, or you are legally")])

@field_rule(target="federal.source_documents.f1040.page_1.field_88", type="money", mode="user_entry")
def wages_w2_box_1_line_1a(context):
    val = fact(
        context,
        "wages_salaries_tips",
        type="money",
        label="Total wages from Form(s) W-2, box 1",
        description="Total of box 1 from all your Forms W-2 (include your spouse's if filing jointly).",
    )
    return value(
        val,
        evidence=[
            embedded("Total amount from Form(s) W-2, box 1 (see instructions)"),
            instruction("federal.source_documents.i1040gi.section_0035", "Enter the total amount from Form(s)\nW-2, box 1."),
        ],
    )

@field_rule(target="federal.source_documents.f1040.page_1.field_89", type="money", mode="user_entry")
def household_employee_wages_line_1b(context):
    val = fact(
        context,
        "household_employee_wages_not_reported_on_w2",
        type="money",
        label="Household employee wages not reported on Form(s) W-2",
    )
    return value(
        val,
        evidence=[
            embedded("Household employee wages not reported on Form(s) W-2"),
            instruction(
                "federal.source_documents.i1040gi.section_0036",
                "Enter the total of your wages received as\na household employee that was not re-\nported on Form(s) W-2.",
            ),
        ],
    )

@field_rule(target="federal.source_documents.f1040.page_1.field_90", type="money", mode="user_entry")
def tip_income_not_on_1a_line_1c(context):
    val = fact(
        context,
        "tip_income_not_reported_on_line_1a",
        type="money",
        label="Tip income not reported on line 1a",
        description="Unreported tips, allocated tips (W-2 box 8), and noncash tips not included in W-2 box 1.",
    )
    return value(
        val,
        evidence=[
            embedded("Tip income not reported on line 1a (see instructions)"),
            instruction(
                "federal.source_documents.i1040gi.section_0037",
                "Enter the total of your tip income that\nwas not reported on Form 1040, line 1a.",
            ),
        ],
    )

@field_rule(target="federal.source_documents.f1040.page_1.field_91", type="money", mode="user_entry")
def medicaid_waiver_payments_line_1d(context):
    val = fact(
        context,
        "medicaid_waiver_payments_not_reported_on_w2",
        type="money",
        label="Medicaid waiver payments not reported on Form(s) W-2",
    )
    return value(
        val,
        evidence=[
            embedded("Medicaid waiver payments not reported on Form(s) W-2 (see instructions)"),
            instruction(
                "federal.source_documents.i1040gi.section_0038",
                "Enter your taxable Medicaid waiver\npayments that were not reported on\n\nForm(s) W-2.",
            ),
        ],
    )

@field_rule(target="federal.source_documents.f1040.page_1.field_92", type="money", mode="copied")
def taxable_dependent_care_benefits_line_1e(context):
    src = instruction(
        "federal.source_documents.i1040gi.section_0039",
        "Enter the total of your taxable dependent\ncare benefits from Form 2441, line 26.",
    )
    label = embedded("Taxable dependent care benefits from Form 2441, line 26")
    val = semantic_value(context, "taxable_dependent_care_benefits", type="money")
    if val is None:
        return no_value(evidence=[label, src])
    return value(val, evidence=[label, src])

@field_rule(target="federal.source_documents.f1040.page_1.field_93", type="money", mode="user_entry")
def employer_adoption_benefits_line_1f(context):
    val = fact(
        context,
        "employer_provided_adoption_benefits",
        type="money",
        label="Employer-provided adoption benefits",
        description="Amount from Form 8839, line 31.",
    )
    return value(
        val,
        evidence=[
            embedded("Employer-provided adoption benefits from Form 8839, line 31"),
            instruction(
                "federal.source_documents.i1040gi.section_0040",
                "Enter the total of your employer-provi-\nded adoption benefits from Form 8839,\nline 31.",
            ),
        ],
    )

@field_rule(target="federal.source_documents.f1040.page_1.field_94", type="money", mode="user_entry")
def wages_form_8919_line_1g(context):
    val = fact(
        context,
        "wages_from_form_8919_line_6",
        type="money",
        label="Wages from Form 8919",
        description="Amount from Form 8919, line 6.",
    )
    return value(
        val,
        evidence=[
            embedded("Wages from Form 8919, line 6"),
            instruction("federal.source_documents.i1040gi.section_0041", "Enter the total of your wages from Form\n8919, line 6."),
        ],
    )

@field_rule(target="federal.source_documents.f1040.page_1.field_95", type="text", mode="user_entry")
def other_earned_income_type_line_1h(context):
    val = fact(
        context,
        "other_earned_income_type",
        type="text",
        label="Type of other earned income",
        description="For example, strike benefits, excess elective deferrals, or disability pensions before minimum retirement age.",
    )
    return value(
        val,
        evidence=[
            embedded("Other earned income (see instructions). Enter type and amount:"),
            instruction(
                "federal.source_documents.i1040gi.section_0042",
                "The following types of income must\nbe included in the total on line 1h.",
            ),
        ],
    )

@field_rule(target="federal.source_documents.f1040.page_1.field_96", type="money", mode="user_entry")
def other_earned_income_amount_line_1h(context):
    val = fact(
        context,
        "other_earned_income_amount",
        type="money",
        label="Amount of other earned income",
    )
    return value(
        val,
        evidence=[
            embedded("Other earned income (see instructions). Enter type and amount:"),
            instruction(
                "federal.source_documents.i1040gi.section_0042",
                "The following types of income must\nbe included in the total on line 1h.",
            ),
        ],
    )

@field_rule(target="federal.source_documents.f1040.page_1.field_97", type="money", mode="user_entry")
def nontaxable_combat_pay_election_line_1i(context):
    val = fact(
        context,
        "nontaxable_combat_pay_election",
        type="money",
        label="Nontaxable combat pay you elect to include for the EIC",
        description="Shown in Form W-2 box 12 with code Q; enter only if you elect to include it in earned income for the EIC.",
    )
    return value(
        val,
        evidence=[
            embedded("Nontaxable combat pay election (see instructions)"),
            instruction(
                "federal.source_documents.i1040gi.section_0043",
                "If you elect to include your nontaxable\ncombat pay in your earned income when\nfiguring the EIC, enter the amount on\nline 1i.",
            ),
        ],
    )

@field_rule(target="federal.source_documents.f1040.page_1.field_98", type="money", mode="calculated",
            provides="total_earned_income")
def total_line_1z(context):
    l1a = field(context, "federal.source_documents.f1040.page_1.field_88", type="money", blank="zero")
    l1b = field(context, "federal.source_documents.f1040.page_1.field_89", type="money", blank="zero")
    l1c = field(context, "federal.source_documents.f1040.page_1.field_90", type="money", blank="zero")
    l1d = field(context, "federal.source_documents.f1040.page_1.field_91", type="money", blank="zero")
    l1e = field(context, "federal.source_documents.f1040.page_1.field_92", type="money", blank="zero")
    l1f = field(context, "federal.source_documents.f1040.page_1.field_93", type="money", blank="zero")
    l1g = field(context, "federal.source_documents.f1040.page_1.field_94", type="money", blank="zero")
    l1h = field(context, "federal.source_documents.f1040.page_1.field_96", type="money", blank="zero")
    total = l1a + l1b + l1c + l1d + l1e + l1f + l1g + l1h
    return value(total, evidence=[embedded("Add lines 1a through 1h")])

@field_rule(target="federal.source_documents.f1040.page_1.field_99", type="money", mode="user_entry")
def tax_exempt_interest_line_2a(context):
    val = fact(
        context,
        "tax_exempt_interest",
        type="money",
        label="Tax-exempt interest",
        description="Total tax-exempt interest, including tax-exempt OID and exempt-interest dividends (Form 1099-INT box 8, Form 1099-OID boxes 2 and 11, Form 1099-DIV box 12).",
    )
    return value(
        val,
        evidence=[
            embedded("Tax-exempt interest"),
            instruction("federal.source_documents.i1040gi.section_0046", "Enter the\ntotal on line 2a."),
        ],
    )

@field_rule(target="federal.source_documents.f1040.page_1.field_100", type="money", mode="copied")
def taxable_interest_line_2b(context):
    form_line = embedded("b Taxable interest")
    source = instruction(
        "federal.source_documents.i1040gi.section_0047",
        "Enter\nyour total taxable interest income on\nline 2b.",
    )
    schedule_b_line_4 = semantic_value(context, "taxable_interest_amount", type="money")
    if schedule_b_line_4 is not None:
        return value(schedule_b_line_4, evidence=[form_line, source])
    val = fact(
        context,
        "taxable_interest",
        type="money",
        label="Taxable interest",
        description="Total taxable interest income from Forms 1099-INT and 1099-OID, when Schedule B is not filed.",
    )
    return value(val, evidence=[form_line, source])

@field_rule(target="federal.source_documents.f1040.page_1.field_101", type="money", mode="user_entry")
def qualified_dividends_line_3a(context):
    val = fact(
        context,
        "qualified_dividends",
        type="money",
        label="Qualified dividends",
        description="Total qualified dividends, generally shown in box 1b of Form(s) 1099-DIV.",
    )
    return value(
        val,
        evidence=[
            embedded("Qualified dividends"),
            instruction("federal.source_documents.i1040gi.section_0048", "Enter your total qualified dividends on\nline 3a."),
        ],
    )

@field_rule(target="federal.source_documents.f1040.page_1.field_102", type="money", mode="copied")
def ordinary_dividends_line_3b(context):
    src = instruction(
        "federal.source_documents.i1040gi.section_0049",
        "Enter your total ordinary div-\n\nidends on line 3b.",
    )
    schedule_b_line_6 = semantic_value(context, "total_ordinary_dividends_amount", type="money")
    if schedule_b_line_6 is not None:
        return value(schedule_b_line_6, evidence=[embedded("b Ordinary dividends"), embedded("Attach Sch. B"), src])
    val = fact(
        context,
        "ordinary_dividends",
        type="money",
        label="Ordinary dividends",
        description="Total ordinary dividends from box 1a of Form(s) 1099-DIV (used when Schedule B is not filed).",
    )
    return value(val, evidence=[embedded("b Ordinary dividends"), src])

@field_rule(target="federal.source_documents.f1040.page_1.field_103", type="boolean", mode="user_entry")
def child_dividends_included_line_3a_box(context):
    val = fact(
        context,
        "child_dividends_included_in_line_3a_indicator",
        type="boolean",
        label="Child's qualified dividends included on line 3a",
        description="Check if you are including your child's qualified dividends (Form 8814) in the total on line 3a.",
    )
    return value(
        val,
        evidence=[
            embedded("Check if your child’s dividends are included in"),
            instruction(
                "federal.source_documents.i1040gi.section_0048",
                "If you are\nincluding your child’s qualified divi-\ndends in the total on line 3a, check box 1\non line 3c.",
            ),
        ],
    )

@field_rule(target="federal.source_documents.f1040.page_1.field_104", type="boolean", mode="user_entry")
def child_dividends_included_line_3b_box(context):
    val = fact(
        context,
        "child_dividends_included_in_line_3b_indicator",
        type="boolean",
        label="Child's ordinary dividends included on line 3b",
        description="Check if you are including your child's ordinary dividends (Form 8814) in the total on line 3b.",
    )
    return value(
        val,
        evidence=[
            embedded("Check if your child’s dividends are included in"),
            instruction(
                "federal.source_documents.i1040gi.section_0049",
                "If you are including your\nchild’s ordinary dividends in the total on\nline 3b, check box 2 on line 3c.",
            ),
        ],
    )

@field_rule(target="federal.source_documents.f1040.page_1.field_105", type="money", mode="user_entry")
def ira_distributions_line_4a(context):
    val = fact(
        context,
        "ira_distributions",
        type="money",
        label="Total IRA distributions",
        description="Total IRA distributions from Form(s) 1099-R, box 1. Enter this only when an exception applies, such as a rollover, a QCD, an HFD, or a Form 8606 situation. Leave it blank if the distribution is fully taxable.",
    )
    return value(
        val,
        evidence=[
            embedded("IRA distributions"),
            instruction("federal.source_documents.i1040gi.section_0050", "Enter the total distribution\non line 4a"),
        ],
    )

@field_rule(target="federal.source_documents.f1040.page_1.field_106", type="money", mode="calculated",
            provides="ira_distributions_taxable_amount")
def ira_distributions_taxable_line_4b(context):
    label = embedded("b Taxable amount")
    each = instruction(
        "federal.source_documents.i1040gi.section_0050",
        "taxable amount of each distribution and\nenter the total of the taxable amounts on\nline 4b.",
    )
    f8606_src = instruction(
        "federal.source_documents.i1040gi.section_0050",
        "see Form 8606 and its instructions\nto figure the amount to enter on line 4b.",
    )
    trad = semantic_value(context, "taxable_amount_traditional_ira_distributions", type="money")
    conv = semantic_value(context, "taxable_amount_roth_conversions", type="money")
    roth = semantic_value(context, "taxable_amount_roth_ira_distributions", type="money")
    other = fact(
        context,
        "ira_distributions_taxable_not_figured_on_form_8606",
        type="money",
        label="Taxable IRA distributions not figured on Form 8606",
        description="Taxable portion of IRA distributions not figured on Form 8606, as shown on Form(s) 1099-R. This includes fully taxable distributions and any part that was not rolled over.",
    )
    if other is None:
        other = dollars(0)
    if trad is None and conv is None and roth is None:
        return value(other, evidence=[label, each])
    if trad is None:
        trad = dollars(0)
    if conv is None or conv < dollars(0):
        conv = dollars(0)
    if roth is None:
        roth = dollars(0)
    total = trad + conv + roth + other
    return value(total, evidence=[label, each, f8606_src])

@field_rule(target="federal.source_documents.f1040.page_1.field_107", type="boolean", mode="user_entry")
def ira_distributions_rollover_box(context):
    val = fact(
        context,
        "ira_distributions_rollover_indicator",
        type="boolean",
        label="IRA distribution rolled over",
        description="Check if you rolled over part or all of an IRA distribution (Exception 1).",
    )
    return value(
        val,
        evidence=[
            embedded("Rollover"),
            instruction("federal.source_documents.i1040gi.section_0050", "If Exception 1 applies to you, check\nbox 1 on line 4c."),
        ],
    )

@field_rule(target="federal.source_documents.f1040.page_1.field_108", type="boolean", mode="user_entry")
def ira_distributions_qcd_box(context):
    val = fact(
        context,
        "ira_distributions_qcd_indicator",
        type="boolean",
        label="IRA distribution includes a qualified charitable distribution (QCD)",
        description="Check if all or part of an IRA distribution was a qualified charitable distribution (Exception 3).",
    )
    return value(
        val,
        evidence=[
            embedded("QCD"),
            instruction("federal.source_documents.i1040gi.section_0050", "If Exception 3 applies\nto you, check box 2 on line 4c."),
        ],
    )

@field_rule(target="federal.source_documents.f1040.page_1.field_109", type="boolean", mode="user_entry")
def ira_distributions_other_box(context):
    val = fact(
        context,
        "ira_distributions_other_indicator",
        type="boolean",
        label="Other IRA distribution exception (box 3)",
        description="Check if all or part of the distribution is an HSA funding distribution, or if other instructions tell you to enter a word or code next to line 4b.",
    )
    return value(
        val,
        evidence=[
            embedded("Check if (see instructions)"),
            instruction(
                "federal.source_documents.i1040gi.section_0050",
                "Check box 3\non line 4c and enter “HFD” in the entry\nspace next to box 3.",
            ),
        ],
    )

@field_rule(target="federal.source_documents.f1040.page_1.field_110", type="text", mode="user_entry")
def ira_distributions_other_code(context):
    val = fact(
        context,
        "ira_distributions_other_code",
        type="text",
        label="Code for box 3 on line 4c",
        description="For example, “HFD” for an HSA funding distribution, or another word or code that instructions require.",
    )
    return value(
        val,
        evidence=[
            embedded("Check if (see instructions)"),
            instruction(
                "federal.source_documents.i1040gi.section_0050",
                "enter “HFD” in the entry\nspace next to box 3.",
            ),
        ],
    )

@field_rule(
    target="federal.source_documents.f1040.page_1.field_111",
    type="money",
    mode="user_entry",
)
def pensions_and_annuities_line_5a(context):
    val = fact(
        context,
        "pensions_and_annuities",
        type="money",
        label="Pensions and annuities",
    )
    return value(
        val,
        evidence=[
            embedded("5a"),
            embedded("Pensions and annuities"),
        ],
    )

@field_rule(
    target="federal.source_documents.f1040.page_1.field_112",
    type="money",
    mode="calculated",
    provides="pensions_and_annuities_taxable_amount",
)
def pensions_and_annuities_taxable_amount_line_5b(context):
    pension_method = choice(
        context,
        "pension_taxable_amount_method",
        label="Method used to calculate taxable pension/annuity amount",
        description="Select the method used to figure the taxable amount of pensions and annuities.",
        options={
            "simplified_method_table_1": "Simplified Method (Single Life or Joint starting before 1998)",
            "simplified_method_table_2": "Simplified Method (Joint starting after 1997)",
            "rollover": "Rollover",
            "fully_taxable_or_other": "Fully taxable or Form 1099-R box 2a / General Rule",
        },
    )
    src_sm = instruction(
        "federal.source_documents.i1040gi.section_0052",
        "Taxable amount. Subtract line 8 from line 1. Enter the result, but not less than zero. Also, enter this amount on Form 1040 or 1040-SR, line 5b.",
    )
    src_roll = instruction(
        "federal.source_documents.i1040gi.section_0053",
        "From that result, subtract the amount of the rollover. Enter the remaining amount on line 5b.",
    )
    src_pso = instruction(
        "federal.source_documents.i1040gi.section_0051",
        "smaller of the amount of the premiums paid or $3,000.",
    )
    src_full = instruction(
        "federal.source_documents.i1040gi.section_0051",
        "If your pension or annuity is fully taxable, enter the total pension or annuity payments (from Form(s) 1099-R, box 1) on line 5b; don’t make an entry on line 5a.",
    )

    line_1 = field(
        context,
        "federal.source_documents.f1040.page_1.field_111",
        type="money",
        blank="zero",
    )

    pso_elected = field(
        context,
        "federal.source_documents.f1040.page_1.field_114",
        type="boolean",
    )
    pso_exclusion = dollars(0)
    if pso_elected:
        pso_premiums = record(
            context,
            "public_safety_officer_health_premiums_paid",
            type="money",
            label="Public safety officer health/long-term care premiums paid",
        )
        if pso_premiums is not None:
            pso_exclusion = min(pso_premiums, dollars(3000))

    if pension_method == "simplified_method_table_1":
        cost = record(
            context,
            "pension_plan_cost_at_starting_date",
            type="money",
            label="Cost in plan at annuity starting date",
        )
        if cost is None:
            cost = dollars(0)
        age = fact(
            context,
            "pension_annuitant_age_at_starting_date",
            type="whole_number",
            label="Age at annuity starting date",
        )
        date_period = choice(
            context,
            "pension_annuity_starting_date_period",
            label="Annuity starting date period",
            options={
                "before_1996_11_19": "Before November 19, 1996",
                "after_1996_11_18": "After November 18, 1996",
            },
        )
        line_3 = lookup(
            context,
            "federal.form1040.simplified_method_table_1",
            keys=[age, date_period],
            type="whole_number",
            column="number_entered_on_line_3",
        )
        if line_3 is None or line_3 == 0:
            return no_value(evidence=[src_sm])
        line_4 = cost / line_3
        months = fact(
            context,
            "pension_months_paid_current_year",
            type="whole_number",
            label="Number of months for which payments were made in 2025",
        )
        if months is None:
            months = 0
        line_5 = line_4 * months
        if date_period == "before_1996_11_19":
            starting_before_1987 = election(
                context,
                "pension_starting_date_before_1987",
                label="Was your annuity starting date before 1987?",
            )
        else:
            starting_before_1987 = False
        if starting_before_1987:
            line_8 = line_5
        else:
            prior_tax_free = record(
                context,
                "pension_recovered_tax_free_post_1986",
                type="money",
                label="Amount recovered tax free in years after 1986",
            )
            if prior_tax_free is None:
                prior_tax_free = dollars(0)
            line_7 = max(dollars(0), cost - prior_tax_free)
            line_8 = min(line_5, line_7)
        taxable_sm = max(dollars(0), line_1 - line_8)
        result = max(dollars(0), taxable_sm - pso_exclusion)
        return value(round_cents(result), evidence=[src_sm, src_pso])

    if pension_method == "simplified_method_table_2":
        cost = record(
            context,
            "pension_plan_cost_at_starting_date",
            type="money",
            label="Cost in plan at annuity starting date",
        )
        if cost is None:
            cost = dollars(0)
        combined_age = fact(
            context,
            "pension_annuitants_combined_age",
            type="whole_number",
            label="Combined ages at annuity starting date",
        )
        line_3 = lookup(
            context,
            "federal.form1040.simplified_method_table_2",
            keys=[combined_age],
            type="whole_number",
            column="line_3_number",
        )
        if line_3 is None or line_3 == 0:
            return no_value(evidence=[src_sm])
        line_4 = cost / line_3
        months = fact(
            context,
            "pension_months_paid_current_year",
            type="whole_number",
            label="Number of months for which payments were made in 2025",
        )
        if months is None:
            months = 0
        line_5 = line_4 * months
        prior_tax_free = record(
            context,
            "pension_recovered_tax_free_post_1986",
            type="money",
            label="Amount recovered tax free in years after 1986",
        )
        if prior_tax_free is None:
            prior_tax_free = dollars(0)
        line_7 = max(dollars(0), cost - prior_tax_free)
        line_8 = min(line_5, line_7)
        taxable_sm = max(dollars(0), line_1 - line_8)
        result = max(dollars(0), taxable_sm - pso_exclusion)
        return value(round_cents(result), evidence=[src_sm, src_pso])

    if pension_method == "rollover":
        taxable_contributions = record(
            context,
            "pension_contributions_taxable_when_made",
            type="money",
            label="Contributions taxable when made (Form 1099-R box 5)",
        )
        if taxable_contributions is None:
            taxable_contributions = dollars(0)
        rollover_amount = record(
            context,
            "pension_rollover_amount",
            type="money",
            label="Amount of pension/annuity rolled over",
        )
        if rollover_amount is None:
            rollover_amount = dollars(0)
        remaining = max(dollars(0), line_1 - taxable_contributions - rollover_amount)
        result = max(dollars(0), remaining - pso_exclusion)
        return value(result, evidence=[src_roll, src_pso])

    taxable_entry = record(
        context,
        "pension_taxable_amount_record",
        type="money",
        label="Taxable pension and annuity amount",
    )
    if taxable_entry is None:
        taxable_entry = line_1
    result = max(dollars(0), taxable_entry - pso_exclusion)
    return value(result, evidence=[src_full, src_pso])

@field_rule(
    target="federal.source_documents.f1040.page_1.field_113",
    type="boolean",
    mode="user_entry",
)
def pensions_and_annuities_rollover_box_line_5c(context):
    val = fact(
        context,
        "pensions_and_annuities_rollover_indicator",
        type="boolean",
        label="Check if (see instructions): Rollover",
    )
    return value(
        val,
        evidence=[
            embedded("Check if (see instructions)"),
            embedded("Rollover"),
        ],
    )

@field_rule(
    target="federal.source_documents.f1040.page_1.field_114",
    type="boolean",
    mode="user_entry",
)
def pensions_and_annuities_pso_box_line_5c(context):
    val = fact(
        context,
        "pensions_and_annuities_pso_indicator",
        type="boolean",
        label="Check if (see instructions): PSO",
    )
    return value(
        val,
        evidence=[
            embedded("Check if (see instructions)"),
            embedded("PSO"),
        ],
    )

@field_rule(
    target="federal.source_documents.f1040.page_1.field_115",
    type="boolean",
    mode="user_entry",
)
def pensions_and_annuities_other_box_line_5c(context):
    val = fact(
        context,
        "pensions_and_annuities_other_indicator",
        type="boolean",
        label="Check if (see instructions): Other",
    )
    return value(
        val,
        evidence=[
            embedded("Check if (see instructions)"),
            embedded("3"),
        ],
    )

@field_rule(
    target="federal.source_documents.f1040.page_1.field_116",
    type="text",
    mode="user_entry",
)
def pensions_and_annuities_other_code_line_5c(context):
    val = fact(
        context,
        "pensions_and_annuities_other_code",
        type="text",
        label="Check if (see instructions): Other code",
    )
    return value(
        val,
        evidence=[
            embedded("Check if (see instructions)"),
            embedded("3"),
        ],
    )

@field_rule(target="federal.source_documents.f1040.page_1.field_117", type="money", mode="user_entry")
def social_security_benefits_line_6a(context):
    val = fact(
        context,
        "social_security_benefits",
        type="money",
        label="Social security benefits",
        description="Total amount from box 5 of all your Forms SSA-1099 and RRB-1099.",
    )
    return value(
        val,
        evidence=[
            embedded("Social security benefits"),
            instruction(
                "federal.source_documents.i1040gi.section_0056",
                "Enter the total amount from box 5 of all your Forms SSA-1099 and\nRRB-1099. Also enter this amount on Form 1040 or 1040-SR,\nline 6a",
            ),
        ],
    )


@field_rule(target="federal.source_documents.f1040.page_1.field_118", type="money", mode="calculated",
            provides="social_security_benefits_taxable_amount")
def social_security_benefits_taxable_line_6b(context):
    label = embedded("b Taxable amount")
    ws_l1 = instruction(
        "federal.source_documents.i1040gi.section_0056",
        "Enter the total amount from box 5 of all your Forms SSA-1099 and\nRRB-1099. Also enter this amount on Form 1040 or 1040-SR,\nline 6a",
    )
    ws_l2 = instruction("federal.source_documents.i1040gi.section_0056", "Multiply line 1 by 50% (0.50)")
    ws_l3 = instruction(
        "federal.source_documents.i1040gi.section_0056",
        "Combine the amounts from Form 1040 or 1040-SR, lines 1z, 2b, 3b, 4b, 5b, 7a, and 8",
    )
    ws_l6 = instruction(
        "federal.source_documents.i1040gi.section_0056",
        "Enter the total of the amounts from Schedule 1, lines 11 through 20, and 23 and 25",
    )
    ws_stop = instruction(
        "federal.source_documents.i1040gi.section_0056",
        "None of your social security benefits are taxable. Enter -0- on Form 1040 or\n1040-SR, line 6b.",
    )
    ws_l8 = instruction(
        "federal.source_documents.i1040gi.section_0056",
        "• Married filing jointly, enter $32,000\n• Single, head of household, qualifying surviving spouse, or\nmarried filing separately and you lived apart from your spouse for\nall of 2025, enter $25,000",
    )
    ws_mfs = instruction(
        "federal.source_documents.i1040gi.section_0056",
        "skip lines 8 through 15; multiply line 7 by 85% (0.85) and\nenter the result on line 16.",
    )
    ws_l10 = instruction(
        "federal.source_documents.i1040gi.section_0056",
        "Enter $12,000 if married filing jointly; $9,000 if single, head of household, qualifying surviving\nspouse, or married filing separately and you lived apart from your spouse for all of 2025",
    )
    ws_l15 = instruction("federal.source_documents.i1040gi.section_0056", "Multiply line 11 by 85% (0.85)")
    ws_l17 = instruction("federal.source_documents.i1040gi.section_0056", "Multiply line 1 by 85% (0.85)")
    ws_l18 = instruction(
        "federal.source_documents.i1040gi.section_0056",
        "Taxable social security benefits. Enter the smaller of line 16 or line 17. Also enter this amount\non Form 1040 or 1040-SR, line 6b",
    )

    line_1 = field(context, "federal.source_documents.f1040.page_1.field_117", type="money")
    if line_1 is None:
        return no_value(evidence=[label, ws_l1])
    if line_1 <= dollars(0):
        return value(dollars(0), evidence=[label, ws_l1, ws_stop])
    lump_sum_elected = field(context, "federal.source_documents.f1040.page_1.field_119", type="boolean")
    if lump_sum_elected:
        lump_sum_taxable = fact(
            context,
            "social_security_lump_sum_election_taxable_amount",
            type="money",
            label="Taxable social security benefits figured using Pub. 915 Lump-Sum Election worksheets",
        )
        if lump_sum_taxable is not None:
            return value(max(dollars(0), lump_sum_taxable), evidence=[label, ws_l1, ws_l18])

    line_2 = line_1 * 0.50

    l1z = field(context, "federal.source_documents.f1040.page_1.field_98", type="money", blank="zero")
    l2b = field(context, "federal.source_documents.f1040.page_1.field_100", type="money", blank="zero")
    l3b = field(context, "federal.source_documents.f1040.page_1.field_102", type="money", blank="zero")
    l4b = field(context, "federal.source_documents.f1040.page_1.field_106", type="money", blank="zero")
    l5b = field(context, "federal.source_documents.f1040.page_1.field_112", type="money", blank="zero")
    l7a = field(context, "federal.source_documents.f1040.page_1.field_121", type="money", blank="zero")
    l8 = field(context, "federal.source_documents.f1040.page_1.field_125", type="money", blank="zero")
    line_3 = l1z + l2b + l3b + l4b + l5b + l7a + l8

    line_4 = field(context, "federal.source_documents.f1040.page_1.field_99", type="money", blank="zero")
    line_5 = line_2 + line_3 + line_4

    s1_11_raw = fact(context, "educator_expenses", type="money", label="Educator expenses",
                     description="Schedule 1, line 11.")
    fs_ed_ss = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
        },
    )
    if fs_ed_ss == "married_filing_jointly":
        both_ed_ss = fact(
            context,
            "both_spouses_eligible_educators",
            type="boolean",
            label="Were both you and your spouse eligible educators in 2025?",
        )
        ed_cap_ss = dollars(600) if both_ed_ss else dollars(300)
    else:
        ed_cap_ss = dollars(300)
    s1_11 = min(max(dollars(0), s1_11_raw), ed_cap_ss) if s1_11_raw is not None else None
    s1_12 = fact(context, "certain_business_expenses_reservists_performing_artists_fee_basis_gov_officials",
                 type="money",
                 label="Certain business expenses of reservists, performing artists, and fee-basis government officials",
                 description="Schedule 1, line 12 (from Form 2106).")
    s1_13 = semantic_value(context, "hsa_deduction_amount", type="money", blank="zero")
    s1_14 = fact(context, "moving_expenses_armed_forces", type="money",
                 label="Moving expenses for members of the Armed Forces",
                 description="Schedule 1, line 14 (from Form 3903).")
    s1_15 = semantic_value(context, "deductible_part_of_self_employment_tax", type="money", blank="zero")
    s1_16 = fact(context, "self_employed_sep_simple_and_qualified_plans", type="money",
                 label="Self-employed SEP, SIMPLE, and qualified plans", description="Schedule 1, line 16.")
    s1_17 = semantic_value(context, "self_employed_health_insurance_deduction", type="money", blank="zero")
    s1_18 = fact(context, "penalty_on_early_withdrawal_of_savings", type="money",
                 label="Penalty on early withdrawal of savings", description="Schedule 1, line 18.")
    s1_19 = fact(context, "alimony_paid", type="money", label="Alimony paid", description="Schedule 1, line 19a.")
    s1_20 = semantic_value(context, "ira_deduction", type="money", blank="zero")
    s1_23 = fact(context, "archer_msa_deduction", type="money", label="Archer MSA deduction",
                 description="Schedule 1, line 23.")
    s1_25 = semantic_value(context, "total_other_adjustments", type="money", blank="zero")

    line_6 = dollars(0)
    for amt in [s1_11, s1_12, s1_13, s1_14, s1_15, s1_16, s1_17, s1_18, s1_19, s1_20, s1_23, s1_25]:
        if amt is not None:
            line_6 = line_6 + amt

    if not (line_6 < line_5):
        return value(dollars(0), evidence=[label, ws_l3, ws_l6, ws_stop])
    line_7 = line_5 - line_6

    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
        },
    )
    lived_apart = field(context, "federal.source_documents.f1040.page_1.field_120", type="boolean")

    line_17 = line_1 * 0.85

    if status == "married_filing_separately" and not lived_apart:
        line_16 = line_7 * 0.85
        return value(round_cents(min(line_16, line_17)), evidence=[label, ws_l2, ws_l3, ws_l6, ws_mfs, ws_l17, ws_l18])

    if status == "married_filing_jointly":
        line_8 = dollars(32000)
        line_10 = dollars(12000)
    else:
        line_8 = dollars(25000)
        line_10 = dollars(9000)

    if not (line_8 < line_7):
        return value(dollars(0), evidence=[label, ws_l3, ws_l6, ws_l8, ws_stop])
    line_9 = line_7 - line_8

    line_11 = max(dollars(0), line_9 - line_10)
    line_12 = min(line_9, line_10)
    line_13 = line_12 * 0.50
    line_14 = min(line_2, line_13)
    line_15 = line_11 * 0.85
    line_16 = line_14 + line_15
    line_18 = round_cents(min(line_16, line_17))
    return value(
        line_18,
        evidence=[label, ws_l1, ws_l2, ws_l3, ws_l6, ws_l8, ws_l10, ws_l15, ws_l17, ws_l18],
    )


@field_rule(target="federal.source_documents.f1040.page_1.field_119", type="boolean", mode="user_entry")
def social_security_lump_sum_election_box_6c(context):
    val = fact(
        context,
        "social_security_lump_sum_election_indicator",
        type="boolean",
        label="Elect the lump-sum election method for social security benefits",
        description="Check if your benefits include a lump-sum payment for an earlier year and you elect the lump-sum election method (see Pub. 915).",
    )
    return value(
        val,
        evidence=[
            embedded("If you elect to use the lump-sum election method, check here (see instructions)"),
            instruction(
                "federal.source_documents.i1040gi.section_0054",
                "Check the box on line 6c if you elect to\nuse the lump-sum election method for\nyour benefits.",
            ),
        ],
    )


@field_rule(target="federal.source_documents.f1040.page_1.field_120", type="boolean", mode="user_entry")
def social_security_mfs_lived_apart_box_6d(context):
    val = fact(
        context,
        "social_security_mfs_lived_apart_entire_year_indicator",
        type="boolean",
        label="Married filing separately and lived apart from spouse all of 2025",
    )
    return value(
        val,
        evidence=[
            embedded("If you are married filing separately and lived apart from your spouse the entire year (see inst.), check here"),
            instruction(
                "federal.source_documents.i1040gi.section_0054",
                "If you are married filing separately and\nyou lived apart from your spouse for all\nof 2025, check the box on line 6d.",
            ),
        ],
    )

@field_rule(
    target="federal.source_documents.f1040.page_1.field_121",
    type="money",
    mode="calculated",
    provides="capital_gain_or_loss",
)
def capital_gain_or_loss_line_7a(context):
    form_cite = embedded("Capital gain or (loss). Attach Schedule D if required")
    not_required = field(context, "federal.source_documents.f1040.page_1.field_122", type="boolean")
    if not_required:
        exception_cite = instruction(
            "federal.source_documents.i1040gi.section_0057",
            "If Exception 1 applies, enter your to-\ntal capital gain distributions (from\nbox 2a of Form(s) 1099-DIV) on line 7a",
        )
        child_cite = instruction(
            "federal.source_documents.i1040gi.section_0058",
            "If you are including your child’s capi-\ntal gain or (loss) in the total on line 7a,",
        )
        distributions = record(
            context,
            "capital_gain_distributions_form_1099_div_box_2a",
            type="money",
            label="Total capital gain distributions (Form 1099-DIV, box 2a)",
            description="Total capital gain distributions that belong to you, from box 2a of your Form(s) 1099-DIV, when Schedule D is not required.",
        )
        child_amount = field(context, "federal.source_documents.f1040.page_1.field_124", type="money", blank="zero")
        if distributions is None:
            distributions = dollars(0)
        return value(distributions + child_amount, evidence=[form_cite, exception_cite, child_cite])

    sched_d_cite = instruction(
        "federal.source_documents.i1040gi.section_0055",
        "If you sold a capital asset, such as a\nstock, bond, or digital asset, you must\ncomplete and attach Form 8949 and\nSchedule D.",
    )
    net = semantic_value(context, "net_capital_gain_or_loss", type="money")
    if net is None:
        return no_value(evidence=[form_cite, sched_d_cite])
    if net > dollars(0):
        return value(net, evidence=[form_cite, sched_d_cite])
    if net == dollars(0):
        return value(dollars(0), evidence=[form_cite, sched_d_cite])
    allowable = semantic_value(context, "allowable_capital_loss", type="money")
    if allowable is None:
        return no_value(evidence=[form_cite, sched_d_cite])
    return value(-abs(allowable), evidence=[form_cite, sched_d_cite])


@field_rule(target="federal.source_documents.f1040.page_1.field_122", type="boolean", mode="user_entry")
def schedule_d_not_required_box(context):
    val = fact(
        context,
        "schedule_d_not_required_indicator",
        type="boolean",
        label="Schedule D not required",
        description="Check if Exception 1 applies: your only capital gains are capital gain distributions from Form(s) 1099-DIV, box 2a, with no capital losses and no amounts in boxes 2b, 2c, or 2d.",
    )
    return value(
        val,
        evidence=[
            embedded("Schedule D not required"),
            instruction(
                "federal.source_documents.i1040gi.section_0058",
                "If Exception 1 applies, check the\n“Schedule D not required” box on\nline 7b.",
            ),
        ],
    )


@field_rule(target="federal.source_documents.f1040.page_1.field_123", type="boolean", mode="user_entry")
def includes_child_capital_gain_box(context):
    val = fact(
        context,
        "includes_child_capital_gain_or_loss_indicator",
        type="boolean",
        label="Includes child's capital gain or (loss)",
        description="Check if you are including your child's capital gain or (loss) from Form 8814 in the total on line 7a.",
    )
    return value(
        val,
        evidence=[
            embedded("Includes child’s capital gain or (loss)"),
            instruction(
                "federal.source_documents.i1040gi.section_0058",
                "check the “includes child’s capital gain\nor (loss)” box on line 7b",
            ),
        ],
    )


@field_rule(target="federal.source_documents.f1040.page_1.field_124", type="money", mode="user_entry")
def child_capital_gain_or_loss_amount_entry(context):
    val = fact(
        context,
        "child_capital_gain_or_loss_amount",
        type="money",
        label="Child's capital gain or (loss) from Form 8814, line 10",
        description="Amount from Form 8814, line 10, included in the total on line 7a.",
    )
    return value(
        val,
        evidence=[
            embedded("Includes child’s capital gain or (loss)"),
            instruction(
                "federal.source_documents.i1040gi.section_0058",
                "enter the\namount from Form 8814, line 10, in the\nentry space.",
            ),
        ],
    )


@field_rule(target="federal.source_documents.f1040.page_1.field_125", type="money", mode="copied")
def additional_income_line_8(context):
    val = semantic_value(context, "additional_income", type="money")
    if val is None:
        return no_value(evidence=[embedded("Additional income from Schedule 1, line 10")])
    return value(val, evidence=[embedded("Additional income from Schedule 1, line 10")])

@field_rule(
    target="federal.source_documents.f1040.page_1.field_126",
    type="money",
    mode="calculated",
    provides="total_income",
)
def total_income_line_9(context):
    line_1z = field(context, "federal.source_documents.f1040.page_1.field_98", type="money", blank="zero")
    line_2b = field(context, "federal.source_documents.f1040.page_1.field_100", type="money", blank="zero")
    line_3b = field(context, "federal.source_documents.f1040.page_1.field_102", type="money", blank="zero")
    line_4b = field(context, "federal.source_documents.f1040.page_1.field_106", type="money", blank="zero")
    line_5b = field(context, "federal.source_documents.f1040.page_1.field_112", type="money", blank="zero")
    line_6b = field(context, "federal.source_documents.f1040.page_1.field_118", type="money", blank="zero")
    line_7a = field(context, "federal.source_documents.f1040.page_1.field_121", type="money", blank="zero")
    line_8 = field(context, "federal.source_documents.f1040.page_1.field_125", type="money", blank="zero")
    total = line_1z + line_2b + line_3b + line_4b + line_5b + line_6b + line_7a + line_8
    return value(total, evidence=[embedded("Add lines 1z, 2b, 3b, 4b, 5b, 6b, 7a, and 8. This is your total income")])

@field_rule(target="federal.source_documents.f1040.page_1.field_127", type="money", mode="copied")
def adjustments_to_income_from_schedule_1_line_10(context):
    val = semantic_value(context, "adjustments_to_income", type="money")
    return value(val, evidence=[embedded("Adjustments to income from Schedule 1, line 26")])

@field_rule(
    target="federal.source_documents.f1040.page_1.field_128",
    type="money",
    mode="calculated",
    provides="adjusted_gross_income",
)
def adjusted_gross_income_line_11a(context):
    line_9 = field(context, "federal.source_documents.f1040.page_1.field_126", type="money")
    line_10 = field(context, "federal.source_documents.f1040.page_1.field_127", type="money", blank="zero")
    source = embedded("Subtract line 10 from line 9. This is your adjusted gross income")
    if line_9 is None:
        return no_value(evidence=[source])
    return value(line_9 - line_10, evidence=[source])

@field_rule(target="federal.source_documents.f1040.page_2.field_1", type="money", mode="copied")
def adjusted_gross_income_line_11b(context):
    val = field(context, "federal.source_documents.f1040.page_1.field_128", type="money")
    return value(val, evidence=[embedded("Amount from line 11a (adjusted gross income)")])

@field_rule(target="federal.source_documents.f1040.page_2.field_2", type="boolean", mode="user_entry")
def taxpayer_can_be_claimed_as_dependent_box(context):
    val = fact(
        context,
        "taxpayer_can_be_claimed_as_dependent",
        type="boolean",
        label="Someone can claim: You as a dependent",
    )
    return value(val, evidence=[embedded("You as a dependent")])

@field_rule(target="federal.source_documents.f1040.page_2.field_3", type="boolean", mode="user_entry")
def spouse_can_be_claimed_as_dependent_box(context):
    val = fact(
        context,
        "spouse_can_be_claimed_as_dependent",
        type="boolean",
        label="Someone can claim: Your spouse as a dependent",
    )
    return value(val, evidence=[embedded("Your spouse as a dependent")])

@field_rule(target="federal.source_documents.f1040.page_2.field_4", type="boolean", mode="user_entry")
def spouse_itemizes_on_separate_return_box(context):
    val = fact(
        context,
        "spouse_itemizes_on_separate_return_indicator",
        type="boolean",
        label="Spouse itemizes on a separate return",
    )
    return value(val, evidence=[embedded("Spouse itemizes on a separate return")])

@field_rule(target="federal.source_documents.f1040.page_2.field_5", type="boolean", mode="user_entry")
def dual_status_alien_box(context):
    val = fact(
        context,
        "dual_status_alien_indicator",
        type="boolean",
        label="You were a dual-status alien",
    )
    return value(val, evidence=[embedded("You were a dual-status alien")])

@field_rule(target="federal.source_documents.f1040.page_2.field_6", type="boolean", mode="user_entry")
def taxpayer_born_before_january_2_1961_box(context):
    val = fact(
        context,
        "taxpayer_born_before_january_2_1961_indicator",
        type="boolean",
        label="You: Were born before January 2, 1961",
    )
    return value(val, evidence=[embedded("Were born before January 2, 1961")])

@field_rule(target="federal.source_documents.f1040.page_2.field_7", type="boolean", mode="user_entry")
def taxpayer_blind_box(context):
    val = fact(
        context,
        "taxpayer_is_blind",
        type="boolean",
        label="You: Are blind",
    )
    return value(val, evidence=[embedded("Are blind")])

@field_rule(target="federal.source_documents.f1040.page_2.field_8", type="boolean", mode="user_entry")
def spouse_born_before_january_2_1961_box(context):
    val = fact(
        context,
        "spouse_born_before_january_2_1961_indicator",
        type="boolean",
        label="Spouse: Was born before January 2, 1961",
    )
    return value(val, evidence=[embedded("Was born before January 2, 1961")])

@field_rule(target="federal.source_documents.f1040.page_2.field_9", type="boolean", mode="user_entry")
def spouse_blind_box(context):
    fs = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
        },
    )
    if fs not in ("married_filing_jointly", "married_filing_separately"):
        return no_value(evidence=[embedded("Is blind")])
    val = fact(
        context,
        "spouse_is_blind",
        type="boolean",
        label="Spouse: Is blind",
    )
    return value(val, evidence=[embedded("Is blind")])

@field_rule(
    target="federal.source_documents.f1040.page_2.field_10",
    type="money",
    mode="calculated",
    provides="standard_deduction_or_itemized_deductions",
)
def standard_deduction_or_itemized_deductions_line_12e(context):
    form_cite = embedded("Standard deduction or itemized deductions (from Schedule A) .")
    item_cite = instruction(
        "federal.source_documents.i1040gi.section_0060",
        "In most cases, your federal income tax\nwill be less if you take the larger of your\nstandard deduction or itemized deduc-\ntions.",
    )

    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
        },
    )

    if status == "married_filing_separately":
        line_12b = field(context, "federal.source_documents.f1040.page_2.field_4", type="boolean")
        if line_12b:
            cite_12b = instruction(
                "federal.source_documents.i1040gi.section_0060",
                "If you\nchecked the box on line 12b, your stand-\nard deduction is zero",
            )
            itemized = semantic_value(context, "total_itemized_deductions", type="money")
            if itemized is not None:
                return value(itemized, evidence=[form_cite, item_cite, cite_12b])
            return value(dollars(0), evidence=[form_cite, item_cite, cite_12b])

    line_12c = field(context, "federal.source_documents.f1040.page_2.field_5", type="boolean")
    if line_12c:
        cite_12c = instruction(
            "federal.source_documents.i1040gi.section_0060",
            "line 12c, your standard deduction is\nzero",
        )
        itemized = semantic_value(context, "total_itemized_deductions", type="money")
        if itemized is not None and itemized > dollars(0):
            return value(itemized, evidence=[form_cite, item_cite, cite_12c])
        return value(dollars(0), evidence=[form_cite, item_cite, cite_12c])

    line_12a_you = field(context, "federal.source_documents.f1040.page_2.field_2", type="boolean")
    line_12a_spouse = (
        field(context, "federal.source_documents.f1040.page_2.field_3", type="boolean")
        if status in ("married_filing_jointly", "married_filing_separately")
        else False
    )
    is_dependent = line_12a_you or (status == "married_filing_jointly" and line_12a_spouse)

    box_count = 0
    if field(context, "federal.source_documents.f1040.page_2.field_6", type="boolean"):
        box_count = box_count + 1
    if field(context, "federal.source_documents.f1040.page_2.field_7", type="boolean"):
        box_count = box_count + 1
    if status == "married_filing_jointly":
        if field(context, "federal.source_documents.f1040.page_2.field_8", type="boolean"):
            box_count = box_count + 1
        if field(context, "federal.source_documents.f1040.page_2.field_9", type="boolean"):
            box_count = box_count + 1
    elif status == "married_filing_separately":
        sp_65 = field(context, "federal.source_documents.f1040.page_2.field_8", type="boolean")
        sp_blind = field(context, "federal.source_documents.f1040.page_2.field_9", type="boolean")
        if (sp_65 or sp_blind) and not line_12a_spouse:
            mfs_sp_ok = fact(
                context,
                "mfs_spouse_no_income_not_filing_not_dependent",
                type="boolean",
                label="Did your spouse have no income, not file a return, and could not be claimed as a dependent on another person's return?",
            )
            if mfs_sp_ok:
                if sp_65:
                    box_count = box_count + 1
                if sp_blind:
                    box_count = box_count + 1

    itemized = semantic_value(context, "total_itemized_deductions", type="money")

    if is_dependent:
        cite_dep = instruction(
            "federal.source_documents.i1040gi.section_0064",
            "Add lines 4a and 4b. Enter the total here and on Form 1040 or 1040-SR, line 12e",
        )
        c_900 = instruction("federal.source_documents.i1040gi.section_0064", "more than $900?")
        c_450 = instruction("federal.source_documents.i1040gi.section_0064", "Add $450 to your earned income.")
        c_1350 = instruction("federal.source_documents.i1040gi.section_0064", "Enter $1,350.")
        c_15750 = instruction("federal.source_documents.i1040gi.section_0064", "• Single or married filing separately—$15,750")
        c_23625 = instruction("federal.source_documents.i1040gi.section_0064", "• Head of household—$23,625")
        c_31500 = instruction("federal.source_documents.i1040gi.section_0064", "• Married filing jointly—$31,500")
        c_1600 = instruction("federal.source_documents.i1040gi.section_0064", "by $1,600 ($2,000 if single or head of")
        c_2000 = instruction("federal.source_documents.i1040gi.section_0064", "$2,000 if single or head of\nhousehold)")

        line_1z = field(context, "federal.source_documents.f1040.page_1.field_98", type="money", blank="zero")
        sch1_line3 = semantic_value(context, "net_profit_or_loss", type="money", blank="zero")
        sch1_line6 = semantic_value(context, "net_farm_profit_or_loss", type="money", blank="zero")
        sch1_line8r = fact(
            context,
            "scholarship_and_fellowship_grants_not_reported_on_w2",
            type="money",
            label="Scholarship and fellowship grants not reported on Form W-2",
        )
        sch1_line8t = fact(
            context,
            "pension_or_annuity_from_nonqualified_deferred_comp_or_section_457_plan",
            type="money",
            label="Pension or annuity from a nonqualified deferred compensation plan or a nongovernmental section 457 plan",
        )
        sch1_line8u = fact(
            context,
            "wages_earned_while_incarcerated",
            type="money",
            label="Wages earned while incarcerated",
        )
        sch1_line15 = semantic_value(context, "deductible_part_of_self_employment_tax", type="money", blank="zero")

        earned_income = line_1z + sch1_line3 + sch1_line6 + (sch1_line8r or dollars(0)) + (sch1_line8t or dollars(0)) + (sch1_line8u or dollars(0)) - sch1_line15
        if earned_income < dollars(0):
            earned_income = dollars(0)

        if earned_income > dollars(900):
            ws_line_2 = earned_income + dollars(450)
        else:
            ws_line_2 = dollars(1350)

        if status == "single" or status == "married_filing_separately":
            ws_line_3 = dollars(15750)
        elif status == "head_of_household":
            ws_line_3 = dollars(23625)
        else:
            ws_line_3 = dollars(31500)

        ws_line_4a = min(ws_line_2, ws_line_3)

        if box_count > 0:
            if status == "single" or status == "head_of_household":
                ws_line_4b = dollars(2000) * box_count
            else:
                ws_line_4b = dollars(1600) * box_count
        else:
            ws_line_4b = dollars(0)

        standard_deduction = ws_line_4a + ws_line_4b
        disaster_loss_add = fact(
            context,
            "form_4684_net_qualified_disaster_loss_standard_deduction_addition",
            type="money",
            label="Net qualified disaster loss from Form 4684 added to standard deduction (if not itemizing)",
        )
        if disaster_loss_add is not None and disaster_loss_add > dollars(0):
            standard_deduction = standard_deduction + disaster_loss_add

        if itemized is not None:
            if itemized > standard_deduction:
                return value(
                    itemized,
                    evidence=[form_cite, item_cite, cite_dep, c_900, c_450, c_1350, c_15750, c_23625, c_31500, c_1600, c_2000],
                )
            if itemized < standard_deduction:
                elect_itemize_less = fact(
                    context,
                    "elect_to_itemize_less_than_standard_deduction",
                    type="boolean",
                    label="If you elect to itemize deductions even though they are less than your standard deduction, check this box",
                )
                if elect_itemize_less:
                    return value(
                        itemized,
                        evidence=[form_cite, item_cite, cite_dep, c_900, c_450, c_1350, c_15750, c_23625, c_31500, c_1600, c_2000],
                    )
        return value(
            standard_deduction,
            evidence=[form_cite, item_cite, cite_dep, c_900, c_450, c_1350, c_15750, c_23625, c_31500, c_1600, c_2000],
        )

    if box_count > 0:
        cite_chart = instruction(
            "federal.source_documents.i1040gi.section_0065",
            "Standard Deduction Chart for People Who Were Born Before January 2, 1961, or Were Blind",
        )
        standard_deduction = lookup(
            context,
            "federal.form1040.standard_deduction_chart",
            keys=[status, whole_number(box_count)],
            type="money",
            column="standard_deduction",
        )
        if standard_deduction is None:
            return no_value(evidence=[form_cite, item_cite, cite_chart])
        disaster_loss_add = fact(
            context,
            "form_4684_net_qualified_disaster_loss_standard_deduction_addition",
            type="money",
            label="Net qualified disaster loss from Form 4684 added to standard deduction (if not itemizing)",
        )
        if disaster_loss_add is not None and disaster_loss_add > dollars(0):
            standard_deduction = standard_deduction + disaster_loss_add
        if itemized is not None:
            if itemized > standard_deduction:
                return value(itemized, evidence=[form_cite, item_cite, cite_chart])
            if itemized < standard_deduction:
                elect_itemize_less = fact(
                    context,
                    "elect_to_itemize_less_than_standard_deduction",
                    type="boolean",
                    label="If you elect to itemize deductions even though they are less than your standard deduction, check this box",
                )
                if elect_itemize_less:
                    return value(itemized, evidence=[form_cite, item_cite, cite_chart])
        return value(standard_deduction, evidence=[form_cite, item_cite, cite_chart])

    if status == "single" or status == "married_filing_separately":
        standard_deduction = dollars(15750)
        cite_basic = instruction(
            "federal.source_documents.i1040gi.section_0064",
            "• Single or married filing separately—$15,750",
        )
    elif status == "head_of_household":
        standard_deduction = dollars(23625)
        cite_basic = instruction(
            "federal.source_documents.i1040gi.section_0064",
            "• Head of household—$23,625",
        )
    else:
        standard_deduction = dollars(31500)
        cite_basic = instruction(
            "federal.source_documents.i1040gi.section_0064",
            "• Married filing jointly—$31,500",
        )

    disaster_loss_add = fact(
        context,
        "form_4684_net_qualified_disaster_loss_standard_deduction_addition",
        type="money",
        label="Net qualified disaster loss from Form 4684 added to standard deduction (if not itemizing)",
    )
    if disaster_loss_add is not None and disaster_loss_add > dollars(0):
        standard_deduction = standard_deduction + disaster_loss_add

    if itemized is not None:
        if itemized > standard_deduction:
            return value(itemized, evidence=[form_cite, item_cite, cite_basic])
        if itemized < standard_deduction:
            elect_itemize_less = fact(
                context,
                "elect_to_itemize_less_than_standard_deduction",
                type="boolean",
                label="If you elect to itemize deductions even though they are less than your standard deduction, check this box",
            )
            if elect_itemize_less:
                return value(itemized, evidence=[form_cite, item_cite, cite_basic])
    return value(standard_deduction, evidence=[form_cite, item_cite, cite_basic])

@field_rule(target="federal.source_documents.f1040.page_2.field_11", type="money", mode="copied")
def qualified_business_income_deduction_line_13a(context):
    label = embedded("Qualified business income deduction from Form 8995 or Form 8995-A")
    src = instruction(
        "federal.source_documents.i1040gi.section_0061",
        "To figure your Qualified Business In-\ncome Deduction, use Form 8995 or\nForm 8995-A as applicable.",
    )
    val = semantic_value(context, "qualified_business_income_deduction", type="money")
    val_a = semantic_value(context, "total_qualified_business_income_deduction", type="money")
    if val is not None and (val > dollars(0) or val_a is None or val_a <= dollars(0)):
        return value(val, evidence=[label, src])
    if val_a is not None:
        return value(val_a, evidence=[label, src])
    return value(dollars(0), evidence=[label, src])


@field_rule(target="federal.source_documents.f1040.page_2.field_12", type="money", mode="copied")
def additional_deductions_schedule_1a_line_13b(context):
    label = embedded("Additional deductions from Schedule 1-A, line 38")
    src = instruction(
        "federal.source_documents.i1040gi.section_0062",
        "enter on\nline 13b the amount, if any, from Sched-\nule 1-A, line 38.",
    )
    val = semantic_value(context, "federal.schedule1a.line_38", type="money")
    if val is None:
        return no_value(evidence=[label, src])
    return value(val, evidence=[label, src])


@field_rule(target="federal.source_documents.f1040.page_2.field_13", type="money", mode="calculated",
            provides="total_deductions")
def total_deductions_line_14(context):
    l12e = field(context, "federal.source_documents.f1040.page_2.field_10", type="money", blank="zero")
    l13a = field(context, "federal.source_documents.f1040.page_2.field_11", type="money", blank="zero")
    l13b = field(context, "federal.source_documents.f1040.page_2.field_12", type="money", blank="zero")
    return value(l12e + l13a + l13b, evidence=[embedded("Add lines 12e, 13a, and 13b")])


@field_rule(target="federal.source_documents.f1040.page_2.field_14", type="money", mode="calculated",
            provides="taxable_income")
def taxable_income_line_15(context):
    src = embedded("Subtract line 14 from line 11b. If zero or less, enter -0-. This is your taxable income")
    l11b = field(context, "federal.source_documents.f1040.page_2.field_1", type="money")
    if l11b is None:
        return no_value(evidence=[src])
    l14 = field(context, "federal.source_documents.f1040.page_2.field_13", type="money", blank="zero")
    return value(max(dollars(0), l11b - l14), evidence=[src])

@field_rule(target="federal.source_documents.f1040.page_2.field_15", type="boolean", mode="user_entry")
def tax_includes_form_8814_box(context):
    val = fact(
        context,
        "tax_includes_form_8814_indicator",
        type="boolean",
        label="Line 16 includes tax from Form 8814",
        description="Check if your line 16 tax includes tax from Form(s) 8814 (election to report your child's interest or dividends).",
    )
    return value(
        val,
        evidence=[
            embedded("8814"),
            instruction(
                "federal.source_documents.i1040gi.section_0063",
                "Tax from Form(s) 8814 (relating to\nthe election to report child’s interest or\ndividends). Check the appropriate box.",
            ),
        ],
    )


@field_rule(target="federal.source_documents.f1040.page_2.field_16", type="boolean", mode="user_entry")
def tax_includes_form_4972_box(context):
    val = fact(
        context,
        "tax_includes_form_4972_indicator",
        type="boolean",
        label="Line 16 includes tax from Form 4972",
        description="Check if your line 16 tax includes tax from Form 4972 (lump-sum distributions).",
    )
    return value(
        val,
        evidence=[
            embedded("4972"),
            instruction(
                "federal.source_documents.i1040gi.section_0063",
                "Tax from Form 4972 (relating to\nlump-sum distributions). Check the ap-\npropriate box.",
            ),
        ],
    )


@field_rule(target="federal.source_documents.f1040.page_2.field_17", type="boolean", mode="user_entry")
def tax_includes_other_form_box(context):
    val = fact(
        context,
        "tax_includes_other_form_indicator",
        type="boolean",
        label="Line 16 includes another tax (box 3)",
        description="Check if line 16 includes another tax such as a section 962 tax, education credit recapture (ECR), section 1291 tax, Form 8978 liability, or triggered section 965 liability.",
    )
    return value(
        val,
        evidence=[
            embedded("Tax (see instructions). Check if any from Form(s):"),
            instruction(
                "federal.source_documents.i1040gi.section_0063",
                "Check box 3 and\nenter the amount and “962” in the space\nnext to that box.",
            ),
        ],
    )


@field_rule(target="federal.source_documents.f1040.page_2.field_18", type="text", mode="user_entry")
def tax_other_form_name_entry(context):
    val = fact(
        context,
        "tax_other_form_name",
        type="text",
        label="Box 3 description (amount and code)",
        description="Enter the amount and code next to box 3, for example “962”, “ECR”, “1291TAX”, “Form 8978”, or “965INC”.",
    )
    return value(
        val,
        evidence=[
            embedded("Tax (see instructions). Check if any from Form(s):"),
            instruction(
                "federal.source_documents.i1040gi.section_0063",
                "enter the amount and “962” in the space\nnext to that box.",
            ),
            instruction(
                "federal.source_documents.i1040gi.section_0066",
                "enter “965INC” on the line next to\nthat box.",
            ),
        ],
    )


@field_rule(target="federal.source_documents.f1040.page_2.field_19", type="money", mode="calculated",
            provides="tax_amount")
def tax_line_16(context):
    form_cite = embedded("Tax (see instructions). Check if any from Form(s):")
    incl_cite = instruction(
        "federal.source_documents.i1040gi.section_0063",
        "Include in the total on the entry space on\nline 16 all of the following taxes that ap-\nply.",
    )
    threshold_cite = instruction(
        "federal.source_documents.i1040gi.section_0066",
        "If your taxable income is less\nthan $100,000",
    )
    table_cite = instruction(
        "federal.source_documents.i1040gi.section_0085",
        "* This column must also be used by a qualifying surviving spouse.",
    )
    tcw_cite = instruction("federal.source_documents.i1040gi.section_0086", "Subtract (d) from (c).")
    qss_cite = instruction(
        "federal.source_documents.i1040gi.section_0086",
        "Section B—Use if your filing status is Married filing jointly or Qualifying surviving spouse.",
    )
    schj_cite = instruction(
        "federal.source_documents.i1040gi.section_0066",
        "If you had income from\nfarming or fishing, your tax may be less\nif you choose to figure it using income\naveraging on Schedule J.",
    )
    f8615_cite = instruction(
        "federal.source_documents.i1040gi.section_0066",
        "You must file Form 8615 if you meet\nall of the following conditions.",
    )
    sdtw_cite = instruction(
        "federal.source_documents.i1040gi.section_0066",
        "Use the Schedule D Tax Worksheet in the In-\nstructions for Schedule D to figure the\namount to enter on Form 1040 or\n1040-SR, line 16, if:",
    )
    q3_cite = instruction("federal.source_documents.i1040gi.section_0068", "Are you filing Schedule D?*")
    q6a = instruction("federal.source_documents.i1040gi.section_0068", "$48,350 if single or married filing separately,")
    q6b = instruction("federal.source_documents.i1040gi.section_0068", "$96,700 if married filing jointly or qualifying surviving spouse,")
    q6c = instruction("federal.source_documents.i1040gi.section_0068", "$64,750 if head of household.")
    q13a = instruction("federal.source_documents.i1040gi.section_0068", "$533,400 if single,")
    q13b = instruction("federal.source_documents.i1040gi.section_0068", "$300,000 if married filing separately,")
    q13c = instruction("federal.source_documents.i1040gi.section_0068", "$600,050 if married filing jointly or qualifying surviving spouse,")
    q13d = instruction("federal.source_documents.i1040gi.section_0068", "$566,700 if head of household.")
    q18_cite = instruction("federal.source_documents.i1040gi.section_0068", "Multiply line 17 by 15% (0.15)")
    q21_cite = instruction("federal.source_documents.i1040gi.section_0068", "Multiply line 20 by 20% (0.20)")
    q25_cite = instruction(
        "federal.source_documents.i1040gi.section_0068",
        "Tax on all taxable income. Enter the smaller of line 23 or line 24.",
    )
    fe2c_cite = instruction(
        "federal.source_documents.i1040gi.section_0067",
        "Subtract line 2b from line 2a. If zero or less, enter -0-",
    )
    fe3_cite = instruction("federal.source_documents.i1040gi.section_0067", "Add lines 1 and 2c")
    fe6_cite = instruction(
        "federal.source_documents.i1040gi.section_0067",
        "Subtract line 5 from line 4. Enter the result. If zero or less, enter -0-.",
    )
    fe_mod_cite = instruction(
        "federal.source_documents.i1040gi.section_0067",
        "Reduce (but not below zero) the amount you would otherwise enter on line 3 of your Qualified Dividends and Capital Gain Tax Worksheet",
    )
    c8814 = instruction(
        "federal.source_documents.i1040gi.section_0063",
        "Tax from Form(s) 8814 (relating to\nthe election to report child’s interest or\ndividends). Check the appropriate box.",
    )
    c4972 = instruction(
        "federal.source_documents.i1040gi.section_0063",
        "Tax from Form 4972 (relating to\nlump-sum distributions). Check the ap-\npropriate box.",
    )
    cbox3 = instruction(
        "federal.source_documents.i1040gi.section_0063",
        "Check box 3 and\nenter the amount and “962” in the space\nnext to that box.",
    )

    line_15 = field(context, "federal.source_documents.f1040.page_2.field_14", type="money")
    if line_15 is None:
        return no_value(evidence=[form_cite, incl_cite])

    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
        },
    )
    if status == "qualifying_surviving_spouse":
        table_status = "married_filing_jointly"
    else:
        table_status = status

    sched_d_not_required = field(context, "federal.source_documents.f1040.page_1.field_122", type="boolean")
    sched_d_filed = not sched_d_not_required
    ltcg = semantic_value(context, "net_long_term_capital_gain_or_loss", type="money")
    net_cg = semantic_value(context, "net_capital_gain_or_loss", type="money")
    both_gains = ltcg is not None and net_cg is not None and ltcg > dollars(0) and net_cg > dollars(0)

    base_tax = dollars(0)
    sched_j_tax = semantic_value(context, "schedulej.tax", type="money")
    if sched_j_tax is not None:
        base_tax = sched_j_tax
    else:
        uses_8615 = fact(
            context,
            "required_to_file_form_8615",
            type="boolean",
            label="Are you required to file Form 8615?",
            description="Form 8615 figures tax on unearned income over $2,700 for certain children and young students.",
        )
        if uses_8615:
            t8615 = fact(
                context,
                "form_8615_tax",
                type="money",
                label="Tax from Form 8615",
                description="Tax on your taxable income figured on Form 8615 (external form).",
            )
            if t8615 is not None:
                base_tax = t8615
        else:
            use_sdtw = False
            l18_sd = dollars(0)
            l19_sd = dollars(0)
            f4952_4g_amt = dollars(0)
            if line_15 > dollars(0):
                if sched_d_filed and both_gains:
                    l18 = fact(
                        context,
                        "rate_gain_28_percent_worksheet_amount",
                        type="money",
                        label="If you are required to complete the 28% Rate Gain Worksheet (see instructions), enter the amount, if any, from line 7 of that worksheet",
                    )
                    l19 = fact(
                        context,
                        "unrecaptured_section_1250_gain_worksheet_amount",
                        type="money",
                        label="If you are required to complete the Unrecaptured Section 1250 Gain Worksheet (see instructions), enter the amount, if any, from line 18 of that worksheet",
                    )
                    if l18 is not None and l18 > dollars(0):
                        l18_sd = l18
                        use_sdtw = True
                    if l19 is not None and l19 > dollars(0):
                        l19_sd = l19
                        use_sdtw = True
                f4952 = fact(
                    context,
                    "form_4952_line_4g_amount_indicator",
                    type="boolean",
                    label="Do you file Form 4952 with an amount on line 4g?",
                )
                f4952_4g_raw = fact(
                    context,
                    "form_4952_line_4g_amount",
                    type="money",
                    label="Form 4952 line 4g amount",
                )
                if f4952_4g_raw is not None and f4952_4g_raw > dollars(0):
                    f4952_4g_amt = f4952_4g_raw
                    use_sdtw = True
                elif f4952:
                    use_sdtw = True

            feie = fact(
                context,
                "foreign_earned_income_and_housing_exclusion",
                type="money",
                label="Enter the amounts from lines 45 and 50 of your Form 2555",
            )
            uses_feitw = feie is not None and feie > dollars(0) and line_15 > dollars(0)
            f_2c = dollars(0)
            if uses_feitw:
                disallowed = fact(
                    context,
                    "deductions_disallowed_related_to_excluded_income",
                    type="money",
                    label="Itemized deductions or exclusions you couldn't claim because they relate to excluded income",
                )
                if disallowed is None:
                    disallowed = dollars(0)
                f_2c = max(dollars(0), feie - disallowed)

            if use_sdtw:
                tsd = fact(
                    context,
                    "schedule_d_tax_worksheet_tax",
                    type="money",
                    label="Tax from the Schedule D Tax Worksheet (Instructions for Schedule D)",
                    description="Tax on all taxable income figured on the Schedule D Tax Worksheet in the Instructions for Schedule D.",
                )
                if tsd is None:
                    # 2025 IRS Schedule D Tax Worksheet (47 lines)
                    sd_1 = line_15 + f_2c
                    sd_2 = field(context, "federal.source_documents.f1040.page_1.field_101", type="money", blank="zero")
                    sd_3 = f4952_4g_amt
                    sd_4 = dollars(0)
                    if sd_3 > dollars(0):
                        sd_4 = fact(
                            context,
                            "form_4952_line_4e_amount",
                            type="money",
                            label="Form 4952 line 4e amount",
                        ) or dollars(0)
                    sd_5 = max(dollars(0), sd_3 - sd_4)
                    sd_6 = max(dollars(0), sd_2 - sd_5)
                    if sched_d_filed:
                        sd_7 = min(ltcg, net_cg) if both_gains else dollars(0)
                    else:
                        sd_7 = max(dollars(0), field(context, "federal.source_documents.f1040.page_1.field_121", type="money", blank="zero"))
                    sd_8 = min(sd_3, sd_4)
                    sd_9 = max(dollars(0), sd_7 - sd_8)
                    if uses_feitw:
                        sd_excess = sd_6 + sd_9 - line_15
                        if sd_excess > dollars(0):
                            sd_red9 = min(sd_9, sd_excess)
                            sd_9 = sd_9 - sd_red9
                            sd_6 = max(dollars(0), sd_6 - (sd_excess - sd_red9))
                    sd_10 = sd_6 + sd_9
                    sd_11 = l18_sd + l19_sd
                    sd_12 = min(sd_9, sd_11)
                    sd_13 = sd_10 - sd_12
                    sd_14 = max(dollars(0), sd_1 - sd_13)
                    if table_status == "married_filing_jointly":
                        sd_15 = dollars(96700)
                        sd_19_cap = dollars(394600)
                        sd_26 = dollars(600050)
                    elif table_status == "head_of_household":
                        sd_15 = dollars(64750)
                        sd_19_cap = dollars(197300)
                        sd_26 = dollars(566700)
                    elif table_status == "married_filing_separately":
                        sd_15 = dollars(48350)
                        sd_19_cap = dollars(197300)
                        sd_26 = dollars(300000)
                    else:
                        sd_15 = dollars(48350)
                        sd_19_cap = dollars(197300)
                        sd_26 = dollars(533400)
                    sd_16 = min(sd_1, sd_15)
                    sd_17 = min(sd_14, sd_16)
                    sd_18 = max(dollars(0), sd_1 - sd_10)
                    sd_19 = min(sd_1, sd_19_cap)
                    sd_20 = min(sd_14, sd_19)
                    sd_21 = max(sd_18, sd_20)
                    sd_22 = sd_16 - sd_17
                    sd_31 = dollars(0)
                    sd_34 = dollars(0)
                    sd_40 = dollars(0)
                    sd_43 = dollars(0)
                    if sd_1 != sd_16:
                        sd_23 = min(sd_1, sd_13)
                        sd_24 = sd_22
                        sd_25 = max(dollars(0), sd_23 - sd_24)
                        sd_27 = min(sd_1, sd_26)
                        sd_28 = sd_21 + sd_22
                        sd_29 = max(dollars(0), sd_27 - sd_28)
                        sd_30 = min(sd_25, sd_29)
                        sd_31 = round_cents(sd_30 * 0.15)
                        sd_32 = sd_24 + sd_30
                        if sd_1 != sd_32:
                            sd_33 = max(dollars(0), sd_23 - sd_32)
                            sd_34 = round_cents(sd_33 * 0.20)
                            sd_39 = dollars(0)
                            if l19_sd > dollars(0):
                                sd_35 = min(sd_9, l19_sd)
                                sd_36 = sd_10 + sd_21
                                sd_37 = sd_1
                                sd_38 = max(dollars(0), sd_36 - sd_37)
                                sd_39 = max(dollars(0), sd_35 - sd_38)
                                sd_40 = round_cents(sd_39 * 0.25)
                            if l18_sd > dollars(0):
                                sd_41 = sd_21 + sd_22 + sd_30 + sd_33 + sd_39
                                sd_42 = max(dollars(0), sd_1 - sd_41)
                                sd_43 = round_cents(sd_42 * 0.28)
                    sd_44 = dollars(0)
                    sd_46 = dollars(0)
                    for sd_slot in ["44", "46"]:
                        sd_amt = sd_21 if sd_slot == "44" else sd_1
                        if sd_amt <= dollars(0):
                            sd_t = dollars(0)
                        elif sd_amt < dollars(100000):
                            sd_t = lookup(context, "federal.form1040.tax_table", keys=[sd_amt, status], type="money", column="tax")
                        else:
                            sd_m = lookup(context, "federal.form1040.tax_computation_worksheet", keys=[table_status, sd_amt], type="rate", column="multiplication_amount")
                            sd_s = lookup(context, "federal.form1040.tax_computation_worksheet", keys=[table_status, sd_amt], type="money", column="subtraction_amount")
                            sd_t = round_cents(sd_amt * sd_m - sd_s) if (sd_m is not None and sd_s is not None) else dollars(0)
                        if sd_t is None:
                            sd_t = dollars(0)
                        if sd_slot == "44":
                            sd_44 = sd_t
                        else:
                            sd_46 = sd_t
                    sd_45 = sd_31 + sd_34 + sd_40 + sd_43 + sd_44
                    tsd = min(sd_45, sd_46)
                if uses_feitw and f_2c > dollars(0):
                    if f_2c < dollars(100000):
                        tax_feie = lookup(context, "federal.form1040.tax_table", keys=[f_2c, status], type="money", column="tax")
                    else:
                        m_f = lookup(context, "federal.form1040.tax_computation_worksheet", keys=[table_status, f_2c], type="rate", column="multiplication_amount")
                        s_f = lookup(context, "federal.form1040.tax_computation_worksheet", keys=[table_status, f_2c], type="money", column="subtraction_amount")
                        tax_feie = round_cents(f_2c * m_f - s_f) if (m_f is not None and s_f is not None) else dollars(0)
                    if tax_feie is None:
                        tax_feie = dollars(0)
                    base_tax = max(dollars(0), tsd - tax_feie)
                else:
                    base_tax = tsd
            else:
                q_1 = line_15 + f_2c
                q_2 = field(context, "federal.source_documents.f1040.page_1.field_101", type="money", blank="zero")
                if sched_d_filed:
                    if both_gains:
                        q_3 = min(ltcg, net_cg)
                    else:
                        q_3 = dollars(0)
                else:
                    q_3 = max(dollars(0), field(context, "federal.source_documents.f1040.page_1.field_121", type="money", blank="zero"))
                if uses_feitw:
                    excess = q_2 + q_3 - line_15
                    if excess > dollars(0):
                        red3 = min(q_3, excess)
                        q_3 = q_3 - red3
                        q_2 = max(dollars(0), q_2 - (excess - red3))
                q_4 = q_2 + q_3
                uses_qd = q_4 > dollars(0)
                q_5 = max(dollars(0), q_1 - q_4)
                if table_status == "married_filing_jointly":
                    q_6 = dollars(96700)
                    q_13 = dollars(600050)
                elif table_status == "head_of_household":
                    q_6 = dollars(64750)
                    q_13 = dollars(566700)
                elif table_status == "married_filing_separately":
                    q_6 = dollars(48350)
                    q_13 = dollars(300000)
                else:
                    q_6 = dollars(48350)
                    q_13 = dollars(533400)
                q_7 = min(q_1, q_6)
                q_8 = min(q_5, q_7)
                q_9 = q_7 - q_8
                q_10 = min(q_1, q_4)
                q_12 = q_10 - q_9
                q_14 = min(q_1, q_13)
                q_15 = q_5 + q_9
                q_16 = max(dollars(0), q_14 - q_15)
                q_17 = min(q_12, q_16)
                q_18 = round_cents(q_17 * 0.15)
                q_19 = q_9 + q_17
                q_20 = q_10 - q_19
                q_21 = round_cents(q_20 * 0.20)

                if uses_qd:
                    amount_a = q_5
                else:
                    amount_a = q_1
                amount_b = q_1
                amount_c = f_2c
                tax_a = dollars(0)
                tax_b = dollars(0)
                tax_c = dollars(0)
                for slot in ["a", "b", "c"]:
                    if slot == "a":
                        amt = amount_a
                    elif slot == "b":
                        amt = amount_b
                    else:
                        amt = amount_c
                    if amt <= dollars(0):
                        t = dollars(0)
                    elif amt < dollars(100000):
                        t = lookup(
                            context,
                            "federal.form1040.tax_table",
                            keys=[amt, status],
                            type="money",
                            column="tax",
                        )
                    else:
                        mult = lookup(
                            context,
                            "federal.form1040.tax_computation_worksheet",
                            keys=[table_status, amt],
                            type="rate",
                            column="multiplication_amount",
                        )
                        sub = lookup(
                            context,
                            "federal.form1040.tax_computation_worksheet",
                            keys=[table_status, amt],
                            type="money",
                            column="subtraction_amount",
                        )
                        if mult is not None and sub is not None:
                            t = round_cents(amt * mult - sub)
                        else:
                            t = dollars(0)
                    if t is None:
                        t = dollars(0)
                    if slot == "a":
                        tax_a = t
                    elif slot == "b":
                        tax_b = t
                    else:
                        tax_c = t

                if uses_qd:
                    q_23 = q_18 + q_21 + tax_a
                    line_4_tax = min(q_23, tax_b)
                else:
                    line_4_tax = tax_a
                if uses_feitw:
                    base_tax = max(dollars(0), line_4_tax - tax_c)
                else:
                    base_tax = line_4_tax

    total = base_tax
    if field(context, "federal.source_documents.f1040.page_2.field_15", type="boolean"):
        t8814 = fact(context, "form_8814_tax", type="money", label="Tax from Form 8814",
                     description="Tax from Form(s) 8814 (election to report your child's interest or dividends).")
        if t8814 is not None:
            total = total + t8814
    if field(context, "federal.source_documents.f1040.page_2.field_16", type="boolean"):
        t4972 = fact(context, "form_4972_tax", type="money", label="Tax from Form 4972",
                     description="Tax from Form 4972 (lump-sum distributions).")
        if t4972 is not None:
            total = total + t4972
    if field(context, "federal.source_documents.f1040.page_2.field_17", type="boolean"):
        tother = fact(context, "other_line_16_tax_amount", type="money", label="Box 3 tax amount",
                      description="Amount of the other tax reported next to box 3 (e.g., section 962 tax, ECR, 1291TAX, Form 8978, 965INC).")
        if tother is not None:
            total = total + tother

    return value(
        total,
        evidence=[
            form_cite, incl_cite, threshold_cite, table_cite, tcw_cite, qss_cite, schj_cite,
            f8615_cite, sdtw_cite, q3_cite, q6a, q6b, q6c, q13a, q13b, q13c, q13d,
            q18_cite, q21_cite, q25_cite, fe2c_cite, fe3_cite, fe6_cite, fe_mod_cite,
            c8814, c4972, cbox3,
        ],
    )

@field_rule(
    target="federal.source_documents.f1040.page_2.field_20",
    type="money",
    mode="copied",
)
def amount_from_schedule_2_line_3(context):
    val = semantic_value(context, "total_tax_part_1", type="money")
    return value(val, evidence=[embedded("Amount from Schedule 2, line 3")])

@field_rule(
    target="federal.source_documents.f1040.page_2.field_21",
    type="money",
    mode="calculated",
    provides="tax_before_credits",
)
def tax_before_credits_line_18(context):
    line_16 = field(context, "federal.source_documents.f1040.page_2.field_19", type="money", blank="zero")
    line_17 = field(context, "federal.source_documents.f1040.page_2.field_20", type="money", blank="zero")
    return value(line_16 + line_17, evidence=[embedded("Add lines 16 and 17")])

@field_rule(
    target="federal.source_documents.f1040.page_2.field_22",
    type="money",
    mode="copied",
)
def child_tax_credit_from_schedule_8812(context):
    val = semantic_value(context, "child_tax_credit_and_credit_for_other_dependents", type="money")
    return value(
        val,
        evidence=[
            embedded("Child tax credit or credit for other dependents from Schedule 8812")
        ],
    )

@field_rule(
    target="federal.source_documents.f1040.page_2.field_23",
    type="money",
    mode="copied",
)
def additional_nonrefundable_credits_from_schedule_3(context):
    val = semantic_value(context, "additional_nonrefundable_credits", type="money")
    return value(val, evidence=[embedded("Amount from Schedule 3, line 8")])

@field_rule(
    target="federal.source_documents.f1040.page_2.field_24",
    type="money",
    mode="calculated",
    provides="total_nonrefundable_credits",
)
def total_nonrefundable_credits_line_21(context):
    line_19 = field(context, "federal.source_documents.f1040.page_2.field_22", type="money", blank="zero")
    line_20 = field(context, "federal.source_documents.f1040.page_2.field_23", type="money", blank="zero")
    return value(line_19 + line_20, evidence=[embedded("Add lines 19 and 20")])

@field_rule(
    target="federal.source_documents.f1040.page_2.field_25",
    type="money",
    mode="calculated",
    provides="tax_after_nonrefundable_credits",
)
def tax_after_nonrefundable_credits_line_22(context):
    line_18 = field(context, "federal.source_documents.f1040.page_2.field_21", type="money", blank="zero")
    line_21 = field(context, "federal.source_documents.f1040.page_2.field_24", type="money", blank="zero")
    source = embedded("Subtract line 21 from line 18. If zero or less, enter -0-")
    result = max(dollars(0), line_18 - line_21)
    return value(result, evidence=[source])

@field_rule(
    target="federal.source_documents.f1040.page_2.field_26",
    type="money",
    mode="copied",
)
def other_taxes_from_schedule_2_line_23(context):
    val = semantic_value(context, "total_other_taxes", type="money")
    return value(val, evidence=[embedded("Other taxes, including self-employment tax, from Schedule 2, line 21")])

@field_rule(
    target="federal.source_documents.f1040.page_2.field_27",
    type="money",
    mode="calculated",
    provides="total_tax",
)
def total_tax_line_24(context):
    line_22 = field(context, "federal.source_documents.f1040.page_2.field_25", type="money", blank="zero")
    line_23 = field(context, "federal.source_documents.f1040.page_2.field_26", type="money", blank="zero")
    total = line_22 + line_23
    return value(total, evidence=[embedded("Add lines 22 and 23. This is your total tax")])

@field_rule(target="federal.source_documents.f1040.page_2.field_28", type="money", mode="user_entry")
def federal_income_tax_withheld_w2_line_25a(context):
    val = fact(
        context,
        "federal_income_tax_withheld_w2",
        type="money",
        label="Federal income tax withheld from Form(s) W-2",
        description="Total of box 2 from all your Forms W-2 (include your spouse's if filing jointly).",
    )
    return value(
        val,
        evidence=[
            embedded("Form(s) W-2"),
            instruction(
                "federal.source_documents.i1040gi.section_0070",
                "Add the amounts shown as federal in-\ncome tax withheld on your Form(s)\nW-2. Enter the total on line 25a.",
            ),
        ],
    )


@field_rule(target="federal.source_documents.f1040.page_2.field_29", type="money", mode="user_entry")
def federal_income_tax_withheld_1099_line_25b(context):
    val = fact(
        context,
        "federal_income_tax_withheld_1099",
        type="money",
        label="Federal income tax withheld from Form(s) 1099",
        description="Total federal income tax withheld on Forms 1099-R and other Forms 1099 (box 4), Form SSA-1099 (box 6), and Form RRB-1099 (box 10).",
    )
    return value(
        val,
        evidence=[
            embedded("Form(s) 1099"),
            instruction(
                "federal.source_documents.i1040gi.section_0070",
                "Include on line 25b any federal income\ntax withheld on your Form(s) 1099-R.",
            ),
        ],
    )


@field_rule(target="federal.source_documents.f1040.page_2.field_30", type="money", mode="calculated",
            provides="federal_income_tax_withheld_other_forms")
def federal_income_tax_withheld_other_forms_line_25c(context):
    amt_cite = instruction(
        "federal.source_documents.i1040gi.section_0070",
        "Include the amount shown on\nForm 8959, line 24, in the total on\nline 25c.",
    )
    w2g_cite = instruction(
        "federal.source_documents.i1040gi.section_0070",
        "Federal income tax withheld on\nyour Form(s) W-2G.",
    )
    k1_cite = instruction(
        "federal.source_documents.i1040gi.section_0070",
        "Federal income tax withheld that is\nshown on a Schedule K-1.",
    )
    other_cite = instruction(
        "federal.source_documents.i1040gi.section_0070",
        "Tax withheld that is shown on\nForm 1042-S, Form 8805, or Form\n8288-A.",
    )
    medicare = semantic_value(context, "total_additional_medicare_tax_withholding", type="money", blank="zero")
    if medicare is None:
        medicare = dollars(0)
    other = fact(
        context,
        "federal_income_tax_withheld_other_forms_excluding_form_8959",
        type="money",
        label="Other federal tax withheld (W-2G, Schedule K-1, 1042-S, 8805, 8288-A)",
        description="Total tax withheld shown on Forms W-2G (box 4), Schedule K-1, Form 1042-S, Form 8805, and Form 8288-A. Do not include Additional Medicare Tax withholding from Form 8959.",
    )
    if other is None:
        other = dollars(0)
    return value(
        medicare + other,
        evidence=[embedded("Other forms (see instructions)"), amt_cite, w2g_cite, k1_cite, other_cite],
    )


@field_rule(target="federal.source_documents.f1040.page_2.field_31", type="money", mode="calculated",
            provides="total_federal_income_tax_withheld")
def total_federal_income_tax_withheld_line_25d(context):
    a = field(context, "federal.source_documents.f1040.page_2.field_28", type="money", blank="zero")
    b = field(context, "federal.source_documents.f1040.page_2.field_29", type="money", blank="zero")
    c = field(context, "federal.source_documents.f1040.page_2.field_30", type="money", blank="zero")
    return value(a + b + c, evidence=[embedded("Add lines 25a through 25c")])

@field_rule(
    target="federal.source_documents.f1040.page_2.field_32",
    type="money",
    mode="user_entry",
)
def estimated_tax_payments_line_26(context):
    val = fact(
        context,
        "estimated_tax_payments_and_amount_applied_from_prior_year",
        type="money",
        label="2025 estimated tax payments and amount applied from 2024 return",
    )
    return value(val, evidence=[embedded("2025 estimated tax payments and amount applied from 2024 return")])

@field_rule(
    target="federal.source_documents.f1040.page_2.field_33",
    type="text",
    mode="user_entry",
)
def former_spouse_ssn_estimated_tax_payments_line_26(context):
    val = fact(
        context,
        "former_spouse_ssn_estimated_tax_payments",
        type="text",
        label="If you made estimated tax payments with your former spouse in 2025, enter their SSN (see instructions):",
    )
    return value(val, evidence=[embedded("enter their SSN (see instructions):")])

@field_rule(target="federal.source_documents.f1040.page_2.field_34", type="money", mode="calculated",
            provides="earned_income_credit")
def earned_income_credit_line_27a(context):
    form_cite = embedded("Earned income credit (EIC)")
    flow = instruction("federal.source_documents.i1040gi.section_0072", "Follow the steps in the following flowchart.")
    stop = instruction("federal.source_documents.i1040gi.section_0072", "You can’t take the credit.")
    t3 = instruction("federal.source_documents.i1040gi.section_0072", "than $61,555 ($68,675 if married filing jointly)?")
    t2 = instruction("federal.source_documents.i1040gi.section_0072", "$57,310 ($64,430 if married filing jointly)?")
    t1 = instruction("federal.source_documents.i1040gi.section_0072", "$50,434 ($57,554 if married filing jointly)?")
    t0 = instruction("federal.source_documents.i1040gi.section_0072", "$19,104 ($26,214 if married filing jointly)?")
    c3 = instruction("federal.source_documents.i1040gi.section_0072", "3 or more children who have valid SSNs")
    c2 = instruction("federal.source_documents.i1040gi.section_0072", "2 children who have valid SSNs lived with you")
    inv_cite = instruction("federal.source_documents.i1040gi.section_0072", "Is your investment income more than $11,950?")
    f4797_cite = instruction(
        "federal.source_documents.i1040gi.section_0072",
        "you must use\nWorksheet 1 in Pub. 596 to see if you can take the EIC.",
    )
    married_cite = instruction(
        "federal.source_documents.i1040gi.section_0072",
        "Are you a married taxpayer whose filing status is married\nfiling separately or head of household?",
    )
    church_cite = instruction("federal.source_documents.i1040gi.section_0072", "church employee income of $108.28")
    clergy_cite = instruction(
        "federal.source_documents.i1040gi.section_0072",
        "Subtract that amount from the amount on Form 1040 or\n1040-SR, line 1z.",
    )
    ei_cite = instruction("federal.source_documents.i1040gi.section_0072", "Add lines 3 and 4.")
    table_cite = instruction(
        "federal.source_documents.i1040gi.section_0075",
        "Use this column if your filing status is married filing separately and you qualify to claim the EIC.",
    )
    wa_small0 = instruction("federal.source_documents.i1040gi.section_0073", "$10,620 ($17,730 if married ﬁling jointly)?")
    wa_small1 = instruction("federal.source_documents.i1040gi.section_0073", "$23,350 ($30,470 if married ﬁling jointly)?")
    wa_6 = instruction(
        "federal.source_documents.i1040gi.section_0073",
        "Look at the amounts on lines 5 and 2.\nThen, enter the smaller amount on line 6.",
    )
    wb_small0 = instruction("federal.source_documents.i1040gi.section_0074", "$10,620 ($17,730 if married ﬁling jointly)?")
    wb_small1 = instruction("federal.source_documents.i1040gi.section_0074", "$23,350 ($30,470 if married ﬁling jointly)?")
    wb_1c = instruction("federal.source_documents.i1040gi.section_0074", "Combine lines 1a and 1b.")
    wb_1e = instruction("federal.source_documents.i1040gi.section_0074", "Subtract line 1d from line 1c.")
    wb_2c = instruction("federal.source_documents.i1040gi.section_0074", "Combine lines 2a and 2b.")
    wb_4b = instruction(
        "federal.source_documents.i1040gi.section_0074",
        "Combine lines 1e, 2c, 3, and 4a. This is your total earned income.",
    )
    wb_11 = instruction(
        "federal.source_documents.i1040gi.section_0074",
        "Look at the amounts on lines 10 and 7.\nThen, enter the smaller amount on line 11.",
    )

    if field(context, "federal.source_documents.f1040.page_2.field_36", type="boolean"):
        return no_value(evidence=[form_cite, flow])

    agi = field(context, "federal.source_documents.f1040.page_2.field_1", type="money")
    if agi is None:
        return no_value(evidence=[form_cite, flow])

    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
        },
    )
    mfj = status == "married_filing_jointly"
    if mfj:
        fkey = "married_filing_jointly"
    else:
        fkey = "single_head_of_household_or_qualifying_surviving_spouse"

    has_child = fact(
        context,
        "eic_has_qualifying_child",
        type="boolean",
        label="Do you have a qualifying child for the EIC?",
        description="At least one child who meets the conditions to be your qualifying child for the earned income credit (Step 3).",
    )
    count = whole_number(0)
    if has_child:
        cnt = fact(
            context,
            "eic_qualifying_children_with_valid_ssn_count",
            type="whole_number",
            label="Number of EIC qualifying children with valid SSNs",
            description="Count only qualifying children who have SSNs valid for EIC purposes, issued by the return due date.",
        )
        if cnt is not None:
            count = cnt
    if count >= 3:
        n = whole_number(3)
    else:
        n = count

    if n == 0:
        if mfj:
            limit = dollars(26214)
        else:
            limit = dollars(19104)
    elif n == 1:
        if mfj:
            limit = dollars(57554)
        else:
            limit = dollars(50434)
    elif n == 2:
        if mfj:
            limit = dollars(64430)
        else:
            limit = dollars(57310)
    else:
        if mfj:
            limit = dollars(68675)
        else:
            limit = dollars(61555)
    thr = [t0, t1, t2, t3, c2, c3]

    # Step 1
    if not (agi < limit):
        return no_value(evidence=[form_cite, flow, stop, t0, t1, t2, t3, c2, c3])
    valid_ssn = fact(
        context,
        "eic_valid_ssn_taxpayer_and_spouse",
        type="boolean",
        label="Do you (and your spouse if filing jointly) have an SSN valid for the EIC?",
        description="Issued on or before the due date of your 2025 return (including extensions) and valid for EIC purposes.",
    )
    if not valid_ssn:
        return no_value(evidence=[form_cite, flow, stop])
    files_2555 = fact(
        context,
        "eic_filing_form_2555",
        type="boolean",
        label="Are you filing Form 2555 (foreign earned income)?",
    )
    if files_2555:
        return no_value(evidence=[form_cite, flow, stop])
    nra = fact(
        context,
        "eic_nonresident_alien_any_part_of_year",
        type="boolean",
        label="Were you or your spouse a nonresident alien for any part of 2025?",
    )
    if nra and not field(context, "federal.source_documents.f1040.page_1.field_42", type="boolean"):
        return no_value(evidence=[form_cite, flow, stop])

    # Step 2
    l2a = field(context, "federal.source_documents.f1040.page_1.field_99", type="money", blank="zero")
    l2b = field(context, "federal.source_documents.f1040.page_1.field_100", type="money", blank="zero")
    l3b = field(context, "federal.source_documents.f1040.page_1.field_102", type="money", blank="zero")
    l7a = field(context, "federal.source_documents.f1040.page_1.field_121", type="money", blank="zero")
    investment = l2a + l2b + l3b + max(dollars(0), l7a)
    needs_pub596 = False
    if investment > dollars(11950):
        f4797 = fact(
            context,
            "eic_line_7a_includes_form_4797_amount",
            type="boolean",
            label="Does Form 1040 line 7a include an amount from Form 4797?",
        )
        if not f4797:
            return no_value(evidence=[form_cite, flow, inv_cite, stop])
        needs_pub596 = True
    else:
        special = fact(
            context,
            "eic_schedule_e_rental_8814_or_passive_income",
            type="boolean",
            label="Schedule E, personal property rental, Form 8814, or passive activity income?",
            description="Are you filing Schedule E, reporting income from renting personal property not used in a business, filing Form 8814, or reporting passive activity income or loss?",
        )
        if special:
            needs_pub596 = True
    if needs_pub596:
        ok596 = fact(
            context,
            "eic_pub_596_worksheet_1_allows_credit",
            type="boolean",
            label="Does Worksheet 1 in Pub. 596 show you can take the EIC?",
            description="Result of Worksheet 1 in Publication 596 (external publication).",
        )
        if not ok596:
            return no_value(evidence=[form_cite, flow, inv_cite, f4797_cite, stop])

    # Steps 3 and 4
    if n > 0:
        if not mfj:
            married = status == "married_filing_separately"
            if status == "head_of_household":
                married = fact(context, "taxpayer_is_married", type="boolean", label="Are you married?")
            if married and not field(context, "federal.source_documents.f1040.page_1.field_87", type="boolean"):
                return no_value(evidence=[form_cite, flow, married_cite, stop])
            could_qc = fact(
                context,
                "eic_taxpayer_could_be_qualifying_child_of_another",
                type="boolean",
                label="Could you be a qualifying child of another person for 2025?",
            )
            if could_qc:
                return no_value(evidence=[form_cite, flow, stop])
    else:
        if status == "married_filing_separately":
            return no_value(evidence=[form_cite, flow, married_cite, stop])
        if status == "head_of_household":
            married = fact(context, "taxpayer_is_married", type="boolean", label="Are you married?")
            if married:
                return no_value(evidence=[form_cite, flow, married_cite, stop])
        age_ok = fact(
            context,
            "eic_taxpayer_or_spouse_age_25_to_64",
            type="boolean",
            label="Were you (or your spouse if filing jointly) at least 25 but under 65 at the end of 2025?",
        )
        if not age_ok:
            return no_value(evidence=[form_cite, flow, stop])
        if not field(context, "federal.source_documents.f1040.page_1.field_32", type="boolean"):
            return no_value(evidence=[form_cite, flow, stop])
        could_qc = fact(
            context,
            "eic_taxpayer_could_be_qualifying_child_of_another",
            type="boolean",
            label="Could you be a qualifying child of another person for 2025?",
        )
        if could_qc:
            return no_value(evidence=[form_cite, flow, stop])
        if field(context, "federal.source_documents.f1040.page_2.field_2", type="boolean"):
            return no_value(evidence=[form_cite, flow, stop])
        if mfj:
            if field(context, "federal.source_documents.f1040.page_2.field_3", type="boolean"):
                return no_value(evidence=[form_cite, flow, stop])
            spouse_could_qc = fact(
                context,
                "eic_spouse_could_be_qualifying_child_of_another",
                type="boolean",
                label="Could your spouse be a qualifying child of another person for 2025?",
            )
            if spouse_could_qc:
                return no_value(evidence=[form_cite, flow, stop])

    # Step 5
    line_1 = field(context, "federal.source_documents.f1040.page_1.field_98", type="money", blank="zero")
    clergy = field(context, "federal.source_documents.f1040.page_2.field_35", type="boolean")
    if clergy:
        clergy_amt = fact(
            context,
            "eic_clergy_line_1z_amount_on_schedule_se_line_2",
            type="money",
            label="Amount of line 1z also reported on Schedule SE, line 2",
        )
        if clergy_amt is not None:
            line_1 = line_1 - clergy_amt
    church = fact(
        context,
        "church_employee_income",
        type="money",
        label="Church employee income from Form W-2",
    )
    if church is None:
        church = dollars(0)
    church_filer = church >= dollars(108.28)
    if church_filer:
        line_1 = line_1 - church
    medicaid = fact(
        context,
        "nontaxable_medicaid_waiver_payments",
        type="money",
        label="Nontaxable Medicaid waiver payments excluded on Schedule 1, line 8s",
    )
    if medicaid is not None and medicaid > dollars(0):
        include_medicaid = election(
            context,
            "eic_include_medicaid_waiver_in_earned_income",
            label="Include nontaxable Medicaid waiver payments in earned income for the EIC?",
        )
        if include_medicaid:
            medicaid = dollars(0)
    else:
        medicaid = dollars(0)
    combat = field(context, "federal.source_documents.f1040.page_1.field_97", type="money", blank="zero")
    earned = line_1 - medicaid + combat

    statutory = fact(
        context,
        "statutory_employee",
        type="boolean",
        label="Statutory employee income reported on Schedule C",
    )
    se_tax = semantic_value(context, "self_employment_tax", type="money")
    sched_c_val = semantic_value(context, "net_profit_or_loss", type="money")
    sched_f_val = semantic_value(context, "net_farm_profit_or_loss", type="money")
    has_se_schedule = se_tax is not None or sched_c_val is not None or sched_f_val is not None
    if has_se_schedule or clergy or church_filer or statutory:
        use_b = True
    else:
        self_emp = fact(
            context,
            "eic_self_employed_during_year",
            type="boolean",
            label="Were you self-employed at any time in 2025?",
        )
        use_b = bool(self_emp)

    if not use_b:
        if not (earned < limit):
            return no_value(evidence=[form_cite, flow, stop, ei_cite, t0, t1, t2, t3, c2, c3])
        line_2 = lookup(context, "federal.form1040.eic_table", keys=[earned, fkey, n], type="money", column="credit")
        if line_2 is None or line_2 <= dollars(0):
            return no_value(evidence=[form_cite, table_cite, stop])
        if agi == earned:
            return value(line_2, evidence=[form_cite, flow, ei_cite, table_cite, t0, t1, t2, t3, c2, c3, clergy_cite, church_cite])
        if n == 0:
            if mfj:
                small = dollars(17730)
            else:
                small = dollars(10620)
        else:
            if mfj:
                small = dollars(30470)
            else:
                small = dollars(23350)
        if agi < small:
            return value(line_2, evidence=[form_cite, flow, ei_cite, table_cite, wa_small0, wa_small1, t0, t1, t2, t3, c2, c3])
        line_5 = lookup(context, "federal.form1040.eic_table", keys=[agi, fkey, n], type="money", column="credit")
        if line_5 is None:
            line_5 = dollars(0)
        return value(
            min(line_5, line_2),
            evidence=[form_cite, flow, ei_cite, table_cite, wa_small0, wa_small1, wa_6, t0, t1, t2, t3, c2, c3, clergy_cite, church_cite],
        )

    # Worksheet B
    l1e = dollars(0)
    l2c = dollars(0)
    l3 = dollars(0)
    if se_tax is not None and se_tax > dollars(0):
        l1a = semantic_value(context, "net_earnings_from_self_employment_before_adjustments", type="money", blank="zero")
        l4b_se = semantic_value(context, "self_employment_income_optional_methods_total", type="money", blank="zero")
        l1c = l1a + l4b_se + (church if church_filer else dollars(0))
        l1d = semantic_value(context, "deductible_part_of_self_employment_tax", type="money", blank="zero")
        l1e = l1c - l1d
    else:
        farm = sched_f_val if sched_f_val is not None else dollars(0)
        if statutory:
            sched_c = dollars(0)
        else:
            sched_c = sched_c_val if sched_c_val is not None else dollars(0)
        l2c = farm + sched_c
    if statutory:
        stat = fact(
            context,
            "gross_receipts_or_sales",
            type="money",
            label="Schedule C line 1 gross receipts (statutory employee)",
        )
        if stat is not None:
            l3 = stat
    line_4b = l1e + l2c + l3 + earned
    if line_4b <= dollars(0):
        return no_value(evidence=[form_cite, wb_4b, stop])
    if not (line_4b < limit):
        return no_value(evidence=[form_cite, wb_4b, stop, t0, t1, t2, t3, c2, c3])
    line_6 = line_4b
    line_7 = lookup(context, "federal.form1040.eic_table", keys=[line_6, fkey, n], type="money", column="credit")
    if line_7 is None or line_7 <= dollars(0):
        return no_value(evidence=[form_cite, table_cite, stop])
    if agi == line_6:
        return value(line_7, evidence=[form_cite, flow, wb_1c, wb_1e, wb_2c, wb_4b, table_cite, t0, t1, t2, t3, c2, c3, church_cite])
    if n == 0:
        if mfj:
            small = dollars(17730)
        else:
            small = dollars(10620)
    else:
        if mfj:
            small = dollars(30470)
        else:
            small = dollars(23350)
    if agi < small:
        return value(line_7, evidence=[form_cite, flow, wb_4b, table_cite, wb_small0, wb_small1, t0, t1, t2, t3, c2, c3])
    line_10 = lookup(context, "federal.form1040.eic_table", keys=[agi, fkey, n], type="money", column="credit")
    if line_10 is None:
        line_10 = dollars(0)
    return value(
        min(line_10, line_7),
        evidence=[form_cite, flow, wb_1c, wb_1e, wb_2c, wb_4b, table_cite, wb_small0, wb_small1, wb_11,
                  t0, t1, t2, t3, c2, c3, clergy_cite, church_cite],
    )


@field_rule(target="federal.source_documents.f1040.page_2.field_35", type="boolean", mode="user_entry")
def clergy_filing_schedule_se_box_27b(context):
    val = fact(
        context,
        "clergy_filing_schedule_se_indicator",
        type="boolean",
        label="Clergy filing Schedule SE",
        description="Check if you are a minister, member of a religious order without a vow of poverty, or Christian Science practitioner filing Schedule SE, and Schedule SE line 2 includes an amount also reported on line 1z.",
    )
    return value(
        val,
        evidence=[
            embedded("Clergy filing Schedule SE (see instructions)"),
            instruction(
                "federal.source_documents.i1040gi.section_0072",
                "Check the box on line 27b if you are (1) a minister, member of a\nreligious order who has not taken a vow of poverty, or a Christi-\nan Science practitioner; and (2) filing Schedule SE",
            ),
        ],
    )


@field_rule(target="federal.source_documents.f1040.page_2.field_36", type="boolean", mode="user_entry")
def elect_not_to_claim_eic_box_27c(context):
    val = fact(
        context,
        "elect_not_to_claim_eic_indicator",
        type="boolean",
        label="Do not claim the earned income credit",
        description="Check if you do not want to claim the EIC, or if the line 27a instructions told you to check this box.",
    )
    return value(
        val,
        evidence=[
            embedded("If you do not want to claim the EIC, check here"),
            instruction(
                "federal.source_documents.i1040gi.section_0072",
                "Check the box on line 27c if you do not want to claim the\nearned income credit",
            ),
        ],
    )

@field_rule(target="federal.source_documents.f1040.page_2.field_37", type="boolean", mode="user_entry")
def elect_not_to_claim_actc_box(context):
    val = fact(
        context,
        "elect_not_to_claim_actc_indicator",
        type="boolean",
        label="Do not claim the additional child tax credit (ACTC)",
        description="Check if you do not want to claim the additional child tax credit.",
    )
    return value(
        val,
        evidence=[
            embedded("to claim the ACTC, check here"),
            instruction(
                "federal.source_documents.i1040gi.section_0076",
                "If you do not want to claim the addi-\ntional child tax credit, check the box on\nline 28.",
            ),
        ],
    )


@field_rule(target="federal.source_documents.f1040.page_2.field_38", type="money", mode="copied")
def additional_child_tax_credit_line_28(context):
    form_cite = embedded("Additional child tax credit (ACTC) from Schedule 8812.")
    calc_cite = instruction(
        "federal.source_documents.i1040gi.section_0076",
        "See Schedule 8812 and its instruc-\ntions for information on figuring and\nclaiming any additional child tax credit\nthat you may qualify to claim.",
    )
    optout_cite = instruction(
        "federal.source_documents.i1040gi.section_0076",
        "If you do not want to claim the addi-\ntional child tax credit, check the box on\nline 28.",
    )
    opted_out = field(context, "federal.source_documents.f1040.page_2.field_37", type="boolean")
    if opted_out:
        return no_value(evidence=[form_cite, optout_cite])
    val = semantic_value(context, "additional_child_tax_credit", type="money")
    if val is None:
        return no_value(evidence=[form_cite, calc_cite])
    return value(val, evidence=[form_cite, calc_cite])


@field_rule(target="federal.source_documents.f1040.page_2.field_39", type="money", mode="copied")
def american_opportunity_credit_line_29(context):
    form_cite = embedded("American opportunity credit from Form 8863, line 8")
    src = instruction(
        "federal.source_documents.i1040gi.section_0077",
        "enter on line 29 the\namount, if any, from Form 8863, line 8.",
    )
    val = semantic_value(context, "refundable_american_opportunity_credit", type="money")
    if val is None:
        return no_value(evidence=[form_cite, src])
    return value(val, evidence=[form_cite, src])


@field_rule(target="federal.source_documents.f1040.page_2.field_40", type="money", mode="user_entry")
def refundable_adoption_credit_line_30(context):
    val = fact(
        context,
        "refundable_adoption_credit",
        type="money",
        label="Refundable adoption credit from Form 8839, line 13",
        description="Amount from Form 8839, line 13 (external form).",
    )
    return value(
        val,
        evidence=[
            embedded("Refundable adoption credit from Form 8839, line 13"),
            instruction(
                "federal.source_documents.i1040gi.section_0078",
                "enter on line 30 the amount from\nForm 8839, line 13.",
            ),
        ],
    )


@field_rule(target="federal.source_documents.f1040.page_2.field_41", type="money", mode="copied")
def schedule_3_line_15_line_31(context):
    form_cite = embedded("Amount from Schedule 3, line 15")
    val = semantic_value(context, "other_payments_and_refundable_credits", type="money")
    if val is None:
        return no_value(evidence=[form_cite])
    return value(val, evidence=[form_cite])

@field_rule(
    target="federal.source_documents.f1040.page_2.field_42",
    type="money",
    mode="calculated",
    provides="total_other_payments_and_refundable_credits",
)
def total_other_payments_and_refundable_credits_line_32(context):
    line_27a = field(context, "federal.source_documents.f1040.page_2.field_34", type="money", blank="zero")
    line_28 = field(context, "federal.source_documents.f1040.page_2.field_38", type="money", blank="zero")
    line_29 = field(context, "federal.source_documents.f1040.page_2.field_39", type="money", blank="zero")
    line_30 = field(context, "federal.source_documents.f1040.page_2.field_40", type="money", blank="zero")
    line_31 = field(context, "federal.source_documents.f1040.page_2.field_41", type="money", blank="zero")
    total = line_27a + line_28 + line_29 + line_30 + line_31
    return value(
        total,
        evidence=[
            embedded("Add lines 27a, 28, 29, 30, and 31. These are your total other payments and refundable credits")
        ],
    )

@field_rule(
    target="federal.source_documents.f1040.page_2.field_43",
    type="money",
    mode="calculated",
    provides="total_payments",
)
def total_payments_line_33(context):
    line_25d = field(context, "federal.source_documents.f1040.page_2.field_31", type="money", blank="zero")
    line_26 = field(context, "federal.source_documents.f1040.page_2.field_32", type="money", blank="zero")
    line_32 = field(context, "federal.source_documents.f1040.page_2.field_42", type="money", blank="zero")
    total = line_25d + line_26 + line_32
    return value(
        total,
        evidence=[
            embedded("Add lines 25d, 26, and 32. These are your total payments")
        ],
    )

@field_rule(
    target="federal.source_documents.f1040.page_2.field_44",
    type="money",
    mode="calculated",
    provides="overpaid_amount",
)
def overpaid_amount_line_34(context):
    line_24 = field(context, "federal.source_documents.f1040.page_2.field_27", type="money")
    line_33 = field(context, "federal.source_documents.f1040.page_2.field_43", type="money")
    source = embedded("If line 33 is more than line 24, subtract line 24 from line 33. This is the amount you overpaid")
    if line_24 is None or line_33 is None:
        return no_value(evidence=[source])
    if line_33 > line_24:
        return value(line_33 - line_24, evidence=[source])
    return no_value(evidence=[source])

@field_rule(
    target="federal.source_documents.f1040.page_2.field_45",
    type="boolean",
    mode="user_entry",
)
def form_8888_attached_box(context):
    val = fact(
        context,
        "form_8888_attached_indicator",
        type="boolean",
        label="Amount of line 34 you want refunded to you. If Form 8888 is attached, check here",
    )
    return value(
        val,
        evidence=[
            embedded("Amount of line 34 you want refunded to you. If Form 8888 is attached, check here")
        ],
    )

@field_rule(
    target="federal.source_documents.f1040.page_2.field_46",
    type="money",
    mode="calculated",
    provides="refund_amount",
)
def refund_amount_line_35a(context):
    ev = embedded("Amount of line 34 you want refunded to you.")
    line_34 = field(context, "federal.source_documents.f1040.page_2.field_44", type="money")
    if line_34 is None or line_34 <= dollars(0):
        return no_value(evidence=[ev])
    line_36 = field(context, "federal.source_documents.f1040.page_2.field_51", type="money", blank="zero")
    line_38 = field(context, "federal.source_documents.f1040.page_2.field_53", type="money", blank="zero")
    if line_38 > line_34:
        return value(dollars(0), evidence=[ev])
    return value(max(dollars(0), line_34 - line_36 - line_38), evidence=[ev])

@field_rule(
    target="federal.source_documents.f1040.page_2.field_47",
    type="text",
    mode="user_entry",
)
def direct_deposit_routing_number(context):
    val = fact(
        context,
        "direct_deposit_routing_number",
        type="text",
        label="Routing number",
    )
    return value(val, evidence=[embedded("Routing number")])

@field_rule(
    target="federal.source_documents.f1040.page_2.field_48",
    type="choice",
    mode="choice",
)
def direct_deposit_account_type_checking(context):
    line_35a = field(context, "federal.source_documents.f1040.page_2.field_46", type="money")
    if line_35a is None or line_35a <= dollars(0):
        return no_value(evidence=[embedded("Checking")])
    val = choice(
        context,
        "direct_deposit_account_type",
        label="Account type",
        options={
            "checking": "Checking",
            "savings": "Savings",
        },
    )
    if val == 'checking':
        return value('checking', evidence=[embedded("Checking")])
    return no_value(evidence=[embedded("Checking")])

@field_rule(
    target="federal.source_documents.f1040.page_2.field_49",
    type="choice",
    mode="choice",
)
def direct_deposit_account_type_savings(context):
    line_35a = field(context, "federal.source_documents.f1040.page_2.field_46", type="money")
    if line_35a is None or line_35a <= dollars(0):
        return no_value(evidence=[embedded("Savings")])
    val = choice(
        context,
        "direct_deposit_account_type",
        label="Account type",
        options={
            "checking": "Checking",
            "savings": "Savings",
        },
    )
    if val == 'savings':
        return value('savings', evidence=[embedded("Savings")])
    return no_value(evidence=[embedded("Savings")])

@field_rule(
    target="federal.source_documents.f1040.page_2.field_50",
    type="text",
    mode="user_entry",
)
def direct_deposit_account_number(context):
    val = fact(
        context,
        "direct_deposit_account_number",
        type="text",
        label="Account number",
    )
    return value(val, evidence=[embedded("Account number")])

@field_rule(
    target="federal.source_documents.f1040.page_2.field_51",
    type="money",
    mode="user_entry",
)
def amount_applied_to_estimated_tax_line_36(context):
    val = fact(
        context,
        "amount_applied_to_estimated_tax",
        type="money",
        label="Amount of line 34 you want applied to your 2026 estimated tax",
    )
    if val is None:
        return no_value(evidence=[embedded("Amount of line 34 you want applied to your 2026 estimated tax")])
    line_34 = field(context, "federal.source_documents.f1040.page_2.field_44", type="money", blank="zero")
    line_38 = field(context, "federal.source_documents.f1040.page_2.field_53", type="money", blank="zero")
    if line_38 > line_34:
        return value(dollars(0), evidence=[embedded("Amount of line 34 you want applied to your 2026 estimated tax")])
    return value(min(max(dollars(0), val), line_34 - line_38), evidence=[embedded("Amount of line 34 you want applied to your 2026 estimated tax")])

@field_rule(
    target="federal.source_documents.f1040.page_2.field_52",
    type="money",
    mode="calculated",
    provides="amount_you_owe",
)
def amount_you_owe_line_37(context):
    line_24 = field(context, "federal.source_documents.f1040.page_2.field_27", type="money")
    line_33 = field(context, "federal.source_documents.f1040.page_2.field_43", type="money")
    source_field = embedded("Subtract line 33 from line 24. This is the amount you owe.")
    if line_24 is None or line_33 is None:
        return no_value(evidence=[source_field])

    line_38 = field(context, "federal.source_documents.f1040.page_2.field_53", type="money", blank="zero")
    source_penalty = instruction(
        "federal.source_documents.i1040gi.section_0080",
        "Include any estimated tax penalty from\nline 38 in the amount you enter on\nline 37.",
    )

    if line_24 > line_33:
        total_owed = (line_24 - line_33) + line_38
        return value(total_owed, evidence=[source_field, source_penalty])

    line_34 = field(context, "federal.source_documents.f1040.page_2.field_44", type="money", blank="zero")
    source_penalty_overpayment = instruction(
        "federal.source_documents.i1040gi.section_0080",
        "If the penalty is more than the over-\npayment on line 34, enter -0- on lines\n35a and 36. Then, subtract line 34 from\nline 38 and enter the result on line 37.",
    )
    if line_38 > line_34:
        return value(line_38 - line_34, evidence=[source_field, source_penalty_overpayment])

    return no_value(evidence=[source_field])

@field_rule(
    target="federal.source_documents.f1040.page_2.field_53",
    type="money",
    mode="user_entry",
)
def estimated_tax_penalty_line_38(context):
    val = fact(
        context,
        "estimated_tax_penalty",
        type="money",
        label="Estimated tax penalty (see instructions)",
    )
    return value(val, evidence=[embedded("Estimated tax penalty (see instructions)")])

@field_rule(
    target="federal.source_documents.f1040.page_2.field_54",
    type="choice",
    mode="choice",
)
def third_party_designee_authorization_yes(context):
    val = choice(
        context,
        "third_party_designee_authorization",
        label="Do you want to allow another person to discuss this return with the IRS? See instructions. Yes. Complete below.",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if val == 'yes':
        return value('yes', evidence=[embedded("Yes. Complete below.")])
    return no_value(evidence=[embedded("Yes. Complete below.")])

@field_rule(
    target="federal.source_documents.f1040.page_2.field_55",
    type="choice",
    mode="choice",
)
def third_party_designee_authorization_no(context):
    val = choice(
        context,
        "third_party_designee_authorization",
        label="Do you want to allow another person to discuss this return with the IRS? See instructions. Yes. Complete below.",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if val == 'no':
        return value('no', evidence=[embedded("No")])
    return no_value(evidence=[embedded("No")])

@field_rule(
    target="federal.source_documents.f1040.page_2.field_56",
    type="text",
    mode="user_entry",
)
def third_party_designee_name(context):
    val = fact(
        context,
        "third_party_designee_name",
        type="text",
        label="Designee’s name",
    )
    return value(val, evidence=[embedded("Designee’s")])

@field_rule(
    target="federal.source_documents.f1040.page_2.field_57",
    type="text",
    mode="user_entry",
)
def third_party_designee_phone_number(context):
    val = fact(
        context,
        "third_party_designee_phone_number",
        type="text",
        label="Phone no.",
    )
    return value(val, evidence=[embedded("Phone")])

@field_rule(
    target="federal.source_documents.f1040.page_2.field_58",
    type="text",
    mode="user_entry",
)
def third_party_designee_pin(context):
    val = fact(
        context,
        "third_party_designee_pin",
        type="text",
        label="Personal identification number (PIN)",
    )
    return value(val, evidence=[embedded("number (PIN)")])

@field_rule(
    target="federal.source_documents.f1040.page_2.field_59",
    type="text",
    mode="user_entry",
)
def taxpayer_occupation(context):
    val = fact(
        context,
        "taxpayer_occupation",
        type="text",
        label="Your occupation",
    )
    return value(val, evidence=[embedded("Your occupation")])

@field_rule(
    target="federal.source_documents.f1040.page_2.field_60",
    type="text",
    mode="user_entry",
)
def taxpayer_identity_protection_pin(context):
    val = fact(
        context,
        "taxpayer_identity_protection_pin",
        type="text",
        label="If the IRS sent you an Identity Protection PIN, enter it here",
    )
    return value(val, evidence=[embedded("Protection PIN, enter it here")])

@field_rule(
    target="federal.source_documents.f1040.page_2.field_61",
    type="text",
    mode="user_entry",
)
def spouse_occupation(context):
    val = fact(
        context,
        "spouse_occupation",
        type="text",
        label="Spouse’s occupation",
    )
    return value(val, evidence=[embedded("Spouse’s occupation")])

@field_rule(
    target="federal.source_documents.f1040.page_2.field_62",
    type="text",
    mode="user_entry",
)
def spouse_identity_protection_pin(context):
    val = fact(
        context,
        "spouse_identity_protection_pin",
        type="text",
        label="If the IRS sent your spouse an Identity Protection PIN, enter it here",
    )
    return value(val, evidence=[embedded("Identity Protection PIN, enter it here")])

@field_rule(
    target="federal.source_documents.f1040.page_2.field_63",
    type="text",
    mode="user_entry",
)
def taxpayer_phone_number(context):
    val = fact(
        context,
        "taxpayer_phone_number",
        type="text",
        label="Phone no.",
    )
    return value(val, evidence=[embedded("Phone no.")])

@field_rule(
    target="federal.source_documents.f1040.page_2.field_64",
    type="text",
    mode="user_entry",
)
def taxpayer_email_address(context):
    val = fact(
        context,
        "taxpayer_email_address",
        type="text",
        label="Email address",
    )
    return value(val, evidence=[embedded("Email address")])

@field_rule(
    target="federal.source_documents.f1040.page_2.field_65",
    type="text",
    mode="user_entry",
)
def paid_preparer_name(context):
    val = fact(
        context,
        "paid_preparer_name",
        type="text",
        label="Paid Preparer Use Only: Preparer’s name",
    )
    return value(val, evidence=[embedded("Preparer’s name")])

@field_rule(
    target="federal.source_documents.f1040.page_2.field_66",
    type="text",
    mode="user_entry",
)
def paid_preparer_ptin(context):
    val = fact(
        context,
        "paid_preparer_ptin",
        type="text",
        label="Paid Preparer Use Only: PTIN",
    )
    return value(val, evidence=[embedded("PTIN")])

@field_rule(
    target="federal.source_documents.f1040.page_2.field_67",
    type="boolean",
    mode="user_entry",
)
def paid_preparer_self_employed_box(context):
    val = fact(
        context,
        "paid_preparer_self_employed_indicator",
        type="boolean",
        label="Paid Preparer Use Only: Check if: Self-employed",
    )
    return value(val, evidence=[embedded("Self-employed")])

@field_rule(
    target="federal.source_documents.f1040.page_2.field_68",
    type="text",
    mode="user_entry",
)
def paid_preparer_firm_name(context):
    val = fact(
        context,
        "paid_preparer_firm_name",
        type="text",
        label="Paid Preparer Use Only: Firm’s name",
    )
    return value(val, evidence=[embedded("Firm’s name")])

@field_rule(
    target="federal.source_documents.f1040.page_2.field_69",
    type="text",
    mode="user_entry",
)
def paid_preparer_phone_number(context):
    val = fact(
        context,
        "paid_preparer_phone_number",
        type="text",
        label="Paid Preparer Use Only: Phone no.",
    )
    return value(val, evidence=[embedded("Phone no.")])

@field_rule(
    target="federal.source_documents.f1040.page_2.field_70",
    type="text",
    mode="user_entry",
)
def paid_preparer_firm_address(context):
    val = fact(
        context,
        "paid_preparer_firm_address",
        type="text",
        label="Paid Preparer Use Only: Firm’s address",
    )
    return value(val, evidence=[embedded("Firm’s address")])

@field_rule(
    target="federal.source_documents.f1040.page_2.field_71",
    type="text",
    mode="user_entry",
)
def paid_preparer_firm_ein(context):
    val = fact(
        context,
        "paid_preparer_firm_ein",
        type="text",
        label="Paid Preparer Use Only: Firm’s EIN",
    )
    return value(val, evidence=[embedded("Firm’s EIN")])
