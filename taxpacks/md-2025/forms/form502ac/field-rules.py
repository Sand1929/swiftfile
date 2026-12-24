@field_rule(target="md.source_documents.2025_form_502ac.page_1.field_1", type="text", mode="user_entry")
def form_502ac_taxpayer_first_name(context):
    first_name = fact(context, "taxpayer_first_name", type="text", label="First name")
    if first_name is None:
        return no_value(evidence=[embedded("First name")])
    return value(first_name, evidence=[embedded("First name")])


@field_rule(target="md.source_documents.2025_form_502ac.page_1.field_2", type="text", mode="user_entry")
def form_502ac_taxpayer_middle_initial(context):
    middle_initial = fact(context, "taxpayer_middle_initial", type="text", label="Middle initial")
    if middle_initial is None:
        return no_value(evidence=[embedded("MI")])
    return value(middle_initial, evidence=[embedded("MI")])


@field_rule(target="md.source_documents.2025_form_502ac.page_1.field_3", type="text", mode="user_entry")
def form_502ac_taxpayer_last_name(context):
    last_name = fact(context, "taxpayer_last_name", type="text", label="Last name")
    if last_name is None:
        return no_value(evidence=[embedded("Last name")])
    return value(last_name, evidence=[embedded("Last name")])


@field_rule(target="md.source_documents.2025_form_502ac.page_1.field_4", type="text", mode="user_entry")
def form_502ac_taxpayer_ssn(context):
    ssn = fact(context, "taxpayer_ssn", type="text", label="Social Security Number")
    if ssn is None:
        return no_value(evidence=[embedded("Social Security Number")])
    return value(ssn, evidence=[embedded("Social Security Number")])


@field_rule(target="md.source_documents.2025_form_502ac.page_1.field_5", type="text", mode="user_entry")
def form_502ac_spouse_first_name(context):
    spouse_first_name = fact(context, "spouse_first_name", type="text", label="Spouse's first name")
    if spouse_first_name is None:
        return no_value(evidence=[embedded("Spouse’s first name")])
    return value(spouse_first_name, evidence=[embedded("Spouse’s first name")])

@field_rule(target="md.source_documents.2025_form_502ac.page_1.field_6", type="text", mode="user_entry")
def form_502ac_spouse_middle_initial(context):
    spouse_mi = fact(context, "spouse_middle_initial", type="text", label="Spouse's middle initial")
    if spouse_mi is None:
        return no_value(evidence=[embedded("MI")])
    return value(spouse_mi, evidence=[embedded("MI")])


@field_rule(target="md.source_documents.2025_form_502ac.page_1.field_7", type="text", mode="user_entry")
def form_502ac_spouse_last_name(context):
    spouse_last = fact(context, "spouse_last_name", type="text", label="Spouse's last name")
    if spouse_last is None:
        return no_value(evidence=[embedded("Last name")])
    return value(spouse_last, evidence=[embedded("Last name")])


@field_rule(target="md.source_documents.2025_form_502ac.page_1.field_8", type="text", mode="user_entry")
def form_502ac_spouse_ssn(context):
    ssn = fact(context, "spouse_ssn", type="text", label="Spouse's Social Security Number")
    if ssn is None:
        return no_value(evidence=[embedded("Social Security Number")])
    return value(ssn, evidence=[embedded("Social Security Number")])


@field_rule(target="md.source_documents.2025_form_502ac.page_1.field_9", type="text", mode="user_entry")
def form_502ac_mailing_address_line_1(context):
    address = fact(context, "mailing_address_line_1", type="text", label="Street address")
    if address is None:
        return no_value(evidence=[embedded("Street address")])
    return value(address, evidence=[embedded("Street address")])


@field_rule(target="md.source_documents.2025_form_502ac.page_1.field_10", type="text", mode="user_entry")
def form_502ac_mailing_address_city(context):
    city = fact(context, "mailing_address_city", type="text", label="City or Town")
    if city is None:
        return no_value(evidence=[embedded("City or Town")])
    return value(city, evidence=[embedded("City or Town")])

