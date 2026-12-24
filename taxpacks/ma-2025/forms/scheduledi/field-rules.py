@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_1",
    type="text",
    mode="copied",
)
def schedule_di_taxpayer_ssn(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Taxpayer's Social Security number",
    )
    return value(ssn, evidence=[embedded("SOCIAL SECURITY NUMBER")])

@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_2",
    type="text",
    mode="user_entry",
)
def schedule_di_dependent_first_name_1(context):
    val = fact(
        context,
        "dependent_first_name.dependent_1",
        type="text",
        label="Dependent 1 first name",
    )
    return value(val, evidence=[embedded("1. FIRST NAME")])


@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_3",
    type="text",
    mode="user_entry",
)
def schedule_di_dependent_middle_initial_1(context):
    val = fact(
        context,
        "dependent_middle_initial.dependent_1",
        type="text",
        label="Dependent 1 middle initial",
    )
    return value(val, evidence=[embedded("M.I.")])


@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_4",
    type="text",
    mode="user_entry",
)
def schedule_di_dependent_last_name_1(context):
    val = fact(
        context,
        "dependent_last_name.dependent_1",
        type="text",
        label="Dependent 1 last name",
    )
    return value(val, evidence=[embedded("LAST NAME")])


@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_5",
    type="text",
    mode="user_entry",
)
def schedule_di_dependent_ssn_1(context):
    val = fact(
        context,
        "dependent_ssn.dependent_1",
        type="text",
        label="Dependent 1 Social Security number",
    )
    return value(val, evidence=[embedded("1. SOCIAL SECURITY NUMBER")])


@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_6",
    type="text",
    mode="user_entry",
)
def schedule_di_dependent_relationship_1(context):
    val = fact(
        context,
        "dependent_relationship.dependent_1",
        type="text",
        label="Dependent 1 relationship to taxpayer",
    )
    return value(val, evidence=[embedded("RELATIONSHIP TO TAXPAYER")])


@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_7",
    type="boolean",
    mode="user_entry",
)
def schedule_di_dependent_qualifying_child_eic_1(context):
    val = fact(
        context,
        "dependent_qualifying_child_eic.dependent_1",
        type="boolean",
        label="Dependent 1 is a qualifying child for Earned Income Credit",
    )
    return value(
        val,
        evidence=[
            embedded("IS DEPENDENT A QUALIFYING CHILD FOR EARNED INCOME CREDIT? Yes")
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_8",
    type="boolean",
    mode="user_entry",
)
def schedule_di_dependent_disabled_1(context):
    val = fact(
        context,
        "dependent_disabled.dependent_1",
        type="boolean",
        label="Dependent 1 is disabled",
    )
    return value(val, evidence=[embedded("IS DEPENDENT DISABLED Yes")])


@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_9",
    type="date",
    mode="user_entry",
)
def schedule_di_dependent_date_of_birth_1(context):
    val = fact(
        context,
        "dependent_date_of_birth.dependent_1",
        type="date",
        label="Dependent 1 date of birth",
    )
    return value(val, evidence=[embedded("DATE OF BIRTH")])

@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_10",
    type="text",
    mode="user_entry",
)
def schedule_di_dependent_first_name_2(context):
    val = fact(
        context,
        "dependent_first_name.dependent_2",
        type="text",
        label="Dependent 2 first name",
    )
    return value(val, evidence=[embedded("2. FIRST NAME")])


@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_11",
    type="text",
    mode="user_entry",
)
def schedule_di_dependent_middle_initial_2(context):
    val = fact(
        context,
        "dependent_middle_initial.dependent_2",
        type="text",
        label="Dependent 2 middle initial",
    )
    return value(val, evidence=[embedded("M.I.")])


@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_12",
    type="text",
    mode="user_entry",
)
def schedule_di_dependent_last_name_2(context):
    val = fact(
        context,
        "dependent_last_name.dependent_2",
        type="text",
        label="Dependent 2 last name",
    )
    return value(val, evidence=[embedded("LAST NAME")])


