@field_rule(target="ny.source_documents.it209_2025_fill_in.page_1.field_1", type="text", mode="copied")
def taxpayer_name_as_shown_on_return(context):
    name = fact(context, "taxpayer_name", type="text", label="Name(s) as shown on return")
    return value(name, evidence=[embedded("Name(s) as shown on return")])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_1.field_2", type="text", mode="copied")
def taxpayer_social_security_number(context):
    ssn = fact(context, "taxpayer_ssn", type="text", label="Your Social Security number")
    return value(ssn, evidence=[embedded("Your Social Security number")])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_1.field_3", type="choice", mode="choice")
def full_year_resident_ny_yes(context):
    residence_choice = choice(
        context,
        "full_year_resident_ny",
        label="Were you a full-year resident of New York State?",
        options={
            "yes": "Yes",
            "no": "No"
        }
    )
    if residence_choice == "yes":
        return value("yes", evidence=[
            embedded("1 Were you a full-year resident of New York State?........................................................................................"),
            embedded("Yes")
        ])
    return no_value(evidence=[
        embedded("1 Were you a full-year resident of New York State?........................................................................................"),
        embedded("Yes")
    ])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_1.field_4", type="choice", mode="choice")
def full_year_resident_ny_no(context):
    residence_choice = choice(
        context,
        "full_year_resident_ny",
        label="Were you a full-year resident of New York State?",
        options={
            "yes": "Yes",
            "no": "No"
        }
    )
    if residence_choice == "no":
        return value("no", evidence=[
            embedded("1 Were you a full-year resident of New York State?........................................................................................"),
            embedded("No")
        ])
    return no_value(evidence=[
        embedded("1 Were you a full-year resident of New York State?........................................................................................"),
        embedded("No")
    ])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_1.field_5", type="choice", mode="choice")
def age_18_or_older_dec_31_yes(context):
    age_choice = choice(
        context,
        "age_18_or_older_dec_31",
        label="Were you age 18 or older as of December 31?",
        options={
            "yes": "Yes",
            "no": "No"
        }
    )
    if age_choice == "yes":
        return value("yes", evidence=[
            embedded("2 Were you age 18 or older as of December 31?..........................................................................................."),
            embedded("Yes")
        ])
    return no_value(evidence=[
        embedded("2 Were you age 18 or older as of December 31?..........................................................................................."),
        embedded("Yes")
    ])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_1.field_6", type="choice", mode="choice")
def age_18_or_older_dec_31_no(context):
    age_choice = choice(
        context,
        "age_18_or_older_dec_31",
        label="Were you age 18 or older as of December 31?",
        options={
            "yes": "Yes",
            "no": "No"
        }
    )
    if age_choice == "no":
        return value("no", evidence=[
            embedded("2 Were you age 18 or older as of December 31?..........................................................................................."),
            embedded("No")
        ])
    return no_value(evidence=[
        embedded("2 Were you age 18 or older as of December 31?..........................................................................................."),
        embedded("No")
    ])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_1.field_7", type="choice", mode="choice")
def parent_of_noncustodial_child_under_18_yes(context):
    child_choice = choice(
        context,
        "parent_of_noncustodial_child_under_18",
        label="Were you the parent of a child who did not reside with you and was under the age of 18 on December 31?",
        options={
            "yes": "Yes",
            "no": "No"
        }
    )
    if child_choice == "yes":
        return value("yes", evidence=[
            embedded("3 Were you the parent of a child who did not reside with you and was under the age of 18 on December 31?..."),
            embedded("Yes")
        ])
    return no_value(evidence=[
        embedded("3 Were you the parent of a child who did not reside with you and was under the age of 18 on December 31?..."),
        embedded("Yes")
    ])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_1.field_8", type="choice", mode="choice")
def parent_of_noncustodial_child_under_18_no(context):
    child_choice = choice(
        context,
        "parent_of_noncustodial_child_under_18",
        label="Were you the parent of a child who did not reside with you and was under the age of 18 on December 31?",
        options={
            "yes": "Yes",
            "no": "No"
        }
    )
    if child_choice == "no":
        return value("no", evidence=[
            embedded("3 Were you the parent of a child who did not reside with you and was under the age of 18 on December 31?..."),
            embedded("No")
        ])
    return no_value(evidence=[
        embedded("3 Were you the parent of a child who did not reside with you and was under the age of 18 on December 31?..."),
        embedded("No")
    ])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_1.field_9", type="text", mode="user_entry")
def child_1_first_name(context):
    first_name = fact(context, "child_first_name.child_1", type="text", label="First name")
    return value(first_name, evidence=[embedded("First name")])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_1.field_10", type="text", mode="user_entry")
def child_1_middle_initial(context):
    mi = fact(context, "child_middle_initial.child_1", type="text", label="MI")
    return value(mi, evidence=[embedded("MI")])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_1.field_11", type="text", mode="user_entry")
def child_1_last_name(context):
    last_name = fact(context, "child_last_name.child_1", type="text", label="Last name")
    return value(last_name, evidence=[embedded("Last name")])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_1.field_12", type="text", mode="user_entry")
def child_1_suffix(context):
    suffix = fact(context, "child_suffix.child_1", type="text", label="Suffix")
    return value(suffix, evidence=[embedded("Suffix")])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_1.field_13", type="text", mode="user_entry")
def child_1_relationship(context):
    relationship = fact(context, "child_relationship.child_1", type="text", label="Relationship")
    return value(relationship, evidence=[embedded("Relationship")])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_1.field_14", type="text", mode="user_entry")
def child_1_ssn(context):
    ssn = fact(context, "child_ssn.child_1", type="text", label="Social Security number")
    return value(ssn, evidence=[
        embedded("Social Security"),
        embedded("number")
    ])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_1.field_15", type="date", mode="user_entry")
def child_1_date_of_birth(context):
    dob = fact(context, "child_date_of_birth.child_1", type="date", label="Date of birth (mmddyyyy)")
    return value(dob, evidence=[
        embedded("Date of birth"),
        embedded("(mmddyyyy)")
    ])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_1.field_16", type="text", mode="user_entry")
def child_2_first_name(context):
    first_name = fact(context, "child_first_name.child_2", type="text", label="First name")
    return value(first_name, evidence=[embedded("First name")])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_1.field_17", type="text", mode="user_entry")
def child_2_middle_initial(context):
    mi = fact(context, "child_middle_initial.child_2", type="text", label="MI")
    return value(mi, evidence=[embedded("MI")])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_1.field_18", type="text", mode="user_entry")
def child_2_last_name(context):
    last_name = fact(context, "child_last_name.child_2", type="text", label="Last name")
    return value(last_name, evidence=[embedded("Last name")])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_1.field_19", type="text", mode="user_entry")
def child_2_suffix(context):
    suffix = fact(context, "child_suffix.child_2", type="text", label="Suffix")
    return value(suffix, evidence=[embedded("Suffix")])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_1.field_20", type="text", mode="user_entry")
def child_2_relationship(context):
    relationship = fact(context, "child_relationship.child_2", type="text", label="Relationship")
    return value(relationship, evidence=[embedded("Relationship")])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_1.field_21", type="text", mode="user_entry")
def child_2_ssn(context):
    ssn = fact(context, "child_ssn.child_2", type="text", label="Social Security number")
    return value(ssn, evidence=[
        embedded("Social Security"),
        embedded("number")
    ])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_1.field_22", type="date", mode="user_entry")
def child_2_date_of_birth(context):
    dob = fact(context, "child_date_of_birth.child_2", type="date", label="Date of birth (mmddyyyy)")
    return value(dob, evidence=[
        embedded("Date of birth"),
        embedded("(mmddyyyy)")
    ])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_1.field_23", type="text", mode="user_entry")
def child_3_first_name(context):
    first_name = fact(context, "child_first_name.child_3", type="text", label="First name")
    return value(first_name, evidence=[embedded("First name")])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_1.field_24", type="text", mode="user_entry")
def child_3_middle_initial(context):
    mi = fact(context, "child_middle_initial.child_3", type="text", label="MI")
    return value(mi, evidence=[embedded("MI")])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_1.field_25", type="text", mode="user_entry")
def child_3_last_name(context):
    last_name = fact(context, "child_last_name.child_3", type="text", label="Last name")
    return value(last_name, evidence=[embedded("Last name")])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_1.field_26", type="text", mode="user_entry")
def child_3_suffix(context):
    suffix = fact(context, "child_suffix.child_3", type="text", label="Suffix")
    return value(suffix, evidence=[embedded("Suffix")])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_1.field_27", type="text", mode="user_entry")
def child_3_relationship(context):
    relationship = fact(context, "child_relationship.child_3", type="text", label="Relationship")
    return value(relationship, evidence=[embedded("Relationship")])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_1.field_28", type="text", mode="user_entry")
def child_3_ssn(context):
    ssn = fact(context, "child_ssn.child_3", type="text", label="Social Security number")
    return value(ssn, evidence=[
        embedded("Social Security"),
        embedded("number")
    ])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_1.field_29", type="date", mode="user_entry")
def child_3_date_of_birth(context):
    dob = fact(context, "child_date_of_birth.child_3", type="date", label="Date of birth (mmddyyyy)")
    return value(dob, evidence=[
        embedded("Date of birth"),
        embedded("(mmddyyyy)")
    ])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_1.field_30", type="choice", mode="choice")
