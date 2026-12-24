@field_rule(target="ny.source_documents.it272_2025_fill_in.page_1.field_1", type="text", mode="copied")
def taxpayer_name(context):
    name = fact(context, "taxpayer_name", type="text", label="Name as shown on income tax return")
    if name is None:
        return no_value(evidence=[embedded("Your name as shown on return (first name first)")])
    return value(name, evidence=[embedded("Your name as shown on return (first name first)")])

@field_rule(target="ny.source_documents.it272_2025_fill_in.page_1.field_2", type="text", mode="copied")
def taxpayer_ssn(context):
    ssn = fact(context, "taxpayer_ssn", type="text", label="Your Social Security number")
    if ssn is None:
        return no_value(evidence=[embedded("Your Social Security number")])
    return value(ssn, evidence=[embedded("Your Social Security number")])

@field_rule(target="ny.source_documents.it272_2025_fill_in.page_1.field_3", type="text", mode="copied")
def spouse_name(context):
    name = fact(context, "spouse_name", type="text", label="Spouse’s name as shown on income tax return, if applicable")
    if name is None:
        return no_value(evidence=[embedded("Spouse’s name (first name first)")])
    return value(name, evidence=[embedded("Spouse’s name (first name first)")])

@field_rule(target="ny.source_documents.it272_2025_fill_in.page_1.field_4", type="text", mode="copied")
def spouse_ssn(context):
    ssn = fact(context, "spouse_ssn", type="text", label="Spouse’s Social Security number")
    if ssn is None:
        return no_value(evidence=[embedded("Spouse’s Social Security number")])
    return value(ssn, evidence=[embedded("Spouse’s Social Security number")])

@field_rule(target="ny.source_documents.it272_2025_fill_in.page_1.field_5", type="choice", mode="choice")
def line_1_claimed_as_dependent_yes(context):
    ans = choice(
        context,
        "taxpayer_can_be_claimed_as_dependent",
        label="Are you claimed as a dependent on another taxpayer’s New York State tax return for this tax year?",
        options={"no": "No", "yes": "Yes"},
    )
    if ans == "yes":
        return value("yes", evidence=[embedded("1 Are you claimed as a dependent on another taxpayer’s New York State tax return for this tax year?............")])
    return no_value(evidence=[embedded("1 Are you claimed as a dependent on another taxpayer’s New York State tax return for this tax year?............")])

@field_rule(target="ny.source_documents.it272_2025_fill_in.page_1.field_6", type="choice", mode="choice")
def line_1_claimed_as_dependent_no(context):
    ans = choice(
        context,
        "taxpayer_can_be_claimed_as_dependent",
        label="Are you claimed as a dependent on another taxpayer’s New York State tax return for this tax year?",
        options={"no": "No", "yes": "Yes"},
    )
    if ans == "no":
        return value("no", evidence=[embedded("1 Are you claimed as a dependent on another taxpayer’s New York State tax return for this tax year?............")])
    return no_value(evidence=[embedded("1 Are you claimed as a dependent on another taxpayer’s New York State tax return for this tax year?............")])

@field_rule(target="ny.source_documents.it272_2025_fill_in.page_1.field_7", type="choice", mode="choice")
def line_2_full_year_nys_resident_yes(context):
    ans = choice(
        context,
        "full_year_nys_resident",
        label="Were you (and your spouse if filing a joint return) a New York State resident for all of this tax year?",
        options={"no": "No", "yes": "Yes"},
    )
    if ans == "yes":
        return value("yes", evidence=[embedded("2 Were you (and your spouse if filing a joint return) a New York State resident for all of this tax year?........")])
    return no_value(evidence=[embedded("2 Were you (and your spouse if filing a joint return) a New York State resident for all of this tax year?........")])

@field_rule(target="ny.source_documents.it272_2025_fill_in.page_1.field_8", type="choice", mode="choice")
def line_2_full_year_nys_resident_no(context):
    ans = choice(
        context,
        "full_year_nys_resident",
        label="Were you (and your spouse if filing a joint return) a New York State resident for all of this tax year?",
        options={"no": "No", "yes": "Yes"},
    )
    if ans == "no":
        return value("no", evidence=[embedded("2 Were you (and your spouse if filing a joint return) a New York State resident for all of this tax year?........")])
    return no_value(evidence=[embedded("2 Were you (and your spouse if filing a joint return) a New York State resident for all of this tax year?........")])