@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_13",
    type="text",
    mode="user_entry",
)
def schedule_di_dependent_ssn_2(context):
    val = fact(
        context,
        "dependent_ssn.dependent_2",
        type="text",
        label="Dependent 2 Social Security number",
    )
    return value(val, evidence=[embedded("2. SOCIAL SECURITY NUMBER")])


@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_14",
    type="text",
    mode="user_entry",
)
def schedule_di_dependent_relationship_2(context):
    val = fact(
        context,
        "dependent_relationship.dependent_2",
        type="text",
        label="Dependent 2 relationship to taxpayer",
    )
    return value(val, evidence=[embedded("RELATIONSHIP TO TAXPAYER")])


@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_15",
    type="boolean",
    mode="user_entry",
)
def schedule_di_dependent_qualifying_child_eic_2(context):
    val = fact(
        context,
        "dependent_qualifying_child_eic.dependent_2",
        type="boolean",
        label="Dependent 2 is a qualifying child for Earned Income Credit",
    )
    return value(
        val,
        evidence=[
            embedded("IS DEPENDENT A QUALIFYING CHILD FOR EARNED INCOME CREDIT? Yes")
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_16",
    type="boolean",
    mode="user_entry",
)
def schedule_di_dependent_disabled_2(context):
    val = fact(
        context,
        "dependent_disabled.dependent_2",
        type="boolean",
        label="Dependent 2 is disabled",
    )
    return value(val, evidence=[embedded("IS DEPENDENT DISABLED Yes")])


@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_17",
    type="date",
    mode="user_entry",
)
def schedule_di_dependent_date_of_birth_2(context):
    val = fact(
        context,
        "dependent_date_of_birth.dependent_2",
        type="date",
        label="Dependent 2 date of birth",
    )
    return value(val, evidence=[embedded("DATE OF BIRTH")])

@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_18",
    type="text",
    mode="user_entry",
)
def schedule_di_dependent_first_name_3(context):
    val = fact(
        context,
        "dependent_first_name.dependent_3",
        type="text",
        label="Dependent 3 first name",
    )
    return value(val, evidence=[embedded("3. FIRST NAME")])


@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_19",
    type="text",
    mode="user_entry",
)
def schedule_di_dependent_middle_initial_3(context):
    val = fact(
        context,
        "dependent_middle_initial.dependent_3",
        type="text",
        label="Dependent 3 middle initial",
    )
    return value(val, evidence=[embedded("M.I.")])


@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_20",
    type="text",
    mode="user_entry",
)
def schedule_di_dependent_last_name_3(context):
    val = fact(
        context,
        "dependent_last_name.dependent_3",
        type="text",
        label="Dependent 3 last name",
    )
    return value(val, evidence=[embedded("LAST NAME")])


@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_21",
    type="text",
    mode="user_entry",
)
def schedule_di_dependent_ssn_3(context):
    val = fact(
        context,
        "dependent_ssn.dependent_3",
        type="text",
        label="Dependent 3 Social Security number",
    )
    return value(val, evidence=[embedded("3. SOCIAL SECURITY NUMBER")])


@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_22",
    type="text",
    mode="user_entry",
)
def schedule_di_dependent_relationship_3(context):
    val = fact(
        context,
        "dependent_relationship.dependent_3",
        type="text",
        label="Dependent 3 relationship to taxpayer",
    )
    return value(val, evidence=[embedded("RELATIONSHIP TO TAXPAYER")])


