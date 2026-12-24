@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_1",
    type="text",
    mode="copied",
)
def taxpayer_name(context):
    name = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name as shown on income tax return",
    )
    return value(name, evidence=[embedded("Name(s) as shown on your Form IT-201")])


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_2",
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
    return value(ssn, evidence=[embedded("Your Social Security number")])


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_3",
    type="choice",
    mode="choice",
)
def public_corruption_conviction_yes(context):
    conviction = choice(
        context,
        "public_corruption_conviction",
        label="Public corruption conviction",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if conviction == "yes":
        return value("yes", evidence=[embedded("Yes")])
    return no_value(evidence=[embedded("Yes")])


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_4",
    type="choice",
    mode="choice",
)
def public_corruption_conviction_no(context):
    conviction = choice(
        context,
        "public_corruption_conviction",
        label="Public corruption conviction",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if conviction == "no":
        return value("no", evidence=[embedded("No")])
    return no_value(evidence=[embedded("No")])


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_5",
    type="money",
    mode="user_entry",
)
def accumulation_distribution_credit(context):
    credit = fact(
        context,
        "accumulation_distribution_credit",
        type="money",
        label="Accumulation distribution credit",
    )
    return value(
        credit,
        evidence=[
            embedded("1 Accumulation distribution credit (submit computation)")
        ],
    )

@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_6",
    type="text",
    mode="user_entry",
)
def other_nonrefundable_noncarryover_credit_code_2a(context):
    code = fact(
        context,
        "other_nonrefundable_noncarryover_credit_code.credit_2a",
        type="text",
        label="Other nonrefundable, non-carryover credits Code",
    )
    return value(
        code,
        evidence=[
            embedded(
                "Line 2a Other Nonrefundable/non-carryover credits (from the chart on page 97; attach all applicable forms), code"
            )
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_7",
    type="money",
    mode="user_entry",
)
def other_nonrefundable_noncarryover_credit_amount_2a(context):
    amount = fact(
        context,
        "other_nonrefundable_noncarryover_credit_amount.credit_2a",
        type="money",
        label="Other nonrefundable, non-carryover credits Amount",
    )
    return value(
        amount,
        evidence=[
            embedded("2 Other nonrefundable, non-carryover credits"),
            embedded("Amount"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_8",
    type="text",
    mode="user_entry",
)
def other_nonrefundable_noncarryover_credit_code_2b(context):
    code = fact(
        context,
        "other_nonrefundable_noncarryover_credit_code.credit_2b",
        type="text",
        label="Other nonrefundable, non-carryover credits Code",
    )
    return value(
        code,
        evidence=[
            embedded("2 Other nonrefundable, non-carryover credits"),
            embedded("Code"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_9",
    type="money",
    mode="user_entry",
)
def other_nonrefundable_noncarryover_credit_amount_2b(context):
    amount = fact(
        context,
        "other_nonrefundable_noncarryover_credit_amount.credit_2b",
        type="money",
        label="Other nonrefundable, non-carryover credits Amount",
    )
    return value(
        amount,
        evidence=[
            embedded(
                "Line 2b Other Nonrefundable/non-carryover credits (from the chart on page 97; attach all applicable forms), dollars"
            )
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_10",
    type="money",
    mode="calculated",
    provides="total_other_nonrefundable_noncarryover_credits",
)
def total_other_nonrefundable_noncarryover_credits(context):
    line_2a = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_7",
        type="money",
    )
    line_2b = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_9",
        type="money",
    )
    citation = embedded(
        "Total other nonrefundable, non-carryover credits (add lines 2a and 2b)"
    )
    if line_2a is None and line_2b is None:
        return no_value(evidence=[citation])
    amt_2a = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_7",
        type="money",
        blank="zero",
    )
    amt_2b = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_9",
        type="money",
        blank="zero",
    )
    return value(amt_2a + amt_2b, evidence=[citation])

@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_11",
    type="money",
    mode="user_entry",
)
def long_term_care_insurance_credit(context):
    credit = semantic_value(context, "credit_used_current_year", type="money")
    if credit is None:
        credit = fact(
            context,
            "long_term_care_insurance_credit",
            type="money",
            label="Long-term care insurance credit",
        )
    return value(
        credit, evidence=[embedded("3 Long-term care insurance credit")]
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_12",
    type="money",
    mode="user_entry",
)
def investment_credit(context):
    credit = fact(
        context,
        "investment_credit",
        type="money",
        label="Investment credit",
    )
    return value(credit, evidence=[embedded("4 Investment credit")])


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_13",
    type="money",
    mode="user_entry",
)
def solar_energy_system_equipment_credit(context):
    credit = semantic_value(
        context, "solar_equipment_credit_applied_current_year", type="money"
    )
    if credit is None:
        credit = fact(
            context,
            "solar_energy_system_equipment_credit",
            type="money",
            label="Solar energy system equipment credit",
        )
    return value(
        credit, evidence=[embedded("5 Solar energy system equipment credit")]
    )

