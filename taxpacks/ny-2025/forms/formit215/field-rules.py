@field_rule(target="ny.source_documents.it215_2025_fill_in.page_1.field_1", type="text", mode="copied")
def taxpayer_name(context):
    name = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name(s) as shown on return",
        description="Name(s) as shown on income tax return",
    )
    return value(name, evidence=[embedded("Name(s) as shown on return")])

@field_rule(target="ny.source_documents.it215_2025_fill_in.page_1.field_2", type="text", mode="copied")
def taxpayer_ssn(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your Social Security number",
        description="Your Social Security number",
    )
    return value(ssn, evidence=[embedded("Your Social Security number")])

@field_rule(target="ny.source_documents.it215_2025_fill_in.page_1.field_3", type="choice", mode="choice")
def line_1_claimed_federal_eic_yes(context):
    claimed = choice(
        context,
        "claimed_federal_eic",
        label="Did you claim the federal earned income credit?",
        description="Did you claim the federal earned income credit? If No, stop; you do not qualify for these credits.",
        options={"yes": "Yes", "no": "No"},
    )
    if claimed == "yes":
        return value("yes", evidence=[
            embedded("Did you claim the federal earned income credit? If No, stop; you do not qualify for these credits."),
            instruction("ny.source_documents.it215i_2025.section_0003", "Line 1: You must have claimed the federal earned income tax credit\nto claim the New York State and New York City EIC."),
        ])
    return no_value(evidence=[
        embedded("Did you claim the federal earned income credit? If No, stop; you do not qualify for these credits."),
    ])

@field_rule(target="ny.source_documents.it215_2025_fill_in.page_1.field_4", type="choice", mode="choice")
def line_1_claimed_federal_eic_no(context):
    claimed = choice(
        context,
        "claimed_federal_eic",
        label="Did you claim the federal earned income credit?",
        description="Did you claim the federal earned income credit? If No, stop; you do not qualify for these credits.",
        options={"yes": "Yes", "no": "No"},
    )
    if claimed == "no":
        return value("no", evidence=[
            embedded("Did you claim the federal earned income credit? If No, stop; you do not qualify for these credits."),
            instruction("ny.source_documents.it215i_2025.section_0003", "Line 1: You must have claimed the federal earned income tax credit\nto claim the New York State and New York City EIC."),
        ])
    return no_value(evidence=[
        embedded("Did you claim the federal earned income credit? If No, stop; you do not qualify for these credits."),
    ])

@field_rule(target="ny.source_documents.it215_2025_fill_in.page_1.field_5", type="choice", mode="choice")
def line_2_investment_income_greater_than_limit_yes(context):
    investment_income_gt_limit = choice(
        context,
        "investment_income_greater_than_limit",
        label="Is your investment income greater than $11,950?",
        description="Is your investment income (see instructions) greater than $11,950? If Yes, stop; you do not qualify for these credits.",
        options={"yes": "Yes", "no": "No"},
    )
    if investment_income_gt_limit == "yes":
        return value("yes", evidence=[
            embedded("Is your investment income (see instructions) greater than $11,950? If Yes, stop; you do not qualify for these credits."),
            instruction("ny.source_documents.it215i_2025.section_0003", "Line 2: If your investment income is more than $11,950, you cannot\nclaim the New York State and New York City EIC."),
        ])
    return no_value(evidence=[
        embedded("Is your investment income (see instructions) greater than $11,950? If Yes, stop; you do not qualify for these credits."),
    ])

@field_rule(target="ny.source_documents.it215_2025_fill_in.page_1.field_6", type="choice", mode="choice")
def line_2_investment_income_greater_than_limit_no(context):
    investment_income_gt_limit = choice(
        context,
        "investment_income_greater_than_limit",
        label="Is your investment income greater than $11,950?",
        description="Is your investment income (see instructions) greater than $11,950? If Yes, stop; you do not qualify for these credits.",
        options={"yes": "Yes", "no": "No"},
    )
    if investment_income_gt_limit == "no":
        return value("no", evidence=[
            embedded("Is your investment income (see instructions) greater than $11,950? If Yes, stop; you do not qualify for these credits."),
            instruction("ny.source_documents.it215i_2025.section_0003", "Line 2: If your investment income is more than $11,950, you cannot\nclaim the New York State and New York City EIC."),
        ])
    return no_value(evidence=[
        embedded("Is your investment income (see instructions) greater than $11,950? If Yes, stop; you do not qualify for these credits."),
    ])

@field_rule(target="ny.source_documents.it215_2025_fill_in.page_1.field_7", type="choice", mode="choice")
def line_3_mfs_considered_unmarried_yes(context):
    mfs_unmarried = choice(
        context,
        "mfs_considered_unmarried_for_eic",
        label="MFS considered unmarried for EIC",
        description="Is your federal filing status Married filing separate and do you meet the requirements to be considered unmarried for the purposes of the earned income credit?",
        options={"yes": "Yes", "no": "No"},
    )
    if mfs_unmarried == "yes":
        return value("yes", evidence=[
            embedded("Is your federal filing status Married filing separate and do you meet the requirements to be considered unmarried"),
        ])
    return no_value(evidence=[
        embedded("Is your federal filing status Married filing separate and do you meet the requirements to be considered unmarried"),
    ])

@field_rule(target="ny.source_documents.it215_2025_fill_in.page_1.field_8", type="choice", mode="choice")
def line_3_mfs_considered_unmarried_no(context):
    mfs_unmarried = choice(
        context,
        "mfs_considered_unmarried_for_eic",
        label="MFS considered unmarried for EIC",
        description="Is your federal filing status Married filing separate and do you meet the requirements to be considered unmarried for the purposes of the earned income credit?",
        options={"yes": "Yes", "no": "No"},
    )
    if mfs_unmarried == "no":
        return value("no", evidence=[
            embedded("Is your federal filing status Married filing separate and do you meet the requirements to be considered unmarried"),
        ])
    return no_value(evidence=[
        embedded("Is your federal filing status Married filing separate and do you meet the requirements to be considered unmarried"),
    ])

@field_rule(target="ny.source_documents.it215_2025_fill_in.page_1.field_9", type="choice", mode="choice")
def line_4_claimed_qualifying_children_yes(context):
    claimed = choice(
        context,
        "claimed_qualifying_children_schedule_eic",
        label="Did you claim qualifying children on your federal Schedule EIC?",
        description="Did you claim qualifying children on your federal Schedule EIC? If No, continue with line 5.",
        options={"yes": "Yes", "no": "No"},
    )
    if claimed == "yes":
        return value("yes", evidence=[
            embedded("Did you claim qualifying children on your federal Schedule EIC? If No, continue with line 5."),
            embedded("Yes"),
        ])
    return no_value(evidence=[
        embedded("Did you claim qualifying children on your federal Schedule EIC? If No, continue with line 5."),
        embedded("Yes"),
    ])