@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_23",
    type="boolean",
    mode="user_entry",
)
def schedule_di_dependent_qualifying_child_eic_3(context):
    val = fact(
        context,
        "dependent_qualifying_child_eic.dependent_3",
        type="boolean",
        label="Dependent 3 is a qualifying child for Earned Income Credit",
    )
    return value(
        val,
        evidence=[
            embedded("IS DEPENDENT A QUALIFYING CHILD FOR EARNED INCOME CREDIT? Yes")
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_24",
    type="boolean",
    mode="user_entry",
)
def schedule_di_dependent_disabled_3(context):
    val = fact(
        context,
        "dependent_disabled.dependent_3",
        type="boolean",
        label="Dependent 3 is disabled",
    )
    return value(val, evidence=[embedded("IS DEPENDENT DISABLED Yes")])


@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_25",
    type="date",
    mode="user_entry",
)
def schedule_di_dependent_date_of_birth_3(context):
    val = fact(
        context,
        "dependent_date_of_birth.dependent_3",
        type="date",
        label="Dependent 3 date of birth",
    )
    return value(val, evidence=[embedded("DATE OF BIRTH")])

@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_26",
    type="text",
    mode="user_entry",
)
def schedule_di_dependent_first_name_4(context):
    val = fact(
        context,
        "dependent_first_name.dependent_4",
        type="text",
        label="Dependent 4 first name",
    )
    return value(val, evidence=[embedded("4. FIRST NAME")])


@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_27",
    type="text",
    mode="user_entry",
)
def schedule_di_dependent_middle_initial_4(context):
    val = fact(
        context,
        "dependent_middle_initial.dependent_4",
        type="text",
        label="Dependent 4 middle initial",
    )
    return value(val, evidence=[embedded("M.I.")])


@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_28",
    type="text",
    mode="user_entry",
)
def schedule_di_dependent_last_name_4(context):
    val = fact(
        context,
        "dependent_last_name.dependent_4",
        type="text",
        label="Dependent 4 last name",
    )
    return value(val, evidence=[embedded("LAST NAME")])


@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_29",
    type="text",
    mode="user_entry",
)
def schedule_di_dependent_ssn_4(context):
    val = fact(
        context,
        "dependent_ssn.dependent_4",
        type="text",
        label="Dependent 4 Social Security number",
    )
    return value(val, evidence=[embedded("4. SOCIAL SECURITY NUMBER")])


@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_30",
    type="text",
    mode="user_entry",
)
def schedule_di_dependent_relationship_4(context):
    val = fact(
        context,
        "dependent_relationship.dependent_4",
        type="text",
        label="Dependent 4 relationship to taxpayer",
    )
    return value(val, evidence=[embedded("RELATIONSHIP TO TAXPAYER")])


@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_31",
    type="boolean",
    mode="user_entry",
)
def schedule_di_dependent_qualifying_child_eic_4(context):
    val = fact(
        context,
        "dependent_qualifying_child_eic.dependent_4",
        type="boolean",
        label="Dependent 4 is a qualifying child for Earned Income Credit",
    )
    return value(
        val,
        evidence=[
            embedded("IS DEPENDENT A QUALIFYING CHILD FOR EARNED INCOME CREDIT? Yes")
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_32",
    type="boolean",
    mode="user_entry",
)
def schedule_di_dependent_disabled_4(context):
    val = fact(
        context,
        "dependent_disabled.dependent_4",
        type="boolean",
        label="Dependent 4 is disabled",
    )
    return value(val, evidence=[embedded("IS DEPENDENT DISABLED Yes")])


@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_33",
    type="date",
    mode="user_entry",
)
def schedule_di_dependent_date_of_birth_4(context):
    val = fact(
        context,
        "dependent_date_of_birth.dependent_4",
        type="date",
        label="Dependent 4 date of birth",
    )
    return value(val, evidence=[embedded("DATE OF BIRTH")])

@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_34",
    type="text",
    mode="user_entry",
)
def schedule_di_dependent_first_name_5(context):
    val = fact(
        context,
        "dependent_first_name.dependent_5",
        type="text",
        label="Dependent 5 first name",
    )
    return value(val, evidence=[embedded("5. FIRST NAME")])


@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_35",
    type="text",
    mode="user_entry",
)
def schedule_di_dependent_middle_initial_5(context):
    val = fact(
        context,
        "dependent_middle_initial.dependent_5",
        type="text",
        label="Dependent 5 middle initial",
    )
    return value(val, evidence=[embedded("M.I.")])