@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_14",
    type="text",
    mode="user_entry",
)
def other_nonrefundable_carryover_credit_code_6a(context):
    code = fact(
        context,
        "other_nonrefundable_carryover_credit_code.credit_6a",
        type="text",
        label="Other nonrefundable, carryover credits Code",
    )
    return value(
        code,
        evidence=[
            embedded("6 Other nonrefundable, carryover credits"),
            embedded("Code"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_15",
    type="money",
    mode="user_entry",
)
def other_nonrefundable_carryover_credit_amount_6a(context):
    amount = fact(
        context,
        "other_nonrefundable_carryover_credit_amount.credit_6a",
        type="money",
        label="Other nonrefundable, carryover credits Amount",
    )
    return value(
        amount,
        evidence=[
            embedded("6 Other nonrefundable, carryover credits"),
            embedded("Amount"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_16",
    type="text",
    mode="user_entry",
)
def other_nonrefundable_carryover_credit_code_6b(context):
    code = fact(
        context,
        "other_nonrefundable_carryover_credit_code.credit_6b",
        type="text",
        label="Other nonrefundable, carryover credits Code",
    )
    return value(
        code,
        evidence=[
            embedded("6 Other nonrefundable, carryover credits"),
            embedded("Code"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_17",
    type="money",
    mode="user_entry",
)
def other_nonrefundable_carryover_credit_amount_6b(context):
    amount = fact(
        context,
        "other_nonrefundable_carryover_credit_amount.credit_6b",
        type="money",
        label="Other nonrefundable, carryover credits Amount",
    )
    return value(
        amount,
        evidence=[
            embedded("6 Other nonrefundable, carryover credits"),
            embedded("Amount"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_18",
    type="text",
    mode="user_entry",
)
def other_nonrefundable_carryover_credit_code_6c(context):
    code = fact(
        context,
        "other_nonrefundable_carryover_credit_code.credit_6c",
        type="text",
        label="Other nonrefundable, carryover credits Code",
    )
    return value(
        code,
        evidence=[
            embedded("6 Other nonrefundable, carryover credits"),
            embedded("Code"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_19",
    type="money",
    mode="user_entry",
)
def other_nonrefundable_carryover_credit_amount_6c(context):
    amount = fact(
        context,
        "other_nonrefundable_carryover_credit_amount.credit_6c",
        type="money",
        label="Other nonrefundable, carryover credits Amount",
    )
    return value(
        amount,
        evidence=[
            embedded("6 Other nonrefundable, carryover credits"),
            embedded("Amount"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_20",
    type="text",
    mode="user_entry",
)
def other_nonrefundable_carryover_credit_code_6d(context):
    code = fact(
        context,
        "other_nonrefundable_carryover_credit_code.credit_6d",
        type="text",
        label="Other nonrefundable, carryover credits Code",
    )
    return value(
        code,
        evidence=[
            embedded("6 Other nonrefundable, carryover credits"),
            embedded("Code"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_21",
    type="money",
    mode="user_entry",
)
def other_nonrefundable_carryover_credit_amount_6d(context):
    amount = fact(
        context,
        "other_nonrefundable_carryover_credit_amount.credit_6d",
        type="money",
        label="Other nonrefundable, carryover credits Amount",
    )
    return value(
        amount,
        evidence=[
            embedded("6 Other nonrefundable, carryover credits"),
            embedded("Amount"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_22",
    type="text",
    mode="user_entry",
)
def other_nonrefundable_carryover_credit_code_6e(context):
    code = fact(
        context,
        "other_nonrefundable_carryover_credit_code.credit_6e",
        type="text",
        label="Other nonrefundable, carryover credits Code",
    )
    return value(
        code,
        evidence=[
            embedded("6 Other nonrefundable, carryover credits"),
            embedded("Code"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_23",
    type="money",
    mode="user_entry",
)
def other_nonrefundable_carryover_credit_amount_6e(context):
    amount = fact(
        context,
        "other_nonrefundable_carryover_credit_amount.credit_6e",
        type="money",
        label="Other nonrefundable, carryover credits Amount",
    )
    return value(
        amount,
        evidence=[
            embedded("6 Other nonrefundable, carryover credits"),
            embedded("Amount"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_24",
    type="text",
    mode="user_entry",
)
def other_nonrefundable_carryover_credit_code_6f(context):
    code = fact(
        context,
        "other_nonrefundable_carryover_credit_code.credit_6f",
        type="text",
        label="Other nonrefundable, carryover credits Code",
    )
    return value(
        code,
        evidence=[
            embedded("6 Other nonrefundable, carryover credits"),
            embedded("Code"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_25",
    type="money",
    mode="user_entry",
)
def other_nonrefundable_carryover_credit_amount_6f(context):
    amount = fact(
        context,
        "other_nonrefundable_carryover_credit_amount.credit_6f",
        type="money",
        label="Other nonrefundable, carryover credits Amount",
    )
    return value(
        amount,
        evidence=[
            embedded("6 Other nonrefundable, carryover credits"),
            embedded("Amount"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_26",
    type="text",
    mode="user_entry",
)
def other_nonrefundable_carryover_credit_code_6g(context):
    code = fact(
        context,
        "other_nonrefundable_carryover_credit_code.credit_6g",
        type="text",
        label="Other nonrefundable, carryover credits Code",
    )
    return value(
        code,
        evidence=[
            embedded("6 Other nonrefundable, carryover credits"),
            embedded("Code"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_27",
    type="money",
    mode="user_entry",
)
def other_nonrefundable_carryover_credit_amount_6g(context):
    amount = fact(
        context,
        "other_nonrefundable_carryover_credit_amount.credit_6g",
        type="money",
        label="Other nonrefundable, carryover credits Amount",
    )
    return value(
        amount,
        evidence=[
            embedded("6 Other nonrefundable, carryover credits"),
            embedded("Amount"),
        ],
    )

@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_28",
    type="text",
    mode="user_entry",
)
def other_nonrefundable_carryover_credit_code_6h(context):
    code = fact(
        context,
        "other_nonrefundable_carryover_credit_code.credit_6h",
        type="text",
        label="Other nonrefundable, carryover credits Code",
    )
    return value(
        code,
        evidence=[
            embedded("6 Other nonrefundable, carryover credits"),
            embedded("Code"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_29",
    type="money",
    mode="user_entry",
)
def other_nonrefundable_carryover_credit_amount_6h(context):
    amount = fact(
        context,
        "other_nonrefundable_carryover_credit_amount.credit_6h",
        type="money",
        label="Other nonrefundable, carryover credits Amount",
    )
    return value(
        amount,
        evidence=[
            embedded("6 Other nonrefundable, carryover credits"),
            embedded("Amount"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_30",
    type="text",
    mode="user_entry",
)
def other_nonrefundable_carryover_credit_code_6i(context):
    code = fact(
        context,
        "other_nonrefundable_carryover_credit_code.credit_6i",
        type="text",
        label="Other nonrefundable, carryover credits Code",
    )
    return value(
        code,
        evidence=[
            embedded("6 Other nonrefundable, carryover credits"),
            embedded("Code"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_31",
    type="money",
    mode="user_entry",
)
def other_nonrefundable_carryover_credit_amount_6i(context):
    amount = fact(
        context,
        "other_nonrefundable_carryover_credit_amount.credit_6i",
        type="money",
        label="Other nonrefundable, carryover credits Amount",
    )
    return value(
        amount,
        evidence=[
            embedded("6 Other nonrefundable, carryover credits"),
            embedded("Amount"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_32",
    type="text",
    mode="user_entry",
)
def other_nonrefundable_carryover_credit_code_6j(context):
    code = fact(
        context,
        "other_nonrefundable_carryover_credit_code.credit_6j",
        type="text",
        label="Other nonrefundable, carryover credits Code",
    )
    return value(
        code,
        evidence=[
            embedded("6 Other nonrefundable, carryover credits"),
            embedded("Code"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_33",
    type="money",
    mode="user_entry",
)
def other_nonrefundable_carryover_credit_amount_6j(context):
    amount = fact(
        context,
        "other_nonrefundable_carryover_credit_amount.credit_6j",
        type="money",
        label="Other nonrefundable, carryover credits Amount",
    )
    return value(
        amount,
        evidence=[
            embedded("6 Other nonrefundable, carryover credits"),
            embedded("Amount"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_34",
    type="text",
    mode="user_entry",
)
def other_nonrefundable_carryover_credit_code_6k(context):
    code = fact(
        context,
        "other_nonrefundable_carryover_credit_code.credit_6k",
        type="text",
        label="Other nonrefundable, carryover credits Code",
    )
    return value(
        code,
        evidence=[
            embedded("6 Other nonrefundable, carryover credits"),
            embedded("Code"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_35",
    type="money",
    mode="user_entry",
)
def other_nonrefundable_carryover_credit_amount_6k(context):
    amount = fact(
        context,
        "other_nonrefundable_carryover_credit_amount.credit_6k",
        type="money",
        label="Other nonrefundable, carryover credits Amount",
    )
    return value(
        amount,
        evidence=[
            embedded("6 Other nonrefundable, carryover credits"),
            embedded("Amount"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_36",
    type="text",
    mode="user_entry",
)
def other_nonrefundable_carryover_credit_code_6l(context):
    code = fact(
        context,
        "other_nonrefundable_carryover_credit_code.credit_6l",
        type="text",
        label="Other nonrefundable, carryover credits Code",
    )
    return value(
        code,
        evidence=[
            embedded("6 Other nonrefundable, carryover credits"),
            embedded("Code"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_37",
    type="money",
    mode="user_entry",
)
def other_nonrefundable_carryover_credit_amount_6l(context):
    amount = fact(
        context,
        "other_nonrefundable_carryover_credit_amount.credit_6l",
        type="money",
        label="Other nonrefundable, carryover credits Amount",
    )
    return value(
        amount,
        evidence=[
            embedded("6 Other nonrefundable, carryover credits"),
            embedded("Amount"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_38",
    type="text",
    mode="user_entry",
)
def other_nonrefundable_carryover_credit_code_6m(context):
    code = fact(
        context,
        "other_nonrefundable_carryover_credit_code.credit_6m",
        type="text",
        label="Other nonrefundable, carryover credits Code",
    )
    return value(
        code,
        evidence=[
            embedded("6 Other nonrefundable, carryover credits"),
            embedded("Code"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_39",
    type="money",
    mode="user_entry",
)
def other_nonrefundable_carryover_credit_amount_6m(context):
    amount = fact(
        context,
        "other_nonrefundable_carryover_credit_amount.credit_6m",
        type="money",
        label="Other nonrefundable, carryover credits Amount",
    )
    return value(
        amount,
        evidence=[
            embedded("6 Other nonrefundable, carryover credits"),
            embedded("Amount"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_40",
    type="text",
    mode="user_entry",
)
def other_nonrefundable_carryover_credit_code_6n(context):
    code = fact(
        context,
        "other_nonrefundable_carryover_credit_code.credit_6n",
        type="text",
        label="Other nonrefundable, carryover credits Code",
    )
    return value(
        code,
        evidence=[
            embedded("6 Other nonrefundable, carryover credits"),
            embedded("Code"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_41",
    type="money",
    mode="user_entry",
)
def other_nonrefundable_carryover_credit_amount_6n(context):
    amount = fact(
        context,
        "other_nonrefundable_carryover_credit_amount.credit_6n",
        type="money",
        label="Other nonrefundable, carryover credits Amount",
    )
    return value(
        amount,
        evidence=[
            embedded("6 Other nonrefundable, carryover credits"),
            embedded("Amount"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_42",
    type="money",
    mode="calculated",
    provides="total_other_nonrefundable_carryover_credits",
)
def total_other_nonrefundable_carryover_credits(context):
    val_6a = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_15",
        type="money",
    )
    val_6b = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_17",
        type="money",
    )
    val_6c = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_19",
        type="money",
    )
    val_6d = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_21",
        type="money",
    )
    val_6e = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_23",
        type="money",
    )
    val_6f = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_25",
        type="money",
    )
    val_6g = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_27",
        type="money",
    )
    val_6h = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_29",
        type="money",
    )
    val_6i = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_31",
        type="money",
    )
    val_6j = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_33",
        type="money",
    )
    val_6k = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_35",
        type="money",
    )
    val_6l = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_37",
        type="money",
    )
    val_6m = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_39",
        type="money",
    )
    val_6n = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_41",
        type="money",
    )
    geo_credit = semantic_value(
        context, "geothermal_credit_applied_current_year", type="money"
    )
    code_fields = (
        field(context, "ny.source_documents.it201att_2025_fill_in.page_1.field_14", type="text"),
        field(context, "ny.source_documents.it201att_2025_fill_in.page_1.field_16", type="text"),
        field(context, "ny.source_documents.it201att_2025_fill_in.page_1.field_18", type="text"),
        field(context, "ny.source_documents.it201att_2025_fill_in.page_1.field_20", type="text"),
        field(context, "ny.source_documents.it201att_2025_fill_in.page_1.field_22", type="text"),
        field(context, "ny.source_documents.it201att_2025_fill_in.page_1.field_24", type="text"),
        field(context, "ny.source_documents.it201att_2025_fill_in.page_1.field_26", type="text"),
        field(context, "ny.source_documents.it201att_2025_fill_in.page_1.field_28", type="text"),
        field(context, "ny.source_documents.it201att_2025_fill_in.page_1.field_30", type="text"),
        field(context, "ny.source_documents.it201att_2025_fill_in.page_1.field_32", type="text"),
        field(context, "ny.source_documents.it201att_2025_fill_in.page_1.field_34", type="text"),
        field(context, "ny.source_documents.it201att_2025_fill_in.page_1.field_36", type="text"),
        field(context, "ny.source_documents.it201att_2025_fill_in.page_1.field_38", type="text"),
        field(context, "ny.source_documents.it201att_2025_fill_in.page_1.field_40", type="text"),
    )
    geo_already_entered = any(c == "658" for c in code_fields)
    geo_addon = (
        geo_credit
        if (geo_credit is not None and geo_credit > dollars(0) and not geo_already_entered)
        else dollars(0)
    )
    citation = embedded(
        "Total other nonrefundable, carryover credits (add lines 6a through 6n)"
    )
    if (
        val_6a is None
        and val_6b is None
        and val_6c is None
        and val_6d is None
        and val_6e is None
        and val_6f is None
        and val_6g is None
        and val_6h is None
        and val_6i is None
        and val_6j is None
        and val_6k is None
        and val_6l is None
        and val_6m is None
        and val_6n is None
        and geo_addon == dollars(0)
    ):
        return no_value(evidence=[citation])
    amt_6a = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_15",
        type="money",
        blank="zero",
    )
    amt_6b = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_17",
        type="money",
        blank="zero",
    )
    amt_6c = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_19",
        type="money",
        blank="zero",
    )
    amt_6d = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_21",
        type="money",
        blank="zero",
    )
    amt_6e = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_23",
        type="money",
        blank="zero",
    )
    amt_6f = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_25",
        type="money",
        blank="zero",
    )
    amt_6g = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_27",
        type="money",
        blank="zero",
    )
    amt_6h = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_29",
        type="money",
        blank="zero",
    )
    amt_6i = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_31",
        type="money",
        blank="zero",
    )
    amt_6j = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_33",
        type="money",
        blank="zero",
    )
    amt_6k = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_35",
        type="money",
        blank="zero",
    )
    amt_6l = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_37",
        type="money",
        blank="zero",
    )
    amt_6m = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_39",
        type="money",
        blank="zero",
    )
    amt_6n = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_41",
        type="money",
        blank="zero",
    )
    total = (
        amt_6a
        + amt_6b
        + amt_6c
        + amt_6d
        + amt_6e
        + amt_6f
        + amt_6g
        + amt_6h
        + amt_6i
        + amt_6j
        + amt_6k
        + amt_6l
        + amt_6m
        + amt_6n
        + geo_addon
    )
    return value(total, evidence=[citation])

@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_43",
    type="money",
    mode="calculated",
    provides="total_nys_nonrefundable_credits_used",
)
def total_nys_nonrefundable_credits_used(context):
    line_1 = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_5",
        type="money",
    )
    line_2 = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_10",
        type="money",
    )
    line_3 = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_11",
        type="money",
    )
    line_4 = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_12",
        type="money",
    )
    line_5 = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_13",
        type="money",
    )
    line_6 = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_42",
        type="money",
    )
    citation = embedded(
        "(add lines 1 through 6; enter here and on Form IT-201, line 42)"
    )
    if (
        line_1 is None
        and line_2 is None
        and line_3 is None
        and line_4 is None
        and line_5 is None
        and line_6 is None
    ):
        return no_value(evidence=[citation])
    amt_1 = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_5",
        type="money",
        blank="zero",
    )
    amt_2 = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_10",
        type="money",
        blank="zero",
    )
    amt_3 = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_11",
        type="money",
        blank="zero",
    )
    amt_4 = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_12",
        type="money",
        blank="zero",
    )
    amt_5 = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_13",
        type="money",
        blank="zero",
    )
    amt_6 = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_42",
        type="money",
        blank="zero",
    )
    return value(amt_1 + amt_2 + amt_3 + amt_4 + amt_5 + amt_6, evidence=[citation])


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_44",
    type="money",
    mode="user_entry",
)
def nyc_resident_ubt_credit(context):
    credit = semantic_value(context, "nyc_ubt_credit_allowed", type="money")
    if credit is None:
        credit = fact(
            context,
            "nyc_resident_ubt_credit",
            type="money",
            label="New York City resident UBT credit",
        )
    return value(
        credit,
        evidence=[embedded("8 New York City resident UBT credit")],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_45",
    type="text",
    mode="informational",
)
def line_8a_intentionally_left_blank(context):
    return None


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_46",
    type="money",
    mode="user_entry",
)
def nyc_accumulation_distribution_credit(context):
    credit = fact(
        context,
        "nyc_accumulation_distribution_credit",
        type="money",
        label="New York City accumulation distribution credit (submit computation)",
    )
    return value(
        credit,
        evidence=[
            embedded(
                "9 New York City accumulation distribution credit (submit computation)"
            )
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_47",
    type="money",
    mode="user_entry",
)
def part_year_resident_nonrefundable_nyc_child_and_dependent_care_credit(context):
    credit = semantic_value(
        context, "part_year_nyc_resident_nonrefundable_credit_it201", type="money"
    )
    if credit is None:
        credit = fact(
            context,
            "part_year_resident_nonrefundable_nyc_child_and_dependent_care_credit",
            type="money",
            label="Part-year resident nonrefundable NYC child and dependent care credit",
        )
    return value(
        credit,
        evidence=[
            embedded(
                "9a Part-year resident nonrefundable NYC child and dependent care credit"
            )
        ],
    )

@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_48",
    type="money",
    mode="calculated",
    provides="total_other_nyc_nonrefundable_credits_used",
)
def total_other_nyc_nonrefundable_credits_used(context):
    line_8 = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_44",
        type="money",
    )
    line_9 = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_46",
        type="money",
    )
    line_9a = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_47",
        type="money",
    )
    citation = embedded(
        "(add lines 8, 9, and 9a; enter here and on Form IT-201, line 53)"
    )
    if line_8 is None and line_9 is None and line_9a is None:
        return no_value(evidence=[citation])
    amt_8 = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_44",
        type="money",
        blank="zero",
    )
    amt_9 = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_46",
        type="money",
        blank="zero",
    )
    amt_9a = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_47",
        type="money",
        blank="zero",
    )
    return value(amt_8 + amt_9 + amt_9a, evidence=[citation])


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_49",
    type="money",
    mode="user_entry",
)
def farmers_school_tax_credit(context):
    credit = semantic_value(context, "farmers_school_tax_credit", type="money")
    if credit is None:
        credit = fact(
            context,
            "farmers_school_tax_credit",
            type="money",
            label="Farmers’ school tax credit",
        )
    return value(
        credit,
        evidence=[embedded("11 Farmers’ school tax credit")],
    )

@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_50",
    type="text",
    mode="user_entry",
)
def other_refundable_credit_code_12a(context):
    code = fact(
        context,
        "other_refundable_credit_code.credit_12a",
        type="text",
        label="Other refundable credits Code",
    )
    return value(
        code,
        evidence=[
            embedded("12 Other refundable credits"),
            embedded("Code"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_51",
    type="money",
    mode="user_entry",
)
def other_refundable_credit_amount_12a(context):
    amount = fact(
        context,
        "other_refundable_credit_amount.credit_12a",
        type="money",
        label="Other refundable credits Amount",
    )
    return value(
        amount,
        evidence=[
            embedded("12 Other refundable credits"),
            embedded("Amount"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_52",
    type="text",
    mode="user_entry",
)
def other_refundable_credit_code_12b(context):
    code = fact(
        context,
        "other_refundable_credit_code.credit_12b",
        type="text",
        label="Other refundable credits Code",
    )
    return value(
        code,
        evidence=[
            embedded("12 Other refundable credits"),
            embedded("Code"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_53",
    type="money",
    mode="user_entry",
)
def other_refundable_credit_amount_12b(context):
    amount = fact(
        context,
        "other_refundable_credit_amount.credit_12b",
        type="money",
        label="Other refundable credits Amount",
    )
    return value(
        amount,
        evidence=[
            embedded("12 Other refundable credits"),
            embedded("Amount"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_54",
    type="text",
    mode="user_entry",
)
def other_refundable_credit_code_12c(context):
    code = fact(
        context,
        "other_refundable_credit_code.credit_12c",
        type="text",
        label="Other refundable credits Code",
    )
    return value(
        code,
        evidence=[
            embedded("12 Other refundable credits"),
            embedded("Code"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_55",
    type="money",
    mode="user_entry",
)
def other_refundable_credit_amount_12c(context):
    amount = fact(
        context,
        "other_refundable_credit_amount.credit_12c",
        type="money",
        label="Other refundable credits Amount",
    )
    return value(
        amount,
        evidence=[
            embedded("12 Other refundable credits"),
            embedded("Amount"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_56",
    type="text",
    mode="user_entry",
)
def other_refundable_credit_code_12d(context):
    code = fact(
        context,
        "other_refundable_credit_code.credit_12d",
        type="text",
        label="Other refundable credits Code",
    )
    return value(
        code,
        evidence=[
            embedded("12 Other refundable credits"),
            embedded("Code"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_57",
    type="money",
    mode="user_entry",
)
def other_refundable_credit_amount_12d(context):
    amount = fact(
        context,
        "other_refundable_credit_amount.credit_12d",
        type="money",
        label="Other refundable credits Amount",
    )
    return value(
        amount,
        evidence=[
            embedded("12 Other refundable credits"),
            embedded("Amount"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_58",
    type="text",
    mode="user_entry",
)
def other_refundable_credit_code_12e(context):
    code = fact(
        context,
        "other_refundable_credit_code.credit_12e",
        type="text",
        label="Other refundable credits Code",
    )
    return value(
        code,
        evidence=[
            embedded("12 Other refundable credits"),
            embedded("Code"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_59",
    type="money",
    mode="user_entry",
)
def other_refundable_credit_amount_12e(context):
    amount = fact(
        context,
        "other_refundable_credit_amount.credit_12e",
        type="money",
        label="Other refundable credits Amount",
    )
    return value(
        amount,
        evidence=[
            embedded("12 Other refundable credits"),
            embedded("Amount"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_60",
    type="text",
    mode="user_entry",
)
def other_refundable_credit_code_12f(context):
    code = fact(
        context,
        "other_refundable_credit_code.credit_12f",
        type="text",
        label="Other refundable credits Code",
    )
    return value(
        code,
        evidence=[
            embedded("12 Other refundable credits"),
            embedded("Code"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_61",
    type="money",
    mode="user_entry",
)
def other_refundable_credit_amount_12f(context):
    amount = fact(
        context,
        "other_refundable_credit_amount.credit_12f",
        type="money",
        label="Other refundable credits Amount",
    )
    return value(
        amount,
        evidence=[
            embedded("12 Other refundable credits"),
            embedded("Amount"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_62",
    type="text",
    mode="user_entry",
)
def other_refundable_credit_code_12g(context):
    code = fact(
        context,
        "other_refundable_credit_code.credit_12g",
        type="text",
        label="Other refundable credits Code",
    )
    return value(
        code,
        evidence=[
            embedded("12 Other refundable credits"),
            embedded("Code"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_63",
    type="money",
    mode="user_entry",
)
def other_refundable_credit_amount_12g(context):
    amount = fact(
        context,
        "other_refundable_credit_amount.credit_12g",
        type="money",
        label="Other refundable credits Amount",
    )
    return value(
        amount,
        evidence=[
            embedded("12 Other refundable credits"),
            embedded("Amount"),
        ],
    )

@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_64",
    type="text",
    mode="user_entry",
)
def other_refundable_credit_code_12h(context):
    code = fact(
        context,
        "other_refundable_credit_code.credit_12h",
        type="text",
        label="Other refundable credits Code",
    )
    return value(
        code,
        evidence=[
            embedded("12 Other refundable credits"),
            embedded("Code"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_65",
    type="money",
    mode="user_entry",
)
def other_refundable_credit_amount_12h(context):
    amount = fact(
        context,
        "other_refundable_credit_amount.credit_12h",
        type="money",
        label="Other refundable credits Amount",
    )
    return value(
        amount,
        evidence=[
            embedded("12 Other refundable credits"),
            embedded("Amount"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_66",
    type="text",
    mode="user_entry",
)
def other_refundable_credit_code_12i(context):
    code = fact(
        context,
        "other_refundable_credit_code.credit_12i",
        type="text",
        label="Other refundable credits Code",
    )
    return value(
        code,
        evidence=[
            embedded("12 Other refundable credits"),
            embedded("Code"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_67",
    type="money",
    mode="user_entry",
)
def other_refundable_credit_amount_12i(context):
    amount = fact(
        context,
        "other_refundable_credit_amount.credit_12i",
        type="money",
        label="Other refundable credits Amount",
    )
    return value(
        amount,
        evidence=[
            embedded("12 Other refundable credits"),
            embedded("Amount"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_68",
    type="text",
    mode="user_entry",
)
def other_refundable_credit_code_12j(context):
    code = fact(
        context,
        "other_refundable_credit_code.credit_12j",
        type="text",
        label="Other refundable credits Code",
    )
    return value(
        code,
        evidence=[
            embedded("12 Other refundable credits"),
            embedded("Code"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_69",
    type="money",
    mode="user_entry",
)
def other_refundable_credit_amount_12j(context):
    amount = fact(
        context,
        "other_refundable_credit_amount.credit_12j",
        type="money",
        label="Other refundable credits Amount",
    )
    return value(
        amount,
        evidence=[
            embedded("12 Other refundable credits"),
            embedded("Amount"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_70",
    type="text",
    mode="user_entry",
)
def other_refundable_credit_code_12k(context):
    code = fact(
        context,
        "other_refundable_credit_code.credit_12k",
        type="text",
        label="Other refundable credits Code",
    )
    return value(
        code,
        evidence=[
            embedded("12 Other refundable credits"),
            embedded("Code"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_71",
    type="money",
    mode="user_entry",
)
def other_refundable_credit_amount_12k(context):
    amount = fact(
        context,
        "other_refundable_credit_amount.credit_12k",
        type="money",
        label="Other refundable credits Amount",
    )
    return value(
        amount,
        evidence=[
            embedded("12 Other refundable credits"),
            embedded("Amount"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_72",
    type="text",
    mode="user_entry",
)
def other_refundable_credit_code_12l(context):
    code = fact(
        context,
        "other_refundable_credit_code.credit_12l",
        type="text",
        label="Other refundable credits Code",
    )
    return value(
        code,
        evidence=[
            embedded("12 Other refundable credits"),
            embedded("Code"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_73",
    type="money",
    mode="user_entry",
)
def other_refundable_credit_amount_12l(context):
    amount = fact(
        context,
        "other_refundable_credit_amount.credit_12l",
        type="money",
        label="Other refundable credits Amount",
    )
    return value(
        amount,
        evidence=[
            embedded("12 Other refundable credits"),
            embedded("Amount"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_74",
    type="money",
    mode="calculated",
    provides="total_other_refundable_credits",
)
def total_other_refundable_credits(context):
    val_12a = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_51",
        type="money",
    )
    val_12b = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_53",
        type="money",
    )
    val_12c = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_55",
        type="money",
    )
    val_12d = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_57",
        type="money",
    )
    val_12e = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_59",
        type="money",
    )
    val_12f = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_61",
        type="money",
    )
    val_12g = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_63",
        type="money",
    )
    val_12h = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_65",
        type="money",
    )
    val_12i = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_67",
        type="money",
    )
    val_12j = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_69",
        type="money",
    )
    val_12k = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_71",
        type="money",
    )
    val_12l = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_73",
        type="money",
    )
    citation = embedded(
        "Total other refundable credits (add lines 12a through 12l)"
    )
    if (
        val_12a is None
        and val_12b is None
        and val_12c is None
        and val_12d is None
        and val_12e is None
        and val_12f is None
        and val_12g is None
        and val_12h is None
        and val_12i is None
        and val_12j is None
        and val_12k is None
        and val_12l is None
    ):
        return no_value(evidence=[citation])
    amt_12a = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_51",
        type="money",
        blank="zero",
    )
    amt_12b = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_53",
        type="money",
        blank="zero",
    )
    amt_12c = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_55",
        type="money",
        blank="zero",
    )
    amt_12d = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_57",
        type="money",
        blank="zero",
    )
    amt_12e = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_59",
        type="money",
        blank="zero",
    )
    amt_12f = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_61",
        type="money",
        blank="zero",
    )
    amt_12g = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_63",
        type="money",
        blank="zero",
    )
    amt_12h = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_65",
        type="money",
        blank="zero",
    )
    amt_12i = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_67",
        type="money",
        blank="zero",
    )
    amt_12j = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_69",
        type="money",
        blank="zero",
    )
    amt_12k = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_71",
        type="money",
        blank="zero",
    )
    amt_12l = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_73",
        type="money",
        blank="zero",
    )
    total = (
        amt_12a
        + amt_12b
        + amt_12c
        + amt_12d
        + amt_12e
        + amt_12f
        + amt_12g
        + amt_12h
        + amt_12i
        + amt_12j
        + amt_12k
        + amt_12l
    )
    return value(total, evidence=[citation])

@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_1.field_75",
    type="money",
    mode="calculated",
    provides="refundable_credits_lines_11_and_12",
)
def refundable_credits_lines_11_and_12(context):
    line_11 = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_49",
        type="money",
    )
    line_12 = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_74",
        type="money",
    )
    citation = embedded("13 Add lines 11 and 12")
    if line_11 is None and line_12 is None:
        return no_value(evidence=[citation])
    amt_11 = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_49",
        type="money",
        blank="zero",
    )
    amt_12 = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_74",
        type="money",
        blank="zero",
    )
    return value(amt_11 + amt_12, evidence=[citation])


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_2.field_1",
    type="text",
    mode="copied",
)
def taxpayer_ssn_page_2(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your Social Security number",
    )
    return value(ssn, evidence=[embedded("Your Social Security number")])


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_2.field_2",
    type="money",
    mode="copied",
)
def refundable_credits_lines_11_and_12_page_2(context):
    line_13 = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_75",
        type="money",
    )
    citation = embedded("14 Enter amount from line 13 on the front page")
    if line_13 is None:
        return no_value(evidence=[citation])
    return value(line_13, evidence=[citation])


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_2.field_3",
    type="money",
    mode="user_entry",
)
def nys_claim_of_right_credit(context):
    credit = semantic_value(context, "nys_claim_of_right_credit", type="money")
    if credit is None:
        credit = fact(
            context,
            "nys_claim_of_right_credit",
            type="money",
            label="New York State claim of right credit",
        )
    return value(
        credit,
        evidence=[embedded("15 New York State claim of right credit")],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_2.field_4",
    type="money",
    mode="user_entry",
)
def nyc_claim_of_right_credit(context):
    credit = semantic_value(
        context, "nyc_resident_claim_of_right_credit", type="money"
    )
    if credit is None:
        credit = fact(
            context,
            "nyc_claim_of_right_credit",
            type="money",
            label="New York City claim of right credit",
        )
    return value(
        credit,
        evidence=[embedded("16 New York City claim of right credit")],
    )

@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_2.field_5",
    type="money",
    mode="user_entry",
)
def yonkers_claim_of_right_credit(context):
    credit = semantic_value(
        context, "yonkers_resident_claim_of_right_credit", type="money"
    )
    if credit is None:
        credit = fact(
            context,
            "yonkers_claim_of_right_credit",
            type="money",
            label="Yonkers claim of right credit",
        )
    return value(
        credit,
        evidence=[embedded("17 Yonkers claim of right credit")],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_2.field_6",
    type="money",
    mode="user_entry",
)
def mctmt_claim_of_right_credit(context):
    credit = semantic_value(context, "mctmt_claim_of_right_credit", type="money")
    if credit is None:
        credit = fact(
            context,
            "mctmt_claim_of_right_credit",
            type="money",
            label="MCTMT (metropolitan commuter transportation mobility tax) claim of right credit",
        )
    return value(
        credit,
        evidence=[
            embedded(
                "17a MCTMT (metropolitan commuter transportation mobility tax) claim of right credit"
            )
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_2.field_7",
    type="money",
    mode="calculated",
    provides="total_nys_nyc_yonkers_mctmt_other_refundable_credits",
)
def total_nys_nyc_yonkers_mctmt_other_refundable_credits(context):
    line_14 = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_2.field_2",
        type="money",
    )
    line_15 = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_2.field_3",
        type="money",
    )
    line_16 = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_2.field_4",
        type="money",
    )
    line_17 = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_2.field_5",
        type="money",
    )
    line_17a = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_2.field_6",
        type="money",
    )
    citation = embedded(
        "(add lines 14 through 17a; enter here and on Form IT-201, line 71)"
    )
    if (
        line_14 is None
        and line_15 is None
        and line_16 is None
        and line_17 is None
        and line_17a is None
    ):
        return no_value(evidence=[citation])
    amt_14 = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_2.field_2",
        type="money",
        blank="zero",
    )
    amt_15 = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_2.field_3",
        type="money",
        blank="zero",
    )
    amt_16 = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_2.field_4",
        type="money",
        blank="zero",
    )
    amt_17 = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_2.field_5",
        type="money",
        blank="zero",
    )
    amt_17a = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_2.field_6",
        type="money",
        blank="zero",
    )
    return value(
        amt_14 + amt_15 + amt_16 + amt_17 + amt_17a,
        evidence=[citation],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_2.field_8",
    type="money",
    mode="copied",
)
def nys_tax_capital_gain_lump_sum(context):
    tax = semantic_value(context, "capital_gain_tax_nys", type="money")
    citation = embedded(
        "19 New York State tax on capital gain portion of lump-sum distributions (Form IT-230)"
    )
    if tax is None:
        return no_value(evidence=[citation])
    return value(tax, evidence=[citation])

@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_2.field_9",
    type="text",
    mode="user_entry",
)
def other_nys_tax_code_20a(context):
    code = fact(
        context,
        "other_nys_tax_code.tax_20a",
        type="text",
        label="Other New York State taxes Code",
    )
    return value(
        code,
        evidence=[
            embedded("20 Other New York State taxes"),
            embedded("Code"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_2.field_10",
    type="money",
    mode="user_entry",
)
def other_nys_tax_amount_20a(context):
    amount = fact(
        context,
        "other_nys_tax_amount.tax_20a",
        type="money",
        label="Other New York State taxes Amount",
    )
    return value(
        amount,
        evidence=[
            embedded("20 Other New York State taxes"),
            embedded("Amount"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_2.field_11",
    type="text",
    mode="user_entry",
)
def other_nys_tax_code_20b(context):
    code = fact(
        context,
        "other_nys_tax_code.tax_20b",
        type="text",
        label="Other New York State taxes Code",
    )
    return value(
        code,
        evidence=[
            embedded("20 Other New York State taxes"),
            embedded("Code"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_2.field_12",
    type="money",
    mode="user_entry",
)
def other_nys_tax_amount_20b(context):
    amount = fact(
        context,
        "other_nys_tax_amount.tax_20b",
        type="money",
        label="Other New York State taxes Amount",
    )
    return value(
        amount,
        evidence=[
            embedded("20 Other New York State taxes"),
            embedded("Amount"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_2.field_13",
    type="text",
    mode="user_entry",
)
def other_nys_tax_code_20c(context):
    code = fact(
        context,
        "other_nys_tax_code.tax_20c",
        type="text",
        label="Other New York State taxes Code",
    )
    return value(
        code,
        evidence=[
            embedded("20 Other New York State taxes"),
            embedded("Code"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_2.field_14",
    type="money",
    mode="user_entry",
)
def other_nys_tax_amount_20c(context):
    amount = fact(
        context,
        "other_nys_tax_amount.tax_20c",
        type="money",
        label="Other New York State taxes Amount",
    )
    return value(
        amount,
        evidence=[
            embedded("20 Other New York State taxes"),
            embedded("Amount"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_2.field_15",
    type="text",
    mode="user_entry",
)
def other_nys_tax_code_20d(context):
    code = fact(
        context,
        "other_nys_tax_code.tax_20d",
        type="text",
        label="Other New York State taxes Code",
    )
    return value(
        code,
        evidence=[
            embedded("20 Other New York State taxes"),
            embedded("Code"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_2.field_16",
    type="money",
    mode="user_entry",
)
def other_nys_tax_amount_20d(context):
    amount = fact(
        context,
        "other_nys_tax_amount.tax_20d",
        type="money",
        label="Other New York State taxes Amount",
    )
    return value(
        amount,
        evidence=[
            embedded("20 Other New York State taxes"),
            embedded("Amount"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_2.field_17",
    type="text",
    mode="user_entry",
)
def other_nys_tax_code_20e(context):
    code = fact(
        context,
        "other_nys_tax_code.tax_20e",
        type="text",
        label="Other New York State taxes Code",
    )
    return value(
        code,
        evidence=[
            embedded("20 Other New York State taxes"),
            embedded("Code"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_2.field_18",
    type="money",
    mode="user_entry",
)
def other_nys_tax_amount_20e(context):
    amount = fact(
        context,
        "other_nys_tax_amount.tax_20e",
        type="money",
        label="Other New York State taxes Amount",
    )
    return value(
        amount,
        evidence=[
            embedded("20 Other New York State taxes"),
            embedded("Amount"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_2.field_19",
    type="text",
    mode="user_entry",
)
def other_nys_tax_code_20f(context):
    code = fact(
        context,
        "other_nys_tax_code.tax_20f",
        type="text",
        label="Other New York State taxes Code",
    )
    return value(
        code,
        evidence=[
            embedded("20 Other New York State taxes"),
            embedded("Code"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_2.field_20",
    type="money",
    mode="user_entry",
)
def other_nys_tax_amount_20f(context):
    amount = fact(
        context,
        "other_nys_tax_amount.tax_20f",
        type="money",
        label="Other New York State taxes Amount",
    )
    return value(
        amount,
        evidence=[
            embedded("20 Other New York State taxes"),
            embedded("Amount"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_2.field_21",
    type="text",
    mode="user_entry",
)
def other_nys_tax_code_20g(context):
    code = fact(
        context,
        "other_nys_tax_code.tax_20g",
        type="text",
        label="Other New York State taxes Code",
    )
    return value(
        code,
        evidence=[
            embedded("20 Other New York State taxes"),
            embedded("Code"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_2.field_22",
    type="money",
    mode="user_entry",
)
def other_nys_tax_amount_20g(context):
    amount = fact(
        context,
        "other_nys_tax_amount.tax_20g",
        type="money",
        label="Other New York State taxes Amount",
    )
    return value(
        amount,
        evidence=[
            embedded("20 Other New York State taxes"),
            embedded("Amount"),
        ],
    )

@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_2.field_23",
    type="text",
    mode="user_entry",
)
def other_nys_tax_code_20h(context):
    code = fact(
        context,
        "other_nys_tax_code.tax_20h",
        type="text",
        label="Other New York State taxes Code",
    )
    return value(
        code,
        evidence=[
            embedded("20 Other New York State taxes"),
            embedded("Code"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_2.field_24",
    type="money",
    mode="user_entry",
)
def other_nys_tax_amount_20h(context):
    amount = fact(
        context,
        "other_nys_tax_amount.tax_20h",
        type="money",
        label="Other New York State taxes Amount",
    )
    return value(
        amount,
        evidence=[
            embedded("20 Other New York State taxes"),
            embedded("Amount"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_2.field_25",
    type="text",
    mode="user_entry",
)
def other_nys_tax_code_20i(context):
    code = fact(
        context,
        "other_nys_tax_code.tax_20i",
        type="text",
        label="Other New York State taxes Code",
    )
    return value(
        code,
        evidence=[
            embedded("20 Other New York State taxes"),
            embedded("Code"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_2.field_26",
    type="money",
    mode="user_entry",
)
def other_nys_tax_amount_20i(context):
    amount = fact(
        context,
        "other_nys_tax_amount.tax_20i",
        type="money",
        label="Other New York State taxes Amount",
    )
    return value(
        amount,
        evidence=[
            embedded("20 Other New York State taxes"),
            embedded("Amount"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_2.field_27",
    type="text",
    mode="user_entry",
)
def other_nys_tax_code_20j(context):
    code = fact(
        context,
        "other_nys_tax_code.tax_20j",
        type="text",
        label="Other New York State taxes Code",
    )
    return value(
        code,
        evidence=[
            embedded("20 Other New York State taxes"),
            embedded("Code"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_2.field_28",
    type="money",
    mode="user_entry",
)
def other_nys_tax_amount_20j(context):
    amount = fact(
        context,
        "other_nys_tax_amount.tax_20j",
        type="money",
        label="Other New York State taxes Amount",
    )
    return value(
        amount,
        evidence=[
            embedded("20 Other New York State taxes"),
            embedded("Amount"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_2.field_29",
    type="text",
    mode="user_entry",
)
def other_nys_tax_code_20k(context):
    code = fact(
        context,
        "other_nys_tax_code.tax_20k",
        type="text",
        label="Other New York State taxes Code",
    )
    return value(
        code,
        evidence=[
            embedded("20 Other New York State taxes"),
            embedded("Code"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_2.field_30",
    type="money",
    mode="user_entry",
)
def other_nys_tax_amount_20k(context):
    amount = fact(
        context,
        "other_nys_tax_amount.tax_20k",
        type="money",
        label="Other New York State taxes Amount",
    )
    return value(
        amount,
        evidence=[
            embedded("20 Other New York State taxes"),
            embedded("Amount"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_2.field_31",
    type="text",
    mode="user_entry",
)
def other_nys_tax_code_20l(context):
    code = fact(
        context,
        "other_nys_tax_code.tax_20l",
        type="text",
        label="Other New York State taxes Code",
    )
    return value(
        code,
        evidence=[
            embedded("20 Other New York State taxes"),
            embedded("Code"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_2.field_32",
    type="money",
    mode="user_entry",
)
def other_nys_tax_amount_20l(context):
    amount = fact(
        context,
        "other_nys_tax_amount.tax_20l",
        type="money",
        label="Other New York State taxes Amount",
    )
    return value(
        amount,
        evidence=[
            embedded("20 Other New York State taxes"),
            embedded("Amount"),
        ],
    )


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_2.field_33",
    type="money",
    mode="calculated",
    provides="total_other_nys_taxes",
)
def total_other_nys_taxes(context):
    val_20a = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_2.field_10",
        type="money",
    )
    val_20b = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_2.field_12",
        type="money",
    )
    val_20c = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_2.field_14",
        type="money",
    )
    val_20d = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_2.field_16",
        type="money",
    )
    val_20e = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_2.field_18",
        type="money",
    )
    val_20f = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_2.field_20",
        type="money",
    )
    val_20g = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_2.field_22",
        type="money",
    )
    val_20h = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_2.field_24",
        type="money",
    )
    val_20i = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_2.field_26",
        type="money",
    )
    val_20j = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_2.field_28",
        type="money",
    )
    val_20k = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_2.field_30",
        type="money",
    )
    val_20l = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_2.field_32",
        type="money",
    )
    citation = embedded(
        "Total other New York State taxes (add lines 20a through 20l)"
    )
    if (
        val_20a is None
        and val_20b is None
        and val_20c is None
        and val_20d is None
        and val_20e is None
        and val_20f is None
        and val_20g is None
        and val_20h is None
        and val_20i is None
        and val_20j is None
        and val_20k is None
        and val_20l is None
    ):
        return no_value(evidence=[citation])
    amt_20a = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_2.field_10",
        type="money",
        blank="zero",
    )
    amt_20b = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_2.field_12",
        type="money",
        blank="zero",
    )
    amt_20c = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_2.field_14",
        type="money",
        blank="zero",
    )
    amt_20d = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_2.field_16",
        type="money",
        blank="zero",
    )
    amt_20e = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_2.field_18",
        type="money",
        blank="zero",
    )
    amt_20f = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_2.field_20",
        type="money",
        blank="zero",
    )
    amt_20g = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_2.field_22",
        type="money",
        blank="zero",
    )
    amt_20h = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_2.field_24",
        type="money",
        blank="zero",
    )
    amt_20i = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_2.field_26",
        type="money",
        blank="zero",
    )
    amt_20j = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_2.field_28",
        type="money",
        blank="zero",
    )
    amt_20k = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_2.field_30",
        type="money",
        blank="zero",
    )
    amt_20l = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_2.field_32",
        type="money",
        blank="zero",
    )
    total = (
        amt_20a
        + amt_20b
        + amt_20c
        + amt_20d
        + amt_20e
        + amt_20f
        + amt_20g
        + amt_20h
        + amt_20i
        + amt_20j
        + amt_20k
        + amt_20l
    )
    return value(total, evidence=[citation])

@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_2.field_34",
    type="money",
    mode="calculated",
    provides="other_nys_taxes_lines_19_and_20",
)
def other_nys_taxes_lines_19_and_20(context):
    line_19 = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_2.field_8",
        type="money",
    )
    line_20 = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_2.field_33",
        type="money",
    )
    citation = embedded("21 Add lines 19 and 20")
    if line_19 is None and line_20 is None:
        return no_value(evidence=[citation])
    amt_19 = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_2.field_8",
        type="money",
        blank="zero",
    )
    amt_20 = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_2.field_33",
        type="money",
        blank="zero",
    )
    return value(amt_19 + amt_20, evidence=[citation])

@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_2.field_35",
    type="money",
    mode="calculated",
    provides="nys_nonrefundable_credits_for_other_taxes",
)
def nys_nonrefundable_credits_for_other_taxes(context):
    line_39 = semantic_value(context, "nys_tax", type="money")
    line_40 = semantic_value(
        context, "nys_household_credit", type="money", blank="zero"
    )
    cite_0008 = instruction(
        "ny.source_documents.it201i_2025.section_0008",
        "If the amount on Form IT-201, line 40 is equal to or less than\nthe amount on Form IT-201, line 39, enter the amount from\nForm IT- 201, line 43 on line 22.",
    )
    if line_39 is None:
        return no_value(evidence=[cite_0008])

    if line_40 <= line_39:
        line_43 = semantic_value(
            context, "total_nys_nonrefundable_credits", type="money"
        )
        if line_43 is None:
            return no_value(evidence=[cite_0008])
        return value(line_43, evidence=[cite_0008])

    cite_worksheet_intro = instruction(
        "ny.source_documents.it201i_2025.section_0008",
        "If the amount on Form IT-201, line 40 is more than the amount\non Form IT-201, line 39, complete the Line 22 worksheet.",
    )
    cite_ws_line_1 = instruction(
        "ny.source_documents.it201i_2025.section_0009",
        "1 Enter the amount from\nForm IT-201, line 39 ............................... 1",
    )
    cite_ws_line_2 = instruction(
        "ny.source_documents.it201i_2025.section_0009",
        "2 Enter the amount from\nForm IT-201, line 41 ............................... 2",
    )
    cite_ws_line_3 = instruction(
        "ny.source_documents.it201i_2025.section_0009",
        "3 Enter the amount from\nForm IT-201, line 42 ............................... 3",
    )
    cite_ws_line_4 = instruction(
        "ny.source_documents.it201i_2025.section_0009",
        "4 Add lines 1, 2, and 3, and enter the\ntotal here and on line 22",
    )

    res_credit_r = semantic_value(
        context,
        "resident_credit_allowable",
        type="money",
    )
    res_credit_c = semantic_value(
        context,
        "allowable_resident_credit",
        type="money",
    )
    if res_credit_r is not None or res_credit_c is not None:
        res_credit = (res_credit_r if res_credit_r is not None else dollars(0)) + (
            res_credit_c if res_credit_c is not None else dollars(0)
        )
    else:
        res_credit = fact(
            context,
            "resident_credit",
            type="money",
            label="Resident credit",
        )
    credit_41 = dollars(0) if res_credit is None else res_credit
    line_42 = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_1.field_43",
        type="money",
        blank="zero",
    )
    ws_total = line_39 + credit_41 + line_42
    return value(
        ws_total,
        evidence=[
            cite_worksheet_intro,
            cite_ws_line_1,
            cite_ws_line_2,
            cite_ws_line_3,
            cite_ws_line_4,
        ],
    )

@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_2.field_36",
    type="money",
    mode="copied",
)
def nys_tax(context):
    line_39 = semantic_value(context, "nys_tax", type="money")
    citation = embedded("23 Enter amount from Form IT-201, line 39")
    if line_39 is None:
        return no_value(evidence=[citation])
    return value(line_39, evidence=[citation])


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_2.field_37",
    type="money",
    mode="calculated",
    provides="excess_credits_over_nys_tax",
)
def excess_credits_over_nys_tax(context):
    line_22 = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_2.field_35",
        type="money",
    )
    citation = embedded(
        "24 Subtract line 23 from line 22 (if line 23 is more than line 22, leave blank)"
    )
    if line_22 is None:
        return no_value(evidence=[citation])
    line_23 = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_2.field_36",
        type="money",
        blank="zero",
    )
    if line_23 > line_22:
        return no_value(evidence=[citation])
    return value(line_22 - line_23, evidence=[citation])


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_2.field_38",
    type="money",
    mode="calculated",
    provides="other_nys_taxes_after_excess_credits",
)
def other_nys_taxes_after_excess_credits(context):
    line_21 = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_2.field_34",
        type="money",
    )
    citation = embedded(
        "25 Subtract line 24 from line 21 (if line 24 is more than line 21, leave blank)"
    )
    if line_21 is None:
        return no_value(evidence=[citation])
    line_24 = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_2.field_37",
        type="money",
        blank="zero",
    )
    if line_24 > line_21:
        return no_value(evidence=[citation])
    return value(line_21 - line_24, evidence=[citation])


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_2.field_39",
    type="money",
    mode="copied",
)
def nys_separate_tax_on_lump_sum_distributions(context):
    tax = semantic_value(
        context, "tax_on_lump_sum_distribution_ten_year_option_nys", type="money"
    )
    citation = embedded(
        "26 New York State separate tax on lump-sum distributions"
    )
    if tax is None:
        return no_value(evidence=[citation])
    return value(tax, evidence=[citation])


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_2.field_40",
    type="money",
    mode="user_entry",
)
def resident_credit_against_separate_tax_on_lump_sum_distributions(context):
    credit_other = semantic_value(
        context, "resident_credit_claimed", type="money"
    )
    credit_canadian = semantic_value(
        context, "canadian_resident_credit_claimed", type="money"
    )
    if credit_other is not None and credit_canadian is not None:
        credit = credit_other + credit_canadian
    elif credit_other is not None:
        credit = credit_other
    elif credit_canadian is not None:
        credit = credit_canadian
    else:
        credit = fact(
            context,
            "resident_credit_against_separate_tax_on_lump_sum_distributions",
            type="money",
            label="Resident credit against separate tax on lump-sum distributions",
        )
    return value(
        credit,
        evidence=[
            embedded("27 Resident credit against separate tax on lump-sum")
        ],
    )

@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_2.field_41",
    type="money",
    mode="calculated",
    provides="separate_tax_on_lump_sum_distributions_net_of_resident_credit",
)
def separate_tax_on_lump_sum_distributions_net_of_resident_credit(context):
    line_26 = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_2.field_39",
        type="money",
    )
    line_27 = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_2.field_40",
        type="money",
    )
    citation = embedded("28 Subtract line 27 from line 26")
    if line_26 is None and line_27 is None:
        return no_value(evidence=[citation])
    amt_26 = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_2.field_39",
        type="money",
        blank="zero",
    )
    amt_27 = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_2.field_40",
        type="money",
        blank="zero",
    )
    return value(max(dollars(0), amt_26 - amt_27), evidence=[citation])


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_2.field_42",
    type="text",
    mode="informational",
)
def line_29_intentionally_left_blank(context):
    return None


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_2.field_43",
    type="money",
    mode="calculated",
    provides="net_other_nys_taxes",
)
def net_other_nys_taxes(context):
    line_25 = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_2.field_38",
        type="money",
    )
    line_28 = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_2.field_41",
        type="money",
    )
    citation = embedded(
        "(add lines 25 and 28; enter here and on Form IT-201, line 45)"
    )
    if line_25 is None and line_28 is None:
        return no_value(evidence=[citation])
    amt_25 = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_2.field_38",
        type="money",
        blank="zero",
    )
    amt_28 = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_2.field_41",
        type="money",
        blank="zero",
    )
    return value(amt_25 + amt_28, evidence=[citation])


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_2.field_44",
    type="text",
    mode="informational",
)
def line_31_intentionally_left_blank(context):
    return None


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_2.field_45",
    type="money",
    mode="copied",
    provides="it201att_line_32_nyc_separate_tax_lump_sum",
)
def nyc_separate_tax_on_lump_sum_distributions(context):
    tax = semantic_value(
        context, "tax_on_lump_sum_distribution_ten_year_option_nyc", type="money"
    )
    citation = embedded(
        "32 New York City resident separate tax on lump\u2011sum distributions (Form IT-230)"
    )
    if tax is None:
        return no_value(evidence=[citation])
    return value(tax, evidence=[citation])

