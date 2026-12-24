@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_1.field_1",
    type="text",
    mode="copied",
)
def taxpayer_name(context):
    name = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name(s) as shown on return",
    )
    if name is None:
        return no_value(evidence=[embedded("Name(s) as shown on return")])
    return value(name, evidence=[embedded("Name(s) as shown on return")])


@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_1.field_2",
    type="text",
    mode="copied",
)
def taxpayer_ssn(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your Social Security number",
    )
    if ssn is None:
        return no_value(evidence=[embedded("Your Social Security number")])
    return value(ssn, evidence=[embedded("Your Social Security number")])


@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_1.field_3",
    type="choice",
    mode="choice",
)
def mfs_checked_box_a_federal_form_2441_yes(context):
    selected = choice(
        context,
        "mfs_checked_box_a_federal_form_2441",
        label="MFS and checked box A on federal Form 2441",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "yes":
        return value("yes", evidence=[embedded("Yes")])
    return no_value(evidence=[embedded("Yes")])


@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_1.field_4",
    type="choice",
    mode="choice",
)
def mfs_checked_box_a_federal_form_2441_no(context):
    selected = choice(
        context,
        "mfs_checked_box_a_federal_form_2441",
        label="MFS and checked box A on federal Form 2441",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "no":
        return value("no", evidence=[embedded("No")])
    return no_value(evidence=[embedded("No")])

@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_1.field_5",
    type="text",
    mode="user_entry",
)
def care_provider_1_name(context):
    val = fact(
        context,
        "care_provider_name.care_provider_1",
        type="text",
        label="1st Care provider A – Care provider name",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded(
                    "A – Care provider name (first name, middle initial, and last name, or business name)"
                )
            ]
        )
    return value(
        val,
        evidence=[
            embedded(
                "A – Care provider name (first name, middle initial, and last name, or business name)"
            )
        ],
    )


@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_1.field_6",
    type="text",
    mode="user_entry",
)
def care_provider_1_tin(context):
    val = fact(
        context,
        "care_provider_tin.care_provider_1",
        type="text",
        label="1st Care provider C – Identifying number (SSN or EIN)",
    )
    if val is None:
        return no_value(
            evidence=[embedded("C – Identifying number (SSN or EIN)")]
        )
    return value(
        val,
        evidence=[embedded("C – Identifying number (SSN or EIN)")],
    )


@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_1.field_7",
    type="money",
    mode="user_entry",
)
def care_provider_1_amount_paid(context):
    val = fact(
        context,
        "care_provider_amount_paid.care_provider_1",
        type="money",
        label="1st Care provider D – Amount paid",
    )
    if val is None:
        return no_value(evidence=[embedded("D – Amount paid (see instr.)")])
    return value(
        val,
        evidence=[embedded("D – Amount paid (see instr.)")],
    )


@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_1.field_8",
    type="text",
    mode="user_entry",
)
def care_provider_1_street_address(context):
    val = fact(
        context,
        "care_provider_street_address.care_provider_1",
        type="text",
        label="1st Care provider B – Number and street",
    )
    if val is None:
        return no_value(evidence=[embedded("B – Number and street")])
    return value(
        val,
        evidence=[embedded("B – Number and street")],
    )


@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_1.field_9",
    type="text",
    mode="user_entry",
)
def care_provider_1_city(context):
    val = fact(
        context,
        "care_provider_city.care_provider_1",
        type="text",
        label="1st Care provider City",
    )
    if val is None:
        return no_value(evidence=[embedded("City")])
    return value(
        val,
        evidence=[embedded("City")],
    )


@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_1.field_10",
    type="text",
    mode="user_entry",
)
def care_provider_1_state(context):
    val = fact(
        context,
        "care_provider_state.care_provider_1",
        type="text",
        label="1st Care provider State",
    )
    if val is None:
        return no_value(evidence=[embedded("State")])
    return value(
        val,
        evidence=[embedded("State")],
    )


@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_1.field_11",
    type="text",
    mode="user_entry",
)
def care_provider_1_zip(context):
    val = fact(
        context,
        "care_provider_zip.care_provider_1",
        type="text",
        label="1st Care provider ZIP code",
    )
    if val is None:
        return no_value(evidence=[embedded("ZIP code")])
    return value(
        val,
        evidence=[embedded("ZIP code")],
    )


@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_1.field_12",
    type="text",
    mode="user_entry",
)
def care_provider_2_name(context):
    val = fact(
        context,
        "care_provider_name.care_provider_2",
        type="text",
        label="2nd Care provider A – Care provider name",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded(
                    "A – Care provider name (first name, middle initial, and last name, or business name)"
                )
            ]
        )
    return value(
        val,
        evidence=[
            embedded(
                "A – Care provider name (first name, middle initial, and last name, or business name)"
            )
        ],
    )


@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_1.field_13",
    type="text",
    mode="user_entry",
)
def care_provider_2_tin(context):
    val = fact(
        context,
        "care_provider_tin.care_provider_2",
        type="text",
        label="2nd Care provider C – Identifying number (SSN or EIN)",
    )
    if val is None:
        return no_value(
            evidence=[embedded("C – Identifying number (SSN or EIN)")]
        )
    return value(
        val,
        evidence=[embedded("C – Identifying number (SSN or EIN)")],
    )


@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_1.field_14",
    type="money",
    mode="user_entry",
)
def care_provider_2_amount_paid(context):
    val = fact(
        context,
        "care_provider_amount_paid.care_provider_2",
        type="money",
        label="2nd Care provider D – Amount paid",
    )
    if val is None:
        return no_value(evidence=[embedded("D – Amount paid (see instr.)")])
    return value(
        val,
        evidence=[embedded("D – Amount paid (see instr.)")],
    )


@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_1.field_15",
    type="text",
    mode="user_entry",
)
def care_provider_2_street_address(context):
    val = fact(
        context,
        "care_provider_street_address.care_provider_2",
        type="text",
        label="2nd Care provider B – Number and street",
    )
    if val is None:
        return no_value(evidence=[embedded("B – Number and street")])
    return value(
        val,
        evidence=[embedded("B – Number and street")],
    )


@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_1.field_16",
    type="text",
    mode="user_entry",
)
def care_provider_2_city(context):
    val = fact(
        context,
        "care_provider_city.care_provider_2",
        type="text",
        label="2nd Care provider City",
    )
    if val is None:
        return no_value(evidence=[embedded("City")])
    return value(
        val,
        evidence=[embedded("City")],
    )


@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_1.field_17",
    type="text",
    mode="user_entry",
)
def care_provider_2_state(context):
    val = fact(
        context,
        "care_provider_state.care_provider_2",
        type="text",
        label="2nd Care provider State",
    )
    if val is None:
        return no_value(evidence=[embedded("State")])
    return value(
        val,
        evidence=[embedded("State")],
    )


@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_1.field_18",
    type="text",
    mode="user_entry",
)
def care_provider_2_zip(context):
    val = fact(
        context,
        "care_provider_zip.care_provider_2",
        type="text",
        label="2nd Care provider ZIP code",
    )
    if val is None:
        return no_value(evidence=[embedded("ZIP code")])
    return value(
        val,
        evidence=[embedded("ZIP code")],
    )

@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_1.field_19",
    type="whole_number",
    mode="user_entry",
)
def total_qualifying_persons_count(context):
    val = fact(
        context,
        "total_qualifying_persons",
        type="whole_number",
        label="3 Total number of qualifying persons you are claiming.",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("3 Total number of qualifying persons you are claiming.")
            ]
        )
    return value(
        val,
        evidence=[
            embedded("3 Total number of qualifying persons you are claiming.")
        ],
    )


@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_1.field_20",
    type="text",
    mode="user_entry",
)
def qualifying_person_1_first_name(context):
    val = fact(
        context,
        "qualifying_person_first_name.qualifying_person_1",
        type="text",
        label="3 Qualifying person 1 A – First name",
    )
    if val is None:
        return no_value(evidence=[embedded("First\nname")])
    return value(val, evidence=[embedded("First\nname")])


@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_1.field_21",
    type="text",
    mode="user_entry",
)
def qualifying_person_1_middle_initial(context):
    val = fact(
        context,
        "qualifying_person_middle_initial.qualifying_person_1",
        type="text",
        label="3 Qualifying person 1 A – MI",
    )
    if val is None:
        return no_value(evidence=[embedded("MI")])
    return value(val, evidence=[embedded("MI")])


@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_1.field_22",
    type="text",
    mode="user_entry",
)
def qualifying_person_1_last_name(context):
    val = fact(
        context,
        "qualifying_person_last_name.qualifying_person_1",
        type="text",
        label="3 Qualifying person 1 B – Last name",
    )
    if val is None:
        return no_value(evidence=[embedded("Last\nname")])
    return value(val, evidence=[embedded("Last\nname")])


@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_1.field_23",
    type="text",
    mode="user_entry",
)
def qualifying_person_1_suffix(context):
    val = fact(
        context,
        "qualifying_person_suffix.qualifying_person_1",
        type="text",
        label="3 Qualifying person 1 B – Suffix",
    )
    if val is None:
        return no_value(evidence=[embedded("Suffix")])
    return value(val, evidence=[embedded("Suffix")])


@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_1.field_24",
    type="money",
    mode="user_entry",
)
def qualifying_person_1_qualified_expenses(context):
    val = fact(
        context,
        "qualifying_person_qualified_expenses_paid.qualifying_person_1",
        type="money",
        label="3 Qualifying person 1 C – Qualified expenses paid",
    )
    if val is None:
        return no_value(evidence=[embedded("Qualified\nexpenses paid")])
    return value(val, evidence=[embedded("Qualified\nexpenses paid")])


@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_1.field_25",
    type="boolean",
    mode="user_entry",
)
def qualifying_person_1_has_disability(context):
    val = fact(
        context,
        "qualifying_person_has_disability.qualifying_person_1",
        type="boolean",
        label="3 Qualifying person 1 D – Person with disability",
    )
    if val is None:
        return no_value(evidence=[embedded("with\ndisability\n(see instr.)")])
    return value(val, evidence=[embedded("with\ndisability\n(see instr.)")])


@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_1.field_26",
    type="text",
    mode="user_entry",
)
def qualifying_person_1_ssn(context):
    val = fact(
        context,
        "qualifying_person_ssn.qualifying_person_1",
        type="text",
        label="3 Qualifying person 1 E – Social Security number",
    )
    if val is None:
        return no_value(evidence=[embedded("Social Security")])
    return value(val, evidence=[embedded("Social Security")])


@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_1.field_27",
    type="date",
    mode="user_entry",
)
def qualifying_person_1_dob(context):
    val = fact(
        context,
        "qualifying_person_dob.qualifying_person_1",
        type="date",
        label="3 Qualifying person 1 F – Date of birth (mmddyyyy)",
    )
    if val is None:
        return no_value(evidence=[embedded("Date of birth")])
    return value(val, evidence=[embedded("Date of birth")])


@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_1.field_28",
    type="text",
    mode="user_entry",
)
def qualifying_person_2_first_name(context):
    val = fact(
        context,
        "qualifying_person_first_name.qualifying_person_2",
        type="text",
        label="3 Qualifying person 2 A – First name",
    )
    if val is None:
        return no_value(evidence=[embedded("First\nname")])
    return value(val, evidence=[embedded("First\nname")])