def child_support_order_through_scu_yes(context):
    order_choice = choice(
        context,
        "child_support_order_through_scu",
        label="Did you have a child support order payable through a New York State Support Collection Unit (SCU) for at least one-half of the tax year?",
        options={
            "yes": "Yes",
            "no": "No"
        }
    )
    if order_choice == "yes":
        return value("yes", evidence=[
            embedded("4 Did you have a child support order payable through a New York State Support Collection"),
            embedded("Yes")
        ])
    return no_value(evidence=[
        embedded("4 Did you have a child support order payable through a New York State Support Collection"),
        embedded("Yes")
    ])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_1.field_31", type="choice", mode="choice")
def child_support_order_through_scu_no(context):
    order_choice = choice(
        context,
        "child_support_order_through_scu",
        label="Did you have a child support order payable through a New York State Support Collection Unit (SCU) for at least one-half of the tax year?",
        options={
            "yes": "Yes",
            "no": "No"
        }
    )
    if order_choice == "no":
        return value("no", evidence=[
            embedded("4 Did you have a child support order payable through a New York State Support Collection"),
            embedded("No")
        ])
    return no_value(evidence=[
        embedded("4 Did you have a child support order payable through a New York State Support Collection"),
        embedded("No")
    ])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_1.field_32", type="choice", mode="choice")
def paid_child_support_equal_or_more_yes(context):
    paid_choice = choice(
        context,
        "paid_child_support_equal_or_more",
        label="For the tax year, have you paid an amount in child support equal to or more than the amount due for every order requiring you to make child support payments?",
        options={
            "yes": "Yes",
            "no": "No"
        }
    )
    if paid_choice == "yes":
        return value("yes", evidence=[
            embedded("5 For the tax year, have you paid an amount in child support equal to or more than the amount due for"),
            embedded("Yes")
        ])
    return no_value(evidence=[
        embedded("5 For the tax year, have you paid an amount in child support equal to or more than the amount due for"),
        embedded("Yes")
    ])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_1.field_33", type="choice", mode="choice")
def paid_child_support_equal_or_more_no(context):
    paid_choice = choice(
        context,
        "paid_child_support_equal_or_more",
        label="For the tax year, have you paid an amount in child support equal to or more than the amount due for every order requiring you to make child support payments?",
        options={
            "yes": "Yes",
            "no": "No"
        }
    )
    if paid_choice == "no":
        return value("no", evidence=[
            embedded("5 For the tax year, have you paid an amount in child support equal to or more than the amount due for"),
            embedded("No")
        ])
    return no_value(evidence=[
        embedded("5 For the tax year, have you paid an amount in child support equal to or more than the amount due for"),
        embedded("No")
    ])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_1.field_34", type="choice", mode="choice")
def federal_agi_less_than_limit_yes(context):
    agi_choice = choice(
        context,
        "federal_agi_less_than_limit",
        label="Is your federal AGI from Form IT-201, line 19, less than $50,434?",
        options={
            "yes": "Yes",
            "no": "No"
        }
    )
    if agi_choice == "yes":
        return value("yes", evidence=[
            embedded("6 Is your federal AGI from Form IT-201, line 19, less than $50,434?.............................................................."),
            embedded("Yes")
        ])
    return no_value(evidence=[
        embedded("6 Is your federal AGI from Form IT-201, line 19, less than $50,434?.............................................................."),
        embedded("Yes")
    ])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_1.field_35", type="choice", mode="choice")
def federal_agi_less_than_limit_no(context):
    agi_choice = choice(
        context,
        "federal_agi_less_than_limit",
        label="Is your federal AGI from Form IT-201, line 19, less than $50,434?",
        options={
            "yes": "Yes",
            "no": "No"
        }
    )
    if agi_choice == "no":
        return value("no", evidence=[
            embedded("6 Is your federal AGI from Form IT-201, line 19, less than $50,434?.............................................................."),
            embedded("No")
        ])
    return no_value(evidence=[
        embedded("6 Is your federal AGI from Form IT-201, line 19, less than $50,434?.............................................................."),
        embedded("No")
    ])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_1.field_36", type="choice", mode="choice")
def ssn_valid_for_work_or_eitc_yes(context):
    ssn_choice = choice(
        context,
        "ssn_valid_for_work_or_eitc",
        label="Do you (and your spouse if filing a joint return) have a Social Security number that allows you to work or is valid for federal earned income tax purposes?",
        options={
            "yes": "Yes",
            "no": "No"
        }
    )
    if ssn_choice == "yes":
        return value("yes", evidence=[
            embedded("7 Do you (and your spouse if filing a joint return) have a Social Security number that allows you to"),
            embedded("work or is valid for federal earned income tax purposes? (see instructions) .............................................."),
            embedded("Yes")
        ])
    return no_value(evidence=[
        embedded("7 Do you (and your spouse if filing a joint return) have a Social Security number that allows you to"),
        embedded("work or is valid for federal earned income tax purposes? (see instructions) .............................................."),
        embedded("Yes")
    ])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_1.field_37", type="choice", mode="choice")
def ssn_valid_for_work_or_eitc_no(context):
    ssn_choice = choice(
        context,
        "ssn_valid_for_work_or_eitc",
        label="Do you (and your spouse if filing a joint return) have a Social Security number that allows you to work or is valid for federal earned income tax purposes?",
        options={
            "yes": "Yes",
            "no": "No"
        }
    )
    if ssn_choice == "no":
        return value("no", evidence=[
            embedded("7 Do you (and your spouse if filing a joint return) have a Social Security number that allows you to"),
            embedded("work or is valid for federal earned income tax purposes? (see instructions) .............................................."),
            embedded("No")
        ])
    return no_value(evidence=[
        embedded("7 Do you (and your spouse if filing a joint return) have a Social Security number that allows you to"),
        embedded("work or is valid for federal earned income tax purposes? (see instructions) .............................................."),
        embedded("No")
    ])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_1.field_38", type="choice", mode="choice")
def mfs_considered_unmarried_for_eic_yes(context):
    mfs_choice = choice(
        context,
        "mfs_considered_unmarried_for_eic",
        label="Is your federal filing status Married filing separately and do you meet the requirements to be considered unmarried for the purposes of the earned income credit?",
        options={
            "yes": "Yes",
            "no": "No"
        }
    )
    if mfs_choice == "yes":
        return value("yes", evidence=[
            embedded("8 Is your federal filing status Married filing separately and do you meet the requirements to be considered"),
            embedded("unmarried for the purposes of the earned income credit? ......................................................................."),
            embedded("Yes")
        ])
    return no_value(evidence=[
        embedded("8 Is your federal filing status Married filing separately and do you meet the requirements to be considered"),
        embedded("unmarried for the purposes of the earned income credit? ......................................................................."),
        embedded("Yes")
    ])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_1.field_39", type="choice", mode="choice")
def mfs_considered_unmarried_for_eic_no(context):
    mfs_choice = choice(
        context,
        "mfs_considered_unmarried_for_eic",
        label="Is your federal filing status Married filing separately and do you meet the requirements to be considered unmarried for the purposes of the earned income credit?",
        options={
            "yes": "Yes",
            "no": "No"
        }
    )
    if mfs_choice == "no":
        return value("no", evidence=[
            embedded("8 Is your federal filing status Married filing separately and do you meet the requirements to be considered"),
            embedded("unmarried for the purposes of the earned income credit? ......................................................................."),
            embedded("No")
        ])
    return no_value(evidence=[
        embedded("8 Is your federal filing status Married filing separately and do you meet the requirements to be considered"),
        embedded("unmarried for the purposes of the earned income credit? ......................................................................."),
        embedded("No")
    ])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_1.field_40", type="choice", mode="choice")
def filing_federal_form_2555_yes(context):
    form_choice = choice(
        context,
        "filing_federal_form_2555",
        label="Are you filing federal Form 2555 (relating to foreign earned income)?",
        options={
            "yes": "Yes",
            "no": "No"
        }
    )
    if form_choice == "yes":
        return value("yes", evidence=[
            embedded("9 Are you filing federal Form 2555 (relating to foreign earned income)?........................................................"),
            embedded("Yes")
        ])
    return no_value(evidence=[
        embedded("9 Are you filing federal Form 2555 (relating to foreign earned income)?........................................................"),
        embedded("Yes")
    ])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_1.field_41", type="choice", mode="choice")
def filing_federal_form_2555_no(context):
    form_choice = choice(
        context,
        "filing_federal_form_2555",
        label="Are you filing federal Form 2555 (relating to foreign earned income)?",
        options={
            "yes": "Yes",
            "no": "No"
        }
    )
    if form_choice == "no":
        return value("no", evidence=[
            embedded("9 Are you filing federal Form 2555 (relating to foreign earned income)?........................................................"),
            embedded("No")
        ])
    return no_value(evidence=[
        embedded("9 Are you filing federal Form 2555 (relating to foreign earned income)?........................................................"),
        embedded("No")
    ])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_1.field_42", type="choice", mode="choice")