@field_rule(target="ny.source_documents.it272_2025_fill_in.page_1.field_9", type="text", mode="user_entry")
def student_1_first_name(context):
    first_name = fact(context, "student_first_name.student_1", type="text", label="Eligible student 1 - A First name")
    if first_name is None:
        return no_value(evidence=[embedded("First name")])
    return value(first_name, evidence=[embedded("First name")])

@field_rule(target="ny.source_documents.it272_2025_fill_in.page_1.field_10", type="text", mode="user_entry")
def student_1_middle_initial(context):
    mi = fact(context, "student_middle_initial.student_1", type="text", label="Eligible student 1 - A MI")
    if mi is None:
        return no_value(evidence=[embedded("MI")])
    return value(mi, evidence=[embedded("MI")])

@field_rule(target="ny.source_documents.it272_2025_fill_in.page_1.field_11", type="text", mode="user_entry")
def student_1_last_name(context):
    last_name = fact(context, "student_last_name.student_1", type="text", label="Eligible student 1 - A Last name")
    if last_name is None:
        return no_value(evidence=[embedded("Last name")])
    return value(last_name, evidence=[embedded("Last name")])

@field_rule(target="ny.source_documents.it272_2025_fill_in.page_1.field_12", type="text", mode="user_entry")
def student_1_suffix(context):
    suffix = fact(context, "student_suffix.student_1", type="text", label="Eligible student 1 - A Suffix")
    if suffix is None:
        return no_value(evidence=[embedded("Suffix")])
    return value(suffix, evidence=[embedded("Suffix")])

@field_rule(target="ny.source_documents.it272_2025_fill_in.page_1.field_13", type="text", mode="user_entry")
def student_1_ssn(context):
    ssn = fact(context, "student_ssn.student_1", type="text", label="Eligible student 1 - B Social Security number")
    if ssn is None:
        return no_value(evidence=[embedded("Social Security number")])
    return value(ssn, evidence=[embedded("Social Security number")])

@field_rule(target="ny.source_documents.it272_2025_fill_in.page_1.field_14", type="date", mode="user_entry")
def student_1_dob(context):
    dob = fact(
        context,
        "student_dob.student_1",
        type="date",
        label="Eligible student 1 - C Date of birth (mmddyyyy)",
    )
    if dob is None:
        return no_value(evidence=[embedded("C Date of birth (mmddyyyy)")])
    return value(dob, evidence=[embedded("C Date of birth (mmddyyyy)")])

@field_rule(target="ny.source_documents.it272_2025_fill_in.page_1.field_15", type="choice", mode="choice")
def student_1_claimed_as_dependent_yes(context):
    ans = choice(
        context,
        "student_claimed_as_dependent.student_1",
        label="Eligible student 1 - D Is the student claimed as a dependent on your NYS return?",
        options={"no": "No", "yes": "Yes"},
    )
    if ans == "yes":
        return value("yes", evidence=[embedded("D Is the student claimed as a dependent on your NYS return? (see instructions)")])
    return no_value(evidence=[embedded("D Is the student claimed as a dependent on your NYS return? (see instructions)")])

@field_rule(target="ny.source_documents.it272_2025_fill_in.page_1.field_16", type="choice", mode="choice")
def student_1_claimed_as_dependent_no(context):
    ans = choice(
        context,
        "student_claimed_as_dependent.student_1",
        label="Eligible student 1 - D Is the student claimed as a dependent on your NYS return?",
        options={"no": "No", "yes": "Yes"},
    )
    if ans == "no":
        return value("no", evidence=[embedded("D Is the student claimed as a dependent on your NYS return? (see instructions)")])
    return no_value(evidence=[embedded("D Is the student claimed as a dependent on your NYS return? (see instructions)")])

@field_rule(target="ny.source_documents.it272_2025_fill_in.page_1.field_17", type="text", mode="user_entry")
def student_1_college_ein(context):
    ein = fact(
        context,
        "college_ein.student_1",
        type="text",
        label="Eligible student 1 - E EIN of college or university",
    )
    if ein is None:
        return no_value(evidence=[embedded("EIN of college or university (see instructions)")])
    return value(ein, evidence=[embedded("EIN of college or university (see instructions)")])