@field_rule(target="ny.source_documents.it215_2025_fill_in.page_1.field_10", type="choice", mode="choice")
def line_4_claimed_qualifying_children_no(context):
    claimed = choice(
        context,
        "claimed_qualifying_children_schedule_eic",
        label="Did you claim qualifying children on your federal Schedule EIC?",
        description="Did you claim qualifying children on your federal Schedule EIC? If No, continue with line 5.",
        options={"yes": "Yes", "no": "No"},
    )
    if claimed == "no":
        return value("no", evidence=[
            embedded("Did you claim qualifying children on your federal Schedule EIC? If No, continue with line 5."),
            embedded("No"),
        ])
    return no_value(evidence=[
        embedded("Did you claim qualifying children on your federal Schedule EIC? If No, continue with line 5."),
        embedded("No"),
    ])

@field_rule(target="ny.source_documents.it215_2025_fill_in.page_1.field_11", type="text", mode="user_entry")
def line_4_child_1_first_name(context):
    val = fact(
        context,
        "qualifying_child_first_name.child_1",
        type="text",
        label="1st Child First name",
    )
    if val is None:
        return no_value(evidence=[embedded("First name")])
    return value(val, evidence=[embedded("First name")])

@field_rule(target="ny.source_documents.it215_2025_fill_in.page_1.field_12", type="text", mode="user_entry")
def line_4_child_1_middle_initial(context):
    val = fact(
        context,
        "qualifying_child_middle_initial.child_1",
        type="text",
        label="1st Child MI",
    )
    if val is None:
        return no_value(evidence=[embedded("MI")])
    return value(val, evidence=[embedded("MI")])

@field_rule(target="ny.source_documents.it215_2025_fill_in.page_1.field_13", type="text", mode="user_entry")
def line_4_child_1_last_name(context):
    val = fact(
        context,
        "qualifying_child_last_name.child_1",
        type="text",
        label="1st Child Last name",
    )
    if val is None:
        return no_value(evidence=[embedded("Last name")])
    return value(val, evidence=[embedded("Last name")])

@field_rule(target="ny.source_documents.it215_2025_fill_in.page_1.field_14", type="text", mode="user_entry")
def line_4_child_1_suffix(context):
    val = fact(
        context,
        "qualifying_child_suffix.child_1",
        type="text",
        label="1st Child Suffix",
    )
    if val is None:
        return no_value(evidence=[embedded("Suffix")])
    return value(val, evidence=[embedded("Suffix")])

@field_rule(target="ny.source_documents.it215_2025_fill_in.page_1.field_15", type="text", mode="user_entry")
def line_4_child_1_relationship(context):
    val = fact(
        context,
        "qualifying_child_relationship.child_1",
        type="text",
        label="1st Child Relationship",
    )
    if val is None:
        return no_value(evidence=[embedded("Relationship")])
    return value(val, evidence=[embedded("Relationship")])

@field_rule(target="ny.source_documents.it215_2025_fill_in.page_1.field_16", type="whole_number", mode="user_entry")
def line_4_child_1_months_lived_with_taxpayer(context):
    val = fact(
        context,
        "qualifying_child_months_lived_with_taxpayer.child_1",
        type="whole_number",
        label="1st Child No. of months lived with you",
    )
    if val is None:
        return no_value(evidence=[embedded("No. of months\nlived with you")])
    return value(val, evidence=[embedded("No. of months\nlived with you")])

@field_rule(target="ny.source_documents.it215_2025_fill_in.page_1.field_17", type="boolean", mode="user_entry")
def line_4_child_1_is_full_time_student(context):
    val = fact(
        context,
        "qualifying_child_is_full_time_student.child_1",
        type="boolean",
        label="1st Child Full-time student*",
    )
    if val is None:
        return no_value(evidence=[embedded("Full-time\nstudent*")])
    return value(val, evidence=[embedded("Full-time\nstudent*")])

@field_rule(target="ny.source_documents.it215_2025_fill_in.page_1.field_18", type="boolean", mode="user_entry")
def line_4_child_1_is_disabled(context):
    val = fact(
        context,
        "qualifying_child_is_disabled.child_1",
        type="boolean",
        label="1st Child Person with disability*",
    )
    if val is None:
        return no_value(evidence=[embedded("Person with\ndisability*")])
    return value(val, evidence=[embedded("Person with\ndisability*")])

@field_rule(target="ny.source_documents.it215_2025_fill_in.page_1.field_19", type="text", mode="user_entry")
def line_4_child_1_ssn(context):
    val = fact(
        context,
        "qualifying_child_ssn.child_1",
        type="text",
        label="1st Child Social Security number",
    )
    if val is None:
        return no_value(evidence=[embedded("Social Security number")])
    return value(val, evidence=[embedded("Social Security number")])

@field_rule(target="ny.source_documents.it215_2025_fill_in.page_1.field_20", type="date", mode="user_entry")
def line_4_child_1_date_of_birth(context):
    val = fact(
        context,
        "qualifying_child_date_of_birth.child_1",
        type="date",
        label="1st Child Date of birth (mmddyyyy)",
    )
    if val is None:
        return no_value(evidence=[embedded("Date of birth (mmddyyyy)")])
    return value(val, evidence=[embedded("Date of birth (mmddyyyy)")])

@field_rule(target="ny.source_documents.it215_2025_fill_in.page_1.field_21", type="text", mode="user_entry")
def line_4_child_2_first_name(context):
    val = fact(
        context,
        "qualifying_child_first_name.child_2",
        type="text",
        label="2nd Child First name",
    )
    if val is None:
        return no_value(evidence=[embedded("First name")])
    return value(val, evidence=[embedded("First name")])

@field_rule(target="ny.source_documents.it215_2025_fill_in.page_1.field_22", type="text", mode="user_entry")
def line_4_child_2_middle_initial(context):
    val = fact(
        context,
        "qualifying_child_middle_initial.child_2",
        type="text",
        label="2nd Child MI",
    )
    if val is None:
        return no_value(evidence=[embedded("MI")])
    return value(val, evidence=[embedded("MI")])

@field_rule(target="ny.source_documents.it215_2025_fill_in.page_1.field_23", type="text", mode="user_entry")
def line_4_child_2_last_name(context):
    val = fact(
        context,
        "qualifying_child_last_name.child_2",
        type="text",
        label="2nd Child Last name",
    )
    if val is None:
        return no_value(evidence=[embedded("Last name")])
    return value(val, evidence=[embedded("Last name")])

@field_rule(target="ny.source_documents.it215_2025_fill_in.page_1.field_24", type="text", mode="user_entry")
def line_4_child_2_suffix(context):
    val = fact(
        context,
        "qualifying_child_suffix.child_2",
        type="text",
        label="2nd Child Suffix",
    )
    if val is None:
        return no_value(evidence=[embedded("Suffix")])
    return value(val, evidence=[embedded("Suffix")])

@field_rule(target="ny.source_documents.it215_2025_fill_in.page_1.field_25", type="text", mode="user_entry")
def line_4_child_2_relationship(context):
    val = fact(
        context,
        "qualifying_child_relationship.child_2",
        type="text",
        label="2nd Child Relationship",
    )
    if val is None:
        return no_value(evidence=[embedded("Relationship")])
    return value(val, evidence=[embedded("Relationship")])

