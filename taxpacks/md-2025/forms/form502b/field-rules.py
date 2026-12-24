@field_rule(target="md.source_documents.2025_form_502b.page_1.field_1", type="text", mode="user_entry")
def taxpayer_social_security_number(context):
    ssn = fact(context, "taxpayer_ssn", type="text", label="Your Social Security Number")
    return value(ssn, evidence=[embedded("Your Social Security Number")])

@field_rule(target="md.source_documents.2025_form_502b.page_1.field_2", type="text", mode="user_entry")
def spouse_social_security_number(context):
    spouse_ssn = fact(context, "spouse_ssn", type="text", label="Spouse's Social Security Number")
    return value(spouse_ssn, evidence=[embedded("Spouse's Social Security Number")])

@field_rule(target="md.source_documents.2025_form_502b.page_1.field_3", type="text", mode="user_entry")
def taxpayer_first_name(context):
    first_name = fact(context, "taxpayer_first_name", type="text", label="Your First Name")
    return value(first_name, evidence=[embedded("Your First Name")])

@field_rule(target="md.source_documents.2025_form_502b.page_1.field_4", type="text", mode="user_entry")
def taxpayer_middle_initial(context):
    mi = fact(context, "taxpayer_middle_initial", type="text", label="MI")
    return value(mi, evidence=[embedded("MI")])

@field_rule(target="md.source_documents.2025_form_502b.page_1.field_5", type="text", mode="user_entry")
def taxpayer_last_name(context):
    last_name = fact(context, "taxpayer_last_name", type="text", label="Your Last Name")
    return value(last_name, evidence=[embedded("Your Last Name")])

@field_rule(target="md.source_documents.2025_form_502b.page_1.field_6", type="text", mode="user_entry")
def spouse_first_name(context):
    first_name = fact(context, "spouse_first_name", type="text", label="Spouse's First Name")
    return value(first_name, evidence=[embedded("Spouse's First Name")])

@field_rule(target="md.source_documents.2025_form_502b.page_1.field_7", type="text", mode="user_entry")
def spouse_middle_initial(context):
    mi = fact(context, "spouse_middle_initial", type="text", label="MI")
    return value(mi, evidence=[embedded("MI")])

@field_rule(target="md.source_documents.2025_form_502b.page_1.field_8", type="text", mode="user_entry")
def spouse_last_name(context):
    last_name = fact(context, "spouse_last_name", type="text", label="Spouse's Last Name")
    return value(last_name, evidence=[embedded("Spouse's Last Name")])

@field_rule(target="md.source_documents.2025_form_502b.page_1.field_9", type="whole_number", mode="calculated", provides="regular_dependents_count")
def regular_dependents_count(context):
    source = embedded("1. Enter the total number checked below for Regular dependents (4). . . . . . . . . . . . . . .")
    total = 0
    for fid in (
        "md.source_documents.2025_form_502b.page_1.field_17",
        "md.source_documents.2025_form_502b.page_1.field_26",
        "md.source_documents.2025_form_502b.page_1.field_35",
        "md.source_documents.2025_form_502b.page_1.field_44",
        "md.source_documents.2025_form_502b.page_1.field_53",
        "md.source_documents.2025_form_502b.page_2.field_8",
        "md.source_documents.2025_form_502b.page_2.field_17",
        "md.source_documents.2025_form_502b.page_2.field_26",
        "md.source_documents.2025_form_502b.page_2.field_35",
        "md.source_documents.2025_form_502b.page_2.field_44",
        "md.source_documents.2025_form_502b.page_2.field_53",
        "md.source_documents.2025_form_502b.page_2.field_62",
    ):
        if field(context, fid, type="boolean"):
            total = total + 1
    if total > 0:
        return value(total, evidence=[source])
    return no_value(evidence=[source])

@field_rule(target="md.source_documents.2025_form_502b.page_1.field_10", type="whole_number", mode="calculated", provides="dependents_age_65_or_over_count")
def dependents_age_65_or_over_count(context):
    source = embedded("2. Enter the total number checked below for dependents 65 or over (5) . . . . . . . . . . . . . .")
    total = 0
    if fact(context, "dependent_is_age_65_or_over.dependent_1", type="boolean", label="65 or over"):
        total = total + 1
    if fact(context, "dependent_is_age_65_or_over.dependent_2", type="boolean", label="65 or over"):
        total = total + 1
    if fact(context, "dependent_is_age_65_or_over.dependent_3", type="boolean", label="65 or over"):
        total = total + 1
    if fact(context, "dependent_is_age_65_or_over.dependent_4", type="boolean", label="65 or over"):
        total = total + 1
    if fact(context, "dependent_is_age_65_or_over.dependent_5", type="boolean", label="65 or over"):
        total = total + 1
    if fact(context, "dependent_is_age_65_or_over.dependent_6", type="boolean", label="65 or over"):
        total = total + 1
    if fact(context, "dependent_is_age_65_or_over.dependent_7", type="boolean", label="65 or over"):
        total = total + 1
    if fact(context, "dependent_is_age_65_or_over.dependent_8", type="boolean", label="65 or over"):
        total = total + 1
    if fact(context, "dependent_is_age_65_or_over.dependent_9", type="boolean", label="65 or over"):
        total = total + 1
    if fact(context, "dependent_is_age_65_or_over.dependent_10", type="boolean", label="65 or over"):
        total = total + 1
    if fact(context, "dependent_is_age_65_or_over.dependent_11", type="boolean", label="65 or over"):
        total = total + 1
    if fact(context, "dependent_is_age_65_or_over.dependent_12", type="boolean", label="65 or over"):
        total = total + 1
    if total > 0:
        return value(total, evidence=[source])
    return no_value(evidence=[source])

@field_rule(target="md.source_documents.2025_form_502b.page_1.field_11", type="whole_number", mode="calculated", provides="total_dependent_exemptions")
def total_dependent_exemptions(context):
    line_1 = field(context, "md.source_documents.2025_form_502b.page_1.field_9", type="whole_number", blank="zero")
    line_2 = field(context, "md.source_documents.2025_form_502b.page_1.field_10", type="whole_number", blank="zero")
    source = embedded("3. Total dependent exemptions (Add Lines 1 and 2 and enter the total here and on Line (C) of the")
    total = line_1 + line_2
    if total > 0:
        return value(total, evidence=[source])
    return no_value(evidence=[source])

@field_rule(target="md.source_documents.2025_form_502b.page_1.field_12", type="text", mode="user_entry")
def dependent_1_first_name(context):
    first_name = fact(context, "dependent_first_name.dependent_1", type="text", label="First Name")
    return value(first_name, evidence=[embedded("First Name")])

@field_rule(target="md.source_documents.2025_form_502b.page_1.field_13", type="text", mode="user_entry")
def dependent_1_middle_initial(context):
    mi = fact(context, "dependent_middle_initial.dependent_1", type="text", label="MI")
    return value(mi, evidence=[embedded("MI")])

@field_rule(target="md.source_documents.2025_form_502b.page_1.field_14", type="text", mode="user_entry")
def dependent_1_last_name(context):
    last_name = fact(context, "dependent_last_name.dependent_1", type="text", label="Last Name")
    return value(last_name, evidence=[embedded("Last Name")])

@field_rule(target="md.source_documents.2025_form_502b.page_1.field_15", type="text", mode="user_entry")
def dependent_1_ssn(context):
    ssn = fact(context, "dependent_ssn.dependent_1", type="text", label="Social Security Number")
    return value(ssn, evidence=[embedded("Social Security Number")])

@field_rule(target="md.source_documents.2025_form_502b.page_1.field_16", type="text", mode="user_entry")
def dependent_1_relationship(context):
    relationship = fact(context, "dependent_relationship.dependent_1", type="text", label="Relationship")
    return value(relationship, evidence=[embedded("Relationship")])