@field_rule(target="md.source_documents.2025_form_502ac.page_1.field_11", type="text", mode="user_entry")
def form_502ac_mailing_address_state(context):
    state = fact(context, "mailing_address_state", type="text", label="State")
    if state is None:
        return no_value(evidence=[embedded("State")])
    return value(state, evidence=[embedded("State")])


@field_rule(target="md.source_documents.2025_form_502ac.page_1.field_12", type="text", mode="user_entry")
def form_502ac_mailing_address_zip(context):
    zip_code = fact(context, "mailing_address_zip", type="text", label="ZIP code + 4")
    if zip_code is None:
        return no_value(evidence=[embedded("ZIP code + 4")])
    return value(zip_code, evidence=[embedded("ZIP code + 4")])


@field_rule(target="md.source_documents.2025_form_502ac.page_1.field_13", type="choice", mode="choice")
def form_502ac_return_filed_502_resident(context):
    return_filed = choice(
        context,
        "tax_return.return_filed",
        label="Return filed",
        options={
            "502_resident": "502 Resident",
            "505_nonresident": "505 Nonresident",
        },
    )
    ev_heading = embedded("Check Return Filed:")
    ev_option = embedded("502 Resident")
    if return_filed == "502_resident":
        return value("502_resident", evidence=[ev_heading, ev_option])
    return no_value(evidence=[ev_heading, ev_option])


@field_rule(target="md.source_documents.2025_form_502ac.page_1.field_14", type="choice", mode="choice")
def form_502ac_return_filed_505_nonresident(context):
    return_filed = choice(
        context,
        "tax_return.return_filed",
        label="Return filed",
        options={
            "502_resident": "502 Resident",
            "505_nonresident": "505 Nonresident",
        },
    )
    ev_heading = embedded("Check Return Filed:")
    ev_option = embedded("505 Nonresident")
    if return_filed == "505_nonresident":
        return value("505_nonresident", evidence=[ev_heading, ev_option])
    return no_value(evidence=[ev_heading, ev_option])


@field_rule(
    target="md.source_documents.2025_form_502ac.page_1.field_15",
    type="money",
    mode="calculated",
    provides="artwork_contribution_subtraction.current_year_fagi_plus_additions",
)
def form_502ac_line_1_current_year_fagi_plus_additions(context):
    is_502 = field(context, "md.source_documents.2025_form_502ac.page_1.field_13", type="choice")
    is_505 = field(context, "md.source_documents.2025_form_502ac.page_1.field_14", type="choice")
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
            "dependent_taxpayer": "Dependent taxpayer",
        },
    )
    ev_form = embedded("1. Federal adjusted gross income plus Maryland additions")
    ev_line_1 = instruction(
        "md.source_documents.2025_form_502ac.section_0009",
        "Line 1 Enter your current year federal adjusted gross in\u00ad\n\ncome plus Maryland additions or as modified when a\njoint Maryland return has been filed.",
    )
    ev_joint = instruction(
        "md.source_documents.2025_form_502ac.section_0007",
        "If the federal adjusted\ngross income, plus Maryland additions, includes any income\nreceived by the spouse of the contributing artist, the spouse\u2019s\nincome must be subtracted from the figures entered on line\n1 and line 4 of Form 502AC. Attach a schedule showing the\nmodification.",
    )

    if is_502 == "502_resident":
        base_income = semantic_value(context, "federal_agi_plus_additions", type="money")
    elif is_505 == "505_nonresident":
        base_income = semantic_value(context, "total_federal_agi_and_maryland_additions", type="money")
    else:
        base_income = semantic_value(context, "federal_agi_plus_additions", type="money")
        if base_income is None:
            base_income = semantic_value(context, "total_federal_agi_and_maryland_additions", type="money")

    if base_income is None:
        return no_value(evidence=[ev_form, ev_line_1])

    if status == "married_filing_jointly":
        spouse_income = fact(
            context,
            "artwork_contribution_subtraction.current_year_non_artist_spouse_income",
            type="money",
            label="Current-year income of contributing artist's spouse included in FAGI plus Maryland additions",
            description="Any current-year income received by the spouse of the contributing artist that is included in federal adjusted gross income plus Maryland additions on a joint Maryland return.",
        )
        if spouse_income is not None and spouse_income != dollars(0):
            supporting(
                context,
                "artwork_contribution_subtraction.joint_return_modification_schedule",
                type="text",
                label="Schedule showing modification subtracting spouse's income on joint Maryland return",
                evidence=[ev_joint],
            )
            require(
                context,
                "artwork_contribution_subtraction.joint_return_modification_schedule",
                evidence=[ev_joint],
            )
            return value(base_income - spouse_income, evidence=[ev_form, ev_line_1, ev_joint])

    return value(base_income, evidence=[ev_form, ev_line_1])

