@field_rule(
    target="ny.source_documents.it653_2025_fill_in.page_1.field_1",
    type="text",
    mode="user_entry",
)
def it653_taxpayer_name(context):
    name = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name as shown on income tax return or sales and use tax return",
    )
    return value(name, evidence=[embedded("Name(s) as shown on return")])


@field_rule(
    target="ny.source_documents.it653_2025_fill_in.page_1.field_2",
    type="text",
    mode="user_entry",
)
def it653_taxpayer_id(context):
    identifying_number = fact(
        context,
        "taxpayer_id",
        type="text",
        label="Social Security or employer identification number",
    )
    return value(
        identifying_number,
        evidence=[embedded("Identifying number as shown on return")],
    )


@field_rule(
    target="ny.source_documents.it653_2025_fill_in.page_1.field_3",
    type="text",
    mode="user_entry",
)
def it653_schedule_a_entity_1_name(context):
    entity_name = fact(
        context,
        "ptet_entity_name.entity_1",
        type="text",
        label="Schedule A Name of entity",
    )
    return value(entity_name, evidence=[embedded("Name of entity")])


@field_rule(
    target="ny.source_documents.it653_2025_fill_in.page_1.field_4",
    type="text",
    mode="user_entry",
)
def it653_schedule_a_entity_1_ein(context):
    ein = fact(
        context,
        "ptet_entity_ein.entity_1",
        type="text",
        label="Schedule A Employer identification number",
    )
    return value(ein, evidence=[embedded("Employer identification number")])


@field_rule(
    target="ny.source_documents.it653_2025_fill_in.page_1.field_5",
    type="money",
    mode="user_entry",
)
def it653_schedule_a_entity_1_ptet_credit(context):
    credit_amount = fact(
        context,
        "ptet_credit_amount.entity_1",
        type="money",
        label="Schedule A PTET credit amount",
    )
    return value(credit_amount, evidence=[embedded("PTET credit amount")])

@field_rule(
    target="ny.source_documents.it653_2025_fill_in.page_1.field_6",
    type="money",
    mode="user_entry",
)
def it653_schedule_a_entity_1_nyc_ptet_credit(context):
    credit_amount = fact(
        context,
        "nyc_ptet_credit_amount.entity_1",
        type="money",
        label="Schedule A NYC PTET credit amount",
    )
    return value(credit_amount, evidence=[embedded("NYC PTET credit amount")])


@field_rule(
    target="ny.source_documents.it653_2025_fill_in.page_1.field_7",
    type="text",
    mode="user_entry",
)
def it653_schedule_a_entity_2_name(context):
    entity_name = fact(
        context,
        "ptet_entity_name.entity_2",
        type="text",
        label="Schedule A Name of entity",
    )
    return value(entity_name, evidence=[embedded("Name of entity")])


@field_rule(
    target="ny.source_documents.it653_2025_fill_in.page_1.field_8",
    type="text",
    mode="user_entry",
)
def it653_schedule_a_entity_2_ein(context):
    ein = fact(
        context,
        "ptet_entity_ein.entity_2",
        type="text",
        label="Schedule A Employer identification number",
    )
    return value(ein, evidence=[embedded("Employer identification number")])


@field_rule(
    target="ny.source_documents.it653_2025_fill_in.page_1.field_9",
    type="money",
    mode="user_entry",
)
def it653_schedule_a_entity_2_ptet_credit(context):
    credit_amount = fact(
        context,
        "ptet_credit_amount.entity_2",
        type="money",
        label="Schedule A PTET credit amount",
    )
    return value(credit_amount, evidence=[embedded("PTET credit amount")])


@field_rule(
    target="ny.source_documents.it653_2025_fill_in.page_1.field_10",
    type="money",
    mode="user_entry",
)
def it653_schedule_a_entity_2_nyc_ptet_credit(context):
    credit_amount = fact(
        context,
        "nyc_ptet_credit_amount.entity_2",
        type="money",
        label="Schedule A NYC PTET credit amount",
    )
    return value(credit_amount, evidence=[embedded("NYC PTET credit amount")])

@field_rule(
    target="ny.source_documents.it653_2025_fill_in.page_1.field_11",
    type="text",
    mode="user_entry",
)
def it653_schedule_a_entity_3_name(context):
    entity_name = fact(
        context,
        "ptet_entity_name.entity_3",
        type="text",
        label="Schedule A Name of entity",
    )
    return value(entity_name, evidence=[embedded("Name of entity")])