def investment_income_greater_than_limit_yes(context):
    income_choice = choice(
        context,
        "investment_income_greater_than_limit",
        label="Is your investment income greater than $11,950?",
        options={
            "yes": "Yes",
            "no": "No"
        }
    )
    if income_choice == "yes":
        return value("yes", evidence=[
            embedded("10 Is your investment income greater than $11,950? (see instructions)"),
            embedded("Yes")
        ])
    return no_value(evidence=[
        embedded("10 Is your investment income greater than $11,950? (see instructions)"),
        embedded("Yes")
    ])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_1.field_43", type="choice", mode="choice")
def investment_income_greater_than_limit_no(context):
    income_choice = choice(
        context,
        "investment_income_greater_than_limit",
        label="Is your investment income greater than $11,950?",
        options={
            "yes": "Yes",
            "no": "No"
        }
    )
    if income_choice == "no":
        return value("no", evidence=[
            embedded("10 Is your investment income greater than $11,950? (see instructions)"),
            embedded("No")
        ])
    return no_value(evidence=[
        embedded("10 Is your investment income greater than $11,950? (see instructions)"),
        embedded("No")
    ])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_2.field_1", type="choice", mode="choice")
def already_filed_nys_return_yes(context):
    filed_choice = choice(
        context,
        "already_filed_nys_return",
        label="Have you already filed your New York State income tax return?",
        options={
            "yes": "Yes",
            "no": "No"
        }
    )
    if filed_choice == "yes":
        return value("yes", evidence=[
            embedded("11 Have you already filed your New York State income tax return?................................................................. 11"),
            embedded("Yes")
        ])
    return no_value(evidence=[
        embedded("11 Have you already filed your New York State income tax return?................................................................. 11"),
        embedded("Yes")
    ])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_2.field_2", type="choice", mode="choice")
def already_filed_nys_return_no(context):
    filed_choice = choice(
        context,
        "already_filed_nys_return",
        label="Have you already filed your New York State income tax return?",
        options={
            "yes": "Yes",
            "no": "No"
        }
    )
    if filed_choice == "no":
        return value("no", evidence=[
            embedded("11 Have you already filed your New York State income tax return?................................................................. 11"),
            embedded("No")
        ])
    return no_value(evidence=[
        embedded("11 Have you already filed your New York State income tax return?................................................................. 11"),
        embedded("No")
    ])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_2.field_3", type="choice", mode="choice")
def tax_dept_calculate_eic_yes(context):
    eic_choice = choice(
        context,
        "tax_dept_calculate_eic",
        label="Do you want the Tax Department to calculate your noncustodial EIC and NYS EIC and give you the greater of the two?",
        options={
            "yes": "Yes",
            "no": "No"
        }
    )
    if eic_choice == "yes":
        return value("yes", evidence=[
            embedded("12 Do you want the Tax Department to calculate your noncustodial EIC and NYS EIC and give you the"),
            embedded("greater of the two? ..................................................................................................................................... 12"),
            embedded("Yes")
        ])
    return no_value(evidence=[
        embedded("12 Do you want the Tax Department to calculate your noncustodial EIC and NYS EIC and give you the"),
        embedded("greater of the two? ..................................................................................................................................... 12"),
        embedded("Yes")
    ])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_2.field_4", type="choice", mode="choice")
def tax_dept_calculate_eic_no(context):
    eic_choice = choice(
        context,
        "tax_dept_calculate_eic",
        label="Do you want the Tax Department to calculate your noncustodial EIC and NYS EIC and give you the greater of the two?",
        options={
            "yes": "Yes",
            "no": "No"
        }
    )
    if eic_choice == "no":
        return value("no", evidence=[
            embedded("12 Do you want the Tax Department to calculate your noncustodial EIC and NYS EIC and give you the"),
            embedded("greater of the two? ..................................................................................................................................... 12"),
            embedded("No")
        ])
    return no_value(evidence=[
        embedded("12 Do you want the Tax Department to calculate your noncustodial EIC and NYS EIC and give you the"),
        embedded("greater of the two? ..................................................................................................................................... 12"),
        embedded("No")
    ])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_2.field_5", type="money", mode="user_entry")
def wages_salaries_tips_worksheet_a(context):
    wages = fact(
        context,
        "wages_salaries_tips",
        type="money",
        label="Wages, salaries, tips, etc. from Worksheet A, line 5, in the instructions"
    )
    return value(wages, evidence=[
        embedded("13 Wages, salaries, tips, etc. from Worksheet A, line 5, in the instructions ............................................... 13")
    ])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_2.field_6", type="money", mode="user_entry")
def earned_income_adjustment_line_14(context):
    adjustment = fact(
        context,
        "earned_income_adjustment",
        type="money",
        label="Earned income adjustment"
    )
    return value(adjustment, evidence=[
        embedded("14 Earned income adjustment (see instructions)............................................................................................ 14")
    ])

@field_rule(target='ny.source_documents.it209_2025_fill_in.page_2.field_7', type='money', mode='user_entry')
def business_income_or_loss_line_15(context):
    income = fact(context, 'business_income_or_loss', type='money', label='Business income or loss from Worksheet B, line 4, in the instructions')
    return value(income, evidence=[embedded('15 Business income or loss from Worksheet B, line 4, in the instructions ................................................. 15')])

@field_rule(target='ny.source_documents.it209_2025_fill_in.page_2.field_8', type='text', mode='user_entry')
def business_ein_line_15(context):
    ein = fact(context, 'business_ein', type='text', label='Employer identification number (see instr.)')
    return value(ein, evidence=[embedded('Employer identification number (see instr.)')])

@field_rule(target='ny.source_documents.it209_2025_fill_in.page_2.field_9', type='choice', mode='choice')
def business_income_profit_or_loss_profit(context):
    selected = choice(context, 'business_income_profit_or_loss', label='The amount on line 15 is a profit or loss', options={'profit': 'profit', 'loss': 'loss'})
    if selected == 'profit':
        return value('profit', evidence=[embedded('The amount on line 15 is a (mark an X in one box): ....................................'), embedded('profit -or-')])
    return no_value(evidence=[embedded('The amount on line 15 is a (mark an X in one box): ....................................'), embedded('profit -or-')])

@field_rule(target='ny.source_documents.it209_2025_fill_in.page_2.field_10', type='choice', mode='choice')
def business_income_profit_or_loss_loss(context):
    selected = choice(context, 'business_income_profit_or_loss', label='The amount on line 15 is a profit or loss', options={'profit': 'profit', 'loss': 'loss'})
    if selected == 'loss':
        return value('loss', evidence=[embedded('The amount on line 15 is a (mark an X in one box): ....................................'), embedded('loss')])
    return no_value(evidence=[embedded('The amount on line 15 is a (mark an X in one box): ....................................'), embedded('loss')])

@field_rule(target='ny.source_documents.it209_2025_fill_in.page_2.field_11', type='money', mode='calculated', provides='total_earned_income')
def total_earned_income_line_16(context):
    line_13 = field(context, 'ny.source_documents.it209_2025_fill_in.page_2.field_5', type='money', blank='zero')
    line_14 = field(context, 'ny.source_documents.it209_2025_fill_in.page_2.field_6', type='money', blank='zero')
    line_15 = field(context, 'ny.source_documents.it209_2025_fill_in.page_2.field_7', type='money', blank='zero')
    is_loss = field(context, 'ny.source_documents.it209_2025_fill_in.page_2.field_10', type='choice')
    evidence = [embedded('16 Total earned income (If line 15 is a profit, subtract line 14 from line 13, and then add line 15.'), embedded('If line 15 is a loss, subtract line 14 from line 13, and then subtract line 15.)')]
    if is_loss == 'loss':
        total = line_13 - line_14 - line_15
    else:
        total = line_13 - line_14 + line_15
    return value(total, evidence=[embedded('16 Total earned income (If line 15 is a profit, subtract line 14 from line 13, and then add line 15.'), embedded('If line 15 is a loss, subtract line 14 from line 13, and then subtract line 15.)')])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_2.field_12", type="money", mode="copied")
def federal_agi_line_17(context):
    agi = semantic_value(context, "federal_adjusted_gross_income", type="money")
    if agi is None:
        return no_value(evidence=[embedded("17 Enter your federal AGI from Form IT-201, line 19")])
    return value(agi, evidence=[embedded("17 Enter your federal AGI from Form IT-201, line 19")])

@field_rule(target='ny.source_documents.it209_2025_fill_in.page_2.field_13', type='money', mode='calculated', provides='eic_table_one_child_earned_income')
def eic_table_one_child_earned_income_line_18(context):
    evidence = [embedded('18 Find the line 16 amount (Total earned income) in the EIC tables'), embedded('(in the instructions), and enter the amount from column a')]
    line_16 = field(context, 'ny.source_documents.it209_2025_fill_in.page_2.field_11', type='money')
    if line_16 is None:
        return no_value(evidence=[embedded('18 Find the line 16 amount (Total earned income) in the EIC tables'), embedded('(in the instructions), and enter the amount from column a')])
    credit = lookup(context, 'ny.formit209.eic_table', keys=[line_16, 'a'], type='money', column='credit_amount')
    if credit is None:
        return no_value(evidence=[embedded('18 Find the line 16 amount (Total earned income) in the EIC tables'), embedded('(in the instructions), and enter the amount from column a')])
    return value(credit, evidence=[embedded('18 Find the line 16 amount (Total earned income) in the EIC tables'), embedded('(in the instructions), and enter the amount from column a')])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_2.field_14", type="choice", mode="choice")