@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_1.field_29",
    type="text",
    mode="user_entry",
)
def qualifying_person_2_middle_initial(context):
    val = fact(
        context,
        "qualifying_person_middle_initial.qualifying_person_2",
        type="text",
        label="3 Qualifying person 2 A – MI",
    )
    if val is None:
        return no_value(evidence=[embedded("MI")])
    return value(val, evidence=[embedded("MI")])


@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_1.field_30",
    type="text",
    mode="user_entry",
)
def qualifying_person_2_last_name(context):
    val = fact(
        context,
        "qualifying_person_last_name.qualifying_person_2",
        type="text",
        label="3 Qualifying person 2 B – Last name",
    )
    if val is None:
        return no_value(evidence=[embedded("Last\nname")])
    return value(val, evidence=[embedded("Last\nname")])


@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_1.field_31",
    type="text",
    mode="user_entry",
)
def qualifying_person_2_suffix(context):
    val = fact(
        context,
        "qualifying_person_suffix.qualifying_person_2",
        type="text",
        label="3 Qualifying person 2 B – Suffix",
    )
    if val is None:
        return no_value(evidence=[embedded("Suffix")])
    return value(val, evidence=[embedded("Suffix")])


@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_1.field_32",
    type="money",
    mode="user_entry",
)
def qualifying_person_2_qualified_expenses(context):
    val = fact(
        context,
        "qualifying_person_qualified_expenses_paid.qualifying_person_2",
        type="money",
        label="3 Qualifying person 2 C – Qualified expenses paid",
    )
    if val is None:
        return no_value(evidence=[embedded("Qualified\nexpenses paid")])
    return value(val, evidence=[embedded("Qualified\nexpenses paid")])


@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_1.field_33",
    type="boolean",
    mode="user_entry",
)
def qualifying_person_2_has_disability(context):
    val = fact(
        context,
        "qualifying_person_has_disability.qualifying_person_2",
        type="boolean",
        label="3 Qualifying person 2 D – Person with disability",
    )
    if val is None:
        return no_value(evidence=[embedded("with\ndisability\n(see instr.)")])
    return value(val, evidence=[embedded("with\ndisability\n(see instr.)")])

@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_1.field_34",
    type="text",
    mode="user_entry",
)
def qualifying_person_2_ssn(context):
    val = fact(
        context,
        "qualifying_person_ssn.qualifying_person_2",
        type="text",
        label="3 Qualifying person 2 E – Social Security number",
    )
    if val is None:
        return no_value(evidence=[embedded("Social Security")])
    return value(val, evidence=[embedded("Social Security")])


@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_1.field_35",
    type="date",
    mode="user_entry",
)
def qualifying_person_2_dob(context):
    val = fact(
        context,
        "qualifying_person_dob.qualifying_person_2",
        type="date",
        label="3 Qualifying person 2 F – Date of birth (mmddyyyy)",
    )
    if val is None:
        return no_value(evidence=[embedded("Date of birth")])
    return value(val, evidence=[embedded("Date of birth")])


@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_1.field_36",
    type="text",
    mode="user_entry",
)
def qualifying_person_3_first_name(context):
    val = fact(
        context,
        "qualifying_person_first_name.qualifying_person_3",
        type="text",
        label="3 Qualifying person 3 A – First name",
    )
    if val is None:
        return no_value(evidence=[embedded("First\nname")])
    return value(val, evidence=[embedded("First\nname")])


@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_1.field_37",
    type="text",
    mode="user_entry",
)
def qualifying_person_3_middle_initial(context):
    val = fact(
        context,
        "qualifying_person_middle_initial.qualifying_person_3",
        type="text",
        label="3 Qualifying person 3 A – MI",
    )
    if val is None:
        return no_value(evidence=[embedded("MI")])
    return value(val, evidence=[embedded("MI")])


@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_1.field_38",
    type="text",
    mode="user_entry",
)
def qualifying_person_3_last_name(context):
    val = fact(
        context,
        "qualifying_person_last_name.qualifying_person_3",
        type="text",
        label="3 Qualifying person 3 B – Last name",
    )
    if val is None:
        return no_value(evidence=[embedded("Last\nname")])
    return value(val, evidence=[embedded("Last\nname")])


@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_1.field_39",
    type="text",
    mode="user_entry",
)
def qualifying_person_3_suffix(context):
    val = fact(
        context,
        "qualifying_person_suffix.qualifying_person_3",
        type="text",
        label="3 Qualifying person 3 B – Suffix",
    )
    if val is None:
        return no_value(evidence=[embedded("Suffix")])
    return value(val, evidence=[embedded("Suffix")])


@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_1.field_40",
    type="money",
    mode="user_entry",
)
def qualifying_person_3_qualified_expenses(context):
    val = fact(
        context,
        "qualifying_person_qualified_expenses_paid.qualifying_person_3",
        type="money",
        label="3 Qualifying person 3 C – Qualified expenses paid",
    )
    if val is None:
        return no_value(evidence=[embedded("Qualified\nexpenses paid")])
    return value(val, evidence=[embedded("Qualified\nexpenses paid")])


@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_1.field_41",
    type="boolean",
    mode="user_entry",
)
def qualifying_person_3_has_disability(context):
    val = fact(
        context,
        "qualifying_person_has_disability.qualifying_person_3",
        type="boolean",
        label="3 Qualifying person 3 D – Person with disability",
    )
    if val is None:
        return no_value(evidence=[embedded("with\ndisability\n(see instr.)")])
    return value(val, evidence=[embedded("with\ndisability\n(see instr.)")])


@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_1.field_42",
    type="text",
    mode="user_entry",
)
def qualifying_person_3_ssn(context):
    val = fact(
        context,
        "qualifying_person_ssn.qualifying_person_3",
        type="text",
        label="3 Qualifying person 3 E – Social Security number",
    )
    if val is None:
        return no_value(evidence=[embedded("Social Security")])
    return value(val, evidence=[embedded("Social Security")])


@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_1.field_43",
    type="date",
    mode="user_entry",
)
def qualifying_person_3_dob(context):
    val = fact(
        context,
        "qualifying_person_dob.qualifying_person_3",
        type="date",
        label="3 Qualifying person 3 F – Date of birth (mmddyyyy)",
    )
    if val is None:
        return no_value(evidence=[embedded("Date of birth")])
    return value(val, evidence=[embedded("Date of birth")])


@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_1.field_44",
    type="text",
    mode="user_entry",
)
def qualifying_person_4_first_name(context):
    val = fact(
        context,
        "qualifying_person_first_name.qualifying_person_4",
        type="text",
        label="3 Qualifying person 4 A – First name",
    )
    if val is None:
        return no_value(evidence=[embedded("First\nname")])
    return value(val, evidence=[embedded("First\nname")])


@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_1.field_45",
    type="text",
    mode="user_entry",
)
def qualifying_person_4_middle_initial(context):
    val = fact(
        context,
        "qualifying_person_middle_initial.qualifying_person_4",
        type="text",
        label="3 Qualifying person 4 A – MI",
    )
    if val is None:
        return no_value(evidence=[embedded("MI")])
    return value(val, evidence=[embedded("MI")])


@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_1.field_46",
    type="text",
    mode="user_entry",
)
def qualifying_person_4_last_name(context):
    val = fact(
        context,
        "qualifying_person_last_name.qualifying_person_4",
        type="text",
        label="3 Qualifying person 4 B – Last name",
    )
    if val is None:
        return no_value(evidence=[embedded("Last\nname")])
    return value(val, evidence=[embedded("Last\nname")])


@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_1.field_47",
    type="text",
    mode="user_entry",
)
def qualifying_person_4_suffix(context):
    val = fact(
        context,
        "qualifying_person_suffix.qualifying_person_4",
        type="text",
        label="3 Qualifying person 4 B – Suffix",
    )
    if val is None:
        return no_value(evidence=[embedded("Suffix")])
    return value(val, evidence=[embedded("Suffix")])


@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_1.field_48",
    type="money",
    mode="user_entry",
)
def qualifying_person_4_qualified_expenses(context):
    val = fact(
        context,
        "qualifying_person_qualified_expenses_paid.qualifying_person_4",
        type="money",
        label="3 Qualifying person 4 C – Qualified expenses paid",
    )
    if val is None:
        return no_value(evidence=[embedded("Qualified\nexpenses paid")])
    return value(val, evidence=[embedded("Qualified\nexpenses paid")])

@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_1.field_49",
    type="boolean",
    mode="user_entry",
)
def qualifying_person_4_has_disability(context):
    val = fact(
        context,
        "qualifying_person_has_disability.qualifying_person_4",
        type="boolean",
        label="3 Qualifying person 4 D – Person with disability",
    )
    if val is None:
        return no_value(evidence=[embedded("with\ndisability\n(see instr.)")])
    return value(val, evidence=[embedded("with\ndisability\n(see instr.)")])


@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_1.field_50",
    type="text",
    mode="user_entry",
)
def qualifying_person_4_ssn(context):
    val = fact(
        context,
        "qualifying_person_ssn.qualifying_person_4",
        type="text",
        label="3 Qualifying person 4 E – Social Security number",
    )
    if val is None:
        return no_value(evidence=[embedded("Social Security")])
    return value(val, evidence=[embedded("Social Security")])


@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_1.field_51",
    type="date",
    mode="user_entry",
)
def qualifying_person_4_dob(context):
    val = fact(
        context,
        "qualifying_person_dob.qualifying_person_4",
        type="date",
        label="3 Qualifying person 4 F – Date of birth (mmddyyyy)",
    )
    if val is None:
        return no_value(evidence=[embedded("Date of birth")])
    return value(val, evidence=[embedded("Date of birth")])


@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_1.field_52",
    type="text",
    mode="user_entry",
)
def qualifying_person_5_first_name(context):
    val = fact(
        context,
        "qualifying_person_first_name.qualifying_person_5",
        type="text",
        label="3 Qualifying person 5 A – First name",
    )
    if val is None:
        return no_value(evidence=[embedded("First\nname")])
    return value(val, evidence=[embedded("First\nname")])


@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_1.field_53",
    type="text",
    mode="user_entry",
)
def qualifying_person_5_middle_initial(context):
    val = fact(
        context,
        "qualifying_person_middle_initial.qualifying_person_5",
        type="text",
        label="3 Qualifying person 5 A – MI",
    )
    if val is None:
        return no_value(evidence=[embedded("MI")])
    return value(val, evidence=[embedded("MI")])


@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_1.field_54",
    type="text",
    mode="user_entry",
)
def qualifying_person_5_last_name(context):
    val = fact(
        context,
        "qualifying_person_last_name.qualifying_person_5",
        type="text",
        label="3 Qualifying person 5 B – Last name",
    )
    if val is None:
        return no_value(evidence=[embedded("Last\nname")])
    return value(val, evidence=[embedded("Last\nname")])


@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_1.field_55",
    type="text",
    mode="user_entry",
)
def qualifying_person_5_suffix(context):
    val = fact(
        context,
        "qualifying_person_suffix.qualifying_person_5",
        type="text",
        label="3 Qualifying person 5 B – Suffix",
    )
    if val is None:
        return no_value(evidence=[embedded("Suffix")])
    return value(val, evidence=[embedded("Suffix")])