@field_rule(
    target="ny.source_documents.it653_2025_fill_in.page_1.field_12",
    type="text",
    mode="user_entry",
)
def it653_schedule_a_entity_3_ein(context):
    ein = fact(
        context,
        "ptet_entity_ein.entity_3",
        type="text",
        label="Schedule A Employer identification number",
    )
    return value(ein, evidence=[embedded("Employer identification number")])


@field_rule(
    target="ny.source_documents.it653_2025_fill_in.page_1.field_13",
    type="money",
    mode="user_entry",
)
def it653_schedule_a_entity_3_ptet_credit(context):
    credit_amount = fact(
        context,
        "ptet_credit_amount.entity_3",
        type="money",
        label="Schedule A PTET credit amount",
    )
    return value(credit_amount, evidence=[embedded("PTET credit amount")])


@field_rule(
    target="ny.source_documents.it653_2025_fill_in.page_1.field_14",
    type="money",
    mode="user_entry",
)
def it653_schedule_a_entity_3_nyc_ptet_credit(context):
    credit_amount = fact(
        context,
        "nyc_ptet_credit_amount.entity_3",
        type="money",
        label="Schedule A NYC PTET credit amount",
    )
    return value(credit_amount, evidence=[embedded("NYC PTET credit amount")])


@field_rule(
    target="ny.source_documents.it653_2025_fill_in.page_1.field_15",
    type="text",
    mode="user_entry",
)
def it653_schedule_a_entity_4_name(context):
    entity_name = fact(
        context,
        "ptet_entity_name.entity_4",
        type="text",
        label="Schedule A Name of entity",
    )
    return value(entity_name, evidence=[embedded("Name of entity")])

@field_rule(
    target="ny.source_documents.it653_2025_fill_in.page_1.field_16",
    type="text",
    mode="user_entry",
)
def it653_schedule_a_entity_4_ein(context):
    ein = fact(
        context,
        "ptet_entity_ein.entity_4",
        type="text",
        label="Schedule A Employer identification number",
    )
    return value(ein, evidence=[embedded("Employer identification number")])


@field_rule(
    target="ny.source_documents.it653_2025_fill_in.page_1.field_17",
    type="money",
    mode="user_entry",
)
def it653_schedule_a_entity_4_ptet_credit(context):
    credit_amount = fact(
        context,
        "ptet_credit_amount.entity_4",
        type="money",
        label="Schedule A PTET credit amount",
    )
    return value(credit_amount, evidence=[embedded("PTET credit amount")])


@field_rule(
    target="ny.source_documents.it653_2025_fill_in.page_1.field_18",
    type="money",
    mode="user_entry",
)
def it653_schedule_a_entity_4_nyc_ptet_credit(context):
    credit_amount = fact(
        context,
        "nyc_ptet_credit_amount.entity_4",
        type="money",
        label="Schedule A NYC PTET credit amount",
    )
    return value(credit_amount, evidence=[embedded("NYC PTET credit amount")])


@field_rule(
    target="ny.source_documents.it653_2025_fill_in.page_1.field_19",
    type="text",
    mode="user_entry",
)
def it653_schedule_a_entity_5_name(context):
    entity_name = fact(
        context,
        "ptet_entity_name.entity_5",
        type="text",
        label="Schedule A Name of entity",
    )
    return value(entity_name, evidence=[embedded("Name of entity")])


@field_rule(
    target="ny.source_documents.it653_2025_fill_in.page_1.field_20",
    type="text",
    mode="user_entry",
)
def it653_schedule_a_entity_5_ein(context):
    ein = fact(
        context,
        "ptet_entity_ein.entity_5",
        type="text",
        label="Schedule A Employer identification number",
    )
    return value(ein, evidence=[embedded("Employer identification number")])

@field_rule(
    target="ny.source_documents.it653_2025_fill_in.page_1.field_21",
    type="money",
    mode="user_entry",
)
def it653_schedule_a_entity_5_ptet_credit(context):
    credit_amount = fact(
        context,
        "ptet_credit_amount.entity_5",
        type="money",
        label="Schedule A PTET credit amount",
    )
    return value(credit_amount, evidence=[embedded("PTET credit amount")])


