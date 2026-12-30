@field_rule(
    target="federal.source_documents.f1040s.page_1.field_1",
    type="text",
    mode="user_entry"
)
def fiscal_year_begin_month_day(context):
    val = fact(
        context,
        "fiscal_year_begin_month_day",
        type="text",
        label="For the year Jan. 1–Dec. 31, 2025, or other tax year beginning"
    )
    return value(val, evidence=[embedded("For the year Jan. 1–Dec. 31, 2025, or other tax year beginning")])


@field_rule(
    target="federal.source_documents.f1040s.page_1.field_2",
    type="text",
    mode="user_entry"
)
def fiscal_year_end_month_day(context):
    val = fact(
        context,
        "fiscal_year_end_month_day",
        type="text",
        label=", 2025, ending"
    )
    return value(val, evidence=[embedded(", 2025, ending")])


@field_rule(
    target="federal.source_documents.f1040s.page_1.field_3",
    type="text",
    mode="user_entry"
)
def fiscal_year_end_year(context):
    val = fact(
        context,
        "fiscal_year_end_year",
        type="text",
        label=", 20"
    )
    return value(val, evidence=[embedded(", 20")])


@field_rule(
    target="federal.source_documents.f1040s.page_1.field_4",
    type="boolean",
    mode="user_entry"
)
def filed_pursuant_to_section_301_9100_2(context):
    val = fact(
        context,
        "filed_pursuant_to_section_301_9100_2",
        type="boolean",
        label="Filed pursuant to section 301.9100-2"
    )
    return value(val, evidence=[embedded("Filed pursuant to section 301.9100-2")])


@field_rule(
    target="federal.source_documents.f1040s.page_1.field_5",
    type="boolean",
    mode="user_entry"
)
def combat_zone(context):
    val = fact(
        context,
        "combat_zone_indicator",
        type="boolean",
        label="Combat zone"
    )
    return value(val, evidence=[embedded("Combat zone")])

@field_rule(
    target="federal.source_documents.f1040s.page_1.field_6",
    type="text",
    mode="user_entry"
)
def combat_zone_name(context):
    val = fact(
        context,
        "combat_zone_name",
        type="text",
        label="Combat zone"
    )
    return value(val, evidence=[embedded("Combat zone")])


@field_rule(
    target="federal.source_documents.f1040s.page_1.field_7",
    type="boolean",
    mode="user_entry"
)
def is_deceased(context):
    val = fact(
        context,
        "is_deceased",
        type="boolean",
        label="Deceased"
    )
    return value(val, evidence=[embedded("Deceased")])


@field_rule(
    target="federal.source_documents.f1040s.page_1.field_8",
    type="text",
    mode="user_entry"
)
def date_of_death_month_taxpayer(context):
    val = fact(
        context,
        "date_of_death_month.taxpayer",
        type="text",
        label="Deceased MM"
    )
    return value(val, evidence=[embedded("Deceased MM / DD / YYYY")])


@field_rule(
    target="federal.source_documents.f1040s.page_1.field_9",
    type="text",
    mode="user_entry"
)
def date_of_death_day_taxpayer(context):
    val = fact(
        context,
        "date_of_death_day.taxpayer",
        type="text",
        label="Deceased DD"
    )
    return value(val, evidence=[embedded("Deceased MM / DD / YYYY")])


@field_rule(
    target="federal.source_documents.f1040s.page_1.field_10",
    type="text",
    mode="user_entry"
)
def date_of_death_year_taxpayer(context):
    val = fact(
        context,
        "date_of_death_year.taxpayer",
        type="text",
        label="Deceased YYYY"
    )
    return value(val, evidence=[embedded("Deceased MM / DD / YYYY")])

@field_rule(
    target="federal.source_documents.f1040s.page_1.field_11",
    type="text",
    mode="user_entry"
)
def date_of_death_month_spouse(context):
    val = fact(
        context,
        "date_of_death_month.spouse",
        type="text",
        label="Spouse MM"
    )
    return value(val, evidence=[embedded("Spouse MM / DD / YYYY")])


@field_rule(
    target="federal.source_documents.f1040s.page_1.field_12",
    type="text",
    mode="user_entry"
)
def date_of_death_day_spouse(context):
    val = fact(
        context,
        "date_of_death_day.spouse",
        type="text",
        label="Spouse DD"
    )
    return value(val, evidence=[embedded("Spouse MM / DD / YYYY")])


@field_rule(
    target="federal.source_documents.f1040s.page_1.field_13",
    type="text",
    mode="user_entry"
)
def date_of_death_year_spouse(context):
    val = fact(
        context,
        "date_of_death_year.spouse",
        type="text",
        label="Spouse YYYY"
    )
    return value(val, evidence=[embedded("Spouse MM / DD / YYYY")])


@field_rule(
    target="federal.source_documents.f1040s.page_1.field_14",
    type="boolean",
    mode="user_entry"
)
def other_special_condition(context):
    val = fact(
        context,
        "other_special_condition_indicator",
        type="boolean",
        label="Other"
    )
    return value(val, evidence=[embedded("Other")])


@field_rule(
    target="federal.source_documents.f1040s.page_1.field_15",
    type="text",
    mode="user_entry"
)
def other_special_condition_description_condition_1(context):
    val = fact(
        context,
        "other_special_condition_description.condition_1",
        type="text",
        label="Other"
    )
    return value(val, evidence=[embedded("Other")])

@field_rule(
    target="federal.source_documents.f1040s.page_1.field_16",
    type="text",
    mode="user_entry"
)
def other_special_condition_description_condition_2(context):
    val = fact(
        context,
        "other_special_condition_description.condition_2",
        type="text",
        label="Other"
    )
    return value(val, evidence=[embedded("Other")])


@field_rule(
    target="federal.source_documents.f1040s.page_1.field_17",
    type="text",
    mode="user_entry"
)
def other_special_condition_description_condition_3(context):
    val = fact(
        context,
        "other_special_condition_description.condition_3",
        type="text",
        label="Other"
    )
    return value(val, evidence=[embedded("Other")])


@field_rule(
    target="federal.source_documents.f1040s.page_1.field_18",
    type="text",
    mode="user_entry"
)
def taxpayer_first_name_and_middle_initial(context):
    val = fact(
        context,
        "taxpayer_first_name",
        type="text",
        label="Your first name and middle initial"
    )
    return value(val, evidence=[embedded("Your first name and middle initial")])


@field_rule(
    target="federal.source_documents.f1040s.page_1.field_19",
    type="text",
    mode="user_entry"
)
def taxpayer_last_name(context):
    val = fact(
        context,
        "taxpayer_last_name",
        type="text",
        label="Last name"
    )
    return value(val, evidence=[embedded("Last name")])


@field_rule(
    target="federal.source_documents.f1040s.page_1.field_20",
    type="text",
    mode="user_entry"
)
def taxpayer_ssn(context):
    val = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your social security number"
    )
    return value(val, evidence=[embedded("Your social security number")])

@field_rule(
    target="federal.source_documents.f1040s.page_1.field_21",
    type="text",
    mode="user_entry"
)
def spouse_first_name_and_middle_initial(context):
    val = fact(
        context,
        "spouse_first_name_and_middle_initial",
        type="text",
        label="If joint return, spouse’s first name and middle initial"
    )
    return value(val, evidence=[embedded("If joint return, spouse’s first name and middle initial")])


@field_rule(
    target="federal.source_documents.f1040s.page_1.field_22",
    type="text",
    mode="user_entry"
)
def spouse_last_name(context):
    val = fact(
        context,
        "spouse_last_name",
        type="text",
        label="Last name"
    )
    return value(val, evidence=[embedded("Last name")])


@field_rule(
    target="federal.source_documents.f1040s.page_1.field_23",
    type="text",
    mode="user_entry"
)
def spouse_ssn(context):
    val = fact(
        context,
        "spouse_ssn",
        type="text",
        label="Spouse’s social security number"
    )
    return value(val, evidence=[embedded("Spouse’s social security number")])


@field_rule(
    target="federal.source_documents.f1040s.page_1.field_24",
    type="text",
    mode="user_entry"
)
def taxpayer_home_address_street(context):
    val = fact(
        context,
        "taxpayer_home_address_street",
        type="text",
        label="Home address (number and street). If you have a P.O. box, see instructions."
    )
    return value(val, evidence=[embedded("Home address (number and street). If you have a P.O. box, see instructions.")])


@field_rule(
    target="federal.source_documents.f1040s.page_1.field_25",
    type="text",
    mode="user_entry"
)
def taxpayer_home_address_apartment_number(context):
    val = fact(
        context,
        "taxpayer_home_address_apartment_number",
        type="text",
        label="Apt. no."
    )
    return value(val, evidence=[embedded("Apt. no.")])

@field_rule(
    target="federal.source_documents.f1040s.page_1.field_26",
    type="text",
    mode="user_entry"
)
def taxpayer_home_address_city(context):
    val = fact(
        context,
        "taxpayer_home_address_city",
        type="text",
        label="City, town, or post office. If you have a foreign address, also complete spaces below."
    )
    return value(
        val,
        evidence=[embedded("City, town, or post office. If you have a foreign address, also complete spaces below.")]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_1.field_27",
    type="text",
    mode="user_entry"
)
def taxpayer_home_address_state(context):
    val = fact(
        context,
        "taxpayer_home_address_state",
        type="text",
        label="State"
    )
    return value(val, evidence=[embedded("State")])


@field_rule(
    target="federal.source_documents.f1040s.page_1.field_28",
    type="text",
    mode="user_entry"
)
def taxpayer_home_address_zip_code(context):
    val = fact(
        context,
        "taxpayer_home_address_zip_code",
        type="text",
        label="ZIP code"
    )
    return value(val, evidence=[embedded("ZIP code")])


@field_rule(
    target="federal.source_documents.f1040s.page_1.field_29",
    type="text",
    mode="user_entry"
)
def taxpayer_foreign_address_country(context):
    val = fact(
        context,
        "taxpayer_foreign_address_country",
        type="text",
        label="Foreign country name"
    )
    return value(val, evidence=[embedded("Foreign country name")])


@field_rule(
    target="federal.source_documents.f1040s.page_1.field_30",
    type="text",
    mode="user_entry"
)
def taxpayer_foreign_address_province_state_county(context):
    val = fact(
        context,
        "taxpayer_foreign_address_province_state_county",
        type="text",
        label="Foreign province/state/county"
    )
    return value(val, evidence=[embedded("Foreign province/state/county")])

@field_rule(
    target="federal.source_documents.f1040s.page_1.field_31",
    type="text",
    mode="user_entry"
)
def taxpayer_foreign_address_postal_code(context):
    val = fact(
        context,
        "taxpayer_foreign_address_postal_code",
        type="text",
        label="Foreign postal code"
    )
    return value(val, evidence=[embedded("Foreign postal code")])


@field_rule(
    target="federal.source_documents.f1040s.page_1.field_32",
    type="boolean",
    mode="user_entry"
)
def main_home_in_us_more_than_half_of_year(context):
    val = fact(
        context,
        "main_home_in_us_more_than_half_of_year",
        type="boolean",
        label="Check here if your main home, and your spouse’s if filing a joint return, was in the U.S. for more than half of 2025."
    )
    if val is None:
        val = fact(
            context,
            "main_home_in_us_more_than_half_year_indicator",
            type="boolean",
            label="Check here if your main home, and your spouse’s if filing a joint return, was in the U.S. for more than half of 2025.",
        )
    return value(
        val,
        evidence=[
            embedded("Check here if your main home,"),
            instruction(
                "federal.source_documents.i1040gi.section_0023",
                "If your main home, and your spouse’s if\nfiling a joint return, was in the United\nStates for more than half of 2025, check\nthe box."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_1.field_33",
    type="boolean",
    mode="user_entry"
)
def presidential_election_campaign_taxpayer(context):
    val = fact(
        context,
        "presidential_election_campaign_taxpayer",
        type="boolean",
        label="Presidential Election Campaign: Check here if you, or your spouse if filing jointly, want $3 to go to this fund. Checking a box below will not change your tax or refund. You"
    )
    return value(
        val,
        evidence=[
            embedded("You"),
            instruction(
                "federal.source_documents.i1040gi.section_0024",
                "If you want $3 to go to this fund,\ncheck the box."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_1.field_34",
    type="boolean",
    mode="user_entry"
)
def presidential_election_campaign_spouse(context):
    val = fact(
        context,
        "presidential_election_campaign_spouse",
        type="boolean",
        label="Presidential Election Campaign: Check here if you, or your spouse if filing jointly, want $3 to go to this fund. Checking a box below will not change your tax or refund. Spouse"
    )
    return value(
        val,
        evidence=[
            embedded("Spouse"),
            instruction(
                "federal.source_documents.i1040gi.section_0024",
                "If you are filing a joint\nreturn, your spouse can also have $3 go\nto the fund."
            )
        ]
    )

@field_rule(
    target="federal.source_documents.f1040s.page_1.field_35",
    type="choice",
    mode="choice"
)
def filing_status_single(context):
    selected = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
        }
    )
    if selected == 'single':
        return value('single', evidence=[
            embedded("Single"),
            instruction(
                "federal.source_documents.i1040gi.section_0025",
                "You can check the “Single” box in the\nFiling Status section on page 1 of Form\n1040 or 1040-SR if any of the following\nwas true on December 31, 2025."
            )
        ])
    return no_value(evidence=[
            embedded("Single"),
            instruction(
                "federal.source_documents.i1040gi.section_0025",
                "You can check the “Single” box in the\nFiling Status section on page 1 of Form\n1040 or 1040-SR if any of the following\nwas true on December 31, 2025."
            )
        ])


@field_rule(
    target="federal.source_documents.f1040s.page_1.field_36",
    type="choice",
    mode="choice"
)
def filing_status_married_filing_jointly(context):
    selected = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
        }
    )
    if selected == 'married_filing_jointly':
        return value('married_filing_jointly', evidence=[
            embedded("Married filing jointly (even if only one had income)"),
            instruction(
                "federal.source_documents.i1040gi.section_0025",
                "You can check the “Married filing joint-\nly” box in the Filing Status section on\npage 1 of Form 1040 or 1040-SR if any\nof the following apply."
            )
        ])
    return no_value(evidence=[
            embedded("Married filing jointly (even if only one had income)"),
            instruction(
                "federal.source_documents.i1040gi.section_0025",
                "You can check the “Married filing joint-\nly” box in the Filing Status section on\npage 1 of Form 1040 or 1040-SR if any\nof the following apply."
            )
        ])


@field_rule(
    target="federal.source_documents.f1040s.page_1.field_37",
    type="choice",
    mode="choice"
)
def filing_status_married_filing_separately(context):
    selected = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
        }
    )
    if selected == 'married_filing_separately':
        return value('married_filing_separately', evidence=[
            embedded("Married filing separately (MFS). Enter spouse’s"),
            instruction(
                "federal.source_documents.i1040gi.section_0025",
                "Check the “Married filing separately”\nbox in the Filing Status section on\npage 1 of Form 1040 or 1040-SR if you\nare married at the end of 2025 and file a\nseparate return."
            )
        ])
    return no_value(evidence=[
            embedded("Married filing separately (MFS). Enter spouse’s"),
            instruction(
                "federal.source_documents.i1040gi.section_0025",
                "Check the “Married filing separately”\nbox in the Filing Status section on\npage 1 of Form 1040 or 1040-SR if you\nare married at the end of 2025 and file a\nseparate return."
            )
        ])


@field_rule(
    target="federal.source_documents.f1040s.page_1.field_38",
    type="text",
    mode="user_entry"
)
def married_filing_separately_spouse_name(context):
    val = fact(
        context,
        "married_filing_separately_spouse_name",
        type="text",
        label="Married filing separately (MFS). Enter spouse’s SSN above and full name here:"
    )
    return value(
        val,
        evidence=[
            embedded("Married filing separately (MFS). Enter spouse’s"),
            embedded("SSN above and full name here:"),
            instruction(
                "federal.source_documents.i1040gi.section_0025",
                "Enter your spouse’s\nname in the entry space."
            )
        ]
    )

@field_rule(
    target="federal.source_documents.f1040s.page_1.field_39",
    type="choice",
    mode="choice"
)
def filing_status_head_of_household(context):
    selected = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
        }
    )
    if selected == 'head_of_household':
        return value('head_of_household', evidence=[
            embedded("Head of household (HOH)"),
            instruction(
                "federal.source_documents.i1040gi.section_0025",
                "You can check the “Head of household”\nbox in the Filing Status section on\npage 1 of Form 1040 or 1040-SR if you\nare unmarried and provide a home for\ncertain other persons."
            )
        ])
    return no_value(evidence=[
            embedded("Head of household (HOH)"),
            instruction(
                "federal.source_documents.i1040gi.section_0025",
                "You can check the “Head of household”\nbox in the Filing Status section on\npage 1 of Form 1040 or 1040-SR if you\nare unmarried and provide a home for\ncertain other persons."
            )
        ])


@field_rule(
    target="federal.source_documents.f1040s.page_1.field_40",
    type="choice",
    mode="choice"
)
def filing_status_qualifying_surviving_spouse(context):
    selected = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
        }
    )
    if selected == 'qualifying_surviving_spouse':
        return value('qualifying_surviving_spouse', evidence=[
            embedded("Qualifying surviving spouse (QSS)"),
            instruction(
                "federal.source_documents.i1040gi.section_0025",
                "You can check the “Qualifying surviving\nspouse” box in the Filing Status section\non page 1 of Form 1040 or 1040-SR and\nuse joint return tax rates for 2025 if all\nof the following apply."
            )
        ])
    return no_value(evidence=[
            embedded("Qualifying surviving spouse (QSS)"),
            instruction(
                "federal.source_documents.i1040gi.section_0025",
                "You can check the “Qualifying surviving\nspouse” box in the Filing Status section\non page 1 of Form 1040 or 1040-SR and\nuse joint return tax rates for 2025 if all\nof the following apply."
            )
        ])


