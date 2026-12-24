@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_1.field_1", type="text", mode="copied")
def schedule_62_wh_taxpayer_name(context):
    name = fact(context, "taxpayer_name", type="text", label="Name(s) as shown on return")
    if name is None:
        return no_value(evidence=[embedded("Name(s) as shown on return")])
    return value(name, evidence=[embedded("Name(s) as shown on return")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_1.field_2", type="text", mode="copied")
def schedule_62_wh_taxpayer_id(context):
    taxpayer_id = fact(context, "taxpayer_id", type="text", label="Identification number")
    if taxpayer_id is None:
        return no_value(evidence=[embedded("Identification number")])
    return value(taxpayer_id, evidence=[embedded("Identification number")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_1.field_3", type="text", mode="user_entry")
def schedule_62_wh_part_1_payer_name_1(context):
    payer_name = fact(context, "withholding_1099_payer_name_1", type="text", label="Payer name")
    if payer_name is None:
        return no_value(evidence=[embedded("1a. Payer name")])
    return value(payer_name, evidence=[embedded("1a. Payer name")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_1.field_4", type="text", mode="user_entry")
def schedule_62_wh_part_1_payer_id_1(context):
    payer_id = fact(context, "withholding_1099_payer_id_1", type="text", label="Payer ID number")
    if payer_id is None:
        return no_value(evidence=[embedded("1b. Payer ID number")])
    return value(payer_id, evidence=[embedded("1b. Payer ID number")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_1.field_5", type="money", mode="user_entry")
def schedule_62_wh_part_1_tax_withheld_1(context):
    tax_withheld = fact(
        context,
        "withholding_1099_tax_withheld_1",
        type="money",
        label="Massachusetts personal income tax withheld",
    )
    if tax_withheld is None:
        return no_value(evidence=[embedded("1c. Massachusetts personal income tax withheld")])
    return value(tax_withheld, evidence=[embedded("1c. Massachusetts personal income tax withheld")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_1.field_6", type="text", mode="user_entry")
def schedule_62_wh_part_1_payer_name_2(context):
    payer_name = fact(context, "withholding_1099_payer_name_2", type="text", label="Payer name")
    if payer_name is None:
        return no_value(evidence=[embedded("2a. Payer name")])
    return value(payer_name, evidence=[embedded("2a. Payer name")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_1.field_7", type="text", mode="user_entry")
def schedule_62_wh_part_1_payer_id_2(context):
    payer_id = fact(context, "withholding_1099_payer_id_2", type="text", label="Payer ID number")
    if payer_id is None:
        return no_value(evidence=[embedded("2b. Payer ID number")])
    return value(payer_id, evidence=[embedded("2b. Payer ID number")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_1.field_8", type="money", mode="user_entry")
def schedule_62_wh_part_1_tax_withheld_2(context):
    tax_withheld = fact(
        context,
        "withholding_1099_tax_withheld_2",
        type="money",
        label="Massachusetts personal income tax withheld",
    )
    if tax_withheld is None:
        return no_value(evidence=[embedded("2c. Massachusetts personal income tax withheld")])
    return value(tax_withheld, evidence=[embedded("2c. Massachusetts personal income tax withheld")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_1.field_9", type="text", mode="user_entry")
def schedule_62_wh_part_1_payer_name_3(context):
    payer_name = fact(context, "withholding_1099_payer_name_3", type="text", label="Payer name")
    if payer_name is None:
        return no_value(evidence=[embedded("3a. Payer name")])
    return value(payer_name, evidence=[embedded("3a. Payer name")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_1.field_10", type="text", mode="user_entry")
def schedule_62_wh_part_1_payer_id_3(context):
    payer_id = fact(context, "withholding_1099_payer_id_3", type="text", label="Payer ID number")
    if payer_id is None:
        return no_value(evidence=[embedded("3b. Payer ID number")])
    return value(payer_id, evidence=[embedded("3b. Payer ID number")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_1.field_11", type="money", mode="user_entry")
def schedule_62_wh_part_1_tax_withheld_3(context):
    tax_withheld = fact(
        context,
        "withholding_1099_tax_withheld_3",
        type="money",
        label="Massachusetts personal income tax withheld",
    )
    if tax_withheld is None:
        return no_value(evidence=[embedded("3c. Massachusetts personal income tax withheld")])
    return value(tax_withheld, evidence=[embedded("3c. Massachusetts personal income tax withheld")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_1.field_12", type="text", mode="user_entry")
def schedule_62_wh_part_1_payer_name_4(context):
    payer_name = fact(context, "withholding_1099_payer_name_4", type="text", label="Payer name")
    if payer_name is None:
        return no_value(evidence=[embedded("4a. Payer name")])
    return value(payer_name, evidence=[embedded("4a. Payer name")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_1.field_13", type="text", mode="user_entry")
def schedule_62_wh_part_1_payer_id_4(context):
    payer_id = fact(context, "withholding_1099_payer_id_4", type="text", label="Payer ID number")
    if payer_id is None:
        return no_value(evidence=[embedded("4b. Payer ID number")])
    return value(payer_id, evidence=[embedded("4b. Payer ID number")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_1.field_14", type="money", mode="user_entry")
def schedule_62_wh_part_1_tax_withheld_4(context):
    tax_withheld = fact(
        context,
        "withholding_1099_tax_withheld_4",
        type="money",
        label="Massachusetts personal income tax withheld",
    )
    if tax_withheld is None:
        return no_value(evidence=[embedded("4c. Massachusetts personal income tax withheld")])
    return value(tax_withheld, evidence=[embedded("4c. Massachusetts personal income tax withheld")])

@field_rule(
    target="ma.source_documents.2025_schedule_62_wh.page_1.field_15",
    type="money",
    mode="calculated",
    provides="total_tax_withheld_1099",
)
def schedule_62_wh_part_1_total_tax_withheld(context):
    line_1c = field(
        context,
        "ma.source_documents.2025_schedule_62_wh.page_1.field_5",
        type="money",
        blank="zero",
    )
    line_2c = field(
        context,
        "ma.source_documents.2025_schedule_62_wh.page_1.field_8",
        type="money",
        blank="zero",
    )
    line_3c = field(
        context,
        "ma.source_documents.2025_schedule_62_wh.page_1.field_11",
        type="money",
        blank="zero",
    )
    line_4c = field(
        context,
        "ma.source_documents.2025_schedule_62_wh.page_1.field_14",
        type="money",
        blank="zero",
    )
    line_15a = field(
        context,
        "ma.source_documents.2025_schedule_62_wh.page_2.field_59",
        type="money",
        blank="zero",
    )
    total = line_1c + line_2c + line_3c + line_4c + line_15a
    return value(
        total,
        evidence=[
            embedded("Add all amounts in column c and enter here. See instructions"),
            instruction(
                "ma.source_documents.2025_schedule_62_wh_instructions.section_0001",
                "Add the amount from line 15a to\nthe total on page 1, Part 1, line 5.",
            ),
        ],
    )

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_1.field_16", type="text", mode="user_entry")
def schedule_62_wh_part_2_payer_name_1(context):
    payer_name = fact(context, "withholding_w2g_k1_payer_name_1", type="text", label="Payer name")
    if payer_name is None:
        return no_value(evidence=[embedded("1a. Payer name")])
    return value(payer_name, evidence=[embedded("1a. Payer name")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_1.field_17", type="text", mode="user_entry")
def schedule_62_wh_part_2_payer_id_1(context):
    payer_id = fact(context, "withholding_w2g_k1_payer_id_1", type="text", label="Payer ID number")
    if payer_id is None:
        return no_value(evidence=[embedded("1b. Payer ID number")])
    return value(payer_id, evidence=[embedded("1b. Payer ID number")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_1.field_18", type="money", mode="user_entry")
def schedule_62_wh_part_2_tax_withheld_1(context):
    tax_withheld = fact(
        context,
        "withholding_w2g_k1_tax_withheld_1",
        type="money",
        label="Massachusetts personal income tax withheld",
    )
    if tax_withheld is None:
        return no_value(evidence=[embedded("1c. Massachusetts personal income tax withheld")])
    return value(tax_withheld, evidence=[embedded("1c. Massachusetts personal income tax withheld")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_1.field_19", type="text", mode="user_entry")
def schedule_62_wh_part_2_payer_name_2(context):
    payer_name = fact(context, "withholding_w2g_k1_payer_name_2", type="text", label="Payer name")
    if payer_name is None:
        return no_value(evidence=[embedded("2a. Payer name")])
    return value(payer_name, evidence=[embedded("2a. Payer name")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_1.field_20", type="text", mode="user_entry")
def schedule_62_wh_part_2_payer_id_2(context):
    payer_id = fact(context, "withholding_w2g_k1_payer_id_2", type="text", label="Payer ID number")
    if payer_id is None:
        return no_value(evidence=[embedded("2b. Payer ID number")])
    return value(payer_id, evidence=[embedded("2b. Payer ID number")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_1.field_21", type="money", mode="user_entry")
def schedule_62_wh_part_2_tax_withheld_2(context):
    tax_withheld = fact(
        context,
        "withholding_w2g_k1_tax_withheld_2",
        type="money",
        label="Massachusetts personal income tax withheld",
    )
    if tax_withheld is None:
        return no_value(evidence=[embedded("2c. Massachusetts personal income tax withheld")])
    return value(tax_withheld, evidence=[embedded("2c. Massachusetts personal income tax withheld")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_1.field_22", type="text", mode="user_entry")
def schedule_62_wh_part_2_payer_name_3(context):
    payer_name = fact(context, "withholding_w2g_k1_payer_name_3", type="text", label="Payer name")
    if payer_name is None:
        return no_value(evidence=[embedded("3a. Payer name")])
    return value(payer_name, evidence=[embedded("3a. Payer name")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_1.field_23", type="text", mode="user_entry")
def schedule_62_wh_part_2_payer_id_3(context):
    payer_id = fact(context, "withholding_w2g_k1_payer_id_3", type="text", label="Payer ID number")
    if payer_id is None:
        return no_value(evidence=[embedded("3b. Payer ID number")])
    return value(payer_id, evidence=[embedded("3b. Payer ID number")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_1.field_24", type="money", mode="user_entry")
def schedule_62_wh_part_2_tax_withheld_3(context):
    tax_withheld = fact(
        context,
        "withholding_w2g_k1_tax_withheld_3",
        type="money",
        label="Massachusetts personal income tax withheld",
    )
    if tax_withheld is None:
        return no_value(evidence=[embedded("3c. Massachusetts personal income tax withheld")])
    return value(tax_withheld, evidence=[embedded("3c. Massachusetts personal income tax withheld")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_1.field_25", type="text", mode="user_entry")
def schedule_62_wh_part_2_payer_name_4(context):
    payer_name = fact(context, "withholding_w2g_k1_payer_name_4", type="text", label="Payer name")
    if payer_name is None:
        return no_value(evidence=[embedded("4a. Payer name")])
    return value(payer_name, evidence=[embedded("4a. Payer name")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_1.field_26", type="text", mode="user_entry")
def schedule_62_wh_part_2_payer_id_4(context):
    payer_id = fact(context, "withholding_w2g_k1_payer_id_4", type="text", label="Payer ID number")
    if payer_id is None:
        return no_value(evidence=[embedded("4b. Payer ID number")])
    return value(payer_id, evidence=[embedded("4b. Payer ID number")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_1.field_27", type="money", mode="user_entry")
def schedule_62_wh_part_2_tax_withheld_4(context):
    tax_withheld = fact(
        context,
        "withholding_w2g_k1_tax_withheld_4",
        type="money",
        label="Massachusetts personal income tax withheld",
    )
    if tax_withheld is None:
        return no_value(evidence=[embedded("4c. Massachusetts personal income tax withheld")])
    return value(tax_withheld, evidence=[embedded("4c. Massachusetts personal income tax withheld")])

@field_rule(
    target="ma.source_documents.2025_schedule_62_wh.page_1.field_28",
    type="money",
    mode="calculated",
    provides="total_tax_withheld_w2g_k1",
)
def schedule_62_wh_part_2_total_tax_withheld(context):
    line_1c = field(
        context,
        "ma.source_documents.2025_schedule_62_wh.page_1.field_18",
        type="money",
        blank="zero",
    )
    line_2c = field(
        context,
        "ma.source_documents.2025_schedule_62_wh.page_1.field_21",
        type="money",
        blank="zero",
    )
    line_3c = field(
        context,
        "ma.source_documents.2025_schedule_62_wh.page_1.field_24",
        type="money",
        blank="zero",
    )
    line_4c = field(
        context,
        "ma.source_documents.2025_schedule_62_wh.page_1.field_27",
        type="money",
        blank="zero",
    )
    line_15b = field(
        context,
        "ma.source_documents.2025_schedule_62_wh.page_2.field_60",
        type="money",
        blank="zero",
    )
    total = line_1c + line_2c + line_3c + line_4c + line_15b
    return value(
        total,
        evidence=[
            embedded("(2K-1, 3K-1, or SK-1). Add all amounts in column c and enter here. See instructions"),
            instruction(
                "ma.source_documents.2025_schedule_62_wh_instructions.section_0002",
                "Add the amount from line 15b to the total\non page 1, Part 2, line 5.",
            ),
        ],
    )

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_1.field_29", type="text", mode="user_entry")
def schedule_62_wh_part_3_payer_name_1(context):
    payer_name = fact(context, "withholding_nrw_payer_name_1", type="text", label="Payer name")
    if payer_name is None:
        return no_value(evidence=[embedded("1a. Payer name")])
    return value(payer_name, evidence=[embedded("1a. Payer name")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_1.field_30", type="text", mode="user_entry")
def schedule_62_wh_part_3_payer_id_1(context):
    payer_id = fact(context, "withholding_nrw_payer_id_1", type="text", label="Payer ID number")
    if payer_id is None:
        return no_value(evidence=[embedded("1b. Payer ID number")])
    return value(payer_id, evidence=[embedded("1b. Payer ID number")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_1.field_31", type="money", mode="user_entry")
def schedule_62_wh_part_3_tax_withheld_1(context):
    tax_withheld = fact(
        context,
        "withholding_nrw_tax_withheld_1",
        type="money",
        label="Massachusetts personal income tax withheld",
    )
    if tax_withheld is None:
        return no_value(evidence=[embedded("1c. Massachusetts personal income tax withheld")])
    return value(tax_withheld, evidence=[embedded("1c. Massachusetts personal income tax withheld")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_1.field_32", type="text", mode="user_entry")
def schedule_62_wh_part_3_payer_name_2(context):
    payer_name = fact(context, "withholding_nrw_payer_name_2", type="text", label="Payer name")
    if payer_name is None:
        return no_value(evidence=[embedded("2a. Payer name")])
    return value(payer_name, evidence=[embedded("2a. Payer name")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_1.field_33", type="text", mode="user_entry")
def schedule_62_wh_part_3_payer_id_2(context):
    payer_id = fact(context, "withholding_nrw_payer_id_2", type="text", label="Payer ID number")
    if payer_id is None:
        return no_value(evidence=[embedded("2b. Payer ID number")])
    return value(payer_id, evidence=[embedded("2b. Payer ID number")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_1.field_34", type="money", mode="user_entry")
def schedule_62_wh_part_3_tax_withheld_2(context):
    tax_withheld = fact(
        context,
        "withholding_nrw_tax_withheld_2",
        type="money",
        label="Massachusetts personal income tax withheld",
    )
    if tax_withheld is None:
        return no_value(evidence=[embedded("2c. Massachusetts personal income tax withheld")])
    return value(tax_withheld, evidence=[embedded("2c. Massachusetts personal income tax withheld")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_1.field_35", type="text", mode="user_entry")
def schedule_62_wh_part_3_payer_name_3(context):
    payer_name = fact(context, "withholding_nrw_payer_name_3", type="text", label="Payer name")
    if payer_name is None:
        return no_value(evidence=[embedded("3a. Payer name")])
    return value(payer_name, evidence=[embedded("3a. Payer name")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_1.field_36", type="text", mode="user_entry")
def schedule_62_wh_part_3_payer_id_3(context):
    payer_id = fact(context, "withholding_nrw_payer_id_3", type="text", label="Payer ID number")
    if payer_id is None:
        return no_value(evidence=[embedded("3b. Payer ID number")])
    return value(payer_id, evidence=[embedded("3b. Payer ID number")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_1.field_37", type="money", mode="user_entry")
def schedule_62_wh_part_3_tax_withheld_3(context):
    tax_withheld = fact(
        context,
        "withholding_nrw_tax_withheld_3",
        type="money",
        label="Massachusetts personal income tax withheld",
    )
    if tax_withheld is None:
        return no_value(evidence=[embedded("3c. Massachusetts personal income tax withheld")])
    return value(tax_withheld, evidence=[embedded("3c. Massachusetts personal income tax withheld")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_1.field_38", type="text", mode="user_entry")
def schedule_62_wh_part_3_payer_name_4(context):
    payer_name = fact(context, "withholding_nrw_payer_name_4", type="text", label="Payer name")
    if payer_name is None:
        return no_value(evidence=[embedded("4a. Payer name")])
    return value(payer_name, evidence=[embedded("4a. Payer name")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_1.field_39", type="text", mode="user_entry")
def schedule_62_wh_part_3_payer_id_4(context):
    payer_id = fact(context, "withholding_nrw_payer_id_4", type="text", label="Payer ID number")
    if payer_id is None:
        return no_value(evidence=[embedded("4b. Payer ID number")])
    return value(payer_id, evidence=[embedded("4b. Payer ID number")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_1.field_40", type="money", mode="user_entry")
def schedule_62_wh_part_3_tax_withheld_4(context):
    tax_withheld = fact(
        context,
        "withholding_nrw_tax_withheld_4",
        type="money",
        label="Massachusetts personal income tax withheld",
    )
    if tax_withheld is None:
        return no_value(evidence=[embedded("4c. Massachusetts personal income tax withheld")])
    return value(tax_withheld, evidence=[embedded("4c. Massachusetts personal income tax withheld")])

@field_rule(
    target="ma.source_documents.2025_schedule_62_wh.page_1.field_41",
    type="money",
    mode="calculated",
    provides="total_tax_withheld_nrw",
)
def schedule_62_wh_part_3_total_tax_withheld(context):
    line_1c = field(
        context,
        "ma.source_documents.2025_schedule_62_wh.page_1.field_31",
        type="money",
        blank="zero",
    )
    line_2c = field(
        context,
        "ma.source_documents.2025_schedule_62_wh.page_1.field_34",
        type="money",
        blank="zero",
    )
    line_3c = field(
        context,
        "ma.source_documents.2025_schedule_62_wh.page_1.field_37",
        type="money",
        blank="zero",
    )
    line_4c = field(
        context,
        "ma.source_documents.2025_schedule_62_wh.page_1.field_40",
        type="money",
        blank="zero",
    )
    line_15c = field(
        context,
        "ma.source_documents.2025_schedule_62_wh.page_2.field_61",
        type="money",
        blank="zero",
    )
    total = line_1c + line_2c + line_3c + line_4c + line_15c
    return value(
        total,
        evidence=[
            embedded("Add all amounts in column c and enter here. See instructions"),
            instruction(
                "ma.source_documents.2025_schedule_62_wh_instructions.section_0003",
                "Add the amount from line 15c to the total on page 1, Part 3, line 5.",
            ),
        ],
    )

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_2.field_1", type="text", mode="copied")
def schedule_62_wh_page_2_taxpayer_name(context):
    name = fact(context, "taxpayer_name", type="text", label="Name(s) as shown on return")
    if name is None:
        return no_value(evidence=[embedded("Name(s) as shown on return")])
    return value(name, evidence=[embedded("Name(s) as shown on return")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_2.field_2", type="text", mode="copied")
def schedule_62_wh_page_2_taxpayer_id(context):
    taxpayer_id = fact(context, "taxpayer_id", type="text", label="Identification number")
    if taxpayer_id is None:
        return no_value(evidence=[embedded("Identification number")])
    return value(taxpayer_id, evidence=[embedded("Identification number")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_2.field_3", type="text", mode="user_entry")
def schedule_62_wh_continuation_source_1(context):
    source = fact(context, "withholding_continuation_source_1", type="text", label="Massachusetts source")
    if source is None:
        return no_value(evidence=[embedded("1a. Massachusetts source")])
    return value(source, evidence=[embedded("1a. Massachusetts source")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_2.field_4", type="text", mode="user_entry")
def schedule_62_wh_continuation_payer_name_1(context):
    payer_name = fact(context, "withholding_continuation_payer_name_1", type="text", label="Payer name")
    if payer_name is None:
        return no_value(evidence=[embedded("1b. Payer name")])
    return value(payer_name, evidence=[embedded("1b. Payer name")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_2.field_5", type="text", mode="user_entry")
def schedule_62_wh_continuation_payer_id_1(context):
    payer_id = fact(context, "withholding_continuation_payer_id_1", type="text", label="Payer ID number")
    if payer_id is None:
        return no_value(evidence=[embedded("1c. Payer ID number")])
    return value(payer_id, evidence=[embedded("1c. Payer ID number")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_2.field_6", type="money", mode="user_entry")
def schedule_62_wh_continuation_tax_withheld_1(context):
    tax_withheld = fact(
        context,
        "withholding_continuation_tax_withheld_1",
        type="money",
        label="Massachusetts personal income tax withheld",
    )
    if tax_withheld is None:
        return no_value(evidence=[embedded("1d Massachusetts personal income tax withheld")])
    return value(tax_withheld, evidence=[embedded("1d Massachusetts personal income tax withheld")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_2.field_7", type="text", mode="user_entry")
def schedule_62_wh_continuation_source_2(context):
    source = fact(context, "withholding_continuation_source_2", type="text", label="Massachusetts source")
    if source is None:
        return no_value(evidence=[embedded("2a. Massachusetts source")])
    return value(source, evidence=[embedded("2a. Massachusetts source")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_2.field_8", type="text", mode="user_entry")
def schedule_62_wh_continuation_payer_name_2(context):
    payer_name = fact(context, "withholding_continuation_payer_name_2", type="text", label="Payer name")
    if payer_name is None:
        return no_value(evidence=[embedded("2b. Payer name")])
    return value(payer_name, evidence=[embedded("2b. Payer name")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_2.field_9", type="text", mode="user_entry")
def schedule_62_wh_continuation_payer_id_2(context):
    payer_id = fact(context, "withholding_continuation_payer_id_2", type="text", label="Payer ID number")
    if payer_id is None:
        return no_value(evidence=[embedded("2c. Payer ID number")])
    return value(payer_id, evidence=[embedded("2c. Payer ID number")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_2.field_10", type="money", mode="user_entry")
def schedule_62_wh_continuation_tax_withheld_2(context):
    tax_withheld = fact(
        context,
        "withholding_continuation_tax_withheld_2",
        type="money",
        label="Massachusetts personal income tax withheld",
    )
    if tax_withheld is None:
        return no_value(evidence=[embedded("2d Massachusetts personal income tax withheld")])
    return value(tax_withheld, evidence=[embedded("2d Massachusetts personal income tax withheld")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_2.field_11", type="text", mode="user_entry")
def schedule_62_wh_continuation_source_3(context):
    source = fact(context, "withholding_continuation_source_3", type="text", label="Massachusetts source")
    if source is None:
        return no_value(evidence=[embedded("3a. Massachusetts source")])
    return value(source, evidence=[embedded("3a. Massachusetts source")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_2.field_12", type="text", mode="user_entry")
def schedule_62_wh_continuation_payer_name_3(context):
    payer_name = fact(context, "withholding_continuation_payer_name_3", type="text", label="Payer name")
    if payer_name is None:
        return no_value(evidence=[embedded("3b. Payer name")])
    return value(payer_name, evidence=[embedded("3b. Payer name")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_2.field_13", type="text", mode="user_entry")
def schedule_62_wh_continuation_payer_id_3(context):
    payer_id = fact(context, "withholding_continuation_payer_id_3", type="text", label="Payer ID number")
    if payer_id is None:
        return no_value(evidence=[embedded("3c. Payer ID number")])
    return value(payer_id, evidence=[embedded("3c. Payer ID number")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_2.field_14", type="money", mode="user_entry")
def schedule_62_wh_continuation_tax_withheld_3(context):
    tax_withheld = fact(
        context,
        "withholding_continuation_tax_withheld_3",
        type="money",
        label="Massachusetts personal income tax withheld",
    )
    if tax_withheld is None:
        return no_value(evidence=[embedded("3d Massachusetts personal income tax withheld")])
    return value(tax_withheld, evidence=[embedded("3d Massachusetts personal income tax withheld")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_2.field_15", type="text", mode="user_entry")
def schedule_62_wh_continuation_source_4(context):
    source = fact(context, "withholding_continuation_source_4", type="text", label="Massachusetts source")
    if source is None:
        return no_value(evidence=[embedded("4a. Massachusetts source")])
    return value(source, evidence=[embedded("4a. Massachusetts source")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_2.field_16", type="text", mode="user_entry")
def schedule_62_wh_continuation_payer_name_4(context):
    payer_name = fact(context, "withholding_continuation_payer_name_4", type="text", label="Payer name")
    if payer_name is None:
        return no_value(evidence=[embedded("4b. Payer name")])
    return value(payer_name, evidence=[embedded("4b. Payer name")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_2.field_17", type="text", mode="user_entry")
def schedule_62_wh_continuation_payer_id_4(context):
    payer_id = fact(context, "withholding_continuation_payer_id_4", type="text", label="Payer ID number")
    if payer_id is None:
        return no_value(evidence=[embedded("4c. Payer ID number")])
    return value(payer_id, evidence=[embedded("4c. Payer ID number")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_2.field_18", type="money", mode="user_entry")
def schedule_62_wh_continuation_tax_withheld_4(context):
    tax_withheld = fact(
        context,
        "withholding_continuation_tax_withheld_4",
        type="money",
        label="Massachusetts personal income tax withheld",
    )
    if tax_withheld is None:
        return no_value(evidence=[embedded("4d Massachusetts personal income tax withheld")])
    return value(tax_withheld, evidence=[embedded("4d Massachusetts personal income tax withheld")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_2.field_19", type="text", mode="user_entry")
def schedule_62_wh_continuation_source_5(context):
    source = fact(context, "withholding_continuation_source_5", type="text", label="Massachusetts source")
    if source is None:
        return no_value(evidence=[embedded("5a. Massachusetts source")])
    return value(source, evidence=[embedded("5a. Massachusetts source")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_2.field_20", type="text", mode="user_entry")
def schedule_62_wh_continuation_payer_name_5(context):
    payer_name = fact(context, "withholding_continuation_payer_name_5", type="text", label="Payer name")
    if payer_name is None:
        return no_value(evidence=[embedded("5b. Payer name")])
    return value(payer_name, evidence=[embedded("5b. Payer name")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_2.field_21", type="text", mode="user_entry")
def schedule_62_wh_continuation_payer_id_5(context):
    payer_id = fact(context, "withholding_continuation_payer_id_5", type="text", label="Payer ID number")
    if payer_id is None:
        return no_value(evidence=[embedded("5c. Payer ID number")])
    return value(payer_id, evidence=[embedded("5c. Payer ID number")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_2.field_22", type="money", mode="user_entry")
def schedule_62_wh_continuation_tax_withheld_5(context):
    tax_withheld = fact(
        context,
        "withholding_continuation_tax_withheld_5",
        type="money",
        label="Massachusetts personal income tax withheld",
    )
    if tax_withheld is None:
        return no_value(evidence=[embedded("5d Massachusetts personal income tax withheld")])
    return value(tax_withheld, evidence=[embedded("5d Massachusetts personal income tax withheld")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_2.field_23", type="text", mode="user_entry")
def schedule_62_wh_continuation_source_6(context):
    source = fact(context, "withholding_continuation_source_6", type="text", label="Massachusetts source")
    if source is None:
        return no_value(evidence=[embedded("6a. Massachusetts source")])
    return value(source, evidence=[embedded("6a. Massachusetts source")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_2.field_24", type="text", mode="user_entry")
def schedule_62_wh_continuation_payer_name_6(context):
    payer_name = fact(context, "withholding_continuation_payer_name_6", type="text", label="Payer name")
    if payer_name is None:
        return no_value(evidence=[embedded("6b. Payer name")])
    return value(payer_name, evidence=[embedded("6b. Payer name")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_2.field_25", type="text", mode="user_entry")
def schedule_62_wh_continuation_payer_id_6(context):
    payer_id = fact(context, "withholding_continuation_payer_id_6", type="text", label="Payer ID number")
    if payer_id is None:
        return no_value(evidence=[embedded("6c. Payer ID number")])
    return value(payer_id, evidence=[embedded("6c. Payer ID number")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_2.field_26", type="money", mode="user_entry")
def schedule_62_wh_continuation_tax_withheld_6(context):
    tax_withheld = fact(
        context,
        "withholding_continuation_tax_withheld_6",
        type="money",
        label="Massachusetts personal income tax withheld",
    )
    if tax_withheld is None:
        return no_value(evidence=[embedded("6d Massachusetts personal income tax withheld")])
    return value(tax_withheld, evidence=[embedded("6d Massachusetts personal income tax withheld")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_2.field_27", type="text", mode="user_entry")
def schedule_62_wh_continuation_source_7(context):
    source = fact(context, "withholding_continuation_source_7", type="text", label="Massachusetts source")
    if source is None:
        return no_value(evidence=[embedded("7a. Massachusetts source")])
    return value(source, evidence=[embedded("7a. Massachusetts source")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_2.field_28", type="text", mode="user_entry")
def schedule_62_wh_continuation_payer_name_7(context):
    payer_name = fact(context, "withholding_continuation_payer_name_7", type="text", label="Payer name")
    if payer_name is None:
        return no_value(evidence=[embedded("7b. Payer name")])
    return value(payer_name, evidence=[embedded("7b. Payer name")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_2.field_29", type="text", mode="user_entry")
def schedule_62_wh_continuation_payer_id_7(context):
    payer_id = fact(context, "withholding_continuation_payer_id_7", type="text", label="Payer ID number")
    if payer_id is None:
        return no_value(evidence=[embedded("7c. Payer ID number")])
    return value(payer_id, evidence=[embedded("7c. Payer ID number")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_2.field_30", type="money", mode="user_entry")
def schedule_62_wh_continuation_tax_withheld_7(context):
    tax_withheld = fact(
        context,
        "withholding_continuation_tax_withheld_7",
        type="money",
        label="Massachusetts personal income tax withheld",
    )
    if tax_withheld is None:
        return no_value(evidence=[embedded("7d Massachusetts personal income tax withheld")])
    return value(tax_withheld, evidence=[embedded("7d Massachusetts personal income tax withheld")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_2.field_31", type="text", mode="user_entry")
def schedule_62_wh_continuation_source_8(context):
    source = fact(context, "withholding_continuation_source_8", type="text", label="Massachusetts source")
    if source is None:
        return no_value(evidence=[embedded("8a. Massachusetts source")])
    return value(source, evidence=[embedded("8a. Massachusetts source")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_2.field_32", type="text", mode="user_entry")
def schedule_62_wh_continuation_payer_name_8(context):
    payer_name = fact(context, "withholding_continuation_payer_name_8", type="text", label="Payer name")
    if payer_name is None:
        return no_value(evidence=[embedded("8b. Payer name")])
    return value(payer_name, evidence=[embedded("8b. Payer name")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_2.field_33", type="text", mode="user_entry")
def schedule_62_wh_continuation_payer_id_8(context):
    payer_id = fact(context, "withholding_continuation_payer_id_8", type="text", label="Payer ID number")
    if payer_id is None:
        return no_value(evidence=[embedded("8c. Payer ID number")])
    return value(payer_id, evidence=[embedded("8c. Payer ID number")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_2.field_34", type="money", mode="user_entry")
def schedule_62_wh_continuation_tax_withheld_8(context):
    tax_withheld = fact(
        context,
        "withholding_continuation_tax_withheld_8",
        type="money",
        label="Massachusetts personal income tax withheld",
    )
    if tax_withheld is None:
        return no_value(evidence=[embedded("8d Massachusetts personal income tax withheld")])
    return value(tax_withheld, evidence=[embedded("8d Massachusetts personal income tax withheld")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_2.field_35", type="text", mode="user_entry")
def schedule_62_wh_continuation_source_9(context):
    source = fact(context, "withholding_continuation_source_9", type="text", label="Massachusetts source")
    if source is None:
        return no_value(evidence=[embedded("9a. Massachusetts source")])
    return value(source, evidence=[embedded("9a. Massachusetts source")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_2.field_36", type="text", mode="user_entry")
def schedule_62_wh_continuation_payer_name_9(context):
    payer_name = fact(context, "withholding_continuation_payer_name_9", type="text", label="Payer name")
    if payer_name is None:
        return no_value(evidence=[embedded("9b. Payer name")])
    return value(payer_name, evidence=[embedded("9b. Payer name")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_2.field_37", type="text", mode="user_entry")
def schedule_62_wh_continuation_payer_id_9(context):
    payer_id = fact(context, "withholding_continuation_payer_id_9", type="text", label="Payer ID number")
    if payer_id is None:
        return no_value(evidence=[embedded("9c. Payer ID number")])
    return value(payer_id, evidence=[embedded("9c. Payer ID number")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_2.field_38", type="money", mode="user_entry")
def schedule_62_wh_continuation_tax_withheld_9(context):
    tax_withheld = fact(
        context,
        "withholding_continuation_tax_withheld_9",
        type="money",
        label="Massachusetts personal income tax withheld",
    )
    if tax_withheld is None:
        return no_value(evidence=[embedded("9d Massachusetts personal income tax withheld")])
    return value(tax_withheld, evidence=[embedded("9d Massachusetts personal income tax withheld")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_2.field_39", type="text", mode="user_entry")
def schedule_62_wh_continuation_source_10(context):
    source = fact(
        context,
        "withholding_continuation_source_10",
        type="text",
        label="Massachusetts source",
    )
    if source is None:
        return no_value(evidence=[embedded("10a. Massachusetts source")])
    return value(source, evidence=[embedded("10a. Massachusetts source")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_2.field_40", type="text", mode="user_entry")
def schedule_62_wh_continuation_payer_name_10(context):
    payer_name = fact(
        context,
        "withholding_continuation_payer_name_10",
        type="text",
        label="Payer name",
    )
    if payer_name is None:
        return no_value(evidence=[embedded("10b. Payer name")])
    return value(payer_name, evidence=[embedded("10b. Payer name")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_2.field_41", type="text", mode="user_entry")
def schedule_62_wh_continuation_payer_id_10(context):
    payer_id = fact(
        context,
        "withholding_continuation_payer_id_10",
        type="text",
        label="Payer ID number",
    )
    if payer_id is None:
        return no_value(evidence=[embedded("10c. Payer ID number")])
    return value(payer_id, evidence=[embedded("10c. Payer ID number")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_2.field_42", type="money", mode="user_entry")
def schedule_62_wh_continuation_tax_withheld_10(context):
    tax_withheld = fact(
        context,
        "withholding_continuation_tax_withheld_10",
        type="money",
        label="Massachusetts personal income tax withheld",
    )
    if tax_withheld is None:
        return no_value(evidence=[embedded("10d Massachusetts personal income tax withheld")])
    return value(tax_withheld, evidence=[embedded("10d Massachusetts personal income tax withheld")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_2.field_43", type="text", mode="user_entry")
def schedule_62_wh_continuation_source_11(context):
    source = fact(
        context,
        "withholding_continuation_source_11",
        type="text",
        label="Massachusetts source",
    )
    if source is None:
        return no_value(evidence=[embedded("11a. Massachusetts source")])
    return value(source, evidence=[embedded("11a. Massachusetts source")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_2.field_44", type="text", mode="user_entry")
def schedule_62_wh_continuation_payer_name_11(context):
    payer_name = fact(
        context,
        "withholding_continuation_payer_name_11",
        type="text",
        label="Payer name",
    )
    if payer_name is None:
        return no_value(evidence=[embedded("11b Payer name")])
    return value(payer_name, evidence=[embedded("11b Payer name")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_2.field_45", type="text", mode="user_entry")
def schedule_62_wh_continuation_payer_id_11(context):
    payer_id = fact(
        context,
        "withholding_continuation_payer_id_11",
        type="text",
        label="Payer ID number",
    )
    if payer_id is None:
        return no_value(evidence=[embedded("11c Payer Identification number")])
    return value(payer_id, evidence=[embedded("11c Payer Identification number")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_2.field_46", type="money", mode="user_entry")
def schedule_62_wh_continuation_tax_withheld_11(context):
    tax_withheld = fact(
        context,
        "withholding_continuation_tax_withheld_11",
        type="money",
        label="Massachusetts personal income tax withheld",
    )
    if tax_withheld is None:
        return no_value(evidence=[embedded("11d Massachusetts personal income tax withheld")])
    return value(tax_withheld, evidence=[embedded("11d Massachusetts personal income tax withheld")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_2.field_47", type="text", mode="user_entry")
def schedule_62_wh_continuation_source_12(context):
    source = fact(
        context,
        "withholding_continuation_source_12",
        type="text",
        label="Massachusetts source",
    )
    if source is None:
        return no_value(evidence=[embedded("12a. Massachusetts source")])
    return value(source, evidence=[embedded("12a. Massachusetts source")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_2.field_48", type="text", mode="user_entry")
def schedule_62_wh_continuation_payer_name_12(context):
    payer_name = fact(
        context,
        "withholding_continuation_payer_name_12",
        type="text",
        label="Payer name",
    )
    if payer_name is None:
        return no_value(evidence=[embedded("12b Payer name")])
    return value(payer_name, evidence=[embedded("12b Payer name")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_2.field_49", type="text", mode="user_entry")
def schedule_62_wh_continuation_payer_id_12(context):
    payer_id = fact(
        context,
        "withholding_continuation_payer_id_12",
        type="text",
        label="Payer ID number",
    )
    if payer_id is None:
        return no_value(evidence=[embedded("12c Payer Identification number")])
    return value(payer_id, evidence=[embedded("12c Payer Identification number")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_2.field_50", type="money", mode="user_entry")
def schedule_62_wh_continuation_tax_withheld_12(context):
    tax_withheld = fact(
        context,
        "withholding_continuation_tax_withheld_12",
        type="money",
        label="Massachusetts personal income tax withheld",
    )
    if tax_withheld is None:
        return no_value(evidence=[embedded("12d Massachusetts personal income tax withheld")])
    return value(tax_withheld, evidence=[embedded("12d Massachusetts personal income tax withheld")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_2.field_51", type="text", mode="user_entry")
def schedule_62_wh_continuation_source_13(context):
    source = fact(
        context,
        "withholding_continuation_source_13",
        type="text",
        label="Massachusetts source",
    )
    if source is None:
        return no_value(evidence=[embedded("13a. Massachusetts source")])
    return value(source, evidence=[embedded("13a. Massachusetts source")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_2.field_52", type="text", mode="user_entry")
def schedule_62_wh_continuation_payer_name_13(context):
    payer_name = fact(
        context,
        "withholding_continuation_payer_name_13",
        type="text",
        label="Payer name",
    )
    if payer_name is None:
        return no_value(evidence=[embedded("13b Payer name")])
    return value(payer_name, evidence=[embedded("13b Payer name")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_2.field_53", type="text", mode="user_entry")
def schedule_62_wh_continuation_payer_id_13(context):
    payer_id = fact(
        context,
        "withholding_continuation_payer_id_13",
        type="text",
        label="Payer ID number",
    )
    if payer_id is None:
        return no_value(evidence=[embedded("13c Payer Identification number")])
    return value(payer_id, evidence=[embedded("13c Payer Identification number")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_2.field_54", type="money", mode="user_entry")
def schedule_62_wh_continuation_tax_withheld_13(context):
    tax_withheld = fact(
        context,
        "withholding_continuation_tax_withheld_13",
        type="money",
        label="Massachusetts personal income tax withheld",
    )
    if tax_withheld is None:
        return no_value(evidence=[embedded("13d Massachusetts personal income tax withheld")])
    return value(tax_withheld, evidence=[embedded("13d Massachusetts personal income tax withheld")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_2.field_55", type="text", mode="user_entry")
def schedule_62_wh_continuation_source_14(context):
    source = fact(
        context,
        "withholding_continuation_source_14",
        type="text",
        label="Massachusetts source",
    )
    if source is None:
        return no_value(evidence=[embedded("14a. Massachusetts source")])
    return value(source, evidence=[embedded("14a. Massachusetts source")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_2.field_56", type="text", mode="user_entry")
def schedule_62_wh_continuation_payer_name_14(context):
    payer_name = fact(
        context,
        "withholding_continuation_payer_name_14",
        type="text",
        label="Payer name",
    )
    if payer_name is None:
        return no_value(evidence=[embedded("14b Payer name")])
    return value(payer_name, evidence=[embedded("14b Payer name")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_2.field_57", type="text", mode="user_entry")
def schedule_62_wh_continuation_payer_id_14(context):
    payer_id = fact(
        context,
        "withholding_continuation_payer_id_14",
        type="text",
        label="Payer ID number",
    )
    if payer_id is None:
        return no_value(evidence=[embedded("14c Payer Identification number")])
    return value(payer_id, evidence=[embedded("14c Payer Identification number")])

@field_rule(target="ma.source_documents.2025_schedule_62_wh.page_2.field_58", type="money", mode="user_entry")
def schedule_62_wh_continuation_tax_withheld_14(context):
    tax_withheld = fact(
        context,
        "withholding_continuation_tax_withheld_14",
        type="money",
        label="Massachusetts personal income tax withheld",
    )
    if tax_withheld is None:
        return no_value(evidence=[embedded("14d Massachusetts personal income tax withheld")])
    return value(tax_withheld, evidence=[embedded("14d Massachusetts personal income tax withheld")])

@field_rule(
    target="ma.source_documents.2025_schedule_62_wh.page_2.field_59",
    type="money",
    mode="calculated",
    provides="total_tax_withheld_continuation_1099",
)
def schedule_62_wh_continuation_total_1099(context):
    total = dollars(0)
    for row_tag in (
        "row_1",
        "row_2",
        "row_3",
        "row_4",
        "row_5",
        "row_6",
        "row_7",
        "row_8",
        "row_9",
        "row_10",
        "row_11",
        "row_12",
        "row_13",
        "row_14",
    ):
        if row_tag == "row_1":
            amount = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_6", type="money", blank="zero")
        elif row_tag == "row_2":
            amount = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_10", type="money", blank="zero")
        elif row_tag == "row_3":
            amount = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_14", type="money", blank="zero")
        elif row_tag == "row_4":
            amount = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_18", type="money", blank="zero")
        elif row_tag == "row_5":
            amount = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_22", type="money", blank="zero")
        elif row_tag == "row_6":
            amount = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_26", type="money", blank="zero")
        elif row_tag == "row_7":
            amount = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_30", type="money", blank="zero")
        elif row_tag == "row_8":
            amount = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_34", type="money", blank="zero")
        elif row_tag == "row_9":
            amount = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_38", type="money", blank="zero")
        elif row_tag == "row_10":
            amount = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_42", type="money", blank="zero")
        elif row_tag == "row_11":
            amount = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_46", type="money", blank="zero")
        elif row_tag == "row_12":
            amount = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_50", type="money", blank="zero")
        elif row_tag == "row_13":
            amount = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_54", type="money", blank="zero")
        else:
            amount = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_58", type="money", blank="zero")

        if amount != dollars(0):
            if row_tag == "row_1":
                src = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_3", type="text")
            elif row_tag == "row_2":
                src = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_7", type="text")
            elif row_tag == "row_3":
                src = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_11", type="text")
            elif row_tag == "row_4":
                src = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_15", type="text")
            elif row_tag == "row_5":
                src = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_19", type="text")
            elif row_tag == "row_6":
                src = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_23", type="text")
            elif row_tag == "row_7":
                src = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_27", type="text")
            elif row_tag == "row_8":
                src = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_31", type="text")
            elif row_tag == "row_9":
                src = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_35", type="text")
            elif row_tag == "row_10":
                src = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_39", type="text")
            elif row_tag == "row_11":
                src = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_43", type="text")
            elif row_tag == "row_12":
                src = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_47", type="text")
            elif row_tag == "row_13":
                src = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_51", type="text")
            else:
                src = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_55", type="text")

            category = None
            if src is not None:
                for token in (
                    "NRW",
                    "nrw",
                    "Nrw",
                    "nRW",
                    "NrW",
                    "nRw",
                    "NRw",
                    "nrW",
                    "N-R-W",
                    "n-r-w",
                    "N R W",
                    "n r w",
                    "N-RW",
                    "n-rw",
                    "NR-W",
                    "nr-w",
                    "N RW",
                    "n rw",
                    "NR W",
                    "nr w",
                    "REAL ESTATE",
                    "Real Estate",
                    "Real estate",
                    "real estate",
                    "REAL-ESTATE",
                    "Real-Estate",
                    "Real-estate",
                    "real-estate",
                    "REALESTATE",
                    "RealEstate",
                    "realestate",
                ):
                    if token in src:
                        category = "nrw"
                if category is None:
                    for token in (
                        "2G",
                        "2g",
                        "2-G",
                        "2-g",
                        "2 G",
                        "2 g",
                        "K-1",
                        "k-1",
                        "K1",
                        "k1",
                        "K 1",
                        "k 1",
                        "K - 1",
                        "k - 1",
                    ):
                        if token in src:
                            category = "w2g_2g_k1"
                if category is None:
                    for token in (
                        "1099",
                        "PWH",
                        "pwh",
                        "Pwh",
                        "pWH",
                        "PwH",
                        "pWh",
                        "PWh",
                        "pwH",
                        "P-W-H",
                        "p-w-h",
                        "P W H",
                        "p w h",
                        "LOA",
                        "loa",
                        "Loa",
                        "lOA",
                        "LoA",
                        "lOa",
                        "LOa",
                        "loA",
                        "L-O-A",
                        "l-o-a",
                        "L O A",
                        "l o a",
                    ):
                        if token in src:
                            category = "1099_loa_pwh_wa"

            if category is None:
                if row_tag == "row_1":
                    category = choice(
                        context,
                        "withholding_continuation_category_1",
                        label="Continuation row 1 withholding source category",
                        description="Select the withholding form group for Schedule 62-WH continuation sheet row 1.",
                        options={
                            "1099_loa_pwh_wa": "Form 1099, Form LOA, or Form PWH-WA (Part 1, line 15a)",
                            "w2g_2g_k1": "Form W-2G, 2G, or Massachusetts Schedule K-1 (Part 2, line 15b)",
                            "nrw": "Form NRW, Nonresident Real Estate Withholding (Part 3, line 15c)",
                        },
                    )
                elif row_tag == "row_2":
                    category = choice(
                        context,
                        "withholding_continuation_category_2",
                        label="Continuation row 2 withholding source category",
                        description="Select the withholding form group for Schedule 62-WH continuation sheet row 2.",
                        options={
                            "1099_loa_pwh_wa": "Form 1099, Form LOA, or Form PWH-WA (Part 1, line 15a)",
                            "w2g_2g_k1": "Form W-2G, 2G, or Massachusetts Schedule K-1 (Part 2, line 15b)",
                            "nrw": "Form NRW, Nonresident Real Estate Withholding (Part 3, line 15c)",
                        },
                    )
                elif row_tag == "row_3":
                    category = choice(
                        context,
                        "withholding_continuation_category_3",
                        label="Continuation row 3 withholding source category",
                        description="Select the withholding form group for Schedule 62-WH continuation sheet row 3.",
                        options={
                            "1099_loa_pwh_wa": "Form 1099, Form LOA, or Form PWH-WA (Part 1, line 15a)",
                            "w2g_2g_k1": "Form W-2G, 2G, or Massachusetts Schedule K-1 (Part 2, line 15b)",
                            "nrw": "Form NRW, Nonresident Real Estate Withholding (Part 3, line 15c)",
                        },
                    )
                elif row_tag == "row_4":
                    category = choice(
                        context,
                        "withholding_continuation_category_4",
                        label="Continuation row 4 withholding source category",
                        description="Select the withholding form group for Schedule 62-WH continuation sheet row 4.",
                        options={
                            "1099_loa_pwh_wa": "Form 1099, Form LOA, or Form PWH-WA (Part 1, line 15a)",
                            "w2g_2g_k1": "Form W-2G, 2G, or Massachusetts Schedule K-1 (Part 2, line 15b)",
                            "nrw": "Form NRW, Nonresident Real Estate Withholding (Part 3, line 15c)",
                        },
                    )
                elif row_tag == "row_5":
                    category = choice(
                        context,
                        "withholding_continuation_category_5",
                        label="Continuation row 5 withholding source category",
                        description="Select the withholding form group for Schedule 62-WH continuation sheet row 5.",
                        options={
                            "1099_loa_pwh_wa": "Form 1099, Form LOA, or Form PWH-WA (Part 1, line 15a)",
                            "w2g_2g_k1": "Form W-2G, 2G, or Massachusetts Schedule K-1 (Part 2, line 15b)",
                            "nrw": "Form NRW, Nonresident Real Estate Withholding (Part 3, line 15c)",
                        },
                    )
                elif row_tag == "row_6":
                    category = choice(
                        context,
                        "withholding_continuation_category_6",
                        label="Continuation row 6 withholding source category",
                        description="Select the withholding form group for Schedule 62-WH continuation sheet row 6.",
                        options={
                            "1099_loa_pwh_wa": "Form 1099, Form LOA, or Form PWH-WA (Part 1, line 15a)",
                            "w2g_2g_k1": "Form W-2G, 2G, or Massachusetts Schedule K-1 (Part 2, line 15b)",
                            "nrw": "Form NRW, Nonresident Real Estate Withholding (Part 3, line 15c)",
                        },
                    )
                elif row_tag == "row_7":
                    category = choice(
                        context,
                        "withholding_continuation_category_7",
                        label="Continuation row 7 withholding source category",
                        description="Select the withholding form group for Schedule 62-WH continuation sheet row 7.",
                        options={
                            "1099_loa_pwh_wa": "Form 1099, Form LOA, or Form PWH-WA (Part 1, line 15a)",
                            "w2g_2g_k1": "Form W-2G, 2G, or Massachusetts Schedule K-1 (Part 2, line 15b)",
                            "nrw": "Form NRW, Nonresident Real Estate Withholding (Part 3, line 15c)",
                        },
                    )
                elif row_tag == "row_8":
                    category = choice(
                        context,
                        "withholding_continuation_category_8",
                        label="Continuation row 8 withholding source category",
                        description="Select the withholding form group for Schedule 62-WH continuation sheet row 8.",
                        options={
                            "1099_loa_pwh_wa": "Form 1099, Form LOA, or Form PWH-WA (Part 1, line 15a)",
                            "w2g_2g_k1": "Form W-2G, 2G, or Massachusetts Schedule K-1 (Part 2, line 15b)",
                            "nrw": "Form NRW, Nonresident Real Estate Withholding (Part 3, line 15c)",
                        },
                    )
                elif row_tag == "row_9":
                    category = choice(
                        context,
                        "withholding_continuation_category_9",
                        label="Continuation row 9 withholding source category",
                        description="Select the withholding form group for Schedule 62-WH continuation sheet row 9.",
                        options={
                            "1099_loa_pwh_wa": "Form 1099, Form LOA, or Form PWH-WA (Part 1, line 15a)",
                            "w2g_2g_k1": "Form W-2G, 2G, or Massachusetts Schedule K-1 (Part 2, line 15b)",
                            "nrw": "Form NRW, Nonresident Real Estate Withholding (Part 3, line 15c)",
                        },
                    )
                elif row_tag == "row_10":
                    category = choice(
                        context,
                        "withholding_continuation_category_10",
                        label="Continuation row 10 withholding source category",
                        description="Select the withholding form group for Schedule 62-WH continuation sheet row 10.",
                        options={
                            "1099_loa_pwh_wa": "Form 1099, Form LOA, or Form PWH-WA (Part 1, line 15a)",
                            "w2g_2g_k1": "Form W-2G, 2G, or Massachusetts Schedule K-1 (Part 2, line 15b)",
                            "nrw": "Form NRW, Nonresident Real Estate Withholding (Part 3, line 15c)",
                        },
                    )
                elif row_tag == "row_11":
                    category = choice(
                        context,
                        "withholding_continuation_category_11",
                        label="Continuation row 11 withholding source category",
                        description="Select the withholding form group for Schedule 62-WH continuation sheet row 11.",
                        options={
                            "1099_loa_pwh_wa": "Form 1099, Form LOA, or Form PWH-WA (Part 1, line 15a)",
                            "w2g_2g_k1": "Form W-2G, 2G, or Massachusetts Schedule K-1 (Part 2, line 15b)",
                            "nrw": "Form NRW, Nonresident Real Estate Withholding (Part 3, line 15c)",
                        },
                    )
                elif row_tag == "row_12":
                    category = choice(
                        context,
                        "withholding_continuation_category_12",
                        label="Continuation row 12 withholding source category",
                        description="Select the withholding form group for Schedule 62-WH continuation sheet row 12.",
                        options={
                            "1099_loa_pwh_wa": "Form 1099, Form LOA, or Form PWH-WA (Part 1, line 15a)",
                            "w2g_2g_k1": "Form W-2G, 2G, or Massachusetts Schedule K-1 (Part 2, line 15b)",
                            "nrw": "Form NRW, Nonresident Real Estate Withholding (Part 3, line 15c)",
                        },
                    )
                elif row_tag == "row_13":
                    category = choice(
                        context,
                        "withholding_continuation_category_13",
                        label="Continuation row 13 withholding source category",
                        description="Select the withholding form group for Schedule 62-WH continuation sheet row 13.",
                        options={
                            "1099_loa_pwh_wa": "Form 1099, Form LOA, or Form PWH-WA (Part 1, line 15a)",
                            "w2g_2g_k1": "Form W-2G, 2G, or Massachusetts Schedule K-1 (Part 2, line 15b)",
                            "nrw": "Form NRW, Nonresident Real Estate Withholding (Part 3, line 15c)",
                        },
                    )
                else:
                    category = choice(
                        context,
                        "withholding_continuation_category_14",
                        label="Continuation row 14 withholding source category",
                        description="Select the withholding form group for Schedule 62-WH continuation sheet row 14.",
                        options={
                            "1099_loa_pwh_wa": "Form 1099, Form LOA, or Form PWH-WA (Part 1, line 15a)",
                            "w2g_2g_k1": "Form W-2G, 2G, or Massachusetts Schedule K-1 (Part 2, line 15b)",
                            "nrw": "Form NRW, Nonresident Real Estate Withholding (Part 3, line 15c)",
                        },
                    )

            if category == "1099_loa_pwh_wa":
                total = total + amount

    return value(
        total,
        evidence=[
            embedded(
                "15a Total Massachusetts personal income tax withheld from Form(s) 1099, Form(s) LOA, or Form(s) PWH-WA."
            ),
            instruction(
                "ma.source_documents.2025_schedule_62_wh_instructions.section_0001",
                "Be sure to identify the source\n(1099 or PWH-WA) in the first column of page 2 entitled Massachusetts\nsource. Add the Massachusetts income tax withheld from Forms 1099 and\nPWH-WA and report the total on line 15a.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_62_wh.page_2.field_60",
    type="money",
    mode="calculated",
    provides="total_tax_withheld_continuation_w2g_k1",
)
def schedule_62_wh_continuation_total_w2g_k1(context):
    total = dollars(0)
    for row_tag in (
        "row_1",
        "row_2",
        "row_3",
        "row_4",
        "row_5",
        "row_6",
        "row_7",
        "row_8",
        "row_9",
        "row_10",
        "row_11",
        "row_12",
        "row_13",
        "row_14",
    ):
        if row_tag == "row_1":
            amount = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_6", type="money", blank="zero")
        elif row_tag == "row_2":
            amount = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_10", type="money", blank="zero")
        elif row_tag == "row_3":
            amount = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_14", type="money", blank="zero")
        elif row_tag == "row_4":
            amount = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_18", type="money", blank="zero")
        elif row_tag == "row_5":
            amount = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_22", type="money", blank="zero")
        elif row_tag == "row_6":
            amount = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_26", type="money", blank="zero")
        elif row_tag == "row_7":
            amount = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_30", type="money", blank="zero")
        elif row_tag == "row_8":
            amount = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_34", type="money", blank="zero")
        elif row_tag == "row_9":
            amount = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_38", type="money", blank="zero")
        elif row_tag == "row_10":
            amount = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_42", type="money", blank="zero")
        elif row_tag == "row_11":
            amount = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_46", type="money", blank="zero")
        elif row_tag == "row_12":
            amount = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_50", type="money", blank="zero")
        elif row_tag == "row_13":
            amount = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_54", type="money", blank="zero")
        else:
            amount = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_58", type="money", blank="zero")

        if amount != dollars(0):
            if row_tag == "row_1":
                src = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_3", type="text")
            elif row_tag == "row_2":
                src = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_7", type="text")
            elif row_tag == "row_3":
                src = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_11", type="text")
            elif row_tag == "row_4":
                src = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_15", type="text")
            elif row_tag == "row_5":
                src = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_19", type="text")
            elif row_tag == "row_6":
                src = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_23", type="text")
            elif row_tag == "row_7":
                src = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_27", type="text")
            elif row_tag == "row_8":
                src = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_31", type="text")
            elif row_tag == "row_9":
                src = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_35", type="text")
            elif row_tag == "row_10":
                src = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_39", type="text")
            elif row_tag == "row_11":
                src = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_43", type="text")
            elif row_tag == "row_12":
                src = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_47", type="text")
            elif row_tag == "row_13":
                src = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_51", type="text")
            else:
                src = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_55", type="text")

            category = None
            if src is not None:
                for token in (
                    "NRW",
                    "nrw",
                    "Nrw",
                    "nRW",
                    "NrW",
                    "nRw",
                    "NRw",
                    "nrW",
                    "N-R-W",
                    "n-r-w",
                    "N R W",
                    "n r w",
                    "N-RW",
                    "n-rw",
                    "NR-W",
                    "nr-w",
                    "N RW",
                    "n rw",
                    "NR W",
                    "nr w",
                    "REAL ESTATE",
                    "Real Estate",
                    "Real estate",
                    "real estate",
                    "REAL-ESTATE",
                    "Real-Estate",
                    "Real-estate",
                    "real-estate",
                    "REALESTATE",
                    "RealEstate",
                    "realestate",
                ):
                    if token in src:
                        category = "nrw"
                if category is None:
                    for token in (
                        "2G",
                        "2g",
                        "2-G",
                        "2-g",
                        "2 G",
                        "2 g",
                        "K-1",
                        "k-1",
                        "K1",
                        "k1",
                        "K 1",
                        "k 1",
                        "K - 1",
                        "k - 1",
                    ):
                        if token in src:
                            category = "w2g_2g_k1"
                if category is None:
                    for token in (
                        "1099",
                        "PWH",
                        "pwh",
                        "Pwh",
                        "pWH",
                        "PwH",
                        "pWh",
                        "PWh",
                        "pwH",
                        "P-W-H",
                        "p-w-h",
                        "P W H",
                        "p w h",
                        "LOA",
                        "loa",
                        "Loa",
                        "lOA",
                        "LoA",
                        "lOa",
                        "LOa",
                        "loA",
                        "L-O-A",
                        "l-o-a",
                        "L O A",
                        "l o a",
                    ):
                        if token in src:
                            category = "1099_loa_pwh_wa"

            if category is None:
                if row_tag == "row_1":
                    category = choice(
                        context,
                        "withholding_continuation_category_1",
                        label="Continuation row 1 withholding source category",
                        description="Select the withholding form group for Schedule 62-WH continuation sheet row 1.",
                        options={
                            "1099_loa_pwh_wa": "Form 1099, Form LOA, or Form PWH-WA (Part 1, line 15a)",
                            "w2g_2g_k1": "Form W-2G, 2G, or Massachusetts Schedule K-1 (Part 2, line 15b)",
                            "nrw": "Form NRW, Nonresident Real Estate Withholding (Part 3, line 15c)",
                        },
                    )
                elif row_tag == "row_2":
                    category = choice(
                        context,
                        "withholding_continuation_category_2",
                        label="Continuation row 2 withholding source category",
                        description="Select the withholding form group for Schedule 62-WH continuation sheet row 2.",
                        options={
                            "1099_loa_pwh_wa": "Form 1099, Form LOA, or Form PWH-WA (Part 1, line 15a)",
                            "w2g_2g_k1": "Form W-2G, 2G, or Massachusetts Schedule K-1 (Part 2, line 15b)",
                            "nrw": "Form NRW, Nonresident Real Estate Withholding (Part 3, line 15c)",
                        },
                    )
                elif row_tag == "row_3":
                    category = choice(
                        context,
                        "withholding_continuation_category_3",
                        label="Continuation row 3 withholding source category",
                        description="Select the withholding form group for Schedule 62-WH continuation sheet row 3.",
                        options={
                            "1099_loa_pwh_wa": "Form 1099, Form LOA, or Form PWH-WA (Part 1, line 15a)",
                            "w2g_2g_k1": "Form W-2G, 2G, or Massachusetts Schedule K-1 (Part 2, line 15b)",
                            "nrw": "Form NRW, Nonresident Real Estate Withholding (Part 3, line 15c)",
                        },
                    )
                elif row_tag == "row_4":
                    category = choice(
                        context,
                        "withholding_continuation_category_4",
                        label="Continuation row 4 withholding source category",
                        description="Select the withholding form group for Schedule 62-WH continuation sheet row 4.",
                        options={
                            "1099_loa_pwh_wa": "Form 1099, Form LOA, or Form PWH-WA (Part 1, line 15a)",
                            "w2g_2g_k1": "Form W-2G, 2G, or Massachusetts Schedule K-1 (Part 2, line 15b)",
                            "nrw": "Form NRW, Nonresident Real Estate Withholding (Part 3, line 15c)",
                        },
                    )
                elif row_tag == "row_5":
                    category = choice(
                        context,
                        "withholding_continuation_category_5",
                        label="Continuation row 5 withholding source category",
                        description="Select the withholding form group for Schedule 62-WH continuation sheet row 5.",
                        options={
                            "1099_loa_pwh_wa": "Form 1099, Form LOA, or Form PWH-WA (Part 1, line 15a)",
                            "w2g_2g_k1": "Form W-2G, 2G, or Massachusetts Schedule K-1 (Part 2, line 15b)",
                            "nrw": "Form NRW, Nonresident Real Estate Withholding (Part 3, line 15c)",
                        },
                    )
                elif row_tag == "row_6":
                    category = choice(
                        context,
                        "withholding_continuation_category_6",
                        label="Continuation row 6 withholding source category",
                        description="Select the withholding form group for Schedule 62-WH continuation sheet row 6.",
                        options={
                            "1099_loa_pwh_wa": "Form 1099, Form LOA, or Form PWH-WA (Part 1, line 15a)",
                            "w2g_2g_k1": "Form W-2G, 2G, or Massachusetts Schedule K-1 (Part 2, line 15b)",
                            "nrw": "Form NRW, Nonresident Real Estate Withholding (Part 3, line 15c)",
                        },
                    )
                elif row_tag == "row_7":
                    category = choice(
                        context,
                        "withholding_continuation_category_7",
                        label="Continuation row 7 withholding source category",
                        description="Select the withholding form group for Schedule 62-WH continuation sheet row 7.",
                        options={
                            "1099_loa_pwh_wa": "Form 1099, Form LOA, or Form PWH-WA (Part 1, line 15a)",
                            "w2g_2g_k1": "Form W-2G, 2G, or Massachusetts Schedule K-1 (Part 2, line 15b)",
                            "nrw": "Form NRW, Nonresident Real Estate Withholding (Part 3, line 15c)",
                        },
                    )
                elif row_tag == "row_8":
                    category = choice(
                        context,
                        "withholding_continuation_category_8",
                        label="Continuation row 8 withholding source category",
                        description="Select the withholding form group for Schedule 62-WH continuation sheet row 8.",
                        options={
                            "1099_loa_pwh_wa": "Form 1099, Form LOA, or Form PWH-WA (Part 1, line 15a)",
                            "w2g_2g_k1": "Form W-2G, 2G, or Massachusetts Schedule K-1 (Part 2, line 15b)",
                            "nrw": "Form NRW, Nonresident Real Estate Withholding (Part 3, line 15c)",
                        },
                    )
                elif row_tag == "row_9":
                    category = choice(
                        context,
                        "withholding_continuation_category_9",
                        label="Continuation row 9 withholding source category",
                        description="Select the withholding form group for Schedule 62-WH continuation sheet row 9.",
                        options={
                            "1099_loa_pwh_wa": "Form 1099, Form LOA, or Form PWH-WA (Part 1, line 15a)",
                            "w2g_2g_k1": "Form W-2G, 2G, or Massachusetts Schedule K-1 (Part 2, line 15b)",
                            "nrw": "Form NRW, Nonresident Real Estate Withholding (Part 3, line 15c)",
                        },
                    )
                elif row_tag == "row_10":
                    category = choice(
                        context,
                        "withholding_continuation_category_10",
                        label="Continuation row 10 withholding source category",
                        description="Select the withholding form group for Schedule 62-WH continuation sheet row 10.",
                        options={
                            "1099_loa_pwh_wa": "Form 1099, Form LOA, or Form PWH-WA (Part 1, line 15a)",
                            "w2g_2g_k1": "Form W-2G, 2G, or Massachusetts Schedule K-1 (Part 2, line 15b)",
                            "nrw": "Form NRW, Nonresident Real Estate Withholding (Part 3, line 15c)",
                        },
                    )
                elif row_tag == "row_11":
                    category = choice(
                        context,
                        "withholding_continuation_category_11",
                        label="Continuation row 11 withholding source category",
                        description="Select the withholding form group for Schedule 62-WH continuation sheet row 11.",
                        options={
                            "1099_loa_pwh_wa": "Form 1099, Form LOA, or Form PWH-WA (Part 1, line 15a)",
                            "w2g_2g_k1": "Form W-2G, 2G, or Massachusetts Schedule K-1 (Part 2, line 15b)",
                            "nrw": "Form NRW, Nonresident Real Estate Withholding (Part 3, line 15c)",
                        },
                    )
                elif row_tag == "row_12":
                    category = choice(
                        context,
                        "withholding_continuation_category_12",
                        label="Continuation row 12 withholding source category",
                        description="Select the withholding form group for Schedule 62-WH continuation sheet row 12.",
                        options={
                            "1099_loa_pwh_wa": "Form 1099, Form LOA, or Form PWH-WA (Part 1, line 15a)",
                            "w2g_2g_k1": "Form W-2G, 2G, or Massachusetts Schedule K-1 (Part 2, line 15b)",
                            "nrw": "Form NRW, Nonresident Real Estate Withholding (Part 3, line 15c)",
                        },
                    )
                elif row_tag == "row_13":
                    category = choice(
                        context,
                        "withholding_continuation_category_13",
                        label="Continuation row 13 withholding source category",
                        description="Select the withholding form group for Schedule 62-WH continuation sheet row 13.",
                        options={
                            "1099_loa_pwh_wa": "Form 1099, Form LOA, or Form PWH-WA (Part 1, line 15a)",
                            "w2g_2g_k1": "Form W-2G, 2G, or Massachusetts Schedule K-1 (Part 2, line 15b)",
                            "nrw": "Form NRW, Nonresident Real Estate Withholding (Part 3, line 15c)",
                        },
                    )
                else:
                    category = choice(
                        context,
                        "withholding_continuation_category_14",
                        label="Continuation row 14 withholding source category",
                        description="Select the withholding form group for Schedule 62-WH continuation sheet row 14.",
                        options={
                            "1099_loa_pwh_wa": "Form 1099, Form LOA, or Form PWH-WA (Part 1, line 15a)",
                            "w2g_2g_k1": "Form W-2G, 2G, or Massachusetts Schedule K-1 (Part 2, line 15b)",
                            "nrw": "Form NRW, Nonresident Real Estate Withholding (Part 3, line 15c)",
                        },
                    )

            if category == "w2g_2g_k1":
                total = total + amount

    return value(
        total,
        evidence=[
            embedded(
                "15b Total Massachusetts personal income tax withheld from Form(s) W-2G, 2G, or Massachusetts Schedule K-1 (s)."
            ),
            instruction(
                "ma.source_documents.2025_schedule_62_wh_instructions.section_0002",
                "Be sure to identify the source (W-2G,\n2G, or Massachusetts K-1) in the first column of page 2 entitled Massachu-\nsetts source. Add the Massachusetts income tax withheld on these forms\nand report the total on line 15b.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_62_wh.page_2.field_61",
    type="money",
    mode="calculated",
    provides="total_tax_withheld_continuation_nrw",
)
def schedule_62_wh_continuation_total_nrw(context):
    total = dollars(0)
    for row_tag in (
        "row_1",
        "row_2",
        "row_3",
        "row_4",
        "row_5",
        "row_6",
        "row_7",
        "row_8",
        "row_9",
        "row_10",
        "row_11",
        "row_12",
        "row_13",
        "row_14",
    ):
        if row_tag == "row_1":
            amount = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_6", type="money", blank="zero")
        elif row_tag == "row_2":
            amount = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_10", type="money", blank="zero")
        elif row_tag == "row_3":
            amount = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_14", type="money", blank="zero")
        elif row_tag == "row_4":
            amount = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_18", type="money", blank="zero")
        elif row_tag == "row_5":
            amount = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_22", type="money", blank="zero")
        elif row_tag == "row_6":
            amount = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_26", type="money", blank="zero")
        elif row_tag == "row_7":
            amount = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_30", type="money", blank="zero")
        elif row_tag == "row_8":
            amount = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_34", type="money", blank="zero")
        elif row_tag == "row_9":
            amount = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_38", type="money", blank="zero")
        elif row_tag == "row_10":
            amount = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_42", type="money", blank="zero")
        elif row_tag == "row_11":
            amount = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_46", type="money", blank="zero")
        elif row_tag == "row_12":
            amount = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_50", type="money", blank="zero")
        elif row_tag == "row_13":
            amount = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_54", type="money", blank="zero")
        else:
            amount = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_58", type="money", blank="zero")

        if amount != dollars(0):
            if row_tag == "row_1":
                src = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_3", type="text")
            elif row_tag == "row_2":
                src = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_7", type="text")
            elif row_tag == "row_3":
                src = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_11", type="text")
            elif row_tag == "row_4":
                src = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_15", type="text")
            elif row_tag == "row_5":
                src = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_19", type="text")
            elif row_tag == "row_6":
                src = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_23", type="text")
            elif row_tag == "row_7":
                src = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_27", type="text")
            elif row_tag == "row_8":
                src = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_31", type="text")
            elif row_tag == "row_9":
                src = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_35", type="text")
            elif row_tag == "row_10":
                src = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_39", type="text")
            elif row_tag == "row_11":
                src = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_43", type="text")
            elif row_tag == "row_12":
                src = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_47", type="text")
            elif row_tag == "row_13":
                src = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_51", type="text")
            else:
                src = field(context, "ma.source_documents.2025_schedule_62_wh.page_2.field_55", type="text")

            category = None
            if src is not None:
                for token in (
                    "NRW",
                    "nrw",
                    "Nrw",
                    "nRW",
                    "NrW",
                    "nRw",
                    "NRw",
                    "nrW",
                    "N-R-W",
                    "n-r-w",
                    "N R W",
                    "n r w",
                    "N-RW",
                    "n-rw",
                    "NR-W",
                    "nr-w",
                    "N RW",
                    "n rw",
                    "NR W",
                    "nr w",
                    "REAL ESTATE",
                    "Real Estate",
                    "Real estate",
                    "real estate",
                    "REAL-ESTATE",
                    "Real-Estate",
                    "Real-estate",
                    "real-estate",
                    "REALESTATE",
                    "RealEstate",
                    "realestate",
                ):
                    if token in src:
                        category = "nrw"
                if category is None:
                    for token in (
                        "2G",
                        "2g",
                        "2-G",
                        "2-g",
                        "2 G",
                        "2 g",
                        "K-1",
                        "k-1",
                        "K1",
                        "k1",
                        "K 1",
                        "k 1",
                        "K - 1",
                        "k - 1",
                    ):
                        if token in src:
                            category = "w2g_2g_k1"
                if category is None:
                    for token in (
                        "1099",
                        "PWH",
                        "pwh",
                        "Pwh",
                        "pWH",
                        "PwH",
                        "pWh",
                        "PWh",
                        "pwH",
                        "P-W-H",
                        "p-w-h",
                        "P W H",
                        "p w h",
                        "LOA",
                        "loa",
                        "Loa",
                        "lOA",
                        "LoA",
                        "lOa",
                        "LOa",
                        "loA",
                        "L-O-A",
                        "l-o-a",
                        "L O A",
                        "l o a",
                    ):
                        if token in src:
                            category = "1099_loa_pwh_wa"

            if category is None:
                if row_tag == "row_1":
                    category = choice(
                        context,
                        "withholding_continuation_category_1",
                        label="Continuation row 1 withholding source category",
                        description="Select the withholding form group for Schedule 62-WH continuation sheet row 1.",
                        options={
                            "1099_loa_pwh_wa": "Form 1099, Form LOA, or Form PWH-WA (Part 1, line 15a)",
                            "w2g_2g_k1": "Form W-2G, 2G, or Massachusetts Schedule K-1 (Part 2, line 15b)",
                            "nrw": "Form NRW, Nonresident Real Estate Withholding (Part 3, line 15c)",
                        },
                    )
                elif row_tag == "row_2":
                    category = choice(
                        context,
                        "withholding_continuation_category_2",
                        label="Continuation row 2 withholding source category",
                        description="Select the withholding form group for Schedule 62-WH continuation sheet row 2.",
                        options={
                            "1099_loa_pwh_wa": "Form 1099, Form LOA, or Form PWH-WA (Part 1, line 15a)",
                            "w2g_2g_k1": "Form W-2G, 2G, or Massachusetts Schedule K-1 (Part 2, line 15b)",
                            "nrw": "Form NRW, Nonresident Real Estate Withholding (Part 3, line 15c)",
                        },
                    )
                elif row_tag == "row_3":
                    category = choice(
                        context,
                        "withholding_continuation_category_3",
                        label="Continuation row 3 withholding source category",
                        description="Select the withholding form group for Schedule 62-WH continuation sheet row 3.",
                        options={
                            "1099_loa_pwh_wa": "Form 1099, Form LOA, or Form PWH-WA (Part 1, line 15a)",
                            "w2g_2g_k1": "Form W-2G, 2G, or Massachusetts Schedule K-1 (Part 2, line 15b)",
                            "nrw": "Form NRW, Nonresident Real Estate Withholding (Part 3, line 15c)",
                        },
                    )
                elif row_tag == "row_4":
                    category = choice(
                        context,
                        "withholding_continuation_category_4",
                        label="Continuation row 4 withholding source category",
                        description="Select the withholding form group for Schedule 62-WH continuation sheet row 4.",
                        options={
                            "1099_loa_pwh_wa": "Form 1099, Form LOA, or Form PWH-WA (Part 1, line 15a)",
                            "w2g_2g_k1": "Form W-2G, 2G, or Massachusetts Schedule K-1 (Part 2, line 15b)",
                            "nrw": "Form NRW, Nonresident Real Estate Withholding (Part 3, line 15c)",
                        },
                    )
                elif row_tag == "row_5":
                    category = choice(
                        context,
                        "withholding_continuation_category_5",
                        label="Continuation row 5 withholding source category",
                        description="Select the withholding form group for Schedule 62-WH continuation sheet row 5.",
                        options={
                            "1099_loa_pwh_wa": "Form 1099, Form LOA, or Form PWH-WA (Part 1, line 15a)",
                            "w2g_2g_k1": "Form W-2G, 2G, or Massachusetts Schedule K-1 (Part 2, line 15b)",
                            "nrw": "Form NRW, Nonresident Real Estate Withholding (Part 3, line 15c)",
                        },
                    )
                elif row_tag == "row_6":
                    category = choice(
                        context,
                        "withholding_continuation_category_6",
                        label="Continuation row 6 withholding source category",
                        description="Select the withholding form group for Schedule 62-WH continuation sheet row 6.",
                        options={
                            "1099_loa_pwh_wa": "Form 1099, Form LOA, or Form PWH-WA (Part 1, line 15a)",
                            "w2g_2g_k1": "Form W-2G, 2G, or Massachusetts Schedule K-1 (Part 2, line 15b)",
                            "nrw": "Form NRW, Nonresident Real Estate Withholding (Part 3, line 15c)",
                        },
                    )
                elif row_tag == "row_7":
                    category = choice(
                        context,
                        "withholding_continuation_category_7",
                        label="Continuation row 7 withholding source category",
                        description="Select the withholding form group for Schedule 62-WH continuation sheet row 7.",
                        options={
                            "1099_loa_pwh_wa": "Form 1099, Form LOA, or Form PWH-WA (Part 1, line 15a)",
                            "w2g_2g_k1": "Form W-2G, 2G, or Massachusetts Schedule K-1 (Part 2, line 15b)",
                            "nrw": "Form NRW, Nonresident Real Estate Withholding (Part 3, line 15c)",
                        },
                    )
                elif row_tag == "row_8":
                    category = choice(
                        context,
                        "withholding_continuation_category_8",
                        label="Continuation row 8 withholding source category",
                        description="Select the withholding form group for Schedule 62-WH continuation sheet row 8.",
                        options={
                            "1099_loa_pwh_wa": "Form 1099, Form LOA, or Form PWH-WA (Part 1, line 15a)",
                            "w2g_2g_k1": "Form W-2G, 2G, or Massachusetts Schedule K-1 (Part 2, line 15b)",
                            "nrw": "Form NRW, Nonresident Real Estate Withholding (Part 3, line 15c)",
                        },
                    )
                elif row_tag == "row_9":
                    category = choice(
                        context,
                        "withholding_continuation_category_9",
                        label="Continuation row 9 withholding source category",
                        description="Select the withholding form group for Schedule 62-WH continuation sheet row 9.",
                        options={
                            "1099_loa_pwh_wa": "Form 1099, Form LOA, or Form PWH-WA (Part 1, line 15a)",
                            "w2g_2g_k1": "Form W-2G, 2G, or Massachusetts Schedule K-1 (Part 2, line 15b)",
                            "nrw": "Form NRW, Nonresident Real Estate Withholding (Part 3, line 15c)",
                        },
                    )
                elif row_tag == "row_10":
                    category = choice(
                        context,
                        "withholding_continuation_category_10",
                        label="Continuation row 10 withholding source category",
                        description="Select the withholding form group for Schedule 62-WH continuation sheet row 10.",
                        options={
                            "1099_loa_pwh_wa": "Form 1099, Form LOA, or Form PWH-WA (Part 1, line 15a)",
                            "w2g_2g_k1": "Form W-2G, 2G, or Massachusetts Schedule K-1 (Part 2, line 15b)",
                            "nrw": "Form NRW, Nonresident Real Estate Withholding (Part 3, line 15c)",
                        },
                    )
                elif row_tag == "row_11":
                    category = choice(
                        context,
                        "withholding_continuation_category_11",
                        label="Continuation row 11 withholding source category",
                        description="Select the withholding form group for Schedule 62-WH continuation sheet row 11.",
                        options={
                            "1099_loa_pwh_wa": "Form 1099, Form LOA, or Form PWH-WA (Part 1, line 15a)",
                            "w2g_2g_k1": "Form W-2G, 2G, or Massachusetts Schedule K-1 (Part 2, line 15b)",
                            "nrw": "Form NRW, Nonresident Real Estate Withholding (Part 3, line 15c)",
                        },
                    )
                elif row_tag == "row_12":
                    category = choice(
                        context,
                        "withholding_continuation_category_12",
                        label="Continuation row 12 withholding source category",
                        description="Select the withholding form group for Schedule 62-WH continuation sheet row 12.",
                        options={
                            "1099_loa_pwh_wa": "Form 1099, Form LOA, or Form PWH-WA (Part 1, line 15a)",
                            "w2g_2g_k1": "Form W-2G, 2G, or Massachusetts Schedule K-1 (Part 2, line 15b)",
                            "nrw": "Form NRW, Nonresident Real Estate Withholding (Part 3, line 15c)",
                        },
                    )
                elif row_tag == "row_13":
                    category = choice(
                        context,
                        "withholding_continuation_category_13",
                        label="Continuation row 13 withholding source category",
                        description="Select the withholding form group for Schedule 62-WH continuation sheet row 13.",
                        options={
                            "1099_loa_pwh_wa": "Form 1099, Form LOA, or Form PWH-WA (Part 1, line 15a)",
                            "w2g_2g_k1": "Form W-2G, 2G, or Massachusetts Schedule K-1 (Part 2, line 15b)",
                            "nrw": "Form NRW, Nonresident Real Estate Withholding (Part 3, line 15c)",
                        },
                    )
                else:
                    category = choice(
                        context,
                        "withholding_continuation_category_14",
                        label="Continuation row 14 withholding source category",
                        description="Select the withholding form group for Schedule 62-WH continuation sheet row 14.",
                        options={
                            "1099_loa_pwh_wa": "Form 1099, Form LOA, or Form PWH-WA (Part 1, line 15a)",
                            "w2g_2g_k1": "Form W-2G, 2G, or Massachusetts Schedule K-1 (Part 2, line 15b)",
                            "nrw": "Form NRW, Nonresident Real Estate Withholding (Part 3, line 15c)",
                        },
                    )

            if category == "nrw":
                total = total + amount

    return value(
        total,
        evidence=[
            embedded(
                "15c Total Massachusetts personal income tax withheld from Form NRW, Nonresident Real Estate Withholding."
            ),
            instruction(
                "ma.source_documents.2025_schedule_62_wh_instructions.section_0003",
                "Be sure to identify the source (NRW)\nin the first column of page 2 entitled Massachusetts source. Add the Mas-\nsachusetts income tax withheld on Form NRW and report the total on line\n15c.",
            ),
        ],
    )