@field_rule(
    target="ny.source_documents.it653_2025_fill_in.page_1.field_22",
    type="money",
    mode="user_entry",
)
def it653_schedule_a_entity_5_nyc_ptet_credit(context):
    credit_amount = fact(
        context,
        "nyc_ptet_credit_amount.entity_5",
        type="money",
        label="Schedule A NYC PTET credit amount",
    )
    return value(credit_amount, evidence=[embedded("NYC PTET credit amount")])


@field_rule(
    target="ny.source_documents.it653_2025_fill_in.page_1.field_23",
    type="text",
    mode="user_entry",
)
def it653_schedule_a_entity_6_name(context):
    entity_name = fact(
        context,
        "ptet_entity_name.entity_6",
        type="text",
        label="Schedule A Name of entity",
    )
    return value(entity_name, evidence=[embedded("Name of entity")])


@field_rule(
    target="ny.source_documents.it653_2025_fill_in.page_1.field_24",
    type="text",
    mode="user_entry",
)
def it653_schedule_a_entity_6_ein(context):
    ein = fact(
        context,
        "ptet_entity_ein.entity_6",
        type="text",
        label="Schedule A Employer identification number",
    )
    return value(ein, evidence=[embedded("Employer identification number")])


@field_rule(
    target="ny.source_documents.it653_2025_fill_in.page_1.field_25",
    type="money",
    mode="user_entry",
)
def it653_schedule_a_entity_6_ptet_credit(context):
    credit_amount = fact(
        context,
        "ptet_credit_amount.entity_6",
        type="money",
        label="Schedule A PTET credit amount",
    )
    return value(credit_amount, evidence=[embedded("PTET credit amount")])

@field_rule(
    target="ny.source_documents.it653_2025_fill_in.page_1.field_26",
    type="money",
    mode="user_entry",
)
def it653_schedule_a_entity_6_nyc_ptet_credit(context):
    credit_amount = fact(
        context,
        "nyc_ptet_credit_amount.entity_6",
        type="money",
        label="Schedule A NYC PTET credit amount",
    )
    return value(credit_amount, evidence=[embedded("NYC PTET credit amount")])


@field_rule(
    target="ny.source_documents.it653_2025_fill_in.page_1.field_27",
    type="text",
    mode="user_entry",
)
def it653_schedule_a_entity_7_name(context):
    entity_name = fact(
        context,
        "ptet_entity_name.entity_7",
        type="text",
        label="Schedule A Name of entity",
    )
    return value(entity_name, evidence=[embedded("Name of entity")])


@field_rule(
    target="ny.source_documents.it653_2025_fill_in.page_1.field_28",
    type="text",
    mode="user_entry",
)
def it653_schedule_a_entity_7_ein(context):
    ein = fact(
        context,
        "ptet_entity_ein.entity_7",
        type="text",
        label="Schedule A Employer identification number",
    )
    return value(ein, evidence=[embedded("Employer identification number")])


@field_rule(
    target="ny.source_documents.it653_2025_fill_in.page_1.field_29",
    type="money",
    mode="user_entry",
)
def it653_schedule_a_entity_7_ptet_credit(context):
    credit_amount = fact(
        context,
        "ptet_credit_amount.entity_7",
        type="money",
        label="Schedule A PTET credit amount",
    )
    return value(credit_amount, evidence=[embedded("PTET credit amount")])


@field_rule(
    target="ny.source_documents.it653_2025_fill_in.page_1.field_30",
    type="money",
    mode="user_entry",
)
def it653_schedule_a_entity_7_nyc_ptet_credit(context):
    credit_amount = fact(
        context,
        "nyc_ptet_credit_amount.entity_7",
        type="money",
        label="Schedule A NYC PTET credit amount",
    )
    return value(credit_amount, evidence=[embedded("NYC PTET credit amount")])

@field_rule(
    target="ny.source_documents.it653_2025_fill_in.page_1.field_31",
    type="text",
    mode="user_entry",
)
def it653_schedule_a_entity_8_name(context):
    entity_name = fact(
        context,
        "ptet_entity_name.entity_8",
        type="text",
        label="Schedule A Name of entity",
    )
    return value(entity_name, evidence=[embedded("Name of entity")])


