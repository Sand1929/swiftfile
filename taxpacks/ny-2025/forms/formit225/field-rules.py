@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_1.field_1",
    type="text",
    mode="copied",
)
def name_as_shown_on_return(context):
    name = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name(s) as shown on return",
    )
    return value(name, evidence=[embedded("Name(s) as shown on return")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_1.field_2",
    type="text",
    mode="copied",
)
def identifying_number_as_shown_on_return(context):
    id_num = fact(
        context,
        "taxpayer_identifying_number",
        type="text",
        label="Identifying number as shown on return",
    )
    return value(id_num, evidence=[embedded("Identifying number as shown on return")])

@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_1.field_3",
    type="choice",
    mode="choice",
)
def return_filed_it_201(context):
    selected = choice(
        context,
        "return_filed",
        label="Return you are filing",
        options={
            "IT-201": "IT-201",
            "IT-203": "IT-203",
            "IT-204": "IT-204",
            "IT-205": "IT-205",
        },
    )
    if selected == "IT-201":
        return value(
            "IT-201",
            evidence=[
                embedded("Mark an X in the box identifying the return you are filing:"),
                embedded("IT-201"),
            ],
        )
    return no_value(
        evidence=[
            embedded("Mark an X in the box identifying the return you are filing:"),
            embedded("IT-201"),
        ]
    )


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_1.field_4",
    type="choice",
    mode="choice",
)
def return_filed_it_203(context):
    selected = choice(
        context,
        "return_filed",
        label="Return you are filing",
        options={
            "IT-201": "IT-201",
            "IT-203": "IT-203",
            "IT-204": "IT-204",
            "IT-205": "IT-205",
        },
    )
    if selected == "IT-203":
        return value(
            "IT-203",
            evidence=[
                embedded("Mark an X in the box identifying the return you are filing:"),
                embedded("IT-203"),
            ],
        )
    return no_value(
        evidence=[
            embedded("Mark an X in the box identifying the return you are filing:"),
            embedded("IT-203"),
        ]
    )


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_1.field_5",
    type="choice",
    mode="choice",
)
def return_filed_it_204(context):
    selected = choice(
        context,
        "return_filed",
        label="Return you are filing",
        options={
            "IT-201": "IT-201",
            "IT-203": "IT-203",
            "IT-204": "IT-204",
            "IT-205": "IT-205",
        },
    )
    if selected == "IT-204":
        return value(
            "IT-204",
            evidence=[
                embedded("Mark an X in the box identifying the return you are filing:"),
                embedded("IT-204"),
            ],
        )
    return no_value(
        evidence=[
            embedded("Mark an X in the box identifying the return you are filing:"),
            embedded("IT-204"),
        ]
    )


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_1.field_6",
    type="choice",
    mode="choice",
)
def return_filed_it_205(context):
    selected = choice(
        context,
        "return_filed",
        label="Return you are filing",
        options={
            "IT-201": "IT-201",
            "IT-203": "IT-203",
            "IT-204": "IT-204",
            "IT-205": "IT-205",
        },
    )
    if selected == "IT-205":
        return value(
            "IT-205",
            evidence=[
                embedded("Mark an X in the box identifying the return you are filing:"),
                embedded("IT-205"),
            ],
        )
    return no_value(
        evidence=[
            embedded("Mark an X in the box identifying the return you are filing:"),
            embedded("IT-205"),
        ]
    )