@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_1.field_56",
    type="money",
    mode="user_entry",
)
def qualifying_person_5_qualified_expenses(context):
    val = fact(
        context,
        "qualifying_person_qualified_expenses_paid.qualifying_person_5",
        type="money",
        label="3 Qualifying person 5 C – Qualified expenses paid",
    )
    if val is None:
        return no_value(evidence=[embedded("Qualified\nexpenses paid")])
    return value(val, evidence=[embedded("Qualified\nexpenses paid")])


@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_1.field_57",
    type="boolean",
    mode="user_entry",
)
def qualifying_person_5_has_disability(context):
    val = fact(
        context,
        "qualifying_person_has_disability.qualifying_person_5",
        type="boolean",
        label="3 Qualifying person 5 D – Person with disability",
    )
    if val is None:
        return no_value(evidence=[embedded("with\ndisability\n(see instr.)")])
    return value(val, evidence=[embedded("with\ndisability\n(see instr.)")])


@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_1.field_58",
    type="text",
    mode="user_entry",
)
def qualifying_person_5_ssn(context):
    val = fact(
        context,
        "qualifying_person_ssn.qualifying_person_5",
        type="text",
        label="3 Qualifying person 5 E – Social Security number",
    )
    if val is None:
        return no_value(evidence=[embedded("Social Security")])
    return value(val, evidence=[embedded("Social Security")])


@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_1.field_59",
    type="date",
    mode="user_entry",
)
def qualifying_person_5_dob(context):
    val = fact(
        context,
        "qualifying_person_dob.qualifying_person_5",
        type="date",
        label="3 Qualifying person 5 F – Date of birth (mmddyyyy)",
    )
    if val is None:
        return no_value(evidence=[embedded("Date of birth")])
    return value(val, evidence=[embedded("Date of birth")])


@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_1.field_60",
    type="money",
    mode="calculated",
    provides="total_qualified_expenses",
)
def total_line_3_column_c_expenses(context):
    p1 = field(
        context,
        "ny.source_documents.it216_2025_fill_in.page_1.field_24",
        type="money",
        blank="zero",
    )
    p2 = field(
        context,
        "ny.source_documents.it216_2025_fill_in.page_1.field_32",
        type="money",
        blank="zero",
    )
    p3 = field(
        context,
        "ny.source_documents.it216_2025_fill_in.page_1.field_40",
        type="money",
        blank="zero",
    )
    p4 = field(
        context,
        "ny.source_documents.it216_2025_fill_in.page_1.field_48",
        type="money",
        blank="zero",
    )
    p5 = field(
        context,
        "ny.source_documents.it216_2025_fill_in.page_1.field_56",
        type="money",
        blank="zero",
    )
    extra = fact(
        context,
        "additional_sheet_qualified_expenses",
        type="money",
        label="Total qualified expenses from additional sheets",
    )
    extra_amount = extra if extra is not None else dollars(0)
    total = p1 + p2 + p3 + p4 + p5 + extra_amount
    return value(
        total,
        evidence=[
            embedded(
                "3a Total of line 3, column C amounts. Include amounts from additional sheet(s), if any\u2009............................. 3a"
            )
        ],
    )


@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_1.field_61",
    type="money",
    mode="calculated",
    provides="worksheet_1_line_16_amount",
)
def worksheet_1_line_16_amount(context):
    leave_blank_quote = instruction(
        "ny.source_documents.it216i_2025.section_0006",
        "Line 3b – Complete Worksheet 1 if you received dependent care\nbenefits from your employer. If you did not receive dependent care\nbenefits from your employer, leave line 3b blank.",
    )
    received_benefits = fact(
        context,
        "received_dependent_care_benefits",
        type="boolean",
        label="Did you receive dependent care benefits from your employer in 2025?",
    )
    ws1_1_input = fact(
        context,
        "dependent_care_benefits_received",
        type="money",
        label="Total amount of dependent care benefits received in 2025",
    )
    if not received_benefits and (ws1_1_input is None or ws1_1_input == dollars(0)):
        return no_value(evidence=[leave_blank_quote])

    cite_ws1_1 = instruction(
        "ny.source_documents.it216i_2025.section_0007",
        "1 Enter the total amount of dependent care benefits you received in 2025 ........................................... 1",
    )
    cite_ws1_2 = instruction(
        "ny.source_documents.it216i_2025.section_0007",
        "2 Enter the amount of dependent care benefits, if any, you carried over from 2024, and used in 2025\n  during the grace period ..................................................................................................................... 2",
    )
    cite_ws1_3 = instruction(
        "ny.source_documents.it216i_2025.section_0007",
        "3 Add lines 1 and 2 ................................................................................................................................... 3",
    )
    cite_ws1_4 = instruction(
        "ny.source_documents.it216i_2025.section_0007",
        "4 Enter the amount of dependent care benefits, if any, that you forfeited or carried forward to 2026 ...... 4",
    )
    cite_ws1_5 = instruction(
        "ny.source_documents.it216i_2025.section_0007",
        "5 Subtract line 4 from line 3 ...................................................................................................................... 5",
    )
    cite_ws1_6 = instruction(
        "ny.source_documents.it216i_2025.section_0007",
        "6 Enter the total amount of qualified expenses incurred in 2025 for the care of the\n  qualifying person(s) ......................................................................................................................... 6",
    )
    cite_ws1_7 = instruction(
        "ny.source_documents.it216i_2025.section_0007",
        "7 Enter the smaller of line 5 or 6 ............................................................................................................... 7",
    )
    cite_ws1_8 = instruction(
        "ny.source_documents.it216i_2025.section_0007",
        "8 Enter your earned income ..................................................................................................................... 8",
    )
    cite_ws1_9 = instruction(
        "ny.source_documents.it216i_2025.section_0007",
        "9 Enter the amount shown below that applies to you.\n• If married filing jointly, enter your spouse’s earned income (if you or your spouse was a\nstudent or was disabled, see the instructions for If you or your spouse was a student or\ndisabled on page 5).\n• If married filing separately, see instructions.\n• All others, enter the amount from line 8.\n9",
    )
    cite_ws1_10 = instruction(
        "ny.source_documents.it216i_2025.section_0007",
        "10 Enter the smallest of line 7, 8, or 9. (If the amount is zero or less, enter 0.) ........................................ 10",
    )
    cite_ws1_11 = instruction(
        "ny.source_documents.it216i_2025.section_0007",
        "11 .Enter $5,000 ($2,500 if married filing separately and you were required to enter your spouse’s\n  earned income on line 9) plus any amount entered on line 2. Do not enter more than the\n  maximum amount allowed under your employer’s dependent care plan ........................................... 11",
    )
    cite_ws1_12 = instruction(
        "ny.source_documents.it216i_2025.section_0007",
        "12 Enter $3,000 if one qualifying person, $6,000 if two qualifying persons, $7,500 if three qualifying\n  persons, $8,500 if four qualifying persons, and $9,000 if five or more qualifying persons ................ 12",
    )
    cite_ws1_13 = instruction(
        "ny.source_documents.it216i_2025.section_0007",
        "13 Enter the smaller of line 10 or 11 ........................................................................................................... 13",
    )
    cite_ws1_14 = instruction(
        "ny.source_documents.it216i_2025.section_0007",
        "14 Subtract line 13 from line 12. If zero or less, stop; you cannot take the credit ..................................... 14",
    )
    cite_ws1_15 = instruction(
        "ny.source_documents.it216i_2025.section_0007",
        "15 Enter the qualified expenses you incurred and paid in 2025, less any amount in line 13 above .......... 15",
    )
    cite_ws1_16 = instruction(
        "ny.source_documents.it216i_2025.section_0007",
        "16 Enter the smaller of line 14 or 15. Also, enter this amount on Form IT-216, line 3b .............................. 16",
    )

    ws1_1 = ws1_1_input if ws1_1_input is not None else dollars(0)
    ws1_2_input = fact(
        context,
        "dependent_care_benefits_carried_over_from_prior_year",
        type="money",
        label="Dependent care benefits carried over from 2024 used in 2025",
    )
    ws1_2 = ws1_2_input if ws1_2_input is not None else dollars(0)
    ws1_3 = ws1_1 + ws1_2

    ws1_4_input = fact(
        context,
        "dependent_care_benefits_forfeited_or_carried_forward",
        type="money",
        label="Dependent care benefits forfeited or carried forward to 2026",
    )
    ws1_4 = ws1_4_input if ws1_4_input is not None else dollars(0)
    ws1_5 = max(dollars(0), ws1_3 - ws1_4)

    ws1_6_fact = fact(
        context,
        "qualified_expenses_incurred_in_2025",
        type="money",
        label="Total qualified expenses incurred in 2025",
    )
    if ws1_6_fact is not None:
        ws1_6 = ws1_6_fact
    else:
        ws1_6 = field(
            context,
            "ny.source_documents.it216_2025_fill_in.page_1.field_60",
            type="money",
            blank="zero",
        )

    ws1_7 = min(ws1_5, ws1_6)

    taxpayer_ei = fact(
        context,
        "taxpayer_earned_income",
        type="money",
        label="Your earned income",
    )
    ws1_8 = taxpayer_ei if taxpayer_ei is not None else dollars(0)

    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "head_of_household": "Head of household",
            "married_filing_jointly": "Married filing joint return",
            "married_filing_separately": "Married filing separate return",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
            "single": "Single",
        },
    )
    spouse_ei = fact(
        context,
        "spouse_earned_income",
        type="money",
        label="Spouse's earned income",
    )
    spouse_ei_val = spouse_ei if spouse_ei is not None else dollars(0)

    if status == "married_filing_jointly":
        ws1_9 = spouse_ei_val
        base_11 = dollars(5000)
    elif status == "married_filing_separately":
        mfs_box_a = choice(
            context,
            "mfs_checked_box_a_federal_form_2441",
            label="MFS and checked box A on federal Form 2441",
            options={"no": "No", "yes": "Yes"},
        )
        if mfs_box_a == "yes":
            ws1_9 = ws1_8
            base_11 = dollars(5000)
        else:
            ws1_9 = spouse_ei_val
            base_11 = dollars(2500)
    else:
        ws1_9 = ws1_8
        base_11 = dollars(5000)

    ws1_10 = max(dollars(0), min(ws1_7, ws1_8, ws1_9))

    ws1_11 = base_11 + ws1_2
    plan_max = fact(
        context,
        "dependent_care_plan_maximum_allowed",
        type="money",
        label="Maximum amount allowed under employer's dependent care plan",
    )
    if plan_max is not None:
        ws1_11 = min(ws1_11, plan_max)

    num_persons = field(
        context,
        "ny.source_documents.it216_2025_fill_in.page_1.field_19",
        type="whole_number",
        blank="zero",
    )
    if num_persons == 1:
        ws1_12 = dollars(3000)
    elif num_persons == 2:
        ws1_12 = dollars(6000)
    elif num_persons == 3:
        ws1_12 = dollars(7500)
    elif num_persons == 4:
        ws1_12 = dollars(8500)
    elif num_persons >= 5:
        ws1_12 = dollars(9000)
    else:
        ws1_12 = dollars(0)

    ws1_13 = min(ws1_10, ws1_11)
    ws1_14 = max(dollars(0), ws1_12 - ws1_13)

    line_3a = field(
        context,
        "ny.source_documents.it216_2025_fill_in.page_1.field_60",
        type="money",
        blank="zero",
    )
    ws1_15 = max(dollars(0), line_3a - ws1_13)

    ws1_16 = min(ws1_14, ws1_15)

    return value(
        ws1_16,
        evidence=[
            cite_ws1_1,
            cite_ws1_2,
            cite_ws1_3,
            cite_ws1_4,
            cite_ws1_5,
            cite_ws1_6,
            cite_ws1_7,
            cite_ws1_8,
            cite_ws1_9,
            cite_ws1_10,
            cite_ws1_11,
            cite_ws1_12,
            cite_ws1_13,
            cite_ws1_14,
            cite_ws1_15,
            cite_ws1_16,
            embedded(
                "3b Enter the amount from Worksheet 1, line 16, if applicable (see instr.) 3b"
            ),
        ],
    )