@field_rule(
    target="ny.source_documents.it653_2025_fill_in.page_1.field_32",
    type="text",
    mode="user_entry",
)
def it653_schedule_a_entity_8_ein(context):
    ein = fact(
        context,
        "ptet_entity_ein.entity_8",
        type="text",
        label="Schedule A Employer identification number",
    )
    return value(ein, evidence=[embedded("Employer identification number")])


@field_rule(
    target="ny.source_documents.it653_2025_fill_in.page_1.field_33",
    type="money",
    mode="user_entry",
)
def it653_schedule_a_entity_8_ptet_credit(context):
    credit_amount = fact(
        context,
        "ptet_credit_amount.entity_8",
        type="money",
        label="Schedule A PTET credit amount",
    )
    return value(credit_amount, evidence=[embedded("PTET credit amount")])


@field_rule(
    target="ny.source_documents.it653_2025_fill_in.page_1.field_34",
    type="money",
    mode="user_entry",
)
def it653_schedule_a_entity_8_nyc_ptet_credit(context):
    credit_amount = fact(
        context,
        "nyc_ptet_credit_amount.entity_8",
        type="money",
        label="Schedule A NYC PTET credit amount",
    )
    return value(credit_amount, evidence=[embedded("NYC PTET credit amount")])


@field_rule(
    target="ny.source_documents.it653_2025_fill_in.page_1.field_35",
    type="text",
    mode="user_entry",
)
def it653_schedule_a_entity_9_name(context):
    entity_name = fact(
        context,
        "ptet_entity_name.entity_9",
        type="text",
        label="Schedule A Name of entity",
    )
    return value(entity_name, evidence=[embedded("Name of entity")])

@field_rule(
    target="ny.source_documents.it653_2025_fill_in.page_1.field_36",
    type="text",
    mode="user_entry",
)
def it653_schedule_a_entity_9_ein(context):
    ein = fact(
        context,
        "ptet_entity_ein.entity_9",
        type="text",
        label="Schedule A Employer identification number",
    )
    return value(ein, evidence=[embedded("Employer identification number")])


@field_rule(
    target="ny.source_documents.it653_2025_fill_in.page_1.field_37",
    type="money",
    mode="user_entry",
)
def it653_schedule_a_entity_9_ptet_credit(context):
    credit_amount = fact(
        context,
        "ptet_credit_amount.entity_9",
        type="money",
        label="Schedule A PTET credit amount",
    )
    return value(credit_amount, evidence=[embedded("PTET credit amount")])


@field_rule(
    target="ny.source_documents.it653_2025_fill_in.page_1.field_38",
    type="money",
    mode="user_entry",
)
def it653_schedule_a_entity_9_nyc_ptet_credit(context):
    credit_amount = fact(
        context,
        "nyc_ptet_credit_amount.entity_9",
        type="money",
        label="Schedule A NYC PTET credit amount",
    )
    return value(credit_amount, evidence=[embedded("NYC PTET credit amount")])


@field_rule(
    target="ny.source_documents.it653_2025_fill_in.page_1.field_39",
    type="text",
    mode="user_entry",
)
def it653_schedule_a_entity_10_name(context):
    entity_name = fact(
        context,
        "ptet_entity_name.entity_10",
        type="text",
        label="Schedule A Name of entity",
    )
    return value(entity_name, evidence=[embedded("Name of entity")])


@field_rule(
    target="ny.source_documents.it653_2025_fill_in.page_1.field_40",
    type="text",
    mode="user_entry",
)
def it653_schedule_a_entity_10_ein(context):
    ein = fact(
        context,
        "ptet_entity_ein.entity_10",
        type="text",
        label="Schedule A Employer identification number",
    )
    return value(ein, evidence=[embedded("Employer identification number")])

@field_rule(
    target="ny.source_documents.it653_2025_fill_in.page_1.field_41",
    type="money",
    mode="user_entry",
)
def it653_schedule_a_entity_10_ptet_credit(context):
    credit_amount = fact(
        context,
        "ptet_credit_amount.entity_10",
        type="money",
        label="Schedule A PTET credit amount",
    )
    return value(credit_amount, evidence=[embedded("PTET credit amount")])