def earned_income_equals_agi_yes(context):
    selected = choice(
        context,
        "earned_income_equals_agi",
        label="Are the amounts on lines 16 and 17 the same?",
        options={
            "yes": "Yes",
            "no": "No"
        }
    )
    if selected == "yes":
        return value("yes", evidence=[
            embedded("19 Are the amounts on lines 16 and 17 the same?"),
            embedded("Yes")
        ])
    return no_value(evidence=[
        embedded("19 Are the amounts on lines 16 and 17 the same?"),
        embedded("Yes")
    ])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_2.field_15", type="choice", mode="choice")
def earned_income_equals_agi_no(context):
    selected = choice(
        context,
        "earned_income_equals_agi",
        label="Are the amounts on lines 16 and 17 the same?",
        options={
            "yes": "Yes",
            "no": "No"
        }
    )
    if selected == "no":
        return value("no", evidence=[
            embedded("19 Are the amounts on lines 16 and 17 the same?"),
            embedded("No")
        ])
    return no_value(evidence=[
        embedded("19 Are the amounts on lines 16 and 17 the same?"),
        embedded("No")
    ])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_2.field_16", type="choice", mode="choice")
def federal_agi_less_than_23350_yes(context):
    selected = choice(
        context,
        "federal_agi_less_than_23350",
        label="Is the amount on line 17 less than $23,350?",
        options={
            "yes": "Yes",
            "no": "No"
        }
    )
    if selected == "yes":
        return value("yes", evidence=[
            embedded("20 Is the amount on line 17 less than $23,350?"),
            embedded("Yes")
        ])
    return no_value(evidence=[
        embedded("20 Is the amount on line 17 less than $23,350?"),
        embedded("Yes")
    ])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_2.field_17", type="choice", mode="choice")
def federal_agi_less_than_23350_no(context):
    selected = choice(
        context,
        "federal_agi_less_than_23350",
        label="Is the amount on line 17 less than $23,350?",
        options={
            "yes": "Yes",
            "no": "No"
        }
    )
    if selected == "no":
        return value("no", evidence=[
            embedded("20 Is the amount on line 17 less than $23,350?"),
            embedded("No")
        ])
    return no_value(evidence=[
        embedded("20 Is the amount on line 17 less than $23,350?"),
        embedded("No")
    ])

@field_rule(target='ny.source_documents.it209_2025_fill_in.page_2.field_18', type='money', mode='calculated', provides='eic_table_one_child_agi')
def eic_table_one_child_agi_line_21(context):
    evidence = [embedded('21 Find the line 17 amount in the EIC tables (in the instructions),'), embedded('and enter the amount from column a')]
    line_19_yes = field(context, 'ny.source_documents.it209_2025_fill_in.page_2.field_14', type='choice')
    if line_19_yes == 'yes':
        return no_value(evidence=[embedded('21 Find the line 17 amount in the EIC tables (in the instructions),'), embedded('and enter the amount from column a')])
    line_20_yes = field(context, 'ny.source_documents.it209_2025_fill_in.page_2.field_16', type='choice')
    if line_20_yes == 'yes':
        return no_value(evidence=[embedded('21 Find the line 17 amount in the EIC tables (in the instructions),'), embedded('and enter the amount from column a')])
    line_17 = field(context, 'ny.source_documents.it209_2025_fill_in.page_2.field_12', type='money')
    if line_17 is None:
        return no_value(evidence=[embedded('21 Find the line 17 amount in the EIC tables (in the instructions),'), embedded('and enter the amount from column a')])
    credit = lookup(context, 'ny.formit209.eic_table', keys=[line_17, 'a'], type='money', column='credit_amount')
    if credit is None:
        return no_value(evidence=[embedded('21 Find the line 17 amount in the EIC tables (in the instructions),'), embedded('and enter the amount from column a')])
    return value(credit, evidence=[embedded('21 Find the line 17 amount in the EIC tables (in the instructions),'), embedded('and enter the amount from column a')])

@field_rule(target='ny.source_documents.it209_2025_fill_in.page_2.field_19', type='money', mode='calculated', provides='eic_one_child_lesser_amount')
def eic_one_child_lesser_amount_line_22(context):
    line_18 = field(context, 'ny.source_documents.it209_2025_fill_in.page_2.field_13', type='money')
    line_21 = field(context, 'ny.source_documents.it209_2025_fill_in.page_2.field_18', type='money')
    evidence = [embedded('22 Enter the amount from line 18 or line 21, whichever is less')]
    if line_18 is None and line_21 is None:
        return no_value(evidence=[embedded('22 Enter the amount from line 18 or line 21, whichever is less')])
    if line_18 is not None and line_21 is not None:
        return value(min(line_18, line_21), evidence=[embedded('22 Enter the amount from line 18 or line 21, whichever is less')])
    if line_18 is not None:
        return value(line_18, evidence=[embedded('22 Enter the amount from line 18 or line 21, whichever is less')])
    return value(line_21, evidence=[embedded('22 Enter the amount from line 18 or line 21, whichever is less')])

@field_rule(target='ny.source_documents.it209_2025_fill_in.page_2.field_20', type='money', mode='calculated', provides='noncustodial_eic_one_child_calculation')
def noncustodial_eic_one_child_calculation_line_24(context):
    line_22 = field(context, 'ny.source_documents.it209_2025_fill_in.page_2.field_19', type='money')
    evidence = [embedded('24 Noncustodial EIC (multiply line 22 by line 23)'), embedded('20%')]
    if line_22 is None:
        return no_value(evidence=[embedded('24 Noncustodial EIC (multiply line 22 by line 23)'), embedded('20%')])
    return value(round_dollars(line_22 * 0.2), evidence=[embedded('24 Noncustodial EIC (multiply line 22 by line 23)'), embedded('20%')])

@field_rule(target='ny.source_documents.it209_2025_fill_in.page_2.field_21', type='money', mode='calculated', provides='eic_table_no_child_earned_income')
def eic_table_no_child_earned_income_line_25(context):
    evidence = [embedded('25 Find the line 16 amount (Total earned income) in the EIC tables (in the instructions).'), embedded('(If your NYS filing status is Married filing joint return, enter the amount from'), embedded('column c. All other filing statuses, enter the amount from column b.)........................................................... 25')]
    line_16 = field(context, 'ny.source_documents.it209_2025_fill_in.page_2.field_11', type='money')
    if line_16 is None:
        return no_value(evidence=[embedded('25 Find the line 16 amount (Total earned income) in the EIC tables (in the instructions).'), embedded('(If your NYS filing status is Married filing joint return, enter the amount from'), embedded('column c. All other filing statuses, enter the amount from column b.)........................................................... 25')])
    status = choice(context, 'filing_status', label='Filing status', options={'single': 'Single', 'married_filing_jointly': 'Married filing joint', 'married_filing_separately': 'Married filing separate', 'head_of_household': 'Head of household', 'qualifying_surviving_spouse': 'Qualifying surviving spouse'})
    col = 'c' if status == 'married_filing_jointly' else 'b'
    credit = lookup(context, 'ny.formit209.eic_table', keys=[line_16, col], type='money', column='credit_amount')
    if credit is None:
        return no_value(evidence=[embedded('25 Find the line 16 amount (Total earned income) in the EIC tables (in the instructions).'), embedded('(If your NYS filing status is Married filing joint return, enter the amount from'), embedded('column c. All other filing statuses, enter the amount from column b.)........................................................... 25')])
    return value(credit, evidence=[embedded('25 Find the line 16 amount (Total earned income) in the EIC tables (in the instructions).'), embedded('(If your NYS filing status is Married filing joint return, enter the amount from'), embedded('column c. All other filing statuses, enter the amount from column b.)........................................................... 25')])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_2.field_22", type="choice", mode="choice")
def earned_income_equals_agi_no_child_yes(context):
    selected = choice(
        context,
        "earned_income_equals_agi_no_child",
        label="Are the amounts on lines 16 and 17 the same?",
        options={
            "yes": "Yes",
            "no": "No"
        }
    )
    if selected == "yes":
        return value("yes", evidence=[
            embedded("26 Are the amounts on lines 16 and 17 the same?"),
            embedded("Yes")
        ])
    return no_value(evidence=[
        embedded("26 Are the amounts on lines 16 and 17 the same?"),
        embedded("Yes")
    ])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_2.field_23", type="choice", mode="choice")
def earned_income_equals_agi_no_child_no(context):
    selected = choice(
        context,
        "earned_income_equals_agi_no_child",
        label="Are the amounts on lines 16 and 17 the same?",
        options={
            "yes": "Yes",
            "no": "No"
        }
    )
    if selected == "no":
        return value("no", evidence=[
            embedded("26 Are the amounts on lines 16 and 17 the same?"),
            embedded("No")
        ])
    return no_value(evidence=[
        embedded("26 Are the amounts on lines 16 and 17 the same?"),
        embedded("No")
    ])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_3.field_1", type="text", mode="copied")
def taxpayer_ssn_page_3(context):
    ssn = fact(context, "taxpayer_ssn", type="text", label="Your Social Security number")
    return value(ssn, evidence=[embedded("Your Social Security number")])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_3.field_2", type="choice", mode="choice")
