@field_rule(target="federal.source_documents.f1040sei.page_1.field_1", type="text", mode="copied")
def name_shown_on_return(context):
    name = fact(context, "taxpayer_name", type="text", label="Name(s) shown on return")
    if name is None:
        return no_value(evidence=[embedded("Name(s) shown on return")])
    return value(name, evidence=[embedded("Name(s) shown on return")])


@field_rule(target="federal.source_documents.f1040sei.page_1.field_2", type="text", mode="copied")
def your_social_security_number(context):
    ssn = fact(context, "taxpayer_ssn", type="text", label="Your social security number")
    if ssn is None:
        return no_value(evidence=[embedded("Your social security number")])
    return value(ssn, evidence=[embedded("Your social security number")])


@field_rule(target="federal.source_documents.f1040sei.page_1.field_3", type="text", mode="user_entry")
def qualifying_child_1_name(context):
    name = fact(context, "qualifying_child_name.child_1", type="text", label="Child 1 1 Child’s name")
    if name is None:
        return no_value(evidence=[embedded("Child 1"), embedded("1 Child’s name")])
    return value(name, evidence=[embedded("Child 1"), embedded("1 Child’s name")])


@field_rule(target="federal.source_documents.f1040sei.page_1.field_4", type="text", mode="user_entry")
def qualifying_child_2_name(context):
    name = fact(context, "qualifying_child_name.child_2", type="text", label="Child 2 1 Child’s name")
    if name is None:
        return no_value(evidence=[embedded("Child 2"), embedded("1 Child’s name")])
    return value(name, evidence=[embedded("Child 2"), embedded("1 Child’s name")])


@field_rule(target="federal.source_documents.f1040sei.page_1.field_5", type="text", mode="user_entry")
def qualifying_child_3_name(context):
    name = fact(context, "qualifying_child_name.child_3", type="text", label="Child 3 1 Child’s name")
    if name is None:
        return no_value(evidence=[embedded("Child 3"), embedded("1 Child’s name")])
    return value(name, evidence=[embedded("Child 3"), embedded("1 Child’s name")])

@field_rule(target="federal.source_documents.f1040sei.page_1.field_6", type="text", mode="user_entry")
def qualifying_child_1_ssn(context):
    ssn = fact(context, "qualifying_child_ssn.child_1", type="text", label="Child 1 2 Child’s SSN")
    if ssn is None:
        return no_value(evidence=[embedded("Child 1"), embedded("2 Child’s SSN")])
    return value(ssn, evidence=[embedded("Child 1"), embedded("2 Child’s SSN")])


@field_rule(target="federal.source_documents.f1040sei.page_1.field_7", type="text", mode="user_entry")
def qualifying_child_2_ssn(context):
    ssn = fact(context, "qualifying_child_ssn.child_2", type="text", label="Child 2 2 Child’s SSN")
    if ssn is None:
        return no_value(evidence=[embedded("Child 2"), embedded("2 Child’s SSN")])
    return value(ssn, evidence=[embedded("Child 2"), embedded("2 Child’s SSN")])


@field_rule(target="federal.source_documents.f1040sei.page_1.field_8", type="text", mode="user_entry")
def qualifying_child_3_ssn(context):
    ssn = fact(context, "qualifying_child_ssn.child_3", type="text", label="Child 3 2 Child’s SSN")
    if ssn is None:
        return no_value(evidence=[embedded("Child 3"), embedded("2 Child’s SSN")])
    return value(ssn, evidence=[embedded("Child 3"), embedded("2 Child’s SSN")])

@field_rule(target="federal.source_documents.f1040sei.page_1.field_9", type="text", mode="calculated",
            provides="qualifying_child_birth_year_digit_1.child_1")
def qualifying_child_1_birth_year_digit_1(context):
    year = fact(context, "qualifying_child_birth_year.child_1", type="whole_number", label="Child 1 year of birth", description="Four-digit year of birth of qualifying child 1")
    if year is None:
        return no_value(evidence=[embedded("Child 1"), embedded("3 Child’s year of birth")])
    return value(digit(year, 1, 4), evidence=[embedded("Child 1"), embedded("3 Child’s year of birth")])


@field_rule(target="federal.source_documents.f1040sei.page_1.field_10", type="text", mode="calculated",
            provides="qualifying_child_birth_year_digit_2.child_1")