@field_rule(
    target="ny.source_documents.it653_2025_fill_in.page_1.field_42",
    type="money",
    mode="user_entry",
)
def it653_schedule_a_entity_10_nyc_ptet_credit(context):
    credit_amount = fact(
        context,
        "nyc_ptet_credit_amount.entity_10",
        type="money",
        label="Schedule A NYC PTET credit amount",
    )
    return value(credit_amount, evidence=[embedded("NYC PTET credit amount")])


@field_rule(
    target="ny.source_documents.it653_2025_fill_in.page_1.field_43",
    type="text",
    mode="user_entry",
)
def it653_schedule_a_entity_11_name(context):
    entity_name = fact(
        context,
        "ptet_entity_name.entity_11",
        type="text",
        label="Schedule A Name of entity",
    )
    return value(entity_name, evidence=[embedded("Name of entity")])


@field_rule(
    target="ny.source_documents.it653_2025_fill_in.page_1.field_44",
    type="text",
    mode="user_entry",
)
def it653_schedule_a_entity_11_ein(context):
    ein = fact(
        context,
        "ptet_entity_ein.entity_11",
        type="text",
        label="Schedule A Employer identification number",
    )
    return value(ein, evidence=[embedded("Employer identification number")])


@field_rule(
    target="ny.source_documents.it653_2025_fill_in.page_1.field_45",
    type="money",
    mode="user_entry",
)
def it653_schedule_a_entity_11_ptet_credit(context):
    credit_amount = fact(
        context,
        "ptet_credit_amount.entity_11",
        type="money",
        label="Schedule A PTET credit amount",
    )
    return value(credit_amount, evidence=[embedded("PTET credit amount")])

@field_rule(
    target="ny.source_documents.it653_2025_fill_in.page_1.field_46",
    type="money",
    mode="user_entry",
)
def it653_schedule_a_entity_11_nyc_ptet_credit(context):
    credit_amount = fact(
        context,
        "nyc_ptet_credit_amount.entity_11",
        type="money",
        label="Schedule A NYC PTET credit amount",
    )
    return value(credit_amount, evidence=[embedded("NYC PTET credit amount")])


@field_rule(
    target="ny.source_documents.it653_2025_fill_in.page_1.field_47",
    type="text",
    mode="user_entry",
)
def it653_schedule_a_entity_12_name(context):
    entity_name = fact(
        context,
        "ptet_entity_name.entity_12",
        type="text",
        label="Schedule A Name of entity",
    )
    return value(entity_name, evidence=[embedded("Name of entity")])


@field_rule(
    target="ny.source_documents.it653_2025_fill_in.page_1.field_48",
    type="text",
    mode="user_entry",
)
def it653_schedule_a_entity_12_ein(context):
    ein = fact(
        context,
        "ptet_entity_ein.entity_12",
        type="text",
        label="Schedule A Employer identification number",
    )
    return value(ein, evidence=[embedded("Employer identification number")])


@field_rule(
    target="ny.source_documents.it653_2025_fill_in.page_1.field_49",
    type="money",
    mode="user_entry",
)
def it653_schedule_a_entity_12_ptet_credit(context):
    credit_amount = fact(
        context,
        "ptet_credit_amount.entity_12",
        type="money",
        label="Schedule A PTET credit amount",
    )
    return value(credit_amount, evidence=[embedded("PTET credit amount")])


@field_rule(
    target="ny.source_documents.it653_2025_fill_in.page_1.field_50",
    type="money",
    mode="user_entry",
)
def it653_schedule_a_entity_12_nyc_ptet_credit(context):
    credit_amount = fact(
        context,
        "nyc_ptet_credit_amount.entity_12",
        type="money",
        label="Schedule A NYC PTET credit amount",
    )
    return value(credit_amount, evidence=[embedded("NYC PTET credit amount")])

@field_rule(
    target="ny.source_documents.it653_2025_fill_in.page_1.field_51",
    type="text",
    mode="user_entry",
)
def it653_schedule_a_entity_13_name(context):
    entity_name = fact(
        context,
        "ptet_entity_name.entity_13",
        type="text",
        label="Schedule A Name of entity",
    )
    return value(entity_name, evidence=[embedded("Name of entity")])


@field_rule(
    target="ny.source_documents.it653_2025_fill_in.page_1.field_52",
    type="text",
    mode="user_entry",
)
def it653_schedule_a_entity_13_ein(context):
    ein = fact(
        context,
        "ptet_entity_ein.entity_13",
        type="text",
        label="Schedule A Employer identification number",
    )
    return value(ein, evidence=[embedded("Employer identification number")])