def federal_agi_less_than_no_child_limit_yes(context):
    selected = choice(
        context,
        "federal_agi_less_than_no_child_limit",
        label="Is the amount on line 17 less than $10,650 ($17,750 if your filing status is Married filing joint return)?",
        options={
            "yes": "Yes",
            "no": "No"
        }
    )
    if selected == "yes":
        return value("yes", evidence=[
            embedded("27 Is the amount on line 17 less than $10,650 ($17,750 if your filing status is Married filing joint return)"),
            embedded("Yes")
        ])
    return no_value(evidence=[
        embedded("27 Is the amount on line 17 less than $10,650 ($17,750 if your filing status is Married filing joint return)"),
        embedded("Yes")
    ])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_3.field_3", type="choice", mode="choice")
def federal_agi_less_than_no_child_limit_no(context):
    selected = choice(
        context,
        "federal_agi_less_than_no_child_limit",
        label="Is the amount on line 17 less than $10,650 ($17,750 if your filing status is Married filing joint return)?",
        options={
            "yes": "Yes",
            "no": "No"
        }
    )
    if selected == "no":
        return value("no", evidence=[
            embedded("27 Is the amount on line 17 less than $10,650 ($17,750 if your filing status is Married filing joint return)"),
            embedded("No")
        ])
    return no_value(evidence=[
        embedded("27 Is the amount on line 17 less than $10,650 ($17,750 if your filing status is Married filing joint return)"),
        embedded("No")
    ])

@field_rule(target='ny.source_documents.it209_2025_fill_in.page_3.field_4', type='money', mode='calculated', provides='eic_table_no_child_agi')
def eic_table_no_child_agi_line_28(context):
    evidence = [embedded('28 Find the line 17 amount in the EIC tables (in the instructions).'), embedded('(If your NYS filing status is Married filing joint return, enter the amount from column c.'), embedded('All other filing statuses, enter the amount from column b.)......................................................................... 28')]
    line_26_yes = field(context, 'ny.source_documents.it209_2025_fill_in.page_2.field_22', type='choice')
    if line_26_yes == 'yes':
        return no_value(evidence=[embedded('28 Find the line 17 amount in the EIC tables (in the instructions).'), embedded('(If your NYS filing status is Married filing joint return, enter the amount from column c.'), embedded('All other filing statuses, enter the amount from column b.)......................................................................... 28')])
    line_27_yes = field(context, 'ny.source_documents.it209_2025_fill_in.page_3.field_2', type='choice')
    if line_27_yes == 'yes':
        return no_value(evidence=[embedded('28 Find the line 17 amount in the EIC tables (in the instructions).'), embedded('(If your NYS filing status is Married filing joint return, enter the amount from column c.'), embedded('All other filing statuses, enter the amount from column b.)......................................................................... 28')])
    line_17 = field(context, 'ny.source_documents.it209_2025_fill_in.page_2.field_12', type='money')
    if line_17 is None:
        return no_value(evidence=[embedded('28 Find the line 17 amount in the EIC tables (in the instructions).'), embedded('(If your NYS filing status is Married filing joint return, enter the amount from column c.'), embedded('All other filing statuses, enter the amount from column b.)......................................................................... 28')])
    status = choice(context, 'filing_status', label='Filing status', options={'single': 'Single', 'married_filing_jointly': 'Married filing joint', 'married_filing_separately': 'Married filing separate', 'head_of_household': 'Head of household', 'qualifying_surviving_spouse': 'Qualifying surviving spouse'})
    col = 'c' if status == 'married_filing_jointly' else 'b'
    credit = lookup(context, 'ny.formit209.eic_table', keys=[line_17, col], type='money', column='credit_amount')
    if credit is None:
        return no_value(evidence=[embedded('28 Find the line 17 amount in the EIC tables (in the instructions).'), embedded('(If your NYS filing status is Married filing joint return, enter the amount from column c.'), embedded('All other filing statuses, enter the amount from column b.)......................................................................... 28')])
    return value(credit, evidence=[embedded('28 Find the line 17 amount in the EIC tables (in the instructions).'), embedded('(If your NYS filing status is Married filing joint return, enter the amount from column c.'), embedded('All other filing statuses, enter the amount from column b.)......................................................................... 28')])

@field_rule(target='ny.source_documents.it209_2025_fill_in.page_3.field_5', type='money', mode='calculated', provides='eic_no_child_lesser_amount')
def eic_no_child_lesser_amount_line_29(context):
    line_25 = field(context, 'ny.source_documents.it209_2025_fill_in.page_2.field_21', type='money')
    line_28 = field(context, 'ny.source_documents.it209_2025_fill_in.page_3.field_4', type='money')
    evidence = [embedded('29 Enter the amount from line 25 or line 28, whichever is less')]
    if line_25 is None and line_28 is None:
        return no_value(evidence=[embedded('29 Enter the amount from line 25 or line 28, whichever is less')])
    if line_25 is not None and line_28 is not None:
        return value(min(line_25, line_28), evidence=[embedded('29 Enter the amount from line 25 or line 28, whichever is less')])
    if line_25 is not None:
        return value(line_25, evidence=[embedded('29 Enter the amount from line 25 or line 28, whichever is less')])
    return value(line_28, evidence=[embedded('29 Enter the amount from line 25 or line 28, whichever is less')])

@field_rule(target='ny.source_documents.it209_2025_fill_in.page_3.field_6', type='money', mode='calculated', provides='noncustodial_eic_no_child_calculation')
def noncustodial_eic_no_child_calculation_line_31(context):
    line_29 = field(context, 'ny.source_documents.it209_2025_fill_in.page_3.field_5', type='money')
    inst = instruction('ny.source_documents.it209i_2025.section_0012', 'calculated as 2.5 times the federal EIC without a qualifying child.')
    form_text = embedded('31 Noncustodial EIC calculation (multiply line 29 by line 30)')
    if line_29 is None:
        return no_value(evidence=[form_text, inst])
    return value(round_dollars(line_29 * 2.5), evidence=[form_text, inst])

@field_rule(target='ny.source_documents.it209_2025_fill_in.page_3.field_7', type='money', mode='calculated', provides='noncustodial_eic')
def noncustodial_eic_line_32(context):
    line_24 = field(context, 'ny.source_documents.it209_2025_fill_in.page_2.field_20', type='money')
    line_31 = field(context, 'ny.source_documents.it209_2025_fill_in.page_3.field_6', type='money')
    evidence = [embedded('32 Noncustodial EIC (enter the greater of line 24 or line 31; see instructions)................................................... 32'), instruction('ny.source_documents.it209i_2025.section_0012', 'Line 32: Enter the greater of line 24 or line 31.')]
    if line_24 is None and line_31 is None:
        return no_value(evidence=[embedded('32 Noncustodial EIC (enter the greater of line 24 or line 31; see instructions)................................................... 32'), instruction('ny.source_documents.it209i_2025.section_0012', 'Line 32: Enter the greater of line 24 or line 31.')])
    if line_24 is not None and line_31 is not None:
        return value(max(line_24, line_31), evidence=[embedded('32 Noncustodial EIC (enter the greater of line 24 or line 31; see instructions)................................................... 32'), instruction('ny.source_documents.it209i_2025.section_0012', 'Line 32: Enter the greater of line 24 or line 31.')])
    if line_24 is not None:
        return value(line_24, evidence=[embedded('32 Noncustodial EIC (enter the greater of line 24 or line 31; see instructions)................................................... 32'), instruction('ny.source_documents.it209i_2025.section_0012', 'Line 32: Enter the greater of line 24 or line 31.')])
    return value(line_31, evidence=[embedded('32 Noncustodial EIC (enter the greater of line 24 or line 31; see instructions)................................................... 32'), instruction('ny.source_documents.it209i_2025.section_0012', 'Line 32: Enter the greater of line 24 or line 31.')])

@field_rule(target='ny.source_documents.it209_2025_fill_in.page_3.field_8', type='choice', mode='choice')
def claimed_federal_eic_yes(context):
    selected = choice(context, 'claimed_federal_eic', label='Did you claim the federal EIC?', options={'yes': 'Yes', 'no': 'No'})
    if selected == 'yes':
        return value('yes', evidence=[embedded('33 Did you claim the federal EIC?.................................................................................................................. 33'), embedded('Yes')])
    return no_value(evidence=[embedded('33 Did you claim the federal EIC?.................................................................................................................. 33'), embedded('Yes')])

@field_rule(target='ny.source_documents.it209_2025_fill_in.page_3.field_9', type='choice', mode='choice')
def claimed_federal_eic_no(context):
    selected = choice(context, 'claimed_federal_eic', label='Did you claim the federal EIC?', options={'yes': 'Yes', 'no': 'No'})
    if selected == 'no':
        return value('no', evidence=[embedded('33 Did you claim the federal EIC?.................................................................................................................. 33'), embedded('No')])
    return no_value(evidence=[embedded('33 Did you claim the federal EIC?.................................................................................................................. 33'), embedded('No')])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_3.field_10", type="choice", mode="choice")