@field_rule(target="ny.source_documents.it215_2025_fill_in.page_1.field_26", type="whole_number", mode="user_entry")
def line_4_child_2_months_lived_with_taxpayer(context):
    val = fact(
        context,
        "qualifying_child_months_lived_with_taxpayer.child_2",
        type="whole_number",
        label="2nd Child No. of months lived with you",
    )
    if val is None:
        return no_value(evidence=[embedded("No. of months\nlived with you")])
    return value(val, evidence=[embedded("No. of months\nlived with you")])

@field_rule(target="ny.source_documents.it215_2025_fill_in.page_1.field_27", type="boolean", mode="user_entry")
def line_4_child_2_is_full_time_student(context):
    val = fact(
        context,
        "qualifying_child_is_full_time_student.child_2",
        type="boolean",
        label="2nd Child Full-time student*",
    )
    if val is None:
        return no_value(evidence=[embedded("Full-time\nstudent*")])
    return value(val, evidence=[embedded("Full-time\nstudent*")])

@field_rule(target="ny.source_documents.it215_2025_fill_in.page_1.field_28", type="boolean", mode="user_entry")
def line_4_child_2_is_disabled(context):
    val = fact(
        context,
        "qualifying_child_is_disabled.child_2",
        type="boolean",
        label="2nd Child Person with disability*",
    )
    if val is None:
        return no_value(evidence=[embedded("Person with\ndisability*")])
    return value(val, evidence=[embedded("Person with\ndisability*")])

@field_rule(target="ny.source_documents.it215_2025_fill_in.page_1.field_29", type="text", mode="user_entry")
def line_4_child_2_ssn(context):
    val = fact(
        context,
        "qualifying_child_ssn.child_2",
        type="text",
        label="2nd Child Social Security number",
    )
    if val is None:
        return no_value(evidence=[embedded("Social Security number")])
    return value(val, evidence=[embedded("Social Security number")])

@field_rule(target="ny.source_documents.it215_2025_fill_in.page_1.field_30", type="date", mode="user_entry")
def line_4_child_2_date_of_birth(context):
    val = fact(
        context,
        "qualifying_child_date_of_birth.child_2",
        type="date",
        label="2nd Child Date of birth (mmddyyyy)",
    )
    if val is None:
        return no_value(evidence=[embedded("Date of birth (mmddyyyy)")])
    return value(val, evidence=[embedded("Date of birth (mmddyyyy)")])

@field_rule(target="ny.source_documents.it215_2025_fill_in.page_1.field_31", type="text", mode="user_entry")
def line_4_child_3_first_name(context):
    val = fact(
        context,
        "qualifying_child_first_name.child_3",
        type="text",
        label="3rd Child First name",
    )
    if val is None:
        return no_value(evidence=[embedded("First name")])
    return value(val, evidence=[embedded("First name")])

@field_rule(target="ny.source_documents.it215_2025_fill_in.page_1.field_32", type="text", mode="user_entry")
def line_4_child_3_middle_initial(context):
    val = fact(
        context,
        "qualifying_child_middle_initial.child_3",
        type="text",
        label="3rd Child MI",
    )
    if val is None:
        return no_value(evidence=[embedded("MI")])
    return value(val, evidence=[embedded("MI")])

@field_rule(target="ny.source_documents.it215_2025_fill_in.page_1.field_33", type="text", mode="user_entry")
def line_4_child_3_last_name(context):
    val = fact(
        context,
        "qualifying_child_last_name.child_3",
        type="text",
        label="3rd Child Last name",
    )
    if val is None:
        return no_value(evidence=[embedded("Last name")])
    return value(val, evidence=[embedded("Last name")])

@field_rule(target="ny.source_documents.it215_2025_fill_in.page_1.field_34", type="text", mode="user_entry")
def line_4_child_3_suffix(context):
    val = fact(
        context,
        "qualifying_child_suffix.child_3",
        type="text",
        label="3rd Child Suffix",
    )
    if val is None:
        return no_value(evidence=[embedded("Suffix")])
    return value(val, evidence=[embedded("Suffix")])

@field_rule(target="ny.source_documents.it215_2025_fill_in.page_1.field_35", type="text", mode="user_entry")
def line_4_child_3_relationship(context):
    val = fact(
        context,
        "qualifying_child_relationship.child_3",
        type="text",
        label="3rd Child Relationship",
    )
    if val is None:
        return no_value(evidence=[embedded("Relationship")])
    return value(val, evidence=[embedded("Relationship")])

@field_rule(target="ny.source_documents.it215_2025_fill_in.page_1.field_36", type="whole_number", mode="user_entry")
def line_4_child_3_months_lived_with_taxpayer(context):
    val = fact(
        context,
        "qualifying_child_months_lived_with_taxpayer.child_3",
        type="whole_number",
        label="3rd Child No. of months lived with you",
    )
    if val is None:
        return no_value(evidence=[embedded("No. of months\nlived with you")])
    return value(val, evidence=[embedded("No. of months\nlived with you")])

@field_rule(target="ny.source_documents.it215_2025_fill_in.page_1.field_37", type="boolean", mode="user_entry")
def line_4_child_3_is_full_time_student(context):
    val = fact(
        context,
        "qualifying_child_is_full_time_student.child_3",
        type="boolean",
        label="3rd Child Full-time student*",
    )
    if val is None:
        return no_value(evidence=[embedded("Full-time\nstudent*")])
    return value(val, evidence=[embedded("Full-time\nstudent*")])

@field_rule(target="ny.source_documents.it215_2025_fill_in.page_1.field_38", type="boolean", mode="user_entry")
def line_4_child_3_is_disabled(context):
    val = fact(
        context,
        "qualifying_child_is_disabled.child_3",
        type="boolean",
        label="3rd Child Person with disability*",
    )
    if val is None:
        return no_value(evidence=[embedded("Person with\ndisability*")])
    return value(val, evidence=[embedded("Person with\ndisability*")])

@field_rule(target="ny.source_documents.it215_2025_fill_in.page_1.field_39", type="text", mode="user_entry")
def line_4_child_3_ssn(context):
    val = fact(
        context,
        "qualifying_child_ssn.child_3",
        type="text",
        label="3rd Child Social Security number",
    )
    if val is None:
        return no_value(evidence=[embedded("Social Security number")])
    return value(val, evidence=[embedded("Social Security number")])

@field_rule(target="ny.source_documents.it215_2025_fill_in.page_1.field_40", type="date", mode="user_entry")
def line_4_child_3_date_of_birth(context):
    val = fact(
        context,
        "qualifying_child_date_of_birth.child_3",
        type="date",
        label="3rd Child Date of birth (mmddyyyy)",
    )
    if val is None:
        return no_value(evidence=[embedded("Date of birth (mmddyyyy)")])
    return value(val, evidence=[embedded("Date of birth (mmddyyyy)")])

@field_rule(target="ny.source_documents.it215_2025_fill_in.page_1.field_41", type="choice", mode="choice")
def line_5_irs_figuring_eic_yes(context):
    irs_figuring = choice(
        context,
        "irs_figuring_eic",
        label="Is the IRS figuring your federal earned income credit (EIC) for you?",
        description="Is the IRS figuring your federal earned income credit (EIC) for you? - Yes",
        options={"yes": "Yes", "no": "No"},
    )
    if irs_figuring == "yes":
        return value("yes", evidence=[
            embedded("Is the IRS figuring your federal earned income credit (EIC) for you?"),
            embedded("Yes"),
        ])
    return no_value(evidence=[
        embedded("Is the IRS figuring your federal earned income credit (EIC) for you?"),
        embedded("Yes"),
    ])

