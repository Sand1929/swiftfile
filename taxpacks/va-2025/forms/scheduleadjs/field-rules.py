@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_1",
    type="text",
    mode="calculated",
    provides="schedule_adjs.taxpayer_name",
)
def schedule_adjs_taxpayer_name(context):
    first = fact(context, "taxpayer_first_name", type="text", label="Your first name")
    middle = fact(context, "taxpayer_middle_initial", type="text", label="M.I.")
    last = fact(context, "taxpayer_last_name", type="text", label="Last name including suffix")
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
        },
    )

    primary_name = ""
    if first is not None and first != "":
        primary_name = first
    if middle is not None and middle != "":
        if primary_name != "":
            primary_name = primary_name + " " + middle
        else:
            primary_name = middle
    if last is not None and last != "":
        if primary_name != "":
            primary_name = primary_name + " " + last
        else:
            primary_name = last

    spouse_name = ""
    if status in ("2", "married_filing_jointly", "joint"):
        spouse_first = fact(context, "spouse_first_name", type="text", label="Spouse's first name")
        spouse_middle = fact(context, "spouse_middle_initial", type="text", label="Spouse M.I.")
        spouse_last = fact(context, "spouse_last_name", type="text", label="Spouse last name including suffix")
        if spouse_first is not None and spouse_first != "":
            spouse_name = spouse_first
        if spouse_middle is not None and spouse_middle != "":
            if spouse_name != "":
                spouse_name = spouse_name + " " + spouse_middle
            else:
                spouse_name = spouse_middle
        if spouse_last is not None and spouse_last != "":
            if spouse_name != "":
                spouse_name = spouse_name + " " + spouse_last
            else:
                spouse_name = spouse_last

    full_name = primary_name
    if spouse_name != "":
        if full_name != "":
            full_name = full_name + " and " + spouse_name
        else:
            full_name = spouse_name

    source = embedded("Name(s) as shown on Virginia return")
    if full_name == "":
        return no_value(evidence=[source])
    return value(text(full_name), evidence=[source])


@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_2",
    type="text",
    mode="copied",
)
def schedule_adjs_taxpayer_ssn(context):
    ssn = fact(context, "taxpayer_ssn", type="text", label="Social Security Number")
    source = embedded("Social Security Number")
    if ssn is None:
        return no_value(evidence=[source])
    return value(ssn, evidence=[source])


@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_3",
    type="text",
    mode="user_entry",
)
def schedule_adjs_addition_1_code(context):
    code = fact(
        context,
        "schedule_adjs.additions.addition_1.code",
        type="text",
        label="Addition 1 code",
        description="Two-digit code for the first supplemental addition to federal adjusted gross income.",
    )
    heading = embedded("Additions to Federal Adjusted Gross Income")
    col = embedded("Code")
    instr = instruction(
        "va.source_documents.2025_form_760_instructions.section_0002",
        "use the supplemental Schedule ADJS\nto provide the code and amount for each addition in\nexcess of two.",
    )
    if code is None:
        return no_value(evidence=[heading, col, instr])
    return value(code, evidence=[heading, col, instr])


@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_4",
    type="money",
    mode="user_entry",
)
def schedule_adjs_addition_1_amount(context):
    amount = fact(
        context,
        "schedule_adjs.additions.addition_1.amount",
        type="money",
        label="Addition 1 dollar amount",
        description="Dollar amount for the first supplemental addition to federal adjusted gross income.",
    )
    heading = embedded("Additions to Federal Adjusted Gross Income")
    col = embedded("Dollar Amount")
    instr = instruction(
        "va.source_documents.2025_form_760_instructions.section_0002",
        "use the supplemental Schedule ADJS\nto provide the code and amount for each addition in\nexcess of two.",
    )
    if amount is None:
        return no_value(evidence=[heading, col, instr])
    return value(amount, evidence=[heading, col, instr])

@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_5",
    type="text",
    mode="user_entry",
)
def schedule_adjs_addition_2_code(context):
    code = fact(
        context,
        "schedule_adjs.additions.addition_2.code",
        type="text",
        label="Additions to Federal Adjusted Gross Income - Code",
    )
    if code is None:
        return no_value(evidence=[embedded("Additions to Federal Adjusted Gross Income"), embedded("Code")])
    return value(code, evidence=[embedded("Additions to Federal Adjusted Gross Income"), embedded("Code")])


@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_6",
    type="money",
    mode="user_entry",
)
def schedule_adjs_addition_2_amount(context):
    amount = fact(
        context,
        "schedule_adjs.additions.addition_2.amount",
        type="money",
        label="Additions to Federal Adjusted Gross Income - Dollar Amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("Additions to Federal Adjusted Gross Income"), embedded("Dollar Amount")])
    return value(amount, evidence=[embedded("Additions to Federal Adjusted Gross Income"), embedded("Dollar Amount")])


@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_7",
    type="text",
    mode="user_entry",
)
def schedule_adjs_addition_3_code(context):
    code = fact(
        context,
        "schedule_adjs.additions.addition_3.code",
        type="text",
        label="Additions to Federal Adjusted Gross Income - Code",
    )
    if code is None:
        return no_value(evidence=[embedded("Additions to Federal Adjusted Gross Income"), embedded("Code")])
    return value(code, evidence=[embedded("Additions to Federal Adjusted Gross Income"), embedded("Code")])


@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_8",
    type="money",
    mode="user_entry",
)
def schedule_adjs_addition_3_amount(context):
    amount = fact(
        context,
        "schedule_adjs.additions.addition_3.amount",
        type="money",
        label="Additions to Federal Adjusted Gross Income - Dollar Amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("Additions to Federal Adjusted Gross Income"), embedded("Dollar Amount")])
    return value(amount, evidence=[embedded("Additions to Federal Adjusted Gross Income"), embedded("Dollar Amount")])

@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_9",
    type="text",
    mode="user_entry",
)
def schedule_adjs_addition_4_code(context):
    code = fact(
        context,
        "schedule_adjs.additions.addition_4.code",
        type="text",
        label="Additions to Federal Adjusted Gross Income - Code",
    )
    if code is None:
        return no_value(evidence=[embedded("Additions to Federal Adjusted Gross Income"), embedded("Code")])
    return value(code, evidence=[embedded("Additions to Federal Adjusted Gross Income"), embedded("Code")])


@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_10",
    type="money",
    mode="user_entry",
)
def schedule_adjs_addition_4_amount(context):
    amount = fact(
        context,
        "schedule_adjs.additions.addition_4.amount",
        type="money",
        label="Additions to Federal Adjusted Gross Income - Dollar Amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("Additions to Federal Adjusted Gross Income"), embedded("Dollar Amount")])
    return value(amount, evidence=[embedded("Additions to Federal Adjusted Gross Income"), embedded("Dollar Amount")])


@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_11",
    type="text",
    mode="user_entry",
)
def schedule_adjs_addition_5_code(context):
    code = fact(
        context,
        "schedule_adjs.additions.addition_5.code",
        type="text",
        label="Additions to Federal Adjusted Gross Income - Code",
    )
    if code is None:
        return no_value(evidence=[embedded("Additions to Federal Adjusted Gross Income"), embedded("Code")])
    return value(code, evidence=[embedded("Additions to Federal Adjusted Gross Income"), embedded("Code")])


@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_12",
    type="money",
    mode="user_entry",
)
def schedule_adjs_addition_5_amount(context):
    amount = fact(
        context,
        "schedule_adjs.additions.addition_5.amount",
        type="money",
        label="Additions to Federal Adjusted Gross Income - Dollar Amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("Additions to Federal Adjusted Gross Income"), embedded("Dollar Amount")])
    return value(amount, evidence=[embedded("Additions to Federal Adjusted Gross Income"), embedded("Dollar Amount")])

@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_13",
    type="text",
    mode="user_entry",
)
def schedule_adjs_addition_6_code(context):
    code = fact(
        context,
        "schedule_adjs.additions.addition_6.code",
        type="text",
        label="Additions to Federal Adjusted Gross Income - Code",
    )
    if code is None:
        return no_value(evidence=[embedded("Additions to Federal Adjusted Gross Income"), embedded("Code")])
    return value(code, evidence=[embedded("Additions to Federal Adjusted Gross Income"), embedded("Code")])