@field_rule(target="ny.source_documents.it272_2025_fill_in.page_1.field_18", type="text", mode="user_entry")
def student_1_college_name(context):
    cname = fact(
        context,
        "college_name.student_1",
        type="text",
        label="Eligible student 1 - F Name of college or university",
    )
    if cname is None:
        return no_value(evidence=[embedded("Name of college or university (see instructions)")])
    return value(cname, evidence=[embedded("Name of college or university (see instructions)")])

@field_rule(target="ny.source_documents.it272_2025_fill_in.page_1.field_19", type="choice", mode="choice")
def student_1_expenses_undergraduate_tuition_yes(context):
    ans = choice(
        context,
        "student_expenses_undergraduate_tuition.student_1",
        label="Eligible student 1 - G Were expenses for undergraduate tuition?",
        options={"no": "No", "yes": "Yes"},
    )
    if ans == "yes":
        return value("yes", evidence=[embedded("G Were expenses for undergraduate tuition? (see instructions)................................................. Yes")])
    return no_value(evidence=[embedded("G Were expenses for undergraduate tuition? (see instructions)................................................. Yes")])

@field_rule(target="ny.source_documents.it272_2025_fill_in.page_1.field_20", type="choice", mode="choice")
def student_1_expenses_undergraduate_tuition_no(context):
    ans = choice(
        context,
        "student_expenses_undergraduate_tuition.student_1",
        label="Eligible student 1 - G Were expenses for undergraduate tuition?",
        options={"no": "No", "yes": "Yes"},
    )
    if ans == "no":
        return value("no", evidence=[embedded("No")])
    return no_value(evidence=[embedded("No")])

@field_rule(target="ny.source_documents.it272_2025_fill_in.page_1.field_21", type="money", mode="user_entry")
def student_1_qualified_tuition_expenses(context):
    expenses = fact(
        context,
        "student_qualified_tuition_expenses.student_1",
        type="money",
        label="Eligible student 1 - H Amount of qualified college tuition expenses",
    )
    if expenses is None:
        return no_value(evidence=[embedded("H Amount of qualified college tuition")])
    return value(expenses, evidence=[embedded("H Amount of qualified college tuition")])

@field_rule(
    target="ny.source_documents.it272_2025_fill_in.page_1.field_22",
    type="money",
    mode="calculated",
    provides="student_1_limited_tuition_expenses",
)
def student_1_limited_tuition_expenses(context):
    line_h = field(
        context,
        "ny.source_documents.it272_2025_fill_in.page_1.field_21",
        type="money",
    )
    cite = embedded("of line H or 10,000 .....")
    if line_h is None:
        return no_value(evidence=[cite])
    return value(min(line_h, dollars(10000)), evidence=[cite])

@field_rule(target="ny.source_documents.it272_2025_fill_in.page_1.field_23", type="text", mode="user_entry")
def student_2_first_name(context):
    first_name = fact(
        context,
        "student_first_name.student_2",
        type="text",
        label="Eligible student 2 - A First name",
    )
    if first_name is None:
        return no_value(evidence=[embedded("First name")])
    return value(first_name, evidence=[embedded("First name")])

@field_rule(target="ny.source_documents.it272_2025_fill_in.page_1.field_24", type="text", mode="user_entry")
def student_2_middle_initial(context):
    mi = fact(
        context,
        "student_middle_initial.student_2",
        type="text",
        label="Eligible student 2 - A MI",
    )
    if mi is None:
        return no_value(evidence=[embedded("MI")])
    return value(mi, evidence=[embedded("MI")])

@field_rule(target="ny.source_documents.it272_2025_fill_in.page_1.field_25", type="text", mode="user_entry")
def student_2_last_name(context):
    last_name = fact(
        context,
        "student_last_name.student_2",
        type="text",
        label="Eligible student 2 - A Last name",
    )
    if last_name is None:
        return no_value(evidence=[embedded("Last name")])
    return value(last_name, evidence=[embedded("Last name")])

