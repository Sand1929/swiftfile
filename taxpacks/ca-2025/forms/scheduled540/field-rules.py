@field_rule(target="ca.source_documents.2025_540_d.page_1.field_1", type="text", mode="copied")
def schedule_d_540_taxpayer_name(context):
    name = semantic_value(context, "taxpayer.name", type="text")
    source = embedded("Name(s) as shown on return")
    if name is None:
        return no_value(evidence=[source])
    return value(name, evidence=[source])


@field_rule(target="ca.source_documents.2025_540_d.page_1.field_2", type="text", mode="copied")
def schedule_d_540_taxpayer_ssn_or_itin(context):
    ssn_or_itin = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your SSN or ITIN",
        description="Social security number or Individual Taxpayer Identification Number (9 digits).",
    )
    source = embedded("SSN or ITIN")
    if ssn_or_itin is None:
        return no_value(evidence=[source])
    return value(ssn_or_itin, evidence=[source])

@field_rule(target="ca.source_documents.2025_540_d.page_1.field_3", type="text", mode="user_entry")
def schedule_d_property_a_description(context):
    v = fact(context, "capital_gain_loss.property_a.description", type="text", label="Property A description", description="Describe the asset you sold or exchanged (example: 100 shares of Z Co.)")
    return value(v, evidence=[embedded("(a) Description of property (example: 100 shares of “Z” Co.)"), instruction("ca.source_documents.2025_540_d_instructions.section_0006", "Describe the asset you sold or exchanged.")])


@field_rule(target="ca.source_documents.2025_540_d.page_1.field_4", type="money", mode="user_entry")
def schedule_d_property_a_sales_price(context):
    v = fact(context, "capital_gain_loss.property_a.sales_price", type="money", label="Property A sales price", description="Gross or net sales price of property A")
    return value(v, evidence=[embedded("(b) Sales price"), instruction("ca.source_documents.2025_540_d_instructions.section_0006", "Enter in this column either the gross sales price or the net sales price.")])


@field_rule(target="ca.source_documents.2025_540_d.page_1.field_5", type="money", mode="user_entry")
def schedule_d_property_a_cost_basis(context):
    v = fact(context, "capital_gain_loss.property_a.cost_basis", type="money", label="Property A cost or other basis", description="Cost or adjusted basis of property A for California purposes")
    return value(v, evidence=[embedded("(c) Cost or other basis"), instruction("ca.source_documents.2025_540_d_instructions.section_0006", "Enter the cost or adjusted\nbasis of the asset for California purposes.")])