def claimed_qualifying_children_federal_schedule_eic_yes(context):
    selected = choice(
        context,
        "claimed_qualifying_children_federal_schedule_eic",
        label="Did you claim qualifying children on your federal Schedule EIC?",
        options={
            "yes": "Yes",
            "no": "No"
        }
    )
    if selected == "yes":
        return value("yes", evidence=[
            embedded("34 Did you claim qualifying children on your federal Schedule EIC?............................................................. 34"),
            embedded("Yes")
        ])
    return no_value(evidence=[
        embedded("34 Did you claim qualifying children on your federal Schedule EIC?............................................................. 34"),
        embedded("Yes")
    ])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_3.field_11", type="choice", mode="choice")
def claimed_qualifying_children_federal_schedule_eic_no(context):
    selected = choice(
        context,
        "claimed_qualifying_children_federal_schedule_eic",
        label="Did you claim qualifying children on your federal Schedule EIC?",
        options={
            "yes": "Yes",
            "no": "No"
        }
    )
    if selected == "no":
        return value("no", evidence=[
            embedded("34 Did you claim qualifying children on your federal Schedule EIC?............................................................. 34"),
            embedded("No")
        ])
    return no_value(evidence=[
        embedded("34 Did you claim qualifying children on your federal Schedule EIC?............................................................. 34"),
        embedded("No")
    ])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_3.field_12", type="text", mode="user_entry")
def qualifying_child_1_first_name(context):
    first_name = fact(
        context,
        "qualifying_child_first_name.qualifying_child_1",
        type="text",
        label="First name"
    )
    return value(first_name, evidence=[
        embedded("First name"),
        embedded("1st"),
        embedded("Child")
    ])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_3.field_13", type="text", mode="user_entry")
def qualifying_child_1_middle_initial(context):
    mi = fact(
        context,
        "qualifying_child_middle_initial.qualifying_child_1",
        type="text",
        label="MI"
    )
    return value(mi, evidence=[
        embedded("MI"),
        embedded("1st"),
        embedded("Child")
    ])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_3.field_14", type="text", mode="user_entry")
def qualifying_child_1_last_name(context):
    last_name = fact(
        context,
        "qualifying_child_last_name.qualifying_child_1",
        type="text",
        label="Last name"
    )
    return value(last_name, evidence=[
        embedded("Last name"),
        embedded("1st"),
        embedded("Child")
    ])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_3.field_15", type="text", mode="user_entry")
def qualifying_child_1_suffix(context):
    suffix = fact(
        context,
        "qualifying_child_suffix.qualifying_child_1",
        type="text",
        label="Suffix"
    )
    return value(suffix, evidence=[
        embedded("Suffix"),
        embedded("1st"),
        embedded("Child")
    ])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_3.field_16", type="text", mode="user_entry")
def qualifying_child_1_relationship(context):
    relationship = fact(
        context,
        "qualifying_child_relationship.qualifying_child_1",
        type="text",
        label="Relationship"
    )
    return value(relationship, evidence=[
        embedded("Relationship"),
        embedded("1st"),
        embedded("Child")
    ])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_3.field_17", type="whole_number", mode="user_entry")
def qualifying_child_1_months_lived_with_taxpayer(context):
    months = fact(
        context,
        "qualifying_child_months_lived_with_taxpayer.qualifying_child_1",
        type="whole_number",
        label="No. of months lived with you"
    )
    return value(months, evidence=[
        embedded("No. of months"),
        embedded("lived with you")
    ])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_3.field_18", type="boolean", mode="user_entry")
def qualifying_child_1_is_full_time_student(context):
    is_student = fact(
        context,
        "qualifying_child_is_full_time_student.qualifying_child_1",
        type="boolean",
        label="Full-time student*"
    )
    return value(is_student, evidence=[
        embedded("Full-time"),
        embedded("student*")
    ])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_3.field_19", type="boolean", mode="user_entry")
def qualifying_child_1_has_disability(context):
    has_disability = fact(
        context,
        "qualifying_child_has_disability.qualifying_child_1",
        type="boolean",
        label="Person with disability*"
    )
    return value(has_disability, evidence=[
        embedded("Person with"),
        embedded("disability*")
    ])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_3.field_20", type="text", mode="user_entry")
def qualifying_child_1_ssn(context):
    ssn = fact(
        context,
        "qualifying_child_ssn.qualifying_child_1",
        type="text",
        label="Social Security number"
    )
    return value(ssn, evidence=[
        embedded("Social Security number")
    ])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_3.field_21", type="date", mode="user_entry")
def qualifying_child_1_date_of_birth(context):
    dob = fact(
        context,
        "qualifying_child_date_of_birth.qualifying_child_1",
        type="date",
        label="Date of birth (mmddyyyy)"
    )
    return value(dob, evidence=[
        embedded("Date of birth (mmddyyyy)")
    ])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_3.field_22", type="text", mode="user_entry")
def qualifying_child_2_first_name(context):
    first_name = fact(
        context,
        "qualifying_child_first_name.qualifying_child_2",
        type="text",
        label="First name"
    )
    return value(first_name, evidence=[
        embedded("First name")
    ])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_3.field_23", type="text", mode="user_entry")
def qualifying_child_2_middle_initial(context):
    mi = fact(
        context,
        "qualifying_child_middle_initial.qualifying_child_2",
        type="text",
        label="MI"
    )
    return value(mi, evidence=[
        embedded("MI")
    ])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_3.field_24", type="text", mode="user_entry")
def qualifying_child_2_last_name(context):
    last_name = fact(
        context,
        "qualifying_child_last_name.qualifying_child_2",
        type="text",
        label="Last name"
    )
    return value(last_name, evidence=[
        embedded("Last name")
    ])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_3.field_25", type="text", mode="user_entry")
def qualifying_child_2_suffix(context):
    suffix = fact(
        context,
        "qualifying_child_suffix.qualifying_child_2",
        type="text",
        label="Suffix"
    )
    return value(suffix, evidence=[
        embedded("Suffix")
    ])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_3.field_26", type="text", mode="user_entry")
def qualifying_child_2_relationship(context):
    relationship = fact(
        context,
        "qualifying_child_relationship.qualifying_child_2",
        type="text",
        label="Relationship"
    )
    return value(relationship, evidence=[
        embedded("Relationship")
    ])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_3.field_27", type="whole_number", mode="user_entry")
def qualifying_child_2_months_lived_with_taxpayer(context):
    months = fact(
        context,
        "qualifying_child_months_lived_with_taxpayer.qualifying_child_2",
        type="whole_number",
        label="No. of months lived with you"
    )
    return value(months, evidence=[
        embedded("No. of months"),
        embedded("lived with you")
    ])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_3.field_28", type="boolean", mode="user_entry")
def qualifying_child_2_is_full_time_student(context):
    is_student = fact(
        context,
        "qualifying_child_is_full_time_student.qualifying_child_2",
        type="boolean",
        label="Full-time student*"
    )
    return value(is_student, evidence=[
        embedded("Full-time"),
        embedded("student*")
    ])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_3.field_29", type="boolean", mode="user_entry")
def qualifying_child_2_has_disability(context):
    has_disability = fact(
        context,
        "qualifying_child_has_disability.qualifying_child_2",
        type="boolean",
        label="Person with disability*"
    )
    return value(has_disability, evidence=[
        embedded("Person with"),
        embedded("disability*")
    ])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_3.field_30", type="text", mode="user_entry")
def qualifying_child_2_ssn(context):
    ssn = fact(
        context,
        "qualifying_child_ssn.qualifying_child_2",
        type="text",
        label="Social Security number"
    )
    return value(ssn, evidence=[
        embedded("Social Security number")
    ])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_3.field_31", type="date", mode="user_entry")
def qualifying_child_2_date_of_birth(context):
    dob = fact(
        context,
        "qualifying_child_date_of_birth.qualifying_child_2",
        type="date",
        label="Date of birth (mmddyyyy)"
    )
    return value(dob, evidence=[
        embedded("Date of birth (mmddyyyy)")
    ])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_3.field_32", type="text", mode="user_entry")
def qualifying_child_3_first_name(context):
    first_name = fact(
        context,
        "qualifying_child_first_name.qualifying_child_3",
        type="text",
        label="First name"
    )
    return value(first_name, evidence=[
        embedded("First name"),
        embedded("3rd"),
        embedded("Child")
    ])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_3.field_33", type="text", mode="user_entry")
def qualifying_child_3_middle_initial(context):
    mi = fact(
        context,
        "qualifying_child_middle_initial.qualifying_child_3",
        type="text",
        label="MI"
    )
    return value(mi, evidence=[
        embedded("MI"),
        embedded("3rd"),
        embedded("Child")
    ])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_3.field_34", type="text", mode="user_entry")
def qualifying_child_3_last_name(context):
    last_name = fact(
        context,
        "qualifying_child_last_name.qualifying_child_3",
        type="text",
        label="Last name"
    )
    return value(last_name, evidence=[
        embedded("Last name"),
        embedded("3rd"),
        embedded("Child")
    ])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_3.field_35", type="text", mode="user_entry")
def qualifying_child_3_suffix(context):
    suffix = fact(
        context,
        "qualifying_child_suffix.qualifying_child_3",
        type="text",
        label="Suffix"
    )
    return value(suffix, evidence=[
        embedded("Suffix"),
        embedded("3rd"),
        embedded("Child")
    ])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_3.field_36", type="text", mode="user_entry")
