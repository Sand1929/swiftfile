@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_1",
    type="text",
    mode="copied",
)
def schedule_ojc_name_shown_on_return(context):
    val = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name(s) as shown on Massachusetts Form 1, 1-NR/PY or 2",
    )
    if val is None:
        return no_value(evidence=[embedded("Name(s) as shown on Massachusetts Form 1, 1-NR/PY or 2")])
    return value(val, evidence=[embedded("Name(s) as shown on Massachusetts Form 1, 1-NR/PY or 2")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_2",
    type="text",
    mode="copied",
)
def schedule_ojc_social_security_number(context):
    val = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Social Security number(s)",
    )
    if val is None:
        return no_value(evidence=[embedded("Social Security number(s)")])
    return value(val, evidence=[embedded("Social Security number(s)")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_3",
    type="text",
    mode="user_entry",
)
def schedule_ojc_federal_identification_number(context):
    val = fact(
        context,
        "taxpayer_fein",
        type="text",
        label="Federal Identification number",
    )
    if val is None:
        return no_value(evidence=[embedded("Federal Identification number")])
    return value(val, evidence=[embedded("Federal Identification number")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_4",
    type="text",
    mode="user_entry",
)
def schedule_ojc_jurisdiction_postal_code_1(context):
    val = fact(
        context,
        "other_jurisdiction_postal_code_1",
        type="text",
        label="Two-letter state or other jurisdiction postal code",
    )
    if val is None:
        return no_value(evidence=[embedded("Two-letter state or other")])
    return value(val, evidence=[embedded("Two-letter state or other")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_5",
    type="money",
    mode="user_entry",
)
def schedule_ojc_income_amount_1(context):
    val = fact(
        context,
        "other_jurisdiction_income_amount_1",
        type="money",
        label="Amount of income on which you paid taxes",
    )
    if val is None:
        return no_value(evidence=[embedded("Amount of income on which")])
    return value(val, evidence=[embedded("Amount of income on which")])

@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_6",
    type="money",
    mode="user_entry",
)
def schedule_ojc_tax_due_1(context):
    val = fact(
        context,
        "other_jurisdiction_tax_due_1",
        type="money",
        label="Total tax due before credits, W-2 withholding and payments",
    )
    if val is None:
        return no_value(evidence=[embedded("Total tax due before credits,")])
    return value(val, evidence=[embedded("Total tax due before credits,")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_7",
    type="text",
    mode="user_entry",
)
def schedule_ojc_jurisdiction_postal_code_2(context):
    val = fact(
        context,
        "other_jurisdiction_postal_code_2",
        type="text",
        label="Two-letter state or other jurisdiction postal code",
    )
    if val is None:
        return no_value(evidence=[embedded("Two-letter state or other")])
    return value(val, evidence=[embedded("Two-letter state or other")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_8",
    type="money",
    mode="user_entry",
)
def schedule_ojc_income_amount_2(context):
    val = fact(
        context,
        "other_jurisdiction_income_amount_2",
        type="money",
        label="Amount of income on which you paid taxes",
    )
    if val is None:
        return no_value(evidence=[embedded("Amount of income on which")])
    return value(val, evidence=[embedded("Amount of income on which")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_9",
    type="money",
    mode="user_entry",
)
def schedule_ojc_tax_due_2(context):
    val = fact(
        context,
        "other_jurisdiction_tax_due_2",
        type="money",
        label="Total tax due before credits, W-2 withholding and payments",
    )
    if val is None:
        return no_value(evidence=[embedded("Total tax due before credits,")])
    return value(val, evidence=[embedded("Total tax due before credits,")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_10",
    type="text",
    mode="user_entry",
)
def schedule_ojc_jurisdiction_postal_code_3(context):
    val = fact(
        context,
        "other_jurisdiction_postal_code_3",
        type="text",
        label="Two-letter state or other jurisdiction postal code",
    )
    if val is None:
        return no_value(evidence=[embedded("Two-letter state or other")])
    return value(val, evidence=[embedded("Two-letter state or other")])

@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_11",
    type="money",
    mode="user_entry",
)
def schedule_ojc_income_amount_3(context):
    val = fact(
        context,
        "other_jurisdiction_income_amount_3",
        type="money",
        label="Amount of income on which you paid taxes",
    )
    if val is None:
        return no_value(evidence=[embedded("Amount of income on which")])
    return value(val, evidence=[embedded("Amount of income on which")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_12",
    type="money",
    mode="user_entry",
)
def schedule_ojc_tax_due_3(context):
    val = fact(
        context,
        "other_jurisdiction_tax_due_3",
        type="money",
        label="Total tax due before credits, W-2 withholding and payments",
    )
    if val is None:
        return no_value(evidence=[embedded("Total tax due before credits,")])
    return value(val, evidence=[embedded("Total tax due before credits,")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_13",
    type="text",
    mode="user_entry",
)
def schedule_ojc_jurisdiction_postal_code_4(context):
    val = fact(
        context,
        "other_jurisdiction_postal_code_4",
        type="text",
        label="Two-letter state or other jurisdiction postal code",
    )
    if val is None:
        return no_value(evidence=[embedded("Two-letter state or other")])
    return value(val, evidence=[embedded("Two-letter state or other")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_14",
    type="money",
    mode="user_entry",
)
def schedule_ojc_income_amount_4(context):
    val = fact(
        context,
        "other_jurisdiction_income_amount_4",
        type="money",
        label="Amount of income on which you paid taxes",
    )
    if val is None:
        return no_value(evidence=[embedded("Amount of income on which")])
    return value(val, evidence=[embedded("Amount of income on which")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_15",
    type="money",
    mode="user_entry",
)
def schedule_ojc_tax_due_4(context):
    val = fact(
        context,
        "other_jurisdiction_tax_due_4",
        type="money",
        label="Total tax due before credits, W-2 withholding and payments",
    )
    if val is None:
        return no_value(evidence=[embedded("Total tax due before credits,")])
    return value(val, evidence=[embedded("Total tax due before credits,")])

@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_16",
    type="text",
    mode="user_entry",
)
def schedule_ojc_jurisdiction_postal_code_5(context):
    val = fact(
        context,
        "other_jurisdiction_postal_code_5",
        type="text",
        label="Two-letter state or other jurisdiction postal code",
    )
    if val is None:
        return no_value(evidence=[embedded("Two-letter state or other")])
    return value(val, evidence=[embedded("Two-letter state or other")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_17",
    type="money",
    mode="user_entry",
)
def schedule_ojc_income_amount_5(context):
    val = fact(
        context,
        "other_jurisdiction_income_amount_5",
        type="money",
        label="Amount of income on which you paid taxes",
    )
    if val is None:
        return no_value(evidence=[embedded("Amount of income on which")])
    return value(val, evidence=[embedded("Amount of income on which")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_18",
    type="money",
    mode="user_entry",
)
def schedule_ojc_tax_due_5(context):
    val = fact(
        context,
        "other_jurisdiction_tax_due_5",
        type="money",
        label="Total tax due before credits, W-2 withholding and payments",
    )
    if val is None:
        return no_value(evidence=[embedded("Total tax due before credits,")])
    return value(val, evidence=[embedded("Total tax due before credits,")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_19",
    type="text",
    mode="user_entry",
)
def schedule_ojc_jurisdiction_postal_code_6(context):
    val = fact(
        context,
        "other_jurisdiction_postal_code_6",
        type="text",
        label="Two-letter state or other jurisdiction postal code",
    )
    if val is None:
        return no_value(evidence=[embedded("Two-letter state or other")])
    return value(val, evidence=[embedded("Two-letter state or other")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_20",
    type="money",
    mode="user_entry",
)
def schedule_ojc_income_amount_6(context):
    val = fact(
        context,
        "other_jurisdiction_income_amount_6",
        type="money",
        label="Amount of income on which you paid taxes",
    )
    if val is None:
        return no_value(evidence=[embedded("Amount of income on which")])
    return value(val, evidence=[embedded("Amount of income on which")])

@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_21",
    type="money",
    mode="user_entry",
)
def schedule_ojc_tax_due_6(context):
    val = fact(
        context,
        "other_jurisdiction_tax_due_6",
        type="money",
        label="Total tax due before credits, W-2 withholding and payments",
    )
    if val is None:
        return no_value(evidence=[embedded("Total tax due before credits,")])
    return value(val, evidence=[embedded("Total tax due before credits,")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_22",
    type="text",
    mode="user_entry",
)
def schedule_ojc_jurisdiction_postal_code_7(context):
    val = fact(
        context,
        "other_jurisdiction_postal_code_7",
        type="text",
        label="Two-letter state or other jurisdiction postal code",
    )
    if val is None:
        return no_value(evidence=[embedded("Two-letter state or other")])
    return value(val, evidence=[embedded("Two-letter state or other")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_23",
    type="money",
    mode="user_entry",
)
def schedule_ojc_income_amount_7(context):
    val = fact(
        context,
        "other_jurisdiction_income_amount_7",
        type="money",
        label="Amount of income on which you paid taxes",
    )
    if val is None:
        return no_value(evidence=[embedded("Amount of income on which")])
    return value(val, evidence=[embedded("Amount of income on which")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_24",
    type="money",
    mode="user_entry",
)
def schedule_ojc_tax_due_7(context):
    val = fact(
        context,
        "other_jurisdiction_tax_due_7",
        type="money",
        label="Total tax due before credits, W-2 withholding and payments",
    )
    if val is None:
        return no_value(evidence=[embedded("Total tax due before credits,")])
    return value(val, evidence=[embedded("Total tax due before credits,")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_25",
    type="text",
    mode="user_entry",
)
def schedule_ojc_jurisdiction_postal_code_8(context):
    val = fact(
        context,
        "other_jurisdiction_postal_code_8",
        type="text",
        label="Two-letter state or other jurisdiction postal code",
    )
    if val is None:
        return no_value(evidence=[embedded("Two-letter state or other")])
    return value(val, evidence=[embedded("Two-letter state or other")])

@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_26",
    type="money",
    mode="user_entry",
)
def schedule_ojc_income_amount_8(context):
    val = fact(
        context,
        "other_jurisdiction_income_amount_8",
        type="money",
        label="Amount of income on which you paid taxes",
    )
    if val is None:
        return no_value(evidence=[embedded("Amount of income on which")])
    return value(val, evidence=[embedded("Amount of income on which")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_27",
    type="money",
    mode="user_entry",
)
def schedule_ojc_tax_due_8(context):
    val = fact(
        context,
        "other_jurisdiction_tax_due_8",
        type="money",
        label="Total tax due before credits, W-2 withholding and payments",
    )
    if val is None:
        return no_value(evidence=[embedded("Total tax due before credits,")])
    return value(val, evidence=[embedded("Total tax due before credits,")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_28",
    type="text",
    mode="user_entry",
)
def schedule_ojc_jurisdiction_postal_code_9(context):
    val = fact(
        context,
        "other_jurisdiction_postal_code_9",
        type="text",
        label="Two-letter state or other jurisdiction postal code",
    )
    if val is None:
        return no_value(evidence=[embedded("Two-letter state or other")])
    return value(val, evidence=[embedded("Two-letter state or other")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_29",
    type="money",
    mode="user_entry",
)
def schedule_ojc_income_amount_9(context):
    val = fact(
        context,
        "other_jurisdiction_income_amount_9",
        type="money",
        label="Amount of income on which you paid taxes",
    )
    if val is None:
        return no_value(evidence=[embedded("Amount of income on which")])
    return value(val, evidence=[embedded("Amount of income on which")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_30",
    type="money",
    mode="user_entry",
)
def schedule_ojc_tax_due_9(context):
    val = fact(
        context,
        "other_jurisdiction_tax_due_9",
        type="money",
        label="Total tax due before credits, W-2 withholding and payments",
    )
    if val is None:
        return no_value(evidence=[embedded("Total tax due before credits,")])
    return value(val, evidence=[embedded("Total tax due before credits,")])

@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_31",
    type="text",
    mode="user_entry",
)
def schedule_ojc_jurisdiction_postal_code_10(context):
    val = fact(
        context,
        "other_jurisdiction_postal_code_10",
        type="text",
        label="Two-letter state or other jurisdiction postal code",
    )
    if val is None:
        return no_value(evidence=[embedded("Two-letter state or other")])
    return value(val, evidence=[embedded("Two-letter state or other")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_32",
    type="money",
    mode="user_entry",
)
def schedule_ojc_income_amount_10(context):
    val = fact(
        context,
        "other_jurisdiction_income_amount_10",
        type="money",
        label="Amount of income on which you paid taxes",
    )
    if val is None:
        return no_value(evidence=[embedded("Amount of income on which")])
    return value(val, evidence=[embedded("Amount of income on which")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_33",
    type="money",
    mode="user_entry",
)
def schedule_ojc_tax_due_10(context):
    val = fact(
        context,
        "other_jurisdiction_tax_due_10",
        type="money",
        label="Total tax due before credits, W-2 withholding and payments",
    )
    if val is None:
        return no_value(evidence=[embedded("Total tax due before credits,")])
    return value(val, evidence=[embedded("Total tax due before credits,")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_34",
    type="text",
    mode="user_entry",
)
def schedule_ojc_jurisdiction_postal_code_11(context):
    val = fact(
        context,
        "other_jurisdiction_postal_code_11",
        type="text",
        label="Two-letter state or other jurisdiction postal code",
    )
    if val is None:
        return no_value(evidence=[embedded("Two-letter state or other")])
    return value(val, evidence=[embedded("Two-letter state or other")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_35",
    type="money",
    mode="user_entry",
)
def schedule_ojc_income_amount_11(context):
    val = fact(
        context,
        "other_jurisdiction_income_amount_11",
        type="money",
        label="Amount of income on which you paid taxes",
    )
    if val is None:
        return no_value(evidence=[embedded("Amount of income on which")])
    return value(val, evidence=[embedded("Amount of income on which")])

@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_36",
    type="money",
    mode="user_entry",
)
def schedule_ojc_tax_due_11(context):
    val = fact(
        context,
        "other_jurisdiction_tax_due_11",
        type="money",
        label="Total tax due before credits, W-2 withholding and payments",
    )
    if val is None:
        return no_value(evidence=[embedded("Total tax due before credits,")])
    return value(val, evidence=[embedded("Total tax due before credits,")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_37",
    type="text",
    mode="user_entry",
)
def schedule_ojc_jurisdiction_postal_code_12(context):
    val = fact(
        context,
        "other_jurisdiction_postal_code_12",
        type="text",
        label="Two-letter state or other jurisdiction postal code",
    )
    if val is None:
        return no_value(evidence=[embedded("Two-letter state or other")])
    return value(val, evidence=[embedded("Two-letter state or other")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_38",
    type="money",
    mode="user_entry",
)
def schedule_ojc_income_amount_12(context):
    val = fact(
        context,
        "other_jurisdiction_income_amount_12",
        type="money",
        label="Amount of income on which you paid taxes",
    )
    if val is None:
        return no_value(evidence=[embedded("Amount of income on which")])
    return value(val, evidence=[embedded("Amount of income on which")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_39",
    type="money",
    mode="user_entry",
)
def schedule_ojc_tax_due_12(context):
    val = fact(
        context,
        "other_jurisdiction_tax_due_12",
        type="money",
        label="Total tax due before credits, W-2 withholding and payments",
    )
    if val is None:
        return no_value(evidence=[embedded("Total tax due before credits,")])
    return value(val, evidence=[embedded("Total tax due before credits,")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_40",
    type="text",
    mode="user_entry",
)
def schedule_ojc_jurisdiction_postal_code_13(context):
    val = fact(
        context,
        "other_jurisdiction_postal_code_13",
        type="text",
        label="Two-letter state or other jurisdiction postal code",
    )
    if val is None:
        return no_value(evidence=[embedded("Two-letter state or other")])
    return value(val, evidence=[embedded("Two-letter state or other")])

@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_41",
    type="money",
    mode="user_entry",
)
def schedule_ojc_income_amount_13(context):
    val = fact(
        context,
        "other_jurisdiction_income_amount_13",
        type="money",
        label="Amount of income on which you paid taxes",
    )
    if val is None:
        return no_value(evidence=[embedded("Amount of income on which")])
    return value(val, evidence=[embedded("Amount of income on which")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_42",
    type="money",
    mode="user_entry",
)
def schedule_ojc_tax_due_13(context):
    val = fact(
        context,
        "other_jurisdiction_tax_due_13",
        type="money",
        label="Total tax due before credits, W-2 withholding and payments",
    )
    if val is None:
        return no_value(evidence=[embedded("Total tax due before credits,")])
    return value(val, evidence=[embedded("Total tax due before credits,")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_43",
    type="text",
    mode="user_entry",
)
def schedule_ojc_jurisdiction_postal_code_14(context):
    val = fact(
        context,
        "other_jurisdiction_postal_code_14",
        type="text",
        label="Two-letter state or other jurisdiction postal code",
    )
    if val is None:
        return no_value(evidence=[embedded("Two-letter state or other")])
    return value(val, evidence=[embedded("Two-letter state or other")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_44",
    type="money",
    mode="user_entry",
)
def schedule_ojc_income_amount_14(context):
    val = fact(
        context,
        "other_jurisdiction_income_amount_14",
        type="money",
        label="Amount of income on which you paid taxes",
    )
    if val is None:
        return no_value(evidence=[embedded("Amount of income on which")])
    return value(val, evidence=[embedded("Amount of income on which")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_45",
    type="money",
    mode="user_entry",
)
def schedule_ojc_tax_due_14(context):
    val = fact(
        context,
        "other_jurisdiction_tax_due_14",
        type="money",
        label="Total tax due before credits, W-2 withholding and payments",
    )
    if val is None:
        return no_value(evidence=[embedded("Total tax due before credits,")])
    return value(val, evidence=[embedded("Total tax due before credits,")])

@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_46",
    type="text",
    mode="user_entry",
)
def schedule_ojc_jurisdiction_postal_code_15(context):
    val = fact(
        context,
        "other_jurisdiction_postal_code_15",
        type="text",
        label="Two-letter state or other jurisdiction postal code",
    )
    if val is None:
        return no_value(evidence=[embedded("Two-letter state or other")])
    return value(val, evidence=[embedded("Two-letter state or other")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_47",
    type="money",
    mode="user_entry",
)
def schedule_ojc_income_amount_15(context):
    val = fact(
        context,
        "other_jurisdiction_income_amount_15",
        type="money",
        label="Amount of income on which you paid taxes",
    )
    if val is None:
        return no_value(evidence=[embedded("Amount of income on which")])
    return value(val, evidence=[embedded("Amount of income on which")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_48",
    type="money",
    mode="user_entry",
)
def schedule_ojc_tax_due_15(context):
    val = fact(
        context,
        "other_jurisdiction_tax_due_15",
        type="money",
        label="Total tax due before credits, W-2 withholding and payments",
    )
    if val is None:
        return no_value(evidence=[embedded("Total tax due before credits,")])
    return value(val, evidence=[embedded("Total tax due before credits,")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_49",
    type="text",
    mode="user_entry",
)
def schedule_ojc_jurisdiction_postal_code_16(context):
    val = fact(
        context,
        "other_jurisdiction_postal_code_16",
        type="text",
        label="Two-letter state or other jurisdiction postal code",
    )
    if val is None:
        return no_value(evidence=[embedded("Two-letter state or other")])
    return value(val, evidence=[embedded("Two-letter state or other")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_50",
    type="money",
    mode="user_entry",
)
def schedule_ojc_income_amount_16(context):
    val = fact(
        context,
        "other_jurisdiction_income_amount_16",
        type="money",
        label="Amount of income on which you paid taxes",
    )
    if val is None:
        return no_value(evidence=[embedded("Amount of income on which")])
    return value(val, evidence=[embedded("Amount of income on which")])

@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_51",
    type="money",
    mode="user_entry",
)
def schedule_ojc_tax_due_16(context):
    val = fact(
        context,
        "other_jurisdiction_tax_due_16",
        type="money",
        label="Total tax due before credits, W-2 withholding and payments",
    )
    if val is None:
        return no_value(evidence=[embedded("Total tax due before credits,")])
    return value(val, evidence=[embedded("Total tax due before credits,")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_52",
    type="text",
    mode="user_entry",
)
def schedule_ojc_jurisdiction_postal_code_17(context):
    val = fact(
        context,
        "other_jurisdiction_postal_code_17",
        type="text",
        label="Two-letter state or other jurisdiction postal code",
    )
    if val is None:
        return no_value(evidence=[embedded("Two-letter state or other")])
    return value(val, evidence=[embedded("Two-letter state or other")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_53",
    type="money",
    mode="user_entry",
)
def schedule_ojc_income_amount_17(context):
    val = fact(
        context,
        "other_jurisdiction_income_amount_17",
        type="money",
        label="Amount of income on which you paid taxes",
    )
    if val is None:
        return no_value(evidence=[embedded("Amount of income on which")])
    return value(val, evidence=[embedded("Amount of income on which")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_54",
    type="money",
    mode="user_entry",
)
def schedule_ojc_tax_due_17(context):
    val = fact(
        context,
        "other_jurisdiction_tax_due_17",
        type="money",
        label="Total tax due before credits, W-2 withholding and payments",
    )
    if val is None:
        return no_value(evidence=[embedded("Total tax due before credits,")])
    return value(val, evidence=[embedded("Total tax due before credits,")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_55",
    type="text",
    mode="user_entry",
)
def schedule_ojc_jurisdiction_postal_code_18(context):
    val = fact(
        context,
        "other_jurisdiction_postal_code_18",
        type="text",
        label="Two-letter state or other jurisdiction postal code",
    )
    if val is None:
        return no_value(evidence=[embedded("Two-letter state or other")])
    return value(val, evidence=[embedded("Two-letter state or other")])

@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_56",
    type="money",
    mode="user_entry",
)
def schedule_ojc_income_amount_18(context):
    val = fact(
        context,
        "other_jurisdiction_income_amount_18",
        type="money",
        label="Amount of income on which you paid taxes",
    )
    if val is None:
        return no_value(evidence=[embedded("Amount of income on which")])
    return value(val, evidence=[embedded("Amount of income on which")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_57",
    type="money",
    mode="user_entry",
)
def schedule_ojc_tax_due_18(context):
    val = fact(
        context,
        "other_jurisdiction_tax_due_18",
        type="money",
        label="Total tax due before credits, W-2 withholding and payments",
    )
    if val is None:
        return no_value(evidence=[embedded("Total tax due before credits,")])
    return value(val, evidence=[embedded("Total tax due before credits,")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_58",
    type="text",
    mode="user_entry",
)
def schedule_ojc_jurisdiction_postal_code_19(context):
    val = fact(
        context,
        "other_jurisdiction_postal_code_19",
        type="text",
        label="Two-letter state or other jurisdiction postal code",
    )
    if val is None:
        return no_value(evidence=[embedded("Two-letter state or other")])
    return value(val, evidence=[embedded("Two-letter state or other")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_59",
    type="money",
    mode="user_entry",
)
def schedule_ojc_income_amount_19(context):
    val = fact(
        context,
        "other_jurisdiction_income_amount_19",
        type="money",
        label="Amount of income on which you paid taxes",
    )
    if val is None:
        return no_value(evidence=[embedded("Amount of income on which")])
    return value(val, evidence=[embedded("Amount of income on which")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_60",
    type="money",
    mode="user_entry",
)
def schedule_ojc_tax_due_19(context):
    val = fact(
        context,
        "other_jurisdiction_tax_due_19",
        type="money",
        label="Total tax due before credits, W-2 withholding and payments",
    )
    if val is None:
        return no_value(evidence=[embedded("Total tax due before credits,")])
    return value(val, evidence=[embedded("Total tax due before credits,")])

@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_61",
    type="text",
    mode="user_entry",
)
def schedule_ojc_jurisdiction_postal_code_20(context):
    val = fact(
        context,
        "other_jurisdiction_postal_code_20",
        type="text",
        label="Two-letter state or other jurisdiction postal code",
    )
    if val is None:
        return no_value(evidence=[embedded("Two-letter state or other")])
    return value(val, evidence=[embedded("Two-letter state or other")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_62",
    type="money",
    mode="user_entry",
)
def schedule_ojc_income_amount_20(context):
    val = fact(
        context,
        "other_jurisdiction_income_amount_20",
        type="money",
        label="Amount of income on which you paid taxes",
    )
    if val is None:
        return no_value(evidence=[embedded("Amount of income on which")])
    return value(val, evidence=[embedded("Amount of income on which")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_63",
    type="money",
    mode="user_entry",
)
def schedule_ojc_tax_due_20(context):
    val = fact(
        context,
        "other_jurisdiction_tax_due_20",
        type="money",
        label="Total tax due before credits, W-2 withholding and payments",
    )
    if val is None:
        return no_value(evidence=[embedded("Total tax due before credits,")])
    return value(val, evidence=[embedded("Total tax due before credits,")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_64",
    type="text",
    mode="user_entry",
)
def schedule_ojc_jurisdiction_postal_code_21(context):
    val = fact(
        context,
        "other_jurisdiction_postal_code_21",
        type="text",
        label="Two-letter state or other jurisdiction postal code",
    )
    if val is None:
        return no_value(evidence=[embedded("Two-letter state or other")])
    return value(val, evidence=[embedded("Two-letter state or other")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_65",
    type="money",
    mode="user_entry",
)
def schedule_ojc_income_amount_21(context):
    val = fact(
        context,
        "other_jurisdiction_income_amount_21",
        type="money",
        label="Amount of income on which you paid taxes",
    )
    if val is None:
        return no_value(evidence=[embedded("Amount of income on which")])
    return value(val, evidence=[embedded("Amount of income on which")])

@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_66",
    type="money",
    mode="user_entry",
)
def schedule_ojc_tax_due_21(context):
    val = fact(
        context,
        "other_jurisdiction_tax_due_21",
        type="money",
        label="Total tax due before credits, W-2 withholding and payments",
    )
    if val is None:
        return no_value(evidence=[embedded("Total tax due before credits,")])
    return value(val, evidence=[embedded("Total tax due before credits,")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_67",
    type="text",
    mode="user_entry",
)
def schedule_ojc_jurisdiction_postal_code_22(context):
    val = fact(
        context,
        "other_jurisdiction_postal_code_22",
        type="text",
        label="Two-letter state or other jurisdiction postal code",
    )
    if val is None:
        return no_value(evidence=[embedded("Two-letter state or other")])
    return value(val, evidence=[embedded("Two-letter state or other")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_68",
    type="money",
    mode="user_entry",
)
def schedule_ojc_income_amount_22(context):
    val = fact(
        context,
        "other_jurisdiction_income_amount_22",
        type="money",
        label="Amount of income on which you paid taxes",
    )
    if val is None:
        return no_value(evidence=[embedded("Amount of income on which")])
    return value(val, evidence=[embedded("Amount of income on which")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_69",
    type="money",
    mode="user_entry",
)
def schedule_ojc_tax_due_22(context):
    val = fact(
        context,
        "other_jurisdiction_tax_due_22",
        type="money",
        label="Total tax due before credits, W-2 withholding and payments",
    )
    if val is None:
        return no_value(evidence=[embedded("Total tax due before credits,")])
    return value(val, evidence=[embedded("Total tax due before credits,")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_70",
    type="text",
    mode="user_entry",
)
def schedule_ojc_jurisdiction_postal_code_23(context):
    val = fact(
        context,
        "other_jurisdiction_postal_code_23",
        type="text",
        label="Two-letter state or other jurisdiction postal code",
    )
    if val is None:
        return no_value(evidence=[embedded("Two-letter state or other")])
    return value(val, evidence=[embedded("Two-letter state or other")])

@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_71",
    type="money",
    mode="user_entry",
)
def schedule_ojc_income_amount_23(context):
    val = fact(
        context,
        "other_jurisdiction_income_amount_23",
        type="money",
        label="Amount of income on which you paid taxes",
    )
    if val is None:
        return no_value(evidence=[embedded("Amount of income on which")])
    return value(val, evidence=[embedded("Amount of income on which")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_72",
    type="money",
    mode="user_entry",
)
def schedule_ojc_tax_due_23(context):
    val = fact(
        context,
        "other_jurisdiction_tax_due_23",
        type="money",
        label="Total tax due before credits, W-2 withholding and payments",
    )
    if val is None:
        return no_value(evidence=[embedded("Total tax due before credits,")])
    return value(val, evidence=[embedded("Total tax due before credits,")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_73",
    type="text",
    mode="user_entry",
)
def schedule_ojc_jurisdiction_postal_code_24(context):
    val = fact(
        context,
        "other_jurisdiction_postal_code_24",
        type="text",
        label="Two-letter state or other jurisdiction postal code",
    )
    if val is None:
        return no_value(evidence=[embedded("Two-letter state or other")])
    return value(val, evidence=[embedded("Two-letter state or other")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_74",
    type="money",
    mode="user_entry",
)
def schedule_ojc_income_amount_24(context):
    val = fact(
        context,
        "other_jurisdiction_income_amount_24",
        type="money",
        label="Amount of income on which you paid taxes",
    )
    if val is None:
        return no_value(evidence=[embedded("Amount of income on which")])
    return value(val, evidence=[embedded("Amount of income on which")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_75",
    type="money",
    mode="user_entry",
)
def schedule_ojc_tax_due_24(context):
    val = fact(
        context,
        "other_jurisdiction_tax_due_24",
        type="money",
        label="Total tax due before credits, W-2 withholding and payments",
    )
    if val is None:
        return no_value(evidence=[embedded("Total tax due before credits,")])
    return value(val, evidence=[embedded("Total tax due before credits,")])

@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_76",
    type="text",
    mode="user_entry",
)
def schedule_ojc_jurisdiction_postal_code_25(context):
    val = fact(
        context,
        "other_jurisdiction_postal_code_25",
        type="text",
        label="Two-letter state or other jurisdiction postal code",
    )
    if val is None:
        return no_value(evidence=[embedded("Two-letter state or other")])
    return value(val, evidence=[embedded("Two-letter state or other")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_77",
    type="money",
    mode="user_entry",
)
def schedule_ojc_income_amount_25(context):
    val = fact(
        context,
        "other_jurisdiction_income_amount_25",
        type="money",
        label="Amount of income on which you paid taxes",
    )
    if val is None:
        return no_value(evidence=[embedded("Amount of income on which")])
    return value(val, evidence=[embedded("Amount of income on which")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_78",
    type="money",
    mode="user_entry",
)
def schedule_ojc_tax_due_25(context):
    val = fact(
        context,
        "other_jurisdiction_tax_due_25",
        type="money",
        label="Total tax due before credits, W-2 withholding and payments",
    )
    if val is None:
        return no_value(evidence=[embedded("Total tax due before credits,")])
    return value(val, evidence=[embedded("Total tax due before credits,")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_79",
    type="text",
    mode="user_entry",
)
def schedule_ojc_jurisdiction_postal_code_26(context):
    val = fact(
        context,
        "other_jurisdiction_postal_code_26",
        type="text",
        label="Two-letter state or other jurisdiction postal code",
    )
    if val is None:
        return no_value(evidence=[embedded("Two-letter state or other")])
    return value(val, evidence=[embedded("Two-letter state or other")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_80",
    type="money",
    mode="user_entry",
)
def schedule_ojc_income_amount_26(context):
    val = fact(
        context,
        "other_jurisdiction_income_amount_26",
        type="money",
        label="Amount of income on which you paid taxes",
    )
    if val is None:
        return no_value(evidence=[embedded("Amount of income on which")])
    return value(val, evidence=[embedded("Amount of income on which")])

@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_81",
    type="money",
    mode="user_entry",
)
def schedule_ojc_tax_due_26(context):
    val = fact(
        context,
        "other_jurisdiction_tax_due_26",
        type="money",
        label="Total tax due before credits, W-2 withholding and payments",
    )
    if val is None:
        return no_value(evidence=[embedded("Total tax due before credits,")])
    return value(val, evidence=[embedded("Total tax due before credits,")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_82",
    type="text",
    mode="user_entry",
)
def schedule_ojc_jurisdiction_postal_code_27(context):
    val = fact(
        context,
        "other_jurisdiction_postal_code_27",
        type="text",
        label="Two-letter state or other jurisdiction postal code",
    )
    if val is None:
        return no_value(evidence=[embedded("Two-letter state or other")])
    return value(val, evidence=[embedded("Two-letter state or other")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_83",
    type="money",
    mode="user_entry",
)
def schedule_ojc_income_amount_27(context):
    val = fact(
        context,
        "other_jurisdiction_income_amount_27",
        type="money",
        label="Amount of income on which you paid taxes",
    )
    if val is None:
        return no_value(evidence=[embedded("Amount of income on which")])
    return value(val, evidence=[embedded("Amount of income on which")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_84",
    type="money",
    mode="user_entry",
)
def schedule_ojc_tax_due_27(context):
    val = fact(
        context,
        "other_jurisdiction_tax_due_27",
        type="money",
        label="Total tax due before credits, W-2 withholding and payments",
    )
    if val is None:
        return no_value(evidence=[embedded("Total tax due before credits,")])
    return value(val, evidence=[embedded("Total tax due before credits,")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_85",
    type="text",
    mode="user_entry",
)
def schedule_ojc_jurisdiction_postal_code_28(context):
    val = fact(
        context,
        "other_jurisdiction_postal_code_28",
        type="text",
        label="Two-letter state or other jurisdiction postal code",
    )
    if val is None:
        return no_value(evidence=[embedded("Two-letter state or other")])
    return value(val, evidence=[embedded("Two-letter state or other")])

@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_86",
    type="money",
    mode="user_entry",
)
def schedule_ojc_income_amount_28(context):
    val = fact(
        context,
        "other_jurisdiction_income_amount_28",
        type="money",
        label="Amount of income on which you paid taxes",
    )
    if val is None:
        return no_value(evidence=[embedded("Amount of income on which")])
    return value(val, evidence=[embedded("Amount of income on which")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_87",
    type="money",
    mode="user_entry",
)
def schedule_ojc_tax_due_28(context):
    val = fact(
        context,
        "other_jurisdiction_tax_due_28",
        type="money",
        label="Total tax due before credits, W-2 withholding and payments",
    )
    if val is None:
        return no_value(evidence=[embedded("Total tax due before credits,")])
    return value(val, evidence=[embedded("Total tax due before credits,")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_88",
    type="text",
    mode="user_entry",
)
def schedule_ojc_jurisdiction_postal_code_29(context):
    val = fact(
        context,
        "other_jurisdiction_postal_code_29",
        type="text",
        label="Two-letter state or other jurisdiction postal code",
    )
    if val is None:
        return no_value(evidence=[embedded("Two-letter state or other")])
    return value(val, evidence=[embedded("Two-letter state or other")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_89",
    type="money",
    mode="user_entry",
)
def schedule_ojc_income_amount_29(context):
    val = fact(
        context,
        "other_jurisdiction_income_amount_29",
        type="money",
        label="Amount of income on which you paid taxes",
    )
    if val is None:
        return no_value(evidence=[embedded("Amount of income on which")])
    return value(val, evidence=[embedded("Amount of income on which")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_90",
    type="money",
    mode="user_entry",
)
def schedule_ojc_tax_due_29(context):
    val = fact(
        context,
        "other_jurisdiction_tax_due_29",
        type="money",
        label="Total tax due before credits, W-2 withholding and payments",
    )
    if val is None:
        return no_value(evidence=[embedded("Total tax due before credits,")])
    return value(val, evidence=[embedded("Total tax due before credits,")])

@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_91",
    type="text",
    mode="user_entry",
)
def schedule_ojc_jurisdiction_postal_code_30(context):
    val = fact(
        context,
        "other_jurisdiction_postal_code_30",
        type="text",
        label="Two-letter state or other jurisdiction postal code",
    )
    if val is None:
        return no_value(evidence=[embedded("Two-letter state or other")])
    return value(val, evidence=[embedded("Two-letter state or other")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_92",
    type="money",
    mode="user_entry",
)
def schedule_ojc_income_amount_30(context):
    val = fact(
        context,
        "other_jurisdiction_income_amount_30",
        type="money",
        label="Amount of income on which you paid taxes",
    )
    if val is None:
        return no_value(evidence=[embedded("Amount of income on which")])
    return value(val, evidence=[embedded("Amount of income on which")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_93",
    type="money",
    mode="user_entry",
)
def schedule_ojc_tax_due_30(context):
    val = fact(
        context,
        "other_jurisdiction_tax_due_30",
        type="money",
        label="Total tax due before credits, W-2 withholding and payments",
    )
    if val is None:
        return no_value(evidence=[embedded("Total tax due before credits,")])
    return value(val, evidence=[embedded("Total tax due before credits,")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_94",
    type="text",
    mode="user_entry",
)
def schedule_ojc_jurisdiction_postal_code_31(context):
    val = fact(
        context,
        "other_jurisdiction_postal_code_31",
        type="text",
        label="Two-letter state or other jurisdiction postal code",
    )
    if val is None:
        return no_value(evidence=[embedded("Two-letter state or other")])
    return value(val, evidence=[embedded("Two-letter state or other")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_95",
    type="money",
    mode="user_entry",
)
def schedule_ojc_income_amount_31(context):
    val = fact(
        context,
        "other_jurisdiction_income_amount_31",
        type="money",
        label="Amount of income on which you paid taxes",
    )
    if val is None:
        return no_value(evidence=[embedded("Amount of income on which")])
    return value(val, evidence=[embedded("Amount of income on which")])

@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_96",
    type="money",
    mode="user_entry",
)
def schedule_ojc_tax_due_31(context):
    val = fact(
        context,
        "other_jurisdiction_tax_due_31",
        type="money",
        label="Total tax due before credits, W-2 withholding and payments",
    )
    if val is None:
        return no_value(evidence=[embedded("Total tax due before credits,")])
    return value(val, evidence=[embedded("Total tax due before credits,")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_97",
    type="text",
    mode="user_entry",
)
def schedule_ojc_jurisdiction_postal_code_32(context):
    val = fact(
        context,
        "other_jurisdiction_postal_code_32",
        type="text",
        label="Two-letter state or other jurisdiction postal code",
    )
    if val is None:
        return no_value(evidence=[embedded("Two-letter state or other")])
    return value(val, evidence=[embedded("Two-letter state or other")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_98",
    type="money",
    mode="user_entry",
)
def schedule_ojc_income_amount_32(context):
    val = fact(
        context,
        "other_jurisdiction_income_amount_32",
        type="money",
        label="Amount of income on which you paid taxes",
    )
    if val is None:
        return no_value(evidence=[embedded("Amount of income on which")])
    return value(val, evidence=[embedded("Amount of income on which")])


@field_rule(
    target="ma.source_documents.2025_schedule_ojc.page_1.field_99",
    type="money",
    mode="user_entry",
)
def schedule_ojc_tax_due_32(context):
    val = fact(
        context,
        "other_jurisdiction_tax_due_32",
        type="money",
        label="Total tax due before credits, W-2 withholding and payments",
    )
    if val is None:
        return no_value(evidence=[embedded("Total tax due before credits,")])
    return value(val, evidence=[embedded("Total tax due before credits,")])