@field_rule(target='ny.source_documents.it216_2025_fill_in.page_1.field_62', type='choice', mode='choice')
def can_claim_exemption_all_qualifying_persons_yes(context):
    selected = choice(context, 'can_claim_exemption_all_qualifying_persons', label='Can you claim an exemption for all the qualified persons listed on line 3 and any additional sheet(s)?', options={'no': 'No', 'yes': 'Yes'})
    if selected == 'yes':
        return value('yes', evidence=[embedded('Yes')])
    return no_value(evidence=[embedded('Yes')])

@field_rule(target='ny.source_documents.it216_2025_fill_in.page_1.field_63', type='choice', mode='choice')
def can_claim_exemption_all_qualifying_persons_no(context):
    selected = choice(context, 'can_claim_exemption_all_qualifying_persons', label='Can you claim an exemption for all the qualified persons listed on line 3 and any additional sheet(s)?', options={'no': 'No', 'yes': 'Yes'})
    if selected == 'no':
        return value('no', evidence=[embedded('No')])
    return no_value(evidence=[embedded('No')])

@field_rule(target='ny.source_documents.it216_2025_fill_in.page_1.field_64', type='money', mode='calculated', provides='allowable_expenses_limit')
def allowable_expenses_limit_line_5(context):
    line_3a = field(context, 'ny.source_documents.it216_2025_fill_in.page_1.field_60', type='money', blank='zero')
    line_3b = field(context, 'ny.source_documents.it216_2025_fill_in.page_1.field_61', type='money')
    num_persons = field(context, 'ny.source_documents.it216_2025_fill_in.page_1.field_19', type='whole_number', blank='zero')
    if num_persons == 1:
        limit = dollars(3000)
    elif num_persons == 2:
        limit = dollars(6000)
    elif num_persons == 3:
        limit = dollars(7500)
    elif num_persons == 4:
        limit = dollars(8500)
    elif num_persons >= 5:
        limit = dollars(9000)
    else:
        limit = dollars(0)
    if line_3b is not None:
        smallest = min(line_3a, line_3b, limit)
    else:
        smallest = min(line_3a, limit)
    evidence = [embedded('5 Enter the smallest of:'), embedded('– line 3a above; or'), embedded('– line 3b above; or'), embedded('– 3,000 if one qualifying person, 6,000 if two qualifying persons, 7,500 if three qualifying persons,'), embedded('8,500 if four qualifying persons, or 9,000 if five or more qualifying persons')]
    return value(smallest, evidence=[embedded('5 Enter the smallest of:'), embedded('– line 3a above; or'), embedded('– line 3b above; or'), embedded('– 3,000 if one qualifying person, 6,000 if two qualifying persons, 7,500 if three qualifying persons,'), embedded('8,500 if four qualifying persons, or 9,000 if five or more qualifying persons')])

@field_rule(target='ny.source_documents.it216_2025_fill_in.page_1.field_65', type='money', mode='user_entry')
def taxpayer_earned_income_line_6(context):
    val = fact(context, 'taxpayer_earned_income', type='money', label='6 Enter your earned income (see instructions)')
    if val is None:
        return no_value(evidence=[embedded('6 Enter your earned income (see instructions)')])
    return value(val, evidence=[embedded('6 Enter your earned income (see instructions)')])

@field_rule(target='ny.source_documents.it216_2025_fill_in.page_1.field_66', type='money', mode='calculated')
def spouse_earned_income_line_7(context):
    status = choice(
        context,
        'filing_status',
        label='Filing status',
        options={
            'single': 'Single',
            'married_filing_jointly': 'Married filing joint return',
            'married_filing_separately': 'Married filing separate return',
            'head_of_household': 'Head of household (with qualifying person)',
            'qualifying_surviving_spouse': 'Qualifying surviving spouse',
        },
    )
    if status != 'married_filing_jointly':
        val = field(context, 'ny.source_documents.it216_2025_fill_in.page_1.field_65', type='money')
    else:
        val = fact(context, 'spouse_earned_income', type='money', label='7 If your filing status is Married filing joint return, enter your spouse’s earned income; all others, enter the amount from line 6 (see instructions)')
    if val is None:
        return no_value(evidence=[embedded('7 If your filing status is Married filing joint return, enter your spouse’s earned income;')])
    return value(val, evidence=[embedded('7 If your filing status is Married filing joint return, enter your spouse’s earned income;')])

@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_1.field_67",
    type="money",
    mode="calculated",
    provides="smallest_expenses_or_earned_income",
)
def smallest_expenses_or_earned_income_line_8(context):
    line_5 = field(
        context,
        "ny.source_documents.it216_2025_fill_in.page_1.field_64",
        type="money",
        blank="zero",
    )
    line_6 = field(
        context,
        "ny.source_documents.it216_2025_fill_in.page_1.field_65",
        type="money",
        blank="zero",
    )
    line_7 = field(
        context,
        "ny.source_documents.it216_2025_fill_in.page_1.field_66",
        type="money",
        blank="zero",
    )
    smallest = min(line_5, line_6, line_7)
    res = max(dollars(0), smallest)
    return value(
        res,
        evidence=[
            embedded(
                "8 Enter the smallest of line 5, 6, or 7. (If the amount is zero or less, enter 0.)"
            )
        ],
    )


@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_1.field_68",
    type="money",
    mode="copied",
)
def federal_agi_line_9(context):
    fagi = semantic_value(context, "federal_adjusted_gross_income", type="money")
    if fagi is None:
        fagi = semantic_value(context, "federal_adjusted_gross_income.federal", type="money")
    if fagi is None:
        fagi = fact(
            context,
            "federal_adjusted_gross_income",
            type="money",
            label="Federal adjusted gross income",
        )
    if fagi is None:
        return no_value(
            evidence=[
                embedded(
                    "9 Enter the amount from Form IT-201, line 19 or IT-203,"
                )
            ]
        )
    return value(
        fagi,
        evidence=[
            embedded(
                "9 Enter the amount from Form IT-201, line 19 or IT-203,"
            )
        ],
    )

@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_1.field_69",
    type="rate",
    mode="calculated",
    provides="child_and_dependent_care_applicable_rate",
)
def child_and_dependent_care_applicable_rate_line_10(context):
    line_9 = field(
        context,
        "ny.source_documents.it216_2025_fill_in.page_1.field_68",
        type="money",
    )
    cite_instr = instruction(
        "ny.source_documents.it216i_2025.section_0009",
        "Line 10 – Enter on line 10 the appropriate decimal amount for your\nFAGI shown on line 9 from the table below.",
    )
    if line_9 is None:
        return no_value(evidence=[cite_instr])

    rate = lookup(
        context,
        "ny.formit216.table_line_10",
        keys=[line_9],
        type="rate",
        column="decimal_amount",
    )
    if rate is None:
        return no_value(evidence=[cite_instr])

    return value(
        rate,
        evidence=[
            cite_instr,
            embedded(
                "10 Enter the decimal amount that applies to the amount on line 9 from the Table for line 10 in the instr.... 10"
            ),
        ],
    )

@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_1.field_70",
    type="money",
    mode="calculated",
    provides="tentative_child_and_dependent_care_credit",
)
def tentative_child_and_dependent_care_credit_line_11(context):
    line_8 = field(
        context,
        "ny.source_documents.it216_2025_fill_in.page_1.field_67",
        type="money",
    )
    line_10 = field(
        context,
        "ny.source_documents.it216_2025_fill_in.page_1.field_69",
        type="rate",
    )
    cite = embedded(
        "11 Multiply line 8 by the decimal amount on line 10 (enter here and on line 12 on the back) ............................ 11"
    )
    if line_8 is None or line_10 is None:
        return no_value(evidence=[cite])
    res = round_dollars(line_8 * line_10)
    return value(res, evidence=[cite, embedded("Whole dollars only")])


@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_2.field_1",
    type="money",
    mode="copied",
)
def amount_from_line_11(context):
    val = field(
        context,
        "ny.source_documents.it216_2025_fill_in.page_1.field_70",
        type="money",
    )
    cite = embedded(
        "12 Amount from line 11................................................................................................................................ 12"
    )
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_2.field_2",
    type="money",
    mode="copied",
)
def new_york_adjusted_gross_income_line_13(context):
    val = semantic_value(
        context,
        "new_york_adjusted_gross_income",
        type="money",
    )
    cite = embedded(
        "13 Enter your New York adjusted gross income (Form IT-201 filers,"
    )
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])


@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_2.field_3",
    type="rate",
    mode="calculated",
    provides="child_and_dependent_care_credit_limitation_rate",
)
def child_and_dependent_care_credit_limitation_rate_line_13(context):
    ny_income = field(
        context,
        "ny.source_documents.it216_2025_fill_in.page_2.field_2",
        type="money",
    )
    cite_table = instruction(
        "ny.source_documents.it216i_2025.section_0017",
        "New York State child and dependent care credit limitation table",
    )
    cite_form = embedded(
        "Use the New York State child and dependent care"
    )
    if ny_income is None:
        return no_value(evidence=[cite_form, cite_table])
    limitation_rate = lookup(
        context,
        "ny.formit216.nys_credit_limitation_table",
        keys=[ny_income],
        type="rate",
        column="limitation_factor",
    )
    if limitation_rate is None:
        return no_value(evidence=[cite_form, cite_table])
    return value(limitation_rate, evidence=[cite_form, cite_table])

@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_2.field_4",
    type="money",
    mode="calculated",
    provides="nys_child_and_dependent_care_credit",
)
def nys_child_and_dependent_care_credit_line_14(context):
    line_12 = field(
        context,
        "ny.source_documents.it216_2025_fill_in.page_2.field_1",
        type="money",
    )
    line_13 = field(
        context,
        "ny.source_documents.it216_2025_fill_in.page_2.field_3",
        type="rate",
    )
    cite_1 = embedded(
        "14 Multiply line 12 by the decimal amount on line 13. This is your New York State child and dependent"
    )
    cite_2 = embedded("care credit (see instructions)")
    if line_12 is None or line_13 is None:
        return no_value(evidence=[cite_1, cite_2])
    res = round_dollars(line_12 * line_13)
    return value(res, evidence=[cite_1, cite_2])


@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_2.field_5",
    type="money",
    mode="copied",
)
def tax_less_household_credit_line_15(context):
    val = semantic_value(
        context,
        "tax_less_household_credit",
        type="money",
    )
    cite = embedded("15 Enter the amount from Form IT-203, line 40")
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])


