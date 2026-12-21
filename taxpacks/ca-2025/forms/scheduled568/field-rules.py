@field_rule(target="ca.source_documents.2025_568_d.page_1.field_1", type="text", mode="user_entry")
def schedule_d_568_llc_name(context):
    val = fact(context, "llc_name", type="text", label="Limited liability company name")
    return value(val, evidence=[embedded("Name as shown on return")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_2", type="text", mode="user_entry")
def schedule_d_568_ca_sos_file_number(context):
    val = fact(context, "ca_sos_file_number", type="text", label="California Secretary of State (SOS) file number")
    return value(val, evidence=[embedded("California Secretary of State (SOS) file number")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_3", type="text", mode="user_entry")
def schedule_d_568_fein(context):
    val = fact(context, "fein", type="text", label="FEIN")
    return value(val, evidence=[embedded("FEIN")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_4", type="text", mode="user_entry")
def schedule_d_568_part_1_prop_1_description(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.description.property_1",
        type="text",
        label="Part I Line 1 (a) Description of property Example: 100 shares 7% preferred of “Z” Co.",
    )
    return value(val, evidence=[embedded("Description of property")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_5", type="date", mode="user_entry")
def schedule_d_568_part_1_prop_1_date_acquired(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.date_acquired.property_1",
        type="date",
        label="Part I Line 1 (b) Date acquired (mm/dd/yyyy)",
    )
    return value(val, evidence=[embedded("Date acquired")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_6", type="date", mode="user_entry")
def schedule_d_568_part_1_prop_1_date_sold(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.date_sold.property_1",
        type="date",
        label="Part I Line 1 (c) Date sold (mm/dd/yyyy)",
    )
    return value(val, evidence=[embedded("Date sold")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_7", type="money", mode="user_entry")
def schedule_d_568_part_1_prop_1_sales_price(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.sales_price.property_1",
        type="money",
        label="Part I Line 1 (d) Sales price",
    )
    return value(val, evidence=[embedded("Sales price")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_8", type="money", mode="user_entry")
def schedule_d_568_part_1_prop_1_cost_or_basis(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.cost_or_basis.property_1",
        type="money",
        label="Part I Line 1 (e) Cost or other basis",
    )
    return value(val, evidence=[embedded("Cost or other basis")])

@field_rule(
    target="ca.source_documents.2025_568_d.page_1.field_9",
    type="money",
    mode="calculated",
    provides="short_term_capital_gain_loss.gain_or_loss_row_1",
)
def schedule_d_568_part_1_prop_1_gain_or_loss(context):
    col_d = field(context, "ca.source_documents.2025_568_d.page_1.field_7", type="money")
    col_e = field(context, "ca.source_documents.2025_568_d.page_1.field_8", type="money")
    evidence_source = embedded("col. (d) minus col. (e)")
    if col_d is None and col_e is None:
        return no_value(evidence=[evidence_source])
    sales_price = col_d if col_d is not None else dollars(0)
    cost_basis = col_e if col_e is not None else dollars(0)
    return value(sales_price - cost_basis, evidence=[evidence_source])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_10", type="text", mode="user_entry")
def schedule_d_568_part_1_prop_2_description(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.description.property_2",
        type="text",
        label="Part I Line 1 (a) Description of property Example: 100 shares 7% preferred of “Z” Co.",
    )
    return value(val, evidence=[embedded("Description of property")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_11", type="date", mode="user_entry")
def schedule_d_568_part_1_prop_2_date_acquired(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.date_acquired.property_2",
        type="date",
        label="Part I Line 1 (b) Date acquired (mm/dd/yyyy)",
    )
    return value(val, evidence=[embedded("Date acquired")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_12", type="date", mode="user_entry")
def schedule_d_568_part_1_prop_2_date_sold(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.date_sold.property_2",
        type="date",
        label="Part I Line 1 (c) Date sold (mm/dd/yyyy)",
    )
    return value(val, evidence=[embedded("Date sold")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_13", type="money", mode="user_entry")
def schedule_d_568_part_1_prop_2_sales_price(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.sales_price.property_2",
        type="money",
        label="Part I Line 1 (d) Sales price",
    )
    return value(val, evidence=[embedded("Sales price")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_14", type="money", mode="user_entry")
def schedule_d_568_part_1_prop_2_cost_or_basis(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.cost_or_basis.property_2",
        type="money",
        label="Part I Line 1 (e) Cost or other basis",
    )
    return value(val, evidence=[embedded("Cost or other basis")])

@field_rule(
    target="ca.source_documents.2025_568_d.page_1.field_15",
    type="money",
    mode="calculated",
    provides="short_term_capital_gain_loss.gain_or_loss_row_2",
)
def schedule_d_568_part_1_prop_2_gain_or_loss(context):
    col_d = field(context, "ca.source_documents.2025_568_d.page_1.field_13", type="money")
    col_e = field(context, "ca.source_documents.2025_568_d.page_1.field_14", type="money")
    evidence_source = embedded("col. (d) minus col. (e)")
    if col_d is None and col_e is None:
        return no_value(evidence=[evidence_source])
    sales_price = col_d if col_d is not None else dollars(0)
    cost_basis = col_e if col_e is not None else dollars(0)
    return value(sales_price - cost_basis, evidence=[evidence_source])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_16", type="text", mode="user_entry")
def schedule_d_568_part_1_prop_3_description(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.description.property_3",
        type="text",
        label="Part I Line 1 (a) Description of property Example: 100 shares 7% preferred of “Z” Co.",
    )
    return value(val, evidence=[embedded("Description of property")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_17", type="date", mode="user_entry")
def schedule_d_568_part_1_prop_3_date_acquired(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.date_acquired.property_3",
        type="date",
        label="Part I Line 1 (b) Date acquired (mm/dd/yyyy)",
    )
    return value(val, evidence=[embedded("Date acquired")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_18", type="date", mode="user_entry")
def schedule_d_568_part_1_prop_3_date_sold(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.date_sold.property_3",
        type="date",
        label="Part I Line 1 (c) Date sold (mm/dd/yyyy)",
    )
    return value(val, evidence=[embedded("Date sold")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_19", type="money", mode="user_entry")
def schedule_d_568_part_1_prop_3_sales_price(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.sales_price.property_3",
        type="money",
        label="Part I Line 1 (d) Sales price",
    )
    return value(val, evidence=[embedded("Sales price")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_20", type="money", mode="user_entry")
def schedule_d_568_part_1_prop_3_cost_or_basis(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.cost_or_basis.property_3",
        type="money",
        label="Part I Line 1 (e) Cost or other basis",
    )
    return value(val, evidence=[embedded("Cost or other basis")])

@field_rule(
    target="ca.source_documents.2025_568_d.page_1.field_21",
    type="money",
    mode="calculated",
    provides="short_term_capital_gain_loss.gain_or_loss_row_3",
)
def schedule_d_568_part_1_prop_3_gain_or_loss(context):
    col_d = field(context, "ca.source_documents.2025_568_d.page_1.field_19", type="money")
    col_e = field(context, "ca.source_documents.2025_568_d.page_1.field_20", type="money")
    evidence_source = embedded("col. (d) minus col. (e)")
    if col_d is None and col_e is None:
        return no_value(evidence=[evidence_source])
    sales_price = col_d if col_d is not None else dollars(0)
    cost_basis = col_e if col_e is not None else dollars(0)
    return value(sales_price - cost_basis, evidence=[evidence_source])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_22", type="text", mode="user_entry")
def schedule_d_568_part_1_prop_4_description(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.description.property_4",
        type="text",
        label="Part I Line 1 (a) Description of property Example: 100 shares 7% preferred of “Z” Co.",
    )
    return value(val, evidence=[embedded("Description of property")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_23", type="date", mode="user_entry")
def schedule_d_568_part_1_prop_4_date_acquired(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.date_acquired.property_4",
        type="date",
        label="Part I Line 1 (b) Date acquired (mm/dd/yyyy)",
    )
    return value(val, evidence=[embedded("Date acquired")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_24", type="date", mode="user_entry")
def schedule_d_568_part_1_prop_4_date_sold(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.date_sold.property_4",
        type="date",
        label="Part I Line 1 (c) Date sold (mm/dd/yyyy)",
    )
    return value(val, evidence=[embedded("Date sold")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_25", type="money", mode="user_entry")
def schedule_d_568_part_1_prop_4_sales_price(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.sales_price.property_4",
        type="money",
        label="Part I Line 1 (d) Sales price",
    )
    return value(val, evidence=[embedded("Sales price")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_26", type="money", mode="user_entry")
def schedule_d_568_part_1_prop_4_cost_or_basis(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.cost_or_basis.property_4",
        type="money",
        label="Part I Line 1 (e) Cost or other basis",
    )
    return value(val, evidence=[embedded("Cost or other basis")])

@field_rule(
    target="ca.source_documents.2025_568_d.page_1.field_27",
    type="money",
    mode="calculated",
    provides="short_term_capital_gain_loss.gain_or_loss_row_4",
)
def schedule_d_568_part_1_prop_4_gain_or_loss(context):
    col_d = field(context, "ca.source_documents.2025_568_d.page_1.field_25", type="money")
    col_e = field(context, "ca.source_documents.2025_568_d.page_1.field_26", type="money")
    evidence_source = embedded("col. (d) minus col. (e)")
    if col_d is None and col_e is None:
        return no_value(evidence=[evidence_source])
    sales_price = col_d if col_d is not None else dollars(0)
    cost_basis = col_e if col_e is not None else dollars(0)
    return value(sales_price - cost_basis, evidence=[evidence_source])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_28", type="text", mode="user_entry")
def schedule_d_568_part_1_prop_5_description(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.description.property_5",
        type="text",
        label="Part I Line 1 (a) Description of property Example: 100 shares 7% preferred of “Z” Co.",
    )
    return value(val, evidence=[embedded("Description of property")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_29", type="date", mode="user_entry")
def schedule_d_568_part_1_prop_5_date_acquired(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.date_acquired.property_5",
        type="date",
        label="Part I Line 1 (b) Date acquired (mm/dd/yyyy)",
    )
    return value(val, evidence=[embedded("Date acquired")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_30", type="date", mode="user_entry")
def schedule_d_568_part_1_prop_5_date_sold(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.date_sold.property_5",
        type="date",
        label="Part I Line 1 (c) Date sold (mm/dd/yyyy)",
    )
    return value(val, evidence=[embedded("Date sold")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_31", type="money", mode="user_entry")
def schedule_d_568_part_1_prop_5_sales_price(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.sales_price.property_5",
        type="money",
        label="Part I Line 1 (d) Sales price",
    )
    return value(val, evidence=[embedded("Sales price")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_32", type="money", mode="user_entry")
def schedule_d_568_part_1_prop_5_cost_or_basis(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.cost_or_basis.property_5",
        type="money",
        label="Part I Line 1 (e) Cost or other basis",
    )
    return value(val, evidence=[embedded("Cost or other basis")])

@field_rule(
    target="ca.source_documents.2025_568_d.page_1.field_33",
    type="money",
    mode="calculated",
    provides="short_term_capital_gain_loss.gain_or_loss_row_5",
)
def schedule_d_568_part_1_prop_5_gain_or_loss(context):
    col_d = field(context, "ca.source_documents.2025_568_d.page_1.field_31", type="money")
    col_e = field(context, "ca.source_documents.2025_568_d.page_1.field_32", type="money")
    evidence_source = embedded("col. (d) minus col. (e)")
    if col_d is None and col_e is None:
        return no_value(evidence=[evidence_source])
    sales_price = col_d if col_d is not None else dollars(0)
    cost_basis = col_e if col_e is not None else dollars(0)
    return value(sales_price - cost_basis, evidence=[evidence_source])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_34", type="text", mode="user_entry")
def schedule_d_568_part_1_prop_6_description(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.description.property_6",
        type="text",
        label="Part I Line 1 (a) Description of property Example: 100 shares 7% preferred of “Z” Co.",
    )
    return value(val, evidence=[embedded("Description of property")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_35", type="date", mode="user_entry")
def schedule_d_568_part_1_prop_6_date_acquired(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.date_acquired.property_6",
        type="date",
        label="Part I Line 1 (b) Date acquired (mm/dd/yyyy)",
    )
    return value(val, evidence=[embedded("Date acquired")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_36", type="date", mode="user_entry")
def schedule_d_568_part_1_prop_6_date_sold(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.date_sold.property_6",
        type="date",
        label="Part I Line 1 (c) Date sold (mm/dd/yyyy)",
    )
    return value(val, evidence=[embedded("Date sold")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_37", type="money", mode="user_entry")
def schedule_d_568_part_1_prop_6_sales_price(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.sales_price.property_6",
        type="money",
        label="Part I Line 1 (d) Sales price",
    )
    return value(val, evidence=[embedded("Sales price")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_38", type="money", mode="user_entry")
def schedule_d_568_part_1_prop_6_cost_or_basis(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.cost_or_basis.property_6",
        type="money",
        label="Part I Line 1 (e) Cost or other basis",
    )
    return value(val, evidence=[embedded("Cost or other basis")])

@field_rule(
    target="ca.source_documents.2025_568_d.page_1.field_39",
    type="money",
    mode="calculated",
    provides="short_term_capital_gain_loss.gain_or_loss_row_6",
)
def schedule_d_568_part_1_prop_6_gain_or_loss(context):
    col_d = field(context, "ca.source_documents.2025_568_d.page_1.field_37", type="money")
    col_e = field(context, "ca.source_documents.2025_568_d.page_1.field_38", type="money")
    evidence_source = embedded("col. (d) minus col. (e)")
    if col_d is None and col_e is None:
        return no_value(evidence=[evidence_source])
    sales_price = col_d if col_d is not None else dollars(0)
    cost_basis = col_e if col_e is not None else dollars(0)
    return value(sales_price - cost_basis, evidence=[evidence_source])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_40", type="text", mode="user_entry")
def schedule_d_568_part_1_prop_7_description(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.description.property_7",
        type="text",
        label="Part I Line 1 (a) Description of property Example: 100 shares 7% preferred of “Z” Co.",
    )
    return value(val, evidence=[embedded("Description of property")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_41", type="date", mode="user_entry")
def schedule_d_568_part_1_prop_7_date_acquired(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.date_acquired.property_7",
        type="date",
        label="Part I Line 1 (b) Date acquired (mm/dd/yyyy)",
    )
    return value(val, evidence=[embedded("Date acquired")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_42", type="date", mode="user_entry")
def schedule_d_568_part_1_prop_7_date_sold(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.date_sold.property_7",
        type="date",
        label="Part I Line 1 (c) Date sold (mm/dd/yyyy)",
    )
    return value(val, evidence=[embedded("Date sold")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_43", type="money", mode="user_entry")
def schedule_d_568_part_1_prop_7_sales_price(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.sales_price.property_7",
        type="money",
        label="Part I Line 1 (d) Sales price",
    )
    return value(val, evidence=[embedded("Sales price")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_44", type="money", mode="user_entry")
def schedule_d_568_part_1_prop_7_cost_or_basis(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.cost_or_basis.property_7",
        type="money",
        label="Part I Line 1 (e) Cost or other basis",
    )
    return value(val, evidence=[embedded("Cost or other basis")])

@field_rule(
    target="ca.source_documents.2025_568_d.page_1.field_45",
    type="money",
    mode="calculated",
    provides="short_term_capital_gain_loss.gain_or_loss_row_7",
)
def schedule_d_568_part_1_prop_7_gain_or_loss(context):
    col_d = field(context, "ca.source_documents.2025_568_d.page_1.field_43", type="money")
    col_e = field(context, "ca.source_documents.2025_568_d.page_1.field_44", type="money")
    evidence_source = embedded("col. (d) minus col. (e)")
    if col_d is None and col_e is None:
        return no_value(evidence=[evidence_source])
    sales_price = col_d if col_d is not None else dollars(0)
    cost_basis = col_e if col_e is not None else dollars(0)
    return value(sales_price - cost_basis, evidence=[evidence_source])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_46", type="text", mode="user_entry")
def schedule_d_568_part_1_prop_8_description(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.description.property_8",
        type="text",
        label="Part I Line 1 (a) Description of property Example: 100 shares 7% preferred of “Z” Co.",
    )
    return value(val, evidence=[embedded("Description of property")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_47", type="date", mode="user_entry")
def schedule_d_568_part_1_prop_8_date_acquired(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.date_acquired.property_8",
        type="date",
        label="Part I Line 1 (b) Date acquired (mm/dd/yyyy)",
    )
    return value(val, evidence=[embedded("Date acquired")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_48", type="date", mode="user_entry")
def schedule_d_568_part_1_prop_8_date_sold(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.date_sold.property_8",
        type="date",
        label="Part I Line 1 (c) Date sold (mm/dd/yyyy)",
    )
    return value(val, evidence=[embedded("Date sold")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_49", type="money", mode="user_entry")
def schedule_d_568_part_1_prop_8_sales_price(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.sales_price.property_8",
        type="money",
        label="Part I Line 1 (d) Sales price",
    )
    return value(val, evidence=[embedded("Sales price")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_50", type="money", mode="user_entry")
def schedule_d_568_part_1_prop_8_cost_or_basis(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.cost_or_basis.property_8",
        type="money",
        label="Part I Line 1 (e) Cost or other basis",
    )
    return value(val, evidence=[embedded("Cost or other basis")])

@field_rule(
    target="ca.source_documents.2025_568_d.page_1.field_51",
    type="money",
    mode="calculated",
    provides="short_term_capital_gain_loss.gain_or_loss_row_8",
)
def schedule_d_568_part_1_prop_8_gain_or_loss(context):
    col_d = field(context, "ca.source_documents.2025_568_d.page_1.field_49", type="money")
    col_e = field(context, "ca.source_documents.2025_568_d.page_1.field_50", type="money")
    evidence_source = embedded("col. (d) minus col. (e)")
    if col_d is None and col_e is None:
        return no_value(evidence=[evidence_source])
    sales_price = col_d if col_d is not None else dollars(0)
    cost_basis = col_e if col_e is not None else dollars(0)
    return value(sales_price - cost_basis, evidence=[evidence_source])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_52", type="text", mode="user_entry")
def schedule_d_568_part_1_prop_9_description(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.description.property_9",
        type="text",
        label="Part I Line 1 (a) Description of property Example: 100 shares 7% preferred of “Z” Co.",
    )
    return value(val, evidence=[embedded("Description of property")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_53", type="date", mode="user_entry")
def schedule_d_568_part_1_prop_9_date_acquired(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.date_acquired.property_9",
        type="date",
        label="Part I Line 1 (b) Date acquired (mm/dd/yyyy)",
    )
    return value(val, evidence=[embedded("Date acquired")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_54", type="date", mode="user_entry")
def schedule_d_568_part_1_prop_9_date_sold(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.date_sold.property_9",
        type="date",
        label="Part I Line 1 (c) Date sold (mm/dd/yyyy)",
    )
    return value(val, evidence=[embedded("Date sold")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_55", type="money", mode="user_entry")
def schedule_d_568_part_1_prop_9_sales_price(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.sales_price.property_9",
        type="money",
        label="Part I Line 1 (d) Sales price",
    )
    return value(val, evidence=[embedded("Sales price")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_56", type="money", mode="user_entry")
def schedule_d_568_part_1_prop_9_cost_or_basis(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.cost_or_basis.property_9",
        type="money",
        label="Part I Line 1 (e) Cost or other basis",
    )
    return value(val, evidence=[embedded("Cost or other basis")])

@field_rule(
    target="ca.source_documents.2025_568_d.page_1.field_57",
    type="money",
    mode="calculated",
    provides="short_term_capital_gain_loss.gain_or_loss_row_9",
)
def schedule_d_568_part_1_prop_9_gain_or_loss(context):
    col_d = field(context, "ca.source_documents.2025_568_d.page_1.field_55", type="money")
    col_e = field(context, "ca.source_documents.2025_568_d.page_1.field_56", type="money")
    evidence_source = embedded("col. (d) minus col. (e)")
    if col_d is None and col_e is None:
        return no_value(evidence=[evidence_source])
    sales_price = col_d if col_d is not None else dollars(0)
    cost_basis = col_e if col_e is not None else dollars(0)
    return value(sales_price - cost_basis, evidence=[evidence_source])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_58", type="text", mode="user_entry")
def schedule_d_568_part_1_prop_10_description(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.description.property_10",
        type="text",
        label="Part I Line 1 (a) Description of property Example: 100 shares 7% preferred of “Z” Co.",
    )
    return value(val, evidence=[embedded("Description of property")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_59", type="date", mode="user_entry")
def schedule_d_568_part_1_prop_10_date_acquired(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.date_acquired.property_10",
        type="date",
        label="Part I Line 1 (b) Date acquired (mm/dd/yyyy)",
    )
    return value(val, evidence=[embedded("Date acquired")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_60", type="date", mode="user_entry")
def schedule_d_568_part_1_prop_10_date_sold(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.date_sold.property_10",
        type="date",
        label="Part I Line 1 (c) Date sold (mm/dd/yyyy)",
    )
    return value(val, evidence=[embedded("Date sold")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_61", type="money", mode="user_entry")
def schedule_d_568_part_1_prop_10_sales_price(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.sales_price.property_10",
        type="money",
        label="Part I Line 1 (d) Sales price",
    )
    return value(val, evidence=[embedded("Sales price")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_62", type="money", mode="user_entry")
def schedule_d_568_part_1_prop_10_cost_or_basis(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.cost_or_basis.property_10",
        type="money",
        label="Part I Line 1 (e) Cost or other basis",
    )
    return value(val, evidence=[embedded("Cost or other basis")])

@field_rule(
    target="ca.source_documents.2025_568_d.page_1.field_63",
    type="money",
    mode="calculated",
    provides="short_term_capital_gain_loss.gain_or_loss_row_10",
)
def schedule_d_568_part_1_prop_10_gain_or_loss(context):
    col_d = field(context, "ca.source_documents.2025_568_d.page_1.field_61", type="money")
    col_e = field(context, "ca.source_documents.2025_568_d.page_1.field_62", type="money")
    evidence_source = embedded("col. (d) minus col. (e)")
    if col_d is None and col_e is None:
        return no_value(evidence=[evidence_source])
    sales_price = col_d if col_d is not None else dollars(0)
    cost_basis = col_e if col_e is not None else dollars(0)
    return value(sales_price - cost_basis, evidence=[evidence_source])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_64", type="text", mode="user_entry")
def schedule_d_568_part_1_prop_11_description(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.description.property_11",
        type="text",
        label="Part I Line 1 (a) Description of property Example: 100 shares 7% preferred of “Z” Co.",
    )
    return value(val, evidence=[embedded("Description of property")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_65", type="date", mode="user_entry")
def schedule_d_568_part_1_prop_11_date_acquired(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.date_acquired.property_11",
        type="date",
        label="Part I Line 1 (b) Date acquired (mm/dd/yyyy)",
    )
    return value(val, evidence=[embedded("Date acquired")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_66", type="date", mode="user_entry")
def schedule_d_568_part_1_prop_11_date_sold(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.date_sold.property_11",
        type="date",
        label="Part I Line 1 (c) Date sold (mm/dd/yyyy)",
    )
    return value(val, evidence=[embedded("Date sold")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_67", type="money", mode="user_entry")
def schedule_d_568_part_1_prop_11_sales_price(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.sales_price.property_11",
        type="money",
        label="Part I Line 1 (d) Sales price",
    )
    return value(val, evidence=[embedded("Sales price")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_68", type="money", mode="user_entry")
def schedule_d_568_part_1_prop_11_cost_or_basis(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.cost_or_basis.property_11",
        type="money",
        label="Part I Line 1 (e) Cost or other basis",
    )
    return value(val, evidence=[embedded("Cost or other basis")])

@field_rule(
    target="ca.source_documents.2025_568_d.page_1.field_69",
    type="money",
    mode="calculated",
    provides="short_term_capital_gain_loss.gain_or_loss_row_11",
)
def schedule_d_568_part_1_prop_11_gain_or_loss(context):
    col_d = field(context, "ca.source_documents.2025_568_d.page_1.field_67", type="money")
    col_e = field(context, "ca.source_documents.2025_568_d.page_1.field_68", type="money")
    evidence_source = embedded("col. (d) minus col. (e)")
    if col_d is None and col_e is None:
        return no_value(evidence=[evidence_source])
    sales_price = col_d if col_d is not None else dollars(0)
    cost_basis = col_e if col_e is not None else dollars(0)
    return value(sales_price - cost_basis, evidence=[evidence_source])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_70", type="text", mode="user_entry")
def schedule_d_568_part_1_prop_12_description(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.description.property_12",
        type="text",
        label="Part I Line 1 (a) Description of property Example: 100 shares 7% preferred of “Z” Co.",
    )
    return value(val, evidence=[embedded("Description of property")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_71", type="date", mode="user_entry")
def schedule_d_568_part_1_prop_12_date_acquired(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.date_acquired.property_12",
        type="date",
        label="Part I Line 1 (b) Date acquired (mm/dd/yyyy)",
    )
    return value(val, evidence=[embedded("Date acquired")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_72", type="date", mode="user_entry")
def schedule_d_568_part_1_prop_12_date_sold(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.date_sold.property_12",
        type="date",
        label="Part I Line 1 (c) Date sold (mm/dd/yyyy)",
    )
    return value(val, evidence=[embedded("Date sold")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_73", type="money", mode="user_entry")
def schedule_d_568_part_1_prop_12_sales_price(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.sales_price.property_12",
        type="money",
        label="Part I Line 1 (d) Sales price",
    )
    return value(val, evidence=[embedded("Sales price")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_74", type="money", mode="user_entry")
def schedule_d_568_part_1_prop_12_cost_or_basis(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.cost_or_basis.property_12",
        type="money",
        label="Part I Line 1 (e) Cost or other basis",
    )
    return value(val, evidence=[embedded("Cost or other basis")])

@field_rule(
    target="ca.source_documents.2025_568_d.page_1.field_75",
    type="money",
    mode="calculated",
    provides="short_term_capital_gain_loss.gain_or_loss_row_12",
)
def schedule_d_568_part_1_prop_12_gain_or_loss(context):
    col_d = field(context, "ca.source_documents.2025_568_d.page_1.field_73", type="money")
    col_e = field(context, "ca.source_documents.2025_568_d.page_1.field_74", type="money")
    evidence_source = embedded("col. (d) minus col. (e)")
    if col_d is None and col_e is None:
        return no_value(evidence=[evidence_source])
    sales_price = col_d if col_d is not None else dollars(0)
    cost_basis = col_e if col_e is not None else dollars(0)
    return value(sales_price - cost_basis, evidence=[evidence_source])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_76", type="text", mode="user_entry")
def schedule_d_568_part_1_prop_13_description(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.description.property_13",
        type="text",
        label="Part I Line 1 (a) Description of property Example: 100 shares 7% preferred of “Z” Co.",
    )
    return value(val, evidence=[embedded("Description of property")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_77", type="date", mode="user_entry")
def schedule_d_568_part_1_prop_13_date_acquired(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.date_acquired.property_13",
        type="date",
        label="Part I Line 1 (b) Date acquired (mm/dd/yyyy)",
    )
    return value(val, evidence=[embedded("Date acquired")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_78", type="date", mode="user_entry")
def schedule_d_568_part_1_prop_13_date_sold(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.date_sold.property_13",
        type="date",
        label="Part I Line 1 (c) Date sold (mm/dd/yyyy)",
    )
    return value(val, evidence=[embedded("Date sold")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_79", type="money", mode="user_entry")
def schedule_d_568_part_1_prop_13_sales_price(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.sales_price.property_13",
        type="money",
        label="Part I Line 1 (d) Sales price",
    )
    return value(val, evidence=[embedded("Sales price")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_80", type="money", mode="user_entry")
def schedule_d_568_part_1_prop_13_cost_or_basis(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.cost_or_basis.property_13",
        type="money",
        label="Part I Line 1 (e) Cost or other basis",
    )
    return value(val, evidence=[embedded("Cost or other basis")])

@field_rule(
    target="ca.source_documents.2025_568_d.page_1.field_81",
    type="money",
    mode="calculated",
    provides="short_term_capital_gain_loss.gain_or_loss_row_13",
)
def schedule_d_568_part_1_prop_13_gain_or_loss(context):
    col_d = field(context, "ca.source_documents.2025_568_d.page_1.field_79", type="money")
    col_e = field(context, "ca.source_documents.2025_568_d.page_1.field_80", type="money")
    evidence_source = embedded("col. (d) minus col. (e)")
    if col_d is None and col_e is None:
        return no_value(evidence=[evidence_source])
    sales_price = col_d if col_d is not None else dollars(0)
    cost_basis = col_e if col_e is not None else dollars(0)
    return value(sales_price - cost_basis, evidence=[evidence_source])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_82", type="text", mode="user_entry")
def schedule_d_568_part_1_prop_14_description(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.description.property_14",
        type="text",
        label="Part I Line 1 (a) Description of property Example: 100 shares 7% preferred of “Z” Co.",
    )
    return value(val, evidence=[embedded("Description of property")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_83", type="date", mode="user_entry")
def schedule_d_568_part_1_prop_14_date_acquired(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.date_acquired.property_14",
        type="date",
        label="Part I Line 1 (b) Date acquired (mm/dd/yyyy)",
    )
    return value(val, evidence=[embedded("Date acquired")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_84", type="date", mode="user_entry")
def schedule_d_568_part_1_prop_14_date_sold(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.date_sold.property_14",
        type="date",
        label="Part I Line 1 (c) Date sold (mm/dd/yyyy)",
    )
    return value(val, evidence=[embedded("Date sold")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_85", type="money", mode="user_entry")
def schedule_d_568_part_1_prop_14_sales_price(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.sales_price.property_14",
        type="money",
        label="Part I Line 1 (d) Sales price",
    )
    return value(val, evidence=[embedded("Sales price")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_86", type="money", mode="user_entry")
def schedule_d_568_part_1_prop_14_cost_or_basis(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.cost_or_basis.property_14",
        type="money",
        label="Part I Line 1 (e) Cost or other basis",
    )
    return value(val, evidence=[embedded("Cost or other basis")])

@field_rule(
    target="ca.source_documents.2025_568_d.page_1.field_87",
    type="money",
    mode="calculated",
    provides="short_term_capital_gain_loss.gain_or_loss_row_14",
)
def schedule_d_568_part_1_prop_14_gain_or_loss(context):
    col_d = field(context, "ca.source_documents.2025_568_d.page_1.field_85", type="money")
    col_e = field(context, "ca.source_documents.2025_568_d.page_1.field_86", type="money")
    evidence_source = embedded("col. (d) minus col. (e)")
    if col_d is None and col_e is None:
        return no_value(evidence=[evidence_source])
    sales_price = col_d if col_d is not None else dollars(0)
    cost_basis = col_e if col_e is not None else dollars(0)
    return value(sales_price - cost_basis, evidence=[evidence_source])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_88", type="text", mode="user_entry")
def schedule_d_568_part_1_prop_15_description(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.description.property_15",
        type="text",
        label="Part I Line 1 (a) Description of property Example: 100 shares 7% preferred of “Z” Co.",
    )
    return value(val, evidence=[embedded("Description of property")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_89", type="date", mode="user_entry")
def schedule_d_568_part_1_prop_15_date_acquired(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.date_acquired.property_15",
        type="date",
        label="Part I Line 1 (b) Date acquired (mm/dd/yyyy)",
    )
    return value(val, evidence=[embedded("Date acquired")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_90", type="date", mode="user_entry")
def schedule_d_568_part_1_prop_15_date_sold(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.date_sold.property_15",
        type="date",
        label="Part I Line 1 (c) Date sold (mm/dd/yyyy)",
    )
    return value(val, evidence=[embedded("Date sold")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_91", type="money", mode="user_entry")
def schedule_d_568_part_1_prop_15_sales_price(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.sales_price.property_15",
        type="money",
        label="Part I Line 1 (d) Sales price",
    )
    return value(val, evidence=[embedded("Sales price")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_92", type="money", mode="user_entry")
def schedule_d_568_part_1_prop_15_cost_or_basis(context):
    val = fact(
        context,
        "short_term_capital_gain_loss.cost_or_basis.property_15",
        type="money",
        label="Part I Line 1 (e) Cost or other basis",
    )
    return value(val, evidence=[embedded("Cost or other basis")])

@field_rule(
    target="ca.source_documents.2025_568_d.page_1.field_93",
    type="money",
    mode="calculated",
    provides="short_term_capital_gain_loss.gain_or_loss_row_15",
)
def schedule_d_568_part_1_prop_15_gain_or_loss(context):
    col_d = field(context, "ca.source_documents.2025_568_d.page_1.field_91", type="money")
    col_e = field(context, "ca.source_documents.2025_568_d.page_1.field_92", type="money")
    evidence_source = embedded("col. (d) minus col. (e)")
    if col_d is None and col_e is None:
        return no_value(evidence=[evidence_source])
    sales_price = col_d if col_d is not None else dollars(0)
    cost_basis = col_e if col_e is not None else dollars(0)
    return value(sales_price - cost_basis, evidence=[evidence_source])

@field_rule(
    target="ca.source_documents.2025_568_d.page_1.field_94",
    type="money",
    mode="calculated",
    provides="short_term_capital_gain_loss_line_1_total",
)
def schedule_d_568_part_1_line_1_total(context):
    row_1 = field(context, "ca.source_documents.2025_568_d.page_1.field_9", type="money")
    row_2 = field(context, "ca.source_documents.2025_568_d.page_1.field_15", type="money")
    row_3 = field(context, "ca.source_documents.2025_568_d.page_1.field_21", type="money")
    row_4 = field(context, "ca.source_documents.2025_568_d.page_1.field_27", type="money")
    row_5 = field(context, "ca.source_documents.2025_568_d.page_1.field_33", type="money")
    row_6 = field(context, "ca.source_documents.2025_568_d.page_1.field_39", type="money")
    row_7 = field(context, "ca.source_documents.2025_568_d.page_1.field_45", type="money")
    row_8 = field(context, "ca.source_documents.2025_568_d.page_1.field_51", type="money")
    row_9 = field(context, "ca.source_documents.2025_568_d.page_1.field_57", type="money")
    row_10 = field(context, "ca.source_documents.2025_568_d.page_1.field_63", type="money")
    row_11 = field(context, "ca.source_documents.2025_568_d.page_1.field_69", type="money")
    row_12 = field(context, "ca.source_documents.2025_568_d.page_1.field_75", type="money")
    row_13 = field(context, "ca.source_documents.2025_568_d.page_1.field_81", type="money")
    row_14 = field(context, "ca.source_documents.2025_568_d.page_1.field_87", type="money")
    row_15 = field(context, "ca.source_documents.2025_568_d.page_1.field_93", type="money")
    source = embedded("1 Enter line 1, column (f) totals here")
    has_any = False
    total = dollars(0)
    for row in (
        row_1,
        row_2,
        row_3,
        row_4,
        row_5,
        row_6,
        row_7,
        row_8,
        row_9,
        row_10,
        row_11,
        row_12,
        row_13,
        row_14,
        row_15,
    ):
        if row is not None:
            has_any = True
            total = total + row
    if not has_any:
        return no_value(evidence=[source])
    return value(total, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_568_d.page_1.field_95",
    type="money",
    mode="calculated",
    provides="schedule_d_568.short_term_installment_sale_gain",
)
def schedule_d_568_part_1_line_2_short_term_installment_sale_gain(context):
    line_26 = semantic_value(
        context,
        "installment_sale.installment_sale_gain_after_recapture",
        type="money",
    )
    line_37 = semantic_value(
        context,
        "installment_sale.related_party_installment_sale_gain_after_recapture",
        type="money",
    )
    form_source = embedded(
        "2 Short-term capital gain from installment sales, from form FTB 3805E, line 26 or line 37"
    )
    holding_source = embedded("Assets Held One Year or Less.")
    purpose_source = instruction(
        "ca.source_documents.2025_568_d_instructions.section_0003",
        "Use Schedule D (568), Capital Gain or Loss, to report the sale or exchange of capital assets, by the limited liability\ncompany (LLC), except capital gains (losses) that are specially allocated to any members. Do not use this form to\nreport the sale of business property. For sales of business properties, use California Schedule D-1, Sale of Business\nProperty.",
    )
    if line_26 is None and line_37 is None:
        return no_value(evidence=[form_source])
    is_capital_asset = fact(
        context,
        "installment_sale.property_is_capital_asset",
        type="boolean",
        label="Was the property sold on the installment basis (FTB 3805E) a capital asset (not business or IRC Section 1231 property reported on Schedule D-1)?",
    )
    if not is_capital_asset:
        return no_value(evidence=[form_source, purpose_source])
    is_specially_allocated = fact(
        context,
        "installment_sale.gain_is_specially_allocated_to_members",
        type="boolean",
        label="Is the capital gain from the installment sale (FTB 3805E) specially allocated to any members?",
    )
    if is_specially_allocated:
        return no_value(evidence=[form_source, purpose_source])
    acquired = fact(
        context,
        "installment_sale.date_acquired",
        type="date",
        label="Date acquired (mm/dd/yyyy)",
    )
    sold = fact(
        context,
        "installment_sale.date_sold",
        type="date",
        label="Date sold (mm/dd/yyyy)",
    )
    if acquired is None or sold is None:
        return no_value(evidence=[form_source, holding_source])
    year_idx = 0
    year_a = 0
    year_s = 0
    year_a_str = ""
    year_s_str = ""
    for y_str in (
        "1930",
        "1931",
        "1932",
        "1933",
        "1934",
        "1935",
        "1936",
        "1937",
        "1938",
        "1939",
        "1940",
        "1941",
        "1942",
        "1943",
        "1944",
        "1945",
        "1946",
        "1947",
        "1948",
        "1949",
        "1950",
        "1951",
        "1952",
        "1953",
        "1954",
        "1955",
        "1956",
        "1957",
        "1958",
        "1959",
        "1960",
        "1961",
        "1962",
        "1963",
        "1964",
        "1965",
        "1966",
        "1967",
        "1968",
        "1969",
        "1970",
        "1971",
        "1972",
        "1973",
        "1974",
        "1975",
        "1976",
        "1977",
        "1978",
        "1979",
        "1980",
        "1981",
        "1982",
        "1983",
        "1984",
        "1985",
        "1986",
        "1987",
        "1988",
        "1989",
        "1990",
        "1991",
        "1992",
        "1993",
        "1994",
        "1995",
        "1996",
        "1997",
        "1998",
        "1999",
        "2000",
        "2001",
        "2002",
        "2003",
        "2004",
        "2005",
        "2006",
        "2007",
        "2008",
        "2009",
        "2010",
        "2011",
        "2012",
        "2013",
        "2014",
        "2015",
        "2016",
        "2017",
        "2018",
        "2019",
        "2020",
        "2021",
        "2022",
        "2023",
        "2024",
        "2025",
        "2026",
        "2027",
    ):
        year_idx = year_idx + 1
        jan1 = date(y_str + "-01-01")
        if acquired >= jan1:
            year_a = year_idx
            year_a_str = y_str
        if sold >= jan1:
            year_s = year_idx
            year_s_str = y_str
    long_term = False
    if year_a == 0:
        long_term = year_s > 1
    elif year_s == 0:
        long_term = False
    elif year_s - year_a > 1:
        long_term = True
    elif year_s - year_a == 1:
        m_idx = 0
        month_a = 0
        month_s = 0
        month_a_str = "01"
        month_s_str = "01"
        for m_str in (
            "01",
            "02",
            "03",
            "04",
            "05",
            "06",
            "07",
            "08",
            "09",
            "10",
            "11",
            "12",
        ):
            m_idx = m_idx + 1
            if acquired >= date(year_a_str + "-" + m_str + "-01"):
                month_a = m_idx
                month_a_str = m_str
            if sold >= date(year_s_str + "-" + m_str + "-01"):
                month_s = m_idx
                month_s_str = m_str
        if month_s > month_a:
            long_term = True
        elif month_s < month_a:
            long_term = False
        else:
            d_idx = 0
            day_a = 0
            day_s = 0
            for d_str in (
                "01",
                "02",
                "03",
                "04",
                "05",
                "06",
                "07",
                "08",
                "09",
                "10",
                "11",
                "12",
                "13",
                "14",
                "15",
                "16",
                "17",
                "18",
                "19",
                "20",
                "21",
                "22",
                "23",
                "24",
                "25",
                "26",
                "27",
                "28",
            ):
                d_idx = d_idx + 1
                if acquired >= date(year_a_str + "-" + month_a_str + "-" + d_str):
                    day_a = d_idx
                if sold >= date(year_s_str + "-" + month_s_str + "-" + d_str):
                    day_s = d_idx
            if month_a_str == "02":
                acq_feb_28 = date(year_a_str + "-02-28")
                sold_feb_28 = date(year_s_str + "-02-28")
                if acquired > acq_feb_28:
                    day_a = day_a + 1
                if sold > sold_feb_28:
                    day_s = day_s + 1
                if acquired == acq_feb_28 and sold > sold_feb_28:
                    long_term = False
                else:
                    long_term = day_s > day_a
            elif month_a_str in ("04", "06", "09", "11"):
                for d_str in ("29", "30"):
                    d_idx = d_idx + 1
                    if acquired >= date(year_a_str + "-" + month_a_str + "-" + d_str):
                        day_a = d_idx
                    if sold >= date(year_s_str + "-" + month_s_str + "-" + d_str):
                        day_s = d_idx
                long_term = day_s > day_a
            else:
                for d_str in ("29", "30", "31"):
                    d_idx = d_idx + 1
                    if acquired >= date(year_a_str + "-" + month_a_str + "-" + d_str):
                        day_a = d_idx
                    if sold >= date(year_s_str + "-" + month_s_str + "-" + d_str):
                        day_s = d_idx
                long_term = day_s > day_a
    if long_term:
        return no_value(evidence=[form_source, holding_source, purpose_source])
    gain_26 = line_26 if line_26 is not None else dollars(0)
    gain_37 = line_37 if line_37 is not None else dollars(0)
    return value(gain_26 + gain_37, evidence=[form_source, holding_source, purpose_source])


@field_rule(
    target="ca.source_documents.2025_568_d.page_1.field_96",
    type="money",
    mode="user_entry",
)
def schedule_d_568_part_1_line_3_share_short_term_gain_loss(context):
    val = fact(
        context,
        "share_of_net_short_term_capital_gain_loss",
        type="money",
        label="LLC’s share of net short-term capital gain (loss), including gains (losses) from LLCs, partnerships, fiduciaries, and S corporations",
    )
    return value(
        val,
        evidence=[
            embedded(
                "3 LLC’s share of net short-term capital gain (loss), including gains (losses) from LLCs, partnerships, fiduciaries,"
            ),
            embedded("and S corporations"),
            instruction(
                "ca.source_documents.2025_568_d_instructions.section_0004",
                "Enter specially allocated short-term capital gains (losses) received from LLCs classiﬁed as partnerships, partnerships,\nS corporations, and ﬁduciaries on Schedule D (568), line 3.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_568_d.page_1.field_97",
    type="money",
    mode="calculated",
    provides="net_short_term_capital_gain_loss",
)
def schedule_d_568_part_1_line_4_net_short_term_gain_loss(context):
    line_1 = field(context, "ca.source_documents.2025_568_d.page_1.field_94", type="money")
    line_2 = field(context, "ca.source_documents.2025_568_d.page_1.field_95", type="money")
    line_3 = field(context, "ca.source_documents.2025_568_d.page_1.field_96", type="money")
    source = embedded(
        "4 Net short-term capital gain (loss). Add line 1, line 2, and line 3. Enter total here and on Schedule K (568), line 8 or line 11"
    )
    if line_1 is None and line_2 is None and line_3 is None:
        return no_value(evidence=[source])
    part_1 = line_1 if line_1 is not None else dollars(0)
    part_2 = line_2 if line_2 is not None else dollars(0)
    part_3 = line_3 if line_3 is not None else dollars(0)
    return value(part_1 + part_2 + part_3, evidence=[source])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_98", type="text", mode="user_entry")
def schedule_d_568_part_2_prop_1_description(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.description.property_1",
        type="text",
        label="Part II Line 5 (a) Description of property Example: 100 shares 7% preferred of “Z” Co.",
    )
    return value(val, evidence=[embedded("Description of property")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_99", type="date", mode="user_entry")
def schedule_d_568_part_2_prop_1_date_acquired(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.date_acquired.property_1",
        type="date",
        label="Part II Line 5 (b) Date acquired (mm/dd/yyyy)",
    )
    return value(val, evidence=[embedded("Date acquired")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_100", type="date", mode="user_entry")
def schedule_d_568_part_2_prop_1_date_sold(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.date_sold.property_1",
        type="date",
        label="Part II Line 5 (c) Date sold (mm/dd/yyyy)",
    )
    return value(val, evidence=[embedded("Date sold")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_101", type="money", mode="user_entry")
def schedule_d_568_part_2_prop_1_sales_price(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.sales_price.property_1",
        type="money",
        label="Part II Line 5 (d) Sales price",
    )
    return value(val, evidence=[embedded("Sales price")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_102", type="money", mode="user_entry")
def schedule_d_568_part_2_prop_1_cost_or_basis(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.cost_or_basis.property_1",
        type="money",
        label="Part II Line 5 (e) Cost or other basis",
    )
    return value(val, evidence=[embedded("Cost or other basis")])

@field_rule(
    target="ca.source_documents.2025_568_d.page_1.field_103",
    type="money",
    mode="calculated",
    provides="long_term_capital_gain_loss.gain_or_loss_row_1",
)
def schedule_d_568_part_2_prop_1_gain_or_loss(context):
    col_d = field(context, "ca.source_documents.2025_568_d.page_1.field_101", type="money")
    col_e = field(context, "ca.source_documents.2025_568_d.page_1.field_102", type="money")
    evidence_source = embedded("col. (d) minus col. (e)")
    if col_d is None and col_e is None:
        return no_value(evidence=[evidence_source])
    sales_price = col_d if col_d is not None else dollars(0)
    cost_basis = col_e if col_e is not None else dollars(0)
    return value(sales_price - cost_basis, evidence=[evidence_source])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_104", type="text", mode="user_entry")
def schedule_d_568_part_2_prop_2_description(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.description.property_2",
        type="text",
        label="Part II Line 5 (a) Description of property Example: 100 shares 7% preferred of “Z” Co.",
    )
    return value(val, evidence=[embedded("Description of property")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_105", type="date", mode="user_entry")
def schedule_d_568_part_2_prop_2_date_acquired(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.date_acquired.property_2",
        type="date",
        label="Part II Line 5 (b) Date acquired (mm/dd/yyyy)",
    )
    return value(val, evidence=[embedded("Date acquired")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_106", type="date", mode="user_entry")
def schedule_d_568_part_2_prop_2_date_sold(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.date_sold.property_2",
        type="date",
        label="Part II Line 5 (c) Date sold (mm/dd/yyyy)",
    )
    return value(val, evidence=[embedded("Date sold")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_107", type="money", mode="user_entry")
def schedule_d_568_part_2_prop_2_sales_price(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.sales_price.property_2",
        type="money",
        label="Part II Line 5 (d) Sales price",
    )
    return value(val, evidence=[embedded("Sales price")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_108", type="money", mode="user_entry")
def schedule_d_568_part_2_prop_2_cost_or_basis(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.cost_or_basis.property_2",
        type="money",
        label="Part II Line 5 (e) Cost or other basis",
    )
    return value(val, evidence=[embedded("Cost or other basis")])

@field_rule(
    target="ca.source_documents.2025_568_d.page_1.field_109",
    type="money",
    mode="calculated",
    provides="long_term_capital_gain_loss.gain_or_loss_row_2",
)
def schedule_d_568_part_2_prop_2_gain_or_loss(context):
    col_d = field(context, "ca.source_documents.2025_568_d.page_1.field_107", type="money")
    col_e = field(context, "ca.source_documents.2025_568_d.page_1.field_108", type="money")
    evidence_source = embedded("col. (d) minus col. (e)")
    if col_d is None and col_e is None:
        return no_value(evidence=[evidence_source])
    sales_price = col_d if col_d is not None else dollars(0)
    cost_basis = col_e if col_e is not None else dollars(0)
    return value(sales_price - cost_basis, evidence=[evidence_source])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_110", type="text", mode="user_entry")
def schedule_d_568_part_2_prop_3_description(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.description.property_3",
        type="text",
        label="Part II Line 5 (a) Description of property Example: 100 shares 7% preferred of “Z” Co.",
    )
    return value(val, evidence=[embedded("Description of property")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_111", type="date", mode="user_entry")
def schedule_d_568_part_2_prop_3_date_acquired(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.date_acquired.property_3",
        type="date",
        label="Part II Line 5 (b) Date acquired (mm/dd/yyyy)",
    )
    return value(val, evidence=[embedded("Date acquired")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_112", type="date", mode="user_entry")
def schedule_d_568_part_2_prop_3_date_sold(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.date_sold.property_3",
        type="date",
        label="Part II Line 5 (c) Date sold (mm/dd/yyyy)",
    )
    return value(val, evidence=[embedded("Date sold")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_113", type="money", mode="user_entry")
def schedule_d_568_part_2_prop_3_sales_price(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.sales_price.property_3",
        type="money",
        label="Part II Line 5 (d) Sales price",
    )
    return value(val, evidence=[embedded("Sales price")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_114", type="money", mode="user_entry")
def schedule_d_568_part_2_prop_3_cost_or_basis(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.cost_or_basis.property_3",
        type="money",
        label="Part II Line 5 (e) Cost or other basis",
    )
    return value(val, evidence=[embedded("Cost or other basis")])

@field_rule(
    target="ca.source_documents.2025_568_d.page_1.field_115",
    type="money",
    mode="calculated",
    provides="long_term_capital_gain_loss.gain_or_loss_row_3",
)
def schedule_d_568_part_2_prop_3_gain_or_loss(context):
    col_d = field(context, "ca.source_documents.2025_568_d.page_1.field_113", type="money")
    col_e = field(context, "ca.source_documents.2025_568_d.page_1.field_114", type="money")
    evidence_source = embedded("col. (d) minus col. (e)")
    if col_d is None and col_e is None:
        return no_value(evidence=[evidence_source])
    sales_price = col_d if col_d is not None else dollars(0)
    cost_basis = col_e if col_e is not None else dollars(0)
    return value(sales_price - cost_basis, evidence=[evidence_source])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_116", type="text", mode="user_entry")
def schedule_d_568_part_2_prop_4_description(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.description.property_4",
        type="text",
        label="Part II Line 5 (a) Description of property Example: 100 shares 7% preferred of “Z” Co.",
    )
    return value(val, evidence=[embedded("Description of property")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_117", type="date", mode="user_entry")
def schedule_d_568_part_2_prop_4_date_acquired(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.date_acquired.property_4",
        type="date",
        label="Part II Line 5 (b) Date acquired (mm/dd/yyyy)",
    )
    return value(val, evidence=[embedded("Date acquired")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_118", type="date", mode="user_entry")
def schedule_d_568_part_2_prop_4_date_sold(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.date_sold.property_4",
        type="date",
        label="Part II Line 5 (c) Date sold (mm/dd/yyyy)",
    )
    return value(val, evidence=[embedded("Date sold")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_119", type="money", mode="user_entry")
def schedule_d_568_part_2_prop_4_sales_price(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.sales_price.property_4",
        type="money",
        label="Part II Line 5 (d) Sales price",
    )
    return value(val, evidence=[embedded("Sales price")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_120", type="money", mode="user_entry")
def schedule_d_568_part_2_prop_4_cost_or_basis(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.cost_or_basis.property_4",
        type="money",
        label="Part II Line 5 (e) Cost or other basis",
    )
    return value(val, evidence=[embedded("Cost or other basis")])

@field_rule(
    target="ca.source_documents.2025_568_d.page_1.field_121",
    type="money",
    mode="calculated",
    provides="long_term_capital_gain_loss.gain_or_loss_row_4",
)
def schedule_d_568_part_2_prop_4_gain_or_loss(context):
    col_d = field(context, "ca.source_documents.2025_568_d.page_1.field_119", type="money")
    col_e = field(context, "ca.source_documents.2025_568_d.page_1.field_120", type="money")
    evidence_source = embedded("col. (d) minus col. (e)")
    if col_d is None and col_e is None:
        return no_value(evidence=[evidence_source])
    sales_price = col_d if col_d is not None else dollars(0)
    cost_basis = col_e if col_e is not None else dollars(0)
    return value(sales_price - cost_basis, evidence=[evidence_source])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_122", type="text", mode="user_entry")
def schedule_d_568_part_2_prop_5_description(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.description.property_5",
        type="text",
        label="Part II Line 5 (a) Description of property Example: 100 shares 7% preferred of “Z” Co.",
    )
    return value(val, evidence=[embedded("Description of property")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_123", type="date", mode="user_entry")
def schedule_d_568_part_2_prop_5_date_acquired(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.date_acquired.property_5",
        type="date",
        label="Part II Line 5 (b) Date acquired (mm/dd/yyyy)",
    )
    return value(val, evidence=[embedded("Date acquired")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_124", type="date", mode="user_entry")
def schedule_d_568_part_2_prop_5_date_sold(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.date_sold.property_5",
        type="date",
        label="Part II Line 5 (c) Date sold (mm/dd/yyyy)",
    )
    return value(val, evidence=[embedded("Date sold")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_125", type="money", mode="user_entry")
def schedule_d_568_part_2_prop_5_sales_price(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.sales_price.property_5",
        type="money",
        label="Part II Line 5 (d) Sales price",
    )
    return value(val, evidence=[embedded("Sales price")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_126", type="money", mode="user_entry")
def schedule_d_568_part_2_prop_5_cost_or_basis(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.cost_or_basis.property_5",
        type="money",
        label="Part II Line 5 (e) Cost or other basis",
    )
    return value(val, evidence=[embedded("Cost or other basis")])

@field_rule(
    target="ca.source_documents.2025_568_d.page_1.field_127",
    type="money",
    mode="calculated",
    provides="long_term_capital_gain_loss.gain_or_loss_row_5",
)
def schedule_d_568_part_2_prop_5_gain_or_loss(context):
    col_d = field(context, "ca.source_documents.2025_568_d.page_1.field_125", type="money")
    col_e = field(context, "ca.source_documents.2025_568_d.page_1.field_126", type="money")
    evidence_source = embedded("col. (d) minus col. (e)")
    if col_d is None and col_e is None:
        return no_value(evidence=[evidence_source])
    sales_price = col_d if col_d is not None else dollars(0)
    cost_basis = col_e if col_e is not None else dollars(0)
    return value(sales_price - cost_basis, evidence=[evidence_source])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_128", type="text", mode="user_entry")
def schedule_d_568_part_2_prop_6_description(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.description.property_6",
        type="text",
        label="Part II Line 5 (a) Description of property Example: 100 shares 7% preferred of “Z” Co.",
    )
    return value(val, evidence=[embedded("Description of property")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_129", type="date", mode="user_entry")
def schedule_d_568_part_2_prop_6_date_acquired(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.date_acquired.property_6",
        type="date",
        label="Part II Line 5 (b) Date acquired (mm/dd/yyyy)",
    )
    return value(val, evidence=[embedded("Date acquired")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_130", type="date", mode="user_entry")
def schedule_d_568_part_2_prop_6_date_sold(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.date_sold.property_6",
        type="date",
        label="Part II Line 5 (c) Date sold (mm/dd/yyyy)",
    )
    return value(val, evidence=[embedded("Date sold")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_131", type="money", mode="user_entry")
def schedule_d_568_part_2_prop_6_sales_price(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.sales_price.property_6",
        type="money",
        label="Part II Line 5 (d) Sales price",
    )
    return value(val, evidence=[embedded("Sales price")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_132", type="money", mode="user_entry")
def schedule_d_568_part_2_prop_6_cost_or_basis(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.cost_or_basis.property_6",
        type="money",
        label="Part II Line 5 (e) Cost or other basis",
    )
    return value(val, evidence=[embedded("Cost or other basis")])

@field_rule(
    target="ca.source_documents.2025_568_d.page_1.field_133",
    type="money",
    mode="calculated",
    provides="long_term_capital_gain_loss.gain_or_loss_row_6",
)
def schedule_d_568_part_2_prop_6_gain_or_loss(context):
    col_d = field(context, "ca.source_documents.2025_568_d.page_1.field_131", type="money")
    col_e = field(context, "ca.source_documents.2025_568_d.page_1.field_132", type="money")
    evidence_source = embedded("col. (d) minus col. (e)")
    if col_d is None and col_e is None:
        return no_value(evidence=[evidence_source])
    sales_price = col_d if col_d is not None else dollars(0)
    cost_basis = col_e if col_e is not None else dollars(0)
    return value(sales_price - cost_basis, evidence=[evidence_source])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_134", type="text", mode="user_entry")
def schedule_d_568_part_2_prop_7_description(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.description.property_7",
        type="text",
        label="Part II Line 5 (a) Description of property Example: 100 shares 7% preferred of “Z” Co.",
    )
    return value(val, evidence=[embedded("Description of property")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_135", type="date", mode="user_entry")
def schedule_d_568_part_2_prop_7_date_acquired(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.date_acquired.property_7",
        type="date",
        label="Part II Line 5 (b) Date acquired (mm/dd/yyyy)",
    )
    return value(val, evidence=[embedded("Date acquired")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_136", type="date", mode="user_entry")
def schedule_d_568_part_2_prop_7_date_sold(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.date_sold.property_7",
        type="date",
        label="Part II Line 5 (c) Date sold (mm/dd/yyyy)",
    )
    return value(val, evidence=[embedded("Date sold")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_137", type="money", mode="user_entry")
def schedule_d_568_part_2_prop_7_sales_price(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.sales_price.property_7",
        type="money",
        label="Part II Line 5 (d) Sales price",
    )
    return value(val, evidence=[embedded("Sales price")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_138", type="money", mode="user_entry")
def schedule_d_568_part_2_prop_7_cost_or_basis(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.cost_or_basis.property_7",
        type="money",
        label="Part II Line 5 (e) Cost or other basis",
    )
    return value(val, evidence=[embedded("Cost or other basis")])

@field_rule(
    target="ca.source_documents.2025_568_d.page_1.field_139",
    type="money",
    mode="calculated",
    provides="long_term_capital_gain_loss.gain_or_loss_row_7",
)
def schedule_d_568_part_2_prop_7_gain_or_loss(context):
    col_d = field(context, "ca.source_documents.2025_568_d.page_1.field_137", type="money")
    col_e = field(context, "ca.source_documents.2025_568_d.page_1.field_138", type="money")
    evidence_source = embedded("col. (d) minus col. (e)")
    if col_d is None and col_e is None:
        return no_value(evidence=[evidence_source])
    sales_price = col_d if col_d is not None else dollars(0)
    cost_basis = col_e if col_e is not None else dollars(0)
    return value(sales_price - cost_basis, evidence=[evidence_source])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_140", type="text", mode="user_entry")
def schedule_d_568_part_2_prop_8_description(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.description.property_8",
        type="text",
        label="Part II Line 5 (a) Description of property Example: 100 shares 7% preferred of “Z” Co.",
    )
    return value(val, evidence=[embedded("Description of property")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_141", type="date", mode="user_entry")
def schedule_d_568_part_2_prop_8_date_acquired(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.date_acquired.property_8",
        type="date",
        label="Part II Line 5 (b) Date acquired (mm/dd/yyyy)",
    )
    return value(val, evidence=[embedded("Date acquired")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_142", type="date", mode="user_entry")
def schedule_d_568_part_2_prop_8_date_sold(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.date_sold.property_8",
        type="date",
        label="Part II Line 5 (c) Date sold (mm/dd/yyyy)",
    )
    return value(val, evidence=[embedded("Date sold")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_143", type="money", mode="user_entry")
def schedule_d_568_part_2_prop_8_sales_price(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.sales_price.property_8",
        type="money",
        label="Part II Line 5 (d) Sales price",
    )
    return value(val, evidence=[embedded("Sales price")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_144", type="money", mode="user_entry")
def schedule_d_568_part_2_prop_8_cost_or_basis(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.cost_or_basis.property_8",
        type="money",
        label="Part II Line 5 (e) Cost or other basis",
    )
    return value(val, evidence=[embedded("Cost or other basis")])

@field_rule(
    target="ca.source_documents.2025_568_d.page_1.field_145",
    type="money",
    mode="calculated",
    provides="long_term_capital_gain_loss.gain_or_loss_row_8",
)
def schedule_d_568_part_2_prop_8_gain_or_loss(context):
    col_d = field(context, "ca.source_documents.2025_568_d.page_1.field_143", type="money")
    col_e = field(context, "ca.source_documents.2025_568_d.page_1.field_144", type="money")
    evidence_source = embedded("col. (d) minus col. (e)")
    if col_d is None and col_e is None:
        return no_value(evidence=[evidence_source])
    sales_price = col_d if col_d is not None else dollars(0)
    cost_basis = col_e if col_e is not None else dollars(0)
    return value(sales_price - cost_basis, evidence=[evidence_source])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_146", type="text", mode="user_entry")
def schedule_d_568_part_2_prop_9_description(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.description.property_9",
        type="text",
        label="Part II Line 5 (a) Description of property Example: 100 shares 7% preferred of “Z” Co.",
    )
    return value(val, evidence=[embedded("Description of property")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_147", type="date", mode="user_entry")
def schedule_d_568_part_2_prop_9_date_acquired(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.date_acquired.property_9",
        type="date",
        label="Part II Line 5 (b) Date acquired (mm/dd/yyyy)",
    )
    return value(val, evidence=[embedded("Date acquired")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_148", type="date", mode="user_entry")
def schedule_d_568_part_2_prop_9_date_sold(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.date_sold.property_9",
        type="date",
        label="Part II Line 5 (c) Date sold (mm/dd/yyyy)",
    )
    return value(val, evidence=[embedded("Date sold")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_149", type="money", mode="user_entry")
def schedule_d_568_part_2_prop_9_sales_price(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.sales_price.property_9",
        type="money",
        label="Part II Line 5 (d) Sales price",
    )
    return value(val, evidence=[embedded("Sales price")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_150", type="money", mode="user_entry")
def schedule_d_568_part_2_prop_9_cost_or_basis(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.cost_or_basis.property_9",
        type="money",
        label="Part II Line 5 (e) Cost or other basis",
    )
    return value(val, evidence=[embedded("Cost or other basis")])

@field_rule(
    target="ca.source_documents.2025_568_d.page_1.field_151",
    type="money",
    mode="calculated",
    provides="long_term_capital_gain_loss.gain_or_loss_row_9",
)
def schedule_d_568_part_2_prop_9_gain_or_loss(context):
    col_d = field(context, "ca.source_documents.2025_568_d.page_1.field_149", type="money")
    col_e = field(context, "ca.source_documents.2025_568_d.page_1.field_150", type="money")
    evidence_source = embedded("col. (d) minus col. (e)")
    if col_d is None and col_e is None:
        return no_value(evidence=[evidence_source])
    sales_price = col_d if col_d is not None else dollars(0)
    cost_basis = col_e if col_e is not None else dollars(0)
    return value(sales_price - cost_basis, evidence=[evidence_source])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_152", type="text", mode="user_entry")
def schedule_d_568_part_2_prop_10_description(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.description.property_10",
        type="text",
        label="Part II Line 5 (a) Description of property Example: 100 shares 7% preferred of “Z” Co.",
    )
    return value(val, evidence=[embedded("Description of property")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_153", type="date", mode="user_entry")
def schedule_d_568_part_2_prop_10_date_acquired(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.date_acquired.property_10",
        type="date",
        label="Part II Line 5 (b) Date acquired (mm/dd/yyyy)",
    )
    return value(val, evidence=[embedded("Date acquired")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_154", type="date", mode="user_entry")
def schedule_d_568_part_2_prop_10_date_sold(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.date_sold.property_10",
        type="date",
        label="Part II Line 5 (c) Date sold (mm/dd/yyyy)",
    )
    return value(val, evidence=[embedded("Date sold")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_155", type="money", mode="user_entry")
def schedule_d_568_part_2_prop_10_sales_price(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.sales_price.property_10",
        type="money",
        label="Part II Line 5 (d) Sales price",
    )
    return value(val, evidence=[embedded("Sales price")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_156", type="money", mode="user_entry")
def schedule_d_568_part_2_prop_10_cost_or_basis(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.cost_or_basis.property_10",
        type="money",
        label="Part II Line 5 (e) Cost or other basis",
    )
    return value(val, evidence=[embedded("Cost or other basis")])

@field_rule(
    target="ca.source_documents.2025_568_d.page_1.field_157",
    type="money",
    mode="calculated",
    provides="long_term_capital_gain_loss.gain_or_loss_row_10",
)
def schedule_d_568_part_2_prop_10_gain_or_loss(context):
    col_d = field(context, "ca.source_documents.2025_568_d.page_1.field_155", type="money")
    col_e = field(context, "ca.source_documents.2025_568_d.page_1.field_156", type="money")
    evidence_source = embedded("col. (d) minus col. (e)")
    if col_d is None and col_e is None:
        return no_value(evidence=[evidence_source])
    sales_price = col_d if col_d is not None else dollars(0)
    cost_basis = col_e if col_e is not None else dollars(0)
    return value(sales_price - cost_basis, evidence=[evidence_source])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_158", type="text", mode="user_entry")
def schedule_d_568_part_2_prop_11_description(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.description.property_11",
        type="text",
        label="Part II Line 5 (a) Description of property Example: 100 shares 7% preferred of “Z” Co.",
    )
    return value(val, evidence=[embedded("Description of property")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_159", type="date", mode="user_entry")
def schedule_d_568_part_2_prop_11_date_acquired(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.date_acquired.property_11",
        type="date",
        label="Part II Line 5 (b) Date acquired (mm/dd/yyyy)",
    )
    return value(val, evidence=[embedded("Date acquired")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_160", type="date", mode="user_entry")
def schedule_d_568_part_2_prop_11_date_sold(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.date_sold.property_11",
        type="date",
        label="Part II Line 5 (c) Date sold (mm/dd/yyyy)",
    )
    return value(val, evidence=[embedded("Date sold")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_161", type="money", mode="user_entry")
def schedule_d_568_part_2_prop_11_sales_price(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.sales_price.property_11",
        type="money",
        label="Part II Line 5 (d) Sales price",
    )
    return value(val, evidence=[embedded("Sales price")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_162", type="money", mode="user_entry")
def schedule_d_568_part_2_prop_11_cost_or_basis(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.cost_or_basis.property_11",
        type="money",
        label="Part II Line 5 (e) Cost or other basis",
    )
    return value(val, evidence=[embedded("Cost or other basis")])

@field_rule(
    target="ca.source_documents.2025_568_d.page_1.field_163",
    type="money",
    mode="calculated",
    provides="long_term_capital_gain_loss.gain_or_loss_row_11",
)
def schedule_d_568_part_2_prop_11_gain_or_loss(context):
    col_d = field(context, "ca.source_documents.2025_568_d.page_1.field_161", type="money")
    col_e = field(context, "ca.source_documents.2025_568_d.page_1.field_162", type="money")
    evidence_source = embedded("col. (d) minus col. (e)")
    if col_d is None and col_e is None:
        return no_value(evidence=[evidence_source])
    sales_price = col_d if col_d is not None else dollars(0)
    cost_basis = col_e if col_e is not None else dollars(0)
    return value(sales_price - cost_basis, evidence=[evidence_source])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_164", type="text", mode="user_entry")
def schedule_d_568_part_2_prop_12_description(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.description.property_12",
        type="text",
        label="Part II Line 5 (a) Description of property Example: 100 shares 7% preferred of “Z” Co.",
    )
    return value(val, evidence=[embedded("Description of property")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_165", type="date", mode="user_entry")
def schedule_d_568_part_2_prop_12_date_acquired(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.date_acquired.property_12",
        type="date",
        label="Part II Line 5 (b) Date acquired (mm/dd/yyyy)",
    )
    return value(val, evidence=[embedded("Date acquired")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_166", type="date", mode="user_entry")
def schedule_d_568_part_2_prop_12_date_sold(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.date_sold.property_12",
        type="date",
        label="Part II Line 5 (c) Date sold (mm/dd/yyyy)",
    )
    return value(val, evidence=[embedded("Date sold")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_167", type="money", mode="user_entry")
def schedule_d_568_part_2_prop_12_sales_price(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.sales_price.property_12",
        type="money",
        label="Part II Line 5 (d) Sales price",
    )
    return value(val, evidence=[embedded("Sales price")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_168", type="money", mode="user_entry")
def schedule_d_568_part_2_prop_12_cost_or_basis(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.cost_or_basis.property_12",
        type="money",
        label="Part II Line 5 (e) Cost or other basis",
    )
    return value(val, evidence=[embedded("Cost or other basis")])

@field_rule(
    target="ca.source_documents.2025_568_d.page_1.field_169",
    type="money",
    mode="calculated",
    provides="long_term_capital_gain_loss.gain_or_loss_row_12",
)
def schedule_d_568_part_2_prop_12_gain_or_loss(context):
    col_d = field(context, "ca.source_documents.2025_568_d.page_1.field_167", type="money")
    col_e = field(context, "ca.source_documents.2025_568_d.page_1.field_168", type="money")
    evidence_source = embedded("col. (d) minus col. (e)")
    if col_d is None and col_e is None:
        return no_value(evidence=[evidence_source])
    sales_price = col_d if col_d is not None else dollars(0)
    cost_basis = col_e if col_e is not None else dollars(0)
    return value(sales_price - cost_basis, evidence=[evidence_source])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_170", type="text", mode="user_entry")
def schedule_d_568_part_2_prop_13_description(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.description.property_13",
        type="text",
        label="Part II Line 5 (a) Description of property Example: 100 shares 7% preferred of “Z” Co.",
    )
    return value(val, evidence=[embedded("Description of property")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_171", type="date", mode="user_entry")
def schedule_d_568_part_2_prop_13_date_acquired(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.date_acquired.property_13",
        type="date",
        label="Part II Line 5 (b) Date acquired (mm/dd/yyyy)",
    )
    return value(val, evidence=[embedded("Date acquired")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_172", type="date", mode="user_entry")
def schedule_d_568_part_2_prop_13_date_sold(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.date_sold.property_13",
        type="date",
        label="Part II Line 5 (c) Date sold (mm/dd/yyyy)",
    )
    return value(val, evidence=[embedded("Date sold")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_173", type="money", mode="user_entry")
def schedule_d_568_part_2_prop_13_sales_price(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.sales_price.property_13",
        type="money",
        label="Part II Line 5 (d) Sales price",
    )
    return value(val, evidence=[embedded("Sales price")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_174", type="money", mode="user_entry")
def schedule_d_568_part_2_prop_13_cost_or_basis(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.cost_or_basis.property_13",
        type="money",
        label="Part II Line 5 (e) Cost or other basis",
    )
    return value(val, evidence=[embedded("Cost or other basis")])

@field_rule(
    target="ca.source_documents.2025_568_d.page_1.field_175",
    type="money",
    mode="calculated",
    provides="long_term_capital_gain_loss.gain_or_loss_row_13",
)
def schedule_d_568_part_2_prop_13_gain_or_loss(context):
    col_d = field(context, "ca.source_documents.2025_568_d.page_1.field_173", type="money")
    col_e = field(context, "ca.source_documents.2025_568_d.page_1.field_174", type="money")
    evidence_source = embedded("col. (d) minus col. (e)")
    if col_d is None and col_e is None:
        return no_value(evidence=[evidence_source])
    sales_price = col_d if col_d is not None else dollars(0)
    cost_basis = col_e if col_e is not None else dollars(0)
    return value(sales_price - cost_basis, evidence=[evidence_source])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_176", type="text", mode="user_entry")
def schedule_d_568_part_2_prop_14_description(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.description.property_14",
        type="text",
        label="Part II Line 5 (a) Description of property Example: 100 shares 7% preferred of “Z” Co.",
    )
    return value(val, evidence=[embedded("Description of property")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_177", type="date", mode="user_entry")
def schedule_d_568_part_2_prop_14_date_acquired(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.date_acquired.property_14",
        type="date",
        label="Part II Line 5 (b) Date acquired (mm/dd/yyyy)",
    )
    return value(val, evidence=[embedded("Date acquired")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_178", type="date", mode="user_entry")
def schedule_d_568_part_2_prop_14_date_sold(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.date_sold.property_14",
        type="date",
        label="Part II Line 5 (c) Date sold (mm/dd/yyyy)",
    )
    return value(val, evidence=[embedded("Date sold")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_179", type="money", mode="user_entry")
def schedule_d_568_part_2_prop_14_sales_price(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.sales_price.property_14",
        type="money",
        label="Part II Line 5 (d) Sales price",
    )
    return value(val, evidence=[embedded("Sales price")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_180", type="money", mode="user_entry")
def schedule_d_568_part_2_prop_14_cost_or_basis(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.cost_or_basis.property_14",
        type="money",
        label="Part II Line 5 (e) Cost or other basis",
    )
    return value(val, evidence=[embedded("Cost or other basis")])

@field_rule(
    target="ca.source_documents.2025_568_d.page_1.field_181",
    type="money",
    mode="calculated",
    provides="long_term_capital_gain_loss.gain_or_loss_row_14",
)
def schedule_d_568_part_2_prop_14_gain_or_loss(context):
    col_d = field(context, "ca.source_documents.2025_568_d.page_1.field_179", type="money")
    col_e = field(context, "ca.source_documents.2025_568_d.page_1.field_180", type="money")
    evidence_source = embedded("col. (d) minus col. (e)")
    if col_d is None and col_e is None:
        return no_value(evidence=[evidence_source])
    sales_price = col_d if col_d is not None else dollars(0)
    cost_basis = col_e if col_e is not None else dollars(0)
    return value(sales_price - cost_basis, evidence=[evidence_source])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_182", type="text", mode="user_entry")
def schedule_d_568_part_2_prop_15_description(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.description.property_15",
        type="text",
        label="Part II Line 5 (a) Description of property Example: 100 shares 7% preferred of “Z” Co.",
    )
    return value(val, evidence=[embedded("Description of property")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_183", type="date", mode="user_entry")
def schedule_d_568_part_2_prop_15_date_acquired(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.date_acquired.property_15",
        type="date",
        label="Part II Line 5 (b) Date acquired (mm/dd/yyyy)",
    )
    return value(val, evidence=[embedded("Date acquired")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_184", type="date", mode="user_entry")
def schedule_d_568_part_2_prop_15_date_sold(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.date_sold.property_15",
        type="date",
        label="Part II Line 5 (c) Date sold (mm/dd/yyyy)",
    )
    return value(val, evidence=[embedded("Date sold")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_185", type="money", mode="user_entry")
def schedule_d_568_part_2_prop_15_sales_price(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.sales_price.property_15",
        type="money",
        label="Part II Line 5 (d) Sales price",
    )
    return value(val, evidence=[embedded("Sales price")])

@field_rule(target="ca.source_documents.2025_568_d.page_1.field_186", type="money", mode="user_entry")
def schedule_d_568_part_2_prop_15_cost_or_basis(context):
    val = fact(
        context,
        "long_term_capital_gain_loss.cost_or_basis.property_15",
        type="money",
        label="Part II Line 5 (e) Cost or other basis",
    )
    return value(val, evidence=[embedded("Cost or other basis")])

@field_rule(
    target="ca.source_documents.2025_568_d.page_1.field_187",
    type="money",
    mode="calculated",
    provides="long_term_capital_gain_loss.gain_or_loss_row_15",
)
def schedule_d_568_part_2_prop_15_gain_or_loss(context):
    col_d = field(context, "ca.source_documents.2025_568_d.page_1.field_185", type="money")
    col_e = field(context, "ca.source_documents.2025_568_d.page_1.field_186", type="money")
    evidence_source = embedded("col. (d) minus col. (e)")
    if col_d is None and col_e is None:
        return no_value(evidence=[evidence_source])
    sales_price = col_d if col_d is not None else dollars(0)
    cost_basis = col_e if col_e is not None else dollars(0)
    return value(sales_price - cost_basis, evidence=[evidence_source])

@field_rule(
    target="ca.source_documents.2025_568_d.page_1.field_188",
    type="money",
    mode="calculated",
    provides="long_term_capital_gain_loss_line_5_total",
)
def schedule_d_568_part_2_line_5_total(context):
    row_1 = field(context, "ca.source_documents.2025_568_d.page_1.field_103", type="money")
    row_2 = field(context, "ca.source_documents.2025_568_d.page_1.field_109", type="money")
    row_3 = field(context, "ca.source_documents.2025_568_d.page_1.field_115", type="money")
    row_4 = field(context, "ca.source_documents.2025_568_d.page_1.field_121", type="money")
    row_5 = field(context, "ca.source_documents.2025_568_d.page_1.field_127", type="money")
    row_6 = field(context, "ca.source_documents.2025_568_d.page_1.field_133", type="money")
    row_7 = field(context, "ca.source_documents.2025_568_d.page_1.field_139", type="money")
    row_8 = field(context, "ca.source_documents.2025_568_d.page_1.field_145", type="money")
    row_9 = field(context, "ca.source_documents.2025_568_d.page_1.field_151", type="money")
    row_10 = field(context, "ca.source_documents.2025_568_d.page_1.field_157", type="money")
    row_11 = field(context, "ca.source_documents.2025_568_d.page_1.field_163", type="money")
    row_12 = field(context, "ca.source_documents.2025_568_d.page_1.field_169", type="money")
    row_13 = field(context, "ca.source_documents.2025_568_d.page_1.field_175", type="money")
    row_14 = field(context, "ca.source_documents.2025_568_d.page_1.field_181", type="money")
    row_15 = field(context, "ca.source_documents.2025_568_d.page_1.field_187", type="money")
    source = embedded("5 Enter line 5, column (f) totals here")
    has_any = False
    total = dollars(0)
    for row in (
        row_1,
        row_2,
        row_3,
        row_4,
        row_5,
        row_6,
        row_7,
        row_8,
        row_9,
        row_10,
        row_11,
        row_12,
        row_13,
        row_14,
        row_15,
    ):
        if row is not None:
            has_any = True
            total = total + row
    if not has_any:
        return no_value(evidence=[source])
    return value(total, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_568_d.page_1.field_189",
    type="money",
    mode="calculated",
    provides="long_term_capital_gain_from_installment_sales",
)
def schedule_d_568_part_2_line_6_long_term_installment_sale_gain(context):
    line_26 = semantic_value(
        context,
        "installment_sale.installment_sale_gain_after_recapture",
        type="money",
    )
    line_37 = semantic_value(
        context,
        "installment_sale.related_party_installment_sale_gain_after_recapture",
        type="money",
    )
    form_source = embedded(
        "6 Long-term capital gain from installment sales, from form FTB 3805E, line 26 or line 37"
    )
    holding_source = embedded("Assets Held More Than One Year.")
    purpose_source = instruction(
        "ca.source_documents.2025_568_d_instructions.section_0003",
        "Use Schedule D (568), Capital Gain or Loss, to report the sale or exchange of capital assets, by the limited liability\ncompany (LLC), except capital gains (losses) that are specially allocated to any members. Do not use this form to\nreport the sale of business property. For sales of business properties, use California Schedule D-1, Sale of Business\nProperty.",
    )
    if line_26 is None and line_37 is None:
        return no_value(evidence=[form_source])
    is_capital_asset = fact(
        context,
        "installment_sale.property_is_capital_asset",
        type="boolean",
        label="Was the property sold on the installment basis (FTB 3805E) a capital asset (not business or IRC Section 1231 property reported on Schedule D-1)?",
    )
    if not is_capital_asset:
        return no_value(evidence=[form_source, purpose_source])
    is_specially_allocated = fact(
        context,
        "installment_sale.gain_is_specially_allocated_to_members",
        type="boolean",
        label="Is the capital gain from the installment sale (FTB 3805E) specially allocated to any members?",
    )
    if is_specially_allocated:
        return no_value(evidence=[form_source, purpose_source])
    acquired = fact(
        context,
        "installment_sale.date_acquired",
        type="date",
        label="Date acquired (mm/dd/yyyy)",
    )
    sold = fact(
        context,
        "installment_sale.date_sold",
        type="date",
        label="Date sold (mm/dd/yyyy)",
    )
    if acquired is None or sold is None:
        return no_value(evidence=[form_source, holding_source])
    year_idx = 0
    year_a = 0
    year_s = 0
    year_a_str = ""
    year_s_str = ""
    for y_str in (
        "1930",
        "1931",
        "1932",
        "1933",
        "1934",
        "1935",
        "1936",
        "1937",
        "1938",
        "1939",
        "1940",
        "1941",
        "1942",
        "1943",
        "1944",
        "1945",
        "1946",
        "1947",
        "1948",
        "1949",
        "1950",
        "1951",
        "1952",
        "1953",
        "1954",
        "1955",
        "1956",
        "1957",
        "1958",
        "1959",
        "1960",
        "1961",
        "1962",
        "1963",
        "1964",
        "1965",
        "1966",
        "1967",
        "1968",
        "1969",
        "1970",
        "1971",
        "1972",
        "1973",
        "1974",
        "1975",
        "1976",
        "1977",
        "1978",
        "1979",
        "1980",
        "1981",
        "1982",
        "1983",
        "1984",
        "1985",
        "1986",
        "1987",
        "1988",
        "1989",
        "1990",
        "1991",
        "1992",
        "1993",
        "1994",
        "1995",
        "1996",
        "1997",
        "1998",
        "1999",
        "2000",
        "2001",
        "2002",
        "2003",
        "2004",
        "2005",
        "2006",
        "2007",
        "2008",
        "2009",
        "2010",
        "2011",
        "2012",
        "2013",
        "2014",
        "2015",
        "2016",
        "2017",
        "2018",
        "2019",
        "2020",
        "2021",
        "2022",
        "2023",
        "2024",
        "2025",
        "2026",
        "2027",
    ):
        year_idx = year_idx + 1
        jan1 = date(y_str + "-01-01")
        if acquired >= jan1:
            year_a = year_idx
            year_a_str = y_str
        if sold >= jan1:
            year_s = year_idx
            year_s_str = y_str
    long_term = False
    if year_a == 0:
        long_term = year_s > 1
    elif year_s == 0:
        long_term = False
    elif year_s - year_a > 1:
        long_term = True
    elif year_s - year_a == 1:
        m_idx = 0
        month_a = 0
        month_s = 0
        month_a_str = "01"
        month_s_str = "01"
        for m_str in (
            "01",
            "02",
            "03",
            "04",
            "05",
            "06",
            "07",
            "08",
            "09",
            "10",
            "11",
            "12",
        ):
            m_idx = m_idx + 1
            if acquired >= date(year_a_str + "-" + m_str + "-01"):
                month_a = m_idx
                month_a_str = m_str
            if sold >= date(year_s_str + "-" + m_str + "-01"):
                month_s = m_idx
                month_s_str = m_str
        if month_s > month_a:
            long_term = True
        elif month_s < month_a:
            long_term = False
        else:
            d_idx = 0
            day_a = 0
            day_s = 0
            for d_str in (
                "01",
                "02",
                "03",
                "04",
                "05",
                "06",
                "07",
                "08",
                "09",
                "10",
                "11",
                "12",
                "13",
                "14",
                "15",
                "16",
                "17",
                "18",
                "19",
                "20",
                "21",
                "22",
                "23",
                "24",
                "25",
                "26",
                "27",
                "28",
            ):
                d_idx = d_idx + 1
                if acquired >= date(year_a_str + "-" + month_a_str + "-" + d_str):
                    day_a = d_idx
                if sold >= date(year_s_str + "-" + month_s_str + "-" + d_str):
                    day_s = d_idx
            if month_a_str == "02":
                acq_feb_28 = date(year_a_str + "-02-28")
                sold_feb_28 = date(year_s_str + "-02-28")
                if acquired > acq_feb_28:
                    day_a = day_a + 1
                if sold > sold_feb_28:
                    day_s = day_s + 1
                if acquired == acq_feb_28 and sold > sold_feb_28:
                    long_term = False
                else:
                    long_term = day_s > day_a
            elif month_a_str in ("04", "06", "09", "11"):
                for d_str in ("29", "30"):
                    d_idx = d_idx + 1
                    if acquired >= date(year_a_str + "-" + month_a_str + "-" + d_str):
                        day_a = d_idx
                    if sold >= date(year_s_str + "-" + month_s_str + "-" + d_str):
                        day_s = d_idx
                long_term = day_s > day_a
            else:
                for d_str in ("29", "30", "31"):
                    d_idx = d_idx + 1
                    if acquired >= date(year_a_str + "-" + month_a_str + "-" + d_str):
                        day_a = d_idx
                    if sold >= date(year_s_str + "-" + month_s_str + "-" + d_str):
                        day_s = d_idx
                long_term = day_s > day_a
    if not long_term:
        return no_value(evidence=[form_source, holding_source, purpose_source])
    gain_26 = line_26 if line_26 is not None else dollars(0)
    gain_37 = line_37 if line_37 is not None else dollars(0)
    return value(gain_26 + gain_37, evidence=[form_source, holding_source, purpose_source])


@field_rule(
    target="ca.source_documents.2025_568_d.page_1.field_190",
    type="money",
    mode="user_entry",
)
def schedule_d_568_part_2_line_7_share_long_term_gain_loss(context):
    val = fact(
        context,
        "share_of_net_long_term_capital_gain_loss",
        type="money",
        label="LLC’s share of net long-term capital gain (loss), including gains (losses) from LLCs, partnerships, fiduciaries, and S corporations",
    )
    return value(
        val,
        evidence=[
            embedded(
                "7 LLC’s share of net long-term capital gain (loss), including gains (losses) from LLCs, partnerships, fiduciaries,"
            ),
            embedded("and S corporations"),
            instruction(
                "ca.source_documents.2025_568_d_instructions.section_0004",
                "Enter specially allocated long-term capital gains (losses)\nreceived from LLCs classiﬁed as partnerships, partnerships, S corporations, and ﬁduciaries on Schedule D (568), line\n7.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_568_d.page_1.field_191",
    type="money",
    mode="user_entry",
)
def schedule_d_568_part_2_line_8_capital_gain_distributions(context):
    val = fact(
        context,
        "capital_gain_distributions",
        type="money",
        label="Capital gain distributions",
    )
    return value(val, evidence=[embedded("8 Capital gain distributions")])


@field_rule(
    target="ca.source_documents.2025_568_d.page_1.field_192",
    type="money",
    mode="calculated",
    provides="net_long_term_capital_gain_loss",
)
def schedule_d_568_part_2_line_9_net_long_term_gain_loss(context):
    line_5 = field(context, "ca.source_documents.2025_568_d.page_1.field_188", type="money")
    line_6 = field(context, "ca.source_documents.2025_568_d.page_1.field_189", type="money")
    line_7 = field(context, "ca.source_documents.2025_568_d.page_1.field_190", type="money")
    line_8 = field(context, "ca.source_documents.2025_568_d.page_1.field_191", type="money")
    source = embedded(
        "9 Net long-term capital gain (loss). Add line 5, line 6, line 7, and line 8. Enter total here and on Schedule K (568), line 9 or line 11"
    )
    if line_5 is None and line_6 is None and line_7 is None and line_8 is None:
        return no_value(evidence=[source])
    part_5 = line_5 if line_5 is not None else dollars(0)
    part_6 = line_6 if line_6 is not None else dollars(0)
    part_7 = line_7 if line_7 is not None else dollars(0)
    part_8 = line_8 if line_8 is not None else dollars(0)
    return value(part_5 + part_6 + part_7 + part_8, evidence=[source])