@field_rule(target="ny.source_documents.it215_2025_fill_in.page_1.field_42", type="choice", mode="choice")
def line_5_irs_figuring_eic_no(context):
    irs_figuring = choice(
        context,
        "irs_figuring_eic",
        label="Is the IRS figuring your federal earned income credit (EIC) for you?",
        description="Is the IRS figuring your federal earned income credit (EIC) for you? - No",
        options={"yes": "Yes", "no": "No"},
    )
    if irs_figuring == "no":
        return value("no", evidence=[
            embedded("Is the IRS figuring your federal earned income credit (EIC) for you?"),
            embedded("No"),
        ])
    return no_value(evidence=[
        embedded("Is the IRS figuring your federal earned income credit (EIC) for you?"),
        embedded("No"),
    ])

@field_rule(target="ny.source_documents.it215_2025_fill_in.page_1.field_43", type="money", mode="user_entry")
def line_6_wages_salaries_tips(context):
    val = fact(
        context,
        "wages_salaries_tips",
        type="money",
        label="Wages, salaries, tips, etc., from Worksheet A line 3, in the instructions.",
    )
    if val is None:
        return no_value(evidence=[
            embedded("Wages, salaries, tips, etc., from Worksheet A line 3, in the instructions."),
            instruction("ny.source_documents.it215i_2025.section_0003", "Line 6: Complete Worksheet A to determine the amount to enter on\nline 6."),
        ])
    return value(val, evidence=[
        embedded("Wages, salaries, tips, etc., from Worksheet A line 3, in the instructions."),
        instruction("ny.source_documents.it215i_2025.section_0003", "Line 6: Complete Worksheet A to determine the amount to enter on\nline 6."),
    ])

@field_rule(target="ny.source_documents.it215_2025_fill_in.page_1.field_44", type="money", mode="user_entry")
def line_7_earned_income_adjustments(context):
    val = fact(
        context,
        "earned_income_adjustments",
        type="money",
        label="Earned income adjustments",
        description="Earned income adjustments (see instructions)",
    )
    if val is None:
        return no_value(evidence=[
            embedded("Earned income adjustments (see instructions)"),
            instruction("ny.source_documents.it215i_2025.section_0005", "Line 7: Enter on line 7 any amount you received as a Medicaid\nwaiver payment that you excluded on your federal return and want\nto exclude from your earned income."),
        ])
    return value(val, evidence=[
        embedded("Earned income adjustments (see instructions)"),
        instruction("ny.source_documents.it215i_2025.section_0005", "Line 7: Enter on line 7 any amount you received as a Medicaid\nwaiver payment that you excluded on your federal return and want\nto exclude from your earned income."),
    ])

@field_rule(target="ny.source_documents.it215_2025_fill_in.page_1.field_45", type="money", mode="user_entry")
def line_8_business_income_or_loss(context):
    val = fact(
        context,
        "business_income_or_loss",
        type="money",
        label="Business income or loss",
        description="Business income or loss (see instructions)",
    )
    if val is None:
        return no_value(evidence=[
            embedded("Business income or loss (see instructions)"),
            instruction("ny.source_documents.it215i_2025.section_0005", "Line 8: Complete only if you filed federal Form 1040, Schedule 1,\nAdditional Income and Adjustments to Income. Enter the amount of\nbusiness income or loss (the total of lines 1e, 2c, and 3) from your\nfederal Form 1040 instructions, Earned Income Credit Worksheet B.\nUse a minus sign to show a loss or a negative amount."),
        ])
    return value(val, evidence=[
        embedded("Business income or loss (see instructions)"),
        instruction("ny.source_documents.it215i_2025.section_0005", "Line 8: Complete only if you filed federal Form 1040, Schedule 1,\nAdditional Income and Adjustments to Income. Enter the amount of\nbusiness income or loss (the total of lines 1e, 2c, and 3) from your\nfederal Form 1040 instructions, Earned Income Credit Worksheet B.\nUse a minus sign to show a loss or a negative amount."),
    ])

@field_rule(target="ny.source_documents.it215_2025_fill_in.page_1.field_46", type="text", mode="user_entry")
def line_8_business_ein(context):
    val = fact(
        context,
        "business_ein",
        type="text",
        label="Employer identification number",
        description="Employer identification number (see instructions)...",
    )
    if val is None:
        return no_value(evidence=[
            embedded("Employer identification number (see instructions)..."),
            instruction("ny.source_documents.it215i_2025.section_0005", "Be sure to enter the employer identification number (EIN) for your\nbusiness. If you have income or loss from more than one business,\nenter the EIN representing your primary business activity. If your\nprimary business activity does not have an EIN, enter your SSN."),
        ])
    return value(val, evidence=[
        embedded("Employer identification number (see instructions)..."),
        instruction("ny.source_documents.it215i_2025.section_0005", "Be sure to enter the employer identification number (EIN) for your\nbusiness. If you have income or loss from more than one business,\nenter the EIN representing your primary business activity. If your\nprimary business activity does not have an EIN, enter your SSN."),
    ])

@field_rule(target="ny.source_documents.it215_2025_fill_in.page_1.field_47", type="money", mode="copied")
def line_9_federal_agi(context):
    val = semantic_value(context, "federal_adjusted_gross_income", type="money")
    if val is None:
        val = semantic_value(context, "federal_adjusted_gross_income.federal", type="money")
    if val is None:
        val = fact(
            context,
            "federal_adjusted_gross_income",
            type="money",
            label="Federal adjusted gross income",
            description="Enter your federal adjusted gross income (from Form IT-201, line 19, or Form IT-203, line 19, Federal amount column)",
        )
    if val is None:
        return no_value(evidence=[
            embedded("Enter your federal adjusted gross income (from Form IT-201, line 19, or Form IT-203, line 19, Federal amount column)"),
        ])
    return value(val, evidence=[
        embedded("Enter your federal adjusted gross income (from Form IT-201, line 19, or Form IT-203, line 19, Federal amount column)"),
    ])

@field_rule(target="ny.source_documents.it215_2025_fill_in.page_1.field_48", type="money", mode="user_entry")
def line_10_federal_eic_claimed(context):
    val = fact(
        context,
        "federal_eic_claimed",
        type="money",
        label="Amount of federal EIC claimed",
        description="Amount of federal EIC claimed (from federal Form 1040, line 27a)",
    )
    if val is None:
        return no_value(evidence=[
            embedded("Amount of federal EIC claimed (from federal Form 1040, line 27a)"),
        ])
    return value(val, evidence=[
        embedded("Amount of federal EIC claimed (from federal Form 1040, line 27a)"),
    ])