def qualifying_child_1_birth_year_digit_2(context):
    year = fact(context, "qualifying_child_birth_year.child_1", type="whole_number", label="Child 1 year of birth", description="Four-digit year of birth of qualifying child 1")
    if year is None:
        return no_value(evidence=[embedded("Child 1"), embedded("3 Child’s year of birth")])
    return value(digit(year, 2, 4), evidence=[embedded("Child 1"), embedded("3 Child’s year of birth")])


@field_rule(target="federal.source_documents.f1040sei.page_1.field_11", type="text", mode="calculated",
            provides="qualifying_child_birth_year_digit_3.child_1")
def qualifying_child_1_birth_year_digit_3(context):
    year = fact(context, "qualifying_child_birth_year.child_1", type="whole_number", label="Child 1 year of birth", description="Four-digit year of birth of qualifying child 1")
    if year is None:
        return no_value(evidence=[embedded("Child 1"), embedded("3 Child’s year of birth")])
    return value(digit(year, 3, 4), evidence=[embedded("Child 1"), embedded("3 Child’s year of birth")])


@field_rule(target="federal.source_documents.f1040sei.page_1.field_12", type="text", mode="calculated",
            provides="qualifying_child_birth_year_digit_4.child_1")
def qualifying_child_1_birth_year_digit_4(context):
    year = fact(context, "qualifying_child_birth_year.child_1", type="whole_number", label="Child 1 year of birth", description="Four-digit year of birth of qualifying child 1")
    if year is None:
        return no_value(evidence=[embedded("Child 1"), embedded("3 Child’s year of birth")])
    return value(digit(year, 4, 4), evidence=[embedded("Child 1"), embedded("3 Child’s year of birth")])


@field_rule(target="federal.source_documents.f1040sei.page_1.field_13", type="text", mode="calculated",
            provides="qualifying_child_birth_year_digit_1.child_2")
def qualifying_child_2_birth_year_digit_1(context):
    year = fact(context, "qualifying_child_birth_year.child_2", type="whole_number", label="Child 2 year of birth", description="Four-digit year of birth of qualifying child 2")
    if year is None:
        return no_value(evidence=[embedded("Child 2"), embedded("3 Child’s year of birth")])
    return value(digit(year, 1, 4), evidence=[embedded("Child 2"), embedded("3 Child’s year of birth")])


@field_rule(target="federal.source_documents.f1040sei.page_1.field_14", type="text", mode="calculated",
            provides="qualifying_child_birth_year_digit_2.child_2")
def qualifying_child_2_birth_year_digit_2(context):
    year = fact(context, "qualifying_child_birth_year.child_2", type="whole_number", label="Child 2 year of birth", description="Four-digit year of birth of qualifying child 2")
    if year is None:
        return no_value(evidence=[embedded("Child 2"), embedded("3 Child’s year of birth")])
    return value(digit(year, 2, 4), evidence=[embedded("Child 2"), embedded("3 Child’s year of birth")])


@field_rule(target="federal.source_documents.f1040sei.page_1.field_15", type="text", mode="calculated",
            provides="qualifying_child_birth_year_digit_3.child_2")
def qualifying_child_2_birth_year_digit_3(context):
    year = fact(context, "qualifying_child_birth_year.child_2", type="whole_number", label="Child 2 year of birth", description="Four-digit year of birth of qualifying child 2")
    if year is None:
        return no_value(evidence=[embedded("Child 2"), embedded("3 Child’s year of birth")])
    return value(digit(year, 3, 4), evidence=[embedded("Child 2"), embedded("3 Child’s year of birth")])


@field_rule(target="federal.source_documents.f1040sei.page_1.field_16", type="text", mode="calculated",
            provides="qualifying_child_birth_year_digit_4.child_2")
def qualifying_child_2_birth_year_digit_4(context):
    year = fact(context, "qualifying_child_birth_year.child_2", type="whole_number", label="Child 2 year of birth", description="Four-digit year of birth of qualifying child 2")
    if year is None:
        return no_value(evidence=[embedded("Child 2"), embedded("3 Child’s year of birth")])
    return value(digit(year, 4, 4), evidence=[embedded("Child 2"), embedded("3 Child’s year of birth")])


@field_rule(target="federal.source_documents.f1040sei.page_1.field_17", type="text", mode="calculated",
            provides="qualifying_child_birth_year_digit_1.child_3")