@field_rule(
    target="md.source_documents.2025_form_502b.page_1.field_17",
    type="boolean",
    mode="calculated",
    provides="dependent_regular_checked.dependent_1",
)
def dependent_1_regular_checked(context):
    first_name = field(context, "md.source_documents.2025_form_502b.page_1.field_12", type="text")
    last_name = field(context, "md.source_documents.2025_form_502b.page_1.field_14", type="text")
    ssn = field(context, "md.source_documents.2025_form_502b.page_1.field_15", type="text")
    relationship = field(context, "md.source_documents.2025_form_502b.page_1.field_16", type="text")
    is_regular = fact(context, "dependent_is_regular.dependent_1", type="boolean", label="Regular")
    is_age_65_or_over = fact(context, "dependent_is_age_65_or_over.dependent_1", type="boolean", label="65 or over")
    form_ev = embedded("Dependents (If a dependent listed below is age 65 or over, check both 4 and 5.)")
    label_ev = embedded("Regular")
    instr_ev = instruction(
        "md.source_documents.2025_nonresident_booklet.section_0004",
        "If any other dependent claimed is 65 or over, you also receive an\nextra exemption of up to $3,200. Make sure you check both boxes.",
    )
    if first_name or last_name or ssn or relationship or is_age_65_or_over or is_regular:
        return value(boolean(True), evidence=[form_ev, label_ev, instr_ev])
    return no_value(evidence=[form_ev, label_ev, instr_ev])


@field_rule(target="md.source_documents.2025_form_502b.page_1.field_18", type="boolean", mode="user_entry")
def dependent_1_age_65_or_over(context):
    is_65_or_over = fact(context, "dependent_is_age_65_or_over.dependent_1", type="boolean", label="65 or over")
    return value(
        is_65_or_over,
        evidence=[
            embedded("65 or over"),
            instruction(
                "md.source_documents.2025_nonresident_booklet.section_0004",
                "If any other dependent claimed is 65 or over, you also receive an\nextra exemption of up to $3,200. Make sure you check both boxes.",
            ),
        ],
    )


@field_rule(target="md.source_documents.2025_form_502b.page_1.field_19", type="boolean", mode="user_entry")
def dependent_1_no_health_care_coverage(context):
    no_coverage = fact(
        context,
        "dependent_no_health_care_coverage.dependent_1",
        type="boolean",
        label="Check here if this dependent does not have health care coverage",
    )
    return value(
        no_coverage,
        evidence=[embedded("Check here\nif this dependent does\nnot have health care coverage")],
    )


@field_rule(target="md.source_documents.2025_form_502b.page_1.field_20", type="date", mode="user_entry")
def dependent_1_date_of_birth(context):
    dob = fact(context, "dependent_date_of_birth.dependent_1", type="date", label="DOB (MM/DD/YYYY)")
    return value(
        dob,
        evidence=[
            embedded("DOB (MM/DD/YYYY)"),
            embedded("Date of birth is REQUIRED."),
            instruction(
                "md.source_documents.2025_nonresident_booklet.section_0004",
                "You must provide the\ndate(s) of birth for all individuals listed on the 502B",
            ),
        ],
    )

@field_rule(target="md.source_documents.2025_form_502b.page_1.field_21", type="text", mode="user_entry")
def dependent_2_first_name(context):
    first_name = fact(context, "dependent_first_name.dependent_2", type="text", label="First Name")
    return value(first_name, evidence=[embedded("First Name")])

@field_rule(target="md.source_documents.2025_form_502b.page_1.field_22", type="text", mode="user_entry")
def dependent_2_middle_initial(context):
    mi = fact(context, "dependent_middle_initial.dependent_2", type="text", label="MI")
    return value(mi, evidence=[embedded("MI")])

@field_rule(target="md.source_documents.2025_form_502b.page_1.field_23", type="text", mode="user_entry")
def dependent_2_last_name(context):
    last_name = fact(context, "dependent_last_name.dependent_2", type="text", label="Last Name")
    return value(last_name, evidence=[embedded("Last Name")])

@field_rule(target="md.source_documents.2025_form_502b.page_1.field_24", type="text", mode="user_entry")
def dependent_2_ssn(context):
    ssn = fact(context, "dependent_ssn.dependent_2", type="text", label="Social Security Number")
    return value(ssn, evidence=[embedded("Social Security Number")])

@field_rule(target="md.source_documents.2025_form_502b.page_1.field_25", type="text", mode="user_entry")
def dependent_2_relationship(context):
    rel = fact(context, "dependent_relationship.dependent_2", type="text", label="Relationship")
    return value(rel, evidence=[embedded("Relationship")])

@field_rule(
    target="md.source_documents.2025_form_502b.page_1.field_26",
    type="boolean",
    mode="calculated",
    provides="dependent_regular_checked.dependent_2",
)
def dependent_2_regular_checked(context):
    first_name = field(context, "md.source_documents.2025_form_502b.page_1.field_21", type="text")
    last_name = field(context, "md.source_documents.2025_form_502b.page_1.field_23", type="text")
    ssn = field(context, "md.source_documents.2025_form_502b.page_1.field_24", type="text")
    relationship = field(context, "md.source_documents.2025_form_502b.page_1.field_25", type="text")
    is_regular = fact(context, "dependent_is_regular.dependent_2", type="boolean", label="Regular")
    is_age_65_or_over = fact(context, "dependent_is_age_65_or_over.dependent_2", type="boolean", label="65 or over")
    form_ev = embedded("Dependents (If a dependent listed below is age 65 or over, check both 4 and 5.)")
    label_ev = embedded("Regular")
    instr_ev = instruction(
        "md.source_documents.2025_nonresident_booklet.section_0004",
        "If any other dependent claimed is 65 or over, you also receive an\nextra exemption of up to $3,200. Make sure you check both boxes.",
    )
    if first_name or last_name or ssn or relationship or is_age_65_or_over or is_regular:
        return value(boolean(True), evidence=[form_ev, label_ev, instr_ev])
    return no_value(evidence=[form_ev, label_ev, instr_ev])


@field_rule(target="md.source_documents.2025_form_502b.page_1.field_27", type="boolean", mode="user_entry")
def dependent_2_age_65_or_over(context):
    is_65_or_over = fact(context, "dependent_is_age_65_or_over.dependent_2", type="boolean", label="65 or over")
    return value(
        is_65_or_over,
        evidence=[
            embedded("65 or over"),
            instruction(
                "md.source_documents.2025_nonresident_booklet.section_0004",
                "If any other dependent claimed is 65 or over, you also receive an\nextra exemption of up to $3,200. Make sure you check both boxes.",
            ),
        ],
    )


@field_rule(target="md.source_documents.2025_form_502b.page_1.field_28", type="boolean", mode="user_entry")
def dependent_2_no_health_care_coverage(context):
    no_coverage = fact(
        context,
        "dependent_no_health_care_coverage.dependent_2",
        type="boolean",
        label="Check here if this dependent does not have health care coverage",
    )
    return value(
        no_coverage,
        evidence=[embedded("Check here\nif this dependent does\nnot have health care coverage")],
    )


@field_rule(target="md.source_documents.2025_form_502b.page_1.field_29", type="date", mode="user_entry")
def dependent_2_date_of_birth(context):
    dob = fact(context, "dependent_date_of_birth.dependent_2", type="date", label="DOB (MM/DD/YYYY)")
    return value(
        dob,
        evidence=[
            embedded("DOB (MM/DD/YYYY)"),
            embedded("Date of birth is REQUIRED."),
            instruction(
                "md.source_documents.2025_nonresident_booklet.section_0004",
                "You must provide the\ndate(s) of birth for all individuals listed on the 502B",
            ),
        ],
    )