@field_rule(
    target="ny.source_documents.it215_2025_fill_in.page_1.field_49",
    type="money",
    mode="calculated",
    provides="it215_tentative_nys_eic",
)
def line_12_tentative_nys_eic(context):
    line_10 = field(
        context,
        "ny.source_documents.it215_2025_fill_in.page_1.field_48",
        type="money",
    )
    if line_10 is None:
        return no_value(
            evidence=[
                embedded("Tentative NYS EIC (multiply line 10 by line 11; see instructions)"),
            ]
        )
    result = round_dollars(line_10 * 0.30)
    return value(
        result,
        evidence=[
            embedded("Tentative NYS EIC (multiply line 10 by line 11; see instructions)"),
            embedded("New York State earned income credit (NYS EIC) rate 30% (.30)"),
        ],
    )

@field_rule(
    target="ny.source_documents.it215_2025_fill_in.page_1.field_50",
    type="money",
    mode="copied",
)
def line_13_worksheet_b_line_5(context):
    val = field(
        context,
        "ny.source_documents.it215_2025_fill_in.page_2.field_17",
        type="money",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("Enter the amount from Worksheet B, line 5, on the back of this form..................."),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("Enter the amount from Worksheet B, line 5, on the back of this form..................."),
        ],
    )

@field_rule(
    target="ny.source_documents.it215_2025_fill_in.page_1.field_51",
    type="money",
    mode="copied",
)
def line_14_nys_household_credit(context):
    val = semantic_value(context, "nys_household_credit", type="money")
    if val is None:
        return no_value(
            evidence=[
                embedded("New York State household credit (from Form IT-201, line 40, or Form IT-203, line 39)..."),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("New York State household credit (from Form IT-201, line 40, or Form IT-203, line 39)..."),
        ],
    )

@field_rule(
    target="ny.source_documents.it215_2025_fill_in.page_1.field_52",
    type="money",
    mode="calculated",
    provides="smaller_of_line_13_or_line_14",
)
def line_15_smaller_of_line_13_or_line_14(context):
    line_12 = field(
        context,
        "ny.source_documents.it215_2025_fill_in.page_1.field_49",
        type="money",
    )
    if line_12 is None:
        return no_value(
            evidence=[
                embedded("Enter the smaller of line 13 or line 14"),
            ]
        )
    line_13 = field(
        context,
        "ny.source_documents.it215_2025_fill_in.page_1.field_50",
        type="money",
        blank="zero",
    )
    line_14 = field(
        context,
        "ny.source_documents.it215_2025_fill_in.page_1.field_51",
        type="money",
        blank="zero",
    )
    result = min(line_13, line_14)
    return value(
        result,
        evidence=[
            embedded("Enter the smaller of line 13 or line 14"),
        ],
    )

@field_rule(
    target="ny.source_documents.it215_2025_fill_in.page_1.field_53",
    type="money",
    mode="calculated",
    provides="it215_allowable_nys_eic",
)
def line_16_allowable_nys_eic(context):
    line_12 = field(
        context,
        "ny.source_documents.it215_2025_fill_in.page_1.field_49",
        type="money",
    )
    if line_12 is None:
        return no_value(
            evidence=[
                embedded("Allowable New York State earned income credit (subtract line 15 from line 12; see instructions)"),
            ]
        )
    line_15 = field(
        context,
        "ny.source_documents.it215_2025_fill_in.page_1.field_52",
        type="money",
        blank="zero",
    )
    result = max(dollars(0), line_12 - line_15)
    return value(
        result,
        evidence=[
            embedded("Allowable New York State earned income credit (subtract line 15 from line 12; see instructions)"),
            instruction("ny.source_documents.it215i_2025.section_0005", "Line 16: Allowable New York State earned income credit."),
        ],
    )

@field_rule(
    target="ny.source_documents.it215_2025_fill_in.page_1.field_54",
    type="money",
    mode="calculated",
    provides="mfs_allowable_nys_eic",
)
def line_17_mfs_allowable_nys_eic(context):
    line_16 = field(
        context,
        "ny.source_documents.it215_2025_fill_in.page_1.field_53",
        type="money",
    )
    claimed_share = fact(
        context,
        "taxpayer_share_of_nys_eic",
        type="money",
        label="Portion of New York State EIC you are claiming",
        description="Enter the portion of the line 16 credit you are claiming on your return",
    )
    if line_16 is None or claimed_share is None:
        return no_value(
            evidence=[
                embedded("Complete only if you filed your federal return as Married filing joint, but are required to file your New York State"),
                embedded("return as Married filing separate return (see instructions)."),
                instruction("ny.source_documents.it215i_2025.section_0005", "Line 17: Complete this line only if you filed a joint federal return\nbut are required to file separate New York State returns."),
            ]
        )
    result = max(dollars(0), min(claimed_share, line_16))
    return value(
        result,
        evidence=[
            embedded("Complete only if you filed your federal return as Married filing joint, but are required to file your New York State"),
            embedded("return as Married filing separate return (see instructions)."),
            instruction("ny.source_documents.it215i_2025.section_0005", "Line 17: Complete this line only if you filed a joint federal return\nbut are required to file separate New York State returns."),
            instruction("ny.source_documents.it215i_2025.section_0005", "You and your spouse may agree to split the total amount on line 16\nhowever you choose, but the combined amount of both spouses’\nNew York State credits cannot exceed the amount on line 16. Enter\non line 17, the portion of the credit you are claiming"),
        ],
    )

@field_rule(
    target="ny.source_documents.it215_2025_fill_in.page_1.field_55",
    type="money",
    mode="user_entry",
)
def line_17_joint_federal_agi(context):
    val = fact(
        context,
        "joint_federal_agi",
        type="money",
        label="Joint federal adjusted gross income",
        description="Joint federal adjusted gross income",
    )
    if val is None:
        return no_value(evidence=[embedded("Joint federal adjusted gross income")])
    return value(val, evidence=[embedded("Joint federal adjusted gross income")])

@field_rule(
    target="ny.source_documents.it215_2025_fill_in.page_2.field_1",
    type="money",
    mode="copied",
)
def line_18_nys_eic_part_year_credit(context):
    val = fact(
        context,
        "nys_eic_part_year_credit",
        type="money",
        label="Enter your New York State earned income credit (from line 16 or line 17)",
        description="Enter your New York State earned income credit (from line 16 or line 17)",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("Enter your New York State earned income credit (from line 16 or line 17)"),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("Enter your New York State earned income credit (from line 16 or line 17)"),
        ],
    )

@field_rule(
    target="ny.source_documents.it215_2025_fill_in.page_2.field_2",
    type="money",
    mode="copied",
)
def line_19_tax_less_child_care_credit(context):
    val = semantic_value(
        context,
        "tax_less_child_care_credit",
        type="money",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("Enter the amount from Form IT-203, line 42"),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("Enter the amount from Form IT-203, line 42"),
        ],
    )