@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_14",
    type="money",
    mode="user_entry",
)
def schedule_adjs_addition_6_amount(context):
    amount = fact(
        context,
        "schedule_adjs.additions.addition_6.amount",
        type="money",
        label="Additions to Federal Adjusted Gross Income - Dollar Amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("Additions to Federal Adjusted Gross Income"), embedded("Dollar Amount")])
    return value(amount, evidence=[embedded("Additions to Federal Adjusted Gross Income"), embedded("Dollar Amount")])


@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_15",
    type="text",
    mode="user_entry",
)
def schedule_adjs_addition_7_code(context):
    code = fact(
        context,
        "schedule_adjs.additions.addition_7.code",
        type="text",
        label="Additions to Federal Adjusted Gross Income - Code",
    )
    if code is None:
        return no_value(evidence=[embedded("Additions to Federal Adjusted Gross Income"), embedded("Code")])
    return value(code, evidence=[embedded("Additions to Federal Adjusted Gross Income"), embedded("Code")])


@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_16",
    type="money",
    mode="user_entry",
)
def schedule_adjs_addition_7_amount(context):
    amount = fact(
        context,
        "schedule_adjs.additions.addition_7.amount",
        type="money",
        label="Additions to Federal Adjusted Gross Income - Dollar Amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("Additions to Federal Adjusted Gross Income"), embedded("Dollar Amount")])
    return value(amount, evidence=[embedded("Additions to Federal Adjusted Gross Income"), embedded("Dollar Amount")])

@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_17",
    type="text",
    mode="user_entry",
)
def schedule_adjs_addition_8_code(context):
    code = fact(
        context,
        "schedule_adjs.additions.addition_8.code",
        type="text",
        label="Additions to Federal Adjusted Gross Income - Code",
    )
    if code is None:
        return no_value(evidence=[embedded("Additions to Federal Adjusted Gross Income"), embedded("Code")])
    return value(code, evidence=[embedded("Additions to Federal Adjusted Gross Income"), embedded("Code")])


@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_18",
    type="money",
    mode="user_entry",
)
def schedule_adjs_addition_8_amount(context):
    amount = fact(
        context,
        "schedule_adjs.additions.addition_8.amount",
        type="money",
        label="Additions to Federal Adjusted Gross Income - Dollar Amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("Additions to Federal Adjusted Gross Income"), embedded("Dollar Amount")])
    return value(amount, evidence=[embedded("Additions to Federal Adjusted Gross Income"), embedded("Dollar Amount")])


@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_19",
    type="text",
    mode="user_entry",
)
def schedule_adjs_addition_9_code(context):
    code = fact(
        context,
        "schedule_adjs.additions.addition_9.code",
        type="text",
        label="Additions to Federal Adjusted Gross Income - Code",
    )
    if code is None:
        return no_value(evidence=[embedded("Additions to Federal Adjusted Gross Income"), embedded("Code")])
    return value(code, evidence=[embedded("Additions to Federal Adjusted Gross Income"), embedded("Code")])


@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_20",
    type="money",
    mode="user_entry",
)
def schedule_adjs_addition_9_amount(context):
    amount = fact(
        context,
        "schedule_adjs.additions.addition_9.amount",
        type="money",
        label="Additions to Federal Adjusted Gross Income - Dollar Amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("Additions to Federal Adjusted Gross Income"), embedded("Dollar Amount")])
    return value(amount, evidence=[embedded("Additions to Federal Adjusted Gross Income"), embedded("Dollar Amount")])

@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_21",
    type="text",
    mode="user_entry",
)
def schedule_adjs_addition_10_code(context):
    code = fact(
        context,
        "schedule_adjs.additions.addition_10.code",
        type="text",
        label="Additions to Federal Adjusted Gross Income - Code",
    )
    if code is None:
        return no_value(evidence=[embedded("Additions to Federal Adjusted Gross Income"), embedded("Code")])
    return value(code, evidence=[embedded("Additions to Federal Adjusted Gross Income"), embedded("Code")])


@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_22",
    type="money",
    mode="user_entry",
)
def schedule_adjs_addition_10_amount(context):
    amount = fact(
        context,
        "schedule_adjs.additions.addition_10.amount",
        type="money",
        label="Additions to Federal Adjusted Gross Income - Dollar Amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("Additions to Federal Adjusted Gross Income"), embedded("Dollar Amount")])
    return value(amount, evidence=[embedded("Additions to Federal Adjusted Gross Income"), embedded("Dollar Amount")])


@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_23",
    type="money",
    mode="calculated",
    provides="schedule_adjs.additions.total",
)
def schedule_adjs_total_additions(context):
    a1 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_4", type="money")
    a2 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_6", type="money")
    a3 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_8", type="money")
    a4 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_10", type="money")
    a5 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_12", type="money")
    a6 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_14", type="money")
    a7 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_16", type="money")
    a8 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_18", type="money")
    a9 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_20", type="money")
    a10 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_22", type="money")
    if (
        a1 is None
        and a2 is None
        and a3 is None
        and a4 is None
        and a5 is None
        and a6 is None
        and a7 is None
        and a8 is None
        and a9 is None
        and a10 is None
    ):
        return no_value(evidence=[embedded("11. Total Additions")])
    total = (
        field(context, "va.source_documents.2025_schedule_adjs.page_1.field_4", type="money", blank="zero")
        + field(context, "va.source_documents.2025_schedule_adjs.page_1.field_6", type="money", blank="zero")
        + field(context, "va.source_documents.2025_schedule_adjs.page_1.field_8", type="money", blank="zero")
        + field(context, "va.source_documents.2025_schedule_adjs.page_1.field_10", type="money", blank="zero")
        + field(context, "va.source_documents.2025_schedule_adjs.page_1.field_12", type="money", blank="zero")
        + field(context, "va.source_documents.2025_schedule_adjs.page_1.field_14", type="money", blank="zero")
        + field(context, "va.source_documents.2025_schedule_adjs.page_1.field_16", type="money", blank="zero")
        + field(context, "va.source_documents.2025_schedule_adjs.page_1.field_18", type="money", blank="zero")
        + field(context, "va.source_documents.2025_schedule_adjs.page_1.field_20", type="money", blank="zero")
        + field(context, "va.source_documents.2025_schedule_adjs.page_1.field_22", type="money", blank="zero")
    )
    return value(total, evidence=[embedded("11. Total Additions")])


@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_24",
    type="text",
    mode="user_entry",
)
def schedule_adjs_subtraction_1_code(context):
    code = fact(
        context,
        "schedule_adjs.subtractions.subtraction_1.code",
        type="text",
        label="Subtractions from Federal Adjusted Gross Income - Code",
    )
    if code is None:
        return no_value(evidence=[embedded("Subtractions from Federal Adjusted Gross Income"), embedded("Code")])
    return value(code, evidence=[embedded("Subtractions from Federal Adjusted Gross Income"), embedded("Code")])


@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_25",
    type="money",
    mode="user_entry",
)
def schedule_adjs_subtraction_1_amount(context):
    amount = fact(
        context,
        "schedule_adjs.subtractions.subtraction_1.amount",
        type="money",
        label="Subtractions from Federal Adjusted Gross Income - Dollar Amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("Subtractions from Federal Adjusted Gross Income"), embedded("Dollar Amount")])
    return value(amount, evidence=[embedded("Subtractions from Federal Adjusted Gross Income"), embedded("Dollar Amount")])

@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_26",
    type="text",
    mode="user_entry",
)
def schedule_adjs_subtraction_2_code(context):
    code = fact(
        context,
        "schedule_adjs.subtractions.subtraction_2.code",
        type="text",
        label="Subtractions from Federal Adjusted Gross Income - Code",
    )
    if code is None:
        return no_value(evidence=[embedded("Subtractions from Federal Adjusted Gross Income"), embedded("Code")])
    return value(code, evidence=[embedded("Subtractions from Federal Adjusted Gross Income"), embedded("Code")])


@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_27",
    type="money",
    mode="user_entry",
)
def schedule_adjs_subtraction_2_amount(context):
    amount = fact(
        context,
        "schedule_adjs.subtractions.subtraction_2.amount",
        type="money",
        label="Subtractions from Federal Adjusted Gross Income - Dollar Amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("Subtractions from Federal Adjusted Gross Income"), embedded("Dollar Amount")])
    return value(amount, evidence=[embedded("Subtractions from Federal Adjusted Gross Income"), embedded("Dollar Amount")])


@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_28",
    type="text",
    mode="user_entry",
)
def schedule_adjs_subtraction_3_code(context):
    code = fact(
        context,
        "schedule_adjs.subtractions.subtraction_3.code",
        type="text",
        label="Subtractions from Federal Adjusted Gross Income - Code",
    )
    if code is None:
        return no_value(evidence=[embedded("Subtractions from Federal Adjusted Gross Income"), embedded("Code")])
    return value(code, evidence=[embedded("Subtractions from Federal Adjusted Gross Income"), embedded("Code")])