def qualifying_child_3_birth_year_digit_1(context):
    year = fact(context, "qualifying_child_birth_year.child_3", type="whole_number", label="Child 3 year of birth", description="Four-digit year of birth of qualifying child 3")
    if year is None:
        return no_value(evidence=[embedded("Child 3"), embedded("3 Child’s year of birth")])
    return value(digit(year, 1, 4), evidence=[embedded("Child 3"), embedded("3 Child’s year of birth")])


@field_rule(target="federal.source_documents.f1040sei.page_1.field_18", type="text", mode="calculated",
            provides="qualifying_child_birth_year_digit_2.child_3")
def qualifying_child_3_birth_year_digit_2(context):
    year = fact(context, "qualifying_child_birth_year.child_3", type="whole_number", label="Child 3 year of birth", description="Four-digit year of birth of qualifying child 3")
    if year is None:
        return no_value(evidence=[embedded("Child 3"), embedded("3 Child’s year of birth")])
    return value(digit(year, 2, 4), evidence=[embedded("Child 3"), embedded("3 Child’s year of birth")])


@field_rule(target="federal.source_documents.f1040sei.page_1.field_19", type="text", mode="calculated",
            provides="qualifying_child_birth_year_digit_3.child_3")
def qualifying_child_3_birth_year_digit_3(context):
    year = fact(context, "qualifying_child_birth_year.child_3", type="whole_number", label="Child 3 year of birth", description="Four-digit year of birth of qualifying child 3")
    if year is None:
        return no_value(evidence=[embedded("Child 3"), embedded("3 Child’s year of birth")])
    return value(digit(year, 3, 4), evidence=[embedded("Child 3"), embedded("3 Child’s year of birth")])


@field_rule(target="federal.source_documents.f1040sei.page_1.field_20", type="text", mode="calculated",
            provides="qualifying_child_birth_year_digit_4.child_3")
def qualifying_child_3_birth_year_digit_4(context):
    year = fact(context, "qualifying_child_birth_year.child_3", type="whole_number", label="Child 3 year of birth", description="Four-digit year of birth of qualifying child 3")
    if year is None:
        return no_value(evidence=[embedded("Child 3"), embedded("3 Child’s year of birth")])
    return value(digit(year, 4, 4), evidence=[embedded("Child 3"), embedded("3 Child’s year of birth")])

@field_rule(target="federal.source_documents.f1040sei.page_1.field_21", type="choice", mode="choice")
def child_1_line_4a_student_yes(context):
    q = embedded("4a Was the child under age 24 at the end of")
    skip = embedded("3 Child’s year of birth")
    name = field(context, "federal.source_documents.f1040sei.page_1.field_3", type="text")
    if name is None:
        return no_value(evidence=[q])
    year = fact(context, "qualifying_child_birth_year.child_1", type="whole_number", label="Child 1 year of birth", description="Four-digit year in which qualifying child 1 was born")
    if year is not None and year > 2006:
        younger = fact(context, "qualifying_child_younger_than_taxpayer_or_spouse.child_1", type="boolean", label="Is child 1 younger than you (or your spouse, if filing jointly)?")
        if younger:
            return no_value(evidence=[q, skip])
    ans = choice(context, "qualifying_child_student_under_24_and_younger.child_1", label="Child 1: Was the child under age 24 at the end of 2025, a student, and younger than you (or your spouse if filing jointly)?", options={"yes": "Yes", "no": "No"})
    if ans != "yes":
        return no_value(evidence=[q])
    return value("yes", evidence=[q, embedded("Yes.")])


@field_rule(target="federal.source_documents.f1040sei.page_1.field_22", type="choice", mode="choice")
def child_1_line_4a_student_no(context):
    q = embedded("4a Was the child under age 24 at the end of")
    skip = embedded("3 Child’s year of birth")
    name = field(context, "federal.source_documents.f1040sei.page_1.field_3", type="text")
    if name is None:
        return no_value(evidence=[q])
    year = fact(context, "qualifying_child_birth_year.child_1", type="whole_number", label="Child 1 year of birth", description="Four-digit year in which qualifying child 1 was born")
    if year is not None and year > 2006:
        younger = fact(context, "qualifying_child_younger_than_taxpayer_or_spouse.child_1", type="boolean", label="Is child 1 younger than you (or your spouse, if filing jointly)?")
        if younger:
            return no_value(evidence=[q, skip])
    ans = choice(context, "qualifying_child_student_under_24_and_younger.child_1", label="Child 1: Was the child under age 24 at the end of 2025, a student, and younger than you (or your spouse if filing jointly)?", options={"yes": "Yes", "no": "No"})
    if ans != "no":
        return no_value(evidence=[q])
    return value("no", evidence=[q, embedded("No.")])