@field_rule(
    target="ny.source_documents.it215_2025_fill_in.page_2.field_3",
    type="money",
    mode="calculated",
    provides="part_year_eic_less_tax",
)
def line_20_part_year_eic_less_tax(context):
    line_18 = field(
        context,
        "ny.source_documents.it215_2025_fill_in.page_2.field_1",
        type="money",
    )
    line_19 = field(
        context,
        "ny.source_documents.it215_2025_fill_in.page_2.field_2",
        type="money",
        blank="zero",
    )
    if line_18 is None:
        return no_value(
            evidence=[
                embedded("Subtract line 19 from line 18"),
            ]
        )
    if line_19 >= line_18:
        return no_value(
            evidence=[
                embedded("– If line 19 is equal to or more than line 18, stop."),
            ]
        )
    return value(
        line_18 - line_19,
        evidence=[
            embedded("Subtract line 19 from line 18"),
            embedded("– If line 19 is equal to or more than line 18, stop."),
        ],
    )

@field_rule(
    target="ny.source_documents.it215_2025_fill_in.page_2.field_4",
    type="money",
    mode="copied",
)
def line_21_tax_after_excess_child_and_dependent_care_credit(context):
    val = semantic_value(
        context,
        "tax_after_excess_child_and_dependent_care_credit",
        type="money",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("Enter the amount from Form IT-203-ATT, line 31 (If you do not have to file Form IT-203-ATT, leave blank and continue on line 22 below.)"),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("Enter the amount from Form IT-203-ATT, line 31 (If you do not have to file Form IT-203-ATT, leave blank and continue on line 22 below.)"),
        ],
    )

@field_rule(
    target="ny.source_documents.it215_2025_fill_in.page_2.field_5",
    type="money",
    mode="calculated",
    provides="part_year_eic_after_nonrefundable_credits",
)
def line_22_part_year_eic_after_nonrefundable_credits(context):
    line_20 = field(
        context,
        "ny.source_documents.it215_2025_fill_in.page_2.field_3",
        type="money",
    )
    line_21 = field(
        context,
        "ny.source_documents.it215_2025_fill_in.page_2.field_4",
        type="money",
        blank="zero",
    )
    if line_20 is None:
        return no_value(
            evidence=[
                embedded("Subtract line 21 from line 20"),
            ]
        )
    if line_21 >= line_20:
        return no_value(
            evidence=[
                embedded("– If Form IT-215, line 21, is equal to or more than Form IT-215, line 20, stop. Do not continue\nwith this calculation. Enter the amount from line 20 above on Form IT-203-ATT, line 32."),
            ]
        )
    return value(
        line_20 - line_21,
        evidence=[
            embedded("Subtract line 21 from line 20"),
            embedded("– If Form IT-215, line 21, is less than Form IT-215, line 20, enter the amount from line 20 above on\nForm IT-203-ATT, line 32, and continue on line 22 below."),
        ],
    )

@field_rule(
    target="ny.source_documents.it215_2025_fill_in.page_2.field_6",
    type="money",
    mode="user_entry",
)
def line_23_part_year_nys_source_income(context):
    val = fact(
        context,
        "part_year_nys_source_income",
        type="money",
        label="Amount from line 19, Column D, of Part-year resident income allocation worksheet, in Form IT-203-I",
        description="Amount from line 19, Column D, of Part-year resident income allocation worksheet, in Form IT-203-I (see instructions)",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("Amount from line 19, Column D, of Part-year resident income allocation worksheet,\nin Form IT-203-I (see instructions)"),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("Amount from line 19, Column D, of Part-year resident income allocation worksheet,\nin Form IT-203-I (see instructions)"),
        ],
    )

@field_rule(
    target="ny.source_documents.it215_2025_fill_in.page_2.field_7",
    type="money",
    mode="copied",
)
def line_24_federal_adjusted_gross_income_federal(context):
    val = semantic_value(
        context,
        "federal_adjusted_gross_income.federal",
        type="money",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("Enter the amount from Form IT-203, line 19, Federal amount column"),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("Enter the amount from Form IT-203, line 19, Federal amount column"),
        ],
    )

@field_rule(
    target="ny.source_documents.it215_2025_fill_in.page_2.field_8",
    type="rate",
    mode="calculated",
    provides="part_year_income_percentage",
)
def line_25_part_year_income_percentage(context):
    line_23 = field(
        context,
        "ny.source_documents.it215_2025_fill_in.page_2.field_6",
        type="money",
    )
    line_24 = field(
        context,
        "ny.source_documents.it215_2025_fill_in.page_2.field_7",
        type="money",
    )
    if line_23 is None or line_24 is None:
        return no_value(
            evidence=[
                embedded("Divide line 23 by line 24 (round the result to the fourth decimal place). This amount cannot exceed 100% (1.0000) (see instr.)"),
            ]
        )
    if line_23 < dollars(0):
        return no_value(
            evidence=[
                instruction("ny.source_documents.it215i_2025.section_0006", "Line 23: If this amount is less than zero, stop; you have no New\nYork State EIC available to be refunded."),
            ]
        )
    if line_24 <= dollars(0):
        if line_23 > dollars(0):
            return value(
                1.0,
                evidence=[
                    instruction("ny.source_documents.it215i_2025.section_0006", "If the amount on line 24 is less\nthan zero, but the amount on line 23 is more than zero, enter 100%."),
                ],
            )
        return value(
            0.0,
            evidence=[
                instruction("ny.source_documents.it215i_2025.section_0006", "If the result is zero percent (0%), you have no New York State EIC\navailable to be refunded. Do not complete line 26."),
            ],
        )
    computed_ratio = round_rate(line_23 / line_24, 4)
    capped_ratio = min(1.0, max(0.0, computed_ratio))
    return value(
        capped_ratio,
        evidence=[
            embedded("Divide line 23 by line 24 (round the result to the fourth decimal place). This amount cannot exceed 100% (1.0000) (see instr.)"),
            instruction("ny.source_documents.it215i_2025.section_0006", "Line 25: Divide line 23 by line 24 and round the result to the fourth\ndecimal place (do not enter more than 100% (1.0000) even if your\nactual result is more than 100%)."),
        ],
    )

@field_rule(
    target="ny.source_documents.it215_2025_fill_in.page_2.field_9",
    type="money",
    mode="calculated",
    provides="part_year_resident_allowable_eic",
)
def line_26_part_year_resident_allowable_eic(context):
    line_22 = field(
        context,
        "ny.source_documents.it215_2025_fill_in.page_2.field_5",
        type="money",
    )
    line_25 = field(
        context,
        "ny.source_documents.it215_2025_fill_in.page_2.field_8",
        type="rate",
    )
    if line_22 is None or line_25 is None:
        return no_value(
            evidence=[
                embedded("Multiply line 22 by line 25. Enter the result here and on Form IT-203-ATT, line 10"),
            ]
        )
    if line_25 <= 0.0:
        return no_value(
            evidence=[
                instruction("ny.source_documents.it215i_2025.section_0006", "If the result is zero percent (0%), you have no New York State EIC\navailable to be refunded. Do not complete line 26."),
            ]
        )
    result = round_dollars(line_22 * line_25)
    return value(
        result,
        evidence=[
            embedded("Multiply line 22 by line 25. Enter the result here and on Form IT-203-ATT, line 10"),
            instruction("ny.source_documents.it215i_2025.section_0006", "Line 26: If line 25 is greater than 0%, multiply line 22 by line 25.\nEnter this amount on Form IT-203-ATT, line 10, and submit\nForm IT-215 with your Form IT-203."),
        ],
    )