@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_29",
    type="money",
    mode="user_entry",
)
def schedule_adjs_subtraction_3_amount(context):
    amount = fact(
        context,
        "schedule_adjs.subtractions.subtraction_3.amount",
        type="money",
        label="Subtractions from Federal Adjusted Gross Income - Dollar Amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("Subtractions from Federal Adjusted Gross Income"), embedded("Dollar Amount")])
    return value(amount, evidence=[embedded("Subtractions from Federal Adjusted Gross Income"), embedded("Dollar Amount")])

@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_30",
    type="text",
    mode="user_entry",
)
def schedule_adjs_subtraction_4_code(context):
    code = fact(
        context,
        "schedule_adjs.subtractions.subtraction_4.code",
        type="text",
        label="Subtractions from Federal Adjusted Gross Income - Code",
    )
    if code is None:
        return no_value(evidence=[embedded("Subtractions from Federal Adjusted Gross Income"), embedded("Code")])
    return value(code, evidence=[embedded("Subtractions from Federal Adjusted Gross Income"), embedded("Code")])


@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_31",
    type="money",
    mode="user_entry",
)
def schedule_adjs_subtraction_4_amount(context):
    amount = fact(
        context,
        "schedule_adjs.subtractions.subtraction_4.amount",
        type="money",
        label="Subtractions from Federal Adjusted Gross Income - Dollar Amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("Subtractions from Federal Adjusted Gross Income"), embedded("Dollar Amount")])
    return value(amount, evidence=[embedded("Subtractions from Federal Adjusted Gross Income"), embedded("Dollar Amount")])


@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_32",
    type="text",
    mode="user_entry",
)
def schedule_adjs_subtraction_5_code(context):
    code = fact(
        context,
        "schedule_adjs.subtractions.subtraction_5.code",
        type="text",
        label="Subtractions from Federal Adjusted Gross Income - Code",
    )
    if code is None:
        return no_value(evidence=[embedded("Subtractions from Federal Adjusted Gross Income"), embedded("Code")])
    return value(code, evidence=[embedded("Subtractions from Federal Adjusted Gross Income"), embedded("Code")])


@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_33",
    type="money",
    mode="user_entry",
)
def schedule_adjs_subtraction_5_amount(context):
    amount = fact(
        context,
        "schedule_adjs.subtractions.subtraction_5.amount",
        type="money",
        label="Subtractions from Federal Adjusted Gross Income - Dollar Amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("Subtractions from Federal Adjusted Gross Income"), embedded("Dollar Amount")])
    return value(amount, evidence=[embedded("Subtractions from Federal Adjusted Gross Income"), embedded("Dollar Amount")])

@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_34",
    type="text",
    mode="user_entry",
)
def schedule_adjs_subtraction_6_code(context):
    code = fact(
        context,
        "schedule_adjs.subtractions.subtraction_6.code",
        type="text",
        label="Subtractions from Federal Adjusted Gross Income - Code",
    )
    if code is None:
        return no_value(evidence=[embedded("Subtractions from Federal Adjusted Gross Income"), embedded("Code")])
    return value(code, evidence=[embedded("Subtractions from Federal Adjusted Gross Income"), embedded("Code")])


@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_35",
    type="money",
    mode="user_entry",
)
def schedule_adjs_subtraction_6_amount(context):
    amount = fact(
        context,
        "schedule_adjs.subtractions.subtraction_6.amount",
        type="money",
        label="Subtractions from Federal Adjusted Gross Income - Dollar Amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("Subtractions from Federal Adjusted Gross Income"), embedded("Dollar Amount")])
    return value(amount, evidence=[embedded("Subtractions from Federal Adjusted Gross Income"), embedded("Dollar Amount")])


@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_36",
    type="text",
    mode="user_entry",
)
def schedule_adjs_subtraction_7_code(context):
    code = fact(
        context,
        "schedule_adjs.subtractions.subtraction_7.code",
        type="text",
        label="Subtractions from Federal Adjusted Gross Income - Code",
    )
    if code is None:
        return no_value(evidence=[embedded("Subtractions from Federal Adjusted Gross Income"), embedded("Code")])
    return value(code, evidence=[embedded("Subtractions from Federal Adjusted Gross Income"), embedded("Code")])


@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_37",
    type="money",
    mode="user_entry",
)
def schedule_adjs_subtraction_7_amount(context):
    amount = fact(
        context,
        "schedule_adjs.subtractions.subtraction_7.amount",
        type="money",
        label="Subtractions from Federal Adjusted Gross Income - Dollar Amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("Subtractions from Federal Adjusted Gross Income"), embedded("Dollar Amount")])
    return value(amount, evidence=[embedded("Subtractions from Federal Adjusted Gross Income"), embedded("Dollar Amount")])

@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_38",
    type="text",
    mode="user_entry",
)
def schedule_adjs_subtraction_8_code(context):
    code = fact(
        context,
        "schedule_adjs.subtractions.subtraction_8.code",
        type="text",
        label="Subtractions from Federal Adjusted Gross Income - Code",
    )
    if code is None:
        return no_value(evidence=[embedded("Subtractions from Federal Adjusted Gross Income"), embedded("Code")])
    return value(code, evidence=[embedded("Subtractions from Federal Adjusted Gross Income"), embedded("Code")])


@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_39",
    type="money",
    mode="user_entry",
)
def schedule_adjs_subtraction_8_amount(context):
    amount = fact(
        context,
        "schedule_adjs.subtractions.subtraction_8.amount",
        type="money",
        label="Subtractions from Federal Adjusted Gross Income - Dollar Amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("Subtractions from Federal Adjusted Gross Income"), embedded("Dollar Amount")])
    return value(amount, evidence=[embedded("Subtractions from Federal Adjusted Gross Income"), embedded("Dollar Amount")])


@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_40",
    type="text",
    mode="user_entry",
)
def schedule_adjs_subtraction_9_code(context):
    code = fact(
        context,
        "schedule_adjs.subtractions.subtraction_9.code",
        type="text",
        label="Subtractions from Federal Adjusted Gross Income - Code",
    )
    if code is None:
        return no_value(evidence=[embedded("Subtractions from Federal Adjusted Gross Income"), embedded("Code")])
    return value(code, evidence=[embedded("Subtractions from Federal Adjusted Gross Income"), embedded("Code")])


@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_41",
    type="money",
    mode="user_entry",
)
def schedule_adjs_subtraction_9_amount(context):
    amount = fact(
        context,
        "schedule_adjs.subtractions.subtraction_9.amount",
        type="money",
        label="Subtractions from Federal Adjusted Gross Income - Dollar Amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("Subtractions from Federal Adjusted Gross Income"), embedded("Dollar Amount")])
    return value(amount, evidence=[embedded("Subtractions from Federal Adjusted Gross Income"), embedded("Dollar Amount")])

@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_42",
    type="text",
    mode="user_entry",
)
def schedule_adjs_subtraction_10_code(context):
    code = fact(
        context,
        "schedule_adjs.subtractions.subtraction_10.code",
        type="text",
        label="Subtractions from Federal Adjusted Gross Income - Code",
    )
    if code is None:
        return no_value(evidence=[embedded("Subtractions from Federal Adjusted Gross Income"), embedded("Code")])
    return value(code, evidence=[embedded("Subtractions from Federal Adjusted Gross Income"), embedded("Code")])


@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_43",
    type="money",
    mode="user_entry",
)
def schedule_adjs_subtraction_10_amount(context):
    amount = fact(
        context,
        "schedule_adjs.subtractions.subtraction_10.amount",
        type="money",
        label="Subtractions from Federal Adjusted Gross Income - Dollar Amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("Subtractions from Federal Adjusted Gross Income"), embedded("Dollar Amount")])
    return value(amount, evidence=[embedded("Subtractions from Federal Adjusted Gross Income"), embedded("Dollar Amount")])


@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_44",
    type="money",
    mode="calculated",
    provides="schedule_adjs.subtractions.total",
)
def schedule_adjs_total_subtractions(context):
    s1 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_25", type="money")
    s2 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_27", type="money")
    s3 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_29", type="money")
    s4 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_31", type="money")
    s5 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_33", type="money")
    s6 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_35", type="money")
    s7 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_37", type="money")
    s8 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_39", type="money")
    s9 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_41", type="money")
    s10 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_43", type="money")
    if (
        s1 is None
        and s2 is None
        and s3 is None
        and s4 is None
        and s5 is None
        and s6 is None
        and s7 is None
        and s8 is None
        and s9 is None
        and s10 is None
    ):
        return no_value(evidence=[embedded("22. Total Subtractions")])
    total = (
        field(context, "va.source_documents.2025_schedule_adjs.page_1.field_25", type="money", blank="zero")
        + field(context, "va.source_documents.2025_schedule_adjs.page_1.field_27", type="money", blank="zero")
        + field(context, "va.source_documents.2025_schedule_adjs.page_1.field_29", type="money", blank="zero")
        + field(context, "va.source_documents.2025_schedule_adjs.page_1.field_31", type="money", blank="zero")
        + field(context, "va.source_documents.2025_schedule_adjs.page_1.field_33", type="money", blank="zero")
        + field(context, "va.source_documents.2025_schedule_adjs.page_1.field_35", type="money", blank="zero")
        + field(context, "va.source_documents.2025_schedule_adjs.page_1.field_37", type="money", blank="zero")
        + field(context, "va.source_documents.2025_schedule_adjs.page_1.field_39", type="money", blank="zero")
        + field(context, "va.source_documents.2025_schedule_adjs.page_1.field_41", type="money", blank="zero")
        + field(context, "va.source_documents.2025_schedule_adjs.page_1.field_43", type="money", blank="zero")
    )
    return value(total, evidence=[embedded("22. Total Subtractions")])