@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_2.field_6",
    type="money",
    mode="calculated",
    provides="it216_excess_child_and_dependent_care_credit",
)
def excess_child_and_dependent_care_credit_line_16(context):
    line_14 = field(
        context,
        "ny.source_documents.it216_2025_fill_in.page_2.field_4",
        type="money",
    )
    line_15 = field(
        context,
        "ny.source_documents.it216_2025_fill_in.page_2.field_5",
        type="money",
    )
    cite_calc = embedded(
        "16 Subtract line 15 from line 14. This is your excess child and dependent care credit"
    )
    cite_stop = embedded(
        "If line 15 is equal to or more than line 14, stop. You do not have excess credit."
    )
    if line_14 is None or line_15 is None:
        return no_value(evidence=[cite_calc])
    if line_15 >= line_14:
        return no_value(evidence=[cite_stop])
    return value(line_14 - line_15, evidence=[cite_calc])


@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_2.field_7",
    type="money",
    mode="copied",
)
def other_nys_taxes_line_17(context):
    val = semantic_value(
        context,
        "other_nys_taxes_lines_24_and_27",
        type="money",
    )
    cite_1 = embedded(
        "17 Enter the amount from Form IT-203-ATT, line 29 (If you are not required to file Form IT-203-ATT, leave"
    )
    cite_2 = embedded("blank and continue on line 18 below.)")
    if val is None:
        return no_value(evidence=[cite_1, cite_2])
    return value(val, evidence=[cite_1, cite_2])


@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_2.field_8",
    type="money",
    mode="calculated",
    provides="remaining_excess_child_and_dependent_care_credit",
)
def remaining_excess_child_and_dependent_care_credit_line_18(context):
    line_16 = field(
        context,
        "ny.source_documents.it216_2025_fill_in.page_2.field_6",
        type="money",
    )
    line_17 = field(
        context,
        "ny.source_documents.it216_2025_fill_in.page_2.field_7",
        type="money",
        blank="zero",
    )
    cite_calc = embedded(
        "18 Subtract line 17 from line 16. This is your remaining excess child and dependent care credit"
    )
    cite_stop = embedded("If line 17 is equal to or more than line 16, stop.")
    if line_16 is None:
        return no_value(evidence=[cite_calc])
    if line_17 >= line_16:
        return no_value(evidence=[cite_stop])
    return value(line_16 - line_17, evidence=[cite_calc])

@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_2.field_9",
    type="money",
    mode="user_entry",
)
def part_year_resident_ny_source_income_line_19(context):
    val = fact(
        context,
        "part_year_resident_ny_source_income",
        type="money",
        label="19 Enter the amount from line 19, Column D, of Part-year resident income allocation worksheet, in Form IT-203-I",
    )
    cite_1 = embedded(
        "19 Enter the amount from line 19, Column D, of Part-year resident"
    )
    cite_2 = embedded(
        "income allocation worksheet, in Form IT-203-I ..................... 19"
    )
    if val is None:
        return no_value(evidence=[cite_1, cite_2])
    return value(val, evidence=[cite_1, cite_2])


@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_2.field_10",
    type="money",
    mode="copied",
)
def federal_adjusted_gross_income_line_20(context):
    val = semantic_value(
        context,
        "federal_adjusted_gross_income.federal",
        type="money",
    )
    cite_1 = embedded("20 Enter the amount from Form IT-203, line 19,")
    cite_2 = embedded(
        "Federal amount column......................................................... 20"
    )
    if val is None:
        return no_value(evidence=[cite_1, cite_2])
    return value(val, evidence=[cite_1, cite_2])


@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_2.field_11",
    type="rate",
    mode="calculated",
    provides="part_year_resident_ny_source_income_ratio",
)
def part_year_resident_ny_source_income_ratio_line_21(context):
    line_19 = field(
        context,
        "ny.source_documents.it216_2025_fill_in.page_2.field_9",
        type="money",
    )
    line_20 = field(
        context,
        "ny.source_documents.it216_2025_fill_in.page_2.field_10",
        type="money",
    )
    cite_form_1 = embedded(
        "21 Divide line 19 by line 20 (round the result to the fourth decimal place)."
    )
    cite_form_2 = embedded(
        "This amount cannot exceed 100% (1.0000) (see instructions)"
    )
    cite_instr = instruction(
        "ny.source_documents.it216i_2025.section_0012",
        "Divide line 19 by line 20 and round the result to the fourth\ndecimal place. Do not enter more than 100% (1.0000) even if your\nactual result is more than 100%. If the amount on line 20 is less than\nzero, but the amount on line 19 is more than zero, enter 100%.",
    )
    cite_stop_19 = instruction(
        "ny.source_documents.it216i_2025.section_0012",
        "Line 19 – If this amount is less than zero, stop; you have no\nremaining excess New York State child and dependent care credit\navailable to be refunded.",
    )
    if line_19 is None or line_20 is None:
        return no_value(evidence=[cite_form_1, cite_form_2])
    if line_19 < dollars(0):
        return no_value(evidence=[cite_stop_19])
    if line_20 <= dollars(0):
        if line_19 > dollars(0):
            return value(1.0, evidence=[cite_instr, cite_form_1, cite_form_2])
        return value(0.0, evidence=[cite_instr, cite_form_1, cite_form_2])
    ratio = round_rate(line_19 / line_20, 4)
    if ratio > 1.0:
        ratio = 1.0
    elif ratio < 0.0:
        ratio = 0.0
    return value(ratio, evidence=[cite_instr, cite_form_1, cite_form_2])


@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_2.field_12",
    type="money",
    mode="calculated",
    provides="nys_part_year_resident_refundable_credit",
)
def nys_part_year_resident_refundable_credit_line_22(context):
    line_18 = field(
        context,
        "ny.source_documents.it216_2025_fill_in.page_2.field_8",
        type="money",
    )
    line_21 = field(
        context,
        "ny.source_documents.it216_2025_fill_in.page_2.field_11",
        type="rate",
    )
    cite_form_1 = embedded(
        "22 Multiply line 18 by line 21. Enter the result here and on Form IT-203-ATT, line 9. This is the"
    )
    cite_form_2 = embedded(
        "refundable portion of your New York State part-year resident child and dependent care credit."
    )
    cite_instr = instruction(
        "ny.source_documents.it216i_2025.section_0012",
        "Line 22 – If line 21 is greater than 0%, multiply line 18 by line 21\nand enter the result on line 22.",
    )
    cite_stop = instruction(
        "ny.source_documents.it216i_2025.section_0012",
        "If the\nresult is zero percent (0%), you have no remaining excess New York\nState child and dependent care credit available to be refunded. Do\nnot complete line 22.",
    )
    if line_18 is None or line_21 is None:
        return no_value(evidence=[cite_form_1, cite_form_2])
    if line_21 <= 0.0:
        return no_value(evidence=[cite_stop])
    res = round_dollars(line_18 * line_21)
    return value(res, evidence=[cite_form_1, cite_form_2, cite_instr])


@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_2.field_13",
    type="money",
    mode="user_entry",
)
def expenses_paid_for_children_under_4_line_23(context):
    val = fact(
        context,
        "expenses_paid_for_children_under_4",
        type="money",
        label="23 Enter the portion of the total expenses from line 3a that was paid for children under 4 years old",
    )
    cite = embedded(
        "23 Enter the portion of the total expenses from line 3a that was paid for children under 4 years old"
    )
    if val is None:
        return no_value(evidence=[cite])
    return value(val, evidence=[cite])

@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_2.field_14",
    type="money",
    mode="calculated",
    provides="nyc_refundable_child_and_dependent_care_credit",
)
def nyc_refundable_child_and_dependent_care_credit_line_24(context):
    cite_form_header = embedded(
        "If you were a resident of New York City at any time during the tax year and your federal adjusted gross income\nis $30,000 or less (see Note under New York City credit on page 1 of the instructions) and you listed a child under\n4 years old as of December 31, on line 3, complete line 23 and see page 5 of the instructions."
    )
    cite_form_line = embedded(
        "24 Refundable New York City child and dependent care credit (from Worksheet 2, line 7 or line 13)\u2009............... 24"
    )
    cite_caution = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "Caution: If your FAGI is over $30,000 (see Note under New York City credit on page 1) or you have no children under 4 years old,\n\nstop; you do not qualify for the New York City child and dependent care credit.",
    )
    cite_ws2_1 = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "1 Amount from line 14 on Form IT-216...................................................................................................... 1",
    )
    cite_ws2_2 = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "2 Amount from line 23 on Form IT-216......................................................... 2",
    )
    cite_ws2_3 = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "3 Amount from line 3a on Form IT-216......................................................... 3",
    )
    cite_ws2_4 = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "4 Divide line 2 by line 3 (round the result to the fourth decimal place).\n\u2003 This amount cannot exceed 100% (1.0000)....................................................................................... 4",
    )
    cite_ws2_5 = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "5 Multiply line 1 by line 4........................................................................................................................... 5",
    )
    cite_ws2_6 = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "6 Enter decimal amount as shown in the New York City child and dependent care credit\n\u2003 limitation table on the bottom of page 7.............................................................................................. 6",
    )
    cite_ws2_7 = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "7 Multiply line 5 by line 6........................................................................................................................... 7",
    )
    cite_full_year = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "Full-year New York City residents: Enter the line 7 amount on Form IT-216, line 24.",
    )

    it203_tax = semantic_value(
        context,
        "tax_less_household_credit",
        type="money",
    )
    if it203_tax is not None:
        return no_value(evidence=[cite_form_line])

    line_23 = field(
        context,
        "ny.source_documents.it216_2025_fill_in.page_2.field_13",
        type="money",
    )
    if line_23 is None or line_23 <= dollars(0):
        return no_value(evidence=[cite_form_header, cite_caution, cite_form_line])

    line_9 = field(
        context,
        "ny.source_documents.it216_2025_fill_in.page_1.field_68",
        type="money",
    )
    if line_9 is None or line_9 > dollars(30000):
        return no_value(evidence=[cite_form_header, cite_caution, cite_form_line])

    line_14 = field(
        context,
        "ny.source_documents.it216_2025_fill_in.page_2.field_4",
        type="money",
    )
    if line_14 is None or line_14 <= dollars(0):
        return no_value(evidence=[cite_ws2_1, cite_form_line])

    line_3a = field(
        context,
        "ny.source_documents.it216_2025_fill_in.page_1.field_60",
        type="money",
    )
    if line_3a is None or line_3a <= dollars(0):
        return no_value(evidence=[cite_ws2_3, cite_form_line])

    ws2_1 = line_14
    ws2_2 = line_23
    ws2_3 = line_3a
    ratio_4 = round_rate(ws2_2 / ws2_3, 4)
    if ratio_4 > 1.0:
        ratio_4 = 1.0
    ws2_4 = ratio_4

    ws2_5 = ws2_1 * ws2_4

    limitation_rate = lookup(
        context,
        "ny.formit216.nyc_credit_limitation_table",
        keys=[line_9],
        type="rate",
        column="limitation_rate",
    )
    if limitation_rate is None or limitation_rate <= 0.0:
        return no_value(evidence=[cite_ws2_6, cite_form_line])

    ws2_7 = ws2_5 * limitation_rate

    nyc_res_inc = semantic_value(
        context,
        "federal_adjusted_gross_income_nyc_resident_period",
        type="money",
    )
    if nyc_res_inc is None:
        result = round_dollars(ws2_7)
        return value(
            result,
            evidence=[
                cite_form_header,
                cite_form_line,
                cite_ws2_1,
                cite_ws2_2,
                cite_ws2_3,
                cite_ws2_4,
                cite_ws2_5,
                cite_ws2_6,
                cite_ws2_7,
                cite_full_year,
            ],
        )

    cite_ws2_8 = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "8 Enter amount from Form IT-201, line 52 or Form IT-203, line 51 or line 7 above – whichever is less\n\u2003 (if you and your spouse are required to calculate your New York City taxes separately,\n\u2003 see instructions below). This is your nonrefundable credit................................................................. 8",
    )
    cite_ws2_9 = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "9 Subtract line 8 from line 7. If line 8 is equal to line 7, stop; you do not have a refundable portion........ 9",
    )
    cite_ws2_10 = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "10 Enter amount from Form IT-360.1, line 18, column B;\n\u2003 also enter this amount on Form IT-216, line 29..................................... 10",
    )
    cite_ws2_11 = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "11 Enter the amount from Form IT-360.1, line 18, column A;\n\u2003 also enter this amount on Form IT-216, line 30..................................... 11",
    )
    cite_ws2_12 = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "12 Divide line 10 by line 11 (round the result to the fourth decimal place).\n\u2003 This amount cannot exceed 100% (1.0000)....................................................................................... 12",
    )
    cite_ws2_13 = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "13 Multiply line 9 by line 12. This is the refundable portion of your\n\u2003 part-year New York City resident New York City child and dependent care credit.............................. 13",
    )
    cite_it201_filer_13 = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "•\u2002 Form IT-201 filers: Enter the line 13 amount on Form IT-216, line 24.",
    )
    cite_stop_12 = instruction(
        "ny.source_documents.it216i_2025.section_0016",
        "Line 12 – Divide line 10 by line 11 and round the result to the\nfourth decimal place. Do not enter more than 100% (1.0000),\neven if your actual result is more than 100%. If the result is\nzero percent (0%), you have no remaining excess child and dependent\ncare credit available to be refunded. Stop; do not complete line 13.",
    )

    it201_line_52 = semantic_value(
        context,
        "total_nyc_taxes",
        type="money",
        blank="zero",
    )
    ws2_8 = min(it201_line_52, ws2_7)
    if ws2_8 >= ws2_7:
        return no_value(evidence=[cite_ws2_8, cite_ws2_9, cite_form_line])

    ws2_9 = ws2_7 - ws2_8
    ws2_10 = nyc_res_inc
    all_sources_inc = semantic_value(
        context,
        "federal_adjusted_gross_income_all_sources",
        type="money",
    )
    if all_sources_inc is None or all_sources_inc <= dollars(0):
        if ws2_10 > dollars(0):
            ws2_12 = 1.0
        else:
            return no_value(evidence=[cite_stop_12, cite_form_line])
    else:
        ratio_12 = round_rate(ws2_10 / all_sources_inc, 4)
        if ratio_12 > 1.0:
            ratio_12 = 1.0
        elif ratio_12 < 0.0:
            ratio_12 = 0.0
        ws2_12 = ratio_12

    if ws2_12 <= 0.0:
        return no_value(evidence=[cite_stop_12, cite_form_line])

    ws2_13 = ws2_9 * ws2_12
    result = round_dollars(ws2_13)
    return value(
        result,
        evidence=[
            cite_form_header,
            cite_form_line,
            cite_ws2_1,
            cite_ws2_2,
            cite_ws2_3,
            cite_ws2_4,
            cite_ws2_5,
            cite_ws2_6,
            cite_ws2_7,
            cite_ws2_8,
            cite_ws2_9,
            cite_ws2_10,
            cite_ws2_11,
            cite_ws2_12,
            cite_ws2_13,
            cite_it201_filer_13,
        ],
    )