@field_rule(target="ca.source_documents.2025_540_d.page_1.field_6", type="money", mode="calculated", provides="capital_gain_loss.property_a.loss")
def schedule_d_property_a_loss(context):
    src = embedded("If (c) is more than (b), subtract (b) from (c)")
    b = field(context, "ca.source_documents.2025_540_d.page_1.field_4", type="money")
    c = field(context, "ca.source_documents.2025_540_d.page_1.field_5", type="money")
    if b is None and c is None:
        return no_value(evidence=[src])
    b = field(context, "ca.source_documents.2025_540_d.page_1.field_4", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_540_d.page_1.field_5", type="money", blank="zero")
    if c > b:
        return value(c - b, evidence=[src])
    return no_value(evidence=[src])


@field_rule(target="ca.source_documents.2025_540_d.page_1.field_7", type="money", mode="calculated", provides="capital_gain_loss.property_a.gain")
def schedule_d_property_a_gain(context):
    src = embedded("If (b) is more than (c), subtract (c) from (b)")
    b = field(context, "ca.source_documents.2025_540_d.page_1.field_4", type="money")
    c = field(context, "ca.source_documents.2025_540_d.page_1.field_5", type="money")
    if b is None and c is None:
        return no_value(evidence=[src])
    b = field(context, "ca.source_documents.2025_540_d.page_1.field_4", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_540_d.page_1.field_5", type="money", blank="zero")
    if b > c:
        return value(b - c, evidence=[src])
    return no_value(evidence=[src])


@field_rule(target="ca.source_documents.2025_540_d.page_1.field_8", type="text", mode="user_entry")
def schedule_d_property_b_description(context):
    v = fact(context, "capital_gain_loss.property_b.description", type="text", label="Property B description", description="Describe the asset you sold or exchanged (example: 100 shares of Z Co.)")
    return value(v, evidence=[embedded("(a) Description of property (example: 100 shares of “Z” Co.)"), instruction("ca.source_documents.2025_540_d_instructions.section_0006", "Describe the asset you sold or exchanged.")])


@field_rule(target="ca.source_documents.2025_540_d.page_1.field_9", type="money", mode="user_entry")
def schedule_d_property_b_sales_price(context):
    v = fact(context, "capital_gain_loss.property_b.sales_price", type="money", label="Property B sales price", description="Gross or net sales price of property B")
    return value(v, evidence=[embedded("(b) Sales price"), instruction("ca.source_documents.2025_540_d_instructions.section_0006", "Enter in this column either the gross sales price or the net sales price.")])


@field_rule(target="ca.source_documents.2025_540_d.page_1.field_10", type="money", mode="user_entry")
def schedule_d_property_b_cost_basis(context):
    v = fact(context, "capital_gain_loss.property_b.cost_basis", type="money", label="Property B cost or other basis", description="Cost or adjusted basis of property B for California purposes")
    return value(v, evidence=[embedded("(c) Cost or other basis"), instruction("ca.source_documents.2025_540_d_instructions.section_0006", "Enter the cost or adjusted\nbasis of the asset for California purposes.")])


@field_rule(target="ca.source_documents.2025_540_d.page_1.field_11", type="money", mode="calculated", provides="capital_gain_loss.property_b.loss")
def schedule_d_property_b_loss(context):
    src = embedded("If (c) is more than (b), subtract (b) from (c)")
    b = field(context, "ca.source_documents.2025_540_d.page_1.field_9", type="money")
    c = field(context, "ca.source_documents.2025_540_d.page_1.field_10", type="money")
    if b is None and c is None:
        return no_value(evidence=[src])
    b = field(context, "ca.source_documents.2025_540_d.page_1.field_9", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_540_d.page_1.field_10", type="money", blank="zero")
    if c > b:
        return value(c - b, evidence=[src])
    return no_value(evidence=[src])


@field_rule(target="ca.source_documents.2025_540_d.page_1.field_12", type="money", mode="calculated", provides="capital_gain_loss.property_b.gain")
def schedule_d_property_b_gain(context):
    src = embedded("If (b) is more than (c), subtract (c) from (b)")
    b = field(context, "ca.source_documents.2025_540_d.page_1.field_9", type="money")
    c = field(context, "ca.source_documents.2025_540_d.page_1.field_10", type="money")
    if b is None and c is None:
        return no_value(evidence=[src])
    b = field(context, "ca.source_documents.2025_540_d.page_1.field_9", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_540_d.page_1.field_10", type="money", blank="zero")
    if b > c:
        return value(b - c, evidence=[src])
    return no_value(evidence=[src])


@field_rule(target="ca.source_documents.2025_540_d.page_1.field_13", type="text", mode="user_entry")
def schedule_d_property_c_description(context):
    v = fact(context, "capital_gain_loss.property_c.description", type="text", label="Property C description", description="Describe the asset you sold or exchanged (example: 100 shares of Z Co.)")
    return value(v, evidence=[embedded("(a) Description of property (example: 100 shares of “Z” Co.)"), instruction("ca.source_documents.2025_540_d_instructions.section_0006", "Describe the asset you sold or exchanged.")])


@field_rule(target="ca.source_documents.2025_540_d.page_1.field_14", type="money", mode="user_entry")
def schedule_d_property_c_sales_price(context):
    v = fact(context, "capital_gain_loss.property_c.sales_price", type="money", label="Property C sales price", description="Gross or net sales price of property C")
    return value(v, evidence=[embedded("(b) Sales price"), instruction("ca.source_documents.2025_540_d_instructions.section_0006", "Enter in this column either the gross sales price or the net sales price.")])


@field_rule(target="ca.source_documents.2025_540_d.page_1.field_15", type="money", mode="user_entry")
def schedule_d_property_c_cost_basis(context):
    v = fact(context, "capital_gain_loss.property_c.cost_basis", type="money", label="Property C cost or other basis", description="Cost or adjusted basis of property C for California purposes")
    return value(v, evidence=[embedded("(c) Cost or other basis"), instruction("ca.source_documents.2025_540_d_instructions.section_0006", "Enter the cost or adjusted\nbasis of the asset for California purposes.")])


@field_rule(target="ca.source_documents.2025_540_d.page_1.field_16", type="money", mode="calculated", provides="capital_gain_loss.property_c.loss")
def schedule_d_property_c_loss(context):
    src = embedded("If (c) is more than (b), subtract (b) from (c)")
    b = field(context, "ca.source_documents.2025_540_d.page_1.field_14", type="money")
    c = field(context, "ca.source_documents.2025_540_d.page_1.field_15", type="money")
    if b is None and c is None:
        return no_value(evidence=[src])
    b = field(context, "ca.source_documents.2025_540_d.page_1.field_14", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_540_d.page_1.field_15", type="money", blank="zero")
    if c > b:
        return value(c - b, evidence=[src])
    return no_value(evidence=[src])


@field_rule(target="ca.source_documents.2025_540_d.page_1.field_17", type="money", mode="calculated", provides="capital_gain_loss.property_c.gain")
def schedule_d_property_c_gain(context):
    src = embedded("If (b) is more than (c), subtract (c) from (b)")
    b = field(context, "ca.source_documents.2025_540_d.page_1.field_14", type="money")
    c = field(context, "ca.source_documents.2025_540_d.page_1.field_15", type="money")
    if b is None and c is None:
        return no_value(evidence=[src])
    b = field(context, "ca.source_documents.2025_540_d.page_1.field_14", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_540_d.page_1.field_15", type="money", blank="zero")
    if b > c:
        return value(b - c, evidence=[src])
    return no_value(evidence=[src])

@field_rule(target="ca.source_documents.2025_540_d.page_1.field_18", type="text", mode="user_entry")
def schedule_d_property_d_description(context):
    v = fact(context, "capital_gain_loss.property_d.description", type="text", label="Property D description", description="Describe the asset you sold or exchanged (example: 100 shares of Z Co.)")
    return value(v, evidence=[embedded("(a) Description of property (example: 100 shares of “Z” Co.)"), instruction("ca.source_documents.2025_540_d_instructions.section_0006", "Describe the asset you sold or exchanged.")])


@field_rule(target="ca.source_documents.2025_540_d.page_1.field_19", type="money", mode="user_entry")
def schedule_d_property_d_sales_price(context):
    v = fact(context, "capital_gain_loss.property_d.sales_price", type="money", label="Property D sales price", description="Gross or net sales price of property D")
    return value(v, evidence=[embedded("(b) Sales price"), instruction("ca.source_documents.2025_540_d_instructions.section_0006", "Enter in this column either the gross sales price or the net sales price.")])


@field_rule(target="ca.source_documents.2025_540_d.page_1.field_20", type="money", mode="user_entry")
def schedule_d_property_d_cost_basis(context):
    v = fact(context, "capital_gain_loss.property_d.cost_basis", type="money", label="Property D cost or other basis", description="Cost or adjusted basis of property D for California purposes")
    return value(v, evidence=[embedded("(c) Cost or other basis"), instruction("ca.source_documents.2025_540_d_instructions.section_0006", "Enter the cost or adjusted\nbasis of the asset for California purposes.")])


@field_rule(target="ca.source_documents.2025_540_d.page_1.field_21", type="money", mode="calculated", provides="capital_gain_loss.property_d.loss")
def schedule_d_property_d_loss(context):
    src = embedded("If (c) is more than (b), subtract (b) from (c)")
    b = field(context, "ca.source_documents.2025_540_d.page_1.field_19", type="money")
    c = field(context, "ca.source_documents.2025_540_d.page_1.field_20", type="money")
    if b is None and c is None:
        return no_value(evidence=[src])
    b = field(context, "ca.source_documents.2025_540_d.page_1.field_19", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_540_d.page_1.field_20", type="money", blank="zero")
    if c > b:
        return value(c - b, evidence=[src])
    return no_value(evidence=[src])


@field_rule(target="ca.source_documents.2025_540_d.page_1.field_22", type="money", mode="calculated", provides="capital_gain_loss.property_d.gain")
def schedule_d_property_d_gain(context):
    src = embedded("If (b) is more than (c), subtract (c) from (b)")
    b = field(context, "ca.source_documents.2025_540_d.page_1.field_19", type="money")
    c = field(context, "ca.source_documents.2025_540_d.page_1.field_20", type="money")
    if b is None and c is None:
        return no_value(evidence=[src])
    b = field(context, "ca.source_documents.2025_540_d.page_1.field_19", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_540_d.page_1.field_20", type="money", blank="zero")
    if b > c:
        return value(b - c, evidence=[src])
    return no_value(evidence=[src])


@field_rule(target="ca.source_documents.2025_540_d.page_1.field_23", type="text", mode="user_entry")
def schedule_d_property_e_description(context):
    v = fact(context, "capital_gain_loss.property_e.description", type="text", label="Property E description", description="Describe the asset you sold or exchanged (example: 100 shares of Z Co.)")
    return value(v, evidence=[embedded("(a) Description of property (example: 100 shares of “Z” Co.)"), instruction("ca.source_documents.2025_540_d_instructions.section_0006", "Describe the asset you sold or exchanged.")])


@field_rule(target="ca.source_documents.2025_540_d.page_1.field_24", type="money", mode="user_entry")
def schedule_d_property_e_sales_price(context):
    v = fact(context, "capital_gain_loss.property_e.sales_price", type="money", label="Property E sales price", description="Gross or net sales price of property E")
    return value(v, evidence=[embedded("(b) Sales price"), instruction("ca.source_documents.2025_540_d_instructions.section_0006", "Enter in this column either the gross sales price or the net sales price.")])


@field_rule(target="ca.source_documents.2025_540_d.page_1.field_25", type="money", mode="user_entry")
def schedule_d_property_e_cost_basis(context):
    v = fact(context, "capital_gain_loss.property_e.cost_basis", type="money", label="Property E cost or other basis", description="Cost or adjusted basis of property E for California purposes")
    return value(v, evidence=[embedded("(c) Cost or other basis"), instruction("ca.source_documents.2025_540_d_instructions.section_0006", "Enter the cost or adjusted\nbasis of the asset for California purposes.")])


@field_rule(target="ca.source_documents.2025_540_d.page_1.field_26", type="money", mode="calculated", provides="capital_gain_loss.property_e.loss")
def schedule_d_property_e_loss(context):
    src = embedded("If (c) is more than (b), subtract (b) from (c)")
    b = field(context, "ca.source_documents.2025_540_d.page_1.field_24", type="money")
    c = field(context, "ca.source_documents.2025_540_d.page_1.field_25", type="money")
    if b is None and c is None:
        return no_value(evidence=[src])
    b = field(context, "ca.source_documents.2025_540_d.page_1.field_24", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_540_d.page_1.field_25", type="money", blank="zero")
    if c > b:
        return value(c - b, evidence=[src])
    return no_value(evidence=[src])


@field_rule(target="ca.source_documents.2025_540_d.page_1.field_27", type="money", mode="calculated", provides="capital_gain_loss.property_e.gain")
def schedule_d_property_e_gain(context):
    src = embedded("If (b) is more than (c), subtract (c) from (b)")
    b = field(context, "ca.source_documents.2025_540_d.page_1.field_24", type="money")
    c = field(context, "ca.source_documents.2025_540_d.page_1.field_25", type="money")
    if b is None and c is None:
        return no_value(evidence=[src])
    b = field(context, "ca.source_documents.2025_540_d.page_1.field_24", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_540_d.page_1.field_25", type="money", blank="zero")
    if b > c:
        return value(b - c, evidence=[src])
    return no_value(evidence=[src])


@field_rule(target="ca.source_documents.2025_540_d.page_1.field_28", type="text", mode="user_entry")
def schedule_d_property_f_description(context):
    v = fact(context, "capital_gain_loss.property_f.description", type="text", label="Property F description", description="Describe the asset you sold or exchanged (example: 100 shares of Z Co.)")
    return value(v, evidence=[embedded("(a) Description of property (example: 100 shares of “Z” Co.)"), instruction("ca.source_documents.2025_540_d_instructions.section_0006", "Describe the asset you sold or exchanged.")])


@field_rule(target="ca.source_documents.2025_540_d.page_1.field_29", type="money", mode="user_entry")
def schedule_d_property_f_sales_price(context):
    v = fact(context, "capital_gain_loss.property_f.sales_price", type="money", label="Property F sales price", description="Gross or net sales price of property F")
    return value(v, evidence=[embedded("(b) Sales price"), instruction("ca.source_documents.2025_540_d_instructions.section_0006", "Enter in this column either the gross sales price or the net sales price.")])


@field_rule(target="ca.source_documents.2025_540_d.page_1.field_30", type="money", mode="user_entry")
def schedule_d_property_f_cost_basis(context):
    v = fact(context, "capital_gain_loss.property_f.cost_basis", type="money", label="Property F cost or other basis", description="Cost or adjusted basis of property F for California purposes")
    return value(v, evidence=[embedded("(c) Cost or other basis"), instruction("ca.source_documents.2025_540_d_instructions.section_0006", "Enter the cost or adjusted\nbasis of the asset for California purposes.")])


@field_rule(target="ca.source_documents.2025_540_d.page_1.field_31", type="money", mode="calculated", provides="capital_gain_loss.property_f.loss")
def schedule_d_property_f_loss(context):
    src = embedded("If (c) is more than (b), subtract (b) from (c)")
    b = field(context, "ca.source_documents.2025_540_d.page_1.field_29", type="money")
    c = field(context, "ca.source_documents.2025_540_d.page_1.field_30", type="money")
    if b is None and c is None:
        return no_value(evidence=[src])
    b = field(context, "ca.source_documents.2025_540_d.page_1.field_29", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_540_d.page_1.field_30", type="money", blank="zero")
    if c > b:
        return value(c - b, evidence=[src])
    return no_value(evidence=[src])


@field_rule(target="ca.source_documents.2025_540_d.page_1.field_32", type="money", mode="calculated", provides="capital_gain_loss.property_f.gain")
def schedule_d_property_f_gain(context):
    src = embedded("If (b) is more than (c), subtract (c) from (b)")
    b = field(context, "ca.source_documents.2025_540_d.page_1.field_29", type="money")
    c = field(context, "ca.source_documents.2025_540_d.page_1.field_30", type="money")
    if b is None and c is None:
        return no_value(evidence=[src])
    b = field(context, "ca.source_documents.2025_540_d.page_1.field_29", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_540_d.page_1.field_30", type="money", blank="zero")
    if b > c:
        return value(b - c, evidence=[src])
    return no_value(evidence=[src])

@field_rule(target="ca.source_documents.2025_540_d.page_2.field_1", type="text", mode="user_entry")
def schedule_d_property_g_description(context):
    v = fact(context, "capital_gain_loss.property_g.description", type="text", label="Property G description", description="Describe the asset you sold or exchanged (example: 100 shares of Z Co.)")
    return value(v, evidence=[embedded("(a) Description of property (example: 100 shares of “Z” Co.)"), instruction("ca.source_documents.2025_540_d_instructions.section_0006", "Describe the asset you sold or exchanged.")])


@field_rule(target="ca.source_documents.2025_540_d.page_2.field_2", type="money", mode="user_entry")
def schedule_d_property_g_sales_price(context):
    v = fact(context, "capital_gain_loss.property_g.sales_price", type="money", label="Property G sales price", description="Gross or net sales price of property G")
    return value(v, evidence=[embedded("(b) Sales price"), instruction("ca.source_documents.2025_540_d_instructions.section_0006", "Enter in this column either the gross sales price or the net sales price.")])


@field_rule(target="ca.source_documents.2025_540_d.page_2.field_3", type="money", mode="user_entry")
def schedule_d_property_g_cost_basis(context):
    v = fact(context, "capital_gain_loss.property_g.cost_basis", type="money", label="Property G cost or other basis", description="Cost or adjusted basis of property G for California purposes")
    return value(v, evidence=[embedded("(c) Cost or other basis"), instruction("ca.source_documents.2025_540_d_instructions.section_0006", "Enter the cost or adjusted\nbasis of the asset for California purposes.")])


@field_rule(target="ca.source_documents.2025_540_d.page_2.field_4", type="money", mode="calculated", provides="capital_gain_loss.property_g.loss")
def schedule_d_property_g_loss(context):
    src = embedded("If (c) is more than (b), subtract (b) from (c)")
    b = field(context, "ca.source_documents.2025_540_d.page_2.field_2", type="money")
    c = field(context, "ca.source_documents.2025_540_d.page_2.field_3", type="money")
    if b is None and c is None:
        return no_value(evidence=[src])
    b = field(context, "ca.source_documents.2025_540_d.page_2.field_2", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_540_d.page_2.field_3", type="money", blank="zero")
    if c > b:
        return value(c - b, evidence=[src])
    return no_value(evidence=[src])


@field_rule(target="ca.source_documents.2025_540_d.page_2.field_5", type="money", mode="calculated", provides="capital_gain_loss.property_g.gain")
def schedule_d_property_g_gain(context):
    src = embedded("If (b) is more than (c), subtract (c) from (b)")
    b = field(context, "ca.source_documents.2025_540_d.page_2.field_2", type="money")
    c = field(context, "ca.source_documents.2025_540_d.page_2.field_3", type="money")
    if b is None and c is None:
        return no_value(evidence=[src])
    b = field(context, "ca.source_documents.2025_540_d.page_2.field_2", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_540_d.page_2.field_3", type="money", blank="zero")
    if b > c:
        return value(b - c, evidence=[src])
    return no_value(evidence=[src])


@field_rule(target="ca.source_documents.2025_540_d.page_2.field_6", type="text", mode="user_entry")
def schedule_d_property_h_description(context):
    v = fact(context, "capital_gain_loss.property_h.description", type="text", label="Property H description", description="Describe the asset you sold or exchanged (example: 100 shares of Z Co.)")
    return value(v, evidence=[embedded("(a) Description of property (example: 100 shares of “Z” Co.)"), instruction("ca.source_documents.2025_540_d_instructions.section_0006", "Describe the asset you sold or exchanged.")])


@field_rule(target="ca.source_documents.2025_540_d.page_2.field_7", type="money", mode="user_entry")
def schedule_d_property_h_sales_price(context):
    v = fact(context, "capital_gain_loss.property_h.sales_price", type="money", label="Property H sales price", description="Gross or net sales price of property H")
    return value(v, evidence=[embedded("(b) Sales price"), instruction("ca.source_documents.2025_540_d_instructions.section_0006", "Enter in this column either the gross sales price or the net sales price.")])


@field_rule(target="ca.source_documents.2025_540_d.page_2.field_8", type="money", mode="user_entry")
def schedule_d_property_h_cost_basis(context):
    v = fact(context, "capital_gain_loss.property_h.cost_basis", type="money", label="Property H cost or other basis", description="Cost or adjusted basis of property H for California purposes")
    return value(v, evidence=[embedded("(c) Cost or other basis"), instruction("ca.source_documents.2025_540_d_instructions.section_0006", "Enter the cost or adjusted\nbasis of the asset for California purposes.")])


@field_rule(target="ca.source_documents.2025_540_d.page_2.field_9", type="money", mode="calculated", provides="capital_gain_loss.property_h.loss")
def schedule_d_property_h_loss(context):
    src = embedded("If (c) is more than (b), subtract (b) from (c)")
    b = field(context, "ca.source_documents.2025_540_d.page_2.field_7", type="money")
    c = field(context, "ca.source_documents.2025_540_d.page_2.field_8", type="money")
    if b is None and c is None:
        return no_value(evidence=[src])
    b = field(context, "ca.source_documents.2025_540_d.page_2.field_7", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_540_d.page_2.field_8", type="money", blank="zero")
    if c > b:
        return value(c - b, evidence=[src])
    return no_value(evidence=[src])


@field_rule(target="ca.source_documents.2025_540_d.page_2.field_10", type="money", mode="calculated", provides="capital_gain_loss.property_h.gain")
def schedule_d_property_h_gain(context):
    src = embedded("If (b) is more than (c), subtract (c) from (b)")
    b = field(context, "ca.source_documents.2025_540_d.page_2.field_7", type="money")
    c = field(context, "ca.source_documents.2025_540_d.page_2.field_8", type="money")
    if b is None and c is None:
        return no_value(evidence=[src])
    b = field(context, "ca.source_documents.2025_540_d.page_2.field_7", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_540_d.page_2.field_8", type="money", blank="zero")
    if b > c:
        return value(b - c, evidence=[src])
    return no_value(evidence=[src])


@field_rule(target="ca.source_documents.2025_540_d.page_2.field_11", type="text", mode="user_entry")
def schedule_d_property_i_description(context):
    v = fact(context, "capital_gain_loss.property_i.description", type="text", label="Property I description", description="Describe the asset you sold or exchanged (example: 100 shares of Z Co.)")
    return value(v, evidence=[embedded("(a) Description of property (example: 100 shares of “Z” Co.)"), instruction("ca.source_documents.2025_540_d_instructions.section_0006", "Describe the asset you sold or exchanged.")])


@field_rule(target="ca.source_documents.2025_540_d.page_2.field_12", type="money", mode="user_entry")
def schedule_d_property_i_sales_price(context):
    v = fact(context, "capital_gain_loss.property_i.sales_price", type="money", label="Property I sales price", description="Gross or net sales price of property I")
    return value(v, evidence=[embedded("(b) Sales price"), instruction("ca.source_documents.2025_540_d_instructions.section_0006", "Enter in this column either the gross sales price or the net sales price.")])


@field_rule(target="ca.source_documents.2025_540_d.page_2.field_13", type="money", mode="user_entry")
def schedule_d_property_i_cost_basis(context):
    v = fact(context, "capital_gain_loss.property_i.cost_basis", type="money", label="Property I cost or other basis", description="Cost or adjusted basis of property I for California purposes")
    return value(v, evidence=[embedded("(c) Cost or other basis"), instruction("ca.source_documents.2025_540_d_instructions.section_0006", "Enter the cost or adjusted\nbasis of the asset for California purposes.")])


@field_rule(target="ca.source_documents.2025_540_d.page_2.field_14", type="money", mode="calculated", provides="capital_gain_loss.property_i.loss")
def schedule_d_property_i_loss(context):
    src = embedded("If (c) is more than (b), subtract (b) from (c)")
    b = field(context, "ca.source_documents.2025_540_d.page_2.field_12", type="money")
    c = field(context, "ca.source_documents.2025_540_d.page_2.field_13", type="money")
    if b is None and c is None:
        return no_value(evidence=[src])
    b = field(context, "ca.source_documents.2025_540_d.page_2.field_12", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_540_d.page_2.field_13", type="money", blank="zero")
    if c > b:
        return value(c - b, evidence=[src])
    return no_value(evidence=[src])


@field_rule(target="ca.source_documents.2025_540_d.page_2.field_15", type="money", mode="calculated", provides="capital_gain_loss.property_i.gain")
def schedule_d_property_i_gain(context):
    src = embedded("If (b) is more than (c), subtract (c) from (b)")
    b = field(context, "ca.source_documents.2025_540_d.page_2.field_12", type="money")
    c = field(context, "ca.source_documents.2025_540_d.page_2.field_13", type="money")
    if b is None and c is None:
        return no_value(evidence=[src])
    b = field(context, "ca.source_documents.2025_540_d.page_2.field_12", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_540_d.page_2.field_13", type="money", blank="zero")
    if b > c:
        return value(b - c, evidence=[src])
    return no_value(evidence=[src])

@field_rule(target="ca.source_documents.2025_540_d.page_2.field_16", type="text", mode="user_entry")
def schedule_d_property_j_description(context):
    v = fact(context, "capital_gain_loss.property_j.description", type="text", label="Property J description", description="Describe the asset you sold or exchanged (example: 100 shares of Z Co.)")
    return value(v, evidence=[embedded("(a) Description of property (example: 100 shares of “Z” Co.)"), instruction("ca.source_documents.2025_540_d_instructions.section_0006", "Describe the asset you sold or exchanged.")])


@field_rule(target="ca.source_documents.2025_540_d.page_2.field_17", type="money", mode="user_entry")
def schedule_d_property_j_sales_price(context):
    v = fact(context, "capital_gain_loss.property_j.sales_price", type="money", label="Property J sales price", description="Gross or net sales price of property J")
    return value(v, evidence=[embedded("(b) Sales price"), instruction("ca.source_documents.2025_540_d_instructions.section_0006", "Enter in this column either the gross sales price or the net sales price.")])


@field_rule(target="ca.source_documents.2025_540_d.page_2.field_18", type="money", mode="user_entry")
def schedule_d_property_j_cost_basis(context):
    v = fact(context, "capital_gain_loss.property_j.cost_basis", type="money", label="Property J cost or other basis", description="Cost or adjusted basis of property J for California purposes")
    return value(v, evidence=[embedded("(c) Cost or other basis"), instruction("ca.source_documents.2025_540_d_instructions.section_0006", "Enter the cost or adjusted\nbasis of the asset for California purposes.")])


@field_rule(target="ca.source_documents.2025_540_d.page_2.field_19", type="money", mode="calculated", provides="capital_gain_loss.property_j.loss")
def schedule_d_property_j_loss(context):
    src = embedded("If (c) is more than (b), subtract (b) from (c)")
    b = field(context, "ca.source_documents.2025_540_d.page_2.field_17", type="money")
    c = field(context, "ca.source_documents.2025_540_d.page_2.field_18", type="money")
    if b is None and c is None:
        return no_value(evidence=[src])
    b = field(context, "ca.source_documents.2025_540_d.page_2.field_17", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_540_d.page_2.field_18", type="money", blank="zero")
    if c > b:
        return value(c - b, evidence=[src])
    return no_value(evidence=[src])


@field_rule(target="ca.source_documents.2025_540_d.page_2.field_20", type="money", mode="calculated", provides="capital_gain_loss.property_j.gain")
def schedule_d_property_j_gain(context):
    src = embedded("If (b) is more than (c), subtract (c) from (b)")
    b = field(context, "ca.source_documents.2025_540_d.page_2.field_17", type="money")
    c = field(context, "ca.source_documents.2025_540_d.page_2.field_18", type="money")
    if b is None and c is None:
        return no_value(evidence=[src])
    b = field(context, "ca.source_documents.2025_540_d.page_2.field_17", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_540_d.page_2.field_18", type="money", blank="zero")
    if b > c:
        return value(b - c, evidence=[src])
    return no_value(evidence=[src])


@field_rule(target="ca.source_documents.2025_540_d.page_2.field_21", type="text", mode="user_entry")
def schedule_d_property_k_description(context):
    v = fact(context, "capital_gain_loss.property_k.description", type="text", label="Property K description", description="Describe the asset you sold or exchanged (example: 100 shares of Z Co.)")
    return value(v, evidence=[embedded("(a) Description of property (example: 100 shares of “Z” Co.)"), instruction("ca.source_documents.2025_540_d_instructions.section_0006", "Describe the asset you sold or exchanged.")])


@field_rule(target="ca.source_documents.2025_540_d.page_2.field_22", type="money", mode="user_entry")
def schedule_d_property_k_sales_price(context):
    v = fact(context, "capital_gain_loss.property_k.sales_price", type="money", label="Property K sales price", description="Gross or net sales price of property K")
    return value(v, evidence=[embedded("(b) Sales price"), instruction("ca.source_documents.2025_540_d_instructions.section_0006", "Enter in this column either the gross sales price or the net sales price.")])


@field_rule(target="ca.source_documents.2025_540_d.page_2.field_23", type="money", mode="user_entry")
def schedule_d_property_k_cost_basis(context):
    v = fact(context, "capital_gain_loss.property_k.cost_basis", type="money", label="Property K cost or other basis", description="Cost or adjusted basis of property K for California purposes")
    return value(v, evidence=[embedded("(c) Cost or other basis"), instruction("ca.source_documents.2025_540_d_instructions.section_0006", "Enter the cost or adjusted\nbasis of the asset for California purposes.")])


@field_rule(target="ca.source_documents.2025_540_d.page_2.field_24", type="money", mode="calculated", provides="capital_gain_loss.property_k.loss")
def schedule_d_property_k_loss(context):
    src = embedded("If (c) is more than (b), subtract (b) from (c)")
    b = field(context, "ca.source_documents.2025_540_d.page_2.field_22", type="money")
    c = field(context, "ca.source_documents.2025_540_d.page_2.field_23", type="money")
    if b is None and c is None:
        return no_value(evidence=[src])
    b = field(context, "ca.source_documents.2025_540_d.page_2.field_22", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_540_d.page_2.field_23", type="money", blank="zero")
    if c > b:
        return value(c - b, evidence=[src])
    return no_value(evidence=[src])


@field_rule(target="ca.source_documents.2025_540_d.page_2.field_25", type="money", mode="calculated", provides="capital_gain_loss.property_k.gain")
def schedule_d_property_k_gain(context):
    src = embedded("If (b) is more than (c), subtract (c) from (b)")
    b = field(context, "ca.source_documents.2025_540_d.page_2.field_22", type="money")
    c = field(context, "ca.source_documents.2025_540_d.page_2.field_23", type="money")
    if b is None and c is None:
        return no_value(evidence=[src])
    b = field(context, "ca.source_documents.2025_540_d.page_2.field_22", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_540_d.page_2.field_23", type="money", blank="zero")
    if b > c:
        return value(b - c, evidence=[src])
    return no_value(evidence=[src])


@field_rule(target="ca.source_documents.2025_540_d.page_2.field_26", type="text", mode="user_entry")
def schedule_d_property_l_description(context):
    v = fact(context, "capital_gain_loss.property_l.description", type="text", label="Property L description", description="Describe the asset you sold or exchanged (example: 100 shares of Z Co.)")
    return value(v, evidence=[embedded("(a) Description of property (example: 100 shares of “Z” Co.)"), instruction("ca.source_documents.2025_540_d_instructions.section_0006", "Describe the asset you sold or exchanged.")])


@field_rule(target="ca.source_documents.2025_540_d.page_2.field_27", type="money", mode="user_entry")
def schedule_d_property_l_sales_price(context):
    v = fact(context, "capital_gain_loss.property_l.sales_price", type="money", label="Property L sales price", description="Gross or net sales price of property L")
    return value(v, evidence=[embedded("(b) Sales price"), instruction("ca.source_documents.2025_540_d_instructions.section_0006", "Enter in this column either the gross sales price or the net sales price.")])


@field_rule(target="ca.source_documents.2025_540_d.page_2.field_28", type="money", mode="user_entry")
def schedule_d_property_l_cost_basis(context):
    v = fact(context, "capital_gain_loss.property_l.cost_basis", type="money", label="Property L cost or other basis", description="Cost or adjusted basis of property L for California purposes")
    return value(v, evidence=[embedded("(c) Cost or other basis"), instruction("ca.source_documents.2025_540_d_instructions.section_0006", "Enter the cost or adjusted\nbasis of the asset for California purposes.")])


@field_rule(target="ca.source_documents.2025_540_d.page_2.field_29", type="money", mode="calculated", provides="capital_gain_loss.property_l.loss")
def schedule_d_property_l_loss(context):
    src = embedded("If (c) is more than (b), subtract (b) from (c)")
    b = field(context, "ca.source_documents.2025_540_d.page_2.field_27", type="money")
    c = field(context, "ca.source_documents.2025_540_d.page_2.field_28", type="money")
    if b is None and c is None:
        return no_value(evidence=[src])
    b = field(context, "ca.source_documents.2025_540_d.page_2.field_27", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_540_d.page_2.field_28", type="money", blank="zero")
    if c > b:
        return value(c - b, evidence=[src])
    return no_value(evidence=[src])


@field_rule(target="ca.source_documents.2025_540_d.page_2.field_30", type="money", mode="calculated", provides="capital_gain_loss.property_l.gain")
def schedule_d_property_l_gain(context):
    src = embedded("If (b) is more than (c), subtract (c) from (b)")
    b = field(context, "ca.source_documents.2025_540_d.page_2.field_27", type="money")
    c = field(context, "ca.source_documents.2025_540_d.page_2.field_28", type="money")
    if b is None and c is None:
        return no_value(evidence=[src])
    b = field(context, "ca.source_documents.2025_540_d.page_2.field_27", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_540_d.page_2.field_28", type="money", blank="zero")
    if b > c:
        return value(b - c, evidence=[src])
    return no_value(evidence=[src])

@field_rule(target="ca.source_documents.2025_540_d.page_2.field_31", type="text", mode="user_entry")
def schedule_d_property_m_description(context):
    v = fact(context, "capital_gain_loss.property_m.description", type="text", label="Property M description", description="Describe the asset you sold or exchanged (example: 100 shares of Z Co.)")
    return value(v, evidence=[embedded("(a) Description of property (example: 100 shares of “Z” Co.)"), instruction("ca.source_documents.2025_540_d_instructions.section_0006", "Describe the asset you sold or exchanged.")])


@field_rule(target="ca.source_documents.2025_540_d.page_2.field_32", type="money", mode="user_entry")
def schedule_d_property_m_sales_price(context):
    v = fact(context, "capital_gain_loss.property_m.sales_price", type="money", label="Property M sales price", description="Gross or net sales price of property M")
    return value(v, evidence=[embedded("(b) Sales price"), instruction("ca.source_documents.2025_540_d_instructions.section_0006", "Enter in this column either the gross sales price or the net sales price.")])


@field_rule(target="ca.source_documents.2025_540_d.page_2.field_33", type="money", mode="user_entry")
def schedule_d_property_m_cost_basis(context):
    v = fact(context, "capital_gain_loss.property_m.cost_basis", type="money", label="Property M cost or other basis", description="Cost or adjusted basis of property M for California purposes")
    return value(v, evidence=[embedded("(c) Cost or other basis"), instruction("ca.source_documents.2025_540_d_instructions.section_0006", "Enter the cost or adjusted\nbasis of the asset for California purposes.")])


@field_rule(target="ca.source_documents.2025_540_d.page_2.field_34", type="money", mode="calculated", provides="capital_gain_loss.property_m.loss")
def schedule_d_property_m_loss(context):
    src = embedded("If (c) is more than (b), subtract (b) from (c)")
    b = field(context, "ca.source_documents.2025_540_d.page_2.field_32", type="money")
    c = field(context, "ca.source_documents.2025_540_d.page_2.field_33", type="money")
    if b is None and c is None:
        return no_value(evidence=[src])
    b = field(context, "ca.source_documents.2025_540_d.page_2.field_32", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_540_d.page_2.field_33", type="money", blank="zero")
    if c > b:
        return value(c - b, evidence=[src])
    return no_value(evidence=[src])


@field_rule(target="ca.source_documents.2025_540_d.page_2.field_35", type="money", mode="calculated", provides="capital_gain_loss.property_m.gain")
def schedule_d_property_m_gain(context):
    src = embedded("If (b) is more than (c), subtract (c) from (b)")
    b = field(context, "ca.source_documents.2025_540_d.page_2.field_32", type="money")
    c = field(context, "ca.source_documents.2025_540_d.page_2.field_33", type="money")
    if b is None and c is None:
        return no_value(evidence=[src])
    b = field(context, "ca.source_documents.2025_540_d.page_2.field_32", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_540_d.page_2.field_33", type="money", blank="zero")
    if b > c:
        return value(b - c, evidence=[src])
    return no_value(evidence=[src])


@field_rule(target="ca.source_documents.2025_540_d.page_3.field_1", type="text", mode="user_entry")
def schedule_d_property_n_description(context):
    v = fact(context, "capital_gain_loss.property_n.description", type="text", label="Property N description", description="Describe the asset you sold or exchanged (example: 100 shares of Z Co.)")
    return value(v, evidence=[embedded("(a) Description of property (example: 100 shares of “Z” Co.)"), instruction("ca.source_documents.2025_540_d_instructions.section_0006", "Describe the asset you sold or exchanged.")])


@field_rule(target="ca.source_documents.2025_540_d.page_3.field_2", type="money", mode="user_entry")
def schedule_d_property_n_sales_price(context):
    v = fact(context, "capital_gain_loss.property_n.sales_price", type="money", label="Property N sales price", description="Gross or net sales price of property N")
    return value(v, evidence=[embedded("(b) Sales price"), instruction("ca.source_documents.2025_540_d_instructions.section_0006", "Enter in this column either the gross sales price or the net sales price.")])


@field_rule(target="ca.source_documents.2025_540_d.page_3.field_3", type="money", mode="user_entry")
def schedule_d_property_n_cost_basis(context):
    v = fact(context, "capital_gain_loss.property_n.cost_basis", type="money", label="Property N cost or other basis", description="Cost or adjusted basis of property N for California purposes")
    return value(v, evidence=[embedded("(c) Cost or other basis"), instruction("ca.source_documents.2025_540_d_instructions.section_0006", "Enter the cost or adjusted\nbasis of the asset for California purposes.")])


@field_rule(target="ca.source_documents.2025_540_d.page_3.field_4", type="money", mode="calculated", provides="capital_gain_loss.property_n.loss")
def schedule_d_property_n_loss(context):
    src = embedded("If (c) is more than (b), subtract (b) from (c)")
    b = field(context, "ca.source_documents.2025_540_d.page_3.field_2", type="money")
    c = field(context, "ca.source_documents.2025_540_d.page_3.field_3", type="money")
    if b is None and c is None:
        return no_value(evidence=[src])
    b = field(context, "ca.source_documents.2025_540_d.page_3.field_2", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_540_d.page_3.field_3", type="money", blank="zero")
    if c > b:
        return value(c - b, evidence=[src])
    return no_value(evidence=[src])


@field_rule(target="ca.source_documents.2025_540_d.page_3.field_5", type="money", mode="calculated", provides="capital_gain_loss.property_n.gain")
def schedule_d_property_n_gain(context):
    src = embedded("If (b) is more than (c), subtract (c) from (b)")
    b = field(context, "ca.source_documents.2025_540_d.page_3.field_2", type="money")
    c = field(context, "ca.source_documents.2025_540_d.page_3.field_3", type="money")
    if b is None and c is None:
        return no_value(evidence=[src])
    b = field(context, "ca.source_documents.2025_540_d.page_3.field_2", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_540_d.page_3.field_3", type="money", blank="zero")
    if b > c:
        return value(b - c, evidence=[src])
    return no_value(evidence=[src])


@field_rule(target="ca.source_documents.2025_540_d.page_3.field_6", type="text", mode="user_entry")
def schedule_d_property_o_description(context):
    v = fact(context, "capital_gain_loss.property_o.description", type="text", label="Property O description", description="Describe the asset you sold or exchanged (example: 100 shares of Z Co.)")
    return value(v, evidence=[embedded("(a) Description of property (example: 100 shares of “Z” Co.)"), instruction("ca.source_documents.2025_540_d_instructions.section_0006", "Describe the asset you sold or exchanged.")])


@field_rule(target="ca.source_documents.2025_540_d.page_3.field_7", type="money", mode="user_entry")
def schedule_d_property_o_sales_price(context):
    v = fact(context, "capital_gain_loss.property_o.sales_price", type="money", label="Property O sales price", description="Gross or net sales price of property O")
    return value(v, evidence=[embedded("(b) Sales price"), instruction("ca.source_documents.2025_540_d_instructions.section_0006", "Enter in this column either the gross sales price or the net sales price.")])


@field_rule(target="ca.source_documents.2025_540_d.page_3.field_8", type="money", mode="user_entry")
def schedule_d_property_o_cost_basis(context):
    v = fact(context, "capital_gain_loss.property_o.cost_basis", type="money", label="Property O cost or other basis", description="Cost or adjusted basis of property O for California purposes")
    return value(v, evidence=[embedded("(c) Cost or other basis"), instruction("ca.source_documents.2025_540_d_instructions.section_0006", "Enter the cost or adjusted\nbasis of the asset for California purposes.")])


@field_rule(target="ca.source_documents.2025_540_d.page_3.field_9", type="money", mode="calculated", provides="capital_gain_loss.property_o.loss")
def schedule_d_property_o_loss(context):
    src = embedded("If (c) is more than (b), subtract (b) from (c)")
    b = field(context, "ca.source_documents.2025_540_d.page_3.field_7", type="money")
    c = field(context, "ca.source_documents.2025_540_d.page_3.field_8", type="money")
    if b is None and c is None:
        return no_value(evidence=[src])
    b = field(context, "ca.source_documents.2025_540_d.page_3.field_7", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_540_d.page_3.field_8", type="money", blank="zero")
    if c > b:
        return value(c - b, evidence=[src])
    return no_value(evidence=[src])


@field_rule(target="ca.source_documents.2025_540_d.page_3.field_10", type="money", mode="calculated", provides="capital_gain_loss.property_o.gain")
def schedule_d_property_o_gain(context):
    src = embedded("If (b) is more than (c), subtract (c) from (b)")
    b = field(context, "ca.source_documents.2025_540_d.page_3.field_7", type="money")
    c = field(context, "ca.source_documents.2025_540_d.page_3.field_8", type="money")
    if b is None and c is None:
        return no_value(evidence=[src])
    b = field(context, "ca.source_documents.2025_540_d.page_3.field_7", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_540_d.page_3.field_8", type="money", blank="zero")
    if b > c:
        return value(b - c, evidence=[src])
    return no_value(evidence=[src])

@field_rule(target="ca.source_documents.2025_540_d.page_3.field_11", type="text", mode="user_entry")
def schedule_d_property_p_description(context):
    v = fact(context, "capital_gain_loss.property_p.description", type="text", label="Property P description", description="Describe the asset you sold or exchanged (example: 100 shares of Z Co.)")
    return value(v, evidence=[embedded("(a) Description of property (example: 100 shares of “Z” Co.)"), instruction("ca.source_documents.2025_540_d_instructions.section_0006", "Describe the asset you sold or exchanged.")])


@field_rule(target="ca.source_documents.2025_540_d.page_3.field_12", type="money", mode="user_entry")
def schedule_d_property_p_sales_price(context):
    v = fact(context, "capital_gain_loss.property_p.sales_price", type="money", label="Property P sales price", description="Gross or net sales price of property P")
    return value(v, evidence=[embedded("(b) Sales price"), instruction("ca.source_documents.2025_540_d_instructions.section_0006", "Enter in this column either the gross sales price or the net sales price.")])


@field_rule(target="ca.source_documents.2025_540_d.page_3.field_13", type="money", mode="user_entry")
def schedule_d_property_p_cost_basis(context):
    v = fact(context, "capital_gain_loss.property_p.cost_basis", type="money", label="Property P cost or other basis", description="Cost or adjusted basis of property P for California purposes")
    return value(v, evidence=[embedded("(c) Cost or other basis"), instruction("ca.source_documents.2025_540_d_instructions.section_0006", "Enter the cost or adjusted\nbasis of the asset for California purposes.")])


@field_rule(target="ca.source_documents.2025_540_d.page_3.field_14", type="money", mode="calculated", provides="capital_gain_loss.property_p.loss")
def schedule_d_property_p_loss(context):
    src = embedded("If (c) is more than (b), subtract (b) from (c)")
    b = field(context, "ca.source_documents.2025_540_d.page_3.field_12", type="money")
    c = field(context, "ca.source_documents.2025_540_d.page_3.field_13", type="money")
    if b is None and c is None:
        return no_value(evidence=[src])
    b = field(context, "ca.source_documents.2025_540_d.page_3.field_12", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_540_d.page_3.field_13", type="money", blank="zero")
    if c > b:
        return value(c - b, evidence=[src])
    return no_value(evidence=[src])


@field_rule(target="ca.source_documents.2025_540_d.page_3.field_15", type="money", mode="calculated", provides="capital_gain_loss.property_p.gain")
def schedule_d_property_p_gain(context):
    src = embedded("If (b) is more than (c), subtract (c) from (b)")
    b = field(context, "ca.source_documents.2025_540_d.page_3.field_12", type="money")
    c = field(context, "ca.source_documents.2025_540_d.page_3.field_13", type="money")
    if b is None and c is None:
        return no_value(evidence=[src])
    b = field(context, "ca.source_documents.2025_540_d.page_3.field_12", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_540_d.page_3.field_13", type="money", blank="zero")
    if b > c:
        return value(b - c, evidence=[src])
    return no_value(evidence=[src])


@field_rule(target="ca.source_documents.2025_540_d.page_3.field_16", type="text", mode="user_entry")
def schedule_d_property_q_description(context):
    v = fact(context, "capital_gain_loss.property_q.description", type="text", label="Property Q description", description="Describe the asset you sold or exchanged (example: 100 shares of Z Co.)")
    return value(v, evidence=[embedded("(a) Description of property (example: 100 shares of “Z” Co.)"), instruction("ca.source_documents.2025_540_d_instructions.section_0006", "Describe the asset you sold or exchanged.")])


@field_rule(target="ca.source_documents.2025_540_d.page_3.field_17", type="money", mode="user_entry")
def schedule_d_property_q_sales_price(context):
    v = fact(context, "capital_gain_loss.property_q.sales_price", type="money", label="Property Q sales price", description="Gross or net sales price of property Q")
    return value(v, evidence=[embedded("(b) Sales price"), instruction("ca.source_documents.2025_540_d_instructions.section_0006", "Enter in this column either the gross sales price or the net sales price.")])


@field_rule(target="ca.source_documents.2025_540_d.page_3.field_18", type="money", mode="user_entry")
def schedule_d_property_q_cost_basis(context):
    v = fact(context, "capital_gain_loss.property_q.cost_basis", type="money", label="Property Q cost or other basis", description="Cost or adjusted basis of property Q for California purposes")
    return value(v, evidence=[embedded("(c) Cost or other basis"), instruction("ca.source_documents.2025_540_d_instructions.section_0006", "Enter the cost or adjusted\nbasis of the asset for California purposes.")])


@field_rule(target="ca.source_documents.2025_540_d.page_3.field_19", type="money", mode="calculated", provides="capital_gain_loss.property_q.loss")
def schedule_d_property_q_loss(context):
    src = embedded("If (c) is more than (b), subtract (b) from (c)")
    b = field(context, "ca.source_documents.2025_540_d.page_3.field_17", type="money")
    c = field(context, "ca.source_documents.2025_540_d.page_3.field_18", type="money")
    if b is None and c is None:
        return no_value(evidence=[src])
    b = field(context, "ca.source_documents.2025_540_d.page_3.field_17", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_540_d.page_3.field_18", type="money", blank="zero")
    if c > b:
        return value(c - b, evidence=[src])
    return no_value(evidence=[src])


@field_rule(target="ca.source_documents.2025_540_d.page_3.field_20", type="money", mode="calculated", provides="capital_gain_loss.property_q.gain")
def schedule_d_property_q_gain(context):
    src = embedded("If (b) is more than (c), subtract (c) from (b)")
    b = field(context, "ca.source_documents.2025_540_d.page_3.field_17", type="money")
    c = field(context, "ca.source_documents.2025_540_d.page_3.field_18", type="money")
    if b is None and c is None:
        return no_value(evidence=[src])
    b = field(context, "ca.source_documents.2025_540_d.page_3.field_17", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_540_d.page_3.field_18", type="money", blank="zero")
    if b > c:
        return value(b - c, evidence=[src])
    return no_value(evidence=[src])


@field_rule(target="ca.source_documents.2025_540_d.page_3.field_21", type="text", mode="user_entry")
def schedule_d_property_r_description(context):
    v = fact(context, "capital_gain_loss.property_r.description", type="text", label="Property R description", description="Describe the asset you sold or exchanged (example: 100 shares of Z Co.)")
    return value(v, evidence=[embedded("(a) Description of property (example: 100 shares of “Z” Co.)"), instruction("ca.source_documents.2025_540_d_instructions.section_0006", "Describe the asset you sold or exchanged.")])


@field_rule(target="ca.source_documents.2025_540_d.page_3.field_22", type="money", mode="user_entry")
def schedule_d_property_r_sales_price(context):
    v = fact(context, "capital_gain_loss.property_r.sales_price", type="money", label="Property R sales price", description="Gross or net sales price of property R")
    return value(v, evidence=[embedded("(b) Sales price"), instruction("ca.source_documents.2025_540_d_instructions.section_0006", "Enter in this column either the gross sales price or the net sales price.")])


@field_rule(target="ca.source_documents.2025_540_d.page_3.field_23", type="money", mode="user_entry")
def schedule_d_property_r_cost_basis(context):
    v = fact(context, "capital_gain_loss.property_r.cost_basis", type="money", label="Property R cost or other basis", description="Cost or adjusted basis of property R for California purposes")
    return value(v, evidence=[embedded("(c) Cost or other basis"), instruction("ca.source_documents.2025_540_d_instructions.section_0006", "Enter the cost or adjusted\nbasis of the asset for California purposes.")])


@field_rule(target="ca.source_documents.2025_540_d.page_3.field_24", type="money", mode="calculated", provides="capital_gain_loss.property_r.loss")
def schedule_d_property_r_loss(context):
    src = embedded("If (c) is more than (b), subtract (b) from (c)")
    b = field(context, "ca.source_documents.2025_540_d.page_3.field_22", type="money")
    c = field(context, "ca.source_documents.2025_540_d.page_3.field_23", type="money")
    if b is None and c is None:
        return no_value(evidence=[src])
    b = field(context, "ca.source_documents.2025_540_d.page_3.field_22", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_540_d.page_3.field_23", type="money", blank="zero")
    if c > b:
        return value(c - b, evidence=[src])
    return no_value(evidence=[src])


@field_rule(target="ca.source_documents.2025_540_d.page_3.field_25", type="money", mode="calculated", provides="capital_gain_loss.property_r.gain")
def schedule_d_property_r_gain(context):
    src = embedded("If (b) is more than (c), subtract (c) from (b)")
    b = field(context, "ca.source_documents.2025_540_d.page_3.field_22", type="money")
    c = field(context, "ca.source_documents.2025_540_d.page_3.field_23", type="money")
    if b is None and c is None:
        return no_value(evidence=[src])
    b = field(context, "ca.source_documents.2025_540_d.page_3.field_22", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_540_d.page_3.field_23", type="money", blank="zero")
    if b > c:
        return value(b - c, evidence=[src])
    return no_value(evidence=[src])

@field_rule(target="ca.source_documents.2025_540_d.page_3.field_26", type="text", mode="user_entry")
def schedule_d_property_s_description(context):
    v = fact(context, "capital_gain_loss.property_s.description", type="text", label="Property S description", description="Describe the asset you sold or exchanged (example: 100 shares of Z Co.)")
    return value(v, evidence=[embedded("(a) Description of property (example: 100 shares of “Z” Co.)"), instruction("ca.source_documents.2025_540_d_instructions.section_0006", "Describe the asset you sold or exchanged.")])


@field_rule(target="ca.source_documents.2025_540_d.page_3.field_27", type="money", mode="user_entry")
def schedule_d_property_s_sales_price(context):
    v = fact(context, "capital_gain_loss.property_s.sales_price", type="money", label="Property S sales price", description="Gross or net sales price of property S")
    return value(v, evidence=[embedded("(b) Sales price"), instruction("ca.source_documents.2025_540_d_instructions.section_0006", "Enter in this column either the gross sales price or the net sales price.")])


@field_rule(target="ca.source_documents.2025_540_d.page_3.field_28", type="money", mode="user_entry")
def schedule_d_property_s_cost_basis(context):
    v = fact(context, "capital_gain_loss.property_s.cost_basis", type="money", label="Property S cost or other basis", description="Cost or adjusted basis of property S for California purposes")
    return value(v, evidence=[embedded("(c) Cost or other basis"), instruction("ca.source_documents.2025_540_d_instructions.section_0006", "Enter the cost or adjusted\nbasis of the asset for California purposes.")])


@field_rule(target="ca.source_documents.2025_540_d.page_3.field_29", type="money", mode="calculated", provides="capital_gain_loss.property_s.loss")
def schedule_d_property_s_loss(context):
    src = embedded("If (c) is more than (b), subtract (b) from (c)")
    b = field(context, "ca.source_documents.2025_540_d.page_3.field_27", type="money")
    c = field(context, "ca.source_documents.2025_540_d.page_3.field_28", type="money")
    if b is None and c is None:
        return no_value(evidence=[src])
    b = field(context, "ca.source_documents.2025_540_d.page_3.field_27", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_540_d.page_3.field_28", type="money", blank="zero")
    if c > b:
        return value(c - b, evidence=[src])
    return no_value(evidence=[src])


@field_rule(target="ca.source_documents.2025_540_d.page_3.field_30", type="money", mode="calculated", provides="capital_gain_loss.property_s.gain")
def schedule_d_property_s_gain(context):
    src = embedded("If (b) is more than (c), subtract (c) from (b)")
    b = field(context, "ca.source_documents.2025_540_d.page_3.field_27", type="money")
    c = field(context, "ca.source_documents.2025_540_d.page_3.field_28", type="money")
    if b is None and c is None:
        return no_value(evidence=[src])
    b = field(context, "ca.source_documents.2025_540_d.page_3.field_27", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_540_d.page_3.field_28", type="money", blank="zero")
    if b > c:
        return value(b - c, evidence=[src])
    return no_value(evidence=[src])


@field_rule(target="ca.source_documents.2025_540_d.page_3.field_31", type="text", mode="user_entry")
def schedule_d_property_t_description(context):
    v = fact(context, "capital_gain_loss.property_t.description", type="text", label="Property T description", description="Describe the asset you sold or exchanged (example: 100 shares of Z Co.)")
    return value(v, evidence=[embedded("(a) Description of property (example: 100 shares of “Z” Co.)"), instruction("ca.source_documents.2025_540_d_instructions.section_0006", "Describe the asset you sold or exchanged.")])


@field_rule(target="ca.source_documents.2025_540_d.page_3.field_32", type="money", mode="user_entry")
def schedule_d_property_t_sales_price(context):
    v = fact(context, "capital_gain_loss.property_t.sales_price", type="money", label="Property T sales price", description="Gross or net sales price of property T")
    return value(v, evidence=[embedded("(b) Sales price"), instruction("ca.source_documents.2025_540_d_instructions.section_0006", "Enter in this column either the gross sales price or the net sales price.")])


@field_rule(target="ca.source_documents.2025_540_d.page_3.field_33", type="money", mode="user_entry")
def schedule_d_property_t_cost_basis(context):
    v = fact(context, "capital_gain_loss.property_t.cost_basis", type="money", label="Property T cost or other basis", description="Cost or adjusted basis of property T for California purposes")
    return value(v, evidence=[embedded("(c) Cost or other basis"), instruction("ca.source_documents.2025_540_d_instructions.section_0006", "Enter the cost or adjusted\nbasis of the asset for California purposes.")])


@field_rule(target="ca.source_documents.2025_540_d.page_3.field_34", type="money", mode="calculated", provides="capital_gain_loss.property_t.loss")
def schedule_d_property_t_loss(context):
    src = embedded("If (c) is more than (b), subtract (b) from (c)")
    b = field(context, "ca.source_documents.2025_540_d.page_3.field_32", type="money")
    c = field(context, "ca.source_documents.2025_540_d.page_3.field_33", type="money")
    if b is None and c is None:
        return no_value(evidence=[src])
    b = field(context, "ca.source_documents.2025_540_d.page_3.field_32", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_540_d.page_3.field_33", type="money", blank="zero")
    if c > b:
        return value(c - b, evidence=[src])
    return no_value(evidence=[src])


@field_rule(target="ca.source_documents.2025_540_d.page_3.field_35", type="money", mode="calculated", provides="capital_gain_loss.property_t.gain")
def schedule_d_property_t_gain(context):
    src = embedded("If (b) is more than (c), subtract (c) from (b)")
    b = field(context, "ca.source_documents.2025_540_d.page_3.field_32", type="money")
    c = field(context, "ca.source_documents.2025_540_d.page_3.field_33", type="money")
    if b is None and c is None:
        return no_value(evidence=[src])
    b = field(context, "ca.source_documents.2025_540_d.page_3.field_32", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_540_d.page_3.field_33", type="money", blank="zero")
    if b > c:
        return value(b - c, evidence=[src])
    return no_value(evidence=[src])


@field_rule(target="ca.source_documents.2025_540_d.page_4.field_1", type="text", mode="user_entry")
def schedule_d_property_u_description(context):
    v = fact(context, "capital_gain_loss.property_u.description", type="text", label="Property U description", description="Describe the asset you sold or exchanged (example: 100 shares of Z Co.)")
    return value(v, evidence=[embedded("(a) Description of property (example: 100 shares of “Z” Co.)"), instruction("ca.source_documents.2025_540_d_instructions.section_0006", "Describe the asset you sold or exchanged.")])


@field_rule(target="ca.source_documents.2025_540_d.page_4.field_2", type="money", mode="user_entry")
def schedule_d_property_u_sales_price(context):
    v = fact(context, "capital_gain_loss.property_u.sales_price", type="money", label="Property U sales price", description="Gross or net sales price of property U")
    return value(v, evidence=[embedded("(b) Sales price"), instruction("ca.source_documents.2025_540_d_instructions.section_0006", "Enter in this column either the gross sales price or the net sales price.")])


@field_rule(target="ca.source_documents.2025_540_d.page_4.field_3", type="money", mode="user_entry")
def schedule_d_property_u_cost_basis(context):
    v = fact(context, "capital_gain_loss.property_u.cost_basis", type="money", label="Property U cost or other basis", description="Cost or adjusted basis of property U for California purposes")
    return value(v, evidence=[embedded("(c) Cost or other basis"), instruction("ca.source_documents.2025_540_d_instructions.section_0006", "Enter the cost or adjusted\nbasis of the asset for California purposes.")])


@field_rule(target="ca.source_documents.2025_540_d.page_4.field_4", type="money", mode="calculated", provides="capital_gain_loss.property_u.loss")
def schedule_d_property_u_loss(context):
    src = embedded("If (c) is more than (b), subtract (b) from (c)")
    b = field(context, "ca.source_documents.2025_540_d.page_4.field_2", type="money")
    c = field(context, "ca.source_documents.2025_540_d.page_4.field_3", type="money")
    if b is None and c is None:
        return no_value(evidence=[src])
    b = field(context, "ca.source_documents.2025_540_d.page_4.field_2", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_540_d.page_4.field_3", type="money", blank="zero")
    if c > b:
        return value(c - b, evidence=[src])
    return no_value(evidence=[src])


@field_rule(target="ca.source_documents.2025_540_d.page_4.field_5", type="money", mode="calculated", provides="capital_gain_loss.property_u.gain")
def schedule_d_property_u_gain(context):
    src = embedded("If (b) is more than (c), subtract (c) from (b)")
    b = field(context, "ca.source_documents.2025_540_d.page_4.field_2", type="money")
    c = field(context, "ca.source_documents.2025_540_d.page_4.field_3", type="money")
    if b is None and c is None:
        return no_value(evidence=[src])
    b = field(context, "ca.source_documents.2025_540_d.page_4.field_2", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_540_d.page_4.field_3", type="money", blank="zero")
    if b > c:
        return value(b - c, evidence=[src])
    return no_value(evidence=[src])

@field_rule(target="ca.source_documents.2025_540_d.page_4.field_6", type="text", mode="user_entry")
def schedule_d_property_v_description(context):
    v = fact(context, "capital_gain_loss.property_v.description", type="text", label="Property V description", description="Describe the asset you sold or exchanged (example: 100 shares of Z Co.)")
    return value(v, evidence=[embedded("(a) Description of property (example: 100 shares of “Z” Co.)"), instruction("ca.source_documents.2025_540_d_instructions.section_0006", "Describe the asset you sold or exchanged.")])


@field_rule(target="ca.source_documents.2025_540_d.page_4.field_7", type="money", mode="user_entry")
def schedule_d_property_v_sales_price(context):
    v = fact(context, "capital_gain_loss.property_v.sales_price", type="money", label="Property V sales price", description="Gross or net sales price of property V")
    return value(v, evidence=[embedded("(b) Sales price"), instruction("ca.source_documents.2025_540_d_instructions.section_0006", "Enter in this column either the gross sales price or the net sales price.")])


@field_rule(target="ca.source_documents.2025_540_d.page_4.field_8", type="money", mode="user_entry")
def schedule_d_property_v_cost_basis(context):
    v = fact(context, "capital_gain_loss.property_v.cost_basis", type="money", label="Property V cost or other basis", description="Cost or adjusted basis of property V for California purposes")
    return value(v, evidence=[embedded("(c) Cost or other basis"), instruction("ca.source_documents.2025_540_d_instructions.section_0006", "Enter the cost or adjusted\nbasis of the asset for California purposes.")])


@field_rule(target="ca.source_documents.2025_540_d.page_4.field_9", type="money", mode="calculated", provides="capital_gain_loss.property_v.loss")
def schedule_d_property_v_loss(context):
    src = embedded("If (c) is more than (b), subtract (b) from (c)")
    b = field(context, "ca.source_documents.2025_540_d.page_4.field_7", type="money")
    c = field(context, "ca.source_documents.2025_540_d.page_4.field_8", type="money")
    if b is None and c is None:
        return no_value(evidence=[src])
    b = field(context, "ca.source_documents.2025_540_d.page_4.field_7", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_540_d.page_4.field_8", type="money", blank="zero")
    if c > b:
        return value(c - b, evidence=[src])
    return no_value(evidence=[src])


@field_rule(target="ca.source_documents.2025_540_d.page_4.field_10", type="money", mode="calculated", provides="capital_gain_loss.property_v.gain")
def schedule_d_property_v_gain(context):
    src = embedded("If (b) is more than (c), subtract (c) from (b)")
    b = field(context, "ca.source_documents.2025_540_d.page_4.field_7", type="money")
    c = field(context, "ca.source_documents.2025_540_d.page_4.field_8", type="money")
    if b is None and c is None:
        return no_value(evidence=[src])
    b = field(context, "ca.source_documents.2025_540_d.page_4.field_7", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_540_d.page_4.field_8", type="money", blank="zero")
    if b > c:
        return value(b - c, evidence=[src])
    return no_value(evidence=[src])

@field_rule(
    target="ca.source_documents.2025_540_d.page_4.field_11",
    type="money",
    mode="user_entry",
)
def capital_gain_loss_schedule_k1_loss(context):
    loss = fact(
        context,
        "capital_gain_loss.schedule_k1.loss",
        type="money",
        label="Net gain or (loss) shown on California Schedule(s) K-1 (100S, 541, 565, and 568) (d) Loss",
    )
    return value(loss, evidence=[embedded("(d) Loss")])


@field_rule(
    target="ca.source_documents.2025_540_d.page_4.field_12",
    type="money",
    mode="user_entry",
)
def capital_gain_loss_schedule_k1_gain(context):
    gain = fact(
        context,
        "capital_gain_loss.schedule_k1.gain",
        type="money",
        label="Net gain or (loss) shown on California Schedule(s) K-1 (100S, 541, 565, and 568) (e) Gain",
    )
    return value(gain, evidence=[embedded("(e) Gain")])


@field_rule(
    target="ca.source_documents.2025_540_d.page_4.field_13",
    type="money",
    mode="user_entry",
)
def capital_gain_loss_capital_gain_distributions(context):
    distributions = fact(
        context,
        "capital_gain_loss.capital_gain_distributions",
        type="money",
        label="Capital gain distributions (federal Form 1099-DIV, box 2a)",
    )
    return value(
        distributions,
        evidence=[
            embedded(
                "3 Capital gain distributions (federal Form 1099-DIV, box 2a) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . ."
            )
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_d.page_4.field_14",
    type="money",
    mode="calculated",
    provides="capital_gain_loss.total_gains",
)
def capital_gain_loss_total_gains(context):
    source = embedded(
        "Total 2025 gains from all sources. Add column (e) amounts of line 1, line 2, and line 3"
    )
    gain_1a = field(
        context, "ca.source_documents.2025_540_d.page_1.field_7", type="money", blank="zero"
    )
    gain_1b = field(
        context, "ca.source_documents.2025_540_d.page_1.field_12", type="money", blank="zero"
    )
    gain_1c = field(
        context, "ca.source_documents.2025_540_d.page_1.field_17", type="money", blank="zero"
    )
    gain_1d = field(
        context, "ca.source_documents.2025_540_d.page_1.field_22", type="money", blank="zero"
    )
    gain_1e = field(
        context, "ca.source_documents.2025_540_d.page_1.field_27", type="money", blank="zero"
    )
    gain_1f = field(
        context, "ca.source_documents.2025_540_d.page_1.field_32", type="money", blank="zero"
    )
    gain_1g = field(
        context, "ca.source_documents.2025_540_d.page_2.field_5", type="money", blank="zero"
    )
    gain_1h = field(
        context, "ca.source_documents.2025_540_d.page_2.field_10", type="money", blank="zero"
    )
    gain_1i = field(
        context, "ca.source_documents.2025_540_d.page_2.field_15", type="money", blank="zero"
    )
    gain_1j = field(
        context, "ca.source_documents.2025_540_d.page_2.field_20", type="money", blank="zero"
    )
    gain_1k = field(
        context, "ca.source_documents.2025_540_d.page_2.field_25", type="money", blank="zero"
    )
    gain_1l = field(
        context, "ca.source_documents.2025_540_d.page_2.field_30", type="money", blank="zero"
    )
    gain_1m = field(
        context, "ca.source_documents.2025_540_d.page_2.field_35", type="money", blank="zero"
    )
    gain_1n = field(
        context, "ca.source_documents.2025_540_d.page_3.field_5", type="money", blank="zero"
    )
    gain_1o = field(
        context, "ca.source_documents.2025_540_d.page_3.field_10", type="money", blank="zero"
    )
    gain_1p = field(
        context, "ca.source_documents.2025_540_d.page_3.field_15", type="money", blank="zero"
    )
    gain_1q = field(
        context, "ca.source_documents.2025_540_d.page_3.field_20", type="money", blank="zero"
    )
    gain_1r = field(
        context, "ca.source_documents.2025_540_d.page_3.field_25", type="money", blank="zero"
    )
    gain_1s = field(
        context, "ca.source_documents.2025_540_d.page_3.field_30", type="money", blank="zero"
    )
    gain_1t = field(
        context, "ca.source_documents.2025_540_d.page_3.field_35", type="money", blank="zero"
    )
    gain_1u = field(
        context, "ca.source_documents.2025_540_d.page_4.field_5", type="money", blank="zero"
    )
    gain_1v = field(
        context, "ca.source_documents.2025_540_d.page_4.field_10", type="money", blank="zero"
    )
    line_2_gain = field(
        context, "ca.source_documents.2025_540_d.page_4.field_12", type="money", blank="zero"
    )
    line_3 = field(
        context, "ca.source_documents.2025_540_d.page_4.field_13", type="money", blank="zero"
    )
    total_gains = sum([
        gain_1a,
        gain_1b,
        gain_1c,
        gain_1d,
        gain_1e,
        gain_1f,
        gain_1g,
        gain_1h,
        gain_1i,
        gain_1j,
        gain_1k,
        gain_1l,
        gain_1m,
        gain_1n,
        gain_1o,
        gain_1p,
        gain_1q,
        gain_1r,
        gain_1s,
        gain_1t,
        gain_1u,
        gain_1v,
        line_2_gain,
        line_3,
    ])
    # Upstream FTB 3805E capital installment gains (non-Sec-1231) and Schedule D-1 net Sec 1231 gains
    is_sec1231_inst = fact(
        context,
        "installment_sale.is_section_1231_property",
        type="boolean",
        label="Is the installment sale property IRC Section 1231 trade or business property?",
    )
    if not is_sec1231_inst:
        inst_26 = semantic_value(context, "installment_sale.installment_sale_gain_after_recapture", type="money", blank="zero")
        inst_37 = semantic_value(context, "installment_sale.related_party_installment_sale_gain_after_recapture", type="money", blank="zero")
        if inst_26 > dollars(0):
            total_gains = total_gains + inst_26
        if inst_37 > dollars(0):
            total_gains = total_gains + inst_37
    sec1231_gain = semantic_value(context, "net_irc_section_1231_gain", type="money")
    if sec1231_gain is None:
        sec1231_gain = semantic_value(context, "section_1231_gain_or_loss", type="money")
    if sec1231_gain is not None and sec1231_gain > dollars(0):
        total_gains = total_gains + sec1231_gain
    return value(total_gains, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540_d.page_4.field_15",
    type="money",
    mode="calculated",
    provides="capital_gain_loss.current_year_loss",
)
def capital_gain_loss_current_year_loss(context):
    source = embedded("2025 loss. Add column (d) amounts of line 1 and line 2.")
    loss_1a = field(
        context, "ca.source_documents.2025_540_d.page_1.field_6", type="money", blank="zero"
    )
    loss_1b = field(
        context, "ca.source_documents.2025_540_d.page_1.field_11", type="money", blank="zero"
    )
    loss_1c = field(
        context, "ca.source_documents.2025_540_d.page_1.field_16", type="money", blank="zero"
    )
    loss_1d = field(
        context, "ca.source_documents.2025_540_d.page_1.field_21", type="money", blank="zero"
    )
    loss_1e = field(
        context, "ca.source_documents.2025_540_d.page_1.field_26", type="money", blank="zero"
    )
    loss_1f = field(
        context, "ca.source_documents.2025_540_d.page_1.field_31", type="money", blank="zero"
    )
    loss_1g = field(
        context, "ca.source_documents.2025_540_d.page_2.field_4", type="money", blank="zero"
    )
    loss_1h = field(
        context, "ca.source_documents.2025_540_d.page_2.field_9", type="money", blank="zero"
    )
    loss_1i = field(
        context, "ca.source_documents.2025_540_d.page_2.field_14", type="money", blank="zero"
    )
    loss_1j = field(
        context, "ca.source_documents.2025_540_d.page_2.field_19", type="money", blank="zero"
    )
    loss_1k = field(
        context, "ca.source_documents.2025_540_d.page_2.field_24", type="money", blank="zero"
    )
    loss_1l = field(
        context, "ca.source_documents.2025_540_d.page_2.field_29", type="money", blank="zero"
    )
    loss_1m = field(
        context, "ca.source_documents.2025_540_d.page_2.field_34", type="money", blank="zero"
    )
    loss_1n = field(
        context, "ca.source_documents.2025_540_d.page_3.field_4", type="money", blank="zero"
    )
    loss_1o = field(
        context, "ca.source_documents.2025_540_d.page_3.field_9", type="money", blank="zero"
    )
    loss_1p = field(
        context, "ca.source_documents.2025_540_d.page_3.field_14", type="money", blank="zero"
    )
    loss_1q = field(
        context, "ca.source_documents.2025_540_d.page_3.field_19", type="money", blank="zero"
    )
    loss_1r = field(
        context, "ca.source_documents.2025_540_d.page_3.field_24", type="money", blank="zero"
    )
    loss_1s = field(
        context, "ca.source_documents.2025_540_d.page_3.field_29", type="money", blank="zero"
    )
    loss_1t = field(
        context, "ca.source_documents.2025_540_d.page_3.field_34", type="money", blank="zero"
    )
    loss_1u = field(
        context, "ca.source_documents.2025_540_d.page_4.field_4", type="money", blank="zero"
    )
    loss_1v = field(
        context, "ca.source_documents.2025_540_d.page_4.field_9", type="money", blank="zero"
    )
    line_2_loss = field(
        context, "ca.source_documents.2025_540_d.page_4.field_11", type="money", blank="zero"
    )
    total_loss = sum([
        loss_1a,
        loss_1b,
        loss_1c,
        loss_1d,
        loss_1e,
        loss_1f,
        loss_1g,
        loss_1h,
        loss_1i,
        loss_1j,
        loss_1k,
        loss_1l,
        loss_1m,
        loss_1n,
        loss_1o,
        loss_1p,
        loss_1q,
        loss_1r,
        loss_1s,
        loss_1t,
        loss_1u,
        loss_1v,
        line_2_loss,
    ])
    return value(total_loss, evidence=[source])

@field_rule(
    target="ca.source_documents.2025_540_d.page_4.field_16",
    type="money",
    mode="user_entry",
)
def capital_gain_loss_prior_year_loss_carryover(context):
    carryover = fact(
        context,
        "capital_gain_loss.prior_year_loss_carryover",
        type="money",
        label="California capital loss carryover from 2024",
        description="Enter your California capital loss carryover amount from 2024 as a positive amount (recalculated as if you resided in California for all prior years if applicable).",
    )
    return value(
        carryover,
        evidence=[
            embedded("6 California capital loss carryover from 2024, if any. See instructions"),
            instruction(
                "ca.source_documents.2025_540_d_instructions.section_0006",
                "Enter your California\ncapital loss carryover amount from 2024 on line 6.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_d.page_4.field_17",
    type="money",
    mode="calculated",
    provides="capital_gain_loss.total_loss",
)
def capital_gain_loss_total_loss(context):
    source = embedded("7 Total 2025 loss. Add line 5 and line 6")
    line_5 = field(
        context,
        "ca.source_documents.2025_540_d.page_4.field_15",
        type="money",
        blank="zero",
    )
    line_6 = field(
        context,
        "ca.source_documents.2025_540_d.page_4.field_16",
        type="money",
        blank="zero",
    )
    return value(line_5 + line_6, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540_d.page_4.field_18",
    type="money",
    mode="calculated",
    provides="capital_gain_loss.net_gain_or_loss",
)
def capital_gain_loss_net_gain_or_loss(context):
    form_source = embedded(
        "8 Net gain or (loss). Combine line 4 and line 7. If a loss, go to line 9. If a gain, go to line 10"
    )
    instr_source = instruction(
        "ca.source_documents.2025_540_d_instructions.section_0006",
        "If the amount on line 4 is more than the amount on line 7, subtract line 7 from line 4. Enter the diﬀerence as a gain on\nline 8.\n\nIf the amount on line 7 is more than the amount on line 4, subtract line 4 from line 7 and enter the diﬀerence as a\nnegative number on line 8.",
    )
    line_4 = field(
        context,
        "ca.source_documents.2025_540_d.page_4.field_14",
        type="money",
        blank="zero",
    )
    line_7 = field(
        context,
        "ca.source_documents.2025_540_d.page_4.field_17",
        type="money",
        blank="zero",
    )
    if line_4 == dollars(0) and line_7 == dollars(0):
        # A reported sale at basis has a real zero result, unlike an unused schedule.
        for proceeds in (
            field(context, "ca.source_documents.2025_540_d.page_1.field_4", type="money"),
            field(context, "ca.source_documents.2025_540_d.page_1.field_9", type="money"),
            field(context, "ca.source_documents.2025_540_d.page_1.field_14", type="money"),
            field(context, "ca.source_documents.2025_540_d.page_1.field_19", type="money"),
            field(context, "ca.source_documents.2025_540_d.page_1.field_24", type="money"),
            field(context, "ca.source_documents.2025_540_d.page_1.field_29", type="money"),
            field(context, "ca.source_documents.2025_540_d.page_2.field_2", type="money"),
            field(context, "ca.source_documents.2025_540_d.page_2.field_7", type="money"),
            field(context, "ca.source_documents.2025_540_d.page_2.field_12", type="money"),
            field(context, "ca.source_documents.2025_540_d.page_2.field_17", type="money"),
            field(context, "ca.source_documents.2025_540_d.page_2.field_22", type="money"),
            field(context, "ca.source_documents.2025_540_d.page_2.field_27", type="money"),
            field(context, "ca.source_documents.2025_540_d.page_2.field_32", type="money"),
            field(context, "ca.source_documents.2025_540_d.page_3.field_2", type="money"),
            field(context, "ca.source_documents.2025_540_d.page_3.field_7", type="money"),
            field(context, "ca.source_documents.2025_540_d.page_3.field_12", type="money"),
            field(context, "ca.source_documents.2025_540_d.page_3.field_17", type="money"),
            field(context, "ca.source_documents.2025_540_d.page_3.field_22", type="money"),
            field(context, "ca.source_documents.2025_540_d.page_3.field_27", type="money"),
            field(context, "ca.source_documents.2025_540_d.page_3.field_32", type="money"),
            field(context, "ca.source_documents.2025_540_d.page_4.field_2", type="money"),
            field(context, "ca.source_documents.2025_540_d.page_4.field_7", type="money"),
        ):
            if proceeds is not None:
                return value(dollars(0), evidence=[form_source, instr_source])
        return no_value(evidence=[form_source, instr_source])
    return value(line_4 - line_7, evidence=[form_source, instr_source])


@field_rule(
    target="ca.source_documents.2025_540_d.page_4.field_19",
    type="money",
    mode="calculated",
    provides="capital_gain_loss.allowable_loss",
)
def capital_gain_loss_allowable_loss(context):
    form_header = embedded("9 If line 8 is a loss, enter the smaller of:")
    form_limit = embedded("b $3,000 ($1,500 if married/RDP filing separately). See instructions")
    instr_source = instruction(
        "ca.source_documents.2025_540_d_instructions.section_0006",
        "If line 8 is a net capital loss, enter the smaller of the loss on line 8 or $3,000 ($1,500 if you are married or an RDP\nﬁling separately).",
    )
    line_8 = field(
        context,
        "ca.source_documents.2025_540_d.page_4.field_18",
        type="money",
    )
    if line_8 is None or line_8 >= dollars(0):
        return no_value(evidence=[form_header, form_limit, instr_source])
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married/RDP filing jointly",
            "married_filing_separately": "Married/RDP filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
        },
    )
    if filing_status is None:
        return no_value(evidence=[form_header, form_limit, instr_source])
    limit = dollars(1500) if filing_status == "married_filing_separately" else dollars(3000)
    return value(min(abs(line_8), limit), evidence=[form_header, form_limit, instr_source])


@field_rule(
    target="ca.source_documents.2025_540_d.page_4.field_20",
    type="money",
    mode="user_entry",
)
def capital_gain_loss_federal_gain_or_loss(context):
    federal_gain_or_loss = fact(
        context,
        "capital_gain_or_loss_federal",
        type="money",
        label="Federal capital gain or (loss) (Form 1040 or 1040-SR, line 7a)",
        description="Enter the gain or (loss) from federal Form 1040 or 1040-SR, line 7a (enter a loss as a negative amount).",
    )
    return value(
        federal_gain_or_loss,
        evidence=[
            embedded("10 Enter the gain or (loss) from federal Form 1040 or 1040-SR, line 7a")
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540_d.page_4.field_21",
    type="money",
    mode="calculated",
    provides="capital_gain_loss.california_gain_or_loss",
)
def capital_gain_loss_california_gain_or_loss(context):
    source = embedded(
        "11 Enter the California gain from line 8 or (loss) from line 9 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . ."
    )
    line_8 = field(
        context,
        "ca.source_documents.2025_540_d.page_4.field_18",
        type="money",
    )
    if line_8 is None:
        return no_value(evidence=[source])
    if line_8 >= dollars(0):
        return value(line_8, evidence=[source])
    line_9 = field(
        context,
        "ca.source_documents.2025_540_d.page_4.field_19",
        type="money",
        blank="zero",
    )
    return value(-line_9, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540_d.page_4.field_22",
    type="money",
    mode="calculated",
    provides="capital_gain_loss.schedule_ca_subtraction",
)
def capital_gain_loss_schedule_ca_subtraction(context):
    source = embedded(
        "Line 12 a . If line 10 is more than line 11, enter the difference here and on Schedule CA (540), Part I, Section A, line 7a, column B."
    )
    line_10 = field(
        context,
        "ca.source_documents.2025_540_d.page_4.field_20",
        type="money",
        blank="zero",
    )
    line_11 = field(
        context,
        "ca.source_documents.2025_540_d.page_4.field_21",
        type="money",
    )
    if line_11 is None:
        return no_value(evidence=[source])
    if line_10 > line_11:
        return value(line_10 - line_11, evidence=[source])
    return no_value(evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540_d.page_4.field_23",
    type="money",
    mode="calculated",
    provides="capital_gain_loss.schedule_ca_addition",
)
def capital_gain_loss_schedule_ca_addition(context):
    source = embedded(
        "Line 12 b . If line 10 is less than line 11, enter the difference here and on Schedule CA (540), Part I, Section A, line 7a, column C."
    )
    line_10 = field(
        context,
        "ca.source_documents.2025_540_d.page_4.field_20",
        type="money",
        blank="zero",
    )
    line_11 = field(
        context,
        "ca.source_documents.2025_540_d.page_4.field_21",
        type="money",
    )
    if line_11 is None:
        return no_value(evidence=[source])
    if line_10 < line_11:
        return value(line_11 - line_10, evidence=[source])
    return no_value(evidence=[source])