@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_36",
    type="text",
    mode="user_entry",
)
def schedule_di_dependent_last_name_5(context):
    val = fact(
        context,
        "dependent_last_name.dependent_5",
        type="text",
        label="Dependent 5 last name",
    )
    return value(val, evidence=[embedded("LAST NAME")])


@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_37",
    type="text",
    mode="user_entry",
)
def schedule_di_dependent_ssn_5(context):
    val = fact(
        context,
        "dependent_ssn.dependent_5",
        type="text",
        label="Dependent 5 Social Security number",
    )
    return value(val, evidence=[embedded("5. SOCIAL SECURITY NUMBER")])


@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_38",
    type="text",
    mode="user_entry",
)
def schedule_di_dependent_relationship_5(context):
    val = fact(
        context,
        "dependent_relationship.dependent_5",
        type="text",
        label="Dependent 5 relationship to taxpayer",
    )
    return value(val, evidence=[embedded("RELATIONSHIP TO TAXPAYER")])


@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_39",
    type="boolean",
    mode="user_entry",
)
def schedule_di_dependent_qualifying_child_eic_5(context):
    val = fact(
        context,
        "dependent_qualifying_child_eic.dependent_5",
        type="boolean",
        label="Dependent 5 is a qualifying child for Earned Income Credit",
    )
    return value(
        val,
        evidence=[
            embedded("IS DEPENDENT A QUALIFYING CHILD FOR EARNED INCOME CREDIT? Yes")
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_40",
    type="boolean",
    mode="user_entry",
)
def schedule_di_dependent_disabled_5(context):
    val = fact(
        context,
        "dependent_disabled.dependent_5",
        type="boolean",
        label="Dependent 5 is disabled",
    )
    return value(val, evidence=[embedded("IS DEPENDENT DISABLED Yes")])


@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_41",
    type="date",
    mode="user_entry",
)
def schedule_di_dependent_date_of_birth_5(context):
    val = fact(
        context,
        "dependent_date_of_birth.dependent_5",
        type="date",
        label="Dependent 5 date of birth",
    )
    return value(val, evidence=[embedded("DATE OF BIRTH")])

@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_42",
    type="text",
    mode="user_entry",
)
def schedule_di_dependent_first_name_6(context):
    val = fact(
        context,
        "dependent_first_name.dependent_6",
        type="text",
        label="Dependent 6 first name",
    )
    return value(val, evidence=[embedded("6. FIRST NAME")])


@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_43",
    type="text",
    mode="user_entry",
)
def schedule_di_dependent_middle_initial_6(context):
    val = fact(
        context,
        "dependent_middle_initial.dependent_6",
        type="text",
        label="Dependent 6 middle initial",
    )
    return value(val, evidence=[embedded("M.I.")])


@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_44",
    type="text",
    mode="user_entry",
)
def schedule_di_dependent_last_name_6(context):
    val = fact(
        context,
        "dependent_last_name.dependent_6",
        type="text",
        label="Dependent 6 last name",
    )
    return value(val, evidence=[embedded("LAST NAME")])


@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_45",
    type="text",
    mode="user_entry",
)
def schedule_di_dependent_ssn_6(context):
    val = fact(
        context,
        "dependent_ssn.dependent_6",
        type="text",
        label="Dependent 6 Social Security number",
    )
    return value(val, evidence=[embedded("6. SOCIAL SECURITY NUMBER")])


@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_46",
    type="text",
    mode="user_entry",
)
def schedule_di_dependent_relationship_6(context):
    val = fact(
        context,
        "dependent_relationship.dependent_6",
        type="text",
        label="Dependent 6 relationship to taxpayer",
    )
    return value(val, evidence=[embedded("RELATIONSHIP TO TAXPAYER")])