@field_rule(target="ny.source_documents.it272_2025_fill_in.page_1.field_26", type="text", mode="user_entry")
def student_2_suffix(context):
    suffix = fact(
        context,
        "student_suffix.student_2",
        type="text",
        label="Eligible student 2 - A Suffix",
    )
    if suffix is None:
        return no_value(evidence=[embedded("Suffix")])
    return value(suffix, evidence=[embedded("Suffix")])

@field_rule(target="ny.source_documents.it272_2025_fill_in.page_1.field_27", type="text", mode="user_entry")
def student_2_ssn(context):
    ssn = fact(
        context,
        "student_ssn.student_2",
        type="text",
        label="Eligible student 2 - B Social Security number",
    )
    if ssn is None:
        return no_value(evidence=[embedded("Social Security number")])
    return value(ssn, evidence=[embedded("Social Security number")])

@field_rule(target="ny.source_documents.it272_2025_fill_in.page_1.field_28", type="date", mode="user_entry")
def student_2_dob(context):
    dob = fact(
        context,
        "student_dob.student_2",
        type="date",
        label="Eligible student 2 - C Date of birth (mmddyyyy)",
    )
    if dob is None:
        return no_value(evidence=[embedded("C Date of birth mmddyyyy)")])
    return value(dob, evidence=[embedded("C Date of birth mmddyyyy)")])

@field_rule(target="ny.source_documents.it272_2025_fill_in.page_1.field_29", type="choice", mode="choice")
def student_2_claimed_as_dependent_yes(context):
    ans = choice(
        context,
        "student_claimed_as_dependent.student_2",
        label="Eligible student 2 - D Is the student claimed as a dependent on your NYS return?",
        options={"no": "No", "yes": "Yes"},
    )
    if ans == "yes":
        return value("yes", evidence=[embedded("D Is the student claimed as a dependent on your NYS return? (see instructions)")])
    return no_value(evidence=[embedded("D Is the student claimed as a dependent on your NYS return? (see instructions)")])

@field_rule(target="ny.source_documents.it272_2025_fill_in.page_1.field_30", type="choice", mode="choice")
def student_2_claimed_as_dependent_no(context):
    ans = choice(
        context,
        "student_claimed_as_dependent.student_2",
        label="Eligible student 2 - D Is the student claimed as a dependent on your NYS return?",
        options={"no": "No", "yes": "Yes"},
    )
    if ans == "no":
        return value("no", evidence=[embedded("D Is the student claimed as a dependent on your NYS return? (see instructions)")])
    return no_value(evidence=[embedded("D Is the student claimed as a dependent on your NYS return? (see instructions)")])

@field_rule(target="ny.source_documents.it272_2025_fill_in.page_1.field_31", type="text", mode="user_entry")
def student_2_college_ein(context):
    ein = fact(
        context,
        "college_ein.student_2",
        type="text",
        label="Eligible student 2 - E EIN of college or university",
    )
    if ein is None:
        return no_value(evidence=[embedded("EIN of college or university (see instructions)")])
    return value(ein, evidence=[embedded("EIN of college or university (see instructions)")])

@field_rule(target="ny.source_documents.it272_2025_fill_in.page_1.field_32", type="text", mode="user_entry")
def student_2_college_name(context):
    cname = fact(
        context,
        "college_name.student_2",
        type="text",
        label="Eligible student 2 - F Name of college or university",
    )
    if cname is None:
        return no_value(evidence=[embedded("Name of college or university (see instructions)")])
    return value(cname, evidence=[embedded("Name of college or university (see instructions)")])

@field_rule(target="ny.source_documents.it272_2025_fill_in.page_1.field_33", type="choice", mode="choice")
def student_2_expenses_undergraduate_tuition_yes(context):
    ans = choice(
        context,
        "student_expenses_undergraduate_tuition.student_2",
        label="Eligible student 2 - G Were expenses for undergraduate tuition?",
        options={"no": "No", "yes": "Yes"},
    )
    if ans == "yes":
        return value("yes", evidence=[embedded("G Were expenses for undergraduate tuition? (see instructions)................................................. Yes")])
    return no_value(evidence=[embedded("G Were expenses for undergraduate tuition? (see instructions)................................................. Yes")])