@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_2.field_15",
    type="money",
    mode="calculated",
    provides="total_refundable_nys_and_nyc_child_and_dependent_care_credit",
)
def total_refundable_nys_and_nyc_child_and_dependent_care_credit_line_25(context):
    cite_it201_filers = embedded("IT-201 filers:")
    cite_form = embedded(
        "25 Add lines 14 and 24; also enter this amount on Form IT-201, line 64.................................................... 25"
    )

    it203_tax = semantic_value(
        context,
        "tax_less_household_credit",
        type="money",
    )
    if it203_tax is not None:
        return no_value(evidence=[cite_it201_filers, cite_form])

    line_14 = field(
        context,
        "ny.source_documents.it216_2025_fill_in.page_2.field_4",
        type="money",
    )
    if line_14 is None:
        return no_value(evidence=[cite_form])

    line_24 = field(
        context,
        "ny.source_documents.it216_2025_fill_in.page_2.field_14",
        type="money",
        blank="zero",
    )

    total = line_14 + line_24
    return value(total, evidence=[cite_it201_filers, cite_form])

@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_2.field_16",
    type="money",
    mode="calculated",
    provides="part_year_nyc_resident_nonrefundable_credit_it201",
)
def part_year_nyc_resident_nonrefundable_credit_line_26(context):
    cite_form = embedded(
        "26 Part-year New York City resident nonrefundable New York City child and dependent care credit\n \n(from Worksheet 2, line 8); also enter this amount on Form IT-201-ATT, line 9a .................................... 26"
    )
    cite_form_header = embedded(
        "If you were a resident of New York City at any time during the tax year and your federal adjusted gross income\nis $30,000 or less (see Note under New York City credit on page 1 of the instructions) and you listed a child under\n4 years old as of December 31, on line 3, complete line 23 and see page 5 of the instructions."
    )
    cite_caution = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "Caution: If your FAGI is over $30,000 (see Note under New York City credit on page 1) or you have no children under 4 years old,\n\nstop; you do not qualify for the New York City child and dependent care credit.",
    )
    cite_ws2_1 = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "1 Amount from line 14 on Form IT-216...................................................................................................... 1",
    )
    cite_ws2_2 = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "2 Amount from line 23 on Form IT-216......................................................... 2",
    )
    cite_ws2_3 = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "3 Amount from line 3a on Form IT-216......................................................... 3",
    )
    cite_ws2_4 = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "4 Divide line 2 by line 3 (round the result to the fourth decimal place).\n  This amount cannot exceed 100% (1.0000)....................................................................................... 4",
    )
    cite_ws2_5 = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "5 Multiply line 1 by line 4........................................................................................................................... 5",
    )
    cite_ws2_6 = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "6 Enter decimal amount as shown in the New York City child and dependent care credit\n  limitation table on the bottom of page 7.............................................................................................. 6",
    )
    cite_ws2_7 = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "7 Multiply line 5 by line 6........................................................................................................................... 7",
    )
    cite_ws2_part_year = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "Part-year New York City residents must complete lines 8-13.",
    )
    cite_ws2_8 = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "8 Enter amount from Form IT-201, line 52 or Form IT-203, line 51 or line 7 above – whichever is less\n  (if you and your spouse are required to calculate your New York City taxes separately,\n  see instructions below). This is your nonrefundable credit................................................................. 8",
    )
    cite_it201_filer = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "•  Form IT-201 filers: Enter the line 8 amount on Form IT-216, line 26.",
    )

    it203_tax = semantic_value(
        context,
        "tax_less_household_credit",
        type="money",
    )
    if it203_tax is not None:
        return no_value(evidence=[cite_form])

    nyc_res_inc = semantic_value(
        context,
        "federal_adjusted_gross_income_nyc_resident_period",
        type="money",
    )
    if nyc_res_inc is None:
        return no_value(evidence=[cite_ws2_part_year, cite_form])

    line_23 = field(
        context,
        "ny.source_documents.it216_2025_fill_in.page_2.field_13",
        type="money",
    )
    if line_23 is None or line_23 <= dollars(0):
        return no_value(evidence=[cite_form_header, cite_caution, cite_form])

    line_9 = field(
        context,
        "ny.source_documents.it216_2025_fill_in.page_1.field_68",
        type="money",
    )
    if line_9 is None or line_9 > dollars(30000):
        return no_value(evidence=[cite_form_header, cite_caution, cite_form])

    line_14 = field(
        context,
        "ny.source_documents.it216_2025_fill_in.page_2.field_4",
        type="money",
    )
    if line_14 is None or line_14 <= dollars(0):
        return no_value(evidence=[cite_ws2_1, cite_form])

    line_3a = field(
        context,
        "ny.source_documents.it216_2025_fill_in.page_1.field_60",
        type="money",
    )
    if line_3a is None or line_3a <= dollars(0):
        return no_value(evidence=[cite_ws2_3, cite_form])

    ratio_4 = round_rate(line_23 / line_3a, 4)
    if ratio_4 > 1.0:
        ratio_4 = 1.0

    ws2_5 = line_14 * ratio_4

    limitation_rate = lookup(
        context,
        "ny.formit216.nyc_credit_limitation_table",
        keys=[line_9],
        type="rate",
        column="limitation_rate",
    )
    if limitation_rate is None or limitation_rate <= 0.0:
        return no_value(evidence=[cite_ws2_6, cite_form])

    ws2_7 = ws2_5 * limitation_rate

    it201_line_52 = semantic_value(
        context,
        "total_nyc_taxes",
        type="money",
        blank="zero",
    )
    ws2_8 = min(it201_line_52, ws2_7)
    res = round_dollars(ws2_8)

    return value(
        res,
        evidence=[
            cite_form,
            cite_form_header,
            cite_ws2_1,
            cite_ws2_2,
            cite_ws2_3,
            cite_ws2_4,
            cite_ws2_5,
            cite_ws2_6,
            cite_ws2_7,
            cite_ws2_part_year,
            cite_ws2_8,
            cite_it201_filer,
        ],
    )