@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_45",
    type="text",
    mode="user_entry",
)
def schedule_adjs_deduction_1_code(context):
    code = fact(
        context,
        "schedule_adjs.deductions.deduction_1.code",
        type="text",
        label="Deduction 1 code",
        description="Three-digit code for the first supplemental deduction from Virginia adjusted gross income on Schedule ADJS (Line 23).",
    )
    form_section = embedded("Deductions from Virginia Adjusted Gross Income")
    form_column = embedded("Code")
    inst = instruction(
        "va.source_documents.2025_form_760_instructions.section_0009",
        "use the supplemental Schedule ADJS\nto provide the code and amount for each deduction in\nexcess of 3.",
    )
    if code is None:
        return no_value(evidence=[form_section, form_column, inst])
    return value(code, evidence=[form_section, form_column, inst])


@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_46",
    type="boolean",
    mode="user_entry",
)
def schedule_adjs_deduction_1_is_loss(context):
    code = field(
        context,
        "va.source_documents.2025_schedule_adjs.page_1.field_45",
        type="text",
    )
    form_section = embedded("Deductions from Virginia Adjusted Gross Income")
    form_loss = embedded("loss")
    inst_loss = instruction(
        "va.source_documents.2025_form_760_instructions.section_0009",
        "Do not fill in the loss box unless you are claiming a bank\nfranchise deduction (Code 112) or a business interest\ndeduction recovery (Code 117).",
    )
    if code == "112":
        is_loss = fact(
            context,
            "schedule_adjs.deductions.deduction_1.is_loss",
            type="boolean",
            label="Deduction 1 is a loss",
            description="Check if your Virginia Bank Franchise Tax deduction (Code 112) on Schedule ADJS, Line 23 is negative (a loss).",
        )
        inst_112 = instruction(
            "va.source_documents.2025_form_760_instructions.section_0010",
            "If this amount is\nnegative you must enter the\namount on Schedule ADJ,\nLine 8a and fill in the box\nmarked “LOSS”",
        )
        if is_loss is None:
            return no_value(evidence=[form_section, form_loss, inst_loss, inst_112])
        return value(is_loss, evidence=[form_section, form_loss, inst_loss, inst_112])
    if code == "117":
        inst_117 = instruction(
            "va.source_documents.2025_form_760_instructions.section_0011",
            "Enter\nthe amount being recovered as a negative number on\nSchedule ADJ, Line 8.",
        )
        return value(
            boolean(True),
            evidence=[form_section, form_loss, inst_loss, inst_117],
        )
    return no_value(evidence=[form_section, form_loss, inst_loss])


@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_47",
    type="money",
    mode="user_entry",
)
def schedule_adjs_deduction_1_amount(context):
    amount = fact(
        context,
        "schedule_adjs.deductions.deduction_1.amount",
        type="money",
        label="Deduction 1 dollar amount",
        description="Dollar amount for the first supplemental deduction from Virginia adjusted gross income on Schedule ADJS (Line 23).",
    )
    is_loss = field(
        context,
        "va.source_documents.2025_schedule_adjs.page_1.field_46",
        type="boolean",
    )
    form_section = embedded("Deductions from Virginia Adjusted Gross Income")
    form_column = embedded("Dollar Amount")
    inst = instruction(
        "va.source_documents.2025_form_760_instructions.section_0009",
        "use the supplemental Schedule ADJS\nto provide the code and amount for each deduction in\nexcess of 3.",
    )
    if amount is None:
        return no_value(evidence=[form_section, form_column, inst])
    if is_loss is True:
        return value(
            abs(amount),
            evidence=[form_section, form_column, embedded("loss"), inst],
        )
    return value(amount, evidence=[form_section, form_column, inst])

@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_48",
    type="text",
    mode="user_entry",
)
def schedule_adjs_deduction_2_code(context):
    code = fact(
        context,
        "schedule_adjs.deductions.deduction_2.code",
        type="text",
        label="Deduction 2 code",
        description="Three-digit code for the second supplemental deduction from Virginia adjusted gross income on Schedule ADJS (Line 24).",
    )
    form_section = embedded("Deductions from Virginia Adjusted Gross Income")
    form_column = embedded("Code")
    inst = instruction(
        "va.source_documents.2025_form_760_instructions.section_0009",
        "use the supplemental Schedule ADJS\nto provide the code and amount for each deduction in\nexcess of 3.",
    )
    if code is None:
        return no_value(evidence=[form_section, form_column, inst])
    return value(code, evidence=[form_section, form_column, inst])


@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_49",
    type="boolean",
    mode="user_entry",
)
def schedule_adjs_deduction_2_is_loss(context):
    code = field(
        context,
        "va.source_documents.2025_schedule_adjs.page_1.field_48",
        type="text",
    )
    form_section = embedded("Deductions from Virginia Adjusted Gross Income")
    form_loss = embedded("loss")
    inst_loss = instruction(
        "va.source_documents.2025_form_760_instructions.section_0009",
        "Do not fill in the loss box unless you are claiming a bank\nfranchise deduction (Code 112) or a business interest\ndeduction recovery (Code 117).",
    )
    if code == "112":
        is_loss = fact(
            context,
            "schedule_adjs.deductions.deduction_2.is_loss",
            type="boolean",
            label="Deduction 2 is a loss",
            description="Check if your Virginia Bank Franchise Tax deduction (Code 112) on Schedule ADJS, Line 24 is negative (a loss).",
        )
        inst_112 = instruction(
            "va.source_documents.2025_form_760_instructions.section_0010",
            "If this amount is\nnegative you must enter the\namount on Schedule ADJ,\nLine 8a and fill in the box\nmarked “LOSS”",
        )
        if is_loss is None:
            return no_value(evidence=[form_section, form_loss, inst_loss, inst_112])
        return value(is_loss, evidence=[form_section, form_loss, inst_loss, inst_112])
    if code == "117":
        inst_117 = instruction(
            "va.source_documents.2025_form_760_instructions.section_0011",
            "Enter\nthe amount being recovered as a negative number on\nSchedule ADJ, Line 8.",
        )
        return value(
            boolean(True),
            evidence=[form_section, form_loss, inst_loss, inst_117],
        )
    return no_value(evidence=[form_section, form_loss, inst_loss])


@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_50",
    type="money",
    mode="user_entry",
)
def schedule_adjs_deduction_2_amount(context):
    amount = fact(
        context,
        "schedule_adjs.deductions.deduction_2.amount",
        type="money",
        label="Deduction 2 dollar amount",
        description="Dollar amount for the second supplemental deduction from Virginia adjusted gross income on Schedule ADJS (Line 24).",
    )
    is_loss = field(
        context,
        "va.source_documents.2025_schedule_adjs.page_1.field_49",
        type="boolean",
    )
    form_section = embedded("Deductions from Virginia Adjusted Gross Income")
    form_column = embedded("Dollar Amount")
    inst = instruction(
        "va.source_documents.2025_form_760_instructions.section_0009",
        "use the supplemental Schedule ADJS\nto provide the code and amount for each deduction in\nexcess of 3.",
    )
    if amount is None:
        return no_value(evidence=[form_section, form_column, inst])
    if is_loss is True:
        return value(
            abs(amount),
            evidence=[form_section, form_column, embedded("loss"), inst],
        )
    return value(amount, evidence=[form_section, form_column, inst])