@field_rule(target="ny.source_documents.it272_2025_fill_in.page_1.field_34", type="choice", mode="choice")
def student_2_expenses_undergraduate_tuition_no(context):
    ans = choice(
        context,
        "student_expenses_undergraduate_tuition.student_2",
        label="Eligible student 2 - G Were expenses for undergraduate tuition?",
        options={"no": "No", "yes": "Yes"},
    )
    if ans == "no":
        return value("no", evidence=[embedded("No")])
    return no_value(evidence=[embedded("No")])

@field_rule(target="ny.source_documents.it272_2025_fill_in.page_1.field_35", type="money", mode="user_entry")
def student_2_qualified_tuition_expenses(context):
    expenses = fact(
        context,
        "student_qualified_tuition_expenses.student_2",
        type="money",
        label="Eligible student 2 - H Amount of qualified college tuition expenses",
    )
    if expenses is None:
        return no_value(evidence=[embedded("H Amount of qualified college tuition")])
    return value(expenses, evidence=[embedded("H Amount of qualified college tuition")])

@field_rule(
    target="ny.source_documents.it272_2025_fill_in.page_1.field_36",
    type="money",
    mode="calculated",
    provides="student_2_limited_tuition_expenses",
)
def student_2_limited_tuition_expenses(context):
    line_h = field(
        context,
        "ny.source_documents.it272_2025_fill_in.page_1.field_35",
        type="money",
    )
    cite = embedded("of line H or 10,000 .....")
    if line_h is None:
        return no_value(evidence=[cite])
    return value(min(line_h, dollars(10000)), evidence=[cite])

@field_rule(target="ny.source_documents.it272_2025_fill_in.page_1.field_37", type="text", mode="user_entry")
def student_3_first_name(context):
    first_name = fact(
        context,
        "student_first_name.student_3",
        type="text",
        label="Eligible student 3 - A First name",
    )
    if first_name is None:
        return no_value(evidence=[embedded("First name")])
    return value(first_name, evidence=[embedded("First name")])

@field_rule(target="ny.source_documents.it272_2025_fill_in.page_1.field_38", type="text", mode="user_entry")
def student_3_middle_initial(context):
    mi = fact(
        context,
        "student_middle_initial.student_3",
        type="text",
        label="Eligible student 3 - A MI",
    )
    if mi is None:
        return no_value(evidence=[embedded("MI")])
    return value(mi, evidence=[embedded("MI")])

@field_rule(target="ny.source_documents.it272_2025_fill_in.page_1.field_39", type="text", mode="user_entry")
def student_3_last_name(context):
    last_name = fact(
        context,
        "student_last_name.student_3",
        type="text",
        label="Eligible student 3 - A Last name",
    )
    if last_name is None:
        return no_value(evidence=[embedded("Last name")])
    return value(last_name, evidence=[embedded("Last name")])

@field_rule(target="ny.source_documents.it272_2025_fill_in.page_1.field_40", type="text", mode="user_entry")
def student_3_suffix(context):
    suffix = fact(
        context,
        "student_suffix.student_3",
        type="text",
        label="Eligible student 3 - A Suffix",
    )
    if suffix is None:
        return no_value(evidence=[embedded("Suffix")])
    return value(suffix, evidence=[embedded("Suffix")])

@field_rule(target="ny.source_documents.it272_2025_fill_in.page_1.field_41", type="text", mode="user_entry")
def student_3_ssn(context):
    ssn = fact(
        context,
        "student_ssn.student_3",
        type="text",
        label="Eligible student 3 - B Social Security number",
    )
    if ssn is None:
        return no_value(evidence=[embedded("Social Security number")])
    return value(ssn, evidence=[embedded("Social Security number")])

@field_rule(target="ny.source_documents.it272_2025_fill_in.page_1.field_42", type="date", mode="user_entry")
def student_3_dob(context):
    dob = fact(
        context,
        "student_dob.student_3",
        type="date",
        label="Eligible student 3 - C Date of birth (mmddyyyy)",
    )
    if dob is None:
        return no_value(evidence=[embedded("C Date of birth (mmddyyyy)")])
    return value(dob, evidence=[embedded("C Date of birth (mmddyyyy)")])