@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_47",
    type="boolean",
    mode="user_entry",
)
def schedule_di_dependent_qualifying_child_eic_6(context):
    val = fact(
        context,
        "dependent_qualifying_child_eic.dependent_6",
        type="boolean",
        label="Dependent 6 is a qualifying child for Earned Income Credit",
    )
    return value(
        val,
        evidence=[
            embedded("IS DEPENDENT A QUALIFYING CHILD FOR EARNED INCOME CREDIT? Yes")
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_48",
    type="boolean",
    mode="user_entry",
)
def schedule_di_dependent_disabled_6(context):
    val = fact(
        context,
        "dependent_disabled.dependent_6",
        type="boolean",
        label="Dependent 6 is disabled",
    )
    return value(val, evidence=[embedded("IS DEPENDENT DISABLED Yes")])


@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_49",
    type="date",
    mode="user_entry",
)
def schedule_di_dependent_date_of_birth_6(context):
    val = fact(
        context,
        "dependent_date_of_birth.dependent_6",
        type="date",
        label="Dependent 6 date of birth",
    )
    return value(val, evidence=[embedded("DATE OF BIRTH")])

@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_50",
    type="text",
    mode="user_entry",
)
def schedule_di_dependent_first_name_7(context):
    val = fact(
        context,
        "dependent_first_name.dependent_7",
        type="text",
        label="Dependent 7 first name",
    )
    return value(val, evidence=[embedded("7. FIRST NAME")])


@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_51",
    type="text",
    mode="user_entry",
)
def schedule_di_dependent_middle_initial_7(context):
    val = fact(
        context,
        "dependent_middle_initial.dependent_7",
        type="text",
        label="Dependent 7 middle initial",
    )
    return value(val, evidence=[embedded("M.I.")])


@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_52",
    type="text",
    mode="user_entry",
)
def schedule_di_dependent_last_name_7(context):
    val = fact(
        context,
        "dependent_last_name.dependent_7",
        type="text",
        label="Dependent 7 last name",
    )
    return value(val, evidence=[embedded("LAST NAME")])


@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_53",
    type="text",
    mode="user_entry",
)
def schedule_di_dependent_ssn_7(context):
    val = fact(
        context,
        "dependent_ssn.dependent_7",
        type="text",
        label="Dependent 7 Social Security number",
    )
    return value(val, evidence=[embedded("7. SOCIAL SECURITY NUMBER")])


@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_54",
    type="text",
    mode="user_entry",
)
def schedule_di_dependent_relationship_7(context):
    val = fact(
        context,
        "dependent_relationship.dependent_7",
        type="text",
        label="Dependent 7 relationship to taxpayer",
    )
    return value(val, evidence=[embedded("RELATIONSHIP TO TAXPAYER")])


@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_55",
    type="boolean",
    mode="user_entry",
)
def schedule_di_dependent_qualifying_child_eic_7(context):
    val = fact(
        context,
        "dependent_qualifying_child_eic.dependent_7",
        type="boolean",
        label="Dependent 7 is a qualifying child for Earned Income Credit",
    )
    return value(
        val,
        evidence=[
            embedded("IS DEPENDENT A QUALIFYING CHILD FOR EARNED INCOME CREDIT? Yes")
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_56",
    type="boolean",
    mode="user_entry",
)
def schedule_di_dependent_disabled_7(context):
    val = fact(
        context,
        "dependent_disabled.dependent_7",
        type="boolean",
        label="Dependent 7 is disabled",
    )
    return value(val, evidence=[embedded("IS DEPENDENT DISABLED Yes")])


@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_57",
    type="date",
    mode="user_entry",
)
def schedule_di_dependent_date_of_birth_7(context):
    val = fact(
        context,
        "dependent_date_of_birth.dependent_7",
        type="date",
        label="Dependent 7 date of birth",
    )
    return value(val, evidence=[embedded("DATE OF BIRTH")])

@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_58",
    type="text",
    mode="user_entry",
)
def schedule_di_dependent_first_name_8(context):
    val = fact(
        context,
        "dependent_first_name.dependent_8",
        type="text",
        label="Dependent 8 first name",
    )
    return value(val, evidence=[embedded("8. FIRST NAME")])