@field_rule(
    target="federal.source_documents.f1040s.page_1.field_41",
    type="text",
    mode="user_entry"
)
def hoh_or_qss_qualifying_child_name(context):
    val = fact(
        context,
        "hoh_or_qss_qualifying_child_name",
        type="text",
        label="If you checked the HOH or QSS box, enter the child’s name if the qualifying person is a child but not your dependent:"
    )
    return value(
        val,
        evidence=[
            embedded("If you checked the HOH or QSS box,"),
            embedded("enter the child’s name if the qualifying"),
            embedded("person is a child but not your dependent:"),
            instruction(
                "federal.source_documents.i1040gi.section_0025",
                "If the child isn’t claimed as your de-\npendent, enter the child’s name in the\nentry space below qualifying surviving\nspouse."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_1.field_42",
    type="boolean",
    mode="user_entry"
)
def treat_nonresident_alien_spouse_as_us_resident(context):
    val = fact(
        context,
        "treat_nonresident_alien_spouse_as_us_resident_indicator",
        type="boolean",
        label="If treating a nonresident alien or dual-status alien spouse as a U.S. resident for the entire tax year, check the box and enter their name (see instructions and attach statement if required):"
    )
    return value(
        val,
        evidence=[
            embedded("If treating a nonresident alien or dual-status alien spouse as a U.S. resident for the entire tax"),
            embedded("year, check the box and enter their name (see instructions and attach statement if required):"),
            instruction(
                "federal.source_documents.i1040gi.section_0025",
                "If you and your spouse are making ei-\nther of these choices to be treated as\nU.S. residents for 2025, check the box in\nthe Filing Status section and enter the\nname of the nonresident spouse or du-\nal-status spouse(s) (whichever applies to\nyou) in the entry space."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_1.field_43",
    type="text",
    mode="user_entry"
)
def treat_nonresident_alien_spouse_as_us_resident_spouse_name(context):
    val = fact(
        context,
        "treat_nonresident_alien_spouse_as_us_resident_spouse_name",
        type="text",
        label="If treating a nonresident alien or dual-status alien spouse as a U.S. resident for the entire tax year, check the box and enter their name (see instructions and attach statement if required):"
    )
    return value(
        val,
        evidence=[
            embedded("If treating a nonresident alien or dual-status alien spouse as a U.S. resident for the entire tax"),
            embedded("year, check the box and enter their name (see instructions and attach statement if required):"),
            instruction(
                "federal.source_documents.i1040gi.section_0025",
                "If you and your spouse are making ei-\nther of these choices to be treated as\nU.S. residents for 2025, check the box in\nthe Filing Status section and enter the\nname of the nonresident spouse or du-\nal-status spouse(s) (whichever applies to\nyou) in the entry space."
            )
        ]
    )

@field_rule(
    target="federal.source_documents.f1040s.page_1.field_44",
    type="choice",
    mode="choice"
)
def digital_assets_yes(context):
    selected = choice(
        context,
        "digital_assets_indicator",
        label="Digital Assets: At any time during 2025, did you: (a) receive (as a reward, award, or payment for property or services); or (b) sell, exchange, or otherwise dispose of a digital asset (or a financial interest in a digital asset)? (See instructions.) Yes",
        options={
            "no": "No",
            "yes": "Yes",
        }
    )
    if selected == 'yes':
        return value('yes', evidence=[
            embedded("Yes"),
            instruction(
                "federal.source_documents.i1040gi.section_0026",
                "Check the “Yes” box next to the\nquestion on digital assets on page 1 of\nForm 1040 or 1040-SR if at any time\nduring 2025, you (a) received (as a re-\nward, award, or payment for property or\nservices); or (b) sold, exchanged, or oth-\nerwise disposed of a digital asset (or any\nfinancial interest in any digital asset)."
            )
        ])
    return no_value(evidence=[
            embedded("Yes"),
            instruction(
                "federal.source_documents.i1040gi.section_0026",
                "Check the “Yes” box next to the\nquestion on digital assets on page 1 of\nForm 1040 or 1040-SR if at any time\nduring 2025, you (a) received (as a re-\nward, award, or payment for property or\nservices); or (b) sold, exchanged, or oth-\nerwise disposed of a digital asset (or any\nfinancial interest in any digital asset)."
            )
        ])


@field_rule(
    target="federal.source_documents.f1040s.page_1.field_45",
    type="choice",
    mode="choice"
)
def digital_assets_no(context):
    selected = choice(
        context,
        "digital_assets_indicator",
        label="Digital Assets: At any time during 2025, did you: (a) receive (as a reward, award, or payment for property or services); or (b) sell, exchange, or otherwise dispose of a digital asset (or a financial interest in a digital asset)? (See instructions.) No",
        options={
            "no": "No",
            "yes": "Yes",
        }
    )
    if selected == 'no':
        return value('no', evidence=[
            embedded("No"),
            instruction(
                "federal.source_documents.i1040gi.section_0026",
                "You must answer\n“Yes” or “No” by checking the\nappropriate box."
            )
        ])
    return no_value(evidence=[
            embedded("No"),
            instruction(
                "federal.source_documents.i1040gi.section_0026",
                "You must answer\n“Yes” or “No” by checking the\nappropriate box."
            )
        ])


@field_rule(
    target="federal.source_documents.f1040s.page_1.field_46",
    type="boolean",
    mode="user_entry"
)
def more_than_four_dependents(context):
    val = fact(
        context,
        "more_than_four_dependents_indicator",
        type="boolean",
        label="If more than four dependents, see instructions and check here"
    )
    return value(
        val,
        evidence=[
            embedded("If more"),
            instruction(
                "federal.source_documents.i1040gi.section_0028",
                "If you have more than four dependents, check\nthe box under Dependents on page 1 of Form 1040 or 1040-SR\nand include a statement showing the information requested in\nthe Dependents section."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_1.field_47",
    type="text",
    mode="user_entry"
)
def dependent_1_first_name(context):
    val = fact(
        context,
        "dependent_first_name.dependent_1",
        type="text",
        label="Dependents: Dependent 1 (1) First name"
    )
    return value(
        val,
        evidence=[
            embedded("Dependent 1"),
            embedded("(1) First name"),
            instruction(
                "federal.source_documents.i1040gi.section_0028",
                "Complete rows (1)\nthrough (4), (5)(a), and\n(6) of the Dependents\nsection on page 1 of\nForm 1040 or 1040-SR\nfor this child."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_1.field_48",
    type="text",
    mode="user_entry"
)
def dependent_2_first_name(context):
    val = fact(
        context,
        "dependent_first_name.dependent_2",
        type="text",
        label="Dependents: Dependent 2 (1) First name"
    )
    return value(
        val,
        evidence=[
            embedded("Dependent 2"),
            embedded("(1) First name"),
            instruction(
                "federal.source_documents.i1040gi.section_0028",
                "Complete rows (1)\nthrough (4), (5)(a), and\n(6) of the Dependents\nsection on page 1 of\nForm 1040 or 1040-SR\nfor this child."
            )
        ]
    )

@field_rule(
    target="federal.source_documents.f1040s.page_1.field_49",
    type="text",
    mode="user_entry"
)
def dependent_3_first_name(context):
    val = fact(
        context,
        "dependent_first_name.dependent_3",
        type="text",
        label="Dependents: Dependent 3 (1) First name"
    )
    return value(
        val,
        evidence=[
            embedded("(1) First name"),
            instruction(
                "federal.source_documents.i1040gi.section_0028",
                "Complete rows (1)\nthrough (4), (5)(a), and\n(6) of the Dependents\nsection on page 1 of\nForm 1040 or 1040-SR\nfor this child."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_1.field_50",
    type="text",
    mode="user_entry"
)
def dependent_4_first_name(context):
    val = fact(
        context,
        "dependent_first_name.dependent_4",
        type="text",
        label="Dependents: Dependent 4 (1) First name"
    )
    return value(
        val,
        evidence=[
            embedded("(1) First name"),
            instruction(
                "federal.source_documents.i1040gi.section_0028",
                "Complete rows (1)\nthrough (4), (5)(a), and\n(6) of the Dependents\nsection on page 1 of\nForm 1040 or 1040-SR\nfor this child."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_1.field_51",
    type="text",
    mode="user_entry"
)
def dependent_1_last_name(context):
    val = fact(
        context,
        "dependent_last_name.dependent_1",
        type="text",
        label="Dependents: Dependent 1 (2) Last name"
    )
    return value(
        val,
        evidence=[
            embedded("(2) Last name"),
            instruction(
                "federal.source_documents.i1040gi.section_0028",
                "Complete rows (1)\nthrough (4), (5)(a), and\n(6) of the Dependents\nsection on page 1 of\nForm 1040 or 1040-SR\nfor this child."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_1.field_52",
    type="text",
    mode="user_entry"
)
def dependent_2_last_name(context):
    val = fact(
        context,
        "dependent_last_name.dependent_2",
        type="text",
        label="Dependents: Dependent 2 (2) Last name"
    )
    return value(
        val,
        evidence=[
            embedded("(2) Last name"),
            instruction(
                "federal.source_documents.i1040gi.section_0028",
                "Complete rows (1)\nthrough (4), (5)(a), and\n(6) of the Dependents\nsection on page 1 of\nForm 1040 or 1040-SR\nfor this child."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_1.field_53",
    type="text",
    mode="user_entry"
)
def dependent_3_last_name(context):
    val = fact(
        context,
        "dependent_last_name.dependent_3",
        type="text",
        label="Dependents: Dependent 3 (2) Last name"
    )
    return value(
        val,
        evidence=[
            embedded("(2) Last name"),
            instruction(
                "federal.source_documents.i1040gi.section_0028",
                "Complete rows (1)\nthrough (4), (5)(a), and\n(6) of the Dependents\nsection on page 1 of\nForm 1040 or 1040-SR\nfor this child."
            )
        ]
    )

@field_rule(
    target="federal.source_documents.f1040s.page_1.field_54",
    type="text",
    mode="user_entry"
)
def dependent_4_last_name(context):
    val = fact(
        context,
        "dependent_last_name.dependent_4",
        type="text",
        label="Dependents: Dependent 4 (2) Last name"
    )
    return value(
        val,
        evidence=[
            embedded("(2) Last name"),
            instruction(
                "federal.source_documents.i1040gi.section_0028",
                "Complete rows (1)\nthrough (4), (5)(a), and\n(6) of the Dependents\nsection on page 1 of\nForm 1040 or 1040-SR\nfor this child."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_1.field_55",
    type="text",
    mode="user_entry"
)
def dependent_1_ssn(context):
    val = fact(
        context,
        "dependent_ssn.dependent_1",
        type="text",
        label="Dependents: Dependent 1 (3) SSN"
    )
    return value(
        val,
        evidence=[
            embedded("(3) SSN"),
            instruction(
                "federal.source_documents.i1040gi.section_0028",
                "Complete rows (1)\nthrough (4), (5)(a), and\n(6) of the Dependents\nsection on page 1 of\nForm 1040 or 1040-SR\nfor this child."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_1.field_56",
    type="text",
    mode="user_entry"
)
def dependent_2_ssn(context):
    val = fact(
        context,
        "dependent_ssn.dependent_2",
        type="text",
        label="Dependents: Dependent 2 (3) SSN"
    )
    return value(
        val,
        evidence=[
            embedded("(3) SSN"),
            instruction(
                "federal.source_documents.i1040gi.section_0028",
                "Complete rows (1)\nthrough (4), (5)(a), and\n(6) of the Dependents\nsection on page 1 of\nForm 1040 or 1040-SR\nfor this child."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_1.field_57",
    type="text",
    mode="user_entry"
)
def dependent_3_ssn(context):
    val = fact(
        context,
        "dependent_ssn.dependent_3",
        type="text",
        label="Dependents: Dependent 3 (3) SSN"
    )
    return value(
        val,
        evidence=[
            embedded("(3) SSN"),
            instruction(
                "federal.source_documents.i1040gi.section_0028",
                "Complete rows (1)\nthrough (4), (5)(a), and\n(6) of the Dependents\nsection on page 1 of\nForm 1040 or 1040-SR\nfor this child."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_1.field_58",
    type="text",
    mode="user_entry"
)
def dependent_4_ssn(context):
    val = fact(
        context,
        "dependent_ssn.dependent_4",
        type="text",
        label="Dependents: Dependent 4 (3) SSN"
    )
    return value(
        val,
        evidence=[
            embedded("(3) SSN"),
            instruction(
                "federal.source_documents.i1040gi.section_0028",
                "Complete rows (1)\nthrough (4), (5)(a), and\n(6) of the Dependents\nsection on page 1 of\nForm 1040 or 1040-SR\nfor this child."
            )
        ]
    )

@field_rule(
    target="federal.source_documents.f1040s.page_1.field_59",
    type="text",
    mode="user_entry"
)
def dependent_1_relationship(context):
    val = fact(
        context,
        "dependent_relationship.dependent_1",
        type="text",
        label="Dependents: Dependent 1 (4) Relationship"
    )
    return value(
        val,
        evidence=[
            embedded("(4) Relationship"),
            instruction(
                "federal.source_documents.i1040gi.section_0028",
                "Complete rows (1)\nthrough (4), (5)(a), and\n(6) of the Dependents\nsection on page 1 of\nForm 1040 or 1040-SR\nfor this child."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_1.field_60",
    type="text",
    mode="user_entry"
)
def dependent_2_relationship(context):
    val = fact(
        context,
        "dependent_relationship.dependent_2",
        type="text",
        label="Dependents: Dependent 2 (4) Relationship"
    )
    return value(
        val,
        evidence=[
            embedded("(4) Relationship"),
            instruction(
                "federal.source_documents.i1040gi.section_0028",
                "Complete rows (1)\nthrough (4), (5)(a), and\n(6) of the Dependents\nsection on page 1 of\nForm 1040 or 1040-SR\nfor this child."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_1.field_61",
    type="text",
    mode="user_entry"
)
def dependent_3_relationship(context):
    val = fact(
        context,
        "dependent_relationship.dependent_3",
        type="text",
        label="Dependents: Dependent 3 (4) Relationship"
    )
    return value(
        val,
        evidence=[
            embedded("(4) Relationship"),
            instruction(
                "federal.source_documents.i1040gi.section_0028",
                "Complete rows (1)\nthrough (4), (5)(a), and\n(6) of the Dependents\nsection on page 1 of\nForm 1040 or 1040-SR\nfor this child."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_1.field_62",
    type="text",
    mode="user_entry"
)
def dependent_4_relationship(context):
    val = fact(
        context,
        "dependent_relationship.dependent_4",
        type="text",
        label="Dependents: Dependent 4 (4) Relationship"
    )
    return value(
        val,
        evidence=[
            embedded("(4) Relationship"),
            instruction(
                "federal.source_documents.i1040gi.section_0028",
                "Complete rows (1)\nthrough (4), (5)(a), and\n(6) of the Dependents\nsection on page 1 of\nForm 1040 or 1040-SR\nfor this child."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_1.field_63",
    type="boolean",
    mode="user_entry"
)
def dependent_1_lived_with_taxpayer_over_half_year(context):
    val = fact(
        context,
        "dependent_lived_with_taxpayer_over_half_year.dependent_1",
        type="boolean",
        label="Dependents (see instructions) Dependent 1 (5) Check if lived with you more than half of 2025 (a) Yes"
    )
    return value(
        val,
        evidence=[
            embedded("Yes"),
            instruction(
                "federal.source_documents.i1040gi.section_0028",
                "If the child lived\nwith you for more than half of 2025, check the “Yes” box (box (a)) on row (5) of\nthe Dependents section on page 1 of Form 1040 or 1040-SR."
            )
        ]
    )

@field_rule(
    target="federal.source_documents.f1040s.page_1.field_64",
    type="boolean",
    mode="user_entry"
)
def dependent_1_lived_in_us_over_half_year(context):
    val = fact(
        context,
        "dependent_lived_in_us_over_half_year.dependent_1",
        type="boolean",
        label="Dependents (see instructions) Dependent 1 (5) Check if lived with you more than half of 2025 (b) And in the U.S."
    )
    return value(val, evidence=[embedded("And in the U.S.")])


@field_rule(
    target="federal.source_documents.f1040s.page_1.field_65",
    type="boolean",
    mode="user_entry"
)
def dependent_2_lived_with_taxpayer_over_half_year(context):
    val = fact(
        context,
        "dependent_lived_with_taxpayer_over_half_year.dependent_2",
        type="boolean",
        label="Dependents (see instructions) Dependent 2 (5) Check if lived with you more than half of 2025 (a) Yes"
    )
    return value(
        val,
        evidence=[
            embedded("Yes"),
            instruction(
                "federal.source_documents.i1040gi.section_0028",
                "If the child lived\nwith you for more than half of 2025, check the “Yes” box (box (a)) on row (5) of\nthe Dependents section on page 1 of Form 1040 or 1040-SR."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_1.field_66",
    type="boolean",
    mode="user_entry"
)
def dependent_2_lived_in_us_over_half_year(context):
    val = fact(
        context,
        "dependent_lived_in_us_over_half_year.dependent_2",
        type="boolean",
        label="Dependents (see instructions) Dependent 2 (5) Check if lived with you more than half of 2025 (b) And in the U.S."
    )
    return value(val, evidence=[embedded("And in the U.S.")])


@field_rule(
    target="federal.source_documents.f1040s.page_1.field_67",
    type="boolean",
    mode="user_entry"
)
def dependent_3_lived_with_taxpayer_over_half_year(context):
    val = fact(
        context,
        "dependent_lived_with_taxpayer_over_half_year.dependent_3",
        type="boolean",
        label="Dependents (see instructions) Dependent 3 (5) Check if lived with you more than half of 2025 (a) Yes"
    )
    return value(
        val,
        evidence=[
            embedded("Yes"),
            instruction(
                "federal.source_documents.i1040gi.section_0028",
                "If the child lived\nwith you for more than half of 2025, check the “Yes” box (box (a)) on row (5) of\nthe Dependents section on page 1 of Form 1040 or 1040-SR."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_1.field_68",
    type="boolean",
    mode="user_entry"
)
def dependent_3_lived_in_us_over_half_year(context):
    val = fact(
        context,
        "dependent_lived_in_us_over_half_year.dependent_3",
        type="boolean",
        label="Dependents (see instructions) Dependent 3 (5) Check if lived with you more than half of 2025 (b) And in the U.S."
    )
    return value(val, evidence=[embedded("And in the U.S.")])

@field_rule(
    target="federal.source_documents.f1040s.page_1.field_69",
    type="boolean",
    mode="user_entry"
)
def dependent_4_lived_with_taxpayer_over_half_year(context):
    val = fact(
        context,
        "dependent_lived_with_taxpayer_over_half_year.dependent_4",
        type="boolean",
        label="Dependents (see instructions) Dependent 4 (5) Check if lived with you more than half of 2025 (a) Yes"
    )
    return value(
        val,
        evidence=[
            embedded("Yes"),
            instruction(
                "federal.source_documents.i1040gi.section_0028",
                "If the child lived\nwith you for more than half of 2025, check the “Yes” box (box (a)) on row (5) of\nthe Dependents section on page 1 of Form 1040 or 1040-SR."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_1.field_70",
    type="boolean",
    mode="user_entry"
)
def dependent_4_lived_in_us_over_half_year(context):
    val = fact(
        context,
        "dependent_lived_in_us_over_half_year.dependent_4",
        type="boolean",
        label="Dependents (see instructions) Dependent 4 (5) Check if lived with you more than half of 2025 (b) And in the U.S."
    )
    return value(val, evidence=[embedded("And in the U.S.")])


@field_rule(
    target="federal.source_documents.f1040s.page_1.field_71",
    type="boolean",
    mode="user_entry"
)
def dependent_1_is_full_time_student(context):
    val = fact(
        context,
        "dependent_is_full_time_student.dependent_1",
        type="boolean",
        label="Dependents (see instructions) Dependent 1 (6) Check if Full-time student"
    )
    return value(
        val,
        evidence=[
            embedded("Full-time"),
            instruction(
                "federal.source_documents.i1040gi.section_0028",
                "If the child is a full-time student, check\n\nthe “Full-time student” box on row (6) of the Dependents section on page 1 of\n\nForm 1040 or 1040-SR"
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_1.field_72",
    type="boolean",
    mode="user_entry"
)
def dependent_1_is_permanently_and_totally_disabled(context):
    val = fact(
        context,
        "dependent_is_permanently_and_totally_disabled.dependent_1",
        type="boolean",
        label="Dependents (see instructions) Dependent 1 (6) Check if Permanently and totally disabled"
    )
    return value(
        val,
        evidence=[
            embedded("Permanently"),
            instruction(
                "federal.source_documents.i1040gi.section_0028",
                "If the child is\npermanently and totally disabled, check the “Permanently and totally disabled”\n\nbox on row (6) of the Dependents section on page 1 of Form 1040 or 1040-SR."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_1.field_73",
    type="boolean",
    mode="user_entry"
)
def dependent_2_is_full_time_student(context):
    val = fact(
        context,
        "dependent_is_full_time_student.dependent_2",
        type="boolean",
        label="Dependents (see instructions) Dependent 2 (6) Check if Full-time student"
    )
    return value(
        val,
        evidence=[
            embedded("Full-time"),
            instruction(
                "federal.source_documents.i1040gi.section_0028",
                "If the child is a full-time student, check\n\nthe “Full-time student” box on row (6) of the Dependents section on page 1 of\n\nForm 1040 or 1040-SR"
            )
        ]
    )

@field_rule(
    target="federal.source_documents.f1040s.page_1.field_74",
    type="boolean",
    mode="user_entry"
)
def dependent_2_is_permanently_and_totally_disabled(context):
    val = fact(
        context,
        "dependent_is_permanently_and_totally_disabled.dependent_2",
        type="boolean",
        label="Dependents (see instructions) Dependent 2 (6) Check if Permanently and totally disabled"
    )
    return value(
        val,
        evidence=[
            embedded("Permanently"),
            instruction(
                "federal.source_documents.i1040gi.section_0028",
                "If the child is\npermanently and totally disabled, check the “Permanently and totally disabled”\n\nbox on row (6) of the Dependents section on page 1 of Form 1040 or 1040-SR."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_1.field_75",
    type="boolean",
    mode="user_entry"
)
def dependent_3_is_full_time_student(context):
    val = fact(
        context,
        "dependent_is_full_time_student.dependent_3",
        type="boolean",
        label="Dependents (see instructions) Dependent 3 (6) Check if Full-time student"
    )
    return value(
        val,
        evidence=[
            embedded("Full-time"),
            instruction(
                "federal.source_documents.i1040gi.section_0028",
                "If the child is a full-time student, check\n\nthe “Full-time student” box on row (6) of the Dependents section on page 1 of\n\nForm 1040 or 1040-SR"
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_1.field_76",
    type="boolean",
    mode="user_entry"
)
def dependent_3_is_permanently_and_totally_disabled(context):
    val = fact(
        context,
        "dependent_is_permanently_and_totally_disabled.dependent_3",
        type="boolean",
        label="Dependents (see instructions) Dependent 3 (6) Check if Permanently and totally disabled"
    )
    return value(
        val,
        evidence=[
            embedded("Permanently"),
            instruction(
                "federal.source_documents.i1040gi.section_0028",
                "If the child is\npermanently and totally disabled, check the “Permanently and totally disabled”\n\nbox on row (6) of the Dependents section on page 1 of Form 1040 or 1040-SR."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_1.field_77",
    type="boolean",
    mode="user_entry"
)
def dependent_4_is_full_time_student(context):
    val = fact(
        context,
        "dependent_is_full_time_student.dependent_4",
        type="boolean",
        label="Dependents (see instructions) Dependent 4 (6) Check if Full-time student"
    )
    return value(
        val,
        evidence=[
            embedded("Full-time"),
            instruction(
                "federal.source_documents.i1040gi.section_0028",
                "If the child is a full-time student, check\n\nthe “Full-time student” box on row (6) of the Dependents section on page 1 of\n\nForm 1040 or 1040-SR"
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_1.field_78",
    type="boolean",
    mode="user_entry"
)
def dependent_4_is_permanently_and_totally_disabled(context):
    val = fact(
        context,
        "dependent_is_permanently_and_totally_disabled.dependent_4",
        type="boolean",
        label="Dependents (see instructions) Dependent 4 (6) Check if Permanently and totally disabled"
    )
    return value(
        val,
        evidence=[
            embedded("Permanently"),
            instruction(
                "federal.source_documents.i1040gi.section_0028",
                "If the child is\npermanently and totally disabled, check the “Permanently and totally disabled”\n\nbox on row (6) of the Dependents section on page 1 of Form 1040 or 1040-SR."
            )
        ]
    )

@field_rule(
    target="federal.source_documents.f1040s.page_1.field_79",
    type="choice",
    mode="choice"
)
def dependent_1_credit_child_tax_credit(context):
    selected = choice(
        context,
        "dependent_credit.dependent_1",
        label="Dependent 1 credit",
        options={
            "child_tax_credit": "Child tax credit",
            "credit_for_other_dependents": "Credit for other dependents",
        }
    )
    if selected == 'child_tax_credit':
        return value('child_tax_credit', evidence=[
            embedded("Child tax credit"),
            instruction(
                "federal.source_documents.i1040gi.section_0028",
                "Check the\n“Child tax credit” box\non row (7) of the\nDependents section on\npage 1 of Form 1040 or\n1040-SR for this\nperson."
            )
        ])
    return no_value(evidence=[
            embedded("Child tax credit"),
            instruction(
                "federal.source_documents.i1040gi.section_0028",
                "Check the\n“Child tax credit” box\non row (7) of the\nDependents section on\npage 1 of Form 1040 or\n1040-SR for this\nperson."
            )
        ])


@field_rule(
    target="federal.source_documents.f1040s.page_1.field_80",
    type="choice",
    mode="choice"
)
def dependent_1_credit_other_dependents(context):
    selected = choice(
        context,
        "dependent_credit.dependent_1",
        label="Dependent 1 credit",
        options={
            "child_tax_credit": "Child tax credit",
            "credit_for_other_dependents": "Credit for other dependents",
        }
    )
    if selected == 'credit_for_other_dependents':
        return value('credit_for_other_dependents', evidence=[
            embedded("Credit for other dependents"),
            instruction(
                "federal.source_documents.i1040gi.section_0028",
                "Check the “Credit for\nother dependents” box on\nrow (7) of the\nDependents section on\npage 1 of Form 1040 or\n1040-SR for this person."
            )
        ])
    return no_value(evidence=[
            embedded("Credit for other dependents"),
            instruction(
                "federal.source_documents.i1040gi.section_0028",
                "Check the “Credit for\nother dependents” box on\nrow (7) of the\nDependents section on\npage 1 of Form 1040 or\n1040-SR for this person."
            )
        ])


@field_rule(
    target="federal.source_documents.f1040s.page_1.field_81",
    type="choice",
    mode="choice"
)
def dependent_2_credit_child_tax_credit(context):
    selected = choice(
        context,
        "dependent_credit.dependent_2",
        label="Dependent 2 credit",
        options={
            "child_tax_credit": "Child tax credit",
            "credit_for_other_dependents": "Credit for other dependents",
        }
    )
    if selected == 'child_tax_credit':
        return value('child_tax_credit', evidence=[
            embedded("Child tax credit"),
            instruction(
                "federal.source_documents.i1040gi.section_0028",
                "Check the\n“Child tax credit” box\non row (7) of the\nDependents section on\npage 1 of Form 1040 or\n1040-SR for this\nperson."
            )
        ])
    return no_value(evidence=[
            embedded("Child tax credit"),
            instruction(
                "federal.source_documents.i1040gi.section_0028",
                "Check the\n“Child tax credit” box\non row (7) of the\nDependents section on\npage 1 of Form 1040 or\n1040-SR for this\nperson."
            )
        ])


@field_rule(
    target="federal.source_documents.f1040s.page_1.field_82",
    type="choice",
    mode="choice"
)
def dependent_2_credit_other_dependents(context):
    selected = choice(
        context,
        "dependent_credit.dependent_2",
        label="Dependent 2 credit",
        options={
            "child_tax_credit": "Child tax credit",
            "credit_for_other_dependents": "Credit for other dependents",
        }
    )
    if selected == 'credit_for_other_dependents':
        return value('credit_for_other_dependents', evidence=[
            embedded("Credit for other dependents"),
            instruction(
                "federal.source_documents.i1040gi.section_0028",
                "Check the “Credit for\nother dependents” box on\nrow (7) of the\nDependents section on\npage 1 of Form 1040 or\n1040-SR for this person."
            )
        ])
    return no_value(evidence=[
            embedded("Credit for other dependents"),
            instruction(
                "federal.source_documents.i1040gi.section_0028",
                "Check the “Credit for\nother dependents” box on\nrow (7) of the\nDependents section on\npage 1 of Form 1040 or\n1040-SR for this person."
            )
        ])


@field_rule(
    target="federal.source_documents.f1040s.page_1.field_83",
    type="choice",
    mode="choice"
)
def dependent_3_credit_child_tax_credit(context):
    selected = choice(
        context,
        "dependent_credit.dependent_3",
        label="Dependent 3 credit",
        options={
            "child_tax_credit": "Child tax credit",
            "credit_for_other_dependents": "Credit for other dependents",
        }
    )
    if selected == 'child_tax_credit':
        return value('child_tax_credit', evidence=[
            embedded("Child tax credit"),
            instruction(
                "federal.source_documents.i1040gi.section_0028",
                "Check the\n“Child tax credit” box\non row (7) of the\nDependents section on\npage 1 of Form 1040 or\n1040-SR for this\nperson."
            )
        ])
    return no_value(evidence=[
            embedded("Child tax credit"),
            instruction(
                "federal.source_documents.i1040gi.section_0028",
                "Check the\n“Child tax credit” box\non row (7) of the\nDependents section on\npage 1 of Form 1040 or\n1040-SR for this\nperson."
            )
        ])


@field_rule(
    target="federal.source_documents.f1040s.page_1.field_84",
    type="choice",
    mode="choice"
)
def dependent_3_credit_other_dependents(context):
    selected = choice(
        context,
        "dependent_credit.dependent_3",
        label="Dependent 3 credit",
        options={
            "child_tax_credit": "Child tax credit",
            "credit_for_other_dependents": "Credit for other dependents",
        }
    )
    if selected == 'credit_for_other_dependents':
        return value('credit_for_other_dependents', evidence=[
            embedded("Credit for other dependents"),
            instruction(
                "federal.source_documents.i1040gi.section_0028",
                "Check the “Credit for\nother dependents” box on\nrow (7) of the\nDependents section on\npage 1 of Form 1040 or\n1040-SR for this person."
            )
        ])
    return no_value(evidence=[
            embedded("Credit for other dependents"),
            instruction(
                "federal.source_documents.i1040gi.section_0028",
                "Check the “Credit for\nother dependents” box on\nrow (7) of the\nDependents section on\npage 1 of Form 1040 or\n1040-SR for this person."
            )
        ])


@field_rule(
    target="federal.source_documents.f1040s.page_1.field_85",
    type="choice",
    mode="choice"
)
def dependent_4_credit_child_tax_credit(context):
    selected = choice(
        context,
        "dependent_credit.dependent_4",
        label="Dependent 4 credit",
        options={
            "child_tax_credit": "Child tax credit",
            "credit_for_other_dependents": "Credit for other dependents",
        }
    )
    if selected == 'child_tax_credit':
        return value('child_tax_credit', evidence=[
            embedded("Child tax credit"),
            instruction(
                "federal.source_documents.i1040gi.section_0028",
                "Check the\n“Child tax credit” box\non row (7) of the\nDependents section on\npage 1 of Form 1040 or\n1040-SR for this\nperson."
            )
        ])
    return no_value(evidence=[
            embedded("Child tax credit"),
            instruction(
                "federal.source_documents.i1040gi.section_0028",
                "Check the\n“Child tax credit” box\non row (7) of the\nDependents section on\npage 1 of Form 1040 or\n1040-SR for this\nperson."
            )
        ])


@field_rule(
    target="federal.source_documents.f1040s.page_1.field_86",
    type="choice",
    mode="choice"
)
def dependent_4_credit_other_dependents(context):
    selected = choice(
        context,
        "dependent_credit.dependent_4",
        label="Dependent 4 credit",
        options={
            "child_tax_credit": "Child tax credit",
            "credit_for_other_dependents": "Credit for other dependents",
        }
    )
    if selected == 'credit_for_other_dependents':
        return value('credit_for_other_dependents', evidence=[
            embedded("Credit for other dependents"),
            instruction(
                "federal.source_documents.i1040gi.section_0028",
                "Check the “Credit for\nother dependents” box on\nrow (7) of the\nDependents section on\npage 1 of Form 1040 or\n1040-SR for this person."
            )
        ])
    return no_value(evidence=[
            embedded("Credit for other dependents"),
            instruction(
                "federal.source_documents.i1040gi.section_0028",
                "Check the “Credit for\nother dependents” box on\nrow (7) of the\nDependents section on\npage 1 of Form 1040 or\n1040-SR for this person."
            )
        ])

@field_rule(
    target="federal.source_documents.f1040s.page_1.field_87",
    type="boolean",
    mode="user_entry"
)
def mfs_or_hoh_lived_apart_or_legally_separated(context):
    val = fact(
        context,
        "mfs_or_hoh_lived_apart_or_legally_separated",
        type="boolean",
        label="MFS or HOH and lived apart from spouse or legally separated",
        description="Check if your filing status is MFS or HOH and you lived apart from your spouse for the last 6 months of 2025, or you are legally separated according to your state law under a written separation agreement or a decree of separate maintenance and you did not live in the same household as your spouse at the end of 2025."
    )
    return value(
        val,
        evidence=[
            embedded("Check if your filing status is MFS or HOH and you lived apart from your spouse for the last 6"),
            instruction(
                "federal.source_documents.i1040gi.section_0072",
                "make sure you check the box in\nthe Dependents section that discusses the special rule for sepa-\nrated spouses on page 1 of Form 1040 or 1040-SR."
            )
        ]
    )

@field_rule(target="federal.source_documents.f1040s.page_1.field_88", type="money", mode="user_entry")
def line_1a_w2_box_1_wages(context):
    val = fact(
        context,
        "wages_salaries_tips",
        type="money",
        label="Total amount from Form(s) W-2, box 1",
        description="Total of box 1 from all your Forms W-2 (include your spouse's if filing jointly).",
    )
    return value(val, evidence=[
        embedded("Total amount from Form(s) W-2, box 1 (see instructions)"),
        instruction("federal.source_documents.i1040gi.section_0036", "Enter the total amount from Form(s)\nW-2, box 1."),
    ])


@field_rule(target="federal.source_documents.f1040s.page_1.field_89", type="money", mode="user_entry")
def line_1b_household_employee_wages(context):
    val = fact(
        context,
        "household_employee_wages_not_reported_on_w2",
        type="money",
        label="Household employee wages not reported on Form(s) W-2",
    )
    return value(val, evidence=[
        embedded("Household employee wages not reported on Form(s) W-2"),
        instruction("federal.source_documents.i1040gi.section_0037", "Enter the total of your wages received as\na household employee that was not re-\nported on Form(s) W-2."),
    ])


@field_rule(target="federal.source_documents.f1040s.page_1.field_90", type="money", mode="user_entry")
def line_1c_unreported_tip_income(context):
    val = fact(
        context,
        "tip_income_not_reported_on_line_1a",
        type="money",
        label="Tip income not reported on line 1a",
    )
    return value(val, evidence=[
        embedded("Tip income not reported on line 1a (see instructions)"),
        instruction("federal.source_documents.i1040gi.section_0038", "Enter the total of your tip income that\nwas not reported on Form 1040, line 1a."),
    ])


@field_rule(target="federal.source_documents.f1040s.page_1.field_91", type="money", mode="user_entry")
def line_1d_medicaid_waiver_payments(context):
    val = fact(
        context,
        "medicaid_waiver_payments_not_reported_on_w2",
        type="money",
        label="Medicaid waiver payments not reported on Form(s) W-2",
    )
    return value(val, evidence=[
        embedded("Medicaid waiver payments not reported on Form(s) W-2 (see instructions)"),
        instruction("federal.source_documents.i1040gi.section_0039", "Enter your taxable Medicaid waiver\npayments that were not reported on\n\nForm(s) W-2."),
    ])


@field_rule(target="federal.source_documents.f1040s.page_1.field_92", type="money", mode="copied")
def line_1e_taxable_dependent_care_benefits(context):
    val = semantic_value(context, "taxable_dependent_care_benefits", type="money", blank="zero")
    return value(val, evidence=[
        embedded("Taxable dependent care benefits from Form 2441, line 26"),
        instruction("federal.source_documents.i1040gi.section_0040", "Enter the total of your taxable dependent\ncare benefits from Form 2441, line 26."),
    ])


@field_rule(target="federal.source_documents.f1040s.page_1.field_93", type="money", mode="user_entry")
def line_1f_employer_adoption_benefits(context):
    val = fact(
        context,
        "employer_provided_adoption_benefits",
        type="money",
        label="Employer-provided adoption benefits from Form 8839, line 31",
        description="Amount from your Form 8839, line 31.",
    )
    return value(val, evidence=[
        embedded("Employer-provided adoption benefits from Form 8839, line 31"),
        instruction("federal.source_documents.i1040gi.section_0041", "Enter the total of your employer-provi-\nded adoption benefits from Form 8839,\nline 31."),
    ])


@field_rule(target="federal.source_documents.f1040s.page_1.field_94", type="money", mode="user_entry")
def line_1g_form_8919_wages(context):
    val = fact(
        context,
        "wages_from_form_8919_line_6",
        type="money",
        label="Wages from Form 8919, line 6",
        description="Amount from your Form 8919, line 6.",
    )
    return value(val, evidence=[
        embedded("Wages from Form 8919, line 6"),
        instruction("federal.source_documents.i1040gi.section_0042", "Enter the total of your wages from Form\n8919, line 6."),
    ])


@field_rule(target="federal.source_documents.f1040s.page_1.field_95", type="text", mode="user_entry")
def line_1h_other_earned_income_type(context):
    val = fact(
        context,
        "other_earned_income_type",
        type="text",
        label="Other earned income type",
        description="Type of other earned income (e.g., strike benefits, excess elective deferrals, disability pensions before minimum retirement age).",
    )
    return value(val, evidence=[
        embedded("Other earned income (see instructions). Enter type and amount:"),
        instruction("federal.source_documents.i1040gi.section_0043", "The following types of income must\nbe included in the total on line 1h."),
    ])


@field_rule(target="federal.source_documents.f1040s.page_1.field_96", type="money", mode="user_entry")
def line_1h_other_earned_income_amount(context):
    val = fact(
        context,
        "other_earned_income_amount",
        type="money",
        label="Other earned income amount",
    )
    return value(val, evidence=[
        embedded("Other earned income (see instructions). Enter type and amount:"),
        instruction("federal.source_documents.i1040gi.section_0043", "The following types of income must\nbe included in the total on line 1h."),
    ])


@field_rule(target="federal.source_documents.f1040s.page_1.field_97", type="money", mode="user_entry")
def line_1i_nontaxable_combat_pay_election(context):
    val = fact(
        context,
        "nontaxable_combat_pay_election",
        type="money",
        label="Nontaxable combat pay you elect to include for the EIC",
        description="Nontaxable combat pay (Form W-2, box 12, code Q) you elect to include in earned income for the EIC.",
    )
    return value(val, evidence=[
        embedded("Nontaxable combat pay election (see instructions)"),
        instruction("federal.source_documents.i1040gi.section_0044", "If you elect to include your nontaxable\ncombat pay in your earned income when\nfiguring the EIC, enter the amount on\nline 1i."),
    ])


@field_rule(target="federal.source_documents.f1040s.page_1.field_98", type="money", mode="calculated",
            provides="total_earned_income")
def line_1z_total_earned_income(context):
    l1a = field(context, "federal.source_documents.f1040s.page_1.field_88", type="money", blank="zero")
    l1b = field(context, "federal.source_documents.f1040s.page_1.field_89", type="money", blank="zero")
    l1c = field(context, "federal.source_documents.f1040s.page_1.field_90", type="money", blank="zero")
    l1d = field(context, "federal.source_documents.f1040s.page_1.field_91", type="money", blank="zero")
    l1e = field(context, "federal.source_documents.f1040s.page_1.field_92", type="money", blank="zero")
    l1f = field(context, "federal.source_documents.f1040s.page_1.field_93", type="money", blank="zero")
    l1g = field(context, "federal.source_documents.f1040s.page_1.field_94", type="money", blank="zero")
    l1h = field(context, "federal.source_documents.f1040s.page_1.field_96", type="money", blank="zero")
    total = l1a + l1b + l1c + l1d + l1e + l1f + l1g + l1h
    return value(total, evidence=[embedded("Add lines 1a through 1h")])

@field_rule(
    target="federal.source_documents.f1040s.page_2.field_1",
    type="money",
    mode="user_entry"
)
def tax_exempt_interest_line_2a(context):
    val = fact(
        context,
        "tax_exempt_interest",
        type="money",
        label="Tax-exempt interest",
        description="Total tax-exempt interest, including tax-exempt OID and exempt-interest dividends (Form 1099-INT box 8, Form 1099-OID boxes 2 and 11, Form 1099-DIV box 12)."
    )
    return value(
        val,
        evidence=[
            embedded("2a Tax-exempt interest"),
            instruction(
                "federal.source_documents.i1040gi.section_0047",
                "Enter the\ntotal on line 2a."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_2.field_2",
    type="money",
    mode="copied"
)
def taxable_interest_line_2b(context):
    sched_b = semantic_value(context, "taxable_interest_amount", type="money")
    if sched_b is not None:
        return value(
            sched_b,
            evidence=[
                embedded("Taxable interest"),
                instruction(
                    "federal.source_documents.i1040gi.section_0048",
                    "But you must fill in and attach\nSchedule B if the total is over $1,500 or\nany of the other conditions listed at the\nbeginning of the Schedule B instructions\napplies to you."
                )
            ]
        )
    val = fact(
        context,
        "taxable_interest",
        type="money",
        label="Taxable interest",
        description="Total taxable interest income from Forms 1099-INT and 1099-OID (used when Schedule B is not filed)."
    )
    return value(
        val,
        evidence=[
            embedded("Taxable interest"),
            instruction(
                "federal.source_documents.i1040gi.section_0048",
                "Enter\nyour total taxable interest income on\nline 2b."
            )
        ]
    )

@field_rule(
    target="federal.source_documents.f1040s.page_2.field_3",
    type="money",
    mode="user_entry"
)
def qualified_dividends(context):
    val = fact(
        context,
        "qualified_dividends",
        type="money",
        label="Qualified dividends",
        description="Total qualified dividends, generally shown in box 1b of Form(s) 1099-DIV."
    )
    return value(
        val,
        evidence=[
            embedded("3a Qualified dividends"),
            instruction(
                "federal.source_documents.i1040gi.section_0049",
                "Enter your total qualified dividends on\nline 3a."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_2.field_4",
    type="money",
    mode="copied"
)
def ordinary_dividends_line_3b(context):
    schedule_b_total = semantic_value(context, "total_ordinary_dividends_amount", type="money")
    source = instruction(
        "federal.source_documents.i1040gi.section_0050",
        "Enter your total ordinary div-\n\nidends on line 3b."
    )
    if schedule_b_total is not None:
        return value(schedule_b_total, evidence=[embedded("b Ordinary dividends"), source])
    val = fact(
        context,
        "ordinary_dividends",
        type="money",
        label="Ordinary dividends",
        description="Total ordinary dividends (Form(s) 1099-DIV, box 1a) when Schedule B is not filed."
    )
    return value(val, evidence=[embedded("b Ordinary dividends"), source])


@field_rule(
    target="federal.source_documents.f1040s.page_2.field_5",
    type="boolean",
    mode="user_entry"
)
def child_dividends_included_in_line_3a(context):
    val = fact(
        context,
        "child_dividends_included_in_line_3a_indicator",
        type="boolean",
        label="Are your child’s qualified dividends included on line 3a?"
    )
    return value(
        val,
        evidence=[
            embedded("Line 3a"),
            instruction(
                "federal.source_documents.i1040gi.section_0049",
                "If you are\nincluding your child’s qualified divi-\ndends in the total on line 3a, check box 1\non line 3c."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_2.field_6",
    type="boolean",
    mode="user_entry"
)
def child_dividends_included_in_line_3b(context):
    val = fact(
        context,
        "child_dividends_included_in_line_3b_indicator",
        type="boolean",
        label="Are your child’s ordinary dividends included on line 3b?"
    )
    return value(
        val,
        evidence=[
            embedded("Line 3b"),
            instruction(
                "federal.source_documents.i1040gi.section_0050",
                "If you are including your\nchild’s ordinary dividends in the total on\nline 3b, check box 2 on line 3c."
            )
        ]
    )

@field_rule(target="federal.source_documents.f1040s.page_2.field_7", type="money", mode="user_entry")
def line_4a_ira_distributions(context):
    val = fact(
        context,
        "ira_distributions",
        type="money",
        label="IRA distributions",
        description="Total IRA distributions (Form(s) 1099-R, box 1) when part of the distribution is not taxable, such as a rollover, QCD, HFD, or Form 8606 case.",
    )
    return value(val, evidence=[
        embedded("4a IRA distributions"),
        instruction(
            "federal.source_documents.i1040gi.section_0051",
            "Enter the total distribution\non line 4a if you rolled over part or all of\nthe distribution",
        ),
    ])


@field_rule(target="federal.source_documents.f1040s.page_2.field_8", type="money", mode="calculated",
            provides="ira_distributions_taxable_amount")
def line_4b_ira_distributions_taxable_amount(context):
    traditional = semantic_value(context, "taxable_amount_traditional_ira_distributions", type="money")
    conversions = semantic_value(context, "taxable_amount_roth_conversions", type="money")
    roth = semantic_value(context, "taxable_amount_roth_ira_distributions", type="money")
    more_than_one = instruction(
        "federal.source_documents.i1040gi.section_0051",
        "figure the taxable amount of each distribution and\nenter the total of the taxable amounts on\nline 4b.",
    )
    form_8606_cite = instruction(
        "federal.source_documents.i1040gi.section_0051",
        "enter the total distribution on line 4a\nand see Form 8606 and its instructions\nto figure the amount to enter on line 4b.",
    )
    if traditional is not None or conversions is not None or roth is not None:
        other = record(
            context,
            "ira_distributions_taxable_not_on_form_8606_record",
            type="money",
            label="Taxable IRA distributions not figured on Form 8606",
            description="Taxable amount of any IRA distributions (from your Forms 1099-R) not covered by Form 8606, such as fully taxable distributions or the part not rolled over.",
        )
        if other is None:
            other = dollars(0)
        t = traditional if traditional is not None else dollars(0)
        c = max(dollars(0), conversions) if conversions is not None else dollars(0)
        r = roth if roth is not None else dollars(0)
        return value(t + c + r + other, evidence=[embedded("Taxable amount"), form_8606_cite, more_than_one])
    taxable = record(
        context,
        "ira_distributions_taxable_not_on_form_8606_record",
        type="money",
        label="Taxable IRA distributions not figured on Form 8606",
        description="Taxable amount of any IRA distributions (from your Forms 1099-R) not covered by Form 8606, such as fully taxable distributions or the part not rolled over.",
    )
    return value(taxable, evidence=[
        embedded("Taxable amount"),
        instruction(
            "federal.source_documents.i1040gi.section_0051",
            "If the distribution from your IRA is\nfully taxable, enter the total distribution\non line 4b; don’t make an entry on\nline 4a.",
        ),
        more_than_one,
    ])


@field_rule(target="federal.source_documents.f1040s.page_2.field_9", type="boolean", mode="user_entry")
def line_4c_ira_rollover(context):
    val = fact(
        context,
        "ira_distributions_rollover_indicator",
        type="boolean",
        label="Did you roll over part or all of an IRA distribution?",
    )
    return value(val, evidence=[
        embedded("Rollover"),
        instruction("federal.source_documents.i1040gi.section_0051", "If Exception 1 applies to you, check\nbox 1 on line 4c."),
    ])


@field_rule(target="federal.source_documents.f1040s.page_2.field_10", type="boolean", mode="user_entry")
def line_4c_ira_qcd(context):
    val = fact(
        context,
        "ira_distributions_qcd_indicator",
        type="boolean",
        label="Was any IRA distribution a qualified charitable distribution (QCD)?",
    )
    return value(val, evidence=[
        embedded("QCD"),
        instruction("federal.source_documents.i1040gi.section_0051", "If Exception 3 applies\nto you, check box 2 on line 4c."),
    ])


@field_rule(target="federal.source_documents.f1040s.page_2.field_11", type="boolean", mode="user_entry")
def line_4c_ira_other(context):
    val = fact(
        context,
        "ira_distributions_other_indicator",
        type="boolean",
        label="Check box 3 on line 4c (HFD or other word/code)?",
        description="Check if any IRA distribution was an HSA funding distribution (HFD) or another instruction tells you to write a word or code next to line 4b.",
    )
    return value(val, evidence=[
        embedded("c Check if (see instructions):"),
        instruction(
            "federal.source_documents.i1040gi.section_0051",
            "If Excep-\ntion 4 applies to you, check box 3 on\nline 4c and enter “HFD” in the entry\nspace next to box 3.",
        ),
    ])


@field_rule(target="federal.source_documents.f1040s.page_2.field_12", type="text", mode="user_entry")
def line_4c_ira_other_description(context):
    val = fact(
        context,
        "ira_distributions_other_description",
        type="text",
        label="Word or code next to box 3 on line 4c",
        description="For example, “HFD”, or another word or code required by a publication or instruction.",
    )
    return value(val, evidence=[
        embedded("c Check if (see instructions):"),
        instruction(
            "federal.source_documents.i1040gi.section_0051",
            "If another publication or instruction\ntells you to write a word or code next to\nline 4b, check box 3 on line 4c and enter\nthat word or code on the entry space\nnext to box 3.",
        ),
    ])

@field_rule(
    target="federal.source_documents.f1040s.page_2.field_13",
    type="money",
    mode="user_entry"
)
def pension_annuity_distributions_line_5a(context):
    val = fact(
        context,
        "pensions_and_annuities",
        type="money",
        label="Pensions and annuities"
    )
    return value(
        val,
        evidence=[
            embedded("5a Pensions and annuities"),
            instruction(
                "federal.source_documents.i1040gi.section_0052",
                "Enter the total pension or annuity pay-\nments (from Form 1099-R, box 1) on\nline 5a."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_2.field_14",
    type="money",
    mode="calculated",
    provides="pensions_and_annuities_taxable_amount"
)
def pensions_and_annuities_taxable_amount_line_5b(context):
    method = choice(
        context,
        "pension_taxable_amount_method",
        label="Method used to calculate taxable pension/annuity amount",
        options={
            "simplified_method_table_1": "Simplified Method Worksheet (Table 1 - Single)",
            "simplified_method_table_2": "Simplified Method Worksheet (Table 2 - Joint)",
            "rollover": "Rollover calculation",
            "fully_taxable_or_other": "Fully taxable or other method"
        }
    )
    line_5a = field(context, "federal.source_documents.f1040s.page_2.field_13", type="money", blank="zero")
    pso_checked = field(context, "federal.source_documents.f1040s.page_2.field_16", type="boolean")

    src_52 = instruction(
        "federal.source_documents.i1040gi.section_0052",
        "smaller of the amount of the premiums paid or $3,000"
    )
    src_53 = instruction(
        "federal.source_documents.i1040gi.section_0053",
        "Subtract line 8 from line 1. Enter the result, but not less than zero."
    )
    src_54 = instruction(
        "federal.source_documents.i1040gi.section_0054",
        "subtract the amount of the rollover. Enter the re- maining amount on line 5b."
    )

    pso_deduction = dollars(0)
    if pso_checked is True:
        pso_premiums = record(
            context,
            "public_safety_officer_health_premiums_paid",
            type="money",
            label="Public safety officer health/long-term care premiums paid"
        )
        if pso_premiums is not None:
            pso_deduction = min(pso_premiums, dollars(3000))

    if method == "rollover":
        taxable_when_made = record(
            context,
            "pension_contributions_taxable_when_made",
            type="money",
            label="Contributions taxable when made (Form 1099-R box 5)"
        )
        rollover_amt = record(
            context,
            "pension_rollover_amount",
            type="money",
            label="Amount of pension/annuity rolled over"
        )
        contrib = taxable_when_made if taxable_when_made is not None else dollars(0)
        roll = rollover_amt if rollover_amt is not None else dollars(0)
        res = max(dollars(0), line_5a - contrib - roll - pso_deduction)
        return value(res, evidence=[src_54, src_52])

    if method in ("simplified_method_table_1", "simplified_method_table_2"):
        plan_cost = record(
            context,
            "pension_plan_cost_at_starting_date",
            type="money",
            label="Cost in plan at annuity starting date"
        )
        if plan_cost is None:
            plan_cost = dollars(0)

        if method == "simplified_method_table_1":
            age = fact(
                context,
                "pension_annuitant_age_at_starting_date",
                type="whole_number",
                label="Age at annuity starting date"
            )
            starting_period = choice(
                context,
                "pension_annuity_starting_date_period",
                label="Annuity starting date period",
                options={
                    "before_1996_11_19": "Before November 19, 1996",
                    "after_1996_11_18": "After November 18, 1996"
                }
            )
            num_payments = lookup(
                context,
                "federal.form1040sr.simplified_method_tables",
                keys=[age, starting_period, "single"],
                type="whole_number",
                column="number_of_payments"
            )
        else:
            combined_age = fact(
                context,
                "pension_annuitants_combined_age",
                type="whole_number",
                label="Combined ages at annuity starting date"
            )
            num_payments = lookup(
                context,
                "federal.form1040sr.simplified_method_tables",
                keys=[combined_age, "after_1997", "joint"],
                type="whole_number",
                column="number_of_payments"
            )

        if num_payments is None or num_payments == 0:
            return no_value(evidence=[src_53])

        months_paid = fact(
            context,
            "pension_months_paid_current_year",
            type="whole_number",
            label="Number of months for which payments were made in 2025"
        )
        if months_paid is None:
            return no_value(evidence=[src_53])
        annual_exclusion = round_cents((plan_cost * months_paid) / num_payments)

        if method == "simplified_method_table_1" and starting_period == "before_1996_11_19":
            before_1987 = election(
                context,
                "pension_starting_date_before_1987",
                label="Was your annuity starting date before 1987?"
            )
        else:
            before_1987 = False
        if before_1987 is True:
            allowable_exclusion = annual_exclusion
        else:
            recovered_post_1986 = record(
                context,
                "pension_recovered_tax_free_post_1986",
                type="money",
                label="Amount recovered tax free in years after 1986"
            )
            prev_recovered = recovered_post_1986 if recovered_post_1986 is not None else dollars(0)
            remaining_cost = max(dollars(0), plan_cost - prev_recovered)
            allowable_exclusion = min(annual_exclusion, remaining_cost)

        taxable_part = max(dollars(0), line_5a - allowable_exclusion - pso_deduction)
        return value(round_cents(taxable_part), evidence=[src_53, src_52])

    rec_taxable = record(
        context,
        "pension_taxable_amount_record",
        type="money",
        label="Taxable pension and annuity amount"
    )
    res = rec_taxable if rec_taxable is not None else line_5a
    res = max(dollars(0), res - pso_deduction)
    return value(res, evidence=[src_52])


@field_rule(
    target="federal.source_documents.f1040s.page_2.field_15",
    type="boolean",
    mode="user_entry"
)
def pensions_and_annuities_rollover_line_5c(context):
    val = fact(
        context,
        "pensions_and_annuities_rollover_indicator",
        type="boolean",
        label="Pensions and annuities: Check if (see instructions): 1 Rollover"
    )
    return value(
        val,
        evidence=[
            embedded("1 Rollover"),
            instruction(
                "federal.source_documents.i1040gi.section_0054",
                "Also check box 1 on\nline 5c."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_2.field_16",
    type="boolean",
    mode="user_entry"
)
def pensions_and_annuities_pso_line_5c(context):
    val = fact(
        context,
        "pensions_and_annuities_pso_indicator",
        type="boolean",
        label="Pensions and annuities: Check if (see instructions): 2 PSO"
    )
    return value(
        val,
        evidence=[
            embedded("2 PSO"),
            instruction(
                "federal.source_documents.i1040gi.section_0052",
                "Report your total distributions on line 5a\nand the taxable amount on line 5b. Also\ncheck box 2 on line 5c."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_2.field_17",
    type="boolean",
    mode="user_entry"
)
def pensions_and_annuities_other_line_5c(context):
    val = fact(
        context,
        "pensions_and_annuities_other_indicator",
        type="boolean",
        label="Pensions and annuities: Check if (see instructions): 3"
    )
    return value(
        val,
        evidence=[
            embedded("3"),
            instruction(
                "federal.source_documents.i1040gi.section_0054",
                "If another publication or instruction\ntells you to write a word or a code next\nto line 5b, check box 3 on line 5c and\nenter that word or code on the entry\nspace next to box 3."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_2.field_18",
    type="text",
    mode="user_entry"
)
def pensions_and_annuities_other_description_line_5c(context):
    val = fact(
        context,
        "pensions_and_annuities_other_description",
        type="text",
        label="Pensions and annuities: Check if (see instructions): 3 (description)"
    )
    return value(
        val,
        evidence=[
            embedded("3"),
            instruction(
                "federal.source_documents.i1040gi.section_0054",
                "enter that word or code on the entry\nspace next to box 3."
            )
        ]
    )

@field_rule(target="federal.source_documents.f1040s.page_2.field_19", type="money", mode="user_entry")
def line_6a_social_security_benefits(context):
    val = fact(
        context,
        "social_security_benefits",
        type="money",
        label="Social security benefits",
        description="Total amount from box 5 of all your Forms SSA-1099 and RRB-1099.",
    )
    return value(val, evidence=[
        embedded("6a Social security benefits"),
        instruction(
            "federal.source_documents.i1040gi.section_0057",
            "Enter the total amount from box 5 of all your Forms SSA-1099 and\nRRB-1099. Also enter this amount on Form 1040 or 1040-SR,\nline 6a",
        ),
    ])


@field_rule(target="federal.source_documents.f1040s.page_2.field_20", type="money", mode="calculated",
            provides="social_security_benefits_taxable_amount")
def line_6b_taxable_social_security_benefits(context):
    ws1 = instruction("federal.source_documents.i1040gi.section_0057", "Multiply line 1 by 50% (0.50)")
    ws3 = instruction("federal.source_documents.i1040gi.section_0057",
                      "Combine the amounts from Form 1040 or 1040-SR, lines 1z, 2b, 3b, 4b, 5b, 7a, and 8")
    ws6 = instruction("federal.source_documents.i1040gi.section_0057",
                      "Enter the total of the amounts from Schedule 1, lines 11 through 20, and 23 and 25")
    ws7 = instruction("federal.source_documents.i1040gi.section_0057", "Yes. Subtract line 6 from line 5")
    stop = instruction("federal.source_documents.i1040gi.section_0057",
                       "None of your social security benefits are taxable. Enter -0- on Form 1040 or")
    mfs_q = instruction("federal.source_documents.i1040gi.section_0057",
                        "in 2025, skip lines 8 through 15; multiply line 7 by 85% (0.85) and")
    ws8a = instruction("federal.source_documents.i1040gi.section_0057", "Married filing jointly, enter $32,000")
    ws8b = instruction("federal.source_documents.i1040gi.section_0057", "all of 2025, enter $25,000")
    ws9 = instruction("federal.source_documents.i1040gi.section_0057", "Yes. Subtract line 8 from line 7")
    ws10 = instruction("federal.source_documents.i1040gi.section_0057",
                       "Enter $12,000 if married filing jointly; $9,000 if single, head of household, qualifying surviving")
    ws15 = instruction("federal.source_documents.i1040gi.section_0057", "Multiply line 11 by 85% (0.85)")
    ws17 = instruction("federal.source_documents.i1040gi.section_0057", "Multiply line 1 by 85% (0.85)")
    ws18 = instruction("federal.source_documents.i1040gi.section_0057",
                       "Taxable social security benefits. Enter the smaller of line 16 or line 17. Also enter this amount")

    line1 = field(context, "federal.source_documents.f1040s.page_2.field_19", type="money")
    if line1 is None:
        return no_value(evidence=[embedded("b Taxable amount"), ws18])
    if line1 <= dollars(0):
        return value(dollars(0), evidence=[embedded("b Taxable amount"), stop])
    lump_sum_elected = field(context, "federal.source_documents.f1040s.page_2.field_21", type="boolean")
    if lump_sum_elected:
        lump_sum_taxable = fact(
            context,
            "social_security_lump_sum_election_taxable_amount",
            type="money",
            label="Taxable social security benefits figured using Pub. 915 Lump-Sum Election worksheets",
        )
        if lump_sum_taxable is not None:
            return value(round_cents(max(dollars(0), lump_sum_taxable)), evidence=[embedded("b Taxable amount"), ws18])
    line2 = line1 * 0.50

    l1z = field(context, "federal.source_documents.f1040s.page_1.field_98", type="money", blank="zero")
    l2b = field(context, "federal.source_documents.f1040s.page_2.field_2", type="money", blank="zero")
    l3b = field(context, "federal.source_documents.f1040s.page_2.field_4", type="money", blank="zero")
    l4b = field(context, "federal.source_documents.f1040s.page_2.field_8", type="money", blank="zero")
    l5b = field(context, "federal.source_documents.f1040s.page_2.field_14", type="money", blank="zero")
    l7a = field(context, "federal.source_documents.f1040s.page_2.field_23", type="money", blank="zero")
    l8 = field(context, "federal.source_documents.f1040s.page_2.field_27", type="money", blank="zero")
    line3 = l1z + l2b + l3b + l4b + l5b + l7a + l8
    line4 = field(context, "federal.source_documents.f1040s.page_2.field_1", type="money", blank="zero")
    line5 = line2 + line3 + line4

    s11_raw = fact(context, "educator_expenses", type="money", label="Educator expenses",
                   description="Schedule 1 (Form 1040), line 11.")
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
    s11 = min(max(dollars(0), s11_raw), ed_cap_ss) if s11_raw is not None else None
    s12 = fact(context, "certain_business_expenses_reservists_performing_artists_fee_basis_gov_officials",
               type="money", label="Certain business expenses of reservists, performing artists, and fee-basis government officials",
               description="Schedule 1 (Form 1040), line 12 (from Form 2106).")
    s13 = semantic_value(context, "hsa_deduction_amount", type="money", blank="zero")
    s14 = fact(context, "moving_expenses_armed_forces", type="money", label="Moving expenses for members of the Armed Forces",
               description="Schedule 1 (Form 1040), line 14 (from Form 3903).")
    s15 = semantic_value(context, "deductible_part_of_self_employment_tax", type="money", blank="zero")
    s16 = fact(context, "self_employed_sep_simple_and_qualified_plans", type="money",
               label="Self-employed SEP, SIMPLE, and qualified plans", description="Schedule 1 (Form 1040), line 16.")
    s17 = semantic_value(context, "self_employed_health_insurance_deduction", type="money", blank="zero")
    s18 = fact(context, "penalty_on_early_withdrawal_of_savings", type="money",
               label="Penalty on early withdrawal of savings", description="Schedule 1 (Form 1040), line 18.")
    s19 = fact(context, "alimony_paid", type="money", label="Alimony paid", description="Schedule 1 (Form 1040), line 19a.")
    s20 = semantic_value(context, "ira_deduction", type="money", blank="zero")
    s23 = fact(context, "archer_msa_deduction", type="money", label="Archer MSA deduction",
               description="Schedule 1 (Form 1040), line 23.")
    s25 = semantic_value(context, "total_other_adjustments", type="money", blank="zero")
    s11 = s11 if s11 is not None else dollars(0)
    s12 = s12 if s12 is not None else dollars(0)
    s14 = s14 if s14 is not None else dollars(0)
    s16 = s16 if s16 is not None else dollars(0)
    s17 = s17 if s17 is not None else dollars(0)
    s18 = s18 if s18 is not None else dollars(0)
    s19 = s19 if s19 is not None else dollars(0)
    s23 = s23 if s23 is not None else dollars(0)
    line6 = s11 + s12 + s13 + s14 + s15 + s16 + s17 + s18 + s19 + s20 + s23 + s25

    if not (line6 < line5):
        return value(dollars(0), evidence=[ws1, ws3, ws6, stop])
    line7 = line5 - line6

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
    lived_apart = field(context, "federal.source_documents.f1040s.page_2.field_22", type="boolean")
    line17 = line1 * 0.85

    if status == "married_filing_separately" and lived_apart is not True:
        line16 = line7 * 0.85
        return value(round_cents(min(line16, line17)), evidence=[ws1, ws3, ws6, ws7, mfs_q, ws17, ws18])

    if status == "married_filing_jointly":
        line8 = dollars(32000)
        line10 = dollars(12000)
    else:
        line8 = dollars(25000)
        line10 = dollars(9000)
    if not (line8 < line7):
        return value(dollars(0), evidence=[ws1, ws3, ws6, ws7, ws8a, ws8b, stop])
    line9 = line7 - line8
    line11 = max(dollars(0), line9 - line10)
    line12 = min(line9, line10)
    line13 = line12 * 0.50
    line14 = min(line2, line13)
    line15 = line11 * 0.85
    line16 = line14 + line15
    return value(round_cents(min(line16, line17)),
                 evidence=[ws1, ws3, ws6, ws7, ws8a, ws8b, ws9, ws10, ws15, ws17, ws18])


@field_rule(target="federal.source_documents.f1040s.page_2.field_21", type="boolean", mode="user_entry")
def line_6c_lump_sum_election(context):
    val = fact(
        context,
        "social_security_lump_sum_election_indicator",
        type="boolean",
        label="Do you elect to use the lump-sum election method for your social security benefits?",
    )
    return value(val, evidence=[
        embedded("c If you elect to use the lump-sum election method, check here (see"),
        instruction(
            "federal.source_documents.i1040gi.section_0055",
            "Check the box on line 6c if you elect to\nuse the lump-sum election method for\nyour benefits.",
        ),
    ])


@field_rule(target="federal.source_documents.f1040s.page_2.field_22", type="boolean", mode="user_entry")
def line_6d_mfs_lived_apart_entire_year(context):
    val = fact(
        context,
        "social_security_mfs_lived_apart_entire_year_indicator",
        type="boolean",
        label="Married filing separately and lived apart from your spouse for all of 2025?",
    )
    return value(val, evidence=[
        embedded("d If you are married filing separately and lived apart from your spouse the"),
        instruction(
            "federal.source_documents.i1040gi.section_0055",
            "If you are married filing separately and\nyou lived apart from your spouse for all\nof 2025, check the box on line 6d.",
        ),
    ])

@field_rule(
    target="federal.source_documents.f1040s.page_2.field_23",
    type="money",
    mode="calculated",
    provides="capital_gain_or_loss"
)
def capital_gain_or_loss_line_7a(context):
    src_line = embedded("7a Capital gain or (loss). Attach Schedule D if required")
    src_exception_1 = instruction(
        "federal.source_documents.i1040gi.section_0058",
        "If Exception 1 applies, enter your to-\ntal capital gain distributions (from\nbox 2a of Form(s) 1099-DIV) on line 7a\nand check the box “Schedule D not re-\nquired” on line 7b."
    )
    src_sched_d = instruction(
        "federal.source_documents.i1040gi.section_0056",
        "If you sold a capital asset, such as a\nstock, bond, or digital asset, you must\ncomplete and attach Form 8949 and\nSchedule D."
    )

    not_required = field(context, "federal.source_documents.f1040s.page_2.field_24", type="boolean")
    if not_required:
        distributions = record(
            context,
            "capital_gain_distributions_form_1099_div_box_2a",
            type="money",
            label="Total capital gain distributions (Form 1099-DIV, box 2a)",
            description="Total of box 2a from all your Forms 1099-DIV (only the amount that belongs to you)"
        )
        incl_child = field(context, "federal.source_documents.f1040s.page_2.field_25", type="boolean")
        child_cg = (
            field(context, "federal.source_documents.f1040s.page_2.field_26", type="money")
            if incl_child
            else None
        )
        if distributions is None and child_cg is None:
            return no_value(evidence=[src_line, src_exception_1])
        total_cg = (distributions if distributions is not None else dollars(0)) + (child_cg if child_cg is not None else dollars(0))
        return value(total_cg, evidence=[src_line, src_exception_1])

    net = semantic_value(context, "net_capital_gain_or_loss", type="money")
    if net is None:
        return no_value(evidence=[src_line, src_sched_d])
    if net >= dollars(0):
        return value(net, evidence=[src_line, src_sched_d])

    allowable = semantic_value(context, "allowable_capital_loss", type="money")
    if allowable is None:
        return no_value(evidence=[src_line, src_sched_d])
    return value(dollars(0) - abs(allowable), evidence=[src_line, src_sched_d])


@field_rule(
    target="federal.source_documents.f1040s.page_2.field_24",
    type="boolean",
    mode="user_entry"
)
def schedule_d_not_required(context):
    val = fact(
        context,
        "schedule_d_not_required_indicator",
        type="boolean",
        label="Schedule D not required (Exception 1 applies)",
        description="Check if you have no capital losses, your only capital gains are capital gain distributions from Form(s) 1099-DIV box 2a, and none of the Forms 1099-DIV show amounts in boxes 2b, 2c, or 2d."
    )
    return value(
        val,
        evidence=[
            embedded("Schedule D not required"),
            instruction(
                "federal.source_documents.i1040gi.section_0058",
                "If Exception 1 applies, check the\n“Schedule D not required” box on\nline 7b."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_2.field_25",
    type="boolean",
    mode="user_entry"
)
def includes_child_capital_gain_or_loss(context):
    val = fact(
        context,
        "includes_child_capital_gain_or_loss_indicator",
        type="boolean",
        label="Does line 7a include your child’s capital gain or (loss)?"
    )
    return value(
        val,
        evidence=[
            embedded("Includes child’s capital gain or (loss)"),
            instruction(
                "federal.source_documents.i1040gi.section_0058",
                "check the “includes child’s capital gain\nor (loss)” box on line 7b"
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_2.field_26",
    type="money",
    mode="user_entry"
)
def child_capital_gain_or_loss_amount(context):
    val = fact(
        context,
        "child_capital_gain_or_loss_amount",
        type="money",
        label="Child’s capital gain or (loss) from Form 8814, line 10",
        description="Amount from Form 8814 (external form), line 10, included in line 7a"
    )
    return value(
        val,
        evidence=[
            embedded("Includes child’s capital gain or (loss)"),
            instruction(
                "federal.source_documents.i1040gi.section_0058",
                "enter the\namount from Form 8814, line 10, in the\nentry space."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_2.field_27",
    type="money",
    mode="copied"
)
def additional_income_line_8(context):
    val = semantic_value(context, "additional_income", type="money")
    src = embedded("Additional income from Schedule 1, line 10")
    if val is None:
        return no_value(evidence=[src])
    return value(val, evidence=[src])

@field_rule(
    target="federal.source_documents.f1040s.page_2.field_28",
    type="money",
    mode="calculated",
    provides="total_income"
)
def total_income(context):
    line_1z = field(context, "federal.source_documents.f1040s.page_1.field_98", type="money", blank="zero")
    line_2b = field(context, "federal.source_documents.f1040s.page_2.field_2", type="money", blank="zero")
    line_3b = field(context, "federal.source_documents.f1040s.page_2.field_4", type="money", blank="zero")
    line_4b = field(context, "federal.source_documents.f1040s.page_2.field_8", type="money", blank="zero")
    line_5b = field(context, "federal.source_documents.f1040s.page_2.field_14", type="money", blank="zero")
    line_6b = field(context, "federal.source_documents.f1040s.page_2.field_20", type="money", blank="zero")
    line_7a = field(context, "federal.source_documents.f1040s.page_2.field_23", type="money", blank="zero")
    line_8 = field(context, "federal.source_documents.f1040s.page_2.field_27", type="money", blank="zero")

    total = (
        line_1z
        + line_2b
        + line_3b
        + line_4b
        + line_5b
        + line_6b
        + line_7a
        + line_8
    )
    return value(
        total,
        evidence=[embedded("Add lines 1z, 2b, 3b, 4b, 5b, 6b, 7a, and 8. This is your total income")]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_2.field_29",
    type="money",
    mode="copied"
)
def adjustments_to_income_from_schedule_1(context):
    val = semantic_value(context, "adjustments_to_income", type="money")
    if val is None:
        return no_value(evidence=[embedded("Adjustments to income from Schedule 1, line 26")])
    return value(
        val,
        evidence=[
            embedded("Adjustments to income from Schedule 1, line 26"),
            instruction(
                "federal.source_documents.i1040gi.section_0059",
                "Enter any adjustments to income from\nSchedule 1, line 26, on line 10."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_2.field_30",
    type="money",
    mode="calculated",
    provides="adjusted_gross_income"
)
def adjusted_gross_income(context):
    line_9 = field(context, "federal.source_documents.f1040s.page_2.field_28", type="money")
    line_10 = field(context, "federal.source_documents.f1040s.page_2.field_29", type="money", blank="zero")

    if line_9 is None:
        return no_value(evidence=[embedded("Subtract line 10 from line 9. This is your adjusted gross income")])

    result = line_9 - line_10
    return value(
        result,
        evidence=[embedded("Subtract line 10 from line 9. This is your adjusted gross income")]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_2.field_31",
    type="money",
    mode="copied"
)
def adjusted_gross_income_line_11b(context):
    val = field(context, "federal.source_documents.f1040s.page_2.field_30", type="money")
    if val is None:
        return no_value(evidence=[embedded("b Amount from line 11a (adjusted gross income)")])
    return value(val, evidence=[embedded("b Amount from line 11a (adjusted gross income)")])

@field_rule(
    target="federal.source_documents.f1040s.page_2.field_32",
    type="boolean",
    mode="user_entry"
)
def taxpayer_claimed_as_dependent(context):
    val = fact(
        context,
        "taxpayer_can_be_claimed_as_dependent",
        type="boolean",
        label="Can someone claim you as a dependent?"
    )
    return value(
        val,
        evidence=[
            embedded("You as a dependent"),
            instruction(
                "federal.source_documents.i1040gi.section_0060",
                "If you or your spouse (if you are married\nand filing a joint return) can be claimed\nas a dependent on someone else’s return,"
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_2.field_33",
    type="boolean",
    mode="user_entry"
)
def spouse_claimed_as_dependent(context):
    val = fact(
        context,
        "spouse_can_be_claimed_as_dependent",
        type="boolean",
        label="Can someone claim your spouse as a dependent?"
    )
    return value(
        val,
        evidence=[
            embedded("Your spouse as a dependent"),
            instruction(
                "federal.source_documents.i1040gi.section_0060",
                "If you or your spouse (if you are married\nand filing a joint return) can be claimed\nas a dependent on someone else’s return,"
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_2.field_34",
    type="boolean",
    mode="user_entry"
)
def spouse_itemizes_on_separate_return(context):
    val = fact(
        context,
        "spouse_itemizes_on_separate_return_indicator",
        type="boolean",
        label="Spouse itemizes on a separate return"
    )
    return value(
        val,
        evidence=[
            embedded("Spouse itemizes on a separate return"),
            instruction(
                "federal.source_documents.i1040gi.section_0060",
                "If your filing status is married filing sep-\narately and your spouse itemizes deduc-\ntions on their return, check the box on\nline 12b."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_2.field_35",
    type="boolean",
    mode="user_entry"
)
def dual_status_alien(context):
    val = fact(
        context,
        "dual_status_alien_indicator",
        type="boolean",
        label="You were a dual-status alien"
    )
    return value(
        val,
        evidence=[
            embedded("You were a dual-status alien"),
            instruction(
                "federal.source_documents.i1040gi.section_0060",
                "If you were a dual-status alien, check the\nbox on line 12c."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_2.field_36",
    type="boolean",
    mode="user_entry"
)
def taxpayer_born_before_cutoff(context):
    val = fact(
        context,
        "taxpayer_born_before_cutoff",
        type="boolean",
        label="Were you born before January 2, 1961?"
    )
    return value(
        val,
        evidence=[
            embedded("Were born before January 2, 1961"),
            instruction(
                "federal.source_documents.i1040gi.section_0060",
                "If you or your spouse (if you are married\nand filing a joint return) were born be-\nfore January 2, 1961, or were blind at\nthe end of 2025, check the appropriate\nbox(es) on line 12d."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_2.field_37",
    type="boolean",
    mode="user_entry"
)
def taxpayer_is_blind(context):
    val = fact(
        context,
        "taxpayer_is_blind",
        type="boolean",
        label="Were you blind at the end of 2025?"
    )
    return value(
        val,
        evidence=[
            embedded("Are blind"),
            instruction(
                "federal.source_documents.i1040gi.section_0060",
                "If you or your spouse (if you are married\nand filing a joint return) were born be-\nfore January 2, 1961, or were blind at\nthe end of 2025, check the appropriate\nbox(es) on line 12d."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_2.field_38",
    type="boolean",
    mode="user_entry"
)
def spouse_born_before_cutoff(context):
    val = fact(
        context,
        "spouse_born_before_cutoff",
        type="boolean",
        label="Was your spouse born before January 2, 1961?"
    )
    return value(
        val,
        evidence=[
            embedded("Was born before January 2, 1961"),
            instruction(
                "federal.source_documents.i1040gi.section_0060",
                "If you or your spouse (if you are married\nand filing a joint return) were born be-\nfore January 2, 1961, or were blind at\nthe end of 2025, check the appropriate\nbox(es) on line 12d."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_2.field_39",
    type="boolean",
    mode="user_entry"
)
def spouse_is_blind(context):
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
        label="Was your spouse blind at the end of 2025?"
    )
    return value(
        val,
        evidence=[
            embedded("Is blind"),
            instruction(
                "federal.source_documents.i1040gi.section_0060",
                "If you or your spouse (if you are married\nand filing a joint return) were born be-\nfore January 2, 1961, or were blind at\nthe end of 2025, check the appropriate\nbox(es) on line 12d."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_2.field_40",
    type="money",
    mode="calculated",
    provides="standard_deduction_or_itemized_deductions"
)
def standard_deduction_or_itemized_deductions(context):
    src_line = embedded("e Standard deduction or itemized deductions (from Schedule A)")
    src_larger = instruction(
        "federal.source_documents.i1040gi.section_0060",
        "will be less if you take the larger of your"
    )
    src_itemized = instruction(
        "federal.source_documents.i1040gi.section_0060",
        "To figure your itemized deductions, fill"
    )
    src_12b = instruction(
        "federal.source_documents.i1040gi.section_0060",
        "checked the box on line 12b, your stand-"
    )
    src_12c = instruction(
        "federal.source_documents.i1040gi.section_0060",
        "line 12c, your standard deduction is"
    )
    src_dependent = instruction(
        "federal.source_documents.i1040gi.section_0060",
        "you checked a box on line 12a, use the"
    )
    src_chart = instruction(
        "federal.source_documents.i1040gi.section_0060",
        "checked any box on line 12d, figure"
    )
    src_ws_2q = instruction(
        "federal.source_documents.i1040gi.section_0064",
        "Is your earned income* more than $900?"
    )
    src_ws_2y = instruction(
        "federal.source_documents.i1040gi.section_0064",
        "Add $450 to your earned income. Enter the total."
    )
    src_ws_2n = instruction(
        "federal.source_documents.i1040gi.section_0064",
        "Enter $1,350."
    )
    src_single = instruction(
        "federal.source_documents.i1040gi.section_0064",
        "Single or married filing separately—$15,750"
    )
    src_mfj = instruction(
        "federal.source_documents.i1040gi.section_0064",
        "Married filing jointly—$31,500"
    )
    src_hoh = instruction(
        "federal.source_documents.i1040gi.section_0064",
        "Head of household—$23,625"
    )
    src_4a = instruction(
        "federal.source_documents.i1040gi.section_0064",
        "Enter the smaller of line 2 or line 3."
    )
    src_4b = instruction(
        "federal.source_documents.i1040gi.section_0064",
        "multiply the number on line 1 by $1,600 ($2,000 if single or head of"
    )
    src_4c = instruction(
        "federal.source_documents.i1040gi.section_0064",
        "Add lines 4a and 4b. Enter the total here and on Form 1040 or 1040-SR, line 12e"
    )
    src_ei_1 = instruction(
        "federal.source_documents.i1040gi.section_0064",
        "Generally, your earned income is the total of the amount(s) you reported on Form 1040 or 1040-SR, line 1z, and Schedule 1, lines 3, 6,"
    )
    src_ei_2 = instruction(
        "federal.source_documents.i1040gi.section_0064",
        "8r, 8t, and 8u minus the amount, if any, on Schedule 1, line 15."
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
        }
    )
    if status is None:
        return no_value(evidence=[src_line])

    if status == "single" or status == "married_filing_separately":
        basic = dollars(15750)
        src_basic = src_single
    elif status == "head_of_household":
        basic = dollars(23625)
        src_basic = src_hoh
    else:
        basic = dollars(31500)
        src_basic = src_mfj

    tp_dep = field(context, "federal.source_documents.f1040s.page_2.field_32", type="boolean")
    sp_dep = field(context, "federal.source_documents.f1040s.page_2.field_33", type="boolean")
    sp_itemizes = field(context, "federal.source_documents.f1040s.page_2.field_34", type="boolean")
    dual_status = field(context, "federal.source_documents.f1040s.page_2.field_35", type="boolean")
    tp_old = field(context, "federal.source_documents.f1040s.page_2.field_36", type="boolean")
    tp_blind = field(context, "federal.source_documents.f1040s.page_2.field_37", type="boolean")
    sp_old = field(context, "federal.source_documents.f1040s.page_2.field_38", type="boolean")
    sp_blind = field(context, "federal.source_documents.f1040s.page_2.field_39", type="boolean")

    boxes = 0
    if tp_old:
        boxes = boxes + 1
    if tp_blind:
        boxes = boxes + 1
    if status == "married_filing_jointly":
        if sp_old:
            boxes = boxes + 1
        if sp_blind:
            boxes = boxes + 1
    elif status == "married_filing_separately":
        mfs_sp_ok = fact(
            context,
            "mfs_spouse_no_income_not_filing_not_dependent",
            type="boolean",
            label="MFS: spouse had no gross income, isn't filing a return, and can't be claimed as a dependent",
        )
        if mfs_sp_ok:
            if sp_old:
                boxes = boxes + 1
            if sp_blind:
                boxes = boxes + 1

    is_dependent = False
    if tp_dep:
        is_dependent = True
    if sp_dep and status == "married_filing_jointly":
        is_dependent = True

    std_evidence = src_basic
    if sp_itemizes:
        standard = dollars(0)
        std_evidence = src_12b
    elif dual_status:
        standard = dollars(0)
        std_evidence = src_12c
    elif is_dependent:
        line_1z = field(context, "federal.source_documents.f1040s.page_1.field_98", type="money", blank="zero")
        sch1_3 = semantic_value(context, "net_profit_or_loss", type="money", blank="zero")
        sch1_6 = semantic_value(context, "net_farm_profit_or_loss", type="money", blank="zero")
        sch1_8r = fact(
            context,
            "scholarship_and_fellowship_grants_not_reported_on_w2",
            type="money",
            label="Scholarship and fellowship grants not reported on Form W-2"
        )
        sch1_8t = fact(
            context,
            "pension_or_annuity_from_nonqualified_deferred_comp_or_section_457_plan",
            type="money",
            label="Pension or annuity from a nonqualifed deferred compensation plan or a nongovernmental section 457 plan"
        )
        sch1_8u = fact(
            context,
            "wages_earned_while_incarcerated",
            type="money",
            label="Wages earned while incarcerated"
        )
        sch1_15 = semantic_value(context, "deductible_part_of_self_employment_tax", type="money", blank="zero")
        r_amt = dollars(0) if sch1_8r is None else sch1_8r
        t_amt = dollars(0) if sch1_8t is None else sch1_8t
        u_amt = dollars(0) if sch1_8u is None else sch1_8u
        earned = max(dollars(0), line_1z + sch1_3 + sch1_6 + r_amt + t_amt + u_amt - sch1_15)

        if earned > dollars(900):
            ws_2 = earned + dollars(450)
        else:
            ws_2 = dollars(1350)
        ws_4a = min(ws_2, basic)
        if boxes == 0:
            standard = ws_4a
        else:
            if status == "single" or status == "head_of_household":
                per_box = dollars(2000)
            else:
                per_box = dollars(1600)
            standard = ws_4a + per_box * boxes
        std_evidence = src_dependent
    elif boxes == 0:
        standard = basic
    else:
        chart = lookup(
            context,
            "federal.form1040sr.standard_deduction_chart",
            keys=[status, boxes],
            type="money",
            column="standard_deduction"
        )
        if chart is None:
            return no_value(evidence=[src_line, src_chart])
        standard = chart
        std_evidence = src_chart

    disaster_loss_add = fact(
        context,
        "form_4684_net_qualified_disaster_loss_standard_deduction_addition",
        type="money",
        label="Net qualified disaster loss from Form 4684 added to standard deduction (if not itemizing)",
    )
    if disaster_loss_add is not None and disaster_loss_add > dollars(0):
        standard = standard + disaster_loss_add

    itemized = semantic_value(context, "total_itemized_deductions", type="money")
    if itemized is not None:
        if itemized > standard:
            return value(itemized, evidence=[src_line, src_larger, src_itemized])
        if itemized < standard:
            elect = fact(
                context,
                "elect_to_itemize_less_than_standard_deduction",
                type="boolean",
                label="Elect to itemize deductions even though they are less than your standard deduction?"
            )
            if elect:
                return value(itemized, evidence=[src_line, src_larger, src_itemized])

    return value(
        standard,
        evidence=[
            src_line,
            std_evidence,
            src_basic,
            src_larger,
            src_ws_2q,
            src_ws_2y,
            src_ws_2n,
            src_single,
            src_mfj,
            src_hoh,
            src_4a,
            src_4b,
            src_4c,
            src_ei_1,
            src_ei_2,
        ]
    )

@field_rule(target="federal.source_documents.f1040s.page_2.field_41", type="money", mode="copied")
def line_13a_qualified_business_income_deduction(context):
    src_line = embedded("13a Qualified business income deduction from Form 8995 or Form 8995-A 13a")
    src_inst = instruction(
        "federal.source_documents.i1040gi.section_0061",
        "To figure your Qualified Business In-\ncome Deduction, use Form 8995 or\nForm 8995-A as applicable."
    )
    qbi = semantic_value(context, "qualified_business_income_deduction", type="money")
    qbi_a = semantic_value(context, "total_qualified_business_income_deduction", type="money")
    if qbi is not None and (qbi > dollars(0) or qbi_a is None or qbi_a <= dollars(0)):
        return value(qbi, evidence=[src_line, src_inst])
    if qbi_a is not None:
        return value(qbi_a, evidence=[src_line, src_inst])
    return value(dollars(0), evidence=[src_line, src_inst])


@field_rule(target="federal.source_documents.f1040s.page_2.field_42", type="money", mode="copied")
def line_13b_schedule_1a_additional_deductions(context):
    src_line = embedded("b Additional deductions from Schedule 1-A, line 38")
    src_inst = instruction(
        "federal.source_documents.i1040gi.section_0062",
        "enter on\nline 13b the amount, if any, from Sched-\nule 1-A, line 38."
    )
    val = semantic_value(context, "federal.schedule1a.line_38", type="money")
    if val is None:
        return no_value(evidence=[src_line, src_inst])
    return value(val, evidence=[src_line, src_inst])


@field_rule(target="federal.source_documents.f1040s.page_2.field_43", type="money", mode="calculated",
            provides="total_deductions")
def line_14_total_deductions(context):
    l12e = field(context, "federal.source_documents.f1040s.page_2.field_40", type="money", blank="zero")
    l13a = field(context, "federal.source_documents.f1040s.page_2.field_41", type="money", blank="zero")
    l13b = field(context, "federal.source_documents.f1040s.page_2.field_42", type="money", blank="zero")
    return value(l12e + l13a + l13b, evidence=[embedded("14 Add lines 12e, 13a, and 13b 14")])


@field_rule(target="federal.source_documents.f1040s.page_2.field_44", type="money", mode="calculated",
            provides="taxable_income")
def line_15_taxable_income(context):
    src = embedded("Subtract line 14 from line 11b. If zero or less, enter -0-. This is your\ntaxable income")
    l11b = field(context, "federal.source_documents.f1040s.page_2.field_31", type="money")
    if l11b is None:
        return no_value(evidence=[src])
    l14 = field(context, "federal.source_documents.f1040s.page_2.field_43", type="money", blank="zero")
    return value(max(dollars(0), l11b - l14), evidence=[src])

@field_rule(
    target="federal.source_documents.f1040s.page_2.field_45",
    type="boolean",
    mode="user_entry"
)
def tax_includes_form_8814(context):
    val = fact(
        context,
        "tax_includes_form_8814_indicator",
        type="boolean",
        label="Tax: Check if any from: 1 Form(s) 8814"
    )
    return value(
        val,
        evidence=[
            embedded("1\nForm(s) 8814"),
            instruction(
                "federal.source_documents.i1040gi.section_0063",
                "Tax from Form(s) 8814 (relating to\nthe election to report child’s interest or\ndividends). Check the appropriate box."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_2.field_46",
    type="boolean",
    mode="user_entry"
)
def tax_includes_form_4972(context):
    val = fact(
        context,
        "tax_includes_form_4972_indicator",
        type="boolean",
        label="Tax: Check if any from: 2 Form(s) 4972"
    )
    return value(
        val,
        evidence=[
            embedded("2\nForm(s) 4972"),
            instruction(
                "federal.source_documents.i1040gi.section_0063",
                "Tax from Form 4972 (relating to\nlump-sum distributions). Check the ap-\npropriate box."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_2.field_47",
    type="boolean",
    mode="user_entry"
)
def tax_includes_other_form(context):
    val = fact(
        context,
        "tax_includes_other_form_indicator",
        type="boolean",
        label="Tax: Check if any from: 3"
    )
    return value(
        val,
        evidence=[
            embedded("3"),
            instruction(
                "federal.source_documents.i1040gi.section_0063",
                "Check box 3 and\nenter the amount and “962” in the space\nnext to that box."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_2.field_48",
    type="text",
    mode="user_entry"
)
def tax_other_form_description(context):
    val = fact(
        context,
        "tax_other_form_description",
        type="text",
        label="Tax: Check if any from: 3 (description)"
    )
    return value(
        val,
        evidence=[
            embedded("3"),
            instruction(
                "federal.source_documents.i1040gi.section_0063",
                "Check box 3 and\nenter the amount and “962” in the space\nnext to that box."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_2.field_49",
    type="money",
    mode="calculated",
    provides="tax_amount"
)
def tax_amount(context):
    line_15 = field(context, "federal.source_documents.f1040s.page_2.field_44", type="money")

    src_line = embedded("16 Tax (see instructions). Check if any from:")
    src_0063 = instruction(
        "federal.source_documents.i1040gi.section_0063",
        "Include in the total on the entry space on\nline 16 all of the following taxes that ap-\nply."
    )
    src_0066 = instruction(
        "federal.source_documents.i1040gi.section_0066",
        "If your taxable income is less\nthan $100,000, you must use the Tax Ta-\nble"
    )
    src_0068 = instruction(
        "federal.source_documents.i1040gi.section_0068",
        "Also include this amount on the\nentry space on Form 1040 or 1040-SR, line 16."
    )
    src_c68_q6_single = instruction(
        "federal.source_documents.i1040gi.section_0068",
        "$48,350 if single or married filing separately,"
    )
    src_c68_q6_mfj = instruction(
        "federal.source_documents.i1040gi.section_0068",
        "$96,700 if married filing jointly or qualifying surviving spouse,"
    )
    src_c68_q6_hoh = instruction(
        "federal.source_documents.i1040gi.section_0068",
        "$64,750 if head of household."
    )
    src_c68_q13_single = instruction(
        "federal.source_documents.i1040gi.section_0068",
        "$533,400 if single,"
    )
    src_c68_q13_mfs = instruction(
        "federal.source_documents.i1040gi.section_0068",
        "$300,000 if married filing separately,"
    )
    src_c68_q13_mfj = instruction(
        "federal.source_documents.i1040gi.section_0068",
        "$600,050 if married filing jointly or qualifying surviving spouse,"
    )
    src_c68_q13_hoh = instruction(
        "federal.source_documents.i1040gi.section_0068",
        "$566,700 if head of household."
    )
    src_c68_q18 = instruction(
        "federal.source_documents.i1040gi.section_0068",
        "Multiply line 17 by 15% (0.15)"
    )
    src_c68_q21 = instruction(
        "federal.source_documents.i1040gi.section_0068",
        "Multiply line 20 by 20% (0.20)"
    )

    if line_15 is None:
        return no_value(evidence=[src_line, src_0063])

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
        }
    )

    sched_j_tax = semantic_value(context, "schedulej.tax", type="money")
    if sched_j_tax is not None:
        base_tax = sched_j_tax
    else:
        file_8615 = fact(context, "file_form_8615", type="boolean", label="Required to file Form 8615")
        if file_8615:
            tax_8615 = fact(context, "tax_from_form_8615", type="money", label="Tax from Form 8615")
            if tax_8615 is not None:
                base_tax = tax_8615
            else:
                base_tax = dollars(0)
        else:
            feie_filed = fact(
                context,
                "form_2555_filed",
                type="boolean",
                label="Claimed foreign earned income exclusion or deduction on Form 2555"
            )
            uses_feitw = False
            amt_2c = dollars(0)
            if feie_filed and line_15 > dollars(0):
                feie_amount = fact(
                    context,
                    "form_2555_foreign_earned_income_amount",
                    type="money",
                    label="Form 2555 lines 45 and 50 total amount"
                )
                feie_disallowed = fact(
                    context,
                    "foreign_earned_income_disallowed_deductions",
                    type="money",
                    label="Deductions related to excluded foreign income"
                )
                amt_2a = dollars(0) if feie_amount is None else feie_amount
                amt_2b = dollars(0) if feie_disallowed is None else feie_disallowed
                amt_2c = max(dollars(0), amt_2a - amt_2b)
                if amt_2c > dollars(0):
                    uses_feitw = True

            if line_15 <= dollars(0):
                base_tax = dollars(0)
            else:
                sched_d_not_req = field(context, "federal.source_documents.f1040s.page_2.field_24", type="boolean")
                net_lt = semantic_value(context, "net_long_term_capital_gain_or_loss", type="money")
                net_cap = semantic_value(context, "net_capital_gain_or_loss", type="money")
                sched_d_filed = (not sched_d_not_req) and (net_lt is not None or net_cap is not None)
                both_gains = (
                    sched_d_filed
                    and net_lt is not None
                    and net_cap is not None
                    and net_lt > dollars(0)
                    and net_cap > dollars(0)
                )

                use_sched_d_ws = False
                l18_sr = dollars(0)
                l19_sr = dollars(0)
                if both_gains:
                    rate_28_gain = fact(
                        context,
                        "rate_gain_28_percent_worksheet_amount",
                        type="money",
                        label="If you are required to complete the 28% Rate Gain Worksheet (see instructions), enter the amount, if any, from line 7 of that worksheet"
                    )
                    unrecap_1250 = fact(
                        context,
                        "unrecaptured_section_1250_gain_worksheet_amount",
                        type="money",
                        label="If you are required to complete the Unrecaptured Section 1250 Gain Worksheet (see instructions), enter the amount, if any, from line 18 of that worksheet"
                    )
                    if rate_28_gain is not None and rate_28_gain > dollars(0):
                        l18_sr = rate_28_gain
                        use_sched_d_ws = True
                    if unrecap_1250 is not None and unrecap_1250 > dollars(0):
                        l19_sr = unrecap_1250
                        use_sched_d_ws = True

                f4952_ind_sr = fact(
                    context,
                    "form_4952_line_4g_amount_indicator",
                    type="boolean",
                    label="Do you file Form 4952 with an amount on line 4g?",
                )
                f4952_4g = fact(
                    context,
                    "form_4952_line_4g_amount",
                    type="money",
                    label="Form 4952 line 4g amount"
                )
                if (f4952_4g is not None and f4952_4g > dollars(0)) or f4952_ind_sr:
                    use_sched_d_ws = True

                if use_sched_d_ws:
                    sched_d_tax = fact(
                        context,
                        "schedule_d_tax_worksheet_tax",
                        type="money",
                        label="Tax from Schedule D Tax Worksheet in Schedule D instructions"
                    )
                    if sched_d_tax is not None:
                        tax_line_4 = sched_d_tax
                    else:
                        # 2025 IRS Schedule D Tax Worksheet (47 lines)
                        sd_1 = line_15 + amt_2c if uses_feitw else line_15
                        sd_2 = field(context, "federal.source_documents.f1040s.page_2.field_3", type="money", blank="zero")
                        sd_3 = f4952_4g if (f4952_4g is not None and f4952_4g > dollars(0)) else dollars(0)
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
                        if sched_d_not_req:
                            sd_7 = max(dollars(0), field(context, "federal.source_documents.f1040s.page_2.field_23", type="money", blank="zero"))
                        elif both_gains:
                            sd_7 = min(net_lt, net_cap)
                        else:
                            sd_7 = dollars(0)
                        sd_8 = min(sd_3, sd_4)
                        sd_9 = max(dollars(0), sd_7 - sd_8)
                        if uses_feitw:
                            sd_excess = sd_6 + sd_9 - line_15
                            if sd_excess > dollars(0):
                                sd_red9 = min(sd_9, sd_excess)
                                sd_9 = sd_9 - sd_red9
                                sd_6 = max(dollars(0), sd_6 - (sd_excess - sd_red9))
                        sd_10 = sd_6 + sd_9
                        sd_11 = l18_sr + l19_sr
                        sd_12 = min(sd_9, sd_11)
                        sd_13 = sd_10 - sd_12
                        sd_14 = max(dollars(0), sd_1 - sd_13)
                        if status in ("married_filing_jointly", "qualifying_surviving_spouse"):
                            sd_15 = dollars(96700)
                            sd_19_cap = dollars(394600)
                            sd_26 = dollars(600050)
                        elif status == "head_of_household":
                            sd_15 = dollars(64750)
                            sd_19_cap = dollars(197300)
                            sd_26 = dollars(566700)
                        elif status == "married_filing_separately":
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
                                if l19_sr > dollars(0):
                                    sd_35 = min(sd_9, l19_sr)
                                    sd_36 = sd_10 + sd_21
                                    sd_37 = sd_1
                                    sd_38 = max(dollars(0), sd_36 - sd_37)
                                    sd_39 = max(dollars(0), sd_35 - sd_38)
                                    sd_40 = round_cents(sd_39 * 0.25)
                                if l18_sr > dollars(0):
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
                                sd_t = lookup(context, "federal.form1040sr.tax_table", keys=[sd_amt, status], type="money", column="tax")
                            else:
                                sd_m = lookup(context, "federal.form1040sr.tax_computation_worksheet", keys=[status, sd_amt], type="rate", column="multiplication_amount")
                                sd_s = lookup(context, "federal.form1040sr.tax_computation_worksheet", keys=[status, sd_amt], type="money", column="subtraction_amount")
                                sd_t = round_cents(sd_amt * sd_m - sd_s) if (sd_m is not None and sd_s is not None) else dollars(0)
                            if sd_t is None:
                                sd_t = dollars(0)
                            if sd_slot == "44":
                                sd_44 = sd_t
                            else:
                                sd_46 = sd_t
                        sd_45 = sd_31 + sd_34 + sd_40 + sd_43 + sd_44
                        tax_line_4 = min(sd_45, sd_46)
                else:
                    qdiv = field(context, "federal.source_documents.f1040s.page_2.field_3", type="money", blank="zero")
                    if sched_d_not_req:
                        cg_dist = max(dollars(0), field(context, "federal.source_documents.f1040s.page_2.field_23", type="money", blank="zero"))
                    elif both_gains:
                        cg_dist = min(net_lt, net_cap)
                    else:
                        cg_dist = dollars(0)

                    q1 = line_15 + amt_2c if uses_feitw else line_15
                    q2 = qdiv
                    q3 = cg_dist
                    if uses_feitw:
                        excess = q2 + q3 - line_15
                        if excess > dollars(0):
                            red3 = min(q3, excess)
                            q3 = q3 - red3
                            q2 = max(dollars(0), q2 - (excess - red3))
                    q4 = q2 + q3
                    if q4 > dollars(0):
                        q5 = max(dollars(0), q1 - q4)

                        if status in ("single", "married_filing_separately"):
                            q6 = dollars(48350)
                        elif status in ("married_filing_jointly", "qualifying_surviving_spouse"):
                            q6 = dollars(96700)
                        else:
                            q6 = dollars(64750)

                        q7 = min(q1, q6)
                        q8 = min(q5, q7)
                        q9 = q7 - q8
                        q10 = min(q1, q4)
                        q11 = q9
                        q12 = q10 - q11

                        if status == "single":
                            q13 = dollars(533400)
                        elif status == "married_filing_separately":
                            q13 = dollars(300000)
                        elif status in ("married_filing_jointly", "qualifying_surviving_spouse"):
                            q13 = dollars(600050)
                        else:
                            q13 = dollars(566700)

                        q14 = min(q1, q13)
                        q15 = q5 + q9
                        q16 = max(dollars(0), q14 - q15)
                        q17 = min(q12, q16)
                        q18 = round_cents(q17 * 0.15)
                        q19 = q9 + q17
                        q20 = q10 - q19
                        q21 = round_cents(q20 * 0.20)

                        if q5 < dollars(100000):
                            q22 = lookup(
                                context,
                                "federal.form1040sr.tax_table",
                                keys=[q5, status],
                                type="money",
                                column="tax"
                            )
                            if q22 is None:
                                q22 = dollars(0)
                        else:
                            rate5 = lookup(
                                context,
                                "federal.form1040sr.tax_computation_worksheet",
                                keys=[status, q5],
                                type="rate",
                                column="multiplication_amount"
                            )
                            sub5 = lookup(
                                context,
                                "federal.form1040sr.tax_computation_worksheet",
                                keys=[status, q5],
                                type="money",
                                column="subtraction_amount"
                            )
                            q22 = (
                                round_cents(q5 * rate5 - sub5)
                                if rate5 is not None and sub5 is not None
                                else dollars(0)
                            )

                        q23 = q18 + q21 + q22

                        if q1 < dollars(100000):
                            q24 = lookup(
                                context,
                                "federal.form1040sr.tax_table",
                                keys=[q1, status],
                                type="money",
                                column="tax"
                            )
                            if q24 is None:
                                q24 = dollars(0)
                        else:
                            rate1 = lookup(
                                context,
                                "federal.form1040sr.tax_computation_worksheet",
                                keys=[status, q1],
                                type="rate",
                                column="multiplication_amount"
                            )
                            sub1 = lookup(
                                context,
                                "federal.form1040sr.tax_computation_worksheet",
                                keys=[status, q1],
                                type="money",
                                column="subtraction_amount"
                            )
                            q24 = (
                                round_cents(q1 * rate1 - sub1)
                                if rate1 is not None and sub1 is not None
                                else dollars(0)
                            )

                        tax_line_4 = min(q23, q24)
                    else:
                        if q1 < dollars(100000):
                            tax_line_4 = lookup(
                                context,
                                "federal.form1040sr.tax_table",
                                keys=[q1, status],
                                type="money",
                                column="tax"
                            )
                            if tax_line_4 is None:
                                tax_line_4 = dollars(0)
                        else:
                            rate_val = lookup(
                                context,
                                "federal.form1040sr.tax_computation_worksheet",
                                keys=[status, q1],
                                type="rate",
                                column="multiplication_amount"
                            )
                            sub_val = lookup(
                                context,
                                "federal.form1040sr.tax_computation_worksheet",
                                keys=[status, q1],
                                type="money",
                                column="subtraction_amount"
                            )
                            tax_line_4 = (
                                round_cents(q1 * rate_val - sub_val)
                                if rate_val is not None and sub_val is not None
                                else dollars(0)
                            )

                if uses_feitw:
                    if amt_2c < dollars(100000):
                        tax_2c = lookup(
                            context,
                            "federal.form1040sr.tax_table",
                            keys=[amt_2c, status],
                            type="money",
                            column="tax"
                        )
                        if tax_2c is None:
                            tax_2c = dollars(0)
                    else:
                        mult_2c = lookup(
                            context,
                            "federal.form1040sr.tax_computation_worksheet",
                            keys=[status, amt_2c],
                            type="rate",
                            column="multiplication_amount"
                        )
                        sub_2c = lookup(
                            context,
                            "federal.form1040sr.tax_computation_worksheet",
                            keys=[status, amt_2c],
                            type="money",
                            column="subtraction_amount"
                        )
                        tax_2c = (
                            round_cents(amt_2c * mult_2c - sub_2c)
                            if mult_2c is not None and sub_2c is not None
                            else dollars(0)
                        )
                    base_tax = max(dollars(0), tax_line_4 - tax_2c)
                else:
                    base_tax = tax_line_4

    f8814_chk = field(context, "federal.source_documents.f1040s.page_2.field_45", type="boolean")
    if f8814_chk:
        f8814_tax = fact(context, "tax_from_form_8814", type="money", label="Tax from Form 8814")
        if f8814_tax is not None:
            base_tax = base_tax + f8814_tax

    f4972_chk = field(context, "federal.source_documents.f1040s.page_2.field_46", type="boolean")
    if f4972_chk:
        f4972_tax = fact(context, "tax_from_form_4972", type="money", label="Tax from Form 4972")
        if f4972_tax is not None:
            base_tax = base_tax + f4972_tax

    other_chk = field(context, "federal.source_documents.f1040s.page_2.field_47", type="boolean")
    if other_chk:
        other_tax = fact(context, "tax_from_other_forms_line_16", type="money", label="Tax from other forms for line 16")
        if other_tax is not None:
            base_tax = base_tax + other_tax

    return value(
        base_tax,
        evidence=[
            src_line,
            src_0063,
            src_0066,
            src_0068,
            src_c68_q6_single,
            src_c68_q6_mfj,
            src_c68_q6_hoh,
            src_c68_q13_single,
            src_c68_q13_mfs,
            src_c68_q13_mfj,
            src_c68_q13_hoh,
            src_c68_q18,
            src_c68_q21
        ]
    )

@field_rule(
    target="federal.source_documents.f1040s.page_2.field_50",
    type="money",
    mode="copied"
)
def amount_from_schedule_2_line_3(context):
    val = semantic_value(context, "total_tax_part_1", type="money")
    if val is None:
        return no_value(evidence=[embedded("Amount from Schedule 2, line 3 .")])
    return value(val, evidence=[embedded("Amount from Schedule 2, line 3 .")])


@field_rule(
    target="federal.source_documents.f1040s.page_2.field_51",
    type="money",
    mode="calculated",
    provides="tax_before_credits"
)
def tax_before_credits(context):
    line_16 = field(context, "federal.source_documents.f1040s.page_2.field_49", type="money")
    line_17 = field(context, "federal.source_documents.f1040s.page_2.field_50", type="money", blank="zero")
    source = embedded("Add lines 16 and 17")
    if line_16 is None:
        return no_value(evidence=[source])
    total = line_16 + line_17
    return value(total, evidence=[source])


@field_rule(
    target="federal.source_documents.f1040s.page_2.field_52",
    type="money",
    mode="copied"
)
def child_tax_credit_or_credit_for_other_dependents(context):
    val = semantic_value(context, "child_tax_credit_and_credit_for_other_dependents", type="money")
    if val is None:
        return no_value(
            evidence=[
                embedded("Child tax credit or credit for other dependents from Schedule 8812"),
                instruction(
                    "federal.source_documents.i1040gi.section_0069",
                    "See Schedule 8812 and its instruc-\ntions for information on figuring and\nclaiming any child tax credit and credit\nfor other dependents that you may quali-\nfy to claim."
                )
            ]
        )
    return value(
        val,
        evidence=[
            embedded("Child tax credit or credit for other dependents from Schedule 8812"),
            instruction(
                "federal.source_documents.i1040gi.section_0069",
                "See Schedule 8812 and its instruc-\ntions for information on figuring and\nclaiming any child tax credit and credit\nfor other dependents that you may quali-\nfy to claim."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_2.field_53",
    type="money",
    mode="copied"
)
def amount_from_schedule_3_line_8(context):
    val = semantic_value(context, "additional_nonrefundable_credits", type="money")
    if val is None:
        return no_value(evidence=[embedded("Amount from Schedule 3, line 8")])
    return value(val, evidence=[embedded("Amount from Schedule 3, line 8")])


@field_rule(
    target="federal.source_documents.f1040s.page_2.field_54",
    type="money",
    mode="calculated",
    provides="total_nonrefundable_credits"
)
def total_nonrefundable_credits(context):
    line_19 = field(context, "federal.source_documents.f1040s.page_2.field_52", type="money", blank="zero")
    line_20 = field(context, "federal.source_documents.f1040s.page_2.field_53", type="money", blank="zero")

    total = line_19 + line_20
    return value(total, evidence=[embedded("Add lines 19 and 20")])

@field_rule(
    target="federal.source_documents.f1040s.page_2.field_55",
    type="money",
    mode="calculated",
    provides="tax_after_nonrefundable_credits"
)
def tax_after_nonrefundable_credits(context):
    line_18 = field(context, "federal.source_documents.f1040s.page_2.field_51", type="money")
    line_21 = field(context, "federal.source_documents.f1040s.page_2.field_54", type="money", blank="zero")
    source = embedded("Subtract line 21 from line 18. If zero or less, enter -0-")
    if line_18 is None:
        return no_value(evidence=[source])
    res = max(dollars(0), line_18 - line_21)
    return value(res, evidence=[source])


@field_rule(
    target="federal.source_documents.f1040s.page_2.field_56",
    type="money",
    mode="copied"
)
def other_taxes_from_schedule_2_line_21(context):
    source = embedded("Other taxes, including self-employment tax, from Schedule 2, line 21")
    val = semantic_value(context, "total_other_taxes", type="money")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])


@field_rule(
    target="federal.source_documents.f1040s.page_2.field_57",
    type="money",
    mode="calculated",
    provides="total_tax"
)
def total_tax(context):
    line_22 = field(context, "federal.source_documents.f1040s.page_2.field_55", type="money")
    line_23 = field(context, "federal.source_documents.f1040s.page_2.field_56", type="money", blank="zero")
    source = embedded("Add lines 22 and 23. This is your total tax")
    if line_22 is None:
        return no_value(evidence=[source])
    total = line_22 + line_23
    return value(total, evidence=[source])

@field_rule(target="federal.source_documents.f1040s.page_3.field_1", type="money", mode="user_entry")
def line_25a_withheld_w2(context):
    val = fact(
        context,
        "federal_income_tax_withheld_w2",
        type="money",
        label="Federal income tax withheld from Form(s) W-2",
        description="Total federal income tax withheld shown in box 2 of all your Forms W-2.",
    )
    return value(val, evidence=[
        embedded("a Form(s) W-2"),
        instruction(
            "federal.source_documents.i1040gi.section_0070",
            "Add the amounts shown as federal in-\ncome tax withheld on your Form(s)\nW-2. Enter the total on line 25a.",
        ),
    ])


@field_rule(target="federal.source_documents.f1040s.page_3.field_2", type="money", mode="user_entry")
def line_25b_withheld_1099(context):
    val = fact(
        context,
        "federal_income_tax_withheld_1099",
        type="money",
        label="Federal income tax withheld from Form(s) 1099",
        description="Federal income tax withheld on Forms 1099-R (box 4), other Forms 1099 (box 4), SSA-1099 (box 6), and RRB-1099 (box 10).",
    )
    return value(val, evidence=[
        embedded("b Form(s) 1099"),
        instruction(
            "federal.source_documents.i1040gi.section_0070",
            "Include on line 25b any federal income\ntax withheld on your Form(s) 1099-R.",
        ),
    ])


@field_rule(target="federal.source_documents.f1040s.page_3.field_3", type="money", mode="calculated",
            provides="federal_income_tax_withheld_other_forms")
def line_25c_withheld_other_forms(context):
    amt_8959 = semantic_value(context, "total_additional_medicare_tax_withholding", type="money", blank="zero")
    other = fact(
        context,
        "federal_income_tax_withheld_other_forms_excluding_form_8959",
        type="money",
        label="Other federal tax withheld (W-2G, Schedule K-1, 1042-S, 8805, 8288-A)",
        description="Federal income tax withheld shown on Forms W-2G, Schedules K-1, Forms 1042-S, 8805, or 8288-A. Do not include Additional Medicare Tax withholding from Form 8959, line 24.",
    )
    if amt_8959 is None:
        amt_8959 = dollars(0)
    if other is None:
        other = dollars(0)
    return value(amt_8959 + other, evidence=[
        embedded("Other forms (see instructions)"),
        instruction(
            "federal.source_documents.i1040gi.section_0070",
            "Include the amount shown on\nForm 8959, line 24, in the total on\nline 25c.",
        ),
        instruction(
            "federal.source_documents.i1040gi.section_0070",
            "Federal income tax withheld that is\nshown on a Schedule K-1.",
        ),
    ])


@field_rule(target="federal.source_documents.f1040s.page_3.field_4", type="money", mode="calculated",
            provides="total_federal_income_tax_withheld")
def line_25d_total_withheld(context):
    a = field(context, "federal.source_documents.f1040s.page_3.field_1", type="money", blank="zero")
    b = field(context, "federal.source_documents.f1040s.page_3.field_2", type="money", blank="zero")
    c = field(context, "federal.source_documents.f1040s.page_3.field_3", type="money", blank="zero")
    return value(a + b + c, evidence=[embedded("d Add lines 25a through 25c")])

@field_rule(
    target="federal.source_documents.f1040s.page_3.field_5",
    type="money",
    mode="user_entry"
)
def estimated_tax_payments(context):
    val = fact(
        context,
        "estimated_tax_payments",
        type="money",
        label="2025 estimated tax payments and amount applied from 2024 return"
    )
    return value(
        val,
        evidence=[
            embedded("2025 estimated tax payments and amount applied from 2024 return"),
            instruction(
                "federal.source_documents.i1040gi.section_0070",
                "Enter any estimated federal income tax\npayments you made for 2025."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_3.field_6",
    type="text",
    mode="user_entry"
)
def estimated_tax_payments_former_spouse_ssn(context):
    val = fact(
        context,
        "estimated_tax_payments_former_spouse_ssn",
        type="text",
        label="If you made estimated tax payments with your former spouse in 2025, enter their SSN (see instructions):"
    )
    return value(
        val,
        evidence=[
            embedded("enter their SSN (see instructions):"),
            instruction(
                "federal.source_documents.i1040gi.section_0070",
                "enter your former spouse’s SSN\nin the space provided on line 26."
            )
        ]
    )

@field_rule(target="federal.source_documents.f1040s.page_3.field_7", type="money", mode="calculated",
            provides="earned_income_credit")
def earned_income_credit_line_27a(context):
    src_line = embedded("27a Earned income credit (EIC)")
    src_27c = embedded("c If you do not want to claim the EIC, check here")
    src_stop = instruction("federal.source_documents.i1040gi.section_0071", "You can’t take the credit.")
    src_t3 = instruction("federal.source_documents.i1040gi.section_0071", "$61,555 ($68,675 if married filing jointly)")
    src_t2 = instruction("federal.source_documents.i1040gi.section_0071", "$57,310 ($64,430 if married filing jointly)")
    src_t1 = instruction("federal.source_documents.i1040gi.section_0071", "$50,434 ($57,554 if married filing jointly)")
    src_t0 = instruction("federal.source_documents.i1040gi.section_0071", "$19,104 ($26,214 if married filing jointly)")
    src_3plus = instruction("federal.source_documents.i1040gi.section_0071", "3 or more qualifying children who have valid SSNs")
    src_2kids = instruction("federal.source_documents.i1040gi.section_0071", "2 qualifying children who have valid SSNs")
    src_inv = instruction("federal.source_documents.i1040gi.section_0071", "2. Is your investment income more than $11,950?")
    src_church = instruction("federal.source_documents.i1040gi.section_0071", "church employee income of $108.28")
    src_s5_3 = instruction("federal.source_documents.i1040gi.section_0071", "3. Subtract line 2 from line 1")
    src_s5_5 = instruction("federal.source_documents.i1040gi.section_0071", "5. Add lines 3 and 4.")
    src_nra = instruction("federal.source_documents.i1040gi.section_0072", "Nonresident aliens. If you checked the box in the Filing Status")
    src_po0 = instruction("federal.source_documents.i1040gi.section_0073", "$10,620 ($17,730 if married ﬁling jointly)")
    src_po1 = instruction("federal.source_documents.i1040gi.section_0073", "$23,350 ($30,470 if married ﬁling jointly)")
    src_a6 = instruction("federal.source_documents.i1040gi.section_0073", "Then, enter the smaller amount on line 6.")
    src_b1e = instruction("federal.source_documents.i1040gi.section_0074", "Subtract line 1d from line 1c.")
    src_b4b = instruction("federal.source_documents.i1040gi.section_0074", "Combine lines 1e, 2c, 3, and 4a. This is your total earned income.")
    src_b11 = instruction("federal.source_documents.i1040gi.section_0074", "Then, enter the smaller amount on line 11.")

    declined = field(context, "federal.source_documents.f1040s.page_3.field_9", type="boolean")
    if declined:
        return no_value(evidence=[src_line, src_27c])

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
        }
    )
    if status is None:
        return no_value(evidence=[src_line])
    mfj = status == "married_filing_jointly"
    if mfj:
        table_status = "married_filing_jointly"
    else:
        table_status = "single_head_of_household_or_qualifying_surviving_spouse"

    agi = field(context, "federal.source_documents.f1040s.page_2.field_31", type="money")
    if agi is None:
        return no_value(evidence=[src_line])

    has_child = fact(context, "eic_has_qualifying_child", type="boolean",
                     label="Do you have a qualifying child for the EIC?",
                     description="A child who meets the relationship, age, joint return, and residency tests for the EIC, even if the child doesn't have a valid SSN.")
    ck = 0
    if has_child:
        cnt = fact(context, "eic_qualifying_children_with_valid_ssn_count", type="whole_number",
                   label="Number of EIC qualifying children with valid SSNs")
        if cnt is not None:
            ck = min(cnt, 3)

    if ck >= 3:
        limit = dollars(68675) if mfj else dollars(61555)
    elif ck == 2:
        limit = dollars(64430) if mfj else dollars(57310)
    elif ck == 1:
        limit = dollars(57554) if mfj else dollars(50434)
    else:
        limit = dollars(26214) if mfj else dollars(19104)
    if ck >= 1:
        po_start = dollars(30470) if mfj else dollars(23350)
    else:
        po_start = dollars(17730) if mfj else dollars(10620)

    # Step 1
    if not (agi < limit):
        return no_value(evidence=[src_line, src_stop, src_t3, src_t2, src_t1, src_t0, src_3plus, src_2kids])
    ssn_ok = fact(context, "eic_valid_ssn_taxpayer_and_spouse", type="boolean",
                  label="Do you (and your spouse if filing jointly) have SSNs valid for the EIC?",
                  description="Issued on or before the due date of your 2025 return (including extensions) and valid for employment.")
    if not ssn_ok:
        return no_value(evidence=[src_line, src_stop])
    f2555 = fact(context, "form_2555_filed", type="boolean",
                 label="Claimed foreign earned income exclusion or deduction on Form 2555")
    if f2555:
        return no_value(evidence=[src_line, src_stop])
    nra = fact(context, "nonresident_alien_any_part_of_year_indicator", type="boolean",
               label="Were you or your spouse a nonresident alien for any part of 2025?")
    if nra:
        treat = field(context, "federal.source_documents.f1040s.page_1.field_42", type="boolean")
        if not treat:
            return no_value(evidence=[src_line, src_nra])

    # Step 2
    l2a = field(context, "federal.source_documents.f1040s.page_2.field_1", type="money", blank="zero")
    l2b = field(context, "federal.source_documents.f1040s.page_2.field_2", type="money", blank="zero")
    l3b = field(context, "federal.source_documents.f1040s.page_2.field_4", type="money", blank="zero")
    l7a = field(context, "federal.source_documents.f1040s.page_2.field_23", type="money", blank="zero")
    investment = l2a + l2b + l3b + max(dollars(0), l7a)
    if investment > dollars(11950):
        f4797 = fact(context, "filing_form_4797_indicator", type="boolean",
                     label="Does Form 1040 line 7a include an amount from Form 4797?")
        if not f4797:
            return no_value(evidence=[src_line, src_inv, src_stop])
        ws1 = fact(context, "eic_pub_596_worksheet_1_allows_credit", type="boolean",
                   label="Does Worksheet 1 in Pub. 596 show you can take the EIC?",
                   description="Result of Worksheet 1 in Publication 596 (external publication).")
        if not ws1:
            return no_value(evidence=[src_line, src_inv, src_stop])
    else:
        sched_e = fact(context, "eic_schedule_e_rental_form_8814_or_passive_indicator", type="boolean",
                       label="Are you filing Schedule E, reporting personal property rental income, filing Form 8814, or have passive activity income or loss?")
        if sched_e:
            ws1 = fact(context, "eic_pub_596_worksheet_1_allows_credit", type="boolean",
                       label="Does Worksheet 1 in Pub. 596 show you can take the EIC?",
                       description="Result of Worksheet 1 in Publication 596 (external publication).")
            if not ws1:
                return no_value(evidence=[src_line, src_stop])

    # Steps 3 and 4
    married = False
    if status == "married_filing_separately":
        married = True
    elif status == "head_of_household":
        is_married = fact(context, "taxpayer_is_married_indicator", type="boolean",
                          label="Were you married at the end of 2025?")
        if is_married:
            married = True

    if has_child:
        if not mfj:
            if married:
                separated = field(context, "federal.source_documents.f1040s.page_1.field_87", type="boolean")
                if not separated:
                    return no_value(evidence=[src_line, src_stop])
            qc_other = fact(context, "taxpayer_could_be_qualifying_child_of_another_indicator", type="boolean",
                            label="Could you be a qualifying child of another person for 2025?")
            if qc_other:
                return no_value(evidence=[src_line, src_stop])
    else:
        if married:
            return no_value(evidence=[src_line, src_stop])
        age_ok = fact(context, "eic_age_25_to_64_taxpayer_or_spouse_indicator", type="boolean",
                      label="Were you (or your spouse if filing jointly) at least age 25 but under 65 at the end of 2025?")
        if age_ok is None:
            age_ok = fact(context, "eic_taxpayer_or_spouse_age_25_to_64", type="boolean",
                          label="Were you (or your spouse if filing jointly) at least age 25 but under 65 at the end of 2025?")
        if not age_ok:
            return no_value(evidence=[src_line, src_stop])
        home_us = field(context, "federal.source_documents.f1040s.page_1.field_32", type="boolean")
        if not home_us:
            return no_value(evidence=[src_line, src_stop])
        qc_other = fact(context, "taxpayer_could_be_qualifying_child_of_another_indicator", type="boolean",
                        label="Could you be a qualifying child of another person for 2025?")
        if qc_other:
            return no_value(evidence=[src_line, src_stop])
        claimed = field(context, "federal.source_documents.f1040s.page_2.field_32", type="boolean")
        if claimed:
            return no_value(evidence=[src_line, src_stop])
        if mfj:
            spouse_claimed = field(context, "federal.source_documents.f1040s.page_2.field_33", type="boolean")
            if spouse_claimed:
                return no_value(evidence=[src_line, src_stop])
            spouse_qc_other = fact(context, "eic_spouse_could_be_qualifying_child_of_another", type="boolean",
                                   label="Could your spouse be a qualifying child of another person for 2025?")
            if spouse_qc_other:
                return no_value(evidence=[src_line, src_stop])

    # Step 5 earned income
    clergy = field(context, "federal.source_documents.f1040s.page_3.field_8", type="boolean")
    line1 = field(context, "federal.source_documents.f1040s.page_1.field_98", type="money", blank="zero")
    if clergy:
        clergy_amt = fact(context, "clergy_wages_also_reported_on_schedule_se_line_2", type="money",
                          label="Amount of line 1z also reported on Schedule SE, Part I, line 2")
        if clergy_amt is not None:
            line1 = line1 - clergy_amt
    church = fact(context, "church_employee_income", type="money",
                  label="Church employee income from Form W-2 (Schedule SE, line 5a)")
    church_se = dollars(0)
    if church is not None and church >= dollars(108.28):
        church_se = church
        line1 = line1 - church_se
    include_mw = election(context, "include_medicaid_waiver_payments_in_eic_earned_income",
                          label="Include nontaxable Medicaid waiver payments in earned income for the EIC?")
    line2 = dollars(0)
    if not include_mw:
        mw = fact(context, "nontaxable_medicaid_waiver_payments", type="money",
                  label="Nontaxable Medicaid waiver payments excluded on Schedule 1, line 8s")
        if mw is not None:
            line2 = mw
    line3 = line1 - line2
    line4 = field(context, "federal.source_documents.f1040s.page_1.field_97", type="money", blank="zero")
    earned = line3 + line4

    se_tax = semantic_value(context, "self_employment_tax", type="money")
    sched_c_val = semantic_value(context, "net_profit_or_loss", type="money")
    sched_f_val = semantic_value(context, "net_farm_profit_or_loss", type="money")
    has_se_schedule = se_tax is not None or sched_c_val is not None or sched_f_val is not None
    statutory = fact(context, "statutory_employee", type="boolean",
                     label="Are you filing Schedule C as a statutory employee?")
    if has_se_schedule or clergy or church_se > dollars(0) or statutory:
        use_b = True
    else:
        self_emp = fact(context, "self_employed_any_time_in_year_indicator", type="boolean",
                        label="Were you self-employed at any time in 2025?")
        use_b = bool(self_emp)

    if not use_b:
        # Worksheet A
        if not (earned < limit):
            return no_value(evidence=[src_line, src_stop, src_t3, src_t2, src_t1, src_t0, src_3plus, src_2kids])
        credit2 = lookup(context, "federal.form1040sr.eic_table", keys=[earned, table_status, ck],
                         type="money", column="credit")
        if credit2 is None or credit2 <= dollars(0):
            return no_value(evidence=[src_line, src_stop])
        if agi == earned or agi < po_start:
            final = credit2
        else:
            credit5 = lookup(context, "federal.form1040sr.eic_table", keys=[agi, table_status, ck],
                             type="money", column="credit")
            if credit5 is None:
                credit5 = dollars(0)
            final = min(credit5, credit2)
        if final <= dollars(0):
            return no_value(evidence=[src_line, src_stop])
        return value(final, evidence=[src_line, src_s5_3, src_s5_5, src_po0, src_po1, src_a6,
                                      src_t3, src_t2, src_t1, src_t0, src_3plus, src_2kids,
                                      src_inv, src_church])

    # Worksheet B
    se_tax = semantic_value(context, "self_employment_tax", type="money")
    if se_tax is not None and se_tax > dollars(0):
        b1a = semantic_value(context, "net_earnings_from_self_employment_before_adjustments", type="money", blank="zero")
        b4b = semantic_value(context, "self_employment_income_optional_methods_total", type="money", blank="zero")
        b1c = b1a + b4b + church_se
        b1d = semantic_value(context, "deductible_part_of_self_employment_tax", type="money", blank="zero")
        part1 = b1c - b1d
        part2 = dollars(0)
    else:
        part1 = dollars(0)
        farm = semantic_value(context, "net_farm_profit_or_loss", type="money", blank="zero")
        if statutory:
            nonfarm = dollars(0)
        else:
            nonfarm = semantic_value(context, "net_profit_or_loss", type="money", blank="zero")
        part2 = farm + nonfarm
    part3 = dollars(0)
    if statutory:
        stat_inc = fact(context, "gross_receipts_or_sales", type="money",
                        label="Schedule C, line 1 gross receipts reported as a statutory employee")
        if stat_inc is not None:
            part3 = stat_inc
    total_earned = part1 + part2 + part3 + earned
    if total_earned <= dollars(0):
        return no_value(evidence=[src_line, src_b4b, src_stop])
    if not (total_earned < limit):
        return no_value(evidence=[src_line, src_stop, src_t3, src_t2, src_t1, src_t0, src_3plus, src_2kids])
    credit7 = lookup(context, "federal.form1040sr.eic_table", keys=[total_earned, table_status, ck],
                     type="money", column="credit")
    if credit7 is None or credit7 <= dollars(0):
        return no_value(evidence=[src_line, src_stop])
    if agi == total_earned or agi < po_start:
        final = credit7
    else:
        credit10 = lookup(context, "federal.form1040sr.eic_table", keys=[agi, table_status, ck],
                          type="money", column="credit")
        if credit10 is None:
            credit10 = dollars(0)
        final = min(credit10, credit7)
    if final <= dollars(0):
        return no_value(evidence=[src_line, src_stop])
    return value(final, evidence=[src_line, src_b1e, src_b4b, src_b11, src_s5_3, src_s5_5,
                                  src_po0, src_po1, src_t3, src_t2, src_t1, src_t0, src_3plus,
                                  src_2kids, src_inv, src_church])


@field_rule(target="federal.source_documents.f1040s.page_3.field_8", type="boolean", mode="user_entry")
def clergy_filing_schedule_se_line_27b(context):
    val = fact(
        context,
        "clergy_filing_schedule_se_indicator",
        type="boolean",
        label="Clergy filing Schedule SE with wages also on line 1z?",
        description="Check if you are a minister, member of a religious order without a vow of poverty, or Christian Science practitioner filing Schedule SE, and Schedule SE line 2 includes an amount also reported on line 1z."
    )
    return value(val, evidence=[
        embedded("b Clergy filing Schedule SE (see instructions)"),
        instruction("federal.source_documents.i1040gi.section_0071",
                    "Check the box on line 27b if you are (1) a minister, member of a"),
    ])


@field_rule(target="federal.source_documents.f1040s.page_3.field_9", type="boolean", mode="user_entry")
def elect_not_to_claim_eic_line_27c(context):
    val = fact(
        context,
        "elect_not_to_claim_eic_indicator",
        type="boolean",
        label="Do you not want to claim the EIC (or were you told to check line 27c)?"
    )
    return value(val, evidence=[
        embedded("c If you do not want to claim the EIC, check here"),
        instruction("federal.source_documents.i1040gi.section_0071",
                    "Check the box on line 27c if you do not want to claim the"),
    ])

@field_rule(target="federal.source_documents.f1040s.page_3.field_10", type="boolean", mode="user_entry")
def do_not_want_to_claim_actc_line_28(context):
    val = fact(
        context,
        "do_not_want_to_claim_actc",
        type="boolean",
        label="Do you not want to claim the additional child tax credit (ACTC)?"
    )
    return value(val, evidence=[
        embedded("8812. If you do not want to claim the ACTC, check"),
        instruction(
            "federal.source_documents.i1040gi.section_0076",
            "If you do not want to claim the addi-\ntional child tax credit, check the box on\nline 28."
        ),
    ])


@field_rule(target="federal.source_documents.f1040s.page_3.field_11", type="money", mode="copied")
def additional_child_tax_credit_line_28(context):
    src_line = embedded("Additional child tax credit (ACTC) from Schedule")
    src_box = instruction(
        "federal.source_documents.i1040gi.section_0076",
        "If you do not want to claim the addi-\ntional child tax credit, check the box on\nline 28."
    )
    src_sched = instruction(
        "federal.source_documents.i1040gi.section_0076",
        "complete Schedule 8812 and attach it to\nyour Form 1040 or 1040-SR."
    )
    declined = field(context, "federal.source_documents.f1040s.page_3.field_10", type="boolean")
    if declined:
        return no_value(evidence=[src_line, src_box])
    val = semantic_value(context, "additional_child_tax_credit", type="money")
    if val is None:
        return no_value(evidence=[src_line, src_sched])
    return value(val, evidence=[src_line, src_sched])


@field_rule(target="federal.source_documents.f1040s.page_3.field_12", type="money", mode="copied")
def american_opportunity_credit_line_29(context):
    src_line = embedded("American opportunity credit from Form 8863, line 8 .")
    src_inst = instruction(
        "federal.source_documents.i1040gi.section_0077",
        "enter on line 29 the\namount, if any, from Form 8863, line 8."
    )
    val = semantic_value(context, "refundable_american_opportunity_credit", type="money")
    if val is None:
        return no_value(evidence=[src_line, src_inst])
    return value(val, evidence=[src_line, src_inst])


@field_rule(target="federal.source_documents.f1040s.page_3.field_13", type="money", mode="user_entry")
def refundable_adoption_credit_line_30(context):
    val = fact(
        context,
        "refundable_adoption_credit",
        type="money",
        label="Refundable adoption credit from Form 8839, line 13",
        description="Amount from your Form 8839 (external form), line 13."
    )
    return value(val, evidence=[
        embedded("Refundable adoption credit from Form 8839, line 13 ."),
        instruction(
            "federal.source_documents.i1040gi.section_0078",
            "enter on line 30 the amount from\nForm 8839, line 13."
        ),
    ])


@field_rule(target="federal.source_documents.f1040s.page_3.field_14", type="money", mode="copied")
def schedule_3_line_15_amount_line_31(context):
    src = embedded("Amount from Schedule 3, line 15")
    val = semantic_value(context, "other_payments_and_refundable_credits", type="money")
    if val is None:
        return no_value(evidence=[src])
    return value(val, evidence=[src])

@field_rule(
    target="federal.source_documents.f1040s.page_3.field_15",
    type="money",
    mode="calculated",
    provides="total_other_payments_and_refundable_credits"
)
def total_other_payments_and_refundable_credits(context):
    line_27a = field(context, "federal.source_documents.f1040s.page_3.field_7", type="money", blank="zero")
    line_28 = field(context, "federal.source_documents.f1040s.page_3.field_11", type="money", blank="zero")
    line_29 = field(context, "federal.source_documents.f1040s.page_3.field_12", type="money", blank="zero")
    line_30 = field(context, "federal.source_documents.f1040s.page_3.field_13", type="money", blank="zero")
    line_31 = field(context, "federal.source_documents.f1040s.page_3.field_14", type="money", blank="zero")

    total = line_27a + line_28 + line_29 + line_30 + line_31
    return value(
        total,
        evidence=[
            embedded("Add lines 27a, 28, 29, 30, and 31. These are your total other payments")
        ]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_3.field_16",
    type="money",
    mode="calculated",
    provides="total_payments"
)
def total_payments(context):
    line_25d = field(context, "federal.source_documents.f1040s.page_3.field_4", type="money", blank="zero")
    line_26 = field(context, "federal.source_documents.f1040s.page_3.field_5", type="money", blank="zero")
    line_32 = field(context, "federal.source_documents.f1040s.page_3.field_15", type="money", blank="zero")

    total = line_25d + line_26 + line_32
    return value(
        total,
        evidence=[
            embedded("Add lines 25d, 26, and 32. These are your total payments .")
        ]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_3.field_17",
    type="money",
    mode="calculated",
    provides="overpaid_amount"
)
def overpaid_amount(context):
    line_24 = field(context, "federal.source_documents.f1040s.page_2.field_57", type="money")
    line_33 = field(context, "federal.source_documents.f1040s.page_3.field_16", type="money")
    src = embedded("If line 33 is more than line 24, subtract line 24 from line 33. This is the")

    if line_24 is None or line_33 is None:
        return no_value(evidence=[src])

    if line_33 > line_24:
        return value(line_33 - line_24, evidence=[src])

    return no_value(evidence=[src])

@field_rule(
    target="federal.source_documents.f1040s.page_3.field_18",
    type="boolean",
    mode="user_entry"
)
def form_8888_attached(context):
    val = fact(
        context,
        "form_8888_attached_indicator",
        type="boolean",
        label="Amount of line 34 you want refunded to you. If Form 8888 is attached, check here"
    )
    return value(
        val,
        evidence=[
            embedded("check here 35a"),
            instruction(
                "federal.source_documents.i1040gi.section_0079",
                "Check the box on line 35a and at-\ntach Form 8888 if you want to split the\ndirect deposit of your refund into more\nthan one account."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_3.field_19",
    type="money",
    mode="calculated",
    provides="refund_amount",
)
def refund_amount(context):
    ev = [
        embedded("35a"),
        instruction(
            "federal.source_documents.i1040gi.section_0079",
            "To directly deposit the amount shown\non line 35a to your checking, savings,\nhealth savings, brokerage, or other simi-\nlar account"
        ),
    ]
    line_34 = field(context, "federal.source_documents.f1040s.page_3.field_17", type="money")
    if line_34 is None or line_34 <= dollars(0):
        return no_value(evidence=ev)
    line_36 = field(context, "federal.source_documents.f1040s.page_3.field_24", type="money", blank="zero")
    line_38 = field(context, "federal.source_documents.f1040s.page_3.field_26", type="money", blank="zero")
    if line_38 > line_34:
        return value(dollars(0), evidence=ev)
    return value(max(dollars(0), line_34 - line_36 - line_38), evidence=ev)


@field_rule(
    target="federal.source_documents.f1040s.page_3.field_20",
    type="text",
    mode="user_entry"
)
def direct_deposit_routing_number(context):
    val = fact(
        context,
        "direct_deposit_routing_number",
        type="text",
        label="Routing number"
    )
    return value(
        val,
        evidence=[
            embedded("b Routing number"),
            instruction(
                "federal.source_documents.i1040gi.section_0079",
                "The routing number must be nine digits."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_3.field_21",
    type="choice",
    mode="choice"
)
def direct_deposit_account_type_checking(context):
    line_35a = field(context, "federal.source_documents.f1040s.page_3.field_19", type="money")
    if line_35a is None or line_35a <= dollars(0):
        return no_value(evidence=[embedded("Checking")])
    selected = choice(
        context,
        "direct_deposit_account_type",
        label="c Type: Checking",
        options={
            "checking": "Checking",
            "savings": "Savings",
        }
    )
    if selected == 'checking':
        return value('checking', evidence=[
            embedded("Checking"),
            embedded("c Type:"),
            instruction(
                "federal.source_documents.i1040gi.section_0079",
                "Check the appropriate box for the type\nof account."
            )
        ])
    return no_value(evidence=[
            embedded("Checking"),
            embedded("c Type:"),
            instruction(
                "federal.source_documents.i1040gi.section_0079",
                "Check the appropriate box for the type\nof account."
            )
        ])


@field_rule(
    target="federal.source_documents.f1040s.page_3.field_22",
    type="choice",
    mode="choice"
)
def direct_deposit_account_type_savings(context):
    line_35a = field(context, "federal.source_documents.f1040s.page_3.field_19", type="money")
    if line_35a is None or line_35a <= dollars(0):
        return no_value(evidence=[embedded("Savings")])
    selected = choice(
        context,
        "direct_deposit_account_type",
        label="c Type: Checking",
        options={
            "checking": "Checking",
            "savings": "Savings",
        }
    )
    if selected == 'savings':
        return value('savings', evidence=[
            embedded("Savings"),
            embedded("c Type:"),
            instruction(
                "federal.source_documents.i1040gi.section_0079",
                "Check the appropriate box for the type\nof account."
            )
        ])
    return no_value(evidence=[
            embedded("Savings"),
            embedded("c Type:"),
            instruction(
                "federal.source_documents.i1040gi.section_0079",
                "Check the appropriate box for the type\nof account."
            )
        ])


@field_rule(
    target="federal.source_documents.f1040s.page_3.field_23",
    type="text",
    mode="user_entry"
)
def direct_deposit_account_number(context):
    val = fact(
        context,
        "direct_deposit_account_number",
        type="text",
        label="Account number"
    )
    return value(
        val,
        evidence=[
            embedded("d Account number"),
            instruction(
                "federal.source_documents.i1040gi.section_0079",
                "The account number can be up to 17\ncharacters (both numbers and letters)."
            )
        ]
    )

@field_rule(target='federal.source_documents.f1040s.page_3.field_24', type='money', mode='user_entry')
def amount_applied_to_estimated_tax(context):
    ev = [embedded('Amount of line 34 you want applied to your 2026'), embedded('estimated tax'), instruction('federal.source_documents.i1040gi.section_0079', 'Enter on line 36 the amount, if any, of\nthe overpayment on line 34 you want\napplied to your 2026 estimated tax.')]
    val = fact(context, 'amount_applied_to_estimated_tax', type='money', label='Amount of line 34 you want applied to your 2026 estimated tax')
    if val is None:
        return no_value(evidence=ev)
    line_34 = field(context, 'federal.source_documents.f1040s.page_3.field_17', type='money', blank='zero')
    line_38 = field(context, 'federal.source_documents.f1040s.page_3.field_26', type='money', blank='zero')
    avail = max(dollars(0), line_34 - line_38)
    return value(min(max(dollars(0), val), avail), evidence=ev)

@field_rule(target='federal.source_documents.f1040s.page_3.field_25', type='money', mode='calculated', provides='amount_you_owe')
def amount_you_owe(context):
    line_24 = field(context, 'federal.source_documents.f1040s.page_2.field_57', type='money')
    line_33 = field(context, 'federal.source_documents.f1040s.page_3.field_16', type='money')
    line_38 = field(context, 'federal.source_documents.f1040s.page_3.field_26', type='money', blank='zero')
    src_form = embedded('Subtract line 33 from line 24. This is the amount you owe.')
    src_penalty = instruction('federal.source_documents.i1040gi.section_0080', 'Include any estimated tax penalty from\nline 38 in the amount you enter on\nline 37.')
    src_add = instruction('federal.source_documents.i1040gi.section_0080', 'Add the\npenalty to any tax due and enter the total\non line 37.')
    src_overpay = instruction('federal.source_documents.i1040gi.section_0080', 'If the penalty is more than the over-\npayment on line 34, enter -0- on lines\n35a and 36. Then, subtract line 34 from\nline 38 and enter the result on line 37.')
    evidence = [src_form, src_penalty, src_add, src_overpay]
    if line_24 is None or line_33 is None:
        return no_value(evidence=[src_form, src_penalty, src_add, src_overpay])
    if line_24 > line_33:
        tax_due = line_24 - line_33
        owed = tax_due + line_38
        return value(owed, evidence=[src_form, src_penalty, src_add, src_overpay])
    overpayment = line_33 - line_24
    if line_38 > overpayment:
        owed = line_38 - overpayment
        return value(owed, evidence=[src_form, src_penalty, src_add, src_overpay])
    return no_value(evidence=[src_form, src_penalty, src_add, src_overpay])

@field_rule(target='federal.source_documents.f1040s.page_3.field_26', type='money', mode='user_entry')
def estimated_tax_penalty(context):
    val = fact(context, 'estimated_tax_penalty', type='money', label='Estimated tax penalty (see instructions)')
    return value(val, evidence=[embedded('Estimated tax penalty (see instructions)'), instruction('federal.source_documents.i1040gi.section_0080', 'Enter any penalty on line 38.')])

@field_rule(target='federal.source_documents.f1040s.page_3.field_27', type='choice', mode='choice')
def third_party_designee_yes(context):
    selected = choice(context, 'third_party_designee', label='Third Party Designee: Do you want to allow another person to discuss this return with the IRS? See instructions. Yes. Complete below.', options={'no': 'No', 'yes': 'Yes. Complete below.'})
    if selected == 'yes':
        return value('yes', evidence=[embedded('Do you want to allow another person to discuss this return with the IRS? See instructions.'), embedded('Yes. Complete below.'), instruction('federal.source_documents.i1040gi.section_0081', 'check the “Yes”\nbox in the “Third Party Designee” area\nof your return.')])
    return no_value(evidence=[embedded('Do you want to allow another person to discuss this return with the IRS? See instructions.'), embedded('Yes. Complete below.'), instruction('federal.source_documents.i1040gi.section_0081', 'check the “Yes”\nbox in the “Third Party Designee” area\nof your return.')])

@field_rule(target='federal.source_documents.f1040s.page_3.field_28', type='choice', mode='choice')
def third_party_designee_no(context):
    selected = choice(context, 'third_party_designee', label='Third Party Designee: Do you want to allow another person to discuss this return with the IRS? See instructions. No', options={'no': 'No', 'yes': 'Yes. Complete below.'})
    if selected == 'no':
        return value('no', evidence=[embedded('Do you want to allow another person to discuss this return with the IRS? See instructions.'), embedded('No'), instruction('federal.source_documents.i1040gi.section_0081', 'If you want to allow your preparer, a\nfriend, a family member, or any other\nperson you choose to discuss your 2025\ntax return with the IRS, check the “Yes”\nbox in the “Third Party Designee” area\nof your return.')])
    return no_value(evidence=[embedded('Do you want to allow another person to discuss this return with the IRS? See instructions.'), embedded('No'), instruction('federal.source_documents.i1040gi.section_0081', 'If you want to allow your preparer, a\nfriend, a family member, or any other\nperson you choose to discuss your 2025\ntax return with the IRS, check the “Yes”\nbox in the “Third Party Designee” area\nof your return.')])

@field_rule(
    target="federal.source_documents.f1040s.page_3.field_29",
    type="text",
    mode="user_entry"
)
def third_party_designee_name(context):
    val = fact(
        context,
        "third_party_designee_name",
        type="text",
        label="Designee’s name"
    )
    return value(
        val,
        evidence=[
            embedded("Designee’s name"),
            instruction(
                "federal.source_documents.i1040gi.section_0081",
                "Also enter the designee’s\nname, phone number, and any five digits\nthe designee chooses as their personal\nidentification number (PIN)."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_3.field_30",
    type="text",
    mode="user_entry"
)
def third_party_designee_phone_number(context):
    val = fact(
        context,
        "third_party_designee_phone_number",
        type="text",
        label="Phone no."
    )
    return value(
        val,
        evidence=[
            embedded("Phone no."),
            instruction(
                "federal.source_documents.i1040gi.section_0081",
                "Also enter the designee’s\nname, phone number, and any five digits\nthe designee chooses as their personal\nidentification number (PIN)."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_3.field_31",
    type="text",
    mode="user_entry"
)
def third_party_designee_pin(context):
    val = fact(
        context,
        "third_party_designee_pin",
        type="text",
        label="Personal identification number (PIN)"
    )
    return value(
        val,
        evidence=[
            embedded("Personal (PIN) identification number"),
            instruction(
                "federal.source_documents.i1040gi.section_0081",
                "Also enter the designee’s\nname, phone number, and any five digits\nthe designee chooses as their personal\nidentification number (PIN)."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_3.field_32",
    type="text",
    mode="user_entry"
)
def taxpayer_occupation(context):
    val = fact(
        context,
        "taxpayer_occupation",
        type="text",
        label="Your occupation"
    )
    return value(
        val,
        evidence=[
            embedded("Your occupation"),
            instruction(
                "federal.source_documents.i1040gi.section_0082",
                "Be sure to date your return and en-\nter your occupation(s)."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_3.field_33",
    type="text",
    mode="user_entry"
)
def taxpayer_identity_protection_pin(context):
    val = fact(
        context,
        "taxpayer_identity_protection_pin",
        type="text",
        label="If the IRS sent you an Identity Protection PIN, enter it here"
    )
    return value(
        val,
        evidence=[
            embedded("If the IRS sent you an Identity"),
            embedded("Protection PIN, enter it here"),
            instruction(
                "federal.source_documents.i1040gi.section_0082",
                "If you received an IP PIN from the IRS,\nenter it in the IP PIN spaces provided\nnext to the space for your occupation."
            )
        ]
    )

@field_rule(
    target="federal.source_documents.f1040s.page_3.field_34",
    type="text",
    mode="user_entry"
)
def spouse_occupation(context):
    val = fact(
        context,
        "spouse_occupation",
        type="text",
        label="Spouse’s occupation"
    )
    return value(
        val,
        evidence=[
            embedded("Spouse’s occupation"),
            instruction(
                "federal.source_documents.i1040gi.section_0082",
                "Be sure to date your return and en-\nter your occupation(s)."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_3.field_35",
    type="text",
    mode="user_entry"
)
def spouse_identity_protection_pin(context):
    val = fact(
        context,
        "spouse_identity_protection_pin",
        type="text",
        label="If the IRS sent your spouse an Identity Protection PIN, enter it here"
    )
    return value(
        val,
        evidence=[
            embedded("If the IRS sent your spouse an"),
            embedded("Identity Protection PIN, enter it"),
            embedded("here (see inst.)"),
            instruction(
                "federal.source_documents.i1040gi.section_0082",
                "If you are filing a joint return and\nboth taxpayers receive an IP PIN, enter\nboth IP PINs in the spaces provided."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_3.field_36",
    type="text",
    mode="user_entry"
)
def taxpayer_phone_number(context):
    val = fact(
        context,
        "taxpayer_phone_number",
        type="text",
        label="Phone no."
    )
    return value(
        val,
        evidence=[
            embedded("Phone no."),
            instruction(
                "federal.source_documents.i1040gi.section_0082",
                "You have the option of entering your\nphone number and email address in the\nspaces provided."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_3.field_37",
    type="text",
    mode="user_entry"
)
def taxpayer_email_address(context):
    val = fact(
        context,
        "taxpayer_email_address",
        type="text",
        label="Email address"
    )
    return value(
        val,
        evidence=[
            embedded("Email address"),
            instruction(
                "federal.source_documents.i1040gi.section_0082",
                "You have the option of entering your\nphone number and email address in the\nspaces provided."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_3.field_38",
    type="text",
    mode="user_entry"
)
def paid_preparer_name(context):
    val = fact(
        context,
        "paid_preparer_name",
        type="text",
        label="Paid Preparer Use Only: Preparer’s name"
    )
    return value(
        val,
        evidence=[
            embedded("Preparer’s name")
        ]
    )

@field_rule(
    target="federal.source_documents.f1040s.page_3.field_39",
    type="text",
    mode="user_entry"
)
def paid_preparer_ptin(context):
    val = fact(
        context,
        "paid_preparer_ptin",
        type="text",
        label="Paid Preparer Use Only: PTIN"
    )
    return value(
        val,
        evidence=[
            embedded("PTIN"),
            instruction(
                "federal.source_documents.i1040gi.section_0083",
                "include their\nPreparer Tax Identification Number\n(PTIN) in the space provided."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_3.field_40",
    type="boolean",
    mode="user_entry"
)
def paid_preparer_is_self_employed(context):
    val = fact(
        context,
        "paid_preparer_is_self_employed",
        type="boolean",
        label="Check if: Self-employed"
    )
    return value(
        val,
        evidence=[
            embedded("Self-employed"),
            instruction(
                "federal.source_documents.i1040gi.section_0083",
                "If your paid preparer is self-em-\nployed, then they should check the\n“self-employed” checkbox."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_3.field_41",
    type="text",
    mode="user_entry"
)
def paid_preparer_firm_name(context):
    val = fact(
        context,
        "paid_preparer_firm_name",
        type="text",
        label="Paid Preparer Use Only: Firm’s name"
    )
    return value(
        val,
        evidence=[
            embedded("Firm’s name")
        ]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_3.field_42",
    type="text",
    mode="user_entry"
)
def paid_preparer_phone_number(context):
    val = fact(
        context,
        "paid_preparer_phone_number",
        type="text",
        label="Paid Preparer Use Only: Phone no."
    )
    return value(
        val,
        evidence=[
            embedded("Phone no.")
        ]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_3.field_43",
    type="text",
    mode="user_entry"
)
def paid_preparer_firm_address(context):
    val = fact(
        context,
        "paid_preparer_firm_address",
        type="text",
        label="Paid Preparer Use Only: Firm’s address"
    )
    return value(
        val,
        evidence=[
            embedded("Firm’s address")
        ]
    )

@field_rule(
    target="federal.source_documents.f1040s.page_3.field_44",
    type="text",
    mode="user_entry"
)
def paid_preparer_firm_ein(context):
    val = fact(
        context,
        "paid_preparer_firm_ein",
        type="text",
        label="Paid Preparer Use Only: Firm’s EIN"
    )
    return value(
        val,
        evidence=[
            embedded("Firm’s EIN")
        ]
    )


@field_rule(
    target="federal.source_documents.f1040s.page_4.field_1",
    type="whole_number",
    mode="calculated",
    provides="age_blindness_boxes_checked_count"
)
def age_blindness_boxes_checked_count(context):
    b1 = field(context, "federal.source_documents.f1040s.page_2.field_36", type="boolean")
    b2 = field(context, "federal.source_documents.f1040s.page_2.field_37", type="boolean")
    b3 = field(context, "federal.source_documents.f1040s.page_2.field_38", type="boolean")
    b4 = field(context, "federal.source_documents.f1040s.page_2.field_39", type="boolean")

    count = 0
    if b1:
        count = count + 1
    if b2:
        count = count + 1
    if b3:
        count = count + 1
    if b4:
        count = count + 1

    return value(
        count,
        evidence=[
            embedded("Add the number of boxes checked on line 12d on page 2"),
            instruction(
                "federal.source_documents.i1040gi.section_0060",
                "by using the chart on the last\npage of Form 1040-SR."
            )
        ]
    )