@field_rule(target="ny.source_documents.it272_2025_fill_in.page_1.field_43", type="choice", mode="choice")
def student_3_claimed_as_dependent_yes(context):
    ans = choice(
        context,
        "student_claimed_as_dependent.student_3",
        label="Eligible student 3 - D Is the student claimed as a dependent on your NYS return?",
        options={"no": "No", "yes": "Yes"},
    )
    if ans == "yes":
        return value("yes", evidence=[embedded("D Is the student claimed as a dependent on your NYS return? (see instructions)")])
    return no_value(evidence=[embedded("D Is the student claimed as a dependent on your NYS return? (see instructions)")])

@field_rule(target="ny.source_documents.it272_2025_fill_in.page_1.field_44", type="choice", mode="choice")
def student_3_claimed_as_dependent_no(context):
    ans = choice(
        context,
        "student_claimed_as_dependent.student_3",
        label="Eligible student 3 - D Is the student claimed as a dependent on your NYS return?",
        options={"no": "No", "yes": "Yes"},
    )
    if ans == "no":
        return value("no", evidence=[embedded("D Is the student claimed as a dependent on your NYS return? (see instructions)")])
    return no_value(evidence=[embedded("D Is the student claimed as a dependent on your NYS return? (see instructions)")])

@field_rule(target="ny.source_documents.it272_2025_fill_in.page_1.field_45", type="text", mode="user_entry")
def student_3_college_ein(context):
    ein = fact(
        context,
        "college_ein.student_3",
        type="text",
        label="Eligible student 3 - E EIN of college or university (see instructions)",
    )
    if ein is None:
        return no_value(evidence=[embedded("EIN of college or university (see instructions)")])
    return value(ein, evidence=[embedded("EIN of college or university (see instructions)")])

@field_rule(target="ny.source_documents.it272_2025_fill_in.page_1.field_46", type="text", mode="user_entry")
def student_3_college_name(context):
    cname = fact(
        context,
        "college_name.student_3",
        type="text",
        label="Eligible student 3 - F Name of college or university (see instructions)",
    )
    if cname is None:
        return no_value(evidence=[embedded("Name of college or university (see instructions)")])
    return value(cname, evidence=[embedded("Name of college or university (see instructions)")])

@field_rule(target="ny.source_documents.it272_2025_fill_in.page_1.field_47", type="choice", mode="choice")
def student_3_expenses_undergraduate_tuition_yes(context):
    ans = choice(
        context,
        "student_expenses_undergraduate_tuition.student_3",
        label="Eligible student 3 - G Were expenses for undergraduate tuition?",
        options={"no": "No", "yes": "Yes"},
    )
    if ans == "yes":
        return value("yes", evidence=[embedded("G Were expenses for undergraduate tuition? (see instructions)................................................. Yes")])
    return no_value(evidence=[embedded("G Were expenses for undergraduate tuition? (see instructions)................................................. Yes")])

@field_rule(target="ny.source_documents.it272_2025_fill_in.page_1.field_48", type="choice", mode="choice")
def student_3_expenses_undergraduate_tuition_no(context):
    ans = choice(
        context,
        "student_expenses_undergraduate_tuition.student_3",
        label="Eligible student 3 - G Were expenses for undergraduate tuition?",
        options={"no": "No", "yes": "Yes"},
    )
    if ans == "no":
        return value("no", evidence=[embedded("No")])
    return no_value(evidence=[embedded("No")])

@field_rule(target="ny.source_documents.it272_2025_fill_in.page_1.field_49", type="money", mode="user_entry")
def student_3_qualified_tuition_expenses(context):
    expenses = fact(
        context,
        "student_qualified_tuition_expenses.student_3",
        type="money",
        label="Eligible student 3 - H Amount of qualified college tuition expenses",
    )
    if expenses is None:
        return no_value(evidence=[embedded("H Amount of qualified college tuition")])
    return value(expenses, evidence=[embedded("H Amount of qualified college tuition")])

@field_rule(
    target="ny.source_documents.it272_2025_fill_in.page_1.field_50",
    type="money",
    mode="calculated",
    provides="student_3_limited_tuition_expenses",
)
def student_3_limited_tuition_expenses(context):
    line_h = field(
        context,
        "ny.source_documents.it272_2025_fill_in.page_1.field_49",
        type="money",
    )
    cite = embedded("of line H or 10,000 .....")
    if line_h is None:
        return no_value(evidence=[cite])
    return value(min(line_h, dollars(10000)), evidence=[cite])