@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_2.field_17",
    type="money",
    mode="calculated",
    provides="part_year_nyc_resident_nonrefundable_credit_it203",
)
def part_year_nyc_resident_nonrefundable_credit_line_27(context):
    cite_form_1 = embedded(
        "27 Nonrefundable portion of your part-year New York City resident New York City child and dependent"
    )
    cite_form_2 = embedded(
        "care credit (from Worksheet 2, line 8); also enter this amount on Form IT-203, line 52\u2009.......................... 27"
    )
    cite_form_header = embedded(
        "If you were a resident of New York City at any time during the tax year and your federal adjusted gross income\nis $30,000 or less (see Note under New York City credit on page 1 of the instructions) and you listed a child under\n4 years old as of December 31, on line 3, complete line 23 and see page 5 of the instructions."
    )
    cite_caution = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "Caution: If your FAGI is over $30,000 (see Note under New York City credit on page 1) or you have no children under 4 years old,\n\nstop; you do not qualify for the New York City child and dependent care credit.",
    )
    cite_ws2_1 = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "1 Amount from line 14 on Form IT-216...................................................................................................... 1",
    )
    cite_ws2_2 = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "2 Amount from line 23 on Form IT-216......................................................... 2",
    )
    cite_ws2_3 = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "3 Amount from line 3a on Form IT-216......................................................... 3",
    )
    cite_ws2_4 = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "4 Divide line 2 by line 3 (round the result to the fourth decimal place).\n\u2003 This amount cannot exceed 100% (1.0000)....................................................................................... 4",
    )
    cite_ws2_5 = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "5 Multiply line 1 by line 4........................................................................................................................... 5",
    )
    cite_ws2_6 = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "6 Enter decimal amount as shown in the New York City child and dependent care credit\n\u2003 limitation table on the bottom of page 7.............................................................................................. 6",
    )
    cite_ws2_7 = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "7 Multiply line 5 by line 6........................................................................................................................... 7",
    )
    cite_ws2_part_year = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "Part-year New York City residents must complete lines 8-13.",
    )
    cite_ws2_8 = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "8 Enter amount from Form IT-201, line 52 or Form IT-203, line 51 or line 7 above – whichever is less\n\u2003 (if you and your spouse are required to calculate your New York City taxes separately,\n\u2003 see instructions below). This is your nonrefundable credit................................................................. 8",
    )
    cite_it203_filer = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "Form IT-203 filers: Enter the line 8 amount on Form IT-216, line 27.",
    )

    it203_tax = semantic_value(
        context,
        "tax_less_household_credit",
        type="money",
    )
    if it203_tax is None:
        return no_value(evidence=[cite_form_1, cite_form_2])

    nyc_res_inc = semantic_value(
        context,
        "federal_adjusted_gross_income_nyc_resident_period",
        type="money",
    )
    if nyc_res_inc is None:
        return no_value(evidence=[cite_ws2_part_year, cite_form_1, cite_form_2])

    line_23 = field(
        context,
        "ny.source_documents.it216_2025_fill_in.page_2.field_13",
        type="money",
    )
    if line_23 is None or line_23 <= dollars(0):
        return no_value(
            evidence=[cite_form_header, cite_caution, cite_form_1, cite_form_2]
        )

    line_9 = field(
        context,
        "ny.source_documents.it216_2025_fill_in.page_1.field_68",
        type="money",
    )
    if line_9 is None or line_9 > dollars(30000):
        return no_value(
            evidence=[cite_form_header, cite_caution, cite_form_1, cite_form_2]
        )

    line_14 = field(
        context,
        "ny.source_documents.it216_2025_fill_in.page_2.field_4",
        type="money",
    )
    if line_14 is None or line_14 <= dollars(0):
        return no_value(evidence=[cite_ws2_1, cite_form_1, cite_form_2])

    line_3a = field(
        context,
        "ny.source_documents.it216_2025_fill_in.page_1.field_60",
        type="money",
    )
    if line_3a is None or line_3a <= dollars(0):
        return no_value(evidence=[cite_ws2_3, cite_form_1, cite_form_2])

    ratio_4 = round_rate(line_23 / line_3a, 4)
    if ratio_4 > 1.0:
        ratio_4 = 1.0

    ws2_5 = line_14 * ratio_4

    limitation_rate = lookup(
        context,
        "ny.formit216.nyc_credit_limitation_table",
        keys=[line_9],
        type="rate",
        column="limitation_rate",
    )
    if limitation_rate is None or limitation_rate <= 0.0:
        return no_value(evidence=[cite_ws2_6, cite_form_1, cite_form_2])

    ws2_7 = ws2_5 * limitation_rate

    it203_line_51 = semantic_value(
        context,
        "part_year_nyc_resident_tax",
        type="money",
        blank="zero",
    )
    ws2_8 = min(it203_line_51, ws2_7)
    res = round_dollars(ws2_8)

    return value(
        res,
        evidence=[
            cite_form_1,
            cite_form_2,
            cite_form_header,
            cite_ws2_1,
            cite_ws2_2,
            cite_ws2_3,
            cite_ws2_4,
            cite_ws2_5,
            cite_ws2_6,
            cite_ws2_7,
            cite_ws2_part_year,
            cite_ws2_8,
            cite_it203_filer,
        ],
    )

@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_2.field_18",
    type="money",
    mode="calculated",
    provides="part_year_nyc_resident_refundable_credit_it203",
)
def part_year_nyc_resident_refundable_credit_line_28(context):
    cite_form_1 = embedded(
        "28 Refundable portion of your part-year New York City resident New York City child and dependent"
    )
    cite_form_2 = embedded(
        "care credit (from Worksheet 2, line 13); also enter this amount on Form IT-203-ATT, line 9a\u2009................. 28"
    )
    cite_form_header = embedded(
        "If you were a resident of New York City at any time during the tax year and your federal adjusted gross income\nis $30,000 or less (see Note under New York City credit on page 1 of the instructions) and you listed a child under\n4 years old as of December 31, on line 3, complete line 23 and see page 5 of the instructions."
    )
    cite_caution = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "Caution: If your FAGI is over $30,000 (see Note under New York City credit on page 1) or you have no children under 4 years old,\n\nstop; you do not qualify for the New York City child and dependent care credit.",
    )
    cite_ws2_1 = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "1 Amount from line 14 on Form IT-216...................................................................................................... 1",
    )
    cite_ws2_2 = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "2 Amount from line 23 on Form IT-216......................................................... 2",
    )
    cite_ws2_3 = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "3 Amount from line 3a on Form IT-216......................................................... 3",
    )
    cite_ws2_4 = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "4 Divide line 2 by line 3 (round the result to the fourth decimal place).\n\u2003 This amount cannot exceed 100% (1.0000)....................................................................................... 4",
    )
    cite_ws2_5 = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "5 Multiply line 1 by line 4........................................................................................................................... 5",
    )
    cite_ws2_6 = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "6 Enter decimal amount as shown in the New York City child and dependent care credit\n\u2003 limitation table on the bottom of page 7.............................................................................................. 6",
    )
    cite_ws2_7 = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "7 Multiply line 5 by line 6........................................................................................................................... 7",
    )
    cite_ws2_part_year = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "Part-year New York City residents must complete lines 8-13.",
    )
    cite_ws2_8 = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "8 Enter amount from Form IT-201, line 52 or Form IT-203, line 51 or line 7 above – whichever is less\n\u2003 (if you and your spouse are required to calculate your New York City taxes separately,\n\u2003 see instructions below). This is your nonrefundable credit................................................................. 8",
    )
    cite_ws2_9 = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "9 Subtract line 8 from line 7. If line 8 is equal to line 7, stop; you do not have a refundable portion........ 9",
    )
    cite_ws2_10 = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "10 Enter amount from Form IT-360.1, line 18, column B;\n\u2003 also enter this amount on Form IT-216, line 29..................................... 10",
    )
    cite_ws2_11 = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "11 Enter the amount from Form IT-360.1, line 18, column A;\n\u2003 also enter this amount on Form IT-216, line 30..................................... 11",
    )
    cite_ws2_12 = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "12 Divide line 10 by line 11 (round the result to the fourth decimal place).\n\u2003 This amount cannot exceed 100% (1.0000)....................................................................................... 12",
    )
    cite_ws2_13 = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "13 Multiply line 9 by line 12. This is the refundable portion of your\n\u2003 part-year New York City resident New York City child and dependent care credit.............................. 13",
    )
    cite_it203_filer = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "Form IT-203 filers: Enter the line 13 amount on Form IT-216, line 28.",
    )
    cite_stop_12 = instruction(
        "ny.source_documents.it216i_2025.section_0016",
        "Line 12 – Divide line 10 by line 11 and round the result to the\nfourth decimal place. Do not enter more than 100% (1.0000),\neven if your actual result is more than 100%. If the result is\nzero percent (0%), you have no remaining excess child and dependent\ncare credit available to be refunded. Stop; do not complete line 13.",
    )

    it203_tax = semantic_value(
        context,
        "tax_less_household_credit",
        type="money",
    )
    if it203_tax is None:
        return no_value(evidence=[cite_form_1, cite_form_2])

    nyc_res_inc = semantic_value(
        context,
        "federal_adjusted_gross_income_nyc_resident_period",
        type="money",
    )
    if nyc_res_inc is None:
        return no_value(evidence=[cite_ws2_part_year, cite_form_1, cite_form_2])

    line_23 = field(
        context,
        "ny.source_documents.it216_2025_fill_in.page_2.field_13",
        type="money",
    )
    if line_23 is None or line_23 <= dollars(0):
        return no_value(
            evidence=[cite_form_header, cite_caution, cite_form_1, cite_form_2]
        )

    line_9 = field(
        context,
        "ny.source_documents.it216_2025_fill_in.page_1.field_68",
        type="money",
    )
    if line_9 is None or line_9 > dollars(30000):
        return no_value(
            evidence=[cite_form_header, cite_caution, cite_form_1, cite_form_2]
        )

    line_14 = field(
        context,
        "ny.source_documents.it216_2025_fill_in.page_2.field_4",
        type="money",
    )
    if line_14 is None or line_14 <= dollars(0):
        return no_value(evidence=[cite_ws2_1, cite_form_1, cite_form_2])

    line_3a = field(
        context,
        "ny.source_documents.it216_2025_fill_in.page_1.field_60",
        type="money",
    )
    if line_3a is None or line_3a <= dollars(0):
        return no_value(evidence=[cite_ws2_3, cite_form_1, cite_form_2])

    ratio_4 = round_rate(line_23 / line_3a, 4)
    if ratio_4 > 1.0:
        ratio_4 = 1.0

    ws2_5 = line_14 * ratio_4

    limitation_rate = lookup(
        context,
        "ny.formit216.nyc_credit_limitation_table",
        keys=[line_9],
        type="rate",
        column="limitation_rate",
    )
    if limitation_rate is None or limitation_rate <= 0.0:
        return no_value(evidence=[cite_ws2_6, cite_form_1, cite_form_2])

    ws2_7 = ws2_5 * limitation_rate

    it203_line_51 = semantic_value(
        context,
        "part_year_nyc_resident_tax",
        type="money",
        blank="zero",
    )
    ws2_8 = min(it203_line_51, ws2_7)
    if ws2_8 >= ws2_7:
        return no_value(
            evidence=[cite_ws2_8, cite_ws2_9, cite_form_1, cite_form_2]
        )

    ws2_9 = ws2_7 - ws2_8
    ws2_10 = nyc_res_inc

    all_sources_inc = semantic_value(
        context,
        "federal_adjusted_gross_income_all_sources",
        type="money",
    )
    if all_sources_inc is None or all_sources_inc <= dollars(0):
        if ws2_10 > dollars(0):
            ws2_12 = 1.0
        else:
            return no_value(evidence=[cite_stop_12, cite_form_1, cite_form_2])
    else:
        ratio_12 = round_rate(ws2_10 / all_sources_inc, 4)
        if ratio_12 > 1.0:
            ratio_12 = 1.0
        elif ratio_12 < 0.0:
            ratio_12 = 0.0
        ws2_12 = ratio_12

    if ws2_12 <= 0.0:
        return no_value(evidence=[cite_stop_12, cite_form_1, cite_form_2])

    ws2_13 = ws2_9 * ws2_12
    res = round_dollars(ws2_13)

    return value(
        res,
        evidence=[
            cite_form_1,
            cite_form_2,
            cite_form_header,
            cite_ws2_1,
            cite_ws2_2,
            cite_ws2_3,
            cite_ws2_4,
            cite_ws2_5,
            cite_ws2_6,
            cite_ws2_7,
            cite_ws2_part_year,
            cite_ws2_8,
            cite_ws2_9,
            cite_ws2_10,
            cite_ws2_11,
            cite_ws2_12,
            cite_ws2_13,
            cite_it203_filer,
        ],
    )