@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_1.field_7",
    type="text",
    mode="user_entry",
)
def addition_code_1a(context):
    code = fact(
        context,
        "addition_code_1a",
        type="text",
        label="Schedule A, Part 1, line 1a Number A -",
    )
    if code is None:
        return no_value(evidence=[embedded("1a"), embedded("A -")])
    return value(code, evidence=[embedded("1a"), embedded("A -")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_1.field_8",
    type="money",
    mode="user_entry",
)
def addition_total_amount_1a(context):
    amount = fact(
        context,
        "addition_total_amount_1a",
        type="money",
        label="Schedule A, Part 1, line 1a Column A - Total amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("1a"), embedded("A - Total amount")])
    return value(amount, evidence=[embedded("1a"), embedded("A - Total amount")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_1.field_9",
    type="money",
    mode="user_entry",
)
def addition_nys_allocated_amount_1a(context):
    amount = fact(
        context,
        "addition_nys_allocated_amount_1a",
        type="money",
        label="Schedule A, Part 1, line 1a Column B - NYS allocated amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("1a"), embedded("B - NYS allocated amount")])
    return value(amount, evidence=[embedded("1a"), embedded("B - NYS allocated amount")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_1.field_10",
    type="text",
    mode="user_entry",
)
def addition_code_1b(context):
    code = fact(
        context,
        "addition_code_1b",
        type="text",
        label="Schedule A, Part 1, line 1b Number A -",
    )
    if code is None:
        return no_value(evidence=[embedded("1b"), embedded("A -")])
    return value(code, evidence=[embedded("1b"), embedded("A -")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_1.field_11",
    type="money",
    mode="user_entry",
)
def addition_total_amount_1b(context):
    amount = fact(
        context,
        "addition_total_amount_1b",
        type="money",
        label="Schedule A, Part 1, line 1b Column A - Total amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("1b"), embedded("A - Total amount")])
    return value(amount, evidence=[embedded("1b"), embedded("A - Total amount")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_1.field_12",
    type="money",
    mode="user_entry",
)
def addition_nys_allocated_amount_1b(context):
    amount = fact(
        context,
        "addition_nys_allocated_amount_1b",
        type="money",
        label="Schedule A, Part 1, line 1b Column B - NYS allocated amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("1b"), embedded("B - NYS allocated amount")])
    return value(amount, evidence=[embedded("1b"), embedded("B - NYS allocated amount")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_1.field_13",
    type="text",
    mode="user_entry",
)
def addition_code_1c(context):
    code = fact(
        context,
        "addition_code_1c",
        type="text",
        label="Schedule A, Part 1, line 1c Number A -",
    )
    if code is None:
        return no_value(evidence=[embedded("1c"), embedded("A -")])
    return value(code, evidence=[embedded("1c"), embedded("A -")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_1.field_14",
    type="money",
    mode="user_entry",
)
def addition_total_amount_1c(context):
    amount = fact(
        context,
        "addition_total_amount_1c",
        type="money",
        label="Schedule A, Part 1, line 1c Column A - Total amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("1c"), embedded("A - Total amount")])
    return value(amount, evidence=[embedded("1c"), embedded("A - Total amount")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_1.field_15",
    type="money",
    mode="user_entry",
)
def addition_nys_allocated_amount_1c(context):
    amount = fact(
        context,
        "addition_nys_allocated_amount_1c",
        type="money",
        label="Schedule A, Part 1, line 1c Column B - NYS allocated amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("1c"), embedded("B - NYS allocated amount")])
    return value(amount, evidence=[embedded("1c"), embedded("B - NYS allocated amount")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_1.field_16",
    type="text",
    mode="user_entry",
)
def addition_code_1d(context):
    code = fact(
        context,
        "addition_code_1d",
        type="text",
        label="Schedule A, Part 1, line 1d Number A -",
    )
    if code is None:
        return no_value(evidence=[embedded("1d"), embedded("A -")])
    return value(code, evidence=[embedded("1d"), embedded("A -")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_1.field_17",
    type="money",
    mode="user_entry",
)
def addition_total_amount_1d(context):
    amount = fact(
        context,
        "addition_total_amount_1d",
        type="money",
        label="Schedule A, Part 1, line 1d Column A - Total amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("1d"), embedded("A - Total amount")])
    return value(amount, evidence=[embedded("1d"), embedded("A - Total amount")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_1.field_18",
    type="money",
    mode="user_entry",
)
def addition_nys_allocated_amount_1d(context):
    amount = fact(
        context,
        "addition_nys_allocated_amount_1d",
        type="money",
        label="Schedule A, Part 1, line 1d Column B - NYS allocated amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("1d"), embedded("B - NYS allocated amount")])
    return value(amount, evidence=[embedded("1d"), embedded("B - NYS allocated amount")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_1.field_19",
    type="text",
    mode="user_entry",
)
def addition_code_1e(context):
    code = fact(
        context,
        "addition_code_1e",
        type="text",
        label="Schedule A, Part 1, line 1e Number A -",
    )
    if code is None:
        return no_value(evidence=[embedded("1e"), embedded("A -")])
    return value(code, evidence=[embedded("1e"), embedded("A -")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_1.field_20",
    type="money",
    mode="user_entry",
)
def addition_total_amount_1e(context):
    amount = fact(
        context,
        "addition_total_amount_1e",
        type="money",
        label="Schedule A, Part 1, line 1e Column A - Total amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("1e"), embedded("A - Total amount")])
    return value(amount, evidence=[embedded("1e"), embedded("A - Total amount")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_1.field_21",
    type="money",
    mode="user_entry",
)
def addition_nys_allocated_amount_1e(context):
    amount = fact(
        context,
        "addition_nys_allocated_amount_1e",
        type="money",
        label="Schedule A, Part 1, line 1e Column B - NYS allocated amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("1e"), embedded("B - NYS allocated amount")])
    return value(amount, evidence=[embedded("1e"), embedded("B - NYS allocated amount")])

@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_1.field_22",
    type="text",
    mode="user_entry",
)
def addition_code_1f(context):
    code = fact(
        context,
        "addition_code_1f",
        type="text",
        label="Schedule A, Part 1, line 1f Number A -",
    )
    if code is None:
        return no_value(evidence=[embedded("1f"), embedded("A -")])
    return value(code, evidence=[embedded("1f"), embedded("A -")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_1.field_23",
    type="money",
    mode="user_entry",
)
def addition_total_amount_1f(context):
    amount = fact(
        context,
        "addition_total_amount_1f",
        type="money",
        label="Schedule A, Part 1, line 1f Column A - Total amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("1f"), embedded("A - Total amount")])
    return value(amount, evidence=[embedded("1f"), embedded("A - Total amount")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_1.field_24",
    type="money",
    mode="user_entry",
)
def addition_nys_allocated_amount_1f(context):
    amount = fact(
        context,
        "addition_nys_allocated_amount_1f",
        type="money",
        label="Schedule A, Part 1, line 1f Column B - NYS allocated amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("1f"), embedded("B - NYS allocated amount")])
    return value(amount, evidence=[embedded("1f"), embedded("B - NYS allocated amount")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_1.field_25",
    type="text",
    mode="user_entry",
)
def addition_code_1g(context):
    code = fact(
        context,
        "addition_code_1g",
        type="text",
        label="Schedule A, Part 1, line 1g Number A -",
    )
    if code is None:
        return no_value(evidence=[embedded("1g"), embedded("A -")])
    return value(code, evidence=[embedded("1g"), embedded("A -")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_1.field_26",
    type="money",
    mode="user_entry",
)
def addition_total_amount_1g(context):
    amount = fact(
        context,
        "addition_total_amount_1g",
        type="money",
        label="Schedule A, Part 1, line 1g Column A - Total amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("1g"), embedded("A - Total amount")])
    return value(amount, evidence=[embedded("1g"), embedded("A - Total amount")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_1.field_27",
    type="money",
    mode="user_entry",
)
def addition_nys_allocated_amount_1g(context):
    amount = fact(
        context,
        "addition_nys_allocated_amount_1g",
        type="money",
        label="Schedule A, Part 1, line 1g Column B - NYS allocated amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("1g"), embedded("B - NYS allocated amount")])
    return value(amount, evidence=[embedded("1g"), embedded("B - NYS allocated amount")])

@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_1.field_28",
    type="money",
    mode="calculated",
    provides="addition_part_1_lines_1a_through_1g_total",
)
def addition_part_1_lines_1a_through_1g_total(context):
    line_1a = field(
        context,
        "ny.source_documents.it225_2025_fill_in.page_1.field_8",
        type="money",
        blank="zero",
    )
    line_1b = field(
        context,
        "ny.source_documents.it225_2025_fill_in.page_1.field_11",
        type="money",
        blank="zero",
    )
    line_1c = field(
        context,
        "ny.source_documents.it225_2025_fill_in.page_1.field_14",
        type="money",
        blank="zero",
    )
    line_1d = field(
        context,
        "ny.source_documents.it225_2025_fill_in.page_1.field_17",
        type="money",
        blank="zero",
    )
    line_1e = field(
        context,
        "ny.source_documents.it225_2025_fill_in.page_1.field_20",
        type="money",
        blank="zero",
    )
    line_1f = field(
        context,
        "ny.source_documents.it225_2025_fill_in.page_1.field_23",
        type="money",
        blank="zero",
    )
    line_1g = field(
        context,
        "ny.source_documents.it225_2025_fill_in.page_1.field_26",
        type="money",
        blank="zero",
    )
    total = (
        line_1a
        + line_1b
        + line_1c
        + line_1d
        + line_1e
        + line_1f
        + line_1g
    )
    return value(
        total,
        evidence=[embedded("2 Total (add column A, lines 1a through 1g)")],
    )


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_1.field_29",
    type="money",
    mode="user_entry",
)
def addition_part_1_additional_forms_total(context):
    amount = fact(
        context,
        "addition_part_1_additional_forms_total",
        type="money",
        label="Total of Schedule A, Part 1, column A amounts from additional Form(s) IT-225, if any",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded(
                    "3 Total of Schedule A, Part 1, column A amounts from additional Form(s) IT-225, if any"
                )
            ]
        )
    return value(
        amount,
        evidence=[
            embedded(
                "3 Total of Schedule A, Part 1, column A amounts from additional Form(s) IT-225, if any"
            )
        ],
    )


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_1.field_30",
    type="money",
    mode="calculated",
    provides="addition_part_1_total",
)
def addition_part_1_total(context):
    line_2 = field(
        context,
        "ny.source_documents.it225_2025_fill_in.page_1.field_28",
        type="money",
        blank="zero",
    )
    line_3 = field(
        context,
        "ny.source_documents.it225_2025_fill_in.page_1.field_29",
        type="money",
        blank="zero",
    )
    total = line_2 + line_3
    return value(
        total,
        evidence=[embedded("4 Add lines 2 and 3")],
    )

@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_1.field_31",
    type="text",
    mode="user_entry",
)
def addition_code_5a(context):
    code = fact(
        context,
        "addition_code_5a",
        type="text",
        label="Schedule A, Part 2, line 5a Number EA -",
    )
    if code is None:
        return no_value(evidence=[embedded("5a"), embedded("EA -")])
    return value(code, evidence=[embedded("5a"), embedded("EA -")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_1.field_32",
    type="money",
    mode="user_entry",
)
def addition_total_amount_5a(context):
    amount = fact(
        context,
        "addition_total_amount_5a",
        type="money",
        label="Schedule A, Part 2, line 5a Column A - Total amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("5a"), embedded("A - Total amount")])
    return value(amount, evidence=[embedded("5a"), embedded("A - Total amount")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_1.field_33",
    type="money",
    mode="user_entry",
)
def addition_nys_allocated_amount_5a(context):
    amount = fact(
        context,
        "addition_nys_allocated_amount_5a",
        type="money",
        label="Schedule A, Part 2, line 5a Column B - NYS allocated amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("5a"), embedded("B - NYS allocated amount")])
    return value(amount, evidence=[embedded("5a"), embedded("B - NYS allocated amount")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_1.field_34",
    type="text",
    mode="user_entry",
)
def addition_code_5b(context):
    code = fact(
        context,
        "addition_code_5b",
        type="text",
        label="Schedule A, Part 2, line 5b Number EA -",
    )
    if code is None:
        return no_value(evidence=[embedded("5b"), embedded("EA -")])
    return value(code, evidence=[embedded("5b"), embedded("EA -")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_1.field_35",
    type="money",
    mode="user_entry",
)
def addition_total_amount_5b(context):
    amount = fact(
        context,
        "addition_total_amount_5b",
        type="money",
        label="Schedule A, Part 2, line 5b Column A - Total amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("5b"), embedded("A - Total amount")])
    return value(amount, evidence=[embedded("5b"), embedded("A - Total amount")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_1.field_36",
    type="money",
    mode="user_entry",
)
def addition_nys_allocated_amount_5b(context):
    amount = fact(
        context,
        "addition_nys_allocated_amount_5b",
        type="money",
        label="Schedule A, Part 2, line 5b Column B - NYS allocated amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("5b"), embedded("B - NYS allocated amount")])
    return value(amount, evidence=[embedded("5b"), embedded("B - NYS allocated amount")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_1.field_37",
    type="text",
    mode="user_entry",
)
def addition_code_5c(context):
    code = fact(
        context,
        "addition_code_5c",
        type="text",
        label="Schedule A, Part 2, line 5c Number EA -",
    )
    if code is None:
        return no_value(evidence=[embedded("5c"), embedded("EA -")])
    return value(code, evidence=[embedded("5c"), embedded("EA -")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_1.field_38",
    type="money",
    mode="user_entry",
)
def addition_total_amount_5c(context):
    amount = fact(
        context,
        "addition_total_amount_5c",
        type="money",
        label="Schedule A, Part 2, line 5c Column A - Total amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("5c"), embedded("A - Total amount")])
    return value(amount, evidence=[embedded("5c"), embedded("A - Total amount")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_1.field_39",
    type="money",
    mode="user_entry",
)
def addition_nys_allocated_amount_5c(context):
    amount = fact(
        context,
        "addition_nys_allocated_amount_5c",
        type="money",
        label="Schedule A, Part 2, line 5c Column B - NYS allocated amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("5c"), embedded("B - NYS allocated amount")])
    return value(amount, evidence=[embedded("5c"), embedded("B - NYS allocated amount")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_1.field_40",
    type="text",
    mode="user_entry",
)
def addition_code_5d(context):
    code = fact(
        context,
        "addition_code_5d",
        type="text",
        label="Schedule A, Part 2, line 5d Number EA -",
    )
    if code is None:
        return no_value(evidence=[embedded("5d"), embedded("EA -")])
    return value(code, evidence=[embedded("5d"), embedded("EA -")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_1.field_41",
    type="money",
    mode="user_entry",
)
def addition_total_amount_5d(context):
    amount = fact(
        context,
        "addition_total_amount_5d",
        type="money",
        label="Schedule A, Part 2, line 5d Column A - Total amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("5d"), embedded("A - Total amount")])
    return value(amount, evidence=[embedded("5d"), embedded("A - Total amount")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_1.field_42",
    type="money",
    mode="user_entry",
)
def addition_nys_allocated_amount_5d(context):
    amount = fact(
        context,
        "addition_nys_allocated_amount_5d",
        type="money",
        label="Schedule A, Part 2, line 5d Column B - NYS allocated amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("5d"), embedded("B - NYS allocated amount")])
    return value(amount, evidence=[embedded("5d"), embedded("B - NYS allocated amount")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_1.field_43",
    type="text",
    mode="user_entry",
)
def addition_code_5e(context):
    code = fact(
        context,
        "addition_code_5e",
        type="text",
        label="Schedule A, Part 2, line 5e Number EA -",
    )
    if code is None:
        return no_value(evidence=[embedded("5e"), embedded("EA -")])
    return value(code, evidence=[embedded("5e"), embedded("EA -")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_1.field_44",
    type="money",
    mode="user_entry",
)
def addition_total_amount_5e(context):
    amount = fact(
        context,
        "addition_total_amount_5e",
        type="money",
        label="Schedule A, Part 2, line 5e Column A - Total amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("5e"), embedded("A - Total amount")])
    return value(amount, evidence=[embedded("5e"), embedded("A - Total amount")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_1.field_45",
    type="money",
    mode="user_entry",
)
def addition_nys_allocated_amount_5e(context):
    amount = fact(
        context,
        "addition_nys_allocated_amount_5e",
        type="money",
        label="Schedule A, Part 2, line 5e Column B - NYS allocated amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("5e"), embedded("B - NYS allocated amount")])
    return value(amount, evidence=[embedded("5e"), embedded("B - NYS allocated amount")])

@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_1.field_46",
    type="text",
    mode="user_entry",
)
def addition_code_5f(context):
    code = fact(
        context,
        "addition_code_5f",
        type="text",
        label="Schedule A, Part 2, line 5f Number EA -",
    )
    if code is None:
        return no_value(evidence=[embedded("5f"), embedded("EA -")])
    return value(code, evidence=[embedded("5f"), embedded("EA -")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_1.field_47",
    type="money",
    mode="user_entry",
)
def addition_total_amount_5f(context):
    amount = fact(
        context,
        "addition_total_amount_5f",
        type="money",
        label="Schedule A, Part 2, line 5f Column A - Total amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("5f"), embedded("A - Total amount")])
    return value(amount, evidence=[embedded("5f"), embedded("A - Total amount")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_1.field_48",
    type="money",
    mode="user_entry",
)
def addition_nys_allocated_amount_5f(context):
    amount = fact(
        context,
        "addition_nys_allocated_amount_5f",
        type="money",
        label="Schedule A, Part 2, line 5f Column B - NYS allocated amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("5f"), embedded("B - NYS allocated amount")])
    return value(amount, evidence=[embedded("5f"), embedded("B - NYS allocated amount")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_1.field_49",
    type="text",
    mode="user_entry",
)
def addition_code_5g(context):
    code = fact(
        context,
        "addition_code_5g",
        type="text",
        label="Schedule A, Part 2, line 5g Number EA -",
    )
    if code is None:
        return no_value(evidence=[embedded("5g"), embedded("EA -")])
    return value(code, evidence=[embedded("5g"), embedded("EA -")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_1.field_50",
    type="money",
    mode="user_entry",
)
def addition_total_amount_5g(context):
    amount = fact(
        context,
        "addition_total_amount_5g",
        type="money",
        label="Schedule A, Part 2, line 5g Column A - Total amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("5g"), embedded("A - Total amount")])
    return value(amount, evidence=[embedded("5g"), embedded("A - Total amount")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_1.field_51",
    type="money",
    mode="user_entry",
)
def addition_nys_allocated_amount_5g(context):
    amount = fact(
        context,
        "addition_nys_allocated_amount_5g",
        type="money",
        label="Schedule A, Part 2, line 5g Column B - NYS allocated amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("5g"), embedded("B - NYS allocated amount")])
    return value(amount, evidence=[embedded("5g"), embedded("B - NYS allocated amount")])

@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_1.field_52",
    type="money",
    mode="calculated",
    provides="addition_part_2_lines_5a_through_5g_total",
)
def addition_part_2_lines_5a_through_5g_total(context):
    line_5a = field(
        context,
        "ny.source_documents.it225_2025_fill_in.page_1.field_32",
        type="money",
        blank="zero",
    )
    line_5b = field(
        context,
        "ny.source_documents.it225_2025_fill_in.page_1.field_35",
        type="money",
        blank="zero",
    )
    line_5c = field(
        context,
        "ny.source_documents.it225_2025_fill_in.page_1.field_38",
        type="money",
        blank="zero",
    )
    line_5d = field(
        context,
        "ny.source_documents.it225_2025_fill_in.page_1.field_41",
        type="money",
        blank="zero",
    )
    line_5e = field(
        context,
        "ny.source_documents.it225_2025_fill_in.page_1.field_44",
        type="money",
        blank="zero",
    )
    line_5f = field(
        context,
        "ny.source_documents.it225_2025_fill_in.page_1.field_47",
        type="money",
        blank="zero",
    )
    line_5g = field(
        context,
        "ny.source_documents.it225_2025_fill_in.page_1.field_50",
        type="money",
        blank="zero",
    )
    total = (
        line_5a
        + line_5b
        + line_5c
        + line_5d
        + line_5e
        + line_5f
        + line_5g
    )
    return value(
        total,
        evidence=[embedded("6 Total (add column A, lines 5a through 5g)")],
    )


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_1.field_53",
    type="money",
    mode="user_entry",
)
def addition_part_2_additional_forms_total(context):
    amount = fact(
        context,
        "addition_part_2_additional_forms_total",
        type="money",
        label="Total of Schedule A, Part 2, column A amounts from additional Form(s) IT-225, if any",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded(
                    "7 Total of Schedule A, Part 2, column A amounts from additional Form(s) IT-225, if any"
                )
            ]
        )
    return value(
        amount,
        evidence=[
            embedded(
                "7 Total of Schedule A, Part 2, column A amounts from additional Form(s) IT-225, if any"
            )
        ],
    )


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_1.field_54",
    type="money",
    mode="calculated",
    provides="addition_part_2_total",
)
def addition_part_2_total(context):
    line_6 = field(
        context,
        "ny.source_documents.it225_2025_fill_in.page_1.field_52",
        type="money",
        blank="zero",
    )
    line_7 = field(
        context,
        "ny.source_documents.it225_2025_fill_in.page_1.field_53",
        type="money",
        blank="zero",
    )
    total = line_6 + line_7
    return value(
        total,
        evidence=[embedded("8 Add lines 6 and 7")],
    )


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_1.field_55",
    type="money",
    mode="calculated",
    provides="total_additions",
)
def total_additions(context):
    line_4 = field(
        context,
        "ny.source_documents.it225_2025_fill_in.page_1.field_30",
        type="money",
        blank="zero",
    )
    line_8 = field(
        context,
        "ny.source_documents.it225_2025_fill_in.page_1.field_54",
        type="money",
        blank="zero",
    )
    total = line_4 + line_8
    ev = [embedded("9 Total additions (add lines 4 and 8; see instructions)")]
    if total == dollars(0):
        return no_value(evidence=ev)
    return value(
        total,
        evidence=ev,
    )

@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_2.field_1",
    type="text",
    mode="user_entry",
)
def subtraction_code_10a(context):
    code = fact(
        context,
        "subtraction_code_10a",
        type="text",
        label="Schedule B, Part 1, line 10a Number S -",
    )
    if code is None:
        return no_value(evidence=[embedded("10a"), embedded("S -")])
    return value(code, evidence=[embedded("10a"), embedded("S -")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_2.field_2",
    type="money",
    mode="user_entry",
)
def subtraction_total_amount_10a(context):
    amount = fact(
        context,
        "subtraction_total_amount_10a",
        type="money",
        label="Schedule B, Part 1, line 10a Column A - Total amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("10a"), embedded("A - Total amount")])
    return value(amount, evidence=[embedded("10a"), embedded("A - Total amount")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_2.field_3",
    type="money",
    mode="user_entry",
)
def subtraction_nys_allocated_amount_10a(context):
    amount = fact(
        context,
        "subtraction_nys_allocated_amount_10a",
        type="money",
        label="Schedule B, Part 1, line 10a Column B - NYS allocated amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("10a"), embedded("B - NYS allocated amount")])
    return value(amount, evidence=[embedded("10a"), embedded("B - NYS allocated amount")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_2.field_4",
    type="text",
    mode="user_entry",
)
def subtraction_code_10b(context):
    code = fact(
        context,
        "subtraction_code_10b",
        type="text",
        label="Schedule B, Part 1, line 10b Number S -",
    )
    if code is None:
        return no_value(evidence=[embedded("10b"), embedded("S -")])
    return value(code, evidence=[embedded("10b"), embedded("S -")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_2.field_5",
    type="money",
    mode="user_entry",
)
def subtraction_total_amount_10b(context):
    amount = fact(
        context,
        "subtraction_total_amount_10b",
        type="money",
        label="Schedule B, Part 1, line 10b Column A - Total amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("10b"), embedded("A - Total amount")])
    return value(amount, evidence=[embedded("10b"), embedded("A - Total amount")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_2.field_6",
    type="money",
    mode="user_entry",
)
def subtraction_nys_allocated_amount_10b(context):
    amount = fact(
        context,
        "subtraction_nys_allocated_amount_10b",
        type="money",
        label="Schedule B, Part 1, line 10b Column B - NYS allocated amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("10b"), embedded("B - NYS allocated amount")])
    return value(amount, evidence=[embedded("10b"), embedded("B - NYS allocated amount")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_2.field_7",
    type="text",
    mode="user_entry",
)
def subtraction_code_10c(context):
    code = fact(
        context,
        "subtraction_code_10c",
        type="text",
        label="Schedule B, Part 1, line 10c Number S -",
    )
    if code is None:
        return no_value(evidence=[embedded("10c"), embedded("S -")])
    return value(code, evidence=[embedded("10c"), embedded("S -")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_2.field_8",
    type="money",
    mode="user_entry",
)
def subtraction_total_amount_10c(context):
    amount = fact(
        context,
        "subtraction_total_amount_10c",
        type="money",
        label="Schedule B, Part 1, line 10c Column A - Total amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("10c"), embedded("A - Total amount")])
    return value(amount, evidence=[embedded("10c"), embedded("A - Total amount")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_2.field_9",
    type="money",
    mode="user_entry",
)
def subtraction_nys_allocated_amount_10c(context):
    amount = fact(
        context,
        "subtraction_nys_allocated_amount_10c",
        type="money",
        label="Schedule B, Part 1, line 10c Column B - NYS allocated amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("10c"), embedded("B - NYS allocated amount")])
    return value(amount, evidence=[embedded("10c"), embedded("B - NYS allocated amount")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_2.field_10",
    type="text",
    mode="user_entry",
)
def subtraction_code_10d(context):
    code = fact(
        context,
        "subtraction_code_10d",
        type="text",
        label="Schedule B, Part 1, line 10d Number S -",
    )
    if code is None:
        return no_value(evidence=[embedded("10d"), embedded("S -")])
    return value(code, evidence=[embedded("10d"), embedded("S -")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_2.field_11",
    type="money",
    mode="user_entry",
)
def subtraction_total_amount_10d(context):
    amount = fact(
        context,
        "subtraction_total_amount_10d",
        type="money",
        label="Schedule B, Part 1, line 10d Column A - Total amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("10d"), embedded("A - Total amount")])
    return value(amount, evidence=[embedded("10d"), embedded("A - Total amount")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_2.field_12",
    type="money",
    mode="user_entry",
)
def subtraction_nys_allocated_amount_10d(context):
    amount = fact(
        context,
        "subtraction_nys_allocated_amount_10d",
        type="money",
        label="Schedule B, Part 1, line 10d Column B - NYS allocated amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("10d"), embedded("B - NYS allocated amount")])
    return value(amount, evidence=[embedded("10d"), embedded("B - NYS allocated amount")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_2.field_13",
    type="text",
    mode="user_entry",
)
def subtraction_code_10e(context):
    code = fact(
        context,
        "subtraction_code_10e",
        type="text",
        label="Schedule B, Part 1, line 10e Number S -",
    )
    if code is None:
        return no_value(evidence=[embedded("10e"), embedded("S -")])
    return value(code, evidence=[embedded("10e"), embedded("S -")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_2.field_14",
    type="money",
    mode="user_entry",
)
def subtraction_total_amount_10e(context):
    amount = fact(
        context,
        "subtraction_total_amount_10e",
        type="money",
        label="Schedule B, Part 1, line 10e Column A - Total amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("10e"), embedded("A - Total amount")])
    return value(amount, evidence=[embedded("10e"), embedded("A - Total amount")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_2.field_15",
    type="money",
    mode="user_entry",
)
def subtraction_nys_allocated_amount_10e(context):
    amount = fact(
        context,
        "subtraction_nys_allocated_amount_10e",
        type="money",
        label="Schedule B, Part 1, line 10e Column B - NYS allocated amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("10e"), embedded("B - NYS allocated amount")])
    return value(amount, evidence=[embedded("10e"), embedded("B - NYS allocated amount")])

@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_2.field_16",
    type="text",
    mode="user_entry",
)
def subtraction_code_10f(context):
    code = fact(
        context,
        "subtraction_code_10f",
        type="text",
        label="Schedule B, Part 1, line 10f Number S -",
    )
    if code is None:
        return no_value(evidence=[embedded("10f"), embedded("S -")])
    return value(code, evidence=[embedded("10f"), embedded("S -")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_2.field_17",
    type="money",
    mode="user_entry",
)
def subtraction_total_amount_10f(context):
    amount = fact(
        context,
        "subtraction_total_amount_10f",
        type="money",
        label="Schedule B, Part 1, line 10f Column A - Total amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("10f"), embedded("A - Total amount")])
    return value(amount, evidence=[embedded("10f"), embedded("A - Total amount")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_2.field_18",
    type="money",
    mode="user_entry",
)
def subtraction_nys_allocated_amount_10f(context):
    amount = fact(
        context,
        "subtraction_nys_allocated_amount_10f",
        type="money",
        label="Schedule B, Part 1, line 10f Column B - NYS allocated amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("10f"), embedded("B - NYS allocated amount")])
    return value(amount, evidence=[embedded("10f"), embedded("B - NYS allocated amount")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_2.field_19",
    type="text",
    mode="user_entry",
)
def subtraction_code_10g(context):
    code = fact(
        context,
        "subtraction_code_10g",
        type="text",
        label="Schedule B, Part 1, line 10g Number S -",
    )
    if code is None:
        return no_value(evidence=[embedded("10g"), embedded("S -")])
    return value(code, evidence=[embedded("10g"), embedded("S -")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_2.field_20",
    type="money",
    mode="user_entry",
)
def subtraction_total_amount_10g(context):
    amount = fact(
        context,
        "subtraction_total_amount_10g",
        type="money",
        label="Schedule B, Part 1, line 10g Column A - Total amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("10g"), embedded("A - Total amount")])
    return value(amount, evidence=[embedded("10g"), embedded("A - Total amount")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_2.field_21",
    type="money",
    mode="user_entry",
)
def subtraction_nys_allocated_amount_10g(context):
    amount = fact(
        context,
        "subtraction_nys_allocated_amount_10g",
        type="money",
        label="Schedule B, Part 1, line 10g Column B - NYS allocated amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("10g"), embedded("B - NYS allocated amount")])
    return value(amount, evidence=[embedded("10g"), embedded("B - NYS allocated amount")])

@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_2.field_22",
    type="money",
    mode="calculated",
    provides="subtraction_part_1_lines_10a_through_10g_total",
)
def subtraction_part_1_lines_10a_through_10g_total(context):
    line_10a = field(
        context,
        "ny.source_documents.it225_2025_fill_in.page_2.field_2",
        type="money",
        blank="zero",
    )
    line_10b = field(
        context,
        "ny.source_documents.it225_2025_fill_in.page_2.field_5",
        type="money",
        blank="zero",
    )
    line_10c = field(
        context,
        "ny.source_documents.it225_2025_fill_in.page_2.field_8",
        type="money",
        blank="zero",
    )
    line_10d = field(
        context,
        "ny.source_documents.it225_2025_fill_in.page_2.field_11",
        type="money",
        blank="zero",
    )
    line_10e = field(
        context,
        "ny.source_documents.it225_2025_fill_in.page_2.field_14",
        type="money",
        blank="zero",
    )
    line_10f = field(
        context,
        "ny.source_documents.it225_2025_fill_in.page_2.field_17",
        type="money",
        blank="zero",
    )
    line_10g = field(
        context,
        "ny.source_documents.it225_2025_fill_in.page_2.field_20",
        type="money",
        blank="zero",
    )
    total = (
        line_10a
        + line_10b
        + line_10c
        + line_10d
        + line_10e
        + line_10f
        + line_10g
    )
    return value(
        total,
        evidence=[embedded("11 Total (add column A, lines 10a through 10g)")],
    )


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_2.field_23",
    type="money",
    mode="user_entry",
)
def subtraction_part_1_additional_forms_total(context):
    amount = fact(
        context,
        "subtraction_part_1_additional_forms_total",
        type="money",
        label="Total of Schedule B, Part 1, column A amounts from additional Form(s) IT-225, if any",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded(
                    "12 Total of Schedule B, Part 1, column A amounts from additional Form(s) IT-225, if any"
                )
            ]
        )
    return value(
        amount,
        evidence=[
            embedded(
                "12 Total of Schedule B, Part 1, column A amounts from additional Form(s) IT-225, if any"
            )
        ],
    )


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_2.field_24",
    type="money",
    mode="calculated",
    provides="subtraction_part_1_total",
)
def subtraction_part_1_total(context):
    line_11 = field(
        context,
        "ny.source_documents.it225_2025_fill_in.page_2.field_22",
        type="money",
        blank="zero",
    )
    line_12 = field(
        context,
        "ny.source_documents.it225_2025_fill_in.page_2.field_23",
        type="money",
        blank="zero",
    )
    total = line_11 + line_12
    return value(
        total,
        evidence=[embedded("13 Add lines 11 and 12")],
    )

@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_2.field_25",
    type="text",
    mode="user_entry",
)
def subtraction_code_14a(context):
    code = fact(
        context,
        "subtraction_code_14a",
        type="text",
        label="Schedule B, Part 2, line 14a Number ES -",
    )
    if code is None:
        return no_value(evidence=[embedded("14a"), embedded("ES -")])
    return value(code, evidence=[embedded("14a"), embedded("ES -")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_2.field_26",
    type="money",
    mode="user_entry",
)
def subtraction_total_amount_14a(context):
    amount = fact(
        context,
        "subtraction_total_amount_14a",
        type="money",
        label="Schedule B, Part 2, line 14a Column A - Total amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("14a"), embedded("A - Total amount")])
    return value(amount, evidence=[embedded("14a"), embedded("A - Total amount")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_2.field_27",
    type="money",
    mode="user_entry",
)
def subtraction_nys_allocated_amount_14a(context):
    amount = fact(
        context,
        "subtraction_nys_allocated_amount_14a",
        type="money",
        label="Schedule B, Part 2, line 14a Column B - NYS allocated amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("14a"), embedded("B - NYS allocated amount")])
    return value(amount, evidence=[embedded("14a"), embedded("B - NYS allocated amount")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_2.field_28",
    type="text",
    mode="user_entry",
)
def subtraction_code_14b(context):
    code = fact(
        context,
        "subtraction_code_14b",
        type="text",
        label="Schedule B, Part 2, line 14b Number ES -",
    )
    if code is None:
        return no_value(evidence=[embedded("14b"), embedded("ES -")])
    return value(code, evidence=[embedded("14b"), embedded("ES -")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_2.field_29",
    type="money",
    mode="user_entry",
)
def subtraction_total_amount_14b(context):
    amount = fact(
        context,
        "subtraction_total_amount_14b",
        type="money",
        label="Schedule B, Part 2, line 14b Column A - Total amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("14b"), embedded("A - Total amount")])
    return value(amount, evidence=[embedded("14b"), embedded("A - Total amount")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_2.field_30",
    type="money",
    mode="user_entry",
)
def subtraction_nys_allocated_amount_14b(context):
    amount = fact(
        context,
        "subtraction_nys_allocated_amount_14b",
        type="money",
        label="Schedule B, Part 2, line 14b Column B - NYS allocated amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("14b"), embedded("B - NYS allocated amount")])
    return value(amount, evidence=[embedded("14b"), embedded("B - NYS allocated amount")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_2.field_31",
    type="text",
    mode="user_entry",
)
def subtraction_code_14c(context):
    code = fact(
        context,
        "subtraction_code_14c",
        type="text",
        label="Schedule B, Part 2, line 14c Number ES -",
    )
    if code is None:
        return no_value(evidence=[embedded("14c"), embedded("ES -")])
    return value(code, evidence=[embedded("14c"), embedded("ES -")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_2.field_32",
    type="money",
    mode="user_entry",
)
def subtraction_total_amount_14c(context):
    amount = fact(
        context,
        "subtraction_total_amount_14c",
        type="money",
        label="Schedule B, Part 2, line 14c Column A - Total amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("14c"), embedded("A - Total amount")])
    return value(amount, evidence=[embedded("14c"), embedded("A - Total amount")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_2.field_33",
    type="money",
    mode="user_entry",
)
def subtraction_nys_allocated_amount_14c(context):
    amount = fact(
        context,
        "subtraction_nys_allocated_amount_14c",
        type="money",
        label="Schedule B, Part 2, line 14c Column B - NYS allocated amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("14c"), embedded("B - NYS allocated amount")])
    return value(amount, evidence=[embedded("14c"), embedded("B - NYS allocated amount")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_2.field_34",
    type="text",
    mode="user_entry",
)
def subtraction_code_14d(context):
    code = fact(
        context,
        "subtraction_code_14d",
        type="text",
        label="Schedule B, Part 2, line 14d Number ES -",
    )
    if code is None:
        return no_value(evidence=[embedded("14d"), embedded("ES -")])
    return value(code, evidence=[embedded("14d"), embedded("ES -")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_2.field_35",
    type="money",
    mode="user_entry",
)
def subtraction_total_amount_14d(context):
    amount = fact(
        context,
        "subtraction_total_amount_14d",
        type="money",
        label="Schedule B, Part 2, line 14d Column A - Total amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("14d"), embedded("A - Total amount")])
    return value(amount, evidence=[embedded("14d"), embedded("A - Total amount")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_2.field_36",
    type="money",
    mode="user_entry",
)
def subtraction_nys_allocated_amount_14d(context):
    amount = fact(
        context,
        "subtraction_nys_allocated_amount_14d",
        type="money",
        label="Schedule B, Part 2, line 14d Column B - NYS allocated amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("14d"), embedded("B - NYS allocated amount")])
    return value(amount, evidence=[embedded("14d"), embedded("B - NYS allocated amount")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_2.field_37",
    type="text",
    mode="user_entry",
)
def subtraction_code_14e(context):
    code = fact(
        context,
        "subtraction_code_14e",
        type="text",
        label="Schedule B, Part 2, line 14e Number ES -",
    )
    if code is None:
        return no_value(evidence=[embedded("14e"), embedded("ES -")])
    return value(code, evidence=[embedded("14e"), embedded("ES -")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_2.field_38",
    type="money",
    mode="user_entry",
)
def subtraction_total_amount_14e(context):
    amount = fact(
        context,
        "subtraction_total_amount_14e",
        type="money",
        label="Schedule B, Part 2, line 14e Column A - Total amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("14e"), embedded("A - Total amount")])
    return value(amount, evidence=[embedded("14e"), embedded("A - Total amount")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_2.field_39",
    type="money",
    mode="user_entry",
)
def subtraction_nys_allocated_amount_14e(context):
    amount = fact(
        context,
        "subtraction_nys_allocated_amount_14e",
        type="money",
        label="Schedule B, Part 2, line 14e Column B - NYS allocated amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("14e"), embedded("B - NYS allocated amount")])
    return value(amount, evidence=[embedded("14e"), embedded("B - NYS allocated amount")])

@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_2.field_40",
    type="text",
    mode="user_entry",
)
def subtraction_code_14f(context):
    code = fact(
        context,
        "subtraction_code_14f",
        type="text",
        label="Schedule B, Part 2, line 14f Number ES -",
    )
    if code is None:
        return no_value(evidence=[embedded("14f"), embedded("ES -")])
    return value(code, evidence=[embedded("14f"), embedded("ES -")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_2.field_41",
    type="money",
    mode="user_entry",
)
def subtraction_total_amount_14f(context):
    amount = fact(
        context,
        "subtraction_total_amount_14f",
        type="money",
        label="Schedule B, Part 2, line 14f Column A - Total amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("14f"), embedded("A - Total amount")])
    return value(amount, evidence=[embedded("14f"), embedded("A - Total amount")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_2.field_42",
    type="money",
    mode="user_entry",
)
def subtraction_nys_allocated_amount_14f(context):
    amount = fact(
        context,
        "subtraction_nys_allocated_amount_14f",
        type="money",
        label="Schedule B, Part 2, line 14f Column B - NYS allocated amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("14f"), embedded("B - NYS allocated amount")])
    return value(amount, evidence=[embedded("14f"), embedded("B - NYS allocated amount")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_2.field_43",
    type="text",
    mode="user_entry",
)
def subtraction_code_14g(context):
    code = fact(
        context,
        "subtraction_code_14g",
        type="text",
        label="Schedule B, Part 2, line 14g Number ES -",
    )
    if code is None:
        return no_value(evidence=[embedded("14g"), embedded("ES -")])
    return value(code, evidence=[embedded("14g"), embedded("ES -")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_2.field_44",
    type="money",
    mode="user_entry",
)
def subtraction_total_amount_14g(context):
    amount = fact(
        context,
        "subtraction_total_amount_14g",
        type="money",
        label="Schedule B, Part 2, line 14g Column A - Total amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("14g"), embedded("A - Total amount")])
    return value(amount, evidence=[embedded("14g"), embedded("A - Total amount")])


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_2.field_45",
    type="money",
    mode="user_entry",
)
def subtraction_nys_allocated_amount_14g(context):
    amount = fact(
        context,
        "subtraction_nys_allocated_amount_14g",
        type="money",
        label="Schedule B, Part 2, line 14g Column B - NYS allocated amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("14g"), embedded("B - NYS allocated amount")])
    return value(amount, evidence=[embedded("14g"), embedded("B - NYS allocated amount")])

@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_2.field_46",
    type="money",
    mode="calculated",
    provides="subtraction_part_2_lines_14a_through_14g_total",
)
def subtraction_part_2_lines_14a_through_14g_total(context):
    line_14a = field(
        context,
        "ny.source_documents.it225_2025_fill_in.page_2.field_26",
        type="money",
        blank="zero",
    )
    line_14b = field(
        context,
        "ny.source_documents.it225_2025_fill_in.page_2.field_29",
        type="money",
        blank="zero",
    )
    line_14c = field(
        context,
        "ny.source_documents.it225_2025_fill_in.page_2.field_32",
        type="money",
        blank="zero",
    )
    line_14d = field(
        context,
        "ny.source_documents.it225_2025_fill_in.page_2.field_35",
        type="money",
        blank="zero",
    )
    line_14e = field(
        context,
        "ny.source_documents.it225_2025_fill_in.page_2.field_38",
        type="money",
        blank="zero",
    )
    line_14f = field(
        context,
        "ny.source_documents.it225_2025_fill_in.page_2.field_41",
        type="money",
        blank="zero",
    )
    line_14g = field(
        context,
        "ny.source_documents.it225_2025_fill_in.page_2.field_44",
        type="money",
        blank="zero",
    )
    total = (
        line_14a
        + line_14b
        + line_14c
        + line_14d
        + line_14e
        + line_14f
        + line_14g
    )
    return value(
        total,
        evidence=[embedded("15 Total (add column A, lines 14a through 14g)")],
    )


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_2.field_47",
    type="money",
    mode="user_entry",
)
def subtraction_part_2_additional_forms_total(context):
    amount = fact(
        context,
        "subtraction_part_2_additional_forms_total",
        type="money",
        label="Total of Schedule B, Part 2, column A amounts from additional Form(s) IT-225, if any",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded(
                    "16 Total of Schedule B, Part 2, column A amounts from additional Form(s) IT-225, if any"
                )
            ]
        )
    return value(
        amount,
        evidence=[
            embedded(
                "16 Total of Schedule B, Part 2, column A amounts from additional Form(s) IT-225, if any"
            )
        ],
    )


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_2.field_48",
    type="money",
    mode="calculated",
    provides="subtraction_part_2_total",
)
def subtraction_part_2_total(context):
    line_15 = field(
        context,
        "ny.source_documents.it225_2025_fill_in.page_2.field_46",
        type="money",
        blank="zero",
    )
    line_16 = field(
        context,
        "ny.source_documents.it225_2025_fill_in.page_2.field_47",
        type="money",
        blank="zero",
    )
    total = line_15 + line_16
    return value(
        total,
        evidence=[embedded("17 Add lines 15 and 16")],
    )


@field_rule(
    target="ny.source_documents.it225_2025_fill_in.page_2.field_49",
    type="money",
    mode="calculated",
    provides="other_subtractions",
)
def other_subtractions(context):
    line_13 = field(
        context,
        "ny.source_documents.it225_2025_fill_in.page_2.field_24",
        type="money",
        blank="zero",
    )
    line_17 = field(
        context,
        "ny.source_documents.it225_2025_fill_in.page_2.field_48",
        type="money",
        blank="zero",
    )
    total = line_13 + line_17
    ev = [embedded("18 Total subtractions (add lines 13 and 17; see instructions)")]
    if total == dollars(0):
        return no_value(evidence=ev)
    return value(
        total,
        evidence=ev,
    )