@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_51",
    type="text",
    mode="user_entry",
)
def schedule_adjs_deduction_3_code(context):
    code = fact(
        context,
        "schedule_adjs.deductions.deduction_3.code",
        type="text",
        label="Deduction 3 code",
        description="Three-digit code for the third supplemental deduction from Virginia adjusted gross income on Schedule ADJS (Line 25).",
    )
    form_section = embedded("Deductions from Virginia Adjusted Gross Income")
    form_column = embedded("Code")
    inst = instruction(
        "va.source_documents.2025_form_760_instructions.section_0009",
        "use the supplemental Schedule ADJS\nto provide the code and amount for each deduction in\nexcess of 3.",
    )
    if code is None:
        return no_value(evidence=[form_section, form_column, inst])
    return value(code, evidence=[form_section, form_column, inst])


@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_52",
    type="boolean",
    mode="user_entry",
)
def schedule_adjs_deduction_3_is_loss(context):
    code = field(
        context,
        "va.source_documents.2025_schedule_adjs.page_1.field_51",
        type="text",
    )
    form_section = embedded("Deductions from Virginia Adjusted Gross Income")
    form_loss = embedded("loss")
    inst_loss = instruction(
        "va.source_documents.2025_form_760_instructions.section_0009",
        "Do not fill in the loss box unless you are claiming a bank\nfranchise deduction (Code 112) or a business interest\ndeduction recovery (Code 117).",
    )
    if code == "112":
        is_loss = fact(
            context,
            "schedule_adjs.deductions.deduction_3.is_loss",
            type="boolean",
            label="Deduction 3 is a loss",
            description="Check if your Virginia Bank Franchise Tax deduction (Code 112) on Schedule ADJS, Line 25 is negative (a loss).",
        )
        inst_112 = instruction(
            "va.source_documents.2025_form_760_instructions.section_0010",
            "If this amount is\nnegative you must enter the\namount on Schedule ADJ,\nLine 8a and fill in the box\nmarked “LOSS”",
        )
        if is_loss is None:
            return no_value(evidence=[form_section, form_loss, inst_loss, inst_112])
        return value(is_loss, evidence=[form_section, form_loss, inst_loss, inst_112])
    if code == "117":
        inst_117 = instruction(
            "va.source_documents.2025_form_760_instructions.section_0011",
            "Enter\nthe amount being recovered as a negative number on\nSchedule ADJ, Line 8.",
        )
        return value(
            boolean(True),
            evidence=[form_section, form_loss, inst_loss, inst_117],
        )
    return no_value(evidence=[form_section, form_loss, inst_loss])


@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_53",
    type="money",
    mode="user_entry",
)
def schedule_adjs_deduction_3_amount(context):
    amount = fact(
        context,
        "schedule_adjs.deductions.deduction_3.amount",
        type="money",
        label="Deduction 3 dollar amount",
        description="Dollar amount for the third supplemental deduction from Virginia adjusted gross income on Schedule ADJS (Line 25).",
    )
    is_loss = field(
        context,
        "va.source_documents.2025_schedule_adjs.page_1.field_52",
        type="boolean",
    )
    form_section = embedded("Deductions from Virginia Adjusted Gross Income")
    form_column = embedded("Dollar Amount")
    inst = instruction(
        "va.source_documents.2025_form_760_instructions.section_0009",
        "use the supplemental Schedule ADJS\nto provide the code and amount for each deduction in\nexcess of 3.",
    )
    if amount is None:
        return no_value(evidence=[form_section, form_column, inst])
    if is_loss is True:
        return value(
            abs(amount),
            evidence=[form_section, form_column, embedded("loss"), inst],
        )
    return value(amount, evidence=[form_section, form_column, inst])

@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_54",
    type="text",
    mode="user_entry",
)
def schedule_adjs_deduction_4_code(context):
    code = fact(
        context,
        "schedule_adjs.deductions.deduction_4.code",
        type="text",
        label="Deduction 4 code",
        description="Three-digit code for the fourth supplemental deduction from Virginia adjusted gross income on Schedule ADJS (Line 26).",
    )
    form_section = embedded("Deductions from Virginia Adjusted Gross Income")
    form_column = embedded("Code")
    inst = instruction(
        "va.source_documents.2025_form_760_instructions.section_0009",
        "use the supplemental Schedule ADJS\nto provide the code and amount for each deduction in\nexcess of 3.",
    )
    if code is None:
        return no_value(evidence=[form_section, form_column, inst])
    return value(code, evidence=[form_section, form_column, inst])


@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_55",
    type="boolean",
    mode="user_entry",
)
def schedule_adjs_deduction_4_is_loss(context):
    code = field(
        context,
        "va.source_documents.2025_schedule_adjs.page_1.field_54",
        type="text",
    )
    form_section = embedded("Deductions from Virginia Adjusted Gross Income")
    form_loss = embedded("loss")
    inst_loss = instruction(
        "va.source_documents.2025_form_760_instructions.section_0009",
        "Do not fill in the loss box unless you are claiming a bank\nfranchise deduction (Code 112) or a business interest\ndeduction recovery (Code 117).",
    )
    if code == "112":
        is_loss = fact(
            context,
            "schedule_adjs.deductions.deduction_4.is_loss",
            type="boolean",
            label="Deduction 4 is a loss",
            description="Check if your Virginia Bank Franchise Tax deduction (Code 112) on Schedule ADJS, Line 26 is negative (a loss).",
        )
        inst_112 = instruction(
            "va.source_documents.2025_form_760_instructions.section_0010",
            "If this amount is\nnegative you must enter the\namount on Schedule ADJ,\nLine 8a and fill in the box\nmarked “LOSS”",
        )
        if is_loss is None:
            return no_value(evidence=[form_section, form_loss, inst_loss, inst_112])
        return value(is_loss, evidence=[form_section, form_loss, inst_loss, inst_112])
    if code == "117":
        inst_117 = instruction(
            "va.source_documents.2025_form_760_instructions.section_0011",
            "Enter\nthe amount being recovered as a negative number on\nSchedule ADJ, Line 8.",
        )
        return value(
            boolean(True),
            evidence=[form_section, form_loss, inst_loss, inst_117],
        )
    return no_value(evidence=[form_section, form_loss, inst_loss])


@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_56",
    type="money",
    mode="user_entry",
)
def schedule_adjs_deduction_4_amount(context):
    amount = fact(
        context,
        "schedule_adjs.deductions.deduction_4.amount",
        type="money",
        label="Deduction 4 dollar amount",
        description="Dollar amount for the fourth supplemental deduction from Virginia adjusted gross income on Schedule ADJS (Line 26).",
    )
    is_loss = field(
        context,
        "va.source_documents.2025_schedule_adjs.page_1.field_55",
        type="boolean",
    )
    form_section = embedded("Deductions from Virginia Adjusted Gross Income")
    form_column = embedded("Dollar Amount")
    inst = instruction(
        "va.source_documents.2025_form_760_instructions.section_0009",
        "use the supplemental Schedule ADJS\nto provide the code and amount for each deduction in\nexcess of 3.",
    )
    if amount is None:
        return no_value(evidence=[form_section, form_column, inst])
    if is_loss is True:
        return value(
            abs(amount),
            evidence=[form_section, form_column, embedded("loss"), inst],
        )
    return value(amount, evidence=[form_section, form_column, inst])

@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_57",
    type="text",
    mode="user_entry",
)
def schedule_adjs_deduction_5_code(context):
    code = fact(
        context,
        "schedule_adjs.deductions.deduction_5.code",
        type="text",
        label="Deduction 5 code",
        description="Three-digit code for the fifth supplemental deduction from Virginia adjusted gross income on Schedule ADJS (Line 27).",
    )
    form_section = embedded("Deductions from Virginia Adjusted Gross Income")
    form_column = embedded("Code")
    inst = instruction(
        "va.source_documents.2025_form_760_instructions.section_0009",
        "use the supplemental Schedule ADJS\nto provide the code and amount for each deduction in\nexcess of 3.",
    )
    if code is None:
        return no_value(evidence=[form_section, form_column, inst])
    return value(code, evidence=[form_section, form_column, inst])


@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_58",
    type="boolean",
    mode="user_entry",
)
def schedule_adjs_deduction_5_is_loss(context):
    code = field(
        context,
        "va.source_documents.2025_schedule_adjs.page_1.field_57",
        type="text",
    )
    form_section = embedded("Deductions from Virginia Adjusted Gross Income")
    form_loss = embedded("loss")
    inst_loss = instruction(
        "va.source_documents.2025_form_760_instructions.section_0009",
        "Do not fill in the loss box unless you are claiming a bank\nfranchise deduction (Code 112) or a business interest\ndeduction recovery (Code 117).",
    )
    if code == "112":
        is_loss = fact(
            context,
            "schedule_adjs.deductions.deduction_5.is_loss",
            type="boolean",
            label="Deduction 5 is a loss",
            description="Check if your Virginia Bank Franchise Tax deduction (Code 112) on Schedule ADJS, Line 27 is negative (a loss).",
        )
        inst_112 = instruction(
            "va.source_documents.2025_form_760_instructions.section_0010",
            "If this amount is\nnegative you must enter the\namount on Schedule ADJ,\nLine 8a and fill in the box\nmarked “LOSS”",
        )
        if is_loss is None:
            return no_value(evidence=[form_section, form_loss, inst_loss, inst_112])
        return value(is_loss, evidence=[form_section, form_loss, inst_loss, inst_112])
    if code == "117":
        inst_117 = instruction(
            "va.source_documents.2025_form_760_instructions.section_0011",
            "Enter\nthe amount being recovered as a negative number on\nSchedule ADJ, Line 8.",
        )
        return value(
            boolean(True),
            evidence=[form_section, form_loss, inst_loss, inst_117],
        )
    return no_value(evidence=[form_section, form_loss, inst_loss])