@field_rule(target="federal.source_documents.f1040sei.page_1.field_23", type="choice", mode="choice")
def child_2_line_4a_student_yes(context):
    q = embedded("4a Was the child under age 24 at the end of")
    skip = embedded("3 Child’s year of birth")
    name = field(context, "federal.source_documents.f1040sei.page_1.field_4", type="text")
    if name is None:
        return no_value(evidence=[q])
    year = fact(context, "qualifying_child_birth_year.child_2", type="whole_number", label="Child 2 year of birth", description="Four-digit year in which qualifying child 2 was born")
    if year is not None and year > 2006:
        younger = fact(context, "qualifying_child_younger_than_taxpayer_or_spouse.child_2", type="boolean", label="Is child 2 younger than you (or your spouse, if filing jointly)?")
        if younger:
            return no_value(evidence=[q, skip])
    ans = choice(context, "qualifying_child_student_under_24_and_younger.child_2", label="Child 2: Was the child under age 24 at the end of 2025, a student, and younger than you (or your spouse if filing jointly)?", options={"yes": "Yes", "no": "No"})
    if ans != "yes":
        return no_value(evidence=[q])
    return value("yes", evidence=[q, embedded("Yes.")])


@field_rule(target="federal.source_documents.f1040sei.page_1.field_24", type="choice", mode="choice")
def child_2_line_4a_student_no(context):
    q = embedded("4a Was the child under age 24 at the end of")
    skip = embedded("3 Child’s year of birth")
    name = field(context, "federal.source_documents.f1040sei.page_1.field_4", type="text")
    if name is None:
        return no_value(evidence=[q])
    year = fact(context, "qualifying_child_birth_year.child_2", type="whole_number", label="Child 2 year of birth", description="Four-digit year in which qualifying child 2 was born")
    if year is not None and year > 2006:
        younger = fact(context, "qualifying_child_younger_than_taxpayer_or_spouse.child_2", type="boolean", label="Is child 2 younger than you (or your spouse, if filing jointly)?")
        if younger:
            return no_value(evidence=[q, skip])
    ans = choice(context, "qualifying_child_student_under_24_and_younger.child_2", label="Child 2: Was the child under age 24 at the end of 2025, a student, and younger than you (or your spouse if filing jointly)?", options={"yes": "Yes", "no": "No"})
    if ans != "no":
        return no_value(evidence=[q])
    return value("no", evidence=[q, embedded("No.")])


@field_rule(target="federal.source_documents.f1040sei.page_1.field_25", type="choice", mode="choice")
def child_3_line_4a_student_yes(context):
    q = embedded("4a Was the child under age 24 at the end of")
    skip = embedded("3 Child’s year of birth")
    name = field(context, "federal.source_documents.f1040sei.page_1.field_5", type="text")
    if name is None:
        return no_value(evidence=[q])
    year = fact(context, "qualifying_child_birth_year.child_3", type="whole_number", label="Child 3 year of birth", description="Four-digit year in which qualifying child 3 was born")
    if year is not None and year > 2006:
        younger = fact(context, "qualifying_child_younger_than_taxpayer_or_spouse.child_3", type="boolean", label="Is child 3 younger than you (or your spouse, if filing jointly)?")
        if younger:
            return no_value(evidence=[q, skip])
    ans = choice(context, "qualifying_child_student_under_24_and_younger.child_3", label="Child 3: Was the child under age 24 at the end of 2025, a student, and younger than you (or your spouse if filing jointly)?", options={"yes": "Yes", "no": "No"})
    if ans != "yes":
        return no_value(evidence=[q])
    return value("yes", evidence=[q, embedded("Yes.")])