@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_59",
    type="text",
    mode="user_entry",
)
def schedule_di_dependent_middle_initial_8(context):
    val = fact(
        context,
        "dependent_middle_initial.dependent_8",
        type="text",
        label="Dependent 8 middle initial",
    )
    return value(val, evidence=[embedded("M.I.")])


@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_60",
    type="text",
    mode="user_entry",
)
def schedule_di_dependent_last_name_8(context):
    val = fact(
        context,
        "dependent_last_name.dependent_8",
        type="text",
        label="Dependent 8 last name",
    )
    return value(val, evidence=[embedded("LAST NAME")])


@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_61",
    type="text",
    mode="user_entry",
)
def schedule_di_dependent_ssn_8(context):
    val = fact(
        context,
        "dependent_ssn.dependent_8",
        type="text",
        label="Dependent 8 Social Security number",
    )
    return value(val, evidence=[embedded("8. SOCIAL SECURITY NUMBER")])


@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_62",
    type="text",
    mode="user_entry",
)
def schedule_di_dependent_relationship_8(context):
    val = fact(
        context,
        "dependent_relationship.dependent_8",
        type="text",
        label="Dependent 8 relationship to taxpayer",
    )
    return value(val, evidence=[embedded("RELATIONSHIP TO TAXPAYER")])


@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_63",
    type="boolean",
    mode="user_entry",
)
def schedule_di_dependent_qualifying_child_eic_8(context):
    val = fact(
        context,
        "dependent_qualifying_child_eic.dependent_8",
        type="boolean",
        label="Dependent 8 is a qualifying child for Earned Income Credit",
    )
    return value(
        val,
        evidence=[
            embedded("IS DEPENDENT A QUALIFYING CHILD FOR EARNED INCOME CREDIT? Yes")
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_64",
    type="boolean",
    mode="user_entry",
)
def schedule_di_dependent_disabled_8(context):
    val = fact(
        context,
        "dependent_disabled.dependent_8",
        type="boolean",
        label="Dependent 8 is disabled",
    )
    return value(val, evidence=[embedded("IS DEPENDENT DISABLED Yes")])


@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_65",
    type="date",
    mode="user_entry",
)
def schedule_di_dependent_date_of_birth_8(context):
    val = fact(
        context,
        "dependent_date_of_birth.dependent_8",
        type="date",
        label="Dependent 8 date of birth",
    )
    return value(val, evidence=[embedded("DATE OF BIRTH")])

@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_66",
    type="text",
    mode="user_entry",
)
def schedule_di_dependent_first_name_9(context):
    val = fact(
        context,
        "dependent_first_name.dependent_9",
        type="text",
        label="Dependent 9 first name",
    )
    return value(val, evidence=[embedded("9. FIRST NAME")])


@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_67",
    type="text",
    mode="user_entry",
)
def schedule_di_dependent_middle_initial_9(context):
    val = fact(
        context,
        "dependent_middle_initial.dependent_9",
        type="text",
        label="Dependent 9 middle initial",
    )
    return value(val, evidence=[embedded("M.I.")])


@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_68",
    type="text",
    mode="user_entry",
)
def schedule_di_dependent_last_name_9(context):
    val = fact(
        context,
        "dependent_last_name.dependent_9",
        type="text",
        label="Dependent 9 last name",
    )
    return value(val, evidence=[embedded("LAST NAME")])


@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_69",
    type="text",
    mode="user_entry",
)
def schedule_di_dependent_ssn_9(context):
    val = fact(
        context,
        "dependent_ssn.dependent_9",
        type="text",
        label="Dependent 9 Social Security number",
    )
    return value(val, evidence=[embedded("9. SOCIAL SECURITY NUMBER")])


@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_70",
    type="text",
    mode="user_entry",
)
def schedule_di_dependent_relationship_9(context):
    val = fact(
        context,
        "dependent_relationship.dependent_9",
        type="text",
        label="Dependent 9 relationship to taxpayer",
    )
    return value(val, evidence=[embedded("RELATIONSHIP TO TAXPAYER")])