@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_59",
    type="money",
    mode="user_entry",
)
def schedule_adjs_deduction_5_amount(context):
    amount = fact(
        context,
        "schedule_adjs.deductions.deduction_5.amount",
        type="money",
        label="Deduction 5 dollar amount",
        description="Dollar amount for the fifth supplemental deduction from Virginia adjusted gross income on Schedule ADJS (Line 27).",
    )
    is_loss = field(
        context,
        "va.source_documents.2025_schedule_adjs.page_1.field_58",
        type="boolean",
    )
    form_section = embedded("Deductions from Virginia Adjusted Gross Income")
    form_column = embedded("Dollar Amount")
    inst = instruction(
        "va.source_documents.2025_form_760_instructions.section_0009",
        "use the supplemental Schedule ADJS\nto provide the code and amount for each deduction in\nexcess of 3.",
    )
    if amount is None:
        return no_value(evidence=[form_section, form_column, inst])
    if is_loss is True:
        return value(
            abs(amount),
            evidence=[form_section, form_column, embedded("loss"), inst],
        )
    return value(amount, evidence=[form_section, form_column, inst])

@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_60",
    type="text",
    mode="user_entry",
)
def schedule_adjs_deduction_6_code(context):
    code = fact(
        context,
        "schedule_adjs.deductions.deduction_6.code",
        type="text",
        label="Deduction 6 code",
        description="Three-digit code for the sixth supplemental deduction from Virginia adjusted gross income on Schedule ADJS (Line 28).",
    )
    form_section = embedded("Deductions from Virginia Adjusted Gross Income")
    form_column = embedded("Code")
    inst = instruction(
        "va.source_documents.2025_form_760_instructions.section_0009",
        "use the supplemental Schedule ADJS\nto provide the code and amount for each deduction in\nexcess of 3.",
    )
    if code is None:
        return no_value(evidence=[form_section, form_column, inst])
    return value(code, evidence=[form_section, form_column, inst])


@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_61",
    type="boolean",
    mode="user_entry",
)
def schedule_adjs_deduction_6_is_loss(context):
    code = field(
        context,
        "va.source_documents.2025_schedule_adjs.page_1.field_60",
        type="text",
    )
    form_section = embedded("Deductions from Virginia Adjusted Gross Income")
    form_loss = embedded("loss")
    inst_loss = instruction(
        "va.source_documents.2025_form_760_instructions.section_0009",
        "Do not fill in the loss box unless you are claiming a bank\nfranchise deduction (Code 112) or a business interest\ndeduction recovery (Code 117).",
    )
    if code == "112":
        is_loss = fact(
            context,
            "schedule_adjs.deductions.deduction_6.is_loss",
            type="boolean",
            label="Deduction 6 is a loss",
            description="Check if your Virginia Bank Franchise Tax deduction (Code 112) on Schedule ADJS, Line 28 is negative (a loss).",
        )
        inst_112 = instruction(
            "va.source_documents.2025_form_760_instructions.section_0010",
            "If this amount is\nnegative you must enter the\namount on Schedule ADJ,\nLine 8a and fill in the box\nmarked “LOSS”",
        )
        if is_loss is None:
            return no_value(evidence=[form_section, form_loss, inst_loss, inst_112])
        return value(is_loss, evidence=[form_section, form_loss, inst_loss, inst_112])
    if code == "117":
        inst_117 = instruction(
            "va.source_documents.2025_form_760_instructions.section_0011",
            "Enter\nthe amount being recovered as a negative number on\nSchedule ADJ, Line 8.",
        )
        return value(
            boolean(True),
            evidence=[form_section, form_loss, inst_loss, inst_117],
        )
    return no_value(evidence=[form_section, form_loss, inst_loss])


@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_62",
    type="money",
    mode="user_entry",
)
def schedule_adjs_deduction_6_amount(context):
    amount = fact(
        context,
        "schedule_adjs.deductions.deduction_6.amount",
        type="money",
        label="Deduction 6 dollar amount",
        description="Dollar amount for the sixth supplemental deduction from Virginia adjusted gross income on Schedule ADJS (Line 28).",
    )
    is_loss = field(
        context,
        "va.source_documents.2025_schedule_adjs.page_1.field_61",
        type="boolean",
    )
    form_section = embedded("Deductions from Virginia Adjusted Gross Income")
    form_column = embedded("Dollar Amount")
    inst = instruction(
        "va.source_documents.2025_form_760_instructions.section_0009",
        "use the supplemental Schedule ADJS\nto provide the code and amount for each deduction in\nexcess of 3.",
    )
    if amount is None:
        return no_value(evidence=[form_section, form_column, inst])
    if is_loss is True:
        return value(
            abs(amount),
            evidence=[form_section, form_column, embedded("loss"), inst],
        )
    return value(amount, evidence=[form_section, form_column, inst])

@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_63",
    type="text",
    mode="user_entry",
)
def schedule_adjs_deduction_7_code(context):
    code = fact(
        context,
        "schedule_adjs.deductions.deduction_7.code",
        type="text",
        label="Deduction 7 code",
        description="Three-digit code for the seventh supplemental deduction from Virginia adjusted gross income on Schedule ADJS (Line 29).",
    )
    form_section = embedded("Deductions from Virginia Adjusted Gross Income")
    form_column = embedded("Code")
    inst = instruction(
        "va.source_documents.2025_form_760_instructions.section_0009",
        "use the supplemental Schedule ADJS\nto provide the code and amount for each deduction in\nexcess of 3.",
    )
    if code is None:
        return no_value(evidence=[form_section, form_column, inst])
    return value(code, evidence=[form_section, form_column, inst])


@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_64",
    type="boolean",
    mode="user_entry",
)
def schedule_adjs_deduction_7_is_loss(context):
    code = field(
        context,
        "va.source_documents.2025_schedule_adjs.page_1.field_63",
        type="text",
    )
    form_section = embedded("Deductions from Virginia Adjusted Gross Income")
    form_loss = embedded("loss")
    inst_loss = instruction(
        "va.source_documents.2025_form_760_instructions.section_0009",
        "Do not fill in the loss box unless you are claiming a bank\nfranchise deduction (Code 112) or a business interest\ndeduction recovery (Code 117).",
    )
    if code == "112":
        is_loss = fact(
            context,
            "schedule_adjs.deductions.deduction_7.is_loss",
            type="boolean",
            label="Deduction 7 is a loss",
            description="Check if your Virginia Bank Franchise Tax deduction (Code 112) on Schedule ADJS, Line 29 is negative (a loss).",
        )
        inst_112 = instruction(
            "va.source_documents.2025_form_760_instructions.section_0010",
            "If this amount is\nnegative you must enter the\namount on Schedule ADJ,\nLine 8a and fill in the box\nmarked “LOSS”",
        )
        if is_loss is None:
            return no_value(evidence=[form_section, form_loss, inst_loss, inst_112])
        return value(is_loss, evidence=[form_section, form_loss, inst_loss, inst_112])
    if code == "117":
        inst_117 = instruction(
            "va.source_documents.2025_form_760_instructions.section_0011",
            "Enter\nthe amount being recovered as a negative number on\nSchedule ADJ, Line 8.",
        )
        return value(
            boolean(True),
            evidence=[form_section, form_loss, inst_loss, inst_117],
        )
    return no_value(evidence=[form_section, form_loss, inst_loss])