@field_rule(target="federal.source_documents.f1040sei.page_1.field_26", type="choice", mode="choice")
def child_3_line_4a_student_no(context):
    q = embedded("4a Was the child under age 24 at the end of")
    skip = embedded("3 Child’s year of birth")
    name = field(context, "federal.source_documents.f1040sei.page_1.field_5", type="text")
    if name is None:
        return no_value(evidence=[q])
    year = fact(context, "qualifying_child_birth_year.child_3", type="whole_number", label="Child 3 year of birth", description="Four-digit year in which qualifying child 3 was born")
    if year is not None and year > 2006:
        younger = fact(context, "qualifying_child_younger_than_taxpayer_or_spouse.child_3", type="boolean", label="Is child 3 younger than you (or your spouse, if filing jointly)?")
        if younger:
            return no_value(evidence=[q, skip])
    ans = choice(context, "qualifying_child_student_under_24_and_younger.child_3", label="Child 3: Was the child under age 24 at the end of 2025, a student, and younger than you (or your spouse if filing jointly)?", options={"yes": "Yes", "no": "No"})
    if ans != "no":
        return no_value(evidence=[q])
    return value("no", evidence=[q, embedded("No.")])


@field_rule(target="federal.source_documents.f1040sei.page_1.field_27", type="choice", mode="choice")
def child_1_line_4b_disabled_yes(context):
    q = embedded("b Was the child permanently and totally")
    go4b = embedded("Go to line 4b.")
    skip = embedded("3 Child’s year of birth")
    name = field(context, "federal.source_documents.f1040sei.page_1.field_3", type="text")
    if name is None:
        return no_value(evidence=[q])
    year = fact(context, "qualifying_child_birth_year.child_1", type="whole_number", label="Child 1 year of birth", description="Four-digit year in which qualifying child 1 was born")
    if year is not None and year > 2006:
        younger = fact(context, "qualifying_child_younger_than_taxpayer_or_spouse.child_1", type="boolean", label="Is child 1 younger than you (or your spouse, if filing jointly)?")
        if younger:
            return no_value(evidence=[q, skip])
    a4 = choice(context, "qualifying_child_student_under_24_and_younger.child_1", label="Child 1: Was the child under age 24 at the end of 2025, a student, and younger than you (or your spouse if filing jointly)?", options={"yes": "Yes", "no": "No"})
    if a4 != "no":
        return no_value(evidence=[q, go4b])
    ans = choice(context, "qualifying_child_permanently_and_totally_disabled.child_1", label="Child 1: Was the child permanently and totally disabled during any part of 2025?", options={"yes": "Yes", "no": "No"})
    if ans != "yes":
        return no_value(evidence=[q])
    return value("yes", evidence=[q, go4b, embedded("Yes.")])


@field_rule(target="federal.source_documents.f1040sei.page_1.field_28", type="choice", mode="choice")
def child_1_line_4b_disabled_no(context):
    q = embedded("b Was the child permanently and totally")
    go4b = embedded("Go to line 4b.")
    skip = embedded("3 Child’s year of birth")
    name = field(context, "federal.source_documents.f1040sei.page_1.field_3", type="text")
    if name is None:
        return no_value(evidence=[q])
    year = fact(context, "qualifying_child_birth_year.child_1", type="whole_number", label="Child 1 year of birth", description="Four-digit year in which qualifying child 1 was born")
    if year is not None and year > 2006:
        younger = fact(context, "qualifying_child_younger_than_taxpayer_or_spouse.child_1", type="boolean", label="Is child 1 younger than you (or your spouse, if filing jointly)?")
        if younger:
            return no_value(evidence=[q, skip])
    a4 = choice(context, "qualifying_child_student_under_24_and_younger.child_1", label="Child 1: Was the child under age 24 at the end of 2025, a student, and younger than you (or your spouse if filing jointly)?", options={"yes": "Yes", "no": "No"})
    if a4 != "no":
        return no_value(evidence=[q, go4b])
    ans = choice(context, "qualifying_child_permanently_and_totally_disabled.child_1", label="Child 1: Was the child permanently and totally disabled during any part of 2025?", options={"yes": "Yes", "no": "No"})
    if ans != "no":
        return no_value(evidence=[q])
    return value("no", evidence=[q, go4b, embedded("No.")])