@field_rule(
    target="ny.source_documents.it653_2025_fill_in.page_1.field_53",
    type="money",
    mode="user_entry",
)
def it653_schedule_a_entity_13_ptet_credit(context):
    credit_amount = fact(
        context,
        "ptet_credit_amount.entity_13",
        type="money",
        label="Schedule A PTET credit amount",
    )
    return value(credit_amount, evidence=[embedded("PTET credit amount")])


@field_rule(
    target="ny.source_documents.it653_2025_fill_in.page_1.field_54",
    type="money",
    mode="user_entry",
)
def it653_schedule_a_entity_13_nyc_ptet_credit(context):
    credit_amount = fact(
        context,
        "nyc_ptet_credit_amount.entity_13",
        type="money",
        label="Schedule A NYC PTET credit amount",
    )
    return value(credit_amount, evidence=[embedded("NYC PTET credit amount")])


@field_rule(
    target="ny.source_documents.it653_2025_fill_in.page_1.field_55",
    type="text",
    mode="user_entry",
)
def it653_schedule_a_entity_14_name(context):
    entity_name = fact(
        context,
        "ptet_entity_name.entity_14",
        type="text",
        label="Schedule A Name of entity",
    )
    return value(entity_name, evidence=[embedded("Name of entity")])

@field_rule(
    target="ny.source_documents.it653_2025_fill_in.page_1.field_56",
    type="text",
    mode="user_entry",
)
def it653_schedule_a_entity_14_ein(context):
    ein = fact(
        context,
        "ptet_entity_ein.entity_14",
        type="text",
        label="Schedule A Employer identification number",
    )
    return value(ein, evidence=[embedded("Employer identification number")])


@field_rule(
    target="ny.source_documents.it653_2025_fill_in.page_1.field_57",
    type="money",
    mode="user_entry",
)
def it653_schedule_a_entity_14_ptet_credit(context):
    credit_amount = fact(
        context,
        "ptet_credit_amount.entity_14",
        type="money",
        label="Schedule A PTET credit amount",
    )
    return value(credit_amount, evidence=[embedded("PTET credit amount")])


@field_rule(
    target="ny.source_documents.it653_2025_fill_in.page_1.field_58",
    type="money",
    mode="user_entry",
)
def it653_schedule_a_entity_14_nyc_ptet_credit(context):
    credit_amount = fact(
        context,
        "nyc_ptet_credit_amount.entity_14",
        type="money",
        label="Schedule A NYC PTET credit amount",
    )
    return value(credit_amount, evidence=[embedded("NYC PTET credit amount")])


@field_rule(
    target="ny.source_documents.it653_2025_fill_in.page_1.field_59",
    type="text",
    mode="user_entry",
)
def it653_schedule_a_entity_15_name(context):
    entity_name = fact(
        context,
        "ptet_entity_name.entity_15",
        type="text",
        label="Schedule A Name of entity",
    )
    return value(entity_name, evidence=[embedded("Name of entity")])


@field_rule(
    target="ny.source_documents.it653_2025_fill_in.page_1.field_60",
    type="text",
    mode="user_entry",
)
def it653_schedule_a_entity_15_ein(context):
    ein = fact(
        context,
        "ptet_entity_ein.entity_15",
        type="text",
        label="Schedule A Employer identification number",
    )
    return value(ein, evidence=[embedded("Employer identification number")])

@field_rule(
    target="ny.source_documents.it653_2025_fill_in.page_1.field_61",
    type="money",
    mode="user_entry",
)
def it653_schedule_a_entity_15_ptet_credit(context):
    credit_amount = fact(
        context,
        "ptet_credit_amount.entity_15",
        type="money",
        label="Schedule A PTET credit amount",
    )
    return value(credit_amount, evidence=[embedded("PTET credit amount")])


@field_rule(
    target="ny.source_documents.it653_2025_fill_in.page_1.field_62",
    type="money",
    mode="user_entry",
)
def it653_schedule_a_entity_15_nyc_ptet_credit(context):
    credit_amount = fact(
        context,
        "nyc_ptet_credit_amount.entity_15",
        type="money",
        label="Schedule A NYC PTET credit amount",
    )
    return value(credit_amount, evidence=[embedded("NYC PTET credit amount")])