@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_2.field_46",
    type="money",
    mode="copied",
    provides="it201att_line_33_nyc_capital_gain_lump_sum",
)
def nyc_tax_capital_gain_lump_sum(context):
    tax = semantic_value(context, "capital_gain_tax_nyc", type="money")
    citation = embedded(
        "33 New York City tax on capital gain portion of lump\u2011sum distributions (Form IT-230) 33"
    )
    if tax is None:
        return no_value(evidence=[citation])
    return value(tax, evidence=[citation])


@field_rule(
    target="ny.source_documents.it201att_2025_fill_in.page_2.field_47",
    type="money",
    mode="calculated",
    provides="total_other_nyc_taxes",
)
def total_other_nyc_taxes(context):
    line_32 = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_2.field_45",
        type="money",
    )
    line_33 = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_2.field_46",
        type="money",
    )
    citation = embedded(
        "(add lines 32 and 33; enter here and on Form IT-201, line 51) 34"
    )
    if line_32 is None and line_33 is None:
        return no_value(evidence=[citation])
    amt_32 = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_2.field_45",
        type="money",
        blank="zero",
    )
    amt_33 = field(
        context,
        "ny.source_documents.it201att_2025_fill_in.page_2.field_46",
        type="money",
        blank="zero",
    )
    return value(amt_32 + amt_33, evidence=[citation])