@field_rule(target="md.source_documents.2025_form_502b.page_1.field_30", type="text", mode="user_entry")
def dependent_3_first_name(context):
    first_name = fact(context, "dependent_first_name.dependent_3", type="text", label="First Name")
    return value(first_name, evidence=[embedded("First Name")])

@field_rule(target="md.source_documents.2025_form_502b.page_1.field_31", type="text", mode="user_entry")
def dependent_3_middle_initial(context):
    mi = fact(context, "dependent_middle_initial.dependent_3", type="text", label="MI")
    return value(mi, evidence=[embedded("MI")])

@field_rule(target="md.source_documents.2025_form_502b.page_1.field_32", type="text", mode="user_entry")
def dependent_3_last_name(context):
    last_name = fact(context, "dependent_last_name.dependent_3", type="text", label="Last Name")
    return value(last_name, evidence=[embedded("Last Name")])

@field_rule(target="md.source_documents.2025_form_502b.page_1.field_33", type="text", mode="user_entry")
def dependent_3_ssn(context):
    ssn = fact(context, "dependent_ssn.dependent_3", type="text", label="Social Security Number")
    return value(ssn, evidence=[embedded("Social Security Number")])

@field_rule(target="md.source_documents.2025_form_502b.page_1.field_34", type="text", mode="user_entry")
def dependent_3_relationship(context):
    rel = fact(context, "dependent_relationship.dependent_3", type="text", label="Relationship")
    return value(rel, evidence=[embedded("Relationship")])

@field_rule(
    target="md.source_documents.2025_form_502b.page_1.field_35",
    type="boolean",
    mode="calculated",
    provides="dependent_regular_checked.dependent_3",
)
def dependent_3_regular_checked(context):
    first_name = field(context, "md.source_documents.2025_form_502b.page_1.field_30", type="text")
    last_name = field(context, "md.source_documents.2025_form_502b.page_1.field_32", type="text")
    ssn = field(context, "md.source_documents.2025_form_502b.page_1.field_33", type="text")
    relationship = field(context, "md.source_documents.2025_form_502b.page_1.field_34", type="text")
    is_regular = fact(context, "dependent_is_regular.dependent_3", type="boolean", label="Regular")
    is_age_65_or_over = fact(context, "dependent_is_age_65_or_over.dependent_3", type="boolean", label="65 or over")
    form_ev = embedded("Dependents (If a dependent listed below is age 65 or over, check both 4 and 5.)")
    label_ev = embedded("Regular")
    instr_ev = instruction(
        "md.source_documents.2025_nonresident_booklet.section_0004",
        "If any other dependent claimed is 65 or over, you also receive an\nextra exemption of up to $3,200. Make sure you check both boxes.",
    )
    if first_name or last_name or ssn or relationship or is_age_65_or_over or is_regular:
        return value(boolean(True), evidence=[form_ev, label_ev, instr_ev])
    return no_value(evidence=[form_ev, label_ev, instr_ev])


@field_rule(target="md.source_documents.2025_form_502b.page_1.field_36", type="boolean", mode="user_entry")
def dependent_3_age_65_or_over(context):
    is_65_or_over = fact(context, "dependent_is_age_65_or_over.dependent_3", type="boolean", label="65 or over")
    return value(
        is_65_or_over,
        evidence=[
            embedded("65 or over"),
            instruction(
                "md.source_documents.2025_nonresident_booklet.section_0004",
                "If any other dependent claimed is 65 or over, you also receive an\nextra exemption of up to $3,200. Make sure you check both boxes.",
            ),
        ],
    )


@field_rule(target="md.source_documents.2025_form_502b.page_1.field_37", type="boolean", mode="user_entry")
def dependent_3_no_health_care_coverage(context):
    no_coverage = fact(
        context,
        "dependent_no_health_care_coverage.dependent_3",
        type="boolean",
        label="Check here if this dependent does not have health care coverage",
    )
    return value(
        no_coverage,
        evidence=[embedded("Check here\nif this dependent does\nnot have health care coverage")],
    )


@field_rule(target="md.source_documents.2025_form_502b.page_1.field_38", type="date", mode="user_entry")
def dependent_3_date_of_birth(context):
    dob = fact(context, "dependent_date_of_birth.dependent_3", type="date", label="DOB (MM/DD/YYYY)")
    return value(
        dob,
        evidence=[
            embedded("DOB (MM/DD/YYYY)"),
            embedded("Date of birth is REQUIRED."),
            instruction(
                "md.source_documents.2025_nonresident_booklet.section_0004",
                "You must provide the\ndate(s) of birth for all individuals listed on the 502B",
            ),
        ],
    )

@field_rule(target="md.source_documents.2025_form_502b.page_1.field_39", type="text", mode="user_entry")
def dependent_4_first_name(context):
    first_name = fact(context, "dependent_first_name.dependent_4", type="text", label="First Name")
    return value(first_name, evidence=[embedded("First Name")])

@field_rule(target="md.source_documents.2025_form_502b.page_1.field_40", type="text", mode="user_entry")
def dependent_4_middle_initial(context):
    mi = fact(context, "dependent_middle_initial.dependent_4", type="text", label="MI")
    return value(mi, evidence=[embedded("MI")])

@field_rule(target="md.source_documents.2025_form_502b.page_1.field_41", type="text", mode="user_entry")
def dependent_4_last_name(context):
    last_name = fact(context, "dependent_last_name.dependent_4", type="text", label="Last Name")
    return value(last_name, evidence=[embedded("Last Name")])

@field_rule(target="md.source_documents.2025_form_502b.page_1.field_42", type="text", mode="user_entry")
def dependent_4_ssn(context):
    ssn = fact(context, "dependent_ssn.dependent_4", type="text", label="Social Security Number")
    return value(ssn, evidence=[embedded("Social Security Number")])

@field_rule(target="md.source_documents.2025_form_502b.page_1.field_43", type="text", mode="user_entry")
def dependent_4_relationship(context):
    rel = fact(context, "dependent_relationship.dependent_4", type="text", label="Relationship")
    return value(rel, evidence=[embedded("Relationship")])

@field_rule(
    target="md.source_documents.2025_form_502b.page_1.field_44",
    type="boolean",
    mode="calculated",
    provides="dependent_regular_checked.dependent_4",
)
def dependent_4_regular_checked(context):
    first_name = field(context, "md.source_documents.2025_form_502b.page_1.field_39", type="text")
    last_name = field(context, "md.source_documents.2025_form_502b.page_1.field_41", type="text")
    ssn = field(context, "md.source_documents.2025_form_502b.page_1.field_42", type="text")
    relationship = field(context, "md.source_documents.2025_form_502b.page_1.field_43", type="text")
    is_regular = fact(context, "dependent_is_regular.dependent_4", type="boolean", label="Regular")
    is_age_65_or_over = fact(context, "dependent_is_age_65_or_over.dependent_4", type="boolean", label="65 or over")
    form_ev = embedded("Dependents (If a dependent listed below is age 65 or over, check both 4 and 5.)")
    label_ev = embedded("Regular")
    instr_ev = instruction(
        "md.source_documents.2025_nonresident_booklet.section_0004",
        "If any other dependent claimed is 65 or over, you also receive an\nextra exemption of up to $3,200. Make sure you check both boxes.",
    )
    if first_name or last_name or ssn or relationship or is_age_65_or_over or is_regular:
        return value(boolean(True), evidence=[form_ev, label_ev, instr_ev])
    return no_value(evidence=[form_ev, label_ev, instr_ev])