@field_rule(
    target="md.source_documents.2025_form_502ac.page_1.field_16",
    type="money",
    mode="calculated",
    provides="artwork_contribution_subtraction.current_year_fagi_plus_additions_half",
)
def form_502ac_line_2_current_year_fagi_plus_additions_half(context):
    line_1 = field(context, "md.source_documents.2025_form_502ac.page_1.field_15", type="money")
    ev_form = embedded("2. Enter 50% of line 1.")
    ev_inst = instruction(
        "md.source_documents.2025_form_502ac.section_0009",
        "Line 2 Multiply line 1 by 50% (. 50) and enter the result.",
    )
    if line_1 is None:
        return no_value(evidence=[ev_form, ev_inst])
    return value(round_dollars(line_1 * 0.5), evidence=[ev_form, ev_inst])


@field_rule(
    target="md.source_documents.2025_form_502ac.page_1.field_17",
    type="money",
    mode="user_entry",
)
def form_502ac_line_3_current_year_artwork_sale_gross_income(context):
    gross_income = fact(
        context,
        "artwork_contribution_subtraction.current_year_artwork_sale_gross_income",
        type="money",
        label="Current-year gross income from the sale of your own artwork",
        description="Gross income in the current tax year from the sale of artwork produced by the taxpayer.",
    )
    ev_form = embedded("3. Gross income from the sale of artwork produced by the taxpayer.")
    ev_inst = instruction(
        "md.source_documents.2025_form_502ac.section_0009",
        "Line 3 Enter your current year gross income from the sale\n\nof your own artwork.",
    )
    if gross_income is None:
        return no_value(evidence=[ev_form, ev_inst])
    return value(gross_income, evidence=[ev_form, ev_inst])