@field_rule(
    target="ny.source_documents.it215_2025_fill_in.page_2.field_10",
    type="money",
    mode="calculated",
    provides="it215_nyc_eic",
)
def line_27_nyc_eic(context):
    line_10 = field(
        context,
        "ny.source_documents.it215_2025_fill_in.page_1.field_48",
        type="money",
    )
    if line_10 is None or line_10 <= dollars(0):
        return no_value(
            evidence=[
                embedded("Enter the amount from Worksheet C, here and on Form IT-201, line 70,"),
                embedded("or Form IT-203-ATT, line 11."),
                instruction("ny.source_documents.it215i_2025.section_0011", "1 Enter the amount from Form IT-215, line 10"),
            ]
        )

    tp_nyc_months = fact(
        context,
        "taxpayer_months_lived_in_nyc",
        type="whole_number",
        label="(1) Number of months you lived in NYC in 2025",
    )
    sp_nyc_months = fact(
        context,
        "spouse_months_lived_in_nyc",
        type="whole_number",
        label="(2) Number of months your spouse lived in NYC in 2025",
    )
    nyc_res_tax = semantic_value(context, "nyc_resident_tax", type="money")
    col_b_check = semantic_value(
        context,
        "new_york_adjusted_gross_income_nyc_resident_period",
        type="money",
    )
    is_nyc_eligible = (
        (tp_nyc_months is not None and tp_nyc_months > 0)
        or (sp_nyc_months is not None and sp_nyc_months > 0)
        or nyc_res_tax is not None
        or col_b_check is not None
    )
    if not is_nyc_eligible:
        return no_value(
            evidence=[
                embedded("Enter the amount from Worksheet C, here and on Form IT-201, line 70,"),
                embedded("or Form IT-203-ATT, line 11."),
            ]
        )

    nyagi = semantic_value(context, "new_york_adjusted_gross_income", type="money")
    if nyagi is None:
        nyagi = semantic_value(
            context, "new_york_adjusted_gross_income_federal", type="money"
        )
    if nyagi is None:
        nyagi = semantic_value(
            context, "new_york_adjusted_gross_income_nys", type="money"
        )
    if nyagi is None:
        return no_value(
            evidence=[
                embedded("Enter the amount from Worksheet C, here and on Form IT-201, line 70,"),
                embedded("or Form IT-203-ATT, line 11."),
                instruction(
                    "ny.source_documents.it215i_2025.section_0010",
                    "1. Enter the amount from Form IT-201,\nline 33 or Form IT-203, line 32, New\nYork adjusted gross income",
                ),
            ]
        )

    rate_table_line_2 = lookup(
        context,
        "ny.formit215.nyc_eic_rate_table",
        keys=[nyagi],
        type="money",
        column="line_2_amount",
    )
    rate_table_line_5 = lookup(
        context,
        "ny.formit215.nyc_eic_rate_table",
        keys=[nyagi],
        type="rate",
        column="line_5_amount",
    )
    rate_table_line_6 = lookup(
        context,
        "ny.formit215.nyc_eic_rate_table",
        keys=[nyagi],
        type="rate",
        column="line_6_amount",
    )

    if rate_table_line_2 is not None and rate_table_line_5 is not None:
        line_3_amount = max(dollars(0), nyagi - rate_table_line_2)
        line_4_rate = round_rate(((line_3_amount / dollars(1)) * Decimal("0.00002")), 4)
        nyc_eic_rate = rate_table_line_5 - line_4_rate
    elif rate_table_line_6 is not None:
        nyc_eic_rate = rate_table_line_6
    else:
        return no_value(
            evidence=[
                embedded("Enter the amount from Worksheet C, here and on Form IT-201, line 70,"),
                embedded("or Form IT-203-ATT, line 11."),
                instruction(
                    "ny.source_documents.it215i_2025.section_0010",
                    "6. Subtract line 4 from line 5 or enter the\ndecimal from the NYC EIC rate table.",
                ),
            ]
        )

    allowable_nyc_eic = round_dollars(line_10 * nyc_eic_rate)

    col_b = semantic_value(
        context,
        "new_york_adjusted_gross_income_nyc_resident_period",
        type="money",
    )
    col_a = semantic_value(
        context,
        "new_york_adjusted_gross_income_all_sources",
        type="money",
    )

    if col_b is not None and col_a is not None:
        if col_a <= dollars(0):
            if col_b > dollars(0):
                ratio = 1.0
            else:
                ratio = 0.0
        else:
            computed_ratio = round_rate(col_b / col_a, 4)
            ratio = min(1.0, max(0.0, computed_ratio))
        result = max(dollars(0), round_dollars(allowable_nyc_eic * ratio))
        return value(
            result,
            evidence=[
                embedded("Enter the amount from Worksheet C, here and on Form IT-201, line 70,"),
                embedded("or Form IT-203-ATT, line 11."),
                instruction(
                    "ny.source_documents.it215i_2025.section_0010",
                    "Multiply line 3 by .00002 (round the\nresult to four decimal places)",
                ),
                instruction(
                    "ny.source_documents.it215i_2025.section_0010",
                    "Subtract line 4 from line 5 or enter the\ndecimal from the NYC EIC rate table.",
                ),
                instruction(
                    "ny.source_documents.it215i_2025.section_0011",
                    "3 Allowable NYC EIC (multiply line 1 by line 2)",
                ),
                instruction(
                    "ny.source_documents.it215i_2025.section_0011",
                    "Divide line 6 by line 7 (round the result to four decimal places; cannot exceed 1.000).",
                ),
                instruction(
                    "ny.source_documents.it215i_2025.section_0011",
                    "9 Part-year NYC resident EIC (multiply line 5 by line 8). Enter this amount on\n  Form IT-215, line 27; and on Form IT-201, line 70, or on Form IT-203-ATT, line 11.",
                ),
            ],
        )

    result = max(dollars(0), allowable_nyc_eic)
    return value(
        result,
        evidence=[
            embedded("Enter the amount from Worksheet C, here and on Form IT-201, line 70,"),
            embedded("or Form IT-203-ATT, line 11."),
            instruction(
                "ny.source_documents.it215i_2025.section_0010",
                "Multiply line 3 by .00002 (round the\nresult to four decimal places)",
            ),
            instruction(
                "ny.source_documents.it215i_2025.section_0010",
                "Subtract line 4 from line 5 or enter the\ndecimal from the NYC EIC rate table.",
            ),
            instruction(
                "ny.source_documents.it215i_2025.section_0011",
                "3 Allowable NYC EIC (multiply line 1 by line 2)",
            ),
            instruction(
                "ny.source_documents.it215i_2025.section_0011",
                "Enter the line 3 amount on Form IT-215, line 27; and on Form IT-201, line 70.",
            ),
        ],
    )