@field_rule(target="md.source_documents.2025_form_502b.page_1.field_45", type="boolean", mode="user_entry")
def dependent_4_age_65_or_over(context):
    is_65_or_over = fact(context, "dependent_is_age_65_or_over.dependent_4", type="boolean", label="65 or over")
    return value(
        is_65_or_over,
        evidence=[
            embedded("65 or over"),
            instruction(
                "md.source_documents.2025_nonresident_booklet.section_0004",
                "If any other dependent claimed is 65 or over, you also receive an\nextra exemption of up to $3,200. Make sure you check both boxes.",
            ),
        ],
    )


@field_rule(target="md.source_documents.2025_form_502b.page_1.field_46", type="boolean", mode="user_entry")
def dependent_4_no_health_care_coverage(context):
    no_coverage = fact(
        context,
        "dependent_no_health_care_coverage.dependent_4",
        type="boolean",
        label="Check here if this dependent does not have health care coverage",
    )
    return value(
        no_coverage,
        evidence=[embedded("Check here\nif this dependent does\nnot have health care coverage")],
    )


@field_rule(target="md.source_documents.2025_form_502b.page_1.field_47", type="date", mode="user_entry")
def dependent_4_date_of_birth(context):
    dob = fact(context, "dependent_date_of_birth.dependent_4", type="date", label="DOB (MM/DD/YYYY)")
    return value(
        dob,
        evidence=[
            embedded("DOB (MM/DD/YYYY)"),
            embedded("Date of birth is REQUIRED."),
            instruction(
                "md.source_documents.2025_nonresident_booklet.section_0004",
                "You must provide the\ndate(s) of birth for all individuals listed on the 502B",
            ),
        ],
    )

@field_rule(target="md.source_documents.2025_form_502b.page_1.field_48", type="text", mode="user_entry")
def dependent_5_first_name(context):
    first_name = fact(context, "dependent_first_name.dependent_5", type="text", label="First Name")
    return value(first_name, evidence=[embedded("First Name")])

@field_rule(target="md.source_documents.2025_form_502b.page_1.field_49", type="text", mode="user_entry")
def dependent_5_middle_initial(context):
    mi = fact(context, "dependent_middle_initial.dependent_5", type="text", label="MI")
    return value(mi, evidence=[embedded("MI")])

@field_rule(target="md.source_documents.2025_form_502b.page_1.field_50", type="text", mode="user_entry")
def dependent_5_last_name(context):
    last_name = fact(context, "dependent_last_name.dependent_5", type="text", label="Last Name")
    return value(last_name, evidence=[embedded("Last Name")])

@field_rule(target="md.source_documents.2025_form_502b.page_1.field_51", type="text", mode="user_entry")
def dependent_5_ssn(context):
    ssn = fact(context, "dependent_ssn.dependent_5", type="text", label="Social Security Number")
    return value(ssn, evidence=[embedded("Social Security Number")])

@field_rule(target="md.source_documents.2025_form_502b.page_1.field_52", type="text", mode="user_entry")
def dependent_5_relationship(context):
    rel = fact(context, "dependent_relationship.dependent_5", type="text", label="Relationship")
    return value(rel, evidence=[embedded("Relationship")])

@field_rule(
    target="md.source_documents.2025_form_502b.page_1.field_53",
    type="boolean",
    mode="calculated",
    provides="dependent_regular_checked.dependent_5",
)
def dependent_5_regular_checked(context):
    first_name = field(context, "md.source_documents.2025_form_502b.page_1.field_48", type="text")
    last_name = field(context, "md.source_documents.2025_form_502b.page_1.field_50", type="text")
    ssn = field(context, "md.source_documents.2025_form_502b.page_1.field_51", type="text")
    relationship = field(context, "md.source_documents.2025_form_502b.page_1.field_52", type="text")
    is_regular = fact(context, "dependent_is_regular.dependent_5", type="boolean", label="Regular")
    is_age_65_or_over = fact(context, "dependent_is_age_65_or_over.dependent_5", type="boolean", label="65 or over")
    form_ev = embedded("Dependents (If a dependent listed below is age 65 or over, check both 4 and 5.)")
    label_ev = embedded("Regular")
    instr_ev = instruction(
        "md.source_documents.2025_nonresident_booklet.section_0004",
        "If any other dependent claimed is 65 or over, you also receive an\nextra exemption of up to $3,200. Make sure you check both boxes.",
    )
    if first_name or last_name or ssn or relationship or is_age_65_or_over or is_regular:
        return value(boolean(True), evidence=[form_ev, label_ev, instr_ev])
    return no_value(evidence=[form_ev, label_ev, instr_ev])


@field_rule(target="md.source_documents.2025_form_502b.page_1.field_54", type="boolean", mode="user_entry")
def dependent_5_age_65_or_over(context):
    is_65_or_over = fact(context, "dependent_is_age_65_or_over.dependent_5", type="boolean", label="65 or over")
    return value(
        is_65_or_over,
        evidence=[
            embedded("65 or over"),
            instruction(
                "md.source_documents.2025_nonresident_booklet.section_0004",
                "If any other dependent claimed is 65 or over, you also receive an\nextra exemption of up to $3,200. Make sure you check both boxes.",
            ),
        ],
    )


@field_rule(target="md.source_documents.2025_form_502b.page_1.field_55", type="boolean", mode="user_entry")
def dependent_5_no_health_care_coverage(context):
    no_coverage = fact(
        context,
        "dependent_no_health_care_coverage.dependent_5",
        type="boolean",
        label="Check here if this dependent does not have health care coverage",
    )
    return value(
        no_coverage,
        evidence=[embedded("Check here\nif this dependent does\nnot have health care coverage")],
    )