@field_rule(
    target="md.source_documents.2025_form_502ac.page_1.field_18",
    type="money",
    mode="calculated",
    provides="artwork_contribution_subtraction.prior_year_fagi_plus_additions",
)
def form_502ac_line_4_prior_year_fagi_plus_additions(context):
    line_2 = field(context, "md.source_documents.2025_form_502ac.page_1.field_16", type="money")
    line_3 = field(context, "md.source_documents.2025_form_502ac.page_1.field_17", type="money")
    ev_prior_year = embedded("Prior Year")
    ev_form = embedded("4. Federal adjusted gross income plus Maryland additions")
    ev_note = instruction(
        "md.source_documents.2025_form_502ac.section_0009",
        "Note: If line 2 is less than line 3, go to Part B. If\nnot, complete lines 4 through 6.",
    )
    ev_line_4 = instruction(
        "md.source_documents.2025_form_502ac.section_0009",
        "Line 4 Enter your federal adjusted gross income plus Mary\u00ad\n\nland additions in the immediately prior tax year or\nas modified when a joint Maryland return has been\nfiled.",
    )
    ev_joint = instruction(
        "md.source_documents.2025_form_502ac.section_0007",
        "If the federal adjusted\ngross income, plus Maryland additions, includes any income\nreceived by the spouse of the contributing artist, the spouse\u2019s\nincome must be subtracted from the figures entered on line\n1 and line 4 of Form 502AC. Attach a schedule showing the\nmodification.",
    )

    if line_2 is not None and line_3 is not None and line_2 < line_3:
        return no_value(evidence=[ev_prior_year, ev_form, ev_note])

    prior_year_fagi = fact(
        context,
        "artwork_contribution_subtraction.prior_year_fagi",
        type="money",
        label="Prior-year federal adjusted gross income (from 2024 federal Form 1040 or 2024 Maryland Form 502/505)",
        description="Federal adjusted gross income from the immediately prior tax year (2024 federal Form 1040, 2024 Maryland Form 502 Line 1, or 2024 Maryland Form 505 Line 17 Column 1).",
    )
    prior_year_additions = fact(
        context,
        "artwork_contribution_subtraction.prior_year_maryland_additions",
        type="money",
        label="Prior-year Maryland additions to income (from 2024 Maryland Form 502 or Form 505)",
        description="Total Maryland additions to income from the immediately prior tax year (2024 Maryland Form 502 Line 6 or 2024 Maryland Form 505 Line 20).",
    )

    if prior_year_fagi is None:
        return no_value(evidence=[ev_prior_year, ev_form, ev_line_4])

    additions = prior_year_additions if prior_year_additions is not None else dollars(0)
    base_income = prior_year_fagi + additions

    prior_year_joint = fact(
        context,
        "artwork_contribution_subtraction.prior_year_joint_maryland_return",
        type="boolean",
        label="Filed a joint Maryland return in the prior tax year",
        description="Whether a joint Maryland income tax return was filed for the immediately prior tax year (2024 Maryland Form 502 or Form 505).",
    )
    if prior_year_joint:
        spouse_income = fact(
            context,
            "artwork_contribution_subtraction.prior_year_non_artist_spouse_income",
            type="money",
            label="Prior-year income of contributing artist's spouse included in FAGI plus Maryland additions",
            description="Any prior-year income received by the spouse of the contributing artist that is included in federal adjusted gross income plus Maryland additions on the prior-year joint Maryland return.",
        )
        if spouse_income is not None and spouse_income != dollars(0):
            supporting(
                context,
                "artwork_contribution_subtraction.joint_return_modification_schedule",
                type="text",
                label="Schedule showing modification subtracting spouse's income on joint Maryland return",
                evidence=[ev_joint],
            )
            require(
                context,
                "artwork_contribution_subtraction.joint_return_modification_schedule",
                evidence=[ev_joint],
            )
            return value(base_income - spouse_income, evidence=[ev_prior_year, ev_form, ev_line_4, ev_joint])

    return value(base_income, evidence=[ev_prior_year, ev_form, ev_line_4])


@field_rule(
    target="md.source_documents.2025_form_502ac.page_1.field_19",
    type="money",
    mode="calculated",
    provides="artwork_contribution_subtraction.prior_year_fagi_plus_additions_half",
)
def form_502ac_line_5_prior_year_fagi_plus_additions_half(context):
    line_4 = field(context, "md.source_documents.2025_form_502ac.page_1.field_18", type="money")
    ev_form = embedded("5. Enter 50% of line 4.")
    ev_inst = instruction(
        "md.source_documents.2025_form_502ac.section_0009",
        "Line 5 Multiply line 4 by 50% (. 50) and enter the result\n\nhere.",
    )
    if line_4 is None:
        return no_value(evidence=[ev_form, ev_inst])
    return value(round_dollars(line_4 * 0.5), evidence=[ev_form, ev_inst])