@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_71",
    type="boolean",
    mode="user_entry",
)
def schedule_di_dependent_qualifying_child_eic_9(context):
    val = fact(
        context,
        "dependent_qualifying_child_eic.dependent_9",
        type="boolean",
        label="Dependent 9 is a qualifying child for Earned Income Credit",
    )
    return value(
        val,
        evidence=[
            embedded("IS DEPENDENT A QUALIFYING CHILD FOR EARNED INCOME CREDIT? Yes")
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_72",
    type="boolean",
    mode="user_entry",
)
def schedule_di_dependent_disabled_9(context):
    val = fact(
        context,
        "dependent_disabled.dependent_9",
        type="boolean",
        label="Dependent 9 is disabled",
    )
    return value(val, evidence=[embedded("IS DEPENDENT DISABLED Yes")])


@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_73",
    type="date",
    mode="user_entry",
)
def schedule_di_dependent_date_of_birth_9(context):
    val = fact(
        context,
        "dependent_date_of_birth.dependent_9",
        type="date",
        label="Dependent 9 date of birth",
    )
    return value(val, evidence=[embedded("DATE OF BIRTH")])

@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_74",
    type="text",
    mode="user_entry",
)
def schedule_di_dependent_first_name_10(context):
    val = fact(
        context,
        "dependent_first_name.dependent_10",
        type="text",
        label="Dependent 10 first name",
    )
    return value(val, evidence=[embedded("10. FIRST NAME")])


@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_75",
    type="text",
    mode="user_entry",
)
def schedule_di_dependent_middle_initial_10(context):
    val = fact(
        context,
        "dependent_middle_initial.dependent_10",
        type="text",
        label="Dependent 10 middle initial",
    )
    return value(val, evidence=[embedded("M.I.")])


@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_76",
    type="text",
    mode="user_entry",
)
def schedule_di_dependent_last_name_10(context):
    val = fact(
        context,
        "dependent_last_name.dependent_10",
        type="text",
        label="Dependent 10 last name",
    )
    return value(val, evidence=[embedded("LAST NAME")])


@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_77",
    type="text",
    mode="user_entry",
)
def schedule_di_dependent_ssn_10(context):
    val = fact(
        context,
        "dependent_ssn.dependent_10",
        type="text",
        label="Dependent 10 Social Security number",
    )
    return value(val, evidence=[embedded("10. SOCIAL SECURITY NUMBER")])


@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_78",
    type="text",
    mode="user_entry",
)
def schedule_di_dependent_relationship_10(context):
    val = fact(
        context,
        "dependent_relationship.dependent_10",
        type="text",
        label="Dependent 10 relationship to taxpayer",
    )
    return value(val, evidence=[embedded("RELATIONSHIP TO TAXPAYER")])


@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_79",
    type="boolean",
    mode="user_entry",
)
def schedule_di_dependent_qualifying_child_eic_10(context):
    val = fact(
        context,
        "dependent_qualifying_child_eic.dependent_10",
        type="boolean",
        label="Dependent 10 is a qualifying child for Earned Income Credit",
    )
    return value(
        val,
        evidence=[
            embedded("IS DEPENDENT A QUALIFYING CHILD FOR EARNED INCOME CREDIT? Yes")
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_80",
    type="boolean",
    mode="user_entry",
)
def schedule_di_dependent_disabled_10(context):
    val = fact(
        context,
        "dependent_disabled.dependent_10",
        type="boolean",
        label="Dependent 10 is disabled",
    )
    return value(val, evidence=[embedded("IS DEPENDENT DISABLED Yes")])


@field_rule(
    target="ma.source_documents.2025_schedule_di.page_1.field_81",
    type="date",
    mode="user_entry",
)
def schedule_di_dependent_date_of_birth_10(context):
    val = fact(
        context,
        "dependent_date_of_birth.dependent_10",
        type="date",
        label="Dependent 10 date of birth",
    )
    return value(val, evidence=[embedded("DATE OF BIRTH")])