@field_rule(
    target="ny.source_documents.it653_2025_fill_in.page_1.field_63",
    type="text",
    mode="user_entry",
)
def it653_schedule_a_entity_16_name(context):
    entity_name = fact(
        context,
        "ptet_entity_name.entity_16",
        type="text",
        label="Schedule A Name of entity",
    )
    return value(entity_name, evidence=[embedded("Name of entity")])


@field_rule(
    target="ny.source_documents.it653_2025_fill_in.page_1.field_64",
    type="text",
    mode="user_entry",
)
def it653_schedule_a_entity_16_ein(context):
    ein = fact(
        context,
        "ptet_entity_ein.entity_16",
        type="text",
        label="Schedule A Employer identification number",
    )
    return value(ein, evidence=[embedded("Employer identification number")])


@field_rule(
    target="ny.source_documents.it653_2025_fill_in.page_1.field_65",
    type="money",
    mode="user_entry",
)
def it653_schedule_a_entity_16_ptet_credit(context):
    credit_amount = fact(
        context,
        "ptet_credit_amount.entity_16",
        type="money",
        label="Schedule A PTET credit amount",
    )
    return value(credit_amount, evidence=[embedded("PTET credit amount")])

@field_rule(
    target="ny.source_documents.it653_2025_fill_in.page_1.field_66",
    type="money",
    mode="user_entry",
)
def it653_schedule_a_entity_16_nyc_ptet_credit(context):
    credit_amount = fact(
        context,
        "nyc_ptet_credit_amount.entity_16",
        type="money",
        label="Schedule A NYC PTET credit amount",
    )
    return value(credit_amount, evidence=[embedded("NYC PTET credit amount")])


@field_rule(
    target="ny.source_documents.it653_2025_fill_in.page_1.field_67",
    type="money",
    mode="user_entry",
)
def it653_additional_forms_ptet_credit(context):
    credit_amount = fact(
        context,
        "additional_forms_ptet_credit_amount",
        type="money",
        label="Total of column C and D amounts from any additional Forms IT-653, column C PTET credit amount",
    )
    return value(
        credit_amount,
        evidence=[
            embedded("Total of column C and D amounts from any additional Forms IT-653"),
        ],
    )


@field_rule(
    target="ny.source_documents.it653_2025_fill_in.page_1.field_68",
    type="money",
    mode="user_entry",
)
def it653_additional_forms_nyc_ptet_credit(context):
    credit_amount = fact(
        context,
        "additional_forms_nyc_ptet_credit_amount",
        type="money",
        label="Total of column C and D amounts from any additional Forms IT-653, column D NYC PTET credit amount",
    )
    return value(
        credit_amount,
        evidence=[
            embedded("Total of column C and D amounts from any additional Forms IT-653"),
        ],
    )


@field_rule(
    target="ny.source_documents.it653_2025_fill_in.page_1.field_69",
    type="money",
    mode="calculated",
    provides="ptet_credit_total",
)
def it653_line_1(context):
    c1 = field(context, "ny.source_documents.it653_2025_fill_in.page_1.field_5", type="money", blank="zero")
    c2 = field(context, "ny.source_documents.it653_2025_fill_in.page_1.field_9", type="money", blank="zero")
    c3 = field(context, "ny.source_documents.it653_2025_fill_in.page_1.field_13", type="money", blank="zero")
    c4 = field(context, "ny.source_documents.it653_2025_fill_in.page_1.field_17", type="money", blank="zero")
    c5 = field(context, "ny.source_documents.it653_2025_fill_in.page_1.field_21", type="money", blank="zero")
    c6 = field(context, "ny.source_documents.it653_2025_fill_in.page_1.field_25", type="money", blank="zero")
    c7 = field(context, "ny.source_documents.it653_2025_fill_in.page_1.field_29", type="money", blank="zero")
    c8 = field(context, "ny.source_documents.it653_2025_fill_in.page_1.field_33", type="money", blank="zero")
    c9 = field(context, "ny.source_documents.it653_2025_fill_in.page_1.field_37", type="money", blank="zero")
    c10 = field(context, "ny.source_documents.it653_2025_fill_in.page_1.field_41", type="money", blank="zero")
    c11 = field(context, "ny.source_documents.it653_2025_fill_in.page_1.field_45", type="money", blank="zero")
    c12 = field(context, "ny.source_documents.it653_2025_fill_in.page_1.field_49", type="money", blank="zero")
    c13 = field(context, "ny.source_documents.it653_2025_fill_in.page_1.field_53", type="money", blank="zero")
    c14 = field(context, "ny.source_documents.it653_2025_fill_in.page_1.field_57", type="money", blank="zero")
    c15 = field(context, "ny.source_documents.it653_2025_fill_in.page_1.field_61", type="money", blank="zero")
    c16 = field(context, "ny.source_documents.it653_2025_fill_in.page_1.field_65", type="money", blank="zero")
    c17 = field(context, "ny.source_documents.it653_2025_fill_in.page_1.field_67", type="money", blank="zero")
    total = c1 + c2 + c3 + c4 + c5 + c6 + c7 + c8 + c9 + c10 + c11 + c12 + c13 + c14 + c15 + c16 + c17
    return value(
        total,
        evidence=[
            embedded("1 Add column C amounts..............................................................................   1"),
        ],
    )