@field_rule(
    target="md.source_documents.2025_form_502ac.page_1.field_20",
    type="money",
    mode="user_entry",
)
def form_502ac_line_6_prior_year_artwork_sale_gross_income(context):
    line_2 = field(context, "md.source_documents.2025_form_502ac.page_1.field_16", type="money")
    line_3 = field(context, "md.source_documents.2025_form_502ac.page_1.field_17", type="money")
    ev_form = embedded("6. Gross income from the sale of artwork produced by the taxpayer.")
    ev_note = instruction(
        "md.source_documents.2025_form_502ac.section_0009",
        "Note: If line 2 is less than line 3, go to Part B. If\nnot, complete lines 4 through 6.",
    )
    ev_inst = instruction(
        "md.source_documents.2025_form_502ac.section_0009",
        "Line 6 Enter your gross income in the prior year from the\n\nsale of your own artwork.",
    )
    if line_2 is not None and line_3 is not None and line_2 < line_3:
        return no_value(evidence=[ev_form, ev_note])
    gross_income = fact(
        context,
        "artwork_contribution_subtraction.prior_year_artwork_sale_gross_income",
        type="money",
        label="Prior-year gross income from the sale of your own artwork",
        description="Gross income in the immediately prior tax year from the sale of artwork produced by the taxpayer.",
    )
    if gross_income is None:
        return no_value(evidence=[ev_form, ev_inst])
    return value(gross_income, evidence=[ev_form, ev_inst])

@field_rule(target="md.source_documents.2025_form_502ac.page_1.field_21", type="text", mode="user_entry")
def form_502ac_museum_name(context):
    name = fact(context, "museum.name", type="text", label="Name of museum")
    if name is None:
        return no_value(evidence=[embedded("Name of museum")])
    return value(name, evidence=[embedded("Name of museum")])


@field_rule(target="md.source_documents.2025_form_502ac.page_1.field_22", type="text", mode="user_entry")
def form_502ac_museum_street_address(context):
    street = fact(context, "museum_address.street_address", type="text", label="Number and street")
    if street is None:
        return no_value(evidence=[embedded("Number and street")])
    return value(street, evidence=[embedded("Number and street")])


@field_rule(target="md.source_documents.2025_form_502ac.page_1.field_23", type="text", mode="user_entry")
def form_502ac_museum_city(context):
    city = fact(context, "museum_address.city", type="text", label="City")
    if city is None:
        return no_value(evidence=[embedded("City")])
    return value(city, evidence=[embedded("City")])


@field_rule(target="md.source_documents.2025_form_502ac.page_1.field_24", type="text", mode="user_entry")
def form_502ac_museum_state(context):
    state = fact(context, "museum_address.state", type="text", label="State")
    if state is None:
        return no_value(evidence=[embedded("State")])
    return value(state, evidence=[embedded("State")])


@field_rule(target="md.source_documents.2025_form_502ac.page_1.field_25", type="text", mode="user_entry")
def form_502ac_museum_zip_code(context):
    zip_code = fact(context, "museum_address.zip_code", type="text", label="ZIP code + 4")
    if zip_code is None:
        return no_value(evidence=[embedded("ZIP code + 4")])
    return value(zip_code, evidence=[embedded("ZIP code + 4")])