@field_rule(
    target="ny.source_documents.it215_2025_fill_in.page_2.field_11",
    type="money",
    mode="calculated",
    provides="part_year_nyc_agi",
)
def line_28a_part_year_nyc_agi(context):
    col_a = semantic_value(
        context,
        "new_york_adjusted_gross_income_all_sources",
        type="money",
    )
    if col_a is None:
        return no_value(
            evidence=[
                embedded("Enter the amounts from Worksheet C, lines 6 and 7"),
                embedded("28A"),
                instruction(
                    "ny.source_documents.it215i_2025.section_0011",
                    "7 Enter the amount from Form IT-360.1, line 20, Column A; also\n  enter this amount on Form IT-215, line 28A .......................................... 7",
                ),
            ]
        )
    return value(
        col_a,
        evidence=[
            embedded("Enter the amounts from Worksheet C, lines 6 and 7"),
            embedded("28A"),
            instruction(
                "ny.source_documents.it215i_2025.section_0011",
                "7 Enter the amount from Form IT-360.1, line 20, Column A; also\n  enter this amount on Form IT-215, line 28A .......................................... 7",
            ),
        ],
    )

@field_rule(
    target="ny.source_documents.it215_2025_fill_in.page_2.field_12",
    type="money",
    mode="calculated",
    provides="part_year_nyc_federal_agi",
)
def line_28b_part_year_nyc_federal_agi(context):
    col_b = semantic_value(
        context,
        "new_york_adjusted_gross_income_nyc_resident_period",
        type="money",
    )
    if col_b is None:
        return no_value(
            evidence=[
                embedded("Enter the amounts from Worksheet C, lines 6 and 7"),
                embedded("28B"),
                instruction(
                    "ny.source_documents.it215i_2025.section_0011",
                    "6 Enter the amount from Form IT-360.1, line 20, Column B; also\n  enter this amount on Form IT-215, line 28B ......................................... 6",
                ),
            ]
        )
    return value(
        col_b,
        evidence=[
            embedded("Enter the amounts from Worksheet C, lines 6 and 7"),
            embedded("28B"),
            instruction(
                "ny.source_documents.it215i_2025.section_0011",
                "6 Enter the amount from Form IT-360.1, line 20, Column B; also\n  enter this amount on Form IT-215, line 28B ......................................... 6",
            ),
        ],
    )

@field_rule(
    target="ny.source_documents.it215_2025_fill_in.page_2.field_13",
    type="money",
    mode="copied",
)
def worksheet_b_line_1_nys_tax(context):
    tax = semantic_value(context, "nys_tax", type="money")
    if tax is None:
        tax = fact(
            context,
            "worksheet_b_line_1",
            type="money",
            label="New York State tax",
            description="New York State tax (from Form IT-201, line 39, or Form IT-203, line 38)",
        )
    if tax is None:
        return no_value(
            evidence=[
                embedded("New York State tax (from Form IT-201, line 39, or Form IT-203, line 38)"),
            ]
        )
    return value(
        tax,
        evidence=[
            embedded("New York State tax (from Form IT-201, line 39, or Form IT-203, line 38)"),
        ],
    )

@field_rule(
    target="ny.source_documents.it215_2025_fill_in.page_2.field_14",
    type="money",
    mode="user_entry",
)
def worksheet_b_line_2_resident_credit(context):
    credit = fact(
        context,
        "worksheet_b_line_2",
        type="money",
        label="Resident credit",
        description="Enter the amount from Form IT-112-R, line 30, or Form IT-112-C, line 46",
    )
    if credit is None:
        return no_value(
            evidence=[
                embedded("Resident credit (see instructions)"),
                instruction(
                    "ny.source_documents.it215i_2025.section_0007",
                    "Line 2: Enter the amount from Form IT-112-R, New York State\nResident Credit, line 30, or Form IT-112-C, New York State Resident\nCredit for Taxes Paid to a Province of Canada, line 46.",
                ),
            ]
        )
    return value(
        credit,
        evidence=[
            embedded("Resident credit (see instructions)"),
            instruction(
                "ny.source_documents.it215i_2025.section_0007",
                "Line 2: Enter the amount from Form IT-112-R, New York State\nResident Credit, line 30, or Form IT-112-C, New York State Resident\nCredit for Taxes Paid to a Province of Canada, line 46.",
            ),
        ],
    )

@field_rule(
    target="ny.source_documents.it215_2025_fill_in.page_2.field_15",
    type="money",
    mode="user_entry",
)
def worksheet_b_line_3_accumulation_distribution_credit(context):
    credit = fact(
        context,
        "worksheet_b_line_3",
        type="money",
        label="Accumulation distribution credit",
        description="Enter the amount of your available accumulation distribution credit",
    )
    if credit is None:
        return no_value(
            evidence=[
                embedded("Accumulation distribution credit (see instructions)"),
                instruction(
                    "ny.source_documents.it215i_2025.section_0007",
                    "Line 3: Enter the amount of your available accumulation distribution\ncredit. This amount may be greater than your accumulation\ndistribution credit claimed on Form IT-201-ATT, Other Tax Credits\nand Taxes, line 1, or Form IT-203-ATT, line 2.",
                ),
            ]
        )
    return value(
        credit,
        evidence=[
            embedded("Accumulation distribution credit (see instructions)"),
            instruction(
                "ny.source_documents.it215i_2025.section_0007",
                "Line 3: Enter the amount of your available accumulation distribution\ncredit. This amount may be greater than your accumulation\ndistribution credit claimed on Form IT-201-ATT, Other Tax Credits\nand Taxes, line 1, or Form IT-203-ATT, line 2.",
            ),
        ],
    )

@field_rule(
    target="ny.source_documents.it215_2025_fill_in.page_2.field_16",
    type="money",
    mode="calculated",
    provides="worksheet_b_line_4",
)
def worksheet_b_line_4_add_lines_2_and_3(context):
    line_1 = field(
        context,
        "ny.source_documents.it215_2025_fill_in.page_2.field_13",
        type="money",
    )
    line_2 = field(
        context,
        "ny.source_documents.it215_2025_fill_in.page_2.field_14",
        type="money",
        blank="zero",
    )
    line_3 = field(
        context,
        "ny.source_documents.it215_2025_fill_in.page_2.field_15",
        type="money",
        blank="zero",
    )
    if line_1 is None and line_2 == dollars(0) and line_3 == dollars(0):
        return no_value(
            evidence=[
                embedded("Add lines 2 and 3"),
            ]
        )
    result = line_2 + line_3
    return value(
        result,
        evidence=[
            embedded("Add lines 2 and 3"),
        ],
    )

@field_rule(
    target="ny.source_documents.it215_2025_fill_in.page_2.field_17",
    type="money",
    mode="calculated",
    provides="worksheet_b_line_5",
)
def worksheet_b_line_5_subtract_line_4_from_line_1(context):
    line_1 = field(
        context,
        "ny.source_documents.it215_2025_fill_in.page_2.field_13",
        type="money",
    )
    line_4 = field(
        context,
        "ny.source_documents.it215_2025_fill_in.page_2.field_16",
        type="money",
        blank="zero",
    )
    if line_1 is None:
        return no_value(
            evidence=[
                embedded("Subtract line 4 from line 1 (if line 4 is more than line 1, enter 0). Enter here and on line 13 on the front of this form"),
            ]
        )
    result = max(dollars(0), line_1 - line_4)
    return value(
        result,
        evidence=[
            embedded("Subtract line 4 from line 1 (if line 4 is more than line 1, enter 0). Enter here and on line 13 on the front of this form"),
        ],
    )