@field_rule(target="md.source_documents.2025_form_502b.page_1.field_56", type="date", mode="user_entry")
def dependent_5_date_of_birth(context):
    dob = fact(context, "dependent_date_of_birth.dependent_5", type="date", label="DOB (MM/DD/YYYY)")
    return value(
        dob,
        evidence=[
            embedded("DOB (MM/DD/YYYY)"),
            embedded("Date of birth is REQUIRED."),
            instruction(
                "md.source_documents.2025_nonresident_booklet.section_0004",
                "You must provide the\ndate(s) of birth for all individuals listed on the 502B",
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502b.page_2.field_1",
    type="text",
    mode="calculated",
    provides="form_502b_page_2_taxpayer_name",
)
def form_502b_page_2_taxpayer_name(context):
    first_name = field(context, "md.source_documents.2025_form_502b.page_1.field_3", type="text")
    middle_initial = field(context, "md.source_documents.2025_form_502b.page_1.field_4", type="text")
    last_name = field(context, "md.source_documents.2025_form_502b.page_1.field_5", type="text")
    source = embedded("Name")
    full_name = ""
    if first_name:
        full_name = first_name
    if middle_initial:
        if full_name:
            full_name = full_name + " " + middle_initial
        else:
            full_name = middle_initial
    if last_name:
        if full_name:
            full_name = full_name + " " + last_name
        else:
            full_name = last_name
    if full_name:
        return value(full_name, evidence=[source])
    return no_value(evidence=[source])

@field_rule(target="md.source_documents.2025_form_502b.page_2.field_2", type="text", mode="user_entry")
def taxpayer_ssn_page_2(context):
    ssn = fact(context, "taxpayer_ssn", type="text", label="Your Social Security Number")
    return value(ssn, evidence=[embedded("SSN")])

@field_rule(target="md.source_documents.2025_form_502b.page_2.field_3", type="text", mode="user_entry")
def dependent_6_first_name(context):
    first_name = fact(context, "dependent_first_name.dependent_6", type="text", label="First Name")
    return value(first_name, evidence=[embedded("First Name")])

@field_rule(target="md.source_documents.2025_form_502b.page_2.field_4", type="text", mode="user_entry")
def dependent_6_middle_initial(context):
    mi = fact(context, "dependent_middle_initial.dependent_6", type="text", label="MI")
    return value(mi, evidence=[embedded("MI")])

@field_rule(target="md.source_documents.2025_form_502b.page_2.field_5", type="text", mode="user_entry")
def dependent_6_last_name(context):
    last_name = fact(context, "dependent_last_name.dependent_6", type="text", label="Last Name")
    return value(last_name, evidence=[embedded("Last Name")])

@field_rule(target="md.source_documents.2025_form_502b.page_2.field_6", type="text", mode="user_entry")
def dependent_6_ssn(context):
    ssn = fact(context, "dependent_ssn.dependent_6", type="text", label="Social Security Number")
    return value(ssn, evidence=[embedded("Social Security Number")])

@field_rule(target="md.source_documents.2025_form_502b.page_2.field_7", type="text", mode="user_entry")
def dependent_6_relationship(context):
    relationship = fact(context, "dependent_relationship.dependent_6", type="text", label="Relationship")
    return value(relationship, evidence=[embedded("Relationship")])


@field_rule(
    target="md.source_documents.2025_form_502b.page_2.field_8",
    type="boolean",
    mode="calculated",
    provides="dependent_regular_checked.dependent_6",
)
def dependent_6_regular_checked(context):
    first_name = field(context, "md.source_documents.2025_form_502b.page_2.field_3", type="text")
    last_name = field(context, "md.source_documents.2025_form_502b.page_2.field_5", type="text")
    ssn = field(context, "md.source_documents.2025_form_502b.page_2.field_6", type="text")
    relationship = field(context, "md.source_documents.2025_form_502b.page_2.field_7", type="text")
    is_regular = fact(context, "dependent_is_regular.dependent_6", type="boolean", label="Regular")
    is_age_65_or_over = fact(context, "dependent_is_age_65_or_over.dependent_6", type="boolean", label="65 or over")
    label_ev = embedded("Regular")
    instr_ev = instruction(
        "md.source_documents.2025_nonresident_booklet.section_0004",
        "If any other dependent claimed is 65 or over, you also receive an\nextra exemption of up to $3,200. Make sure you check both boxes.",
    )
    if first_name or last_name or ssn or relationship or is_age_65_or_over or is_regular:
        return value(boolean(True), evidence=[label_ev, instr_ev])
    return no_value(evidence=[label_ev, instr_ev])


@field_rule(target="md.source_documents.2025_form_502b.page_2.field_9", type="boolean", mode="user_entry")
def dependent_6_age_65_or_over(context):
    is_65_or_over = fact(context, "dependent_is_age_65_or_over.dependent_6", type="boolean", label="65 or over")
    return value(
        is_65_or_over,
        evidence=[
            embedded("65 or over"),
            instruction(
                "md.source_documents.2025_nonresident_booklet.section_0004",
                "If any other dependent claimed is 65 or over, you also receive an\nextra exemption of up to $3,200. Make sure you check both boxes.",
            ),
        ],
    )


@field_rule(target="md.source_documents.2025_form_502b.page_2.field_10", type="boolean", mode="user_entry")
def dependent_6_no_health_care_coverage(context):
    no_coverage = fact(
        context,
        "dependent_no_health_care_coverage.dependent_6",
        type="boolean",
        label="Check here if this dependent does not have health care coverage",
    )
    return value(
        no_coverage,
        evidence=[embedded("Check here\nif this dependent does\nnot have health care coverage")],
    )


@field_rule(target="md.source_documents.2025_form_502b.page_2.field_11", type="date", mode="user_entry")
def dependent_6_date_of_birth(context):
    dob = fact(context, "dependent_date_of_birth.dependent_6", type="date", label="DOB (MM/DD/YYYY)")
    return value(
        dob,
        evidence=[
            embedded("DOB (MM/DD/YYYY)"),
            embedded("Date of birth is REQUIRED."),
            instruction(
                "md.source_documents.2025_nonresident_booklet.section_0004",
                "You must provide the\ndate(s) of birth for all individuals listed on the 502B",
            ),
        ],
    )

@field_rule(target="md.source_documents.2025_form_502b.page_2.field_12", type="text", mode="user_entry")
def dependent_7_first_name(context):
    first_name = fact(context, "dependent_first_name.dependent_7", type="text", label="First Name")
    return value(first_name, evidence=[embedded("First Name")])

@field_rule(target="md.source_documents.2025_form_502b.page_2.field_13", type="text", mode="user_entry")
def dependent_7_middle_initial(context):
    mi = fact(context, "dependent_middle_initial.dependent_7", type="text", label="MI")
    return value(mi, evidence=[embedded("MI")])

@field_rule(target="md.source_documents.2025_form_502b.page_2.field_14", type="text", mode="user_entry")
def dependent_7_last_name(context):
    last_name = fact(context, "dependent_last_name.dependent_7", type="text", label="Last Name")
    return value(last_name, evidence=[embedded("Last Name")])

@field_rule(target="md.source_documents.2025_form_502b.page_2.field_15", type="text", mode="user_entry")
def dependent_7_ssn(context):
    ssn = fact(context, "dependent_ssn.dependent_7", type="text", label="Social Security Number")
    return value(ssn, evidence=[embedded("Social Security Number")])

@field_rule(target="md.source_documents.2025_form_502b.page_2.field_16", type="text", mode="user_entry")
def dependent_7_relationship(context):
    rel = fact(context, "dependent_relationship.dependent_7", type="text", label="Relationship")
    return value(rel, evidence=[embedded("Relationship")])

@field_rule(
    target="md.source_documents.2025_form_502b.page_2.field_17",
    type="boolean",
    mode="calculated",
    provides="dependent_regular_checked.dependent_7",
)
def dependent_7_regular_checked(context):
    first_name = field(context, "md.source_documents.2025_form_502b.page_2.field_12", type="text")
    last_name = field(context, "md.source_documents.2025_form_502b.page_2.field_14", type="text")
    ssn = field(context, "md.source_documents.2025_form_502b.page_2.field_15", type="text")
    relationship = field(context, "md.source_documents.2025_form_502b.page_2.field_16", type="text")
    is_regular = fact(context, "dependent_is_regular.dependent_7", type="boolean", label="Regular")
    is_age_65_or_over = fact(context, "dependent_is_age_65_or_over.dependent_7", type="boolean", label="65 or over")
    label_ev = embedded("Regular")
    instr_ev = instruction(
        "md.source_documents.2025_nonresident_booklet.section_0004",
        "If any other dependent claimed is 65 or over, you also receive an\nextra exemption of up to $3,200. Make sure you check both boxes.",
    )
    if first_name or last_name or ssn or relationship or is_age_65_or_over or is_regular:
        return value(boolean(True), evidence=[label_ev, instr_ev])
    return no_value(evidence=[label_ev, instr_ev])


@field_rule(target="md.source_documents.2025_form_502b.page_2.field_18", type="boolean", mode="user_entry")
def dependent_7_age_65_or_over(context):
    is_65_or_over = fact(context, "dependent_is_age_65_or_over.dependent_7", type="boolean", label="65 or over")
    return value(
        is_65_or_over,
        evidence=[
            embedded("65 or over"),
            instruction(
                "md.source_documents.2025_nonresident_booklet.section_0004",
                "If any other dependent claimed is 65 or over, you also receive an\nextra exemption of up to $3,200. Make sure you check both boxes.",
            ),
        ],
    )


@field_rule(target="md.source_documents.2025_form_502b.page_2.field_19", type="boolean", mode="user_entry")
def dependent_7_no_health_care_coverage(context):
    no_coverage = fact(
        context,
        "dependent_no_health_care_coverage.dependent_7",
        type="boolean",
        label="Check here if this dependent does not have health care coverage",
    )
    return value(
        no_coverage,
        evidence=[embedded("Check here\nif this dependent does\nnot have health care coverage")],
    )


@field_rule(target="md.source_documents.2025_form_502b.page_2.field_20", type="date", mode="user_entry")
def dependent_7_date_of_birth(context):
    dob = fact(context, "dependent_date_of_birth.dependent_7", type="date", label="DOB (MM/DD/YYYY)")
    return value(
        dob,
        evidence=[
            embedded("DOB (MM/DD/YYYY)"),
            embedded("Date of birth is REQUIRED."),
            instruction(
                "md.source_documents.2025_nonresident_booklet.section_0004",
                "You must provide the\ndate(s) of birth for all individuals listed on the 502B",
            ),
        ],
    )

@field_rule(target="md.source_documents.2025_form_502b.page_2.field_21", type="text", mode="user_entry")
def dependent_8_first_name(context):
    first_name = fact(context, "dependent_first_name.dependent_8", type="text", label="First Name")
    return value(first_name, evidence=[embedded("First Name")])

@field_rule(target="md.source_documents.2025_form_502b.page_2.field_22", type="text", mode="user_entry")
def dependent_8_middle_initial(context):
    mi = fact(context, "dependent_middle_initial.dependent_8", type="text", label="MI")
    return value(mi, evidence=[embedded("MI")])

@field_rule(target="md.source_documents.2025_form_502b.page_2.field_23", type="text", mode="user_entry")
def dependent_8_last_name(context):
    last_name = fact(context, "dependent_last_name.dependent_8", type="text", label="Last Name")
    return value(last_name, evidence=[embedded("Last Name")])

@field_rule(target="md.source_documents.2025_form_502b.page_2.field_24", type="text", mode="user_entry")
def dependent_8_ssn(context):
    ssn = fact(context, "dependent_ssn.dependent_8", type="text", label="Social Security Number")
    return value(ssn, evidence=[embedded("Social Security Number")])

@field_rule(target="md.source_documents.2025_form_502b.page_2.field_25", type="text", mode="user_entry")
def dependent_8_relationship(context):
    rel = fact(context, "dependent_relationship.dependent_8", type="text", label="Relationship")
    return value(rel, evidence=[embedded("Relationship")])

@field_rule(
    target="md.source_documents.2025_form_502b.page_2.field_26",
    type="boolean",
    mode="calculated",
    provides="dependent_regular_checked.dependent_8",
)
def dependent_8_regular_checked(context):
    first_name = field(context, "md.source_documents.2025_form_502b.page_2.field_21", type="text")
    last_name = field(context, "md.source_documents.2025_form_502b.page_2.field_23", type="text")
    ssn = field(context, "md.source_documents.2025_form_502b.page_2.field_24", type="text")
    relationship = field(context, "md.source_documents.2025_form_502b.page_2.field_25", type="text")
    is_regular = fact(context, "dependent_is_regular.dependent_8", type="boolean", label="Regular")
    is_age_65_or_over = fact(context, "dependent_is_age_65_or_over.dependent_8", type="boolean", label="65 or over")
    label_ev = embedded("Regular")
    instr_ev = instruction(
        "md.source_documents.2025_nonresident_booklet.section_0004",
        "If any other dependent claimed is 65 or over, you also receive an\nextra exemption of up to $3,200. Make sure you check both boxes.",
    )
    if first_name or last_name or ssn or relationship or is_age_65_or_over or is_regular:
        return value(boolean(True), evidence=[label_ev, instr_ev])
    return no_value(evidence=[label_ev, instr_ev])


@field_rule(target="md.source_documents.2025_form_502b.page_2.field_27", type="boolean", mode="user_entry")
def dependent_8_age_65_or_over(context):
    is_65_or_over = fact(context, "dependent_is_age_65_or_over.dependent_8", type="boolean", label="65 or over")
    return value(
        is_65_or_over,
        evidence=[
            embedded("65 or over"),
            instruction(
                "md.source_documents.2025_nonresident_booklet.section_0004",
                "If any other dependent claimed is 65 or over, you also receive an\nextra exemption of up to $3,200. Make sure you check both boxes.",
            ),
        ],
    )


@field_rule(target="md.source_documents.2025_form_502b.page_2.field_28", type="boolean", mode="user_entry")
def dependent_8_no_health_care_coverage(context):
    no_coverage = fact(
        context,
        "dependent_no_health_care_coverage.dependent_8",
        type="boolean",
        label="Check here if this dependent does not have health care coverage",
    )
    return value(
        no_coverage,
        evidence=[embedded("Check here\nif this dependent does\nnot have health care coverage")],
    )


@field_rule(target="md.source_documents.2025_form_502b.page_2.field_29", type="date", mode="user_entry")
def dependent_8_date_of_birth(context):
    dob = fact(context, "dependent_date_of_birth.dependent_8", type="date", label="DOB (MM/DD/YYYY)")
    return value(
        dob,
        evidence=[
            embedded("DOB (MM/DD/YYYY)"),
            embedded("Date of birth is REQUIRED."),
            instruction(
                "md.source_documents.2025_nonresident_booklet.section_0004",
                "You must provide the\ndate(s) of birth for all individuals listed on the 502B",
            ),
        ],
    )

@field_rule(target="md.source_documents.2025_form_502b.page_2.field_30", type="text", mode="user_entry")
def dependent_9_first_name(context):
    first_name = fact(context, "dependent_first_name.dependent_9", type="text", label="First Name")
    return value(first_name, evidence=[embedded("First Name")])

@field_rule(target="md.source_documents.2025_form_502b.page_2.field_31", type="text", mode="user_entry")
def dependent_9_middle_initial(context):
    mi = fact(context, "dependent_middle_initial.dependent_9", type="text", label="MI")
    return value(mi, evidence=[embedded("MI")])

@field_rule(target="md.source_documents.2025_form_502b.page_2.field_32", type="text", mode="user_entry")
def dependent_9_last_name(context):
    last_name = fact(context, "dependent_last_name.dependent_9", type="text", label="Last Name")
    return value(last_name, evidence=[embedded("Last Name")])

@field_rule(target="md.source_documents.2025_form_502b.page_2.field_33", type="text", mode="user_entry")
def dependent_9_ssn(context):
    ssn = fact(context, "dependent_ssn.dependent_9", type="text", label="Social Security Number")
    return value(ssn, evidence=[embedded("Social Security Number")])

@field_rule(target="md.source_documents.2025_form_502b.page_2.field_34", type="text", mode="user_entry")
def dependent_9_relationship(context):
    rel = fact(context, "dependent_relationship.dependent_9", type="text", label="Relationship")
    return value(rel, evidence=[embedded("Relationship")])

@field_rule(
    target="md.source_documents.2025_form_502b.page_2.field_35",
    type="boolean",
    mode="calculated",
    provides="dependent_regular_checked.dependent_9",
)
def dependent_9_regular_checked(context):
    first_name = field(context, "md.source_documents.2025_form_502b.page_2.field_30", type="text")
    last_name = field(context, "md.source_documents.2025_form_502b.page_2.field_32", type="text")
    ssn = field(context, "md.source_documents.2025_form_502b.page_2.field_33", type="text")
    relationship = field(context, "md.source_documents.2025_form_502b.page_2.field_34", type="text")
    is_regular = fact(context, "dependent_is_regular.dependent_9", type="boolean", label="Regular")
    is_age_65_or_over = fact(context, "dependent_is_age_65_or_over.dependent_9", type="boolean", label="65 or over")
    label_ev = embedded("Regular")
    instr_ev = instruction(
        "md.source_documents.2025_nonresident_booklet.section_0004",
        "If any other dependent claimed is 65 or over, you also receive an\nextra exemption of up to $3,200. Make sure you check both boxes.",
    )
    if first_name or last_name or ssn or relationship or is_age_65_or_over or is_regular:
        return value(boolean(True), evidence=[label_ev, instr_ev])
    return no_value(evidence=[label_ev, instr_ev])


@field_rule(target="md.source_documents.2025_form_502b.page_2.field_36", type="boolean", mode="user_entry")
def dependent_9_age_65_or_over(context):
    is_65_or_over = fact(context, "dependent_is_age_65_or_over.dependent_9", type="boolean", label="65 or over")
    return value(
        is_65_or_over,
        evidence=[
            embedded("65 or over"),
            instruction(
                "md.source_documents.2025_nonresident_booklet.section_0004",
                "If any other dependent claimed is 65 or over, you also receive an\nextra exemption of up to $3,200. Make sure you check both boxes.",
            ),
        ],
    )


@field_rule(target="md.source_documents.2025_form_502b.page_2.field_37", type="boolean", mode="user_entry")
def dependent_9_no_health_care_coverage(context):
    no_coverage = fact(
        context,
        "dependent_no_health_care_coverage.dependent_9",
        type="boolean",
        label="Check here if this dependent does not have health care coverage",
    )
    return value(
        no_coverage,
        evidence=[embedded("Check here\nif this dependent does\nnot have health care coverage")],
    )


@field_rule(target="md.source_documents.2025_form_502b.page_2.field_38", type="date", mode="user_entry")
def dependent_9_date_of_birth(context):
    dob = fact(context, "dependent_date_of_birth.dependent_9", type="date", label="DOB (MM/DD/YYYY)")
    return value(
        dob,
        evidence=[
            embedded("DOB (MM/DD/YYYY)"),
            embedded("Date of birth is REQUIRED."),
            instruction(
                "md.source_documents.2025_nonresident_booklet.section_0004",
                "You must provide the\ndate(s) of birth for all individuals listed on the 502B",
            ),
        ],
    )

@field_rule(target="md.source_documents.2025_form_502b.page_2.field_39", type="text", mode="user_entry")
def dependent_10_first_name(context):
    first_name = fact(context, "dependent_first_name.dependent_10", type="text", label="First Name")
    return value(first_name, evidence=[embedded("First Name")])

@field_rule(target="md.source_documents.2025_form_502b.page_2.field_40", type="text", mode="user_entry")
def dependent_10_middle_initial(context):
    mi = fact(context, "dependent_middle_initial.dependent_10", type="text", label="MI")
    return value(mi, evidence=[embedded("MI")])

@field_rule(target="md.source_documents.2025_form_502b.page_2.field_41", type="text", mode="user_entry")
def dependent_10_last_name(context):
    last_name = fact(context, "dependent_last_name.dependent_10", type="text", label="Last Name")
    return value(last_name, evidence=[embedded("Last Name")])

@field_rule(target="md.source_documents.2025_form_502b.page_2.field_42", type="text", mode="user_entry")
def dependent_10_ssn(context):
    ssn = fact(context, "dependent_ssn.dependent_10", type="text", label="Social Security Number")
    return value(ssn, evidence=[embedded("Social Security Number")])

@field_rule(target="md.source_documents.2025_form_502b.page_2.field_43", type="text", mode="user_entry")
def dependent_10_relationship(context):
    rel = fact(context, "dependent_relationship.dependent_10", type="text", label="Relationship")
    return value(rel, evidence=[embedded("Relationship")])

@field_rule(
    target="md.source_documents.2025_form_502b.page_2.field_44",
    type="boolean",
    mode="calculated",
    provides="dependent_regular_checked.dependent_10",
)
def dependent_10_regular_checked(context):
    first_name = field(context, "md.source_documents.2025_form_502b.page_2.field_39", type="text")
    last_name = field(context, "md.source_documents.2025_form_502b.page_2.field_41", type="text")
    ssn = field(context, "md.source_documents.2025_form_502b.page_2.field_42", type="text")
    relationship = field(context, "md.source_documents.2025_form_502b.page_2.field_43", type="text")
    is_regular = fact(context, "dependent_is_regular.dependent_10", type="boolean", label="Regular")
    is_age_65_or_over = fact(context, "dependent_is_age_65_or_over.dependent_10", type="boolean", label="65 or over")
    label_ev = embedded("Regular")
    instr_ev = instruction(
        "md.source_documents.2025_nonresident_booklet.section_0004",
        "If any other dependent claimed is 65 or over, you also receive an\nextra exemption of up to $3,200. Make sure you check both boxes.",
    )
    if first_name or last_name or ssn or relationship or is_age_65_or_over or is_regular:
        return value(boolean(True), evidence=[label_ev, instr_ev])
    return no_value(evidence=[label_ev, instr_ev])


@field_rule(target="md.source_documents.2025_form_502b.page_2.field_45", type="boolean", mode="user_entry")
def dependent_10_age_65_or_over(context):
    is_65_or_over = fact(context, "dependent_is_age_65_or_over.dependent_10", type="boolean", label="65 or over")
    return value(
        is_65_or_over,
        evidence=[
            embedded("65 or over"),
            instruction(
                "md.source_documents.2025_nonresident_booklet.section_0004",
                "If any other dependent claimed is 65 or over, you also receive an\nextra exemption of up to $3,200. Make sure you check both boxes.",
            ),
        ],
    )


@field_rule(target="md.source_documents.2025_form_502b.page_2.field_46", type="boolean", mode="user_entry")
def dependent_10_no_health_care_coverage(context):
    no_coverage = fact(
        context,
        "dependent_no_health_care_coverage.dependent_10",
        type="boolean",
        label="Check here if this dependent does not have health care coverage",
    )
    return value(
        no_coverage,
        evidence=[embedded("Check here\nif this dependent does\nnot have health care coverage")],
    )


@field_rule(target="md.source_documents.2025_form_502b.page_2.field_47", type="date", mode="user_entry")
def dependent_10_date_of_birth(context):
    dob = fact(context, "dependent_date_of_birth.dependent_10", type="date", label="DOB (MM/DD/YYYY)")
    return value(
        dob,
        evidence=[
            embedded("DOB (MM/DD/YYYY)"),
            embedded("Date of birth is REQUIRED."),
            instruction(
                "md.source_documents.2025_nonresident_booklet.section_0004",
                "You must provide the\ndate(s) of birth for all individuals listed on the 502B",
            ),
        ],
    )

@field_rule(target="md.source_documents.2025_form_502b.page_2.field_48", type="text", mode="user_entry")
def dependent_11_first_name(context):
    first_name = fact(context, "dependent_first_name.dependent_11", type="text", label="First Name")
    return value(first_name, evidence=[embedded("First Name")])

@field_rule(target="md.source_documents.2025_form_502b.page_2.field_49", type="text", mode="user_entry")
def dependent_11_middle_initial(context):
    mi = fact(context, "dependent_middle_initial.dependent_11", type="text", label="MI")
    return value(mi, evidence=[embedded("MI")])

@field_rule(target="md.source_documents.2025_form_502b.page_2.field_50", type="text", mode="user_entry")
def dependent_11_last_name(context):
    last_name = fact(context, "dependent_last_name.dependent_11", type="text", label="Last Name")
    return value(last_name, evidence=[embedded("Last Name")])

@field_rule(target="md.source_documents.2025_form_502b.page_2.field_51", type="text", mode="user_entry")
def dependent_11_ssn(context):
    ssn = fact(context, "dependent_ssn.dependent_11", type="text", label="Social Security Number")
    return value(ssn, evidence=[embedded("Social Security Number")])

@field_rule(target="md.source_documents.2025_form_502b.page_2.field_52", type="text", mode="user_entry")
def dependent_11_relationship(context):
    rel = fact(context, "dependent_relationship.dependent_11", type="text", label="Relationship")
    return value(rel, evidence=[embedded("Relationship")])

@field_rule(
    target="md.source_documents.2025_form_502b.page_2.field_53",
    type="boolean",
    mode="calculated",
    provides="dependent_regular_checked.dependent_11",
)
def dependent_11_regular_checked(context):
    first_name = field(context, "md.source_documents.2025_form_502b.page_2.field_48", type="text")
    last_name = field(context, "md.source_documents.2025_form_502b.page_2.field_50", type="text")
    ssn = field(context, "md.source_documents.2025_form_502b.page_2.field_51", type="text")
    relationship = field(context, "md.source_documents.2025_form_502b.page_2.field_52", type="text")
    is_regular = fact(context, "dependent_is_regular.dependent_11", type="boolean", label="Regular")
    is_age_65_or_over = fact(context, "dependent_is_age_65_or_over.dependent_11", type="boolean", label="65 or over")
    label_ev = embedded("Regular")
    instr_ev = instruction(
        "md.source_documents.2025_nonresident_booklet.section_0004",
        "If any other dependent claimed is 65 or over, you also receive an\nextra exemption of up to $3,200. Make sure you check both boxes.",
    )
    if first_name or last_name or ssn or relationship or is_age_65_or_over or is_regular:
        return value(boolean(True), evidence=[label_ev, instr_ev])
    return no_value(evidence=[label_ev, instr_ev])


@field_rule(target="md.source_documents.2025_form_502b.page_2.field_54", type="boolean", mode="user_entry")
def dependent_11_age_65_or_over(context):
    is_65_or_over = fact(context, "dependent_is_age_65_or_over.dependent_11", type="boolean", label="65 or over")
    return value(
        is_65_or_over,
        evidence=[
            embedded("65 or over"),
            instruction(
                "md.source_documents.2025_nonresident_booklet.section_0004",
                "If any other dependent claimed is 65 or over, you also receive an\nextra exemption of up to $3,200. Make sure you check both boxes.",
            ),
        ],
    )


@field_rule(target="md.source_documents.2025_form_502b.page_2.field_55", type="boolean", mode="user_entry")
def dependent_11_no_health_care_coverage(context):
    no_coverage = fact(
        context,
        "dependent_no_health_care_coverage.dependent_11",
        type="boolean",
        label="Check here if this dependent does not have health care coverage",
    )
    return value(
        no_coverage,
        evidence=[embedded("Check here\nif this dependent does\nnot have health care coverage")],
    )


@field_rule(target="md.source_documents.2025_form_502b.page_2.field_56", type="date", mode="user_entry")
def dependent_11_date_of_birth(context):
    dob = fact(context, "dependent_date_of_birth.dependent_11", type="date", label="DOB (MM/DD/YYYY)")
    return value(
        dob,
        evidence=[
            embedded("DOB (MM/DD/YYYY)"),
            embedded("Date of birth is REQUIRED."),
            instruction(
                "md.source_documents.2025_nonresident_booklet.section_0004",
                "You must provide the\ndate(s) of birth for all individuals listed on the 502B",
            ),
        ],
    )

@field_rule(target="md.source_documents.2025_form_502b.page_2.field_57", type="text", mode="user_entry")
def dependent_12_first_name(context):
    first_name = fact(context, "dependent_first_name.dependent_12", type="text", label="First Name")
    return value(first_name, evidence=[embedded("First Name")])

@field_rule(target="md.source_documents.2025_form_502b.page_2.field_58", type="text", mode="user_entry")
def dependent_12_middle_initial(context):
    mi = fact(context, "dependent_middle_initial.dependent_12", type="text", label="MI")
    return value(mi, evidence=[embedded("MI")])

@field_rule(target="md.source_documents.2025_form_502b.page_2.field_59", type="text", mode="user_entry")
def dependent_12_last_name(context):
    last_name = fact(context, "dependent_last_name.dependent_12", type="text", label="Last Name")
    return value(last_name, evidence=[embedded("Last Name")])

@field_rule(target="md.source_documents.2025_form_502b.page_2.field_60", type="text", mode="user_entry")
def dependent_12_ssn(context):
    ssn = fact(context, "dependent_ssn.dependent_12", type="text", label="Social Security Number")
    return value(ssn, evidence=[embedded("Social Security Number")])

@field_rule(target="md.source_documents.2025_form_502b.page_2.field_61", type="text", mode="user_entry")
def dependent_12_relationship(context):
    rel = fact(context, "dependent_relationship.dependent_12", type="text", label="Relationship")
    return value(rel, evidence=[embedded("Relationship")])

@field_rule(
    target="md.source_documents.2025_form_502b.page_2.field_62",
    type="boolean",
    mode="calculated",
    provides="dependent_regular_checked.dependent_12",
)
def dependent_12_regular_checked(context):
    first_name = field(context, "md.source_documents.2025_form_502b.page_2.field_57", type="text")
    last_name = field(context, "md.source_documents.2025_form_502b.page_2.field_59", type="text")
    ssn = field(context, "md.source_documents.2025_form_502b.page_2.field_60", type="text")
    relationship = field(context, "md.source_documents.2025_form_502b.page_2.field_61", type="text")
    is_regular = fact(context, "dependent_is_regular.dependent_12", type="boolean", label="Regular")
    is_age_65_or_over = fact(context, "dependent_is_age_65_or_over.dependent_12", type="boolean", label="65 or over")
    label_ev = embedded("Regular")
    instr_ev = instruction(
        "md.source_documents.2025_nonresident_booklet.section_0004",
        "If any other dependent claimed is 65 or over, you also receive an\nextra exemption of up to $3,200. Make sure you check both boxes.",
    )
    if first_name or last_name or ssn or relationship or is_age_65_or_over or is_regular:
        return value(boolean(True), evidence=[label_ev, instr_ev])
    return no_value(evidence=[label_ev, instr_ev])


@field_rule(target="md.source_documents.2025_form_502b.page_2.field_63", type="boolean", mode="user_entry")
def dependent_12_age_65_or_over(context):
    is_65_or_over = fact(context, "dependent_is_age_65_or_over.dependent_12", type="boolean", label="65 or over")
    return value(
        is_65_or_over,
        evidence=[
            embedded("65 or over"),
            instruction(
                "md.source_documents.2025_nonresident_booklet.section_0004",
                "If any other dependent claimed is 65 or over, you also receive an\nextra exemption of up to $3,200. Make sure you check both boxes.",
            ),
        ],
    )


@field_rule(target="md.source_documents.2025_form_502b.page_2.field_64", type="boolean", mode="user_entry")
def dependent_12_no_health_care_coverage(context):
    no_coverage = fact(
        context,
        "dependent_no_health_care_coverage.dependent_12",
        type="boolean",
        label="Check here if this dependent does not have health care coverage",
    )
    return value(
        no_coverage,
        evidence=[embedded("Check here\nif this dependent does\nnot have health care coverage")],
    )


@field_rule(target="md.source_documents.2025_form_502b.page_2.field_65", type="date", mode="user_entry")
def dependent_12_date_of_birth(context):
    dob = fact(context, "dependent_date_of_birth.dependent_12", type="date", label="DOB (MM/DD/YYYY)")
    return value(
        dob,
        evidence=[
            embedded("DOB (MM/DD/YYYY)"),
            embedded("Date of birth is REQUIRED."),
            instruction(
                "md.source_documents.2025_nonresident_booklet.section_0004",
                "You must provide the\ndate(s) of birth for all individuals listed on the 502B",
            ),
        ],
    )