@field_rule(target="md.source_documents.2025_form_502ac.page_1.field_26", type="choice", mode="choice")
def form_502ac_museum_in_maryland_yes(context):
    selection = choice(
        context,
        "museum.is_located_in_maryland",
        label="Is the museum located in the state of Maryland?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selection == "yes":
        return value("yes", evidence=[embedded("7. Is the museum located in the state of Maryland?. . . . . . . . . . . . . . . ."), embedded("Yes")])
    return no_value(evidence=[embedded("7. Is the museum located in the state of Maryland?. . . . . . . . . . . . . . . ."), embedded("Yes")])


@field_rule(target="md.source_documents.2025_form_502ac.page_1.field_27", type="choice", mode="choice")
def form_502ac_museum_in_maryland_no(context):
    selection = choice(
        context,
        "museum.is_located_in_maryland",
        label="Is the museum located in the state of Maryland?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selection == "no":
        return value("no", evidence=[embedded("7. Is the museum located in the state of Maryland?. . . . . . . . . . . . . . . ."), embedded("No")])
    return no_value(evidence=[embedded("7. Is the museum located in the state of Maryland?. . . . . . . . . . . . . . . ."), embedded("No")])


@field_rule(target="md.source_documents.2025_form_502ac.page_1.field_28", type="choice", mode="choice")
def form_502ac_museum_open_to_public_yes(context):
    selection = choice(
        context,
        "museum.is_open_to_general_public",
        label="Is the museum open to the general public?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selection == "yes":
        return value("yes", evidence=[embedded("8. Is the museum open to the general public?. . . . . . . . . . . . . . . . . . ."), embedded("Yes")])
    return no_value(evidence=[embedded("8. Is the museum open to the general public?. . . . . . . . . . . . . . . . . . ."), embedded("Yes")])


@field_rule(target="md.source_documents.2025_form_502ac.page_1.field_29", type="choice", mode="choice")
def form_502ac_museum_open_to_public_no(context):
    selection = choice(
        context,
        "museum.is_open_to_general_public",
        label="Is the museum open to the general public?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selection == "no":
        return value("no", evidence=[embedded("8. Is the museum open to the general public?. . . . . . . . . . . . . . . . . . ."), embedded("No")])
    return no_value(evidence=[embedded("8. Is the museum open to the general public?. . . . . . . . . . . . . . . . . . ."), embedded("No")])

@field_rule(target='md.source_documents.2025_form_502ac.page_1.field_30', type='choice', mode='choice')
def form_502ac_museum_accepted_artwork_yes(context):
    selection = choice(context, 'museum.has_accepted_donated_artwork', label='Has the museum accepted the donated artwork?', options={'no': 'No', 'yes': 'Yes'})
    if selection == 'yes':
        return value('yes', evidence=[embedded('9. Has the museum accepted the donated artwork? If yes, attach a certificate of acceptance'), embedded('Yes')])
    return no_value(evidence=[embedded('9. Has the museum accepted the donated artwork? If yes, attach a certificate of acceptance'), embedded('Yes')])

@field_rule(target='md.source_documents.2025_form_502ac.page_1.field_31', type='choice', mode='choice')
def form_502ac_museum_accepted_artwork_no(context):
    selection = choice(context, 'museum.has_accepted_donated_artwork', label='Has the museum accepted the donated artwork?', options={'no': 'No', 'yes': 'Yes'})
    if selection == 'no':
        return value('no', evidence=[embedded('9. Has the museum accepted the donated artwork? If yes, attach a certificate of acceptance'), embedded('No')])
    return no_value(evidence=[embedded('9. Has the museum accepted the donated artwork? If yes, attach a certificate of acceptance'), embedded('No')])

@field_rule(target='md.source_documents.2025_form_502ac.page_1.field_32', type='money', mode='user_entry')
def form_502ac_line_10(context):
    fmv = fact(context, 'artwork_contribution_subtraction.fair_market_value', type='money', label='Fair market value of the artwork')
    if fmv is None:
        return no_value(evidence=[embedded('10. Enter the fair market value of the artwork. (Attach certified appraisal. ) . . . . . . . . . 10.')])
    return value(fmv, evidence=[embedded('10. Enter the fair market value of the artwork. (Attach certified appraisal. ) . . . . . . . . . 10.')])

@field_rule(target='md.source_documents.2025_form_502ac.page_1.field_33', type='money', mode='user_entry')
def form_502ac_line_11(context):
    fmv_deductions = fact(context, 'artwork_contribution_subtraction.fmv_included_in_itemized_deductions', type='money', label='Portion of fair market value of artwork contained in federal or state itemized deductions')
    if fmv_deductions is None:
        return no_value(evidence=[embedded('11. Enter any portion of the fair market value of the artwork contained in your federal or state'), embedded('itemized deductions. . . . . . . . . . . . . . . . . . . . . . 11.')])
    return value(fmv_deductions, evidence=[embedded('11. Enter any portion of the fair market value of the artwork contained in your federal or state'), embedded('itemized deductions. . . . . . . . . . . . . . . . . . . . . . 11.')])

@field_rule(target='md.source_documents.2025_form_502ac.page_1.field_34', type='money', mode='calculated', provides='artwork_contribution_subtraction.fair_market_value_less_itemized')
def form_502ac_line_12(context):
    line_10 = field(context, 'md.source_documents.2025_form_502ac.page_1.field_32', type='money')
    line_11 = field(context, 'md.source_documents.2025_form_502ac.page_1.field_33', type='money', blank='zero')
    evidence = [embedded('12. Subtract line 11 from line 10. . . . . . . . . . . . . . . . . . . 12.'), instruction('md.source_documents.2025_form_502ac.section_0006', 'Line 12 Subtract line 11 from line 10 and enter the result\n\nhere.')]
    if line_10 is None:
        return no_value(evidence=evidence)
    return value(max(dollars(0), line_10 - line_11), evidence=evidence)

@field_rule(target='md.source_documents.2025_form_502ac.page_1.field_35', type='money', mode='copied')
def form_502ac_line_13(context):
    line_2 = field(context, 'md.source_documents.2025_form_502ac.page_1.field_16', type='money')
    evidence = [embedded('13. Enter the amount from line 2 above. . . . . . . . . . . . . . . . . 13.'), instruction('md.source_documents.2025_form_502ac.section_0006', 'Line 13 The subtraction may not exceed 50% of your gross\n\nincome in the calendar year of the donation. You\nhave computed this maximum in Part A, line 2. En\xad\nter that amount on this line.')]
    if line_2 is None:
        return no_value(evidence=evidence)
    return value(line_2, evidence=evidence)

@field_rule(target='md.source_documents.2025_form_502ac.page_1.field_36', type='money', mode='calculated', provides='artwork_contribution_subtraction.subtraction_amount')
def form_502ac_line_14(context):
    line_12 = field(context, 'md.source_documents.2025_form_502ac.page_1.field_34', type='money')
    line_13 = field(context, 'md.source_documents.2025_form_502ac.page_1.field_35', type='money')
    evidence = [embedded('14. Enter the lesser of line 12 or line 13. . . . . . . . . . . . . . . . . 14.'), instruction('md.source_documents.2025_form_502ac.section_0007', 'Line 14 Enter the lesser of line 12 or line 13 here. This is\n\nyour subtraction for the contribution of artwork.\nInclude this amount on line m of Form 502SU or line\nm of Form 505SU.')]
    # Check Part B museum disqualifications (7, 8, 9 answered "no") and Part A 50% artist-income test
    if (
        field(context, 'md.source_documents.2025_form_502ac.page_1.field_27', type='choice') == 'no'
        or field(context, 'md.source_documents.2025_form_502ac.page_1.field_29', type='choice') == 'no'
        or field(context, 'md.source_documents.2025_form_502ac.page_1.field_31', type='choice') == 'no'
    ):
        return value(dollars(0), evidence=evidence)
    l2 = field(context, 'md.source_documents.2025_form_502ac.page_1.field_16', type='money')
    l3 = field(context, 'md.source_documents.2025_form_502ac.page_1.field_17', type='money')
    l5 = field(context, 'md.source_documents.2025_form_502ac.page_1.field_19', type='money')
    l6 = field(context, 'md.source_documents.2025_form_502ac.page_1.field_20', type='money')
    qual_curr = (l2 is not None and l3 is not None and l3 >= l2)
    qual_prior = (l5 is not None and l6 is not None and l6 >= l5)
    if (l2 is not None and l3 is not None) and not qual_curr and not qual_prior:
        return value(dollars(0), evidence=evidence)
    if line_12 is None or line_13 is None:
        return no_value(evidence=evidence)
    return value(max(dollars(0), min(line_12, line_13)), evidence=evidence)