@field_rule(
    target="ny.source_documents.it272_2025_fill_in.page_1.field_51",
    type="money",
    mode="calculated",
    provides="total_qualified_college_tuition_expenses",
)
def total_qualified_college_tuition_expenses(context):
    line_i_1 = field(
        context,
        "ny.source_documents.it272_2025_fill_in.page_1.field_22",
        type="money",
    )
    line_i_2 = field(
        context,
        "ny.source_documents.it272_2025_fill_in.page_1.field_36",
        type="money",
        blank="zero",
    )
    line_i_3 = field(
        context,
        "ny.source_documents.it272_2025_fill_in.page_1.field_50",
        type="money",
        blank="zero",
    )
    cite = embedded(
        "3 Total qualified college tuition expenses (total the line I amounts for all eligible students, including amounts from"
    )
    if line_i_1 is None:
        return no_value(evidence=[cite])
    return value(line_i_1 + line_i_2 + line_i_3, evidence=[cite])

@field_rule(
    target="ny.source_documents.it272_2025_fill_in.page_2.field_1",
    type="money",
    mode="calculated",
    provides="college_tuition_credit_part_2",
)
def college_tuition_credit_part_2(context):
    line_3 = field(
        context,
        "ny.source_documents.it272_2025_fill_in.page_1.field_51",
        type="money",
    )
    cond = embedded(
        "Part 2 – Complete Part 2 if your total qualified college tuition expenses on line 3 are less than $5,000."
    )
    cite = embedded(
        "5 Enter the lesser of line 3 or line 4. This is your college tuition credit"
    )
    limit = embedded("4 Credit limitation ($200)")
    if line_3 is None:
        return no_value(evidence=[cite])
    elected_ded = field(context, "ny.source_documents.it272_2025_fill_in.page_2.field_4", type="boolean")
    if elected_ded:
        return no_value(evidence=[cite])
    if line_3 >= dollars(5000):
        return no_value(evidence=[cond])
    return value(min(line_3, dollars(200)), evidence=[cite, limit])

@field_rule(
    target="ny.source_documents.it272_2025_fill_in.page_2.field_2",
    type="money",
    mode="copied",
)
def line_6_amount_from_line_3(context):
    line_3 = field(
        context,
        "ny.source_documents.it272_2025_fill_in.page_1.field_51",
        type="money",
    )
    cond = embedded(
        "Part 3 – Complete Part 3 if your total qualified college tuition expenses on line 3 are $5,000 or more."
    )
    cite = embedded("6 Enter the amount from line 3")
    if line_3 is None:
        return no_value(evidence=[cite])
    if line_3 < dollars(5000):
        return no_value(evidence=[cond])
    return value(line_3, evidence=[cite])

@field_rule(
    target="ny.source_documents.it272_2025_fill_in.page_2.field_3",
    type="money",
    mode="calculated",
    provides="college_tuition_credit_part_3",
)
def college_tuition_credit_part_3(context):
    line_6 = field(
        context,
        "ny.source_documents.it272_2025_fill_in.page_2.field_2",
        type="money",
    )
    cite = embedded(
        "7 Multiply line 6 by 4% (0.04). This is your college tuition credit"
    )
    if line_6 is None:
        return no_value(evidence=[cite])
    elected_ded = field(context, "ny.source_documents.it272_2025_fill_in.page_2.field_4", type="boolean")
    if elected_ded:
        return no_value(evidence=[cite])
    return value(round_dollars(line_6 * 0.04), evidence=[cite])

@field_rule(
    target="ny.source_documents.it272_2025_fill_in.page_2.field_4",
    type="boolean",
    mode="user_entry",
)
def elect_college_tuition_itemized_deduction(context):
    elected = fact(
        context,
        "elect_college_tuition_itemized_deduction",
        type="boolean",
        label="Mark an X in this box only if you elect to claim the college tuition itemized deduction",
    )
    cite = embedded(
        "8 Mark an X in this box only if you elect to claim the college tuition itemized deduction"
    )
    if not elected:
        return no_value(evidence=[cite])
    return value(True, evidence=[cite])