@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_65",
    type="money",
    mode="user_entry",
)
def schedule_adjs_deduction_7_amount(context):
    amount = fact(
        context,
        "schedule_adjs.deductions.deduction_7.amount",
        type="money",
        label="Deduction 7 dollar amount",
        description="Dollar amount for the seventh supplemental deduction from Virginia adjusted gross income on Schedule ADJS (Line 29).",
    )
    is_loss = field(
        context,
        "va.source_documents.2025_schedule_adjs.page_1.field_64",
        type="boolean",
    )
    form_section = embedded("Deductions from Virginia Adjusted Gross Income")
    form_column = embedded("Dollar Amount")
    inst = instruction(
        "va.source_documents.2025_form_760_instructions.section_0009",
        "use the supplemental Schedule ADJS\nto provide the code and amount for each deduction in\nexcess of 3.",
    )
    if amount is None:
        return no_value(evidence=[form_section, form_column, inst])
    if is_loss is True:
        return value(
            abs(amount),
            evidence=[form_section, form_column, embedded("loss"), inst],
        )
    return value(amount, evidence=[form_section, form_column, inst])

@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_66",
    type="text",
    mode="user_entry",
)
def schedule_adjs_deduction_8_code(context):
    code = fact(
        context,
        "schedule_adjs.deductions.deduction_8.code",
        type="text",
        label="Deduction 8 code",
        description="Three-digit code for the eighth supplemental deduction from Virginia adjusted gross income on Schedule ADJS (Line 30).",
    )
    form_section = embedded("Deductions from Virginia Adjusted Gross Income")
    form_column = embedded("Code")
    inst = instruction(
        "va.source_documents.2025_form_760_instructions.section_0009",
        "use the supplemental Schedule ADJS\nto provide the code and amount for each deduction in\nexcess of 3.",
    )
    if code is None:
        return no_value(evidence=[form_section, form_column, inst])
    return value(code, evidence=[form_section, form_column, inst])


@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_67",
    type="boolean",
    mode="user_entry",
)
def schedule_adjs_deduction_8_is_loss(context):
    code = field(
        context,
        "va.source_documents.2025_schedule_adjs.page_1.field_66",
        type="text",
    )
    form_section = embedded("Deductions from Virginia Adjusted Gross Income")
    form_loss = embedded("loss")
    inst_loss = instruction(
        "va.source_documents.2025_form_760_instructions.section_0009",
        "Do not fill in the loss box unless you are claiming a bank\nfranchise deduction (Code 112) or a business interest\ndeduction recovery (Code 117).",
    )
    if code == "112":
        is_loss = fact(
            context,
            "schedule_adjs.deductions.deduction_8.is_loss",
            type="boolean",
            label="Deduction 8 is a loss",
            description="Check if your Virginia Bank Franchise Tax deduction (Code 112) on Schedule ADJS, Line 30 is negative (a loss).",
        )
        inst_112 = instruction(
            "va.source_documents.2025_form_760_instructions.section_0010",
            "If this amount is\nnegative you must enter the\namount on Schedule ADJ,\nLine 8a and fill in the box\nmarked “LOSS”",
        )
        if is_loss is None:
            return no_value(evidence=[form_section, form_loss, inst_loss, inst_112])
        return value(is_loss, evidence=[form_section, form_loss, inst_loss, inst_112])
    if code == "117":
        inst_117 = instruction(
            "va.source_documents.2025_form_760_instructions.section_0011",
            "Enter\nthe amount being recovered as a negative number on\nSchedule ADJ, Line 8.",
        )
        return value(
            boolean(True),
            evidence=[form_section, form_loss, inst_loss, inst_117],
        )
    return no_value(evidence=[form_section, form_loss, inst_loss])


@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_68",
    type="money",
    mode="user_entry",
)
def schedule_adjs_deduction_8_amount(context):
    amount = fact(
        context,
        "schedule_adjs.deductions.deduction_8.amount",
        type="money",
        label="Deduction 8 dollar amount",
        description="Dollar amount for the eighth supplemental deduction from Virginia adjusted gross income on Schedule ADJS (Line 30).",
    )
    is_loss = field(
        context,
        "va.source_documents.2025_schedule_adjs.page_1.field_67",
        type="boolean",
    )
    form_section = embedded("Deductions from Virginia Adjusted Gross Income")
    form_column = embedded("Dollar Amount")
    inst = instruction(
        "va.source_documents.2025_form_760_instructions.section_0009",
        "use the supplemental Schedule ADJS\nto provide the code and amount for each deduction in\nexcess of 3.",
    )
    if amount is None:
        return no_value(evidence=[form_section, form_column, inst])
    if is_loss is True:
        return value(
            abs(amount),
            evidence=[form_section, form_column, embedded("loss"), inst],
        )
    return value(amount, evidence=[form_section, form_column, inst])

@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_69",
    type="text",
    mode="user_entry",
)
def schedule_adjs_deduction_9_code(context):
    code = fact(
        context,
        "schedule_adjs.deductions.deduction_9.code",
        type="text",
        label="Deduction 9 code",
        description="Three-digit code for the ninth supplemental deduction from Virginia adjusted gross income on Schedule ADJS (Line 31).",
    )
    form_section = embedded("Deductions from Virginia Adjusted Gross Income")
    form_column = embedded("Code")
    inst = instruction(
        "va.source_documents.2025_form_760_instructions.section_0009",
        "use the supplemental Schedule ADJS\nto provide the code and amount for each deduction in\nexcess of 3.",
    )
    if code is None:
        return no_value(evidence=[form_section, form_column, inst])
    return value(code, evidence=[form_section, form_column, inst])


@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_70",
    type="boolean",
    mode="user_entry",
)
def schedule_adjs_deduction_9_is_loss(context):
    code = field(
        context,
        "va.source_documents.2025_schedule_adjs.page_1.field_69",
        type="text",
    )
    form_section = embedded("Deductions from Virginia Adjusted Gross Income")
    form_loss = embedded("loss")
    inst_loss = instruction(
        "va.source_documents.2025_form_760_instructions.section_0009",
        "Do not fill in the loss box unless you are claiming a bank\nfranchise deduction (Code 112) or a business interest\ndeduction recovery (Code 117).",
    )
    if code == "112":
        is_loss = fact(
            context,
            "schedule_adjs.deductions.deduction_9.is_loss",
            type="boolean",
            label="Deduction 9 is a loss",
            description="Check if your Virginia Bank Franchise Tax deduction (Code 112) on Schedule ADJS, Line 31 is negative (a loss).",
        )
        inst_112 = instruction(
            "va.source_documents.2025_form_760_instructions.section_0010",
            "If this amount is\nnegative you must enter the\namount on Schedule ADJ,\nLine 8a and fill in the box\nmarked “LOSS”",
        )
        if is_loss is None:
            return no_value(evidence=[form_section, form_loss, inst_loss, inst_112])
        return value(is_loss, evidence=[form_section, form_loss, inst_loss, inst_112])
    if code == "117":
        inst_117 = instruction(
            "va.source_documents.2025_form_760_instructions.section_0011",
            "Enter\nthe amount being recovered as a negative number on\nSchedule ADJ, Line 8.",
        )
        return value(
            boolean(True),
            evidence=[form_section, form_loss, inst_loss, inst_117],
        )
    return no_value(evidence=[form_section, form_loss, inst_loss])


@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_71",
    type="money",
    mode="user_entry",
)
def schedule_adjs_deduction_9_amount(context):
    amount = fact(
        context,
        "schedule_adjs.deductions.deduction_9.amount",
        type="money",
        label="Deduction 9 dollar amount",
        description="Dollar amount for the ninth supplemental deduction from Virginia adjusted gross income on Schedule ADJS (Line 31).",
    )
    is_loss = field(
        context,
        "va.source_documents.2025_schedule_adjs.page_1.field_70",
        type="boolean",
    )
    form_section = embedded("Deductions from Virginia Adjusted Gross Income")
    form_column = embedded("Dollar Amount")
    inst = instruction(
        "va.source_documents.2025_form_760_instructions.section_0009",
        "use the supplemental Schedule ADJS\nto provide the code and amount for each deduction in\nexcess of 3.",
    )
    if amount is None:
        return no_value(evidence=[form_section, form_column, inst])
    if is_loss is True:
        return value(
            abs(amount),
            evidence=[form_section, form_column, embedded("loss"), inst],
        )
    return value(amount, evidence=[form_section, form_column, inst])

@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_72",
    type="text",
    mode="user_entry",
)
def schedule_adjs_deduction_10_code(context):
    code = fact(
        context,
        "schedule_adjs.deductions.deduction_10.code",
        type="text",
        label="Deduction 10 code",
        description="Three-digit code for the tenth supplemental deduction from Virginia adjusted gross income on Schedule ADJS (Line 32).",
    )
    form_section = embedded("Deductions from Virginia Adjusted Gross Income")
    form_column = embedded("Code")
    inst = instruction(
        "va.source_documents.2025_form_760_instructions.section_0009",
        "use the supplemental Schedule ADJS\nto provide the code and amount for each deduction in\nexcess of 3.",
    )
    if code is None:
        return no_value(evidence=[form_section, form_column, inst])
    return value(code, evidence=[form_section, form_column, inst])


