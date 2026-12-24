@field_rule(target="ny.source_documents.it245_2025_fill_in.page_1.field_1", type="text", mode="copied")
def your_name_as_shown_on_return(context):
    val = fact(context, "taxpayer_name", type="text", label="Name as shown on income tax return or sales and use tax return")
    if val is None:
        return no_value(evidence=[embedded("Your name as shown on return")])
    return value(val, evidence=[embedded("Your name as shown on return")])

@field_rule(target="ny.source_documents.it245_2025_fill_in.page_1.field_2", type="text", mode="copied")
def your_social_security_number(context):
    val = fact(context, "taxpayer_ssn", type="text", label="Your Social Security number")
    if val is None:
        return no_value(evidence=[embedded("Your Social Security number")])
    return value(val, evidence=[embedded("Your Social Security number")])

@field_rule(target="ny.source_documents.it245_2025_fill_in.page_1.field_3", type="text", mode="copied")
def spouse_name(context):
    val = fact(context, "spouse_name", type="text", label="Spouse’s name as shown on income tax return, if applicable")
    if val is None:
        return no_value(evidence=[embedded("Spouse’s name")])
    return value(val, evidence=[embedded("Spouse’s name")])

@field_rule(target="ny.source_documents.it245_2025_fill_in.page_1.field_4", type="text", mode="copied")
def spouse_social_security_number(context):
    val = fact(context, "spouse_ssn", type="text", label="Spouse’s Social Security number")
    if val is None:
        return no_value(evidence=[embedded("Spouse’s Social Security number")])
    return value(val, evidence=[embedded("Spouse’s Social Security number")])