@field_rule(target="federal.source_documents.f1040sei.page_1.field_29", type="choice", mode="choice")
def child_2_line_4b_disabled_yes(context):
    q = embedded("b Was the child permanently and totally")
    go4b = embedded("Go to line 4b.")
    skip = embedded("3 Child’s year of birth")
    name = field(context, "federal.source_documents.f1040sei.page_1.field_4", type="text")
    if name is None:
        return no_value(evidence=[q])
    year = fact(context, "qualifying_child_birth_year.child_2", type="whole_number", label="Child 2 year of birth", description="Four-digit year in which qualifying child 2 was born")
    if year is not None and year > 2006:
        younger = fact(context, "qualifying_child_younger_than_taxpayer_or_spouse.child_2", type="boolean", label="Is child 2 younger than you (or your spouse, if filing jointly)?")
        if younger:
            return no_value(evidence=[q, skip])
    a4 = choice(context, "qualifying_child_student_under_24_and_younger.child_2", label="Child 2: Was the child under age 24 at the end of 2025, a student, and younger than you (or your spouse if filing jointly)?", options={"yes": "Yes", "no": "No"})
    if a4 != "no":
        return no_value(evidence=[q, go4b])
    ans = choice(context, "qualifying_child_permanently_and_totally_disabled.child_2", label="Child 2: Was the child permanently and totally disabled during any part of 2025?", options={"yes": "Yes", "no": "No"})
    if ans != "yes":
        return no_value(evidence=[q])
    return value("yes", evidence=[q, go4b, embedded("Yes.")])


@field_rule(target="federal.source_documents.f1040sei.page_1.field_30", type="choice", mode="choice")
def child_2_line_4b_disabled_no(context):
    q = embedded("b Was the child permanently and totally")
    go4b = embedded("Go to line 4b.")
    skip = embedded("3 Child’s year of birth")
    name = field(context, "federal.source_documents.f1040sei.page_1.field_4", type="text")
    if name is None:
        return no_value(evidence=[q])
    year = fact(context, "qualifying_child_birth_year.child_2", type="whole_number", label="Child 2 year of birth", description="Four-digit year in which qualifying child 2 was born")
    if year is not None and year > 2006:
        younger = fact(context, "qualifying_child_younger_than_taxpayer_or_spouse.child_2", type="boolean", label="Is child 2 younger than you (or your spouse, if filing jointly)?")
        if younger:
            return no_value(evidence=[q, skip])
    a4 = choice(context, "qualifying_child_student_under_24_and_younger.child_2", label="Child 2: Was the child under age 24 at the end of 2025, a student, and younger than you (or your spouse if filing jointly)?", options={"yes": "Yes", "no": "No"})
    if a4 != "no":
        return no_value(evidence=[q, go4b])
    ans = choice(context, "qualifying_child_permanently_and_totally_disabled.child_2", label="Child 2: Was the child permanently and totally disabled during any part of 2025?", options={"yes": "Yes", "no": "No"})
    if ans != "no":
        return no_value(evidence=[q])
    return value("no", evidence=[q, go4b, embedded("No.")])


@field_rule(target="federal.source_documents.f1040sei.page_1.field_31", type="choice", mode="choice")
def child_3_line_4b_disabled_yes(context):
    q = embedded("b Was the child permanently and totally")
    go4b = embedded("Go to line 4b.")
    skip = embedded("3 Child’s year of birth")
    name = field(context, "federal.source_documents.f1040sei.page_1.field_5", type="text")
    if name is None:
        return no_value(evidence=[q])
    year = fact(context, "qualifying_child_birth_year.child_3", type="whole_number", label="Child 3 year of birth", description="Four-digit year in which qualifying child 3 was born")
    if year is not None and year > 2006:
        younger = fact(context, "qualifying_child_younger_than_taxpayer_or_spouse.child_3", type="boolean", label="Is child 3 younger than you (or your spouse, if filing jointly)?")
        if younger:
            return no_value(evidence=[q, skip])
    a4 = choice(context, "qualifying_child_student_under_24_and_younger.child_3", label="Child 3: Was the child under age 24 at the end of 2025, a student, and younger than you (or your spouse if filing jointly)?", options={"yes": "Yes", "no": "No"})
    if a4 != "no":
        return no_value(evidence=[q, go4b])
    ans = choice(context, "qualifying_child_permanently_and_totally_disabled.child_3", label="Child 3: Was the child permanently and totally disabled during any part of 2025?", options={"yes": "Yes", "no": "No"})
    if ans != "yes":
        return no_value(evidence=[q])
    return value("yes", evidence=[q, go4b, embedded("Yes.")])