@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_73",
    type="boolean",
    mode="user_entry",
)
def schedule_adjs_deduction_10_is_loss(context):
    code = field(
        context,
        "va.source_documents.2025_schedule_adjs.page_1.field_72",
        type="text",
    )
    form_section = embedded("Deductions from Virginia Adjusted Gross Income")
    form_loss = embedded("loss")
    inst_loss = instruction(
        "va.source_documents.2025_form_760_instructions.section_0009",
        "Do not fill in the loss box unless you are claiming a bank\nfranchise deduction (Code 112) or a business interest\ndeduction recovery (Code 117).",
    )
    if code == "112":
        is_loss = fact(
            context,
            "schedule_adjs.deductions.deduction_10.is_loss",
            type="boolean",
            label="Deduction 10 is a loss",
            description="Check if your Virginia Bank Franchise Tax deduction (Code 112) on Schedule ADJS, Line 32 is negative (a loss).",
        )
        inst_112 = instruction(
            "va.source_documents.2025_form_760_instructions.section_0010",
            "If this amount is\nnegative you must enter the\namount on Schedule ADJ,\nLine 8a and fill in the box\nmarked “LOSS”",
        )
        if is_loss is None:
            return no_value(evidence=[form_section, form_loss, inst_loss, inst_112])
        return value(is_loss, evidence=[form_section, form_loss, inst_loss, inst_112])
    if code == "117":
        inst_117 = instruction(
            "va.source_documents.2025_form_760_instructions.section_0011",
            "Enter\nthe amount being recovered as a negative number on\nSchedule ADJ, Line 8.",
        )
        return value(
            boolean(True),
            evidence=[form_section, form_loss, inst_loss, inst_117],
        )
    return no_value(evidence=[form_section, form_loss, inst_loss])


@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_74",
    type="money",
    mode="user_entry",
)
def schedule_adjs_deduction_10_amount(context):
    amount = fact(
        context,
        "schedule_adjs.deductions.deduction_10.amount",
        type="money",
        label="Deduction 10 dollar amount",
        description="Dollar amount for the tenth supplemental deduction from Virginia adjusted gross income on Schedule ADJS (Line 32).",
    )
    is_loss = field(
        context,
        "va.source_documents.2025_schedule_adjs.page_1.field_73",
        type="boolean",
    )
    form_section = embedded("Deductions from Virginia Adjusted Gross Income")
    form_column = embedded("Dollar Amount")
    inst = instruction(
        "va.source_documents.2025_form_760_instructions.section_0009",
        "use the supplemental Schedule ADJS\nto provide the code and amount for each deduction in\nexcess of 3.",
    )
    if amount is None:
        return no_value(evidence=[form_section, form_column, inst])
    if is_loss is True:
        return value(
            abs(amount),
            evidence=[form_section, form_column, embedded("loss"), inst],
        )
    return value(amount, evidence=[form_section, form_column, inst])


@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_75",
    type="boolean",
    mode="calculated",
    provides="schedule_adjs.deductions.total.is_loss",
)
def schedule_adjs_total_deductions_is_loss(context):
    d1 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_47", type="money")
    d2 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_50", type="money")
    d3 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_53", type="money")
    d4 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_56", type="money")
    d5 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_59", type="money")
    d6 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_62", type="money")
    d7 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_65", type="money")
    d8 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_68", type="money")
    d9 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_71", type="money")
    d10 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_74", type="money")
    line_label = embedded("33. Total Deductions")
    loss_label = embedded("loss")
    note = embedded(
        "Include the amount from Line 33 in total of all deductions\non Line 9 of Schedule ADJ or Schedule 763 ADJ."
    )
    if (
        d1 is None
        and d2 is None
        and d3 is None
        and d4 is None
        and d5 is None
        and d6 is None
        and d7 is None
        and d8 is None
        and d9 is None
        and d10 is None
    ):
        return no_value(evidence=[line_label, loss_label, note])
    l1 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_46", type="boolean")
    l2 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_49", type="boolean")
    l3 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_52", type="boolean")
    l4 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_55", type="boolean")
    l5 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_58", type="boolean")
    l6 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_61", type="boolean")
    l7 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_64", type="boolean")
    l8 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_67", type="boolean")
    l9 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_70", type="boolean")
    l10 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_73", type="boolean")
    a1 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_47", type="money", blank="zero")
    a2 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_50", type="money", blank="zero")
    a3 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_53", type="money", blank="zero")
    a4 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_56", type="money", blank="zero")
    a5 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_59", type="money", blank="zero")
    a6 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_62", type="money", blank="zero")
    a7 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_65", type="money", blank="zero")
    a8 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_68", type="money", blank="zero")
    a9 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_71", type="money", blank="zero")
    a10 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_74", type="money", blank="zero")
    s1 = dollars(0) - abs(a1) if l1 is True else a1
    s2 = dollars(0) - abs(a2) if l2 is True else a2
    s3 = dollars(0) - abs(a3) if l3 is True else a3
    s4 = dollars(0) - abs(a4) if l4 is True else a4
    s5 = dollars(0) - abs(a5) if l5 is True else a5
    s6 = dollars(0) - abs(a6) if l6 is True else a6
    s7 = dollars(0) - abs(a7) if l7 is True else a7
    s8 = dollars(0) - abs(a8) if l8 is True else a8
    s9 = dollars(0) - abs(a9) if l9 is True else a9
    s10 = dollars(0) - abs(a10) if l10 is True else a10
    total = s1 + s2 + s3 + s4 + s5 + s6 + s7 + s8 + s9 + s10
    if total < dollars(0):
        return value(boolean(True), evidence=[line_label, loss_label, note])
    return value(boolean(False), evidence=[line_label, loss_label, note])


@field_rule(
    target="va.source_documents.2025_schedule_adjs.page_1.field_76",
    type="money",
    mode="calculated",
    provides="schedule_adjs.deductions.total",
)
def schedule_adjs_total_deductions(context):
    d1 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_47", type="money")
    d2 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_50", type="money")
    d3 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_53", type="money")
    d4 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_56", type="money")
    d5 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_59", type="money")
    d6 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_62", type="money")
    d7 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_65", type="money")
    d8 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_68", type="money")
    d9 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_71", type="money")
    d10 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_74", type="money")
    line_label = embedded("33. Total Deductions")
    loss_label = embedded("loss")
    note = embedded(
        "Include the amount from Line 33 in total of all deductions\non Line 9 of Schedule ADJ or Schedule 763 ADJ."
    )
    if (
        d1 is None
        and d2 is None
        and d3 is None
        and d4 is None
        and d5 is None
        and d6 is None
        and d7 is None
        and d8 is None
        and d9 is None
        and d10 is None
    ):
        return no_value(evidence=[line_label, note])
    l1 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_46", type="boolean")
    l2 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_49", type="boolean")
    l3 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_52", type="boolean")
    l4 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_55", type="boolean")
    l5 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_58", type="boolean")
    l6 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_61", type="boolean")
    l7 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_64", type="boolean")
    l8 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_67", type="boolean")
    l9 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_70", type="boolean")
    l10 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_73", type="boolean")
    a1 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_47", type="money", blank="zero")
    a2 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_50", type="money", blank="zero")
    a3 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_53", type="money", blank="zero")
    a4 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_56", type="money", blank="zero")
    a5 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_59", type="money", blank="zero")
    a6 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_62", type="money", blank="zero")
    a7 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_65", type="money", blank="zero")
    a8 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_68", type="money", blank="zero")
    a9 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_71", type="money", blank="zero")
    a10 = field(context, "va.source_documents.2025_schedule_adjs.page_1.field_74", type="money", blank="zero")
    s1 = dollars(0) - abs(a1) if l1 is True else a1
    s2 = dollars(0) - abs(a2) if l2 is True else a2
    s3 = dollars(0) - abs(a3) if l3 is True else a3
    s4 = dollars(0) - abs(a4) if l4 is True else a4
    s5 = dollars(0) - abs(a5) if l5 is True else a5
    s6 = dollars(0) - abs(a6) if l6 is True else a6
    s7 = dollars(0) - abs(a7) if l7 is True else a7
    s8 = dollars(0) - abs(a8) if l8 is True else a8
    s9 = dollars(0) - abs(a9) if l9 is True else a9
    s10 = dollars(0) - abs(a10) if l10 is True else a10
    total = s1 + s2 + s3 + s4 + s5 + s6 + s7 + s8 + s9 + s10
    if total < dollars(0):
        return value(abs(total), evidence=[line_label, loss_label, note])
    return value(total, evidence=[line_label, note])