@field_rule(
    target="ny.source_documents.it653_2025_fill_in.page_1.field_70",
    type="money",
    mode="calculated",
    provides="nyc_ptet_credit_total",
)
def it653_line_2(context):
    d1 = field(context, "ny.source_documents.it653_2025_fill_in.page_1.field_6", type="money", blank="zero")
    d2 = field(context, "ny.source_documents.it653_2025_fill_in.page_1.field_10", type="money", blank="zero")
    d3 = field(context, "ny.source_documents.it653_2025_fill_in.page_1.field_14", type="money", blank="zero")
    d4 = field(context, "ny.source_documents.it653_2025_fill_in.page_1.field_18", type="money", blank="zero")
    d5 = field(context, "ny.source_documents.it653_2025_fill_in.page_1.field_22", type="money", blank="zero")
    d6 = field(context, "ny.source_documents.it653_2025_fill_in.page_1.field_26", type="money", blank="zero")
    d7 = field(context, "ny.source_documents.it653_2025_fill_in.page_1.field_30", type="money", blank="zero")
    d8 = field(context, "ny.source_documents.it653_2025_fill_in.page_1.field_34", type="money", blank="zero")
    d9 = field(context, "ny.source_documents.it653_2025_fill_in.page_1.field_38", type="money", blank="zero")
    d10 = field(context, "ny.source_documents.it653_2025_fill_in.page_1.field_42", type="money", blank="zero")
    d11 = field(context, "ny.source_documents.it653_2025_fill_in.page_1.field_46", type="money", blank="zero")
    d12 = field(context, "ny.source_documents.it653_2025_fill_in.page_1.field_50", type="money", blank="zero")
    d13 = field(context, "ny.source_documents.it653_2025_fill_in.page_1.field_54", type="money", blank="zero")
    d14 = field(context, "ny.source_documents.it653_2025_fill_in.page_1.field_58", type="money", blank="zero")
    d15 = field(context, "ny.source_documents.it653_2025_fill_in.page_1.field_62", type="money", blank="zero")
    d16 = field(context, "ny.source_documents.it653_2025_fill_in.page_1.field_66", type="money", blank="zero")
    d17 = field(context, "ny.source_documents.it653_2025_fill_in.page_1.field_68", type="money", blank="zero")
    total = d1 + d2 + d3 + d4 + d5 + d6 + d7 + d8 + d9 + d10 + d11 + d12 + d13 + d14 + d15 + d16 + d17
    return value(
        total,
        evidence=[
            embedded("2 Add column D amounts ........................................................................................................................   2"),
        ],
    )

@field_rule(
    target="ny.source_documents.it653_2025_fill_in.page_1.field_71",
    type="money",
    mode="calculated",
    provides="ptet_and_nyc_ptet_credit_total",
)
def it653_line_3(context):
    line_1 = field(
        context,
        "ny.source_documents.it653_2025_fill_in.page_1.field_69",
        type="money",
        blank="zero",
    )
    line_2 = field(
        context,
        "ny.source_documents.it653_2025_fill_in.page_1.field_70",
        type="money",
        blank="zero",
    )
    total = line_1 + line_2
    return value(
        total,
        evidence=[
            embedded(
                "3 Add lines 1 and 2 (see instructions) ........................................................................................................   3"
            ),
        ],
    )