def qualifying_child_3_relationship(context):
    relationship = fact(
        context,
        "qualifying_child_relationship.qualifying_child_3",
        type="text",
        label="Relationship"
    )
    return value(relationship, evidence=[
        embedded("Relationship"),
        embedded("3rd"),
        embedded("Child")
    ])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_3.field_37", type="whole_number", mode="user_entry")
def qualifying_child_3_months_lived_with_taxpayer(context):
    months = fact(
        context,
        "qualifying_child_months_lived_with_taxpayer.qualifying_child_3",
        type="whole_number",
        label="No. of months lived with you"
    )
    return value(months, evidence=[
        embedded("No. of months"),
        embedded("lived with you")
    ])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_3.field_38", type="boolean", mode="user_entry")
def qualifying_child_3_is_full_time_student(context):
    is_student = fact(
        context,
        "qualifying_child_is_full_time_student.qualifying_child_3",
        type="boolean",
        label="Full-time student*"
    )
    return value(is_student, evidence=[
        embedded("Full-time"),
        embedded("student*")
    ])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_3.field_39", type="boolean", mode="user_entry")
def qualifying_child_3_has_disability(context):
    has_disability = fact(
        context,
        "qualifying_child_has_disability.qualifying_child_3",
        type="boolean",
        label="Person with disability*"
    )
    return value(has_disability, evidence=[
        embedded("Person with"),
        embedded("disability*")
    ])

@field_rule(target='ny.source_documents.it209_2025_fill_in.page_3.field_40', type='text', mode='user_entry')
def qualifying_child_3_ssn(context):
    ssn = fact(context, 'qualifying_child_ssn.qualifying_child_3', type='text', label='Social Security number')
    return value(ssn, evidence=[embedded('Social Security number')])

@field_rule(target='ny.source_documents.it209_2025_fill_in.page_3.field_41', type='date', mode='user_entry')
def qualifying_child_3_date_of_birth(context):
    dob = fact(context, 'qualifying_child_date_of_birth.qualifying_child_3', type='date', label='Date of birth (mmddyyyy)')
    return value(dob, evidence=[embedded('Date of birth (mmddyyyy)')])

@field_rule(target='ny.source_documents.it209_2025_fill_in.page_3.field_42', type='money', mode='user_entry')
def federal_eic_claimed_line_35(context):
    amount = fact(context, 'federal_eic_claimed', type='money', label='Amount of federal EIC claimed (from federal Form 1040, line 27a)')
    return value(amount, evidence=[embedded('35 Amount of federal EIC claimed (from federal Form 1040, line 27a)........................................................... 35')])

@field_rule(target='ny.source_documents.it209_2025_fill_in.page_3.field_43', type='money', mode='calculated', provides='tentative_nys_eic')
def tentative_nys_eic_line_37(context):
    line_35 = field(context, 'ny.source_documents.it209_2025_fill_in.page_3.field_42', type='money')
    evidence = [embedded('36 NYS EIC rate 30% (.30) ...................................................................................................................... 36'), embedded('37 Tentative NYS EIC (multiply line 35 by line 36)......................................................................................... 37')]
    if line_35 is None:
        return no_value(evidence=[embedded('36 NYS EIC rate 30% (.30) ...................................................................................................................... 36'), embedded('37 Tentative NYS EIC (multiply line 35 by line 36)......................................................................................... 37')])
    return value(round_dollars(line_35 * 0.3), evidence=[embedded('36 NYS EIC rate 30% (.30) ...................................................................................................................... 36'), embedded('37 Tentative NYS EIC (multiply line 35 by line 36)......................................................................................... 37')])

@field_rule(target='ny.source_documents.it209_2025_fill_in.page_4.field_1', type='money', mode='copied')
def tax_after_credits_worksheet_line_38(context):
    amount = field(context, 'ny.source_documents.it209_2025_fill_in.page_4.field_6', type='money')
    if amount is None:
        return no_value(evidence=[embedded('38 Complete lines 38a through 38e, and enter the line 38e amount on line 38........................................... 38')])
    return value(amount, evidence=[embedded('38 Complete lines 38a through 38e, and enter the line 38e amount on line 38........................................... 38')])

@field_rule(target='ny.source_documents.it209_2025_fill_in.page_4.field_2', type='money', mode='copied')
def nys_tax_line_38a(context):
    tax = semantic_value(context, 'nys_tax', type='money')
    if tax is None:
        return no_value(evidence=[embedded('38a Amount from Form IT-201, line 39 ................................................. 38a')])
    return value(tax, evidence=[embedded('38a Amount from Form IT-201, line 39 ................................................. 38a')])

@field_rule(target='ny.source_documents.it209_2025_fill_in.page_4.field_3', type='money', mode='user_entry')
def resident_credit_line_38b(context):
    credit = fact(context, 'resident_credit', type='money', label='Resident credit')
    return value(credit, evidence=[embedded('38b Resident credit (see instructions) ..................................................... 38b')])

@field_rule(target='ny.source_documents.it209_2025_fill_in.page_4.field_4', type='money', mode='user_entry')
def accumulation_distribution_credit_line_38c(context):
    credit = fact(context, 'accumulation_distribution_credit', type='money', label='Accumulation distribution credit')
    return value(credit, evidence=[embedded('38c Accumulation distribution credit (see instructions) ............................ 38c')])

@field_rule(target='ny.source_documents.it209_2025_fill_in.page_4.field_5', type='money', mode='calculated', provides='total_resident_and_accumulation_credits')
def total_resident_and_accumulation_credits_line_38d(context):
    line_38b = field(context, 'ny.source_documents.it209_2025_fill_in.page_4.field_3', type='money', blank='zero')
    line_38c = field(context, 'ny.source_documents.it209_2025_fill_in.page_4.field_4', type='money', blank='zero')
    return value(line_38b + line_38c, evidence=[embedded('38d Add lines 38b and 38c ................................................................... 38d')])

@field_rule(target='ny.source_documents.it209_2025_fill_in.page_4.field_6', type='money', mode='calculated', provides='nys_tax_after_credits_worksheet')
def tax_after_credits_worksheet_line_38e(context):
    line_38a = field(context, 'ny.source_documents.it209_2025_fill_in.page_4.field_2', type='money')
    line_38d = field(context, 'ny.source_documents.it209_2025_fill_in.page_4.field_5', type='money', blank='zero')
    evidence = [embedded('38e Subtract line 38d from line 38a (if line 38d is more than line 38a,'), embedded('enter 0\u2009; also enter this amount on line 38 above) ............................... 38e')]
    if line_38a is None:
        return no_value(evidence=[embedded('38e Subtract line 38d from line 38a (if line 38d is more than line 38a,'), embedded('enter 0\u2009; also enter this amount on line 38 above) ............................... 38e')])
    if line_38d > line_38a:
        return value(dollars(0), evidence=[embedded('38e Subtract line 38d from line 38a (if line 38d is more than line 38a,'), embedded('enter 0\u2009; also enter this amount on line 38 above) ............................... 38e')])
    return value(line_38a - line_38d, evidence=[embedded('38e Subtract line 38d from line 38a (if line 38d is more than line 38a,'), embedded('enter 0\u2009; also enter this amount on line 38 above) ............................... 38e')])

@field_rule(target='ny.source_documents.it209_2025_fill_in.page_4.field_7', type='money', mode='copied')
def tax_from_line_38_line_39(context):
    amount = field(context, 'ny.source_documents.it209_2025_fill_in.page_4.field_6', type='money')
    if amount is None:
        return no_value(evidence=[embedded('39 Enter the amount from line 38 ................................................................................................................ 39')])
    return value(amount, evidence=[embedded('39 Enter the amount from line 38 ................................................................................................................ 39')])

@field_rule(target='ny.source_documents.it209_2025_fill_in.page_4.field_8', type='money', mode='copied')
def nys_household_credit_line_40(context):
    credit = semantic_value(context, 'nys_household_credit', type='money')
    if credit is None:
        return no_value(evidence=[embedded('40 New York State household credit (from Form IT-201, line 40) ............................................................... 40')])
    return value(credit, evidence=[embedded('40 New York State household credit (from Form IT-201, line 40) ............................................................... 40')])

@field_rule(target='ny.source_documents.it209_2025_fill_in.page_4.field_9', type='money', mode='calculated', provides='lesser_of_tax_or_household_credit')
def lesser_of_tax_or_household_credit_line_41(context):
    line_39 = field(context, 'ny.source_documents.it209_2025_fill_in.page_4.field_7', type='money')
    line_40 = field(context, 'ny.source_documents.it209_2025_fill_in.page_4.field_8', type='money', blank='zero')
    evidence = [embedded('41 Enter the amount from line 39 or line 40, whichever is less ................................................................... 41')]
    if line_39 is None:
        return no_value(evidence=[embedded('41 Enter the amount from line 39 or line 40, whichever is less ................................................................... 41')])
    return value(min(line_39, line_40), evidence=[embedded('41 Enter the amount from line 39 or line 40, whichever is less ................................................................... 41')])