@field_rule(target="ny.source_documents.it245_2025_fill_in.page_1.field_5", type="choice", mode="choice")
def nys_resident_full_year_yes(context):
    selected = choice(
        context,
        "nys_resident_full_year",
        label="Were you (and your spouse if filing a joint return) a New York State resident for all of this tax year?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    cite = embedded("1 Were you (and your spouse if filing a joint return) a New York State resident for all of this tax year? .......")
    if selected == "yes":
        return value("yes", evidence=[cite])
    return no_value(evidence=[cite])

@field_rule(target="ny.source_documents.it245_2025_fill_in.page_1.field_6", type="choice", mode="choice")
def nys_resident_full_year_no(context):
    selected = choice(
        context,
        "nys_resident_full_year",
        label="Were you (and your spouse if filing a joint return) a New York State resident for all of this tax year?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    cite = embedded("1 Were you (and your spouse if filing a joint return) a New York State resident for all of this tax year? .......")
    if selected == "no":
        return value("no", evidence=[cite])
    return no_value(evidence=[cite])

@field_rule(target="ny.source_documents.it245_2025_fill_in.page_1.field_7", type="choice", mode="choice")
def taxpayer_qualifying_volunteer_yes(context):
    selected = choice(
        context,
        "taxpayer_qualifying_volunteer",
        label="Were you an active volunteer firefighter or ambulance worker for all of this tax year who did not receive a real property tax exemption for these services?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    cite = embedded("2 Were you an active volunteer firefighter or ambulance worker for all of this tax year")
    if selected == "yes":
        return value("yes", evidence=[cite])
    return no_value(evidence=[cite])

@field_rule(target="ny.source_documents.it245_2025_fill_in.page_1.field_8", type="choice", mode="choice")
def taxpayer_qualifying_volunteer_no(context):
    selected = choice(
        context,
        "taxpayer_qualifying_volunteer",
        label="Were you an active volunteer firefighter or ambulance worker for all of this tax year who did not receive a real property tax exemption for these services?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    cite = embedded("2 Were you an active volunteer firefighter or ambulance worker for all of this tax year")
    if selected == "no":
        return value("no", evidence=[cite])
    return no_value(evidence=[cite])

@field_rule(target="ny.source_documents.it245_2025_fill_in.page_1.field_9", type="choice", mode="choice")
def spouse_qualifying_volunteer_yes(context):
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing joint return",
            "married_filing_separately": "Married filing separate return",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
        },
    )
    cite = embedded("3 If your filing status is Married filing joint return, was your spouse an active volunteer firefighter")
    if status != "married_filing_jointly":
        return no_value(evidence=[cite])
    selected = choice(
        context,
        "spouse_qualifying_volunteer",
        label="If your filing status is Married filing joint return, was your spouse an active volunteer firefighter or ambulance worker for all of this tax year who did not receive a real property tax exemption for these services (see instructions)?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "yes":
        return value("yes", evidence=[cite])
    return no_value(evidence=[cite])

@field_rule(target="ny.source_documents.it245_2025_fill_in.page_1.field_10", type="choice", mode="choice")
def spouse_qualifying_volunteer_no(context):
    selected = choice(
        context,
        "spouse_qualifying_volunteer",
        label="If your filing status is Married filing joint return, was your spouse an active volunteer firefighter or ambulance worker for all of this tax year who did not receive a real property tax exemption for these services (see instructions)?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    cite = embedded("3 If your filing status is Married filing joint return, was your spouse an active volunteer firefighter")
    if selected == "no":
        return value("no", evidence=[cite])
    return no_value(evidence=[cite])

@field_rule(target="ny.source_documents.it245_2025_fill_in.page_1.field_11", type="text", mode="user_entry")
def qualifying_volunteer_name(context):
    name = fact(
        context,
        "volunteer_name.volunteer_1",
        type="text",
        label="Name of qualifying volunteer",
    )
    cite = embedded("Name of qualifying volunteer")
    if name is None:
        return no_value(evidence=[cite])
    return value(name, evidence=[cite])

@field_rule(target="ny.source_documents.it245_2025_fill_in.page_1.field_12", type="text", mode="user_entry")
def volunteer_organization_name(context):
    org_name = fact(
        context,
        "volunteer_organization_name.volunteer_1",
        type="text",
        label="Volunteer fire company/department or ambulance company",
    )
    cite = embedded("Volunteer fire company/department")
    if org_name is None:
        return no_value(evidence=[cite])
    return value(org_name, evidence=[cite])

@field_rule(target="ny.source_documents.it245_2025_fill_in.page_1.field_13", type="text", mode="user_entry")
def volunteer_organization_address(context):
    org_address = fact(
        context,
        "volunteer_organization_address.volunteer_1",
        type="text",
        label="Address of volunteer fire company/department or ambulance company",
    )
    cite = embedded("Address of volunteer fire company/department or")
    if org_address is None:
        return no_value(evidence=[cite])
    return value(org_address, evidence=[cite])

@field_rule(target="ny.source_documents.it245_2025_fill_in.page_1.field_14", type="text", mode="user_entry")
def qualifying_volunteer_name_2(context):
    name = fact(
        context,
        "volunteer_name.volunteer_2",
        type="text",
        label="Name of qualifying volunteer",
    )
    cite = embedded("Name of qualifying volunteer")
    if name is None:
        return no_value(evidence=[cite])
    return value(name, evidence=[cite])

@field_rule(target="ny.source_documents.it245_2025_fill_in.page_1.field_15", type="text", mode="user_entry")
def volunteer_organization_name_2(context):
    org_name = fact(
        context,
        "volunteer_organization_name.volunteer_2",
        type="text",
        label="Volunteer fire company/department or ambulance company",
    )
    cite = embedded("Volunteer fire company/department")
    if org_name is None:
        return no_value(evidence=[cite])
    return value(org_name, evidence=[cite])

@field_rule(target="ny.source_documents.it245_2025_fill_in.page_1.field_16", type="text", mode="user_entry")
def volunteer_organization_address_2(context):
    org_address = fact(
        context,
        "volunteer_organization_address.volunteer_2",
        type="text",
        label="Address of volunteer fire company/department or ambulance company",
    )
    cite = embedded("Address of volunteer fire company/department or")
    if org_address is None:
        return no_value(evidence=[cite])
    return value(org_address, evidence=[cite])

@field_rule(
    target="ny.source_documents.it245_2025_fill_in.page_1.field_17",
    type="money",
    mode="calculated",
    provides="volunteer_firefighters_ambulance_workers_credit",
)
def volunteer_firefighters_ambulance_workers_credit(context):
    line_1_yes = field(context, "ny.source_documents.it245_2025_fill_in.page_1.field_5", type="choice")
    line_2_yes = field(context, "ny.source_documents.it245_2025_fill_in.page_1.field_7", type="choice")
    line_3_yes = field(context, "ny.source_documents.it245_2025_fill_in.page_1.field_9", type="choice")

    cite_line_1_stop = embedded("If you marked an X in the No box, stop; you do not qualify for this credit.")
    cite_stop = embedded("If you marked an X in the No box at both lines 2 and 3, stop: you do not qualify for this credit.")
    cite_200 = embedded("4 If you marked an X in the Yes box at either line 2 or line 3, but not both enter 200.")
    cite_400 = embedded("If you marked an X in the Yes box at both lines 2 and 3, enter 400 ......................................................")

    if line_1_yes != "yes":
        return no_value(evidence=[cite_line_1_stop])

    is_line_2_yes = line_2_yes == "yes"
    is_line_3_yes = line_3_yes == "yes"

    if is_line_2_yes and is_line_3_yes:
        return value(dollars(400), evidence=[cite_400])
    if is_line_2_yes or is_line_3_yes:
        return value(dollars(200), evidence=[cite_200])
    return no_value(evidence=[cite_stop])