@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_2.field_19",
    type="money",
    mode="calculated",
    provides="worksheet_2_line_10_amount",
)
def worksheet_2_line_10_amount_line_29(context):
    cite_form = embedded(
        "29 Enter the amount from Worksheet 2, line 10\u2009.......................................................................................... 29"
    )
    cite_form_header = embedded(
        "If you were a resident of New York City at any time during the tax year and your federal adjusted gross income\nis $30,000 or less (see Note under New York City credit on page 1 of the instructions) and you listed a child under\n4 years old as of December 31, on line 3, complete line 23 and see page 5 of the instructions."
    )
    cite_caution = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "Caution: If your FAGI is over $30,000 (see Note under New York City credit on page 1) or you have no children under 4 years old,\n\nstop; you do not qualify for the New York City child and dependent care credit.",
    )
    cite_ws2_1 = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "1 Amount from line 14 on Form IT-216...................................................................................................... 1",
    )
    cite_ws2_2 = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "2 Amount from line 23 on Form IT-216......................................................... 2",
    )
    cite_ws2_3 = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "3 Amount from line 3a on Form IT-216......................................................... 3",
    )
    cite_ws2_4 = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "4 Divide line 2 by line 3 (round the result to the fourth decimal place).\n\u2003 This amount cannot exceed 100% (1.0000)....................................................................................... 4",
    )
    cite_ws2_5 = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "5 Multiply line 1 by line 4........................................................................................................................... 5",
    )
    cite_ws2_6 = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "6 Enter decimal amount as shown in the New York City child and dependent care credit\n\u2003 limitation table on the bottom of page 7.............................................................................................. 6",
    )
    cite_ws2_7 = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "7 Multiply line 5 by line 6........................................................................................................................... 7",
    )
    cite_ws2_part_year = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "Part-year New York City residents must complete lines 8-13.",
    )
    cite_ws2_8 = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "8 Enter amount from Form IT-201, line 52 or Form IT-203, line 51 or line 7 above – whichever is less\n\u2003 (if you and your spouse are required to calculate your New York City taxes separately,\n\u2003 see instructions below). This is your nonrefundable credit................................................................. 8",
    )
    cite_ws2_9 = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "9 Subtract line 8 from line 7. If line 8 is equal to line 7, stop; you do not have a refundable portion........ 9",
    )
    cite_ws2_10 = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "10 Enter amount from Form IT-360.1, line 18, column B;\n\u2003 also enter this amount on Form IT-216, line 29..................................... 10",
    )
    cite_sec_16_10 = instruction(
        "ny.source_documents.it216i_2025.section_0016",
        "Line 10 – Part-year New York City residents must also enter this\namount on Form IT-216, line 29.",
    )

    nyc_res_inc = semantic_value(
        context,
        "federal_adjusted_gross_income_nyc_resident_period",
        type="money",
    )
    if nyc_res_inc is None:
        return no_value(evidence=[cite_ws2_part_year, cite_form])

    line_23 = field(
        context,
        "ny.source_documents.it216_2025_fill_in.page_2.field_13",
        type="money",
    )
    if line_23 is None or line_23 <= dollars(0):
        return no_value(evidence=[cite_form_header, cite_caution, cite_form])

    line_9 = field(
        context,
        "ny.source_documents.it216_2025_fill_in.page_1.field_68",
        type="money",
    )
    if line_9 is None or line_9 > dollars(30000):
        return no_value(evidence=[cite_form_header, cite_caution, cite_form])

    line_14 = field(
        context,
        "ny.source_documents.it216_2025_fill_in.page_2.field_4",
        type="money",
    )
    if line_14 is None or line_14 <= dollars(0):
        return no_value(evidence=[cite_ws2_1, cite_form])

    line_3a = field(
        context,
        "ny.source_documents.it216_2025_fill_in.page_1.field_60",
        type="money",
    )
    if line_3a is None or line_3a <= dollars(0):
        return no_value(evidence=[cite_ws2_3, cite_form])

    ratio_4 = round_rate(line_23 / line_3a, 4)
    if ratio_4 > 1.0:
        ratio_4 = 1.0

    ws2_5 = line_14 * ratio_4

    limitation_rate = lookup(
        context,
        "ny.formit216.nyc_credit_limitation_table",
        keys=[line_9],
        type="rate",
        column="limitation_rate",
    )
    if limitation_rate is None or limitation_rate <= 0.0:
        return no_value(evidence=[cite_ws2_6, cite_form])

    ws2_7 = ws2_5 * limitation_rate

    it203_tax = semantic_value(
        context,
        "tax_less_household_credit",
        type="money",
    )
    if it203_tax is not None:
        tax_liability = semantic_value(
            context,
            "part_year_nyc_resident_tax",
            type="money",
            blank="zero",
        )
    else:
        tax_liability = semantic_value(
            context,
            "total_nyc_taxes",
            type="money",
            blank="zero",
        )

    ws2_8 = min(tax_liability, ws2_7)
    if ws2_8 >= ws2_7:
        return no_value(evidence=[cite_ws2_8, cite_ws2_9, cite_form])

    ws2_10 = nyc_res_inc
    return value(
        ws2_10,
        evidence=[
            cite_form,
            cite_form_header,
            cite_ws2_1,
            cite_ws2_2,
            cite_ws2_3,
            cite_ws2_4,
            cite_ws2_5,
            cite_ws2_6,
            cite_ws2_7,
            cite_ws2_part_year,
            cite_ws2_8,
            cite_ws2_9,
            cite_ws2_10,
            cite_sec_16_10,
        ],
    )

@field_rule(
    target="ny.source_documents.it216_2025_fill_in.page_2.field_20",
    type="money",
    mode="calculated",
    provides="worksheet_2_line_11_amount",
)
def worksheet_2_line_11_amount_line_30(context):
    cite_form = embedded(
        "30 Enter the amount from Worksheet 2, line 11\u2009.......................................................................................... 30"
    )
    cite_form_header = embedded(
        "If you were a resident of New York City at any time during the tax year and your federal adjusted gross income\nis $30,000 or less (see Note under New York City credit on page 1 of the instructions) and you listed a child under\n4 years old as of December 31, on line 3, complete line 23 and see page 5 of the instructions."
    )
    cite_caution = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "Caution: If your FAGI is over $30,000 (see Note under New York City credit on page 1) or you have no children under 4 years old,\n\nstop; you do not qualify for the New York City child and dependent care credit.",
    )
    cite_ws2_1 = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "1 Amount from line 14 on Form IT-216...................................................................................................... 1",
    )
    cite_ws2_2 = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "2 Amount from line 23 on Form IT-216......................................................... 2",
    )
    cite_ws2_3 = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "3 Amount from line 3a on Form IT-216......................................................... 3",
    )
    cite_ws2_4 = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "4 Divide line 2 by line 3 (round the result to the fourth decimal place).\n\u2003 This amount cannot exceed 100% (1.0000)....................................................................................... 4",
    )
    cite_ws2_5 = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "5 Multiply line 1 by line 4........................................................................................................................... 5",
    )
    cite_ws2_6 = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "6 Enter decimal amount as shown in the New York City child and dependent care credit\n\u2003 limitation table on the bottom of page 7.............................................................................................. 6",
    )
    cite_ws2_7 = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "7 Multiply line 5 by line 6........................................................................................................................... 7",
    )
    cite_ws2_part_year = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "Part-year New York City residents must complete lines 8-13.",
    )
    cite_ws2_8 = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "8 Enter amount from Form IT-201, line 52 or Form IT-203, line 51 or line 7 above – whichever is less\n\u2003 (if you and your spouse are required to calculate your New York City taxes separately,\n\u2003 see instructions below). This is your nonrefundable credit................................................................. 8",
    )
    cite_ws2_9 = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "9 Subtract line 8 from line 7. If line 8 is equal to line 7, stop; you do not have a refundable portion........ 9",
    )
    cite_ws2_11 = instruction(
        "ny.source_documents.it216i_2025.section_0014",
        "11 Enter the amount from Form IT-360.1, line 18, column A;\n\u2003 also enter this amount on Form IT-216, line 30..................................... 11",
    )
    cite_sec_16_11 = instruction(
        "ny.source_documents.it216i_2025.section_0016",
        "Line 11 \u2013 Part-year New York City residents must also enter this\namount on Form IT-216, line 30.",
    )

    nyc_res_inc = semantic_value(
        context,
        "federal_adjusted_gross_income_nyc_resident_period",
        type="money",
    )
    if nyc_res_inc is None:
        return no_value(evidence=[cite_ws2_part_year, cite_form])

    line_23 = field(
        context,
        "ny.source_documents.it216_2025_fill_in.page_2.field_13",
        type="money",
    )
    if line_23 is None or line_23 <= dollars(0):
        return no_value(evidence=[cite_form_header, cite_caution, cite_form])

    line_9 = field(
        context,
        "ny.source_documents.it216_2025_fill_in.page_1.field_68",
        type="money",
    )
    if line_9 is None or line_9 > dollars(30000):
        return no_value(evidence=[cite_form_header, cite_caution, cite_form])

    line_14 = field(
        context,
        "ny.source_documents.it216_2025_fill_in.page_2.field_4",
        type="money",
    )
    if line_14 is None or line_14 <= dollars(0):
        return no_value(evidence=[cite_ws2_1, cite_form])

    line_3a = field(
        context,
        "ny.source_documents.it216_2025_fill_in.page_1.field_60",
        type="money",
    )
    if line_3a is None or line_3a <= dollars(0):
        return no_value(evidence=[cite_ws2_3, cite_form])

    ratio_4 = round_rate(line_23 / line_3a, 4)
    if ratio_4 > 1.0:
        ratio_4 = 1.0

    ws2_5 = line_14 * ratio_4

    limitation_rate = lookup(
        context,
        "ny.formit216.nyc_credit_limitation_table",
        keys=[line_9],
        type="rate",
        column="limitation_rate",
    )
    if limitation_rate is None or limitation_rate <= 0.0:
        return no_value(evidence=[cite_ws2_6, cite_form])

    ws2_7 = ws2_5 * limitation_rate

    it203_tax = semantic_value(
        context,
        "tax_less_household_credit",
        type="money",
    )
    if it203_tax is not None:
        tax_liability = semantic_value(
            context,
            "part_year_nyc_resident_tax",
            type="money",
            blank="zero",
        )
    else:
        tax_liability = semantic_value(
            context,
            "total_nyc_taxes",
            type="money",
            blank="zero",
        )

    ws2_8 = min(tax_liability, ws2_7)
    if ws2_8 >= ws2_7:
        return no_value(evidence=[cite_ws2_8, cite_ws2_9, cite_form])

    all_sources_inc = semantic_value(
        context,
        "federal_adjusted_gross_income_all_sources",
        type="money",
    )
    if all_sources_inc is None:
        return no_value(evidence=[cite_ws2_11, cite_form])

    ws2_11 = all_sources_inc
    return value(
        ws2_11,
        evidence=[
            cite_form,
            cite_form_header,
            cite_ws2_1,
            cite_ws2_2,
            cite_ws2_3,
            cite_ws2_4,
            cite_ws2_5,
            cite_ws2_6,
            cite_ws2_7,
            cite_ws2_part_year,
            cite_ws2_8,
            cite_ws2_9,
            cite_ws2_11,
            cite_sec_16_11,
        ],
    )