@field_rule(target='ny.source_documents.it209_2025_fill_in.page_4.field_10', type='money', mode='calculated', provides='allowable_nys_eic')
def allowable_nys_eic_line_42(context):
    line_37 = field(context, 'ny.source_documents.it209_2025_fill_in.page_3.field_43', type='money')
    line_41 = field(context, 'ny.source_documents.it209_2025_fill_in.page_4.field_9', type='money', blank='zero')
    evidence = [embedded('42 Allowable NYS EIC (subtract line 41 from line 37) ...................................................................................... 42')]
    if line_37 is None:
        return no_value(evidence=[embedded('42 Allowable NYS EIC (subtract line 41 from line 37) ...................................................................................... 42')])
    result = line_37 - line_41
    if result < dollars(0):
        result = dollars(0)
    return value(result, evidence=[embedded('42 Allowable NYS EIC (subtract line 41 from line 37) ...................................................................................... 42')])

@field_rule(target='ny.source_documents.it209_2025_fill_in.page_4.field_11', type='money', mode='copied')
def noncustodial_eic_line_43(context):
    amount = field(context, 'ny.source_documents.it209_2025_fill_in.page_3.field_7', type='money')
    if amount is None:
        return no_value(evidence=[embedded('43 Noncustodial EIC (enter the amount from line 32) ....................................................................................... 43')])
    return value(amount, evidence=[embedded('43 Noncustodial EIC (enter the amount from line 32) ....................................................................................... 43')])

@field_rule(target='ny.source_documents.it209_2025_fill_in.page_4.field_12', type='choice', mode='choice')
def nyc_resident_yes(context):
    resident_choice = choice(context, 'nyc_resident', label='Were you a resident of New York City?', options={'yes': 'Yes', 'no': 'No'})
    evidence = [embedded('44 Were you a resident of New York City?........................................................................................................ 44'), embedded('Yes')]
    if resident_choice == 'yes':
        return value('yes', evidence=[embedded('44 Were you a resident of New York City?........................................................................................................ 44'), embedded('Yes')])
    return no_value(evidence=[embedded('44 Were you a resident of New York City?........................................................................................................ 44'), embedded('Yes')])

@field_rule(target='ny.source_documents.it209_2025_fill_in.page_4.field_13', type='choice', mode='choice')
def nyc_resident_no(context):
    resident_choice = choice(context, 'nyc_resident', label='Were you a resident of New York City?', options={'yes': 'Yes', 'no': 'No'})
    evidence = [embedded('44 Were you a resident of New York City?........................................................................................................ 44'), embedded('No')]
    if resident_choice == 'no':
        return value('no', evidence=[embedded('44 Were you a resident of New York City?........................................................................................................ 44'), embedded('No')])
    return no_value(evidence=[embedded('44 Were you a resident of New York City?........................................................................................................ 44'), embedded('No')])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_4.field_14", type="money", mode="calculated", provides="nyc_eic")
def nyc_eic_line_45(context):
    is_nyc_resident = field(context, "ny.source_documents.it209_2025_fill_in.page_4.field_12", type="choice")
    if is_nyc_resident != "yes":
        return no_value(evidence=[
            embedded("44 Were you a resident of New York City?........................................................................................................ 44"),
            embedded("If No, stop; you do not qualify for the NYC EIC.")
        ])

    line_35 = field(context, "ny.source_documents.it209_2025_fill_in.page_3.field_42", type="money")
    if line_35 is None or line_35 <= dollars(0):
        return no_value(evidence=[
            embedded("45 New York City EIC: Enter amount from Worksheet C in the instructions here and"),
            instruction("ny.source_documents.it209i_2025.section_0016", "Worksheet C"),
            instruction("ny.source_documents.it209i_2025.section_0016", "1 Enter the amount from Form IT-209, line 35...... 1")
        ])

    nyagi = semantic_value(context, "new_york_adjusted_gross_income", type="money")
    if nyagi is None:
        return no_value(evidence=[
            instruction("ny.source_documents.it209i_2025.section_0017", "NYC EIC rate worksheet"),
            instruction("ny.source_documents.it209i_2025.section_0017", "1. Enter the amount from Form IT-201, line 33 New York adjusted gross income")
        ])

    line_6_table = lookup(
        context,
        "ny.formit209.nyc_eic_rate_table",
        keys=[nyagi],
        type="rate",
        column="line_6_amount"
    )
    line_2_table = lookup(
        context,
        "ny.formit209.nyc_eic_rate_table",
        keys=[nyagi],
        type="money",
        column="line_2_amount"
    )
    line_5_table = lookup(
        context,
        "ny.formit209.nyc_eic_rate_table",
        keys=[nyagi],
        type="rate",
        column="line_5_amount"
    )

    if line_6_table is not None:
        rate = line_6_table
    elif line_2_table is not None and line_5_table is not None:
        line_3 = nyagi - line_2_table
        line_4 = round_rate(line_3 * 0.00002, 4)
        rate = line_5_table - line_4
    else:
        return no_value(evidence=[
            instruction("ny.source_documents.it209i_2025.section_0017", "NYC EIC rate worksheet")
        ])

    allowable_credit = round_dollars(line_35 * rate)

    py_nyc_agi = semantic_value(context, "new_york_adjusted_gross_income_nyc_resident_period", type="money")
    py_all_agi = semantic_value(context, "new_york_adjusted_gross_income_all_sources", type="money")

    if py_nyc_agi is not None and py_all_agi is not None:
        if py_all_agi > dollars(0):
            ratio = min(round_rate(py_nyc_agi / py_all_agi, 4), 1.0)
        else:
            ratio = 1.0
        part_year_credit = round_dollars(allowable_credit * ratio)
        return value(part_year_credit, evidence=[
            embedded("45 New York City EIC: Enter amount from Worksheet C in the instructions here and"),
            embedded("on Form IT-201, line 70. Part-year New York City residents must also"),
            embedded("complete lines 46 and 47 below ......................................................................................................... 45"),
            instruction("ny.source_documents.it209i_2025.section_0016", "Worksheet C"),
            instruction("ny.source_documents.it209i_2025.section_0016", "1 Enter the amount from Form IT-209, line 35...... 1"),
            instruction("ny.source_documents.it209i_2025.section_0016", "2 Enter the decimal from line 6 of the NYC EIC"),
            instruction("ny.source_documents.it209i_2025.section_0016", "3 Allowable NYC EIC (multiply line 1 by line 2)..... 3"),
            instruction("ny.source_documents.it209i_2025.section_0016", "5 NYC EIC (from line 3 or line 4 above)................ 5"),
            instruction("ny.source_documents.it209i_2025.section_0016", "6 Enter the amount from Form IT-360.1, line 20,"),
            instruction("ny.source_documents.it209i_2025.section_0016", "7 Enter the amount from Form IT-360.1, line 20,"),
            instruction("ny.source_documents.it209i_2025.section_0016", "8 Divide line 6 by line 7 (round the result to four"),
            instruction("ny.source_documents.it209i_2025.section_0016", "decimal places; cannot exceed 1.0000)............ 8"),
            instruction("ny.source_documents.it209i_2025.section_0016", "9 Part-year resident NYC EIC (multiply line 5 by"),
            instruction("ny.source_documents.it209i_2025.section_0017", "NYC EIC rate worksheet"),
            instruction("ny.source_documents.it209i_2025.section_0017", "4.  Multiply line 3 by .00002 (round the result to four decimal places)")
        ])

    return value(allowable_credit, evidence=[
        embedded("45 New York City EIC: Enter amount from Worksheet C in the instructions here and"),
        embedded("on Form IT-201, line 70. Part-year New York City residents must also"),
        embedded("complete lines 46 and 47 below ......................................................................................................... 45"),
        instruction("ny.source_documents.it209i_2025.section_0015", "If you are\na full-year NYC resident, enter this amount on Form IT-209, line 45;\nalso enter on Form IT-201, line 70."),
        instruction("ny.source_documents.it209i_2025.section_0016", "Worksheet C"),
        instruction("ny.source_documents.it209i_2025.section_0016", "1 Enter the amount from Form IT-209, line 35...... 1"),
        instruction("ny.source_documents.it209i_2025.section_0016", "2 Enter the decimal from line 6 of the NYC EIC"),
        instruction("ny.source_documents.it209i_2025.section_0016", "3 Allowable NYC EIC (multiply line 1 by line 2)..... 3"),
        instruction("ny.source_documents.it209i_2025.section_0016", "All others, enter the line 3 amount on"),
        instruction("ny.source_documents.it209i_2025.section_0017", "NYC EIC rate worksheet"),
        instruction("ny.source_documents.it209i_2025.section_0017", "4.  Multiply line 3 by .00002 (round the result to four decimal places)")
    ])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_4.field_15", type="money", mode="user_entry")
def part_year_nyc_agi_line_46(context):
    amount = fact(
        context,
        "part_year_nyc_agi_line_7",
        type="money",
        label="Part-year New York City AGI: Enter the amount from Worksheet C, line 7"
    )
    return value(amount, evidence=[
        embedded("46 Part-year New York City AGI: Enter the amount from Worksheet C, line 7............................................ 46")
    ])

@field_rule(target="ny.source_documents.it209_2025_fill_in.page_4.field_16", type="money", mode="user_entry")
def part_year_nyc_agi_line_47(context):
    amount = fact(
        context,
        "part_year_nyc_agi_line_6",
        type="money",
        label="Part-year New York City AGI: Enter the amount from Worksheet C, line 6"
    )
    return value(amount, evidence=[
        embedded("47 Part-year New York City AGI: Enter the amount from Worksheet C, line 6............................................ 47")
    ])