@field_rule(target="federal.source_documents.f1040sei.page_1.field_32", type="choice", mode="choice")
def child_3_line_4b_disabled_no(context):
    q = embedded("b Was the child permanently and totally")
    go4b = embedded("Go to line 4b.")
    skip = embedded("3 Child’s year of birth")
    name = field(context, "federal.source_documents.f1040sei.page_1.field_5", type="text")
    if name is None:
        return no_value(evidence=[q])
    year = fact(context, "qualifying_child_birth_year.child_3", type="whole_number", label="Child 3 year of birth", description="Four-digit year in which qualifying child 3 was born")
    if year is not None and year > 2006:
        younger = fact(context, "qualifying_child_younger_than_taxpayer_or_spouse.child_3", type="boolean", label="Is child 3 younger than you (or your spouse, if filing jointly)?")
        if younger:
            return no_value(evidence=[q, skip])
    a4 = choice(context, "qualifying_child_student_under_24_and_younger.child_3", label="Child 3: Was the child under age 24 at the end of 2025, a student, and younger than you (or your spouse if filing jointly)?", options={"yes": "Yes", "no": "No"})
    if a4 != "no":
        return no_value(evidence=[q, go4b])
    ans = choice(context, "qualifying_child_permanently_and_totally_disabled.child_3", label="Child 3: Was the child permanently and totally disabled during any part of 2025?", options={"yes": "Yes", "no": "No"})
    if ans != "no":
        return no_value(evidence=[q])
    return value("no", evidence=[q, go4b, embedded("No.")])

@field_rule(target="federal.source_documents.f1040sei.page_1.field_33", type="text", mode="user_entry")
def qualifying_child_1_relationship(context):
    relationship = fact(
        context,
        "qualifying_child_relationship.child_1",
        type="text",
        label="Child 1 5 Child’s relationship to you (for example, son, daughter, grandchild, niece, nephew, eligible foster child, etc.)",
    )
    if relationship is None:
        return no_value(evidence=[
            embedded("5 Child’s relationship to you"),
            embedded("(for example, son, daughter, grandchild,"),
            embedded("niece, nephew, eligible foster child, etc.)"),
        ])
    return value(relationship, evidence=[
        embedded("5 Child’s relationship to you"),
        embedded("(for example, son, daughter, grandchild,"),
        embedded("niece, nephew, eligible foster child, etc.)"),
    ])


@field_rule(target="federal.source_documents.f1040sei.page_1.field_34", type="text", mode="user_entry")
def qualifying_child_2_relationship(context):
    relationship = fact(
        context,
        "qualifying_child_relationship.child_2",
        type="text",
        label="Child 2 5 Child’s relationship to you (for example, son, daughter, grandchild, niece, nephew, eligible foster child, etc.)",
    )
    if relationship is None:
        return no_value(evidence=[
            embedded("5 Child’s relationship to you"),
            embedded("(for example, son, daughter, grandchild,"),
            embedded("niece, nephew, eligible foster child, etc.)"),
        ])
    return value(relationship, evidence=[
        embedded("5 Child’s relationship to you"),
        embedded("(for example, son, daughter, grandchild,"),
        embedded("niece, nephew, eligible foster child, etc.)"),
    ])


@field_rule(target="federal.source_documents.f1040sei.page_1.field_35", type="text", mode="user_entry")
def qualifying_child_3_relationship(context):
    relationship = fact(
        context,
        "qualifying_child_relationship.child_3",
        type="text",
        label="Child 3 5 Child’s relationship to you (for example, son, daughter, grandchild, niece, nephew, eligible foster child, etc.)",
    )
    if relationship is None:
        return no_value(evidence=[
            embedded("5 Child’s relationship to you"),
            embedded("(for example, son, daughter, grandchild,"),
            embedded("niece, nephew, eligible foster child, etc.)"),
        ])
    return value(relationship, evidence=[
        embedded("5 Child’s relationship to you"),
        embedded("(for example, son, daughter, grandchild,"),
        embedded("niece, nephew, eligible foster child, etc.)"),
    ])

@field_rule(target="federal.source_documents.f1040sei.page_1.field_36", type="whole_number", mode="user_entry")
def qualifying_child_1_months_lived_in_us(context):
    q = embedded("6 Number of months child lived")
    twelve_ev = embedded("2025, enter “12.”")
    seven_ev = embedded("enter “7.”")
    cap_ev = embedded("Do not enter more than 12 months.")
    name = field(context, "federal.source_documents.f1040sei.page_1.field_3", type="text")
    if name is None:
        return no_value(evidence=[q])
    born_died = fact(context, "qualifying_child_born_or_died_home_more_than_half.child_1", type="boolean", label="Child 1: Was the child born or did the child die in 2025, with your home as the child's home for more than half the time the child was alive?")
    if born_died:
        return value(whole_number(12), evidence=[q, embedded("• If the child was born or died in 2025 and"), twelve_ev])
    half_less_7 = fact(context, "qualifying_child_lived_more_than_half_year_less_than_7_months.child_1", type="boolean", label="Child 1: Did the child live with you in the U.S. for more than half of 2025 but less than 7 months?")
    if half_less_7:
        return value(whole_number(7), evidence=[q, seven_ev])
    months = fact(context, "qualifying_child_months_lived_with_taxpayer_in_us.child_1", type="whole_number", label="Child 1: Number of months child lived with you in the United States during 2025")
    if months is None:
        return no_value(evidence=[q])
    return value(min(months, whole_number(12)), evidence=[q, cap_ev])


@field_rule(target="federal.source_documents.f1040sei.page_1.field_37", type="whole_number", mode="user_entry")
def qualifying_child_2_months_lived_in_us(context):
    q = embedded("6 Number of months child lived")
    twelve_ev = embedded("2025, enter “12.”")
    seven_ev = embedded("enter “7.”")
    cap_ev = embedded("Do not enter more than 12 months.")
    name = field(context, "federal.source_documents.f1040sei.page_1.field_4", type="text")
    if name is None:
        return no_value(evidence=[q])
    born_died = fact(context, "qualifying_child_born_or_died_home_more_than_half.child_2", type="boolean", label="Child 2: Was the child born or did the child die in 2025, with your home as the child's home for more than half the time the child was alive?")
    if born_died:
        return value(whole_number(12), evidence=[q, embedded("• If the child was born or died in 2025 and"), twelve_ev])
    half_less_7 = fact(context, "qualifying_child_lived_more_than_half_year_less_than_7_months.child_2", type="boolean", label="Child 2: Did the child live with you in the U.S. for more than half of 2025 but less than 7 months?")
    if half_less_7:
        return value(whole_number(7), evidence=[q, seven_ev])
    months = fact(context, "qualifying_child_months_lived_with_taxpayer_in_us.child_2", type="whole_number", label="Child 2: Number of months child lived with you in the United States during 2025")
    if months is None:
        return no_value(evidence=[q])
    return value(min(months, whole_number(12)), evidence=[q, cap_ev])


@field_rule(target="federal.source_documents.f1040sei.page_1.field_38", type="whole_number", mode="user_entry")
def qualifying_child_3_months_lived_in_us(context):
    q = embedded("6 Number of months child lived")
    twelve_ev = embedded("2025, enter “12.”")
    seven_ev = embedded("enter “7.”")
    cap_ev = embedded("Do not enter more than 12 months.")
    name = field(context, "federal.source_documents.f1040sei.page_1.field_5", type="text")
    if name is None:
        return no_value(evidence=[q])
    born_died = fact(context, "qualifying_child_born_or_died_home_more_than_half.child_3", type="boolean", label="Child 3: Was the child born or did the child die in 2025, with your home as the child's home for more than half the time the child was alive?")
    if born_died:
        return value(whole_number(12), evidence=[q, embedded("• If the child was born or died in 2025 and"), twelve_ev])
    half_less_7 = fact(context, "qualifying_child_lived_more_than_half_year_less_than_7_months.child_3", type="boolean", label="Child 3: Did the child live with you in the U.S. for more than half of 2025 but less than 7 months?")
    if half_less_7:
        return value(whole_number(7), evidence=[q, seven_ev])
    months = fact(context, "qualifying_child_months_lived_with_taxpayer_in_us.child_3", type="whole_number", label="Child 3: Number of months child lived with you in the United States during 2025")
    if months is None:
        return no_value(evidence=[q])
    return value(min(months, whole_number(12)), evidence=[q, cap_ev])
