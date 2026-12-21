@field_rule(target='ca.source_documents.2025_540nr_d.page_1.field_1', type='text', mode='copied')
def schedule_d_540nr_taxpayer_name(context):
    evidence = [embedded('Name(s) as shown on return')]
    primary_name = semantic_value(context, 'ca.form540nr.taxpayer.name', type='text')
    if primary_name is None or primary_name == '':
        return no_value(evidence=[embedded('Name(s) as shown on return')])
    filing_status = choice(context, 'filing_status', label='Filing status', options={'single': 'Single', 'married_filing_jointly': 'Married/RDP filing jointly', 'married_filing_separately': 'Married/RDP filing separately', 'head_of_household': 'Head of household', 'qualifying_surviving_spouse': 'Qualifying surviving spouse/RDP'})
    if filing_status == 'married_filing_jointly':
        spouse_first = fact(context, 'spouse_first_name', type='text', label="Spouse's/RDP's first name")
        spouse_middle = fact(context, 'ca.form540nr.spouse.middle_initial', type='text', label="Spouse's/RDP's middle initial")
        spouse_last = fact(context, 'spouse_last_name', type='text', label="Spouse's/RDP's last name")
        spouse_suffix = fact(context, 'ca.form540nr.spouse.suffix', type='text', label="Spouse's/RDP's suffix")
        spouse_name = ''
        if spouse_first is not None and spouse_first != '':
            spouse_name = spouse_first
        if spouse_middle is not None and spouse_middle != '':
            if spouse_name == '':
                spouse_name = spouse_middle
            else:
                spouse_name = spouse_name + ' ' + spouse_middle
        if spouse_last is not None and spouse_last != '':
            if spouse_name == '':
                spouse_name = spouse_last
            else:
                spouse_name = spouse_name + ' ' + spouse_last
        if spouse_suffix is not None and spouse_suffix != '':
            if spouse_name == '':
                spouse_name = spouse_suffix
            else:
                spouse_name = spouse_name + ' ' + spouse_suffix
        if spouse_name != '':
            return value(primary_name + ' and ' + spouse_name, evidence=[embedded('Name(s) as shown on return')])
    return value(primary_name, evidence=[embedded('Name(s) as shown on return')])

@field_rule(target='ca.source_documents.2025_540nr_d.page_1.field_2', type='text', mode='user_entry')
def schedule_d_540nr_taxpayer_ssn(context):
    evidence = [embedded('SSN or ITIN')]
    ssn = fact(context, 'taxpayer_ssn', type='text', label='Your SSN or ITIN')
    if ssn is None or ssn == '':
        return no_value(evidence=[embedded('SSN or ITIN')])
    return value(ssn, evidence=[embedded('SSN or ITIN')])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_3", type="text", mode="user_entry")
def schedule_d_540nr_property_a_description(context):
    desc = fact(context, "capital_gain_loss.property_a.description", type="text", label="Property A description", description="Describe the capital asset you sold or exchanged (line 1a, column (a)).")
    return value(desc, evidence=[embedded("Line 1a. (a) Description of property. Example: 100 shares of \"Z\" Co."), instruction("ca.source_documents.2025_540nr_d_instructions.section_0006", "Column (a) – Description of property. Describe the asset you sold or exchanged.")])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_4", type="money", mode="user_entry")
def schedule_d_540nr_property_a_sales_price(context):
    price = fact(context, "capital_gain_loss.property_a.sales_price", type="money", label="Property A sales price", description="Gross or net sales price of the asset on line 1a.")
    return value(price, evidence=[embedded("Line 1a. (b) Sales price."), instruction("ca.source_documents.2025_540nr_d_instructions.section_0006", "Enter in this column either the gross sales price or the net sales price.")])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_5", type="money", mode="user_entry")
def schedule_d_540nr_property_a_cost_basis(context):
    basis = fact(context, "capital_gain_loss_property_a_cost_or_basis", type="money", label="Property A cost or other basis", description="California cost or adjusted basis of the asset on line 1a.")
    return value(basis, evidence=[embedded("Line 1a. (c) Cost or other basis."), instruction("ca.source_documents.2025_540nr_d_instructions.section_0006", "Enter the cost or adjusted basis of\nthe asset for California purposes.")])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_6", type="money", mode="calculated", provides="capital_gain_loss_property_a_loss")
def schedule_d_540nr_property_a_loss(context):
    src = embedded("Line 1a. (d) Loss. If (c) is more than (b), subtract (b) from (c).")
    raw_b = field(context, "ca.source_documents.2025_540nr_d.page_1.field_4", type="money")
    raw_c = field(context, "ca.source_documents.2025_540nr_d.page_1.field_5", type="money")
    if raw_b is None and raw_c is None:
        return no_value(evidence=[src])
    b = raw_b if raw_b is not None else dollars(0)
    c = raw_c if raw_c is not None else dollars(0)
    if c > b:
        return value(c - b, evidence=[src])
    return no_value(evidence=[src])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_7", type="money", mode="calculated", provides="capital_gain_loss_property_a_gain")
def schedule_d_540nr_property_a_gain(context):
    src = embedded("Line 1a. (e) Gain. If (b) is more than (c), subtract (c) from (b).")
    raw_b = field(context, "ca.source_documents.2025_540nr_d.page_1.field_4", type="money")
    raw_c = field(context, "ca.source_documents.2025_540nr_d.page_1.field_5", type="money")
    if raw_b is None and raw_c is None:
        return no_value(evidence=[src])
    b = raw_b if raw_b is not None else dollars(0)
    c = raw_c if raw_c is not None else dollars(0)
    if b > c:
        return value(b - c, evidence=[src])
    return no_value(evidence=[src])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_8", type="text", mode="user_entry")
def schedule_d_540nr_property_b_description(context):
    desc = fact(context, "capital_gain_loss.property_b.description", type="text", label="Property B description", description="Describe the capital asset you sold or exchanged (line 1b, column (a)).")
    return value(desc, evidence=[embedded("Line 1b. (a) Description of property. Example: 100 shares of \"Z\" Co."), instruction("ca.source_documents.2025_540nr_d_instructions.section_0006", "Column (a) – Description of property. Describe the asset you sold or exchanged.")])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_9", type="money", mode="user_entry")
def schedule_d_540nr_property_b_sales_price(context):
    price = fact(context, "capital_gain_loss.property_b.sales_price", type="money", label="Property B sales price", description="Gross or net sales price of the asset on line 1b.")
    return value(price, evidence=[embedded("Line 1b. (b) Sales price."), instruction("ca.source_documents.2025_540nr_d_instructions.section_0006", "Enter in this column either the gross sales price or the net sales price.")])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_10", type="money", mode="user_entry")
def schedule_d_540nr_property_b_cost_basis(context):
    basis = fact(context, "capital_gain_loss_property_b_cost_or_basis", type="money", label="Property B cost or other basis", description="California cost or adjusted basis of the asset on line 1b.")
    return value(basis, evidence=[embedded("Line 1b. (c) Cost or other basis."), instruction("ca.source_documents.2025_540nr_d_instructions.section_0006", "Enter the cost or adjusted basis of\nthe asset for California purposes.")])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_11", type="money", mode="calculated", provides="capital_gain_loss_property_b_loss")
def schedule_d_540nr_property_b_loss(context):
    src = embedded("Line 1b. (d) Loss. If (c) is more than (b), subtract (b) from (c).")
    raw_b = field(context, "ca.source_documents.2025_540nr_d.page_1.field_9", type="money")
    raw_c = field(context, "ca.source_documents.2025_540nr_d.page_1.field_10", type="money")
    if raw_b is None and raw_c is None:
        return no_value(evidence=[src])
    b = raw_b if raw_b is not None else dollars(0)
    c = raw_c if raw_c is not None else dollars(0)
    if c > b:
        return value(c - b, evidence=[src])
    return no_value(evidence=[src])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_12", type="money", mode="calculated", provides="capital_gain_loss_property_b_gain")
def schedule_d_540nr_property_b_gain(context):
    src = embedded("Line 1b. (e) Gain. If (b) is more than (c), subtract (c) from (b).")
    raw_b = field(context, "ca.source_documents.2025_540nr_d.page_1.field_9", type="money")
    raw_c = field(context, "ca.source_documents.2025_540nr_d.page_1.field_10", type="money")
    if raw_b is None and raw_c is None:
        return no_value(evidence=[src])
    b = raw_b if raw_b is not None else dollars(0)
    c = raw_c if raw_c is not None else dollars(0)
    if b > c:
        return value(b - c, evidence=[src])
    return no_value(evidence=[src])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_13", type="text", mode="user_entry")
def schedule_d_540nr_property_c_description(context):
    desc = fact(context, "capital_gain_loss.property_c.description", type="text", label="Property C description", description="Describe the capital asset you sold or exchanged (line 1c, column (a)).")
    return value(desc, evidence=[embedded("Line 1c. (a) Description of property. Example: 100 shares of \"Z\" Co."), instruction("ca.source_documents.2025_540nr_d_instructions.section_0006", "Column (a) – Description of property. Describe the asset you sold or exchanged.")])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_14", type="money", mode="user_entry")
def schedule_d_540nr_property_c_sales_price(context):
    price = fact(context, "capital_gain_loss.property_c.sales_price", type="money", label="Property C sales price", description="Gross or net sales price of the asset on line 1c.")
    return value(price, evidence=[embedded("Line 1c. (b) Sales price."), instruction("ca.source_documents.2025_540nr_d_instructions.section_0006", "Enter in this column either the gross sales price or the net sales price.")])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_15", type="money", mode="user_entry")
def schedule_d_540nr_property_c_cost_basis(context):
    basis = fact(context, "capital_gain_loss_property_c_cost_or_basis", type="money", label="Property C cost or other basis", description="California cost or adjusted basis of the asset on line 1c.")
    return value(basis, evidence=[embedded("Line 1c. (c) Cost or other basis."), instruction("ca.source_documents.2025_540nr_d_instructions.section_0006", "Enter the cost or adjusted basis of\nthe asset for California purposes.")])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_16", type="money", mode="calculated", provides="capital_gain_loss_property_c_loss")
def schedule_d_540nr_property_c_loss(context):
    src = embedded("Line 1c. (d) Loss. If (c) is more than (b), subtract (b) from (c).")
    raw_b = field(context, "ca.source_documents.2025_540nr_d.page_1.field_14", type="money")
    raw_c = field(context, "ca.source_documents.2025_540nr_d.page_1.field_15", type="money")
    if raw_b is None and raw_c is None:
        return no_value(evidence=[src])
    b = raw_b if raw_b is not None else dollars(0)
    c = raw_c if raw_c is not None else dollars(0)
    if c > b:
        return value(c - b, evidence=[src])
    return no_value(evidence=[src])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_17", type="money", mode="calculated", provides="capital_gain_loss_property_c_gain")
def schedule_d_540nr_property_c_gain(context):
    src = embedded("Line 1c. (e) Gain. If (b) is more than (c), subtract (c) from (b).")
    raw_b = field(context, "ca.source_documents.2025_540nr_d.page_1.field_14", type="money")
    raw_c = field(context, "ca.source_documents.2025_540nr_d.page_1.field_15", type="money")
    if raw_b is None and raw_c is None:
        return no_value(evidence=[src])
    b = raw_b if raw_b is not None else dollars(0)
    c = raw_c if raw_c is not None else dollars(0)
    if b > c:
        return value(b - c, evidence=[src])
    return no_value(evidence=[src])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_18", type="text", mode="user_entry")
def schedule_d_540nr_property_d_description(context):
    desc = fact(context, "capital_gain_loss.property_d.description", type="text", label="Property D description", description="Describe the capital asset you sold or exchanged (line 1d, column (a)).")
    return value(desc, evidence=[embedded("Line 1d. (a) Description of property. Example: 100 shares of \"Z\" Co."), instruction("ca.source_documents.2025_540nr_d_instructions.section_0006", "Column (a) – Description of property. Describe the asset you sold or exchanged.")])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_19", type="money", mode="user_entry")
def schedule_d_540nr_property_d_sales_price(context):
    price = fact(context, "capital_gain_loss.property_d.sales_price", type="money", label="Property D sales price", description="Gross or net sales price of the asset on line 1d.")
    return value(price, evidence=[embedded("Line 1d. (b) Sales price."), instruction("ca.source_documents.2025_540nr_d_instructions.section_0006", "Enter in this column either the gross sales price or the net sales price.")])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_20", type="money", mode="user_entry")
def schedule_d_540nr_property_d_cost_basis(context):
    basis = fact(context, "capital_gain_loss_property_d_cost_or_basis", type="money", label="Property D cost or other basis", description="California cost or adjusted basis of the asset on line 1d.")
    return value(basis, evidence=[embedded("Line 1d. (c) Cost or other basis."), instruction("ca.source_documents.2025_540nr_d_instructions.section_0006", "Enter the cost or adjusted basis of\nthe asset for California purposes.")])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_21", type="money", mode="calculated", provides="capital_gain_loss_property_d_loss")
def schedule_d_540nr_property_d_loss(context):
    src = embedded("Line 1d. (d) Loss. If (c) is more than (b), subtract (b) from (c).")
    raw_b = field(context, "ca.source_documents.2025_540nr_d.page_1.field_19", type="money")
    raw_c = field(context, "ca.source_documents.2025_540nr_d.page_1.field_20", type="money")
    if raw_b is None and raw_c is None:
        return no_value(evidence=[src])
    b = raw_b if raw_b is not None else dollars(0)
    c = raw_c if raw_c is not None else dollars(0)
    if c > b:
        return value(c - b, evidence=[src])
    return no_value(evidence=[src])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_22", type="money", mode="calculated", provides="capital_gain_loss_property_d_gain")
def schedule_d_540nr_property_d_gain(context):
    src = embedded("Line 1d. (e) Gain. If (b) is more than (c), subtract (c) from (b).")
    raw_b = field(context, "ca.source_documents.2025_540nr_d.page_1.field_19", type="money")
    raw_c = field(context, "ca.source_documents.2025_540nr_d.page_1.field_20", type="money")
    if raw_b is None and raw_c is None:
        return no_value(evidence=[src])
    b = raw_b if raw_b is not None else dollars(0)
    c = raw_c if raw_c is not None else dollars(0)
    if b > c:
        return value(b - c, evidence=[src])
    return no_value(evidence=[src])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_23", type="text", mode="user_entry")
def schedule_d_540nr_property_e_description(context):
    desc = fact(context, "capital_gain_loss.property_e.description", type="text", label="Property E description", description="Describe the capital asset you sold or exchanged (line 1e, column (a)).")
    return value(desc, evidence=[embedded("Line 1e. (a) Description of property. Example: 100 shares of \"Z\" Co."), instruction("ca.source_documents.2025_540nr_d_instructions.section_0006", "Column (a) – Description of property. Describe the asset you sold or exchanged.")])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_24", type="money", mode="user_entry")
def schedule_d_540nr_property_e_sales_price(context):
    price = fact(context, "capital_gain_loss.property_e.sales_price", type="money", label="Property E sales price", description="Gross or net sales price of the asset on line 1e.")
    return value(price, evidence=[embedded("Line 1e. (b) Sales price."), instruction("ca.source_documents.2025_540nr_d_instructions.section_0006", "Enter in this column either the gross sales price or the net sales price.")])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_25", type="money", mode="user_entry")
def schedule_d_540nr_property_e_cost_basis(context):
    basis = fact(context, "capital_gain_loss_property_e_cost_or_basis", type="money", label="Property E cost or other basis", description="California cost or adjusted basis of the asset on line 1e.")
    return value(basis, evidence=[embedded("Line 1e. (c) Cost or other basis."), instruction("ca.source_documents.2025_540nr_d_instructions.section_0006", "Enter the cost or adjusted basis of\nthe asset for California purposes.")])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_26", type="money", mode="calculated", provides="capital_gain_loss_property_e_loss")
def schedule_d_540nr_property_e_loss(context):
    src = embedded("Line 1e. (d) Loss. If (c) is more than (b), subtract (b) from (c).")
    raw_b = field(context, "ca.source_documents.2025_540nr_d.page_1.field_24", type="money")
    raw_c = field(context, "ca.source_documents.2025_540nr_d.page_1.field_25", type="money")
    if raw_b is None and raw_c is None:
        return no_value(evidence=[src])
    b = raw_b if raw_b is not None else dollars(0)
    c = raw_c if raw_c is not None else dollars(0)
    if c > b:
        return value(c - b, evidence=[src])
    return no_value(evidence=[src])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_27", type="money", mode="calculated", provides="capital_gain_loss_property_e_gain")
def schedule_d_540nr_property_e_gain(context):
    src = embedded("Line 1e. (e) Gain. If (b) is more than (c), subtract (c) from (b).")
    raw_b = field(context, "ca.source_documents.2025_540nr_d.page_1.field_24", type="money")
    raw_c = field(context, "ca.source_documents.2025_540nr_d.page_1.field_25", type="money")
    if raw_b is None and raw_c is None:
        return no_value(evidence=[src])
    b = raw_b if raw_b is not None else dollars(0)
    c = raw_c if raw_c is not None else dollars(0)
    if b > c:
        return value(b - c, evidence=[src])
    return no_value(evidence=[src])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_28", type="text", mode="user_entry")
def schedule_d_540nr_property_f_description(context):
    desc = fact(context, "capital_gain_loss.property_f.description", type="text", label="Property F description", description="Describe the capital asset you sold or exchanged (line 1f, column (a)).")
    return value(desc, evidence=[embedded("Line 1f. (a) Description of property. Example: 100 shares of \"Z\" Co."), instruction("ca.source_documents.2025_540nr_d_instructions.section_0006", "Column (a) – Description of property. Describe the asset you sold or exchanged.")])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_29", type="money", mode="user_entry")
def schedule_d_540nr_property_f_sales_price(context):
    price = fact(context, "capital_gain_loss.property_f.sales_price", type="money", label="Property F sales price", description="Gross or net sales price of the asset on line 1f.")
    return value(price, evidence=[embedded("Line 1f. (b) Sales price."), instruction("ca.source_documents.2025_540nr_d_instructions.section_0006", "Enter in this column either the gross sales price or the net sales price.")])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_30", type="money", mode="user_entry")
def schedule_d_540nr_property_f_cost_basis(context):
    basis = fact(context, "capital_gain_loss_property_f_cost_or_basis", type="money", label="Property F cost or other basis", description="California cost or adjusted basis of the asset on line 1f.")
    return value(basis, evidence=[embedded("Line 1f. (c) Cost or other basis."), instruction("ca.source_documents.2025_540nr_d_instructions.section_0006", "Enter the cost or adjusted basis of\nthe asset for California purposes.")])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_31", type="money", mode="calculated", provides="capital_gain_loss_property_f_loss")
def schedule_d_540nr_property_f_loss(context):
    src = embedded("Line 1f. (d) Loss. If (c) is more than (b), subtract (b) from (c).")
    raw_b = field(context, "ca.source_documents.2025_540nr_d.page_1.field_29", type="money")
    raw_c = field(context, "ca.source_documents.2025_540nr_d.page_1.field_30", type="money")
    if raw_b is None and raw_c is None:
        return no_value(evidence=[src])
    b = raw_b if raw_b is not None else dollars(0)
    c = raw_c if raw_c is not None else dollars(0)
    if c > b:
        return value(c - b, evidence=[src])
    return no_value(evidence=[src])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_32", type="money", mode="calculated", provides="capital_gain_loss_property_f_gain")
def schedule_d_540nr_property_f_gain(context):
    src = embedded("Line 1f. (e) Gain. If (b) is more than (c), subtract (c) from (b).")
    raw_b = field(context, "ca.source_documents.2025_540nr_d.page_1.field_29", type="money")
    raw_c = field(context, "ca.source_documents.2025_540nr_d.page_1.field_30", type="money")
    if raw_b is None and raw_c is None:
        return no_value(evidence=[src])
    b = raw_b if raw_b is not None else dollars(0)
    c = raw_c if raw_c is not None else dollars(0)
    if b > c:
        return value(b - c, evidence=[src])
    return no_value(evidence=[src])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_33", type="text", mode="user_entry")
def schedule_d_540nr_property_g_description(context):
    desc = fact(context, "capital_gain_loss.property_g.description", type="text", label="Property G description", description="Describe the capital asset you sold or exchanged (line 1g, column (a)).")
    return value(desc, evidence=[embedded("Line 1g. (a) Description of property. Example: 100 shares of \"Z\" Co."), instruction("ca.source_documents.2025_540nr_d_instructions.section_0006", "Column (a) – Description of property. Describe the asset you sold or exchanged.")])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_34", type="money", mode="user_entry")
def schedule_d_540nr_property_g_sales_price(context):
    price = fact(context, "capital_gain_loss.property_g.sales_price", type="money", label="Property G sales price", description="Gross or net sales price of the asset on line 1g.")
    return value(price, evidence=[embedded("Line 1g. (b) Sales price."), instruction("ca.source_documents.2025_540nr_d_instructions.section_0006", "Enter in this column either the gross sales price or the net sales price.")])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_35", type="money", mode="user_entry")
def schedule_d_540nr_property_g_cost_basis(context):
    basis = fact(context, "capital_gain_loss_property_g_cost_or_basis", type="money", label="Property G cost or other basis", description="California cost or adjusted basis of the asset on line 1g.")
    return value(basis, evidence=[embedded("Line 1g. (c) Cost or other basis."), instruction("ca.source_documents.2025_540nr_d_instructions.section_0006", "Enter the cost or adjusted basis of\nthe asset for California purposes.")])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_36", type="money", mode="calculated", provides="capital_gain_loss_property_g_loss")
def schedule_d_540nr_property_g_loss(context):
    src = embedded("Line 1g. (d) Loss. If (c) is more than (b), subtract (b) from (c).")
    raw_b = field(context, "ca.source_documents.2025_540nr_d.page_1.field_34", type="money")
    raw_c = field(context, "ca.source_documents.2025_540nr_d.page_1.field_35", type="money")
    if raw_b is None and raw_c is None:
        return no_value(evidence=[src])
    b = raw_b if raw_b is not None else dollars(0)
    c = raw_c if raw_c is not None else dollars(0)
    if c > b:
        return value(c - b, evidence=[src])
    return no_value(evidence=[src])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_37", type="money", mode="calculated", provides="capital_gain_loss_property_g_gain")
def schedule_d_540nr_property_g_gain(context):
    src = embedded("Line 1g. (e) Gain. If (b) is more than (c), subtract (c) from (b).")
    raw_b = field(context, "ca.source_documents.2025_540nr_d.page_1.field_34", type="money")
    raw_c = field(context, "ca.source_documents.2025_540nr_d.page_1.field_35", type="money")
    if raw_b is None and raw_c is None:
        return no_value(evidence=[src])
    b = raw_b if raw_b is not None else dollars(0)
    c = raw_c if raw_c is not None else dollars(0)
    if b > c:
        return value(b - c, evidence=[src])
    return no_value(evidence=[src])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_38", type="text", mode="user_entry")
def schedule_d_540nr_property_h_description(context):
    desc = fact(context, "capital_gain_loss.property_h.description", type="text", label="Property H description", description="Describe the capital asset you sold or exchanged (line 1h, column (a)).")
    return value(desc, evidence=[embedded("Line 1h. (a) Description of property. Example: 100 shares of \"Z\" Co."), instruction("ca.source_documents.2025_540nr_d_instructions.section_0006", "Column (a) – Description of property. Describe the asset you sold or exchanged.")])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_39", type="money", mode="user_entry")
def schedule_d_540nr_property_h_sales_price(context):
    price = fact(context, "capital_gain_loss.property_h.sales_price", type="money", label="Property H sales price", description="Gross or net sales price of the asset on line 1h.")
    return value(price, evidence=[embedded("Line 1h. (b) Sales price."), instruction("ca.source_documents.2025_540nr_d_instructions.section_0006", "Enter in this column either the gross sales price or the net sales price.")])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_40", type="money", mode="user_entry")
def schedule_d_540nr_property_h_cost_basis(context):
    basis = fact(context, "capital_gain_loss_property_h_cost_or_basis", type="money", label="Property H cost or other basis", description="California cost or adjusted basis of the asset on line 1h.")
    return value(basis, evidence=[embedded("Line 1h. (c) Cost or other basis."), instruction("ca.source_documents.2025_540nr_d_instructions.section_0006", "Enter the cost or adjusted basis of\nthe asset for California purposes.")])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_41", type="money", mode="calculated", provides="capital_gain_loss_property_h_loss")
def schedule_d_540nr_property_h_loss(context):
    src = embedded("Line 1h. (d) Loss. If (c) is more than (b), subtract (b) from (c).")
    raw_b = field(context, "ca.source_documents.2025_540nr_d.page_1.field_39", type="money")
    raw_c = field(context, "ca.source_documents.2025_540nr_d.page_1.field_40", type="money")
    if raw_b is None and raw_c is None:
        return no_value(evidence=[src])
    b = raw_b if raw_b is not None else dollars(0)
    c = raw_c if raw_c is not None else dollars(0)
    if c > b:
        return value(c - b, evidence=[src])
    return no_value(evidence=[src])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_42", type="money", mode="calculated", provides="capital_gain_loss_property_h_gain")
def schedule_d_540nr_property_h_gain(context):
    src = embedded("Line 1h. (e) Gain. If (b) is more than (c), subtract (c) from (b).")
    raw_b = field(context, "ca.source_documents.2025_540nr_d.page_1.field_39", type="money")
    raw_c = field(context, "ca.source_documents.2025_540nr_d.page_1.field_40", type="money")
    if raw_b is None and raw_c is None:
        return no_value(evidence=[src])
    b = raw_b if raw_b is not None else dollars(0)
    c = raw_c if raw_c is not None else dollars(0)
    if b > c:
        return value(b - c, evidence=[src])
    return no_value(evidence=[src])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_43", type="text", mode="user_entry")
def schedule_d_540nr_property_i_description(context):
    desc = fact(context, "capital_gain_loss.property_i.description", type="text", label="Property I description", description="Describe the capital asset you sold or exchanged (line 1i, column (a)).")
    return value(desc, evidence=[embedded("Line 1i. (a) Description of property. Example: 100 shares of \"Z\" Co."), instruction("ca.source_documents.2025_540nr_d_instructions.section_0006", "Column (a) – Description of property. Describe the asset you sold or exchanged.")])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_44", type="money", mode="user_entry")
def schedule_d_540nr_property_i_sales_price(context):
    price = fact(context, "capital_gain_loss.property_i.sales_price", type="money", label="Property I sales price", description="Gross or net sales price of the asset on line 1i.")
    return value(price, evidence=[embedded("Line 1i. (b) Sales price."), instruction("ca.source_documents.2025_540nr_d_instructions.section_0006", "Enter in this column either the gross sales price or the net sales price.")])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_45", type="money", mode="user_entry")
def schedule_d_540nr_property_i_cost_basis(context):
    basis = fact(context, "capital_gain_loss_property_i_cost_or_basis", type="money", label="Property I cost or other basis", description="California cost or adjusted basis of the asset on line 1i.")
    return value(basis, evidence=[embedded("Line 1i. (c) Cost or other basis."), instruction("ca.source_documents.2025_540nr_d_instructions.section_0006", "Enter the cost or adjusted basis of\nthe asset for California purposes.")])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_46", type="money", mode="calculated", provides="capital_gain_loss_property_i_loss")
def schedule_d_540nr_property_i_loss(context):
    src = embedded("Line 1i. (d) Loss. If (c) is more than (b), subtract (b) from (c).")
    raw_b = field(context, "ca.source_documents.2025_540nr_d.page_1.field_44", type="money")
    raw_c = field(context, "ca.source_documents.2025_540nr_d.page_1.field_45", type="money")
    if raw_b is None and raw_c is None:
        return no_value(evidence=[src])
    b = raw_b if raw_b is not None else dollars(0)
    c = raw_c if raw_c is not None else dollars(0)
    if c > b:
        return value(c - b, evidence=[src])
    return no_value(evidence=[src])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_47", type="money", mode="calculated", provides="capital_gain_loss_property_i_gain")
def schedule_d_540nr_property_i_gain(context):
    src = embedded("Line 1i. (e) Gain. If (b) is more than (c), subtract (c) from (b).")
    raw_b = field(context, "ca.source_documents.2025_540nr_d.page_1.field_44", type="money")
    raw_c = field(context, "ca.source_documents.2025_540nr_d.page_1.field_45", type="money")
    if raw_b is None and raw_c is None:
        return no_value(evidence=[src])
    b = raw_b if raw_b is not None else dollars(0)
    c = raw_c if raw_c is not None else dollars(0)
    if b > c:
        return value(b - c, evidence=[src])
    return no_value(evidence=[src])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_48", type="text", mode="user_entry")
def schedule_d_540nr_property_j_description(context):
    desc = fact(context, "capital_gain_loss.property_j.description", type="text", label="Property J description", description="Describe the capital asset you sold or exchanged (line 1j, column (a)).")
    return value(desc, evidence=[embedded("Line 1j. (a) Description of property. Example: 100 shares of \"Z\" Co."), instruction("ca.source_documents.2025_540nr_d_instructions.section_0006", "Column (a) – Description of property. Describe the asset you sold or exchanged.")])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_49", type="money", mode="user_entry")
def schedule_d_540nr_property_j_sales_price(context):
    price = fact(context, "capital_gain_loss.property_j.sales_price", type="money", label="Property J sales price", description="Gross or net sales price of the asset on line 1j.")
    return value(price, evidence=[embedded("Line 1j. (b) Sales price."), instruction("ca.source_documents.2025_540nr_d_instructions.section_0006", "Enter in this column either the gross sales price or the net sales price.")])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_50", type="money", mode="user_entry")
def schedule_d_540nr_property_j_cost_basis(context):
    basis = fact(context, "capital_gain_loss_property_j_cost_or_basis", type="money", label="Property J cost or other basis", description="California cost or adjusted basis of the asset on line 1j.")
    return value(basis, evidence=[embedded("Line 1j. (c) Cost or other basis."), instruction("ca.source_documents.2025_540nr_d_instructions.section_0006", "Enter the cost or adjusted basis of\nthe asset for California purposes.")])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_51", type="money", mode="calculated", provides="capital_gain_loss_property_j_loss")
def schedule_d_540nr_property_j_loss(context):
    src = embedded("Line 1j. (d) Loss. If (c) is more than (b), subtract (b) from (c).")
    raw_b = field(context, "ca.source_documents.2025_540nr_d.page_1.field_49", type="money")
    raw_c = field(context, "ca.source_documents.2025_540nr_d.page_1.field_50", type="money")
    if raw_b is None and raw_c is None:
        return no_value(evidence=[src])
    b = raw_b if raw_b is not None else dollars(0)
    c = raw_c if raw_c is not None else dollars(0)
    if c > b:
        return value(c - b, evidence=[src])
    return no_value(evidence=[src])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_52", type="money", mode="calculated", provides="capital_gain_loss_property_j_gain")
def schedule_d_540nr_property_j_gain(context):
    src = embedded("Line 1j. (e) Gain. If (b) is more than (c), subtract (c) from (b).")
    raw_b = field(context, "ca.source_documents.2025_540nr_d.page_1.field_49", type="money")
    raw_c = field(context, "ca.source_documents.2025_540nr_d.page_1.field_50", type="money")
    if raw_b is None and raw_c is None:
        return no_value(evidence=[src])
    b = raw_b if raw_b is not None else dollars(0)
    c = raw_c if raw_c is not None else dollars(0)
    if b > c:
        return value(b - c, evidence=[src])
    return no_value(evidence=[src])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_53", type="text", mode="user_entry")
def schedule_d_540nr_property_k_description(context):
    desc = fact(context, "capital_gain_loss.property_k.description", type="text", label="Property K description", description="Describe the capital asset you sold or exchanged (line 1k, column (a)).")
    return value(desc, evidence=[embedded("Line 1k. (a) Description of property. Example: 100 shares of \"Z\" Co."), instruction("ca.source_documents.2025_540nr_d_instructions.section_0006", "Column (a) – Description of property. Describe the asset you sold or exchanged.")])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_54", type="money", mode="user_entry")
def schedule_d_540nr_property_k_sales_price(context):
    price = fact(context, "capital_gain_loss.property_k.sales_price", type="money", label="Property K sales price", description="Gross or net sales price of the asset on line 1k.")
    return value(price, evidence=[embedded("Line 1k. (b) Sales price."), instruction("ca.source_documents.2025_540nr_d_instructions.section_0006", "Enter in this column either the gross sales price or the net sales price.")])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_55", type="money", mode="user_entry")
def schedule_d_540nr_property_k_cost_basis(context):
    basis = fact(context, "capital_gain_loss_property_k_cost_or_basis", type="money", label="Property K cost or other basis", description="California cost or adjusted basis of the asset on line 1k.")
    return value(basis, evidence=[embedded("Line 1k. (c) Cost or other basis."), instruction("ca.source_documents.2025_540nr_d_instructions.section_0006", "Enter the cost or adjusted basis of\nthe asset for California purposes.")])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_56", type="money", mode="calculated", provides="capital_gain_loss_property_k_loss")
def schedule_d_540nr_property_k_loss(context):
    src = embedded("Line 1k. (d) Loss. If (c) is more than (b), subtract (b) from (c).")
    raw_b = field(context, "ca.source_documents.2025_540nr_d.page_1.field_54", type="money")
    raw_c = field(context, "ca.source_documents.2025_540nr_d.page_1.field_55", type="money")
    if raw_b is None and raw_c is None:
        return no_value(evidence=[src])
    b = raw_b if raw_b is not None else dollars(0)
    c = raw_c if raw_c is not None else dollars(0)
    if c > b:
        return value(c - b, evidence=[src])
    return no_value(evidence=[src])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_57", type="money", mode="calculated", provides="capital_gain_loss_property_k_gain")
def schedule_d_540nr_property_k_gain(context):
    src = embedded("Line 1k. (e) Gain. If (b) is more than (c), subtract (c) from (b).")
    raw_b = field(context, "ca.source_documents.2025_540nr_d.page_1.field_54", type="money")
    raw_c = field(context, "ca.source_documents.2025_540nr_d.page_1.field_55", type="money")
    if raw_b is None and raw_c is None:
        return no_value(evidence=[src])
    b = raw_b if raw_b is not None else dollars(0)
    c = raw_c if raw_c is not None else dollars(0)
    if b > c:
        return value(b - c, evidence=[src])
    return no_value(evidence=[src])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_58", type="text", mode="user_entry")
def schedule_d_540nr_property_l_description(context):
    desc = fact(context, "capital_gain_loss.property_l.description", type="text", label="Property L description", description="Describe the capital asset you sold or exchanged (line 1l, column (a)).")
    return value(desc, evidence=[embedded("Line 1l. (a) Description of property. Example: 100 shares of \"Z\" Co."), instruction("ca.source_documents.2025_540nr_d_instructions.section_0006", "Column (a) – Description of property. Describe the asset you sold or exchanged.")])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_59", type="money", mode="user_entry")
def schedule_d_540nr_property_l_sales_price(context):
    price = fact(context, "capital_gain_loss.property_l.sales_price", type="money", label="Property L sales price", description="Gross or net sales price of the asset on line 1l.")
    return value(price, evidence=[embedded("Line 1l. (b) Sales price."), instruction("ca.source_documents.2025_540nr_d_instructions.section_0006", "Enter in this column either the gross sales price or the net sales price.")])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_60", type="money", mode="user_entry")
def schedule_d_540nr_property_l_cost_basis(context):
    basis = fact(context, "capital_gain_loss_property_l_cost_or_basis", type="money", label="Property L cost or other basis", description="California cost or adjusted basis of the asset on line 1l.")
    return value(basis, evidence=[embedded("Line 1l. (c) Cost or other basis."), instruction("ca.source_documents.2025_540nr_d_instructions.section_0006", "Enter the cost or adjusted basis of\nthe asset for California purposes.")])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_61", type="money", mode="calculated", provides="capital_gain_loss_property_l_loss")
def schedule_d_540nr_property_l_loss(context):
    src = embedded("Line 1l. (d) Loss. If (c) is more than (b), subtract (b) from (c).")
    raw_b = field(context, "ca.source_documents.2025_540nr_d.page_1.field_59", type="money")
    raw_c = field(context, "ca.source_documents.2025_540nr_d.page_1.field_60", type="money")
    if raw_b is None and raw_c is None:
        return no_value(evidence=[src])
    b = raw_b if raw_b is not None else dollars(0)
    c = raw_c if raw_c is not None else dollars(0)
    if c > b:
        return value(c - b, evidence=[src])
    return no_value(evidence=[src])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_62", type="money", mode="calculated", provides="capital_gain_loss_property_l_gain")
def schedule_d_540nr_property_l_gain(context):
    src = embedded("Line 1l. (e) Gain. If (b) is more than (c), subtract (c) from (b).")
    raw_b = field(context, "ca.source_documents.2025_540nr_d.page_1.field_59", type="money")
    raw_c = field(context, "ca.source_documents.2025_540nr_d.page_1.field_60", type="money")
    if raw_b is None and raw_c is None:
        return no_value(evidence=[src])
    b = raw_b if raw_b is not None else dollars(0)
    c = raw_c if raw_c is not None else dollars(0)
    if b > c:
        return value(b - c, evidence=[src])
    return no_value(evidence=[src])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_63", type="text", mode="user_entry")
def schedule_d_540nr_property_m_description(context):
    desc = fact(context, "capital_gain_loss.property_m.description", type="text", label="Property M description", description="Describe the capital asset you sold or exchanged (line 1m, column (a)).")
    return value(desc, evidence=[embedded("Line 1m. (a) Description of property. Example: 100 shares of \"Z\" Co."), instruction("ca.source_documents.2025_540nr_d_instructions.section_0006", "Column (a) – Description of property. Describe the asset you sold or exchanged.")])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_64", type="money", mode="user_entry")
def schedule_d_540nr_property_m_sales_price(context):
    price = fact(context, "capital_gain_loss.property_m.sales_price", type="money", label="Property M sales price", description="Gross or net sales price of the asset on line 1m.")
    return value(price, evidence=[embedded("Line 1m. (b) Sales price."), instruction("ca.source_documents.2025_540nr_d_instructions.section_0006", "Enter in this column either the gross sales price or the net sales price.")])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_65", type="money", mode="user_entry")
def schedule_d_540nr_property_m_cost_basis(context):
    basis = fact(context, "capital_gain_loss_property_m_cost_or_basis", type="money", label="Property M cost or other basis", description="California cost or adjusted basis of the asset on line 1m.")
    return value(basis, evidence=[embedded("Line 1m. (c) Cost or other basis."), instruction("ca.source_documents.2025_540nr_d_instructions.section_0006", "Enter the cost or adjusted basis of\nthe asset for California purposes.")])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_66", type="money", mode="calculated", provides="capital_gain_loss_property_m_loss")
def schedule_d_540nr_property_m_loss(context):
    src = embedded("Line 1m. (d) Loss. If (c) is more than (b), subtract (b) from (c).")
    raw_b = field(context, "ca.source_documents.2025_540nr_d.page_1.field_64", type="money")
    raw_c = field(context, "ca.source_documents.2025_540nr_d.page_1.field_65", type="money")
    if raw_b is None and raw_c is None:
        return no_value(evidence=[src])
    b = raw_b if raw_b is not None else dollars(0)
    c = raw_c if raw_c is not None else dollars(0)
    if c > b:
        return value(c - b, evidence=[src])
    return no_value(evidence=[src])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_67", type="money", mode="calculated", provides="capital_gain_loss_property_m_gain")
def schedule_d_540nr_property_m_gain(context):
    src = embedded("Line 1m. (e) Gain. If (b) is more than (c), subtract (c) from (b).")
    raw_b = field(context, "ca.source_documents.2025_540nr_d.page_1.field_64", type="money")
    raw_c = field(context, "ca.source_documents.2025_540nr_d.page_1.field_65", type="money")
    if raw_b is None and raw_c is None:
        return no_value(evidence=[src])
    b = raw_b if raw_b is not None else dollars(0)
    c = raw_c if raw_c is not None else dollars(0)
    if b > c:
        return value(b - c, evidence=[src])
    return no_value(evidence=[src])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_68", type="text", mode="user_entry")
def schedule_d_540nr_property_n_description(context):
    desc = fact(context, "capital_gain_loss.property_n.description", type="text", label="Property N description", description="Describe the capital asset you sold or exchanged (line 1n, column (a)).")
    return value(desc, evidence=[embedded("Line 1n. (a) Description of property. Example: 100 shares of \"Z\" Co."), instruction("ca.source_documents.2025_540nr_d_instructions.section_0006", "Column (a) – Description of property. Describe the asset you sold or exchanged.")])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_69", type="money", mode="user_entry")
def schedule_d_540nr_property_n_sales_price(context):
    price = fact(context, "capital_gain_loss.property_n.sales_price", type="money", label="Property N sales price", description="Gross or net sales price of the asset on line 1n.")
    return value(price, evidence=[embedded("Line 1n. (b) Sales price."), instruction("ca.source_documents.2025_540nr_d_instructions.section_0006", "Enter in this column either the gross sales price or the net sales price.")])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_70", type="money", mode="user_entry")
def schedule_d_540nr_property_n_cost_basis(context):
    basis = fact(context, "capital_gain_loss_property_n_cost_or_basis", type="money", label="Property N cost or other basis", description="California cost or adjusted basis of the asset on line 1n.")
    return value(basis, evidence=[embedded("Line 1n. (c) Cost or other basis."), instruction("ca.source_documents.2025_540nr_d_instructions.section_0006", "Enter the cost or adjusted basis of\nthe asset for California purposes.")])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_71", type="money", mode="calculated", provides="capital_gain_loss_property_n_loss")
def schedule_d_540nr_property_n_loss(context):
    src = embedded("Line 1n. (d) Loss. If (c) is more than (b), subtract (b) from (c).")
    raw_b = field(context, "ca.source_documents.2025_540nr_d.page_1.field_69", type="money")
    raw_c = field(context, "ca.source_documents.2025_540nr_d.page_1.field_70", type="money")
    if raw_b is None and raw_c is None:
        return no_value(evidence=[src])
    b = raw_b if raw_b is not None else dollars(0)
    c = raw_c if raw_c is not None else dollars(0)
    if c > b:
        return value(c - b, evidence=[src])
    return no_value(evidence=[src])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_72", type="money", mode="calculated", provides="capital_gain_loss_property_n_gain")
def schedule_d_540nr_property_n_gain(context):
    src = embedded("Line 1n. (e) Gain. If (b) is more than (c), subtract (c) from (b).")
    raw_b = field(context, "ca.source_documents.2025_540nr_d.page_1.field_69", type="money")
    raw_c = field(context, "ca.source_documents.2025_540nr_d.page_1.field_70", type="money")
    if raw_b is None and raw_c is None:
        return no_value(evidence=[src])
    b = raw_b if raw_b is not None else dollars(0)
    c = raw_c if raw_c is not None else dollars(0)
    if b > c:
        return value(b - c, evidence=[src])
    return no_value(evidence=[src])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_73", type="text", mode="user_entry")
def schedule_d_540nr_property_o_description(context):
    desc = fact(context, "capital_gain_loss.property_o.description", type="text", label="Property O description", description="Describe the capital asset you sold or exchanged (line 1o, column (a)).")
    return value(desc, evidence=[embedded("Line 1o. (a) Description of property. Example: 100 shares of \"Z\" Co."), instruction("ca.source_documents.2025_540nr_d_instructions.section_0006", "Column (a) – Description of property. Describe the asset you sold or exchanged.")])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_74", type="money", mode="user_entry")
def schedule_d_540nr_property_o_sales_price(context):
    price = fact(context, "capital_gain_loss.property_o.sales_price", type="money", label="Property O sales price", description="Gross or net sales price of the asset on line 1o.")
    return value(price, evidence=[embedded("Line 1o. (b) Sales price."), instruction("ca.source_documents.2025_540nr_d_instructions.section_0006", "Enter in this column either the gross sales price or the net sales price.")])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_75", type="money", mode="user_entry")
def schedule_d_540nr_property_o_cost_basis(context):
    basis = fact(context, "capital_gain_loss_property_o_cost_or_basis", type="money", label="Property O cost or other basis", description="California cost or adjusted basis of the asset on line 1o.")
    return value(basis, evidence=[embedded("Line 1o. (c) Cost or other basis."), instruction("ca.source_documents.2025_540nr_d_instructions.section_0006", "Enter the cost or adjusted basis of\nthe asset for California purposes.")])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_76", type="money", mode="calculated", provides="capital_gain_loss_property_o_loss")
def schedule_d_540nr_property_o_loss(context):
    src = embedded("Line 1o. (d) Loss. If (c) is more than (b), subtract (b) from (c).")
    raw_b = field(context, "ca.source_documents.2025_540nr_d.page_1.field_74", type="money")
    raw_c = field(context, "ca.source_documents.2025_540nr_d.page_1.field_75", type="money")
    if raw_b is None and raw_c is None:
        return no_value(evidence=[src])
    b = raw_b if raw_b is not None else dollars(0)
    c = raw_c if raw_c is not None else dollars(0)
    if c > b:
        return value(c - b, evidence=[src])
    return no_value(evidence=[src])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_77", type="money", mode="calculated", provides="capital_gain_loss_property_o_gain")
def schedule_d_540nr_property_o_gain(context):
    src = embedded("Line 1o. (e) Gain. If (b) is more than (c), subtract (c) from (b).")
    raw_b = field(context, "ca.source_documents.2025_540nr_d.page_1.field_74", type="money")
    raw_c = field(context, "ca.source_documents.2025_540nr_d.page_1.field_75", type="money")
    if raw_b is None and raw_c is None:
        return no_value(evidence=[src])
    b = raw_b if raw_b is not None else dollars(0)
    c = raw_c if raw_c is not None else dollars(0)
    if b > c:
        return value(b - c, evidence=[src])
    return no_value(evidence=[src])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_78", type="text", mode="user_entry")
def schedule_d_540nr_property_p_description(context):
    desc = fact(context, "capital_gain_loss.property_p.description", type="text", label="Property P description", description="Describe the capital asset you sold or exchanged (line 1p, column (a)).")
    return value(desc, evidence=[embedded("Line 1p. (a) Description of property. Example: 100 shares of \"Z\" Co."), instruction("ca.source_documents.2025_540nr_d_instructions.section_0006", "Column (a) – Description of property. Describe the asset you sold or exchanged.")])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_79", type="money", mode="user_entry")
def schedule_d_540nr_property_p_sales_price(context):
    price = fact(context, "capital_gain_loss.property_p.sales_price", type="money", label="Property P sales price", description="Gross or net sales price of the asset on line 1p.")
    return value(price, evidence=[embedded("Line 1p. (b) Sales price."), instruction("ca.source_documents.2025_540nr_d_instructions.section_0006", "Enter in this column either the gross sales price or the net sales price.")])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_80", type="money", mode="user_entry")
def schedule_d_540nr_property_p_cost_basis(context):
    basis = fact(context, "capital_gain_loss_property_p_cost_or_basis", type="money", label="Property P cost or other basis", description="California cost or adjusted basis of the asset on line 1p.")
    return value(basis, evidence=[embedded("Line 1p. (c) Cost or other basis."), instruction("ca.source_documents.2025_540nr_d_instructions.section_0006", "Enter the cost or adjusted basis of\nthe asset for California purposes.")])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_81", type="money", mode="calculated", provides="capital_gain_loss_property_p_loss")
def schedule_d_540nr_property_p_loss(context):
    src = embedded("Line 1p. (d) Loss. If (c) is more than (b), subtract (b) from (c).")
    raw_b = field(context, "ca.source_documents.2025_540nr_d.page_1.field_79", type="money")
    raw_c = field(context, "ca.source_documents.2025_540nr_d.page_1.field_80", type="money")
    if raw_b is None and raw_c is None:
        return no_value(evidence=[src])
    b = raw_b if raw_b is not None else dollars(0)
    c = raw_c if raw_c is not None else dollars(0)
    if c > b:
        return value(c - b, evidence=[src])
    return no_value(evidence=[src])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_82", type="money", mode="calculated", provides="capital_gain_loss_property_p_gain")
def schedule_d_540nr_property_p_gain(context):
    src = embedded("Line 1p. (e) Gain. If (b) is more than (c), subtract (c) from (b).")
    raw_b = field(context, "ca.source_documents.2025_540nr_d.page_1.field_79", type="money")
    raw_c = field(context, "ca.source_documents.2025_540nr_d.page_1.field_80", type="money")
    if raw_b is None and raw_c is None:
        return no_value(evidence=[src])
    b = raw_b if raw_b is not None else dollars(0)
    c = raw_c if raw_c is not None else dollars(0)
    if b > c:
        return value(b - c, evidence=[src])
    return no_value(evidence=[src])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_83", type="text", mode="user_entry")
def schedule_d_540nr_property_q_description(context):
    desc = fact(context, "capital_gain_loss.property_q.description", type="text", label="Property Q description", description="Describe the capital asset you sold or exchanged (line 1q, column (a)).")
    return value(desc, evidence=[embedded("Line 1q. (a) Description of property. Example: 100 shares of \"Z\" Co."), instruction("ca.source_documents.2025_540nr_d_instructions.section_0006", "Column (a) – Description of property. Describe the asset you sold or exchanged.")])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_84", type="money", mode="user_entry")
def schedule_d_540nr_property_q_sales_price(context):
    price = fact(context, "capital_gain_loss.property_q.sales_price", type="money", label="Property Q sales price", description="Gross or net sales price of the asset on line 1q.")
    return value(price, evidence=[embedded("Line 1q. (b) Sales price."), instruction("ca.source_documents.2025_540nr_d_instructions.section_0006", "Enter in this column either the gross sales price or the net sales price.")])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_85", type="money", mode="user_entry")
def schedule_d_540nr_property_q_cost_basis(context):
    basis = fact(context, "capital_gain_loss_property_q_cost_or_basis", type="money", label="Property Q cost or other basis", description="California cost or adjusted basis of the asset on line 1q.")
    return value(basis, evidence=[embedded("Line 1q. (c) Cost or other basis."), instruction("ca.source_documents.2025_540nr_d_instructions.section_0006", "Enter the cost or adjusted basis of\nthe asset for California purposes.")])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_86", type="money", mode="calculated", provides="capital_gain_loss_property_q_loss")
def schedule_d_540nr_property_q_loss(context):
    src = embedded("Line 1q. (d) Loss. If (c) is more than (b), subtract (b) from (c).")
    raw_b = field(context, "ca.source_documents.2025_540nr_d.page_1.field_84", type="money")
    raw_c = field(context, "ca.source_documents.2025_540nr_d.page_1.field_85", type="money")
    if raw_b is None and raw_c is None:
        return no_value(evidence=[src])
    b = raw_b if raw_b is not None else dollars(0)
    c = raw_c if raw_c is not None else dollars(0)
    if c > b:
        return value(c - b, evidence=[src])
    return no_value(evidence=[src])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_87", type="money", mode="calculated", provides="capital_gain_loss_property_q_gain")
def schedule_d_540nr_property_q_gain(context):
    src = embedded("Line 1q. (e) Gain. If (b) is more than (c), subtract (c) from (b).")
    raw_b = field(context, "ca.source_documents.2025_540nr_d.page_1.field_84", type="money")
    raw_c = field(context, "ca.source_documents.2025_540nr_d.page_1.field_85", type="money")
    if raw_b is None and raw_c is None:
        return no_value(evidence=[src])
    b = raw_b if raw_b is not None else dollars(0)
    c = raw_c if raw_c is not None else dollars(0)
    if b > c:
        return value(b - c, evidence=[src])
    return no_value(evidence=[src])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_88", type="text", mode="user_entry")
def schedule_d_540nr_property_r_description(context):
    desc = fact(context, "capital_gain_loss.property_r.description", type="text", label="Property R description", description="Describe the capital asset you sold or exchanged (line 1r, column (a)).")
    return value(desc, evidence=[embedded("Line 1r. (a) Description of property. Example: 100 shares of \"Z\" Co."), instruction("ca.source_documents.2025_540nr_d_instructions.section_0006", "Column (a) – Description of property. Describe the asset you sold or exchanged.")])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_89", type="money", mode="user_entry")
def schedule_d_540nr_property_r_sales_price(context):
    price = fact(context, "capital_gain_loss.property_r.sales_price", type="money", label="Property R sales price", description="Gross or net sales price of the asset on line 1r.")
    return value(price, evidence=[embedded("Line 1r. (b) Sales price."), instruction("ca.source_documents.2025_540nr_d_instructions.section_0006", "Enter in this column either the gross sales price or the net sales price.")])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_90", type="money", mode="user_entry")
def schedule_d_540nr_property_r_cost_basis(context):
    basis = fact(context, "capital_gain_loss_property_r_cost_or_basis", type="money", label="Property R cost or other basis", description="California cost or adjusted basis of the asset on line 1r.")
    return value(basis, evidence=[embedded("Line 1r. (c) Cost or other basis."), instruction("ca.source_documents.2025_540nr_d_instructions.section_0006", "Enter the cost or adjusted basis of\nthe asset for California purposes.")])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_91", type="money", mode="calculated", provides="capital_gain_loss_property_r_loss")
def schedule_d_540nr_property_r_loss(context):
    src = embedded("Line 1r. (d) Loss. If (c) is more than (b), subtract (b) from (c).")
    raw_b = field(context, "ca.source_documents.2025_540nr_d.page_1.field_89", type="money")
    raw_c = field(context, "ca.source_documents.2025_540nr_d.page_1.field_90", type="money")
    if raw_b is None and raw_c is None:
        return no_value(evidence=[src])
    b = raw_b if raw_b is not None else dollars(0)
    c = raw_c if raw_c is not None else dollars(0)
    if c > b:
        return value(c - b, evidence=[src])
    return no_value(evidence=[src])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_92", type="money", mode="calculated", provides="capital_gain_loss_property_r_gain")
def schedule_d_540nr_property_r_gain(context):
    src = embedded("Line 1r. (e) Gain. If (b) is more than (c), subtract (c) from (b).")
    raw_b = field(context, "ca.source_documents.2025_540nr_d.page_1.field_89", type="money")
    raw_c = field(context, "ca.source_documents.2025_540nr_d.page_1.field_90", type="money")
    if raw_b is None and raw_c is None:
        return no_value(evidence=[src])
    b = raw_b if raw_b is not None else dollars(0)
    c = raw_c if raw_c is not None else dollars(0)
    if b > c:
        return value(b - c, evidence=[src])
    return no_value(evidence=[src])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_93", type="text", mode="user_entry")
def schedule_d_540nr_property_s_description(context):
    desc = fact(context, "capital_gain_loss.property_s.description", type="text", label="Property S description", description="Describe the capital asset you sold or exchanged (line 1s, column (a)).")
    return value(desc, evidence=[embedded("Line 1s. (a) Description of property. Example: 100 shares of \"Z\" Co."), instruction("ca.source_documents.2025_540nr_d_instructions.section_0006", "Column (a) – Description of property. Describe the asset you sold or exchanged.")])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_94", type="money", mode="user_entry")
def schedule_d_540nr_property_s_sales_price(context):
    price = fact(context, "capital_gain_loss.property_s.sales_price", type="money", label="Property S sales price", description="Gross or net sales price of the asset on line 1s.")
    return value(price, evidence=[embedded("Line 1s. (b) Sales price."), instruction("ca.source_documents.2025_540nr_d_instructions.section_0006", "Enter in this column either the gross sales price or the net sales price.")])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_95", type="money", mode="user_entry")
def schedule_d_540nr_property_s_cost_basis(context):
    basis = fact(context, "capital_gain_loss_property_s_cost_or_basis", type="money", label="Property S cost or other basis", description="California cost or adjusted basis of the asset on line 1s.")
    return value(basis, evidence=[embedded("Line 1s. (c) Cost or other basis."), instruction("ca.source_documents.2025_540nr_d_instructions.section_0006", "Enter the cost or adjusted basis of\nthe asset for California purposes.")])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_96", type="money", mode="calculated", provides="capital_gain_loss_property_s_loss")
def schedule_d_540nr_property_s_loss(context):
    src = embedded("Line 1s. (d) Loss. If (c) is more than (b), subtract (b) from (c).")
    raw_b = field(context, "ca.source_documents.2025_540nr_d.page_1.field_94", type="money")
    raw_c = field(context, "ca.source_documents.2025_540nr_d.page_1.field_95", type="money")
    if raw_b is None and raw_c is None:
        return no_value(evidence=[src])
    b = raw_b if raw_b is not None else dollars(0)
    c = raw_c if raw_c is not None else dollars(0)
    if c > b:
        return value(c - b, evidence=[src])
    return no_value(evidence=[src])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_97", type="money", mode="calculated", provides="capital_gain_loss_property_s_gain")
def schedule_d_540nr_property_s_gain(context):
    src = embedded("Line 1s. (e) Gain. If (b) is more than (c), subtract (c) from (b).")
    raw_b = field(context, "ca.source_documents.2025_540nr_d.page_1.field_94", type="money")
    raw_c = field(context, "ca.source_documents.2025_540nr_d.page_1.field_95", type="money")
    if raw_b is None and raw_c is None:
        return no_value(evidence=[src])
    b = raw_b if raw_b is not None else dollars(0)
    c = raw_c if raw_c is not None else dollars(0)
    if b > c:
        return value(b - c, evidence=[src])
    return no_value(evidence=[src])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_98", type="text", mode="user_entry")
def schedule_d_540nr_property_t_description(context):
    desc = fact(context, "capital_gain_loss.property_t.description", type="text", label="Property T description", description="Describe the capital asset you sold or exchanged (line 1t, column (a)).")
    return value(desc, evidence=[embedded("Line 1t. (a) Description of property. Example: 100 shares of \"Z\" Co."), instruction("ca.source_documents.2025_540nr_d_instructions.section_0006", "Column (a) – Description of property. Describe the asset you sold or exchanged.")])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_99", type="money", mode="user_entry")
def schedule_d_540nr_property_t_sales_price(context):
    price = fact(context, "capital_gain_loss.property_t.sales_price", type="money", label="Property T sales price", description="Gross or net sales price of the asset on line 1t.")
    return value(price, evidence=[embedded("Line 1t. (b) Sales price."), instruction("ca.source_documents.2025_540nr_d_instructions.section_0006", "Enter in this column either the gross sales price or the net sales price.")])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_100", type="money", mode="user_entry")
def schedule_d_540nr_property_t_cost_basis(context):
    basis = fact(context, "capital_gain_loss_property_t_cost_or_basis", type="money", label="Property T cost or other basis", description="California cost or adjusted basis of the asset on line 1t.")
    return value(basis, evidence=[embedded("Line 1t. (c) Cost or other basis."), instruction("ca.source_documents.2025_540nr_d_instructions.section_0006", "Enter the cost or adjusted basis of\nthe asset for California purposes.")])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_101", type="money", mode="calculated", provides="capital_gain_loss_property_t_loss")
def schedule_d_540nr_property_t_loss(context):
    src = embedded("Line 1t. (d) Loss. If (c) is more than (b), subtract (b) from (c).")
    raw_b = field(context, "ca.source_documents.2025_540nr_d.page_1.field_99", type="money")
    raw_c = field(context, "ca.source_documents.2025_540nr_d.page_1.field_100", type="money")
    if raw_b is None and raw_c is None:
        return no_value(evidence=[src])
    b = raw_b if raw_b is not None else dollars(0)
    c = raw_c if raw_c is not None else dollars(0)
    if c > b:
        return value(c - b, evidence=[src])
    return no_value(evidence=[src])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_102", type="money", mode="calculated", provides="capital_gain_loss_property_t_gain")
def schedule_d_540nr_property_t_gain(context):
    src = embedded("Line 1t. (e) Gain. If (b) is more than (c), subtract (c) from (b).")
    raw_b = field(context, "ca.source_documents.2025_540nr_d.page_1.field_99", type="money")
    raw_c = field(context, "ca.source_documents.2025_540nr_d.page_1.field_100", type="money")
    if raw_b is None and raw_c is None:
        return no_value(evidence=[src])
    b = raw_b if raw_b is not None else dollars(0)
    c = raw_c if raw_c is not None else dollars(0)
    if b > c:
        return value(b - c, evidence=[src])
    return no_value(evidence=[src])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_103", type="text", mode="user_entry")
def schedule_d_540nr_property_u_description(context):
    desc = fact(context, "capital_gain_loss.property_u.description", type="text", label="Property U description", description="Describe the capital asset you sold or exchanged (line 1u, column (a)).")
    return value(desc, evidence=[embedded("Line 1u. (a) Description of property. Example: 100 shares of \"Z\" Co."), instruction("ca.source_documents.2025_540nr_d_instructions.section_0006", "Column (a) – Description of property. Describe the asset you sold or exchanged.")])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_104", type="money", mode="user_entry")
def schedule_d_540nr_property_u_sales_price(context):
    price = fact(context, "capital_gain_loss.property_u.sales_price", type="money", label="Property U sales price", description="Gross or net sales price of the asset on line 1u.")
    return value(price, evidence=[embedded("Line 1u. (b) Sales price."), instruction("ca.source_documents.2025_540nr_d_instructions.section_0006", "Enter in this column either the gross sales price or the net sales price.")])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_105", type="money", mode="user_entry")
def schedule_d_540nr_property_u_cost_basis(context):
    basis = fact(context, "capital_gain_loss_property_u_cost_or_basis", type="money", label="Property U cost or other basis", description="California cost or adjusted basis of the asset on line 1u.")
    return value(basis, evidence=[embedded("Line 1u. (c) Cost or other basis."), instruction("ca.source_documents.2025_540nr_d_instructions.section_0006", "Enter the cost or adjusted basis of\nthe asset for California purposes.")])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_106", type="money", mode="calculated", provides="capital_gain_loss_property_u_loss")
def schedule_d_540nr_property_u_loss(context):
    src = embedded("Line 1u. (d) Loss. If (c) is more than (b), subtract (b) from (c).")
    raw_b = field(context, "ca.source_documents.2025_540nr_d.page_1.field_104", type="money")
    raw_c = field(context, "ca.source_documents.2025_540nr_d.page_1.field_105", type="money")
    if raw_b is None and raw_c is None:
        return no_value(evidence=[src])
    b = raw_b if raw_b is not None else dollars(0)
    c = raw_c if raw_c is not None else dollars(0)
    if c > b:
        return value(c - b, evidence=[src])
    return no_value(evidence=[src])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_107", type="money", mode="calculated", provides="capital_gain_loss_property_u_gain")
def schedule_d_540nr_property_u_gain(context):
    src = embedded("Line 1u. (e) Gain. If (b) is more than (c), subtract (c) from (b).")
    raw_b = field(context, "ca.source_documents.2025_540nr_d.page_1.field_104", type="money")
    raw_c = field(context, "ca.source_documents.2025_540nr_d.page_1.field_105", type="money")
    if raw_b is None and raw_c is None:
        return no_value(evidence=[src])
    b = raw_b if raw_b is not None else dollars(0)
    c = raw_c if raw_c is not None else dollars(0)
    if b > c:
        return value(b - c, evidence=[src])
    return no_value(evidence=[src])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_108", type="text", mode="user_entry")
def schedule_d_540nr_property_v_description(context):
    desc = fact(context, "capital_gain_loss.property_v.description", type="text", label="Property V description", description="Describe the capital asset you sold or exchanged (line 1v, column (a)).")
    return value(desc, evidence=[embedded("Line 1v. (a) Description of property. Example: 100 shares of \"Z\" Co."), instruction("ca.source_documents.2025_540nr_d_instructions.section_0006", "Column (a) – Description of property. Describe the asset you sold or exchanged.")])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_109", type="money", mode="user_entry")
def schedule_d_540nr_property_v_sales_price(context):
    price = fact(context, "capital_gain_loss.property_v.sales_price", type="money", label="Property V sales price", description="Gross or net sales price of the asset on line 1v.")
    return value(price, evidence=[embedded("Line 1v. (b) Sales price."), instruction("ca.source_documents.2025_540nr_d_instructions.section_0006", "Enter in this column either the gross sales price or the net sales price.")])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_110", type="money", mode="user_entry")
def schedule_d_540nr_property_v_cost_basis(context):
    basis = fact(context, "capital_gain_loss_property_v_cost_or_basis", type="money", label="Property V cost or other basis", description="California cost or adjusted basis of the asset on line 1v.")
    return value(basis, evidence=[embedded("Line 1v. (c) Cost or other basis."), instruction("ca.source_documents.2025_540nr_d_instructions.section_0006", "Enter the cost or adjusted basis of\nthe asset for California purposes.")])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_111", type="money", mode="calculated", provides="capital_gain_loss_property_v_loss")
def schedule_d_540nr_property_v_loss(context):
    src = embedded("Line 1v. (d) Loss. If (c) is more than (b), subtract (b) from (c).")
    raw_b = field(context, "ca.source_documents.2025_540nr_d.page_1.field_109", type="money")
    raw_c = field(context, "ca.source_documents.2025_540nr_d.page_1.field_110", type="money")
    if raw_b is None and raw_c is None:
        return no_value(evidence=[src])
    b = raw_b if raw_b is not None else dollars(0)
    c = raw_c if raw_c is not None else dollars(0)
    if c > b:
        return value(c - b, evidence=[src])
    return no_value(evidence=[src])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_112", type="money", mode="calculated", provides="capital_gain_loss_property_v_gain")
def schedule_d_540nr_property_v_gain(context):
    src = embedded("Line 1v. (e) Gain. If (b) is more than (c), subtract (c) from (b).")
    raw_b = field(context, "ca.source_documents.2025_540nr_d.page_1.field_109", type="money")
    raw_c = field(context, "ca.source_documents.2025_540nr_d.page_1.field_110", type="money")
    if raw_b is None and raw_c is None:
        return no_value(evidence=[src])
    b = raw_b if raw_b is not None else dollars(0)
    c = raw_c if raw_c is not None else dollars(0)
    if b > c:
        return value(b - c, evidence=[src])
    return no_value(evidence=[src])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_113", type="money", mode="calculated", provides="ca_k1_net_capital_loss")
def schedule_d_540nr_line_2_k1_net_loss(context):
    src = instruction("ca.source_documents.2025_540nr_d_instructions.section_0006", "Enter the net loss on line 2, column (d) or the net gain on line 2, column (e).")
    net = fact(context, "ca_k1_net_capital_gain_or_loss", type="money", label="Net capital gain or (loss) from California Schedules K-1", description="Combined net gain or (loss) from all California Schedules K-1 (100S, 541, 565, and 568). Enter a loss as a negative number.")
    if net is None:
        return no_value(evidence=[src])
    if net < dollars(0):
        return value(abs(net), evidence=[src, embedded("Line 2. Net gain or (loss) shown on California Schedule(s) K-1 (100S, 541, 565, and 568), (d) Loss. If (c) is more than (b), subtract (b) from (c).")])
    return no_value(evidence=[src])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_114", type="money", mode="calculated", provides="ca_k1_net_capital_gain")
def schedule_d_540nr_line_2_k1_net_gain(context):
    src = instruction("ca.source_documents.2025_540nr_d_instructions.section_0006", "Enter the net loss on line 2, column (d) or the net gain on line 2, column (e).")
    net = fact(context, "ca_k1_net_capital_gain_or_loss", type="money", label="Net capital gain or (loss) from California Schedules K-1", description="Combined net gain or (loss) from all California Schedules K-1 (100S, 541, 565, and 568). Enter a loss as a negative number.")
    if net is None:
        return no_value(evidence=[src])
    if net > dollars(0):
        return value(net, evidence=[src, embedded("Line 2. Net gain or (loss) shown on California Schedule(s) K-1 (100S, 541, 565, and 568), (e) Gain. If (b) is more than (c), subtract (c) from (b).")])
    return no_value(evidence=[src])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_115", type="money", mode="user_entry")
def schedule_d_540nr_line_3_capital_gain_distributions(context):
    amt = fact(context, "capital_gain_distributions", type="money", label="Capital gain distributions", description="Distributed capital gain dividends from federal Form 1099-DIV, box 2a. Do not include undistributed gains from federal Form 2439.")
    return value(amt, evidence=[embedded("Line 3. Capital gain distributions (federal Form 1099-DIV, box 2a)."), instruction("ca.source_documents.2025_540nr_d_instructions.section_0006", "If you receive federal Form\n1099‑DIV, Dividends and Distributions, enter the amount of distributed capital gain dividends.")])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_116", type="money", mode="calculated", provides="total_capital_gains")
def schedule_d_540nr_line_4_total_gains(context):
    src = embedded("Line 4. Total 2025 gains from all sources. Add column (e) amounts of line 1, line 2, and line 3.")
    total = sum([
        field(context, "ca.source_documents.2025_540nr_d.page_1.field_7", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_d.page_1.field_12", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_d.page_1.field_17", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_d.page_1.field_22", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_d.page_1.field_27", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_d.page_1.field_32", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_d.page_1.field_37", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_d.page_1.field_42", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_d.page_1.field_47", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_d.page_1.field_52", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_d.page_1.field_57", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_d.page_1.field_62", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_d.page_1.field_67", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_d.page_1.field_72", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_d.page_1.field_77", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_d.page_1.field_82", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_d.page_1.field_87", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_d.page_1.field_92", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_d.page_1.field_97", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_d.page_1.field_102", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_d.page_1.field_107", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_d.page_1.field_112", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_d.page_1.field_114", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_d.page_1.field_115", type="money", blank="zero"),
    ])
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
            total = total + inst_26
        if inst_37 > dollars(0):
            total = total + inst_37
    sec1231_gain = semantic_value(context, "net_irc_section_1231_gain", type="money")
    if sec1231_gain is None:
        sec1231_gain = semantic_value(context, "section_1231_gain_or_loss", type="money")
    if sec1231_gain is not None and sec1231_gain > dollars(0):
        total = total + sec1231_gain
    return value(total, evidence=[src])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_117", type="money", mode="calculated", provides="total_current_year_capital_losses")
def schedule_d_540nr_line_5_total_losses(context):
    src = embedded("Line 5. 2025 loss. Add column (d) amounts of line 1 and line 2.")
    total = sum([
        field(context, "ca.source_documents.2025_540nr_d.page_1.field_6", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_d.page_1.field_11", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_d.page_1.field_16", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_d.page_1.field_21", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_d.page_1.field_26", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_d.page_1.field_31", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_d.page_1.field_36", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_d.page_1.field_41", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_d.page_1.field_46", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_d.page_1.field_51", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_d.page_1.field_56", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_d.page_1.field_61", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_d.page_1.field_66", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_d.page_1.field_71", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_d.page_1.field_76", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_d.page_1.field_81", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_d.page_1.field_86", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_d.page_1.field_91", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_d.page_1.field_96", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_d.page_1.field_101", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_d.page_1.field_106", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_d.page_1.field_111", type="money", blank="zero"),
        field(context, "ca.source_documents.2025_540nr_d.page_1.field_113", type="money", blank="zero"),
    ])
    return value(total, evidence=[src])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_118", type="money", mode="user_entry")
def schedule_d_540nr_line_6_loss_carryover(context):
    carryover = fact(
        context,
        "ca_capital_loss_carryover_prior_year",
        type="money",
        label="California capital loss carryover from 2024",
        description="California capital loss carryover from 2024 recalculated as if you had been a resident for all prior years (enter as a positive amount).",
    )
    return value(
        carryover,
        evidence=[
            embedded("Line 6. California capital loss carryover from 2024, if any. See instructions."),
            instruction(
                "ca.source_documents.2025_540nr_d_instructions.section_0006",
                "If you had California capital loss carryover from 2024, recalculate those losses as if you had been a resident for all\nprior years. Enter this amount on line 6.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr_d.page_1.field_119",
    type="money",
    mode="calculated",
    provides="total_capital_losses",
)
def schedule_d_540nr_line_7_total_loss(context):
    src = embedded("Line 7. Total 2025 loss. Add line 5 and line 6.")
    line_5 = field(context, "ca.source_documents.2025_540nr_d.page_1.field_117", type="money", blank="zero")
    line_6 = field(context, "ca.source_documents.2025_540nr_d.page_1.field_118", type="money", blank="zero")
    return value(line_5 + line_6, evidence=[src])


@field_rule(
    target="ca.source_documents.2025_540nr_d.page_1.field_120",
    type="money",
    mode="calculated",
    provides="net_capital_gain_or_loss",
)
def schedule_d_540nr_line_8_net_gain_or_loss(context):
    form_src = embedded("Line 8. Net gain or loss. Combine line 4 and line 7. If a loss, go to line 9. If a gain, go to line 10.")
    gain_src = instruction(
        "ca.source_documents.2025_540nr_d_instructions.section_0006",
        "If the amount on line 4 is more than the amount on line 7, subtract line 7 from line 4. Enter the diﬀerence as a gain on\nline 8.",
    )
    loss_src = instruction(
        "ca.source_documents.2025_540nr_d_instructions.section_0006",
        "If the amount on line 7 is more than the amount on line 4, subtract line 4 from line 7 and enter the diﬀerence as a\nnegative number on line 8.",
    )
    line_4 = field(context, "ca.source_documents.2025_540nr_d.page_1.field_116", type="money", blank="zero")
    line_7 = field(context, "ca.source_documents.2025_540nr_d.page_1.field_119", type="money", blank="zero")
    if line_4 > line_7:
        return value(line_4 - line_7, evidence=[form_src, gain_src])
    if line_7 > line_4:
        return value(line_4 - line_7, evidence=[form_src, loss_src])
    if line_4 == dollars(0) and line_7 == dollars(0):
        # A reported sale at basis has a real zero result, unlike an unused schedule.
        for proceeds in (
            field(context, "ca.source_documents.2025_540nr_d.page_1.field_4", type="money"),
            field(context, "ca.source_documents.2025_540nr_d.page_1.field_9", type="money"),
            field(context, "ca.source_documents.2025_540nr_d.page_1.field_14", type="money"),
            field(context, "ca.source_documents.2025_540nr_d.page_1.field_19", type="money"),
            field(context, "ca.source_documents.2025_540nr_d.page_1.field_24", type="money"),
            field(context, "ca.source_documents.2025_540nr_d.page_1.field_29", type="money"),
            field(context, "ca.source_documents.2025_540nr_d.page_1.field_34", type="money"),
            field(context, "ca.source_documents.2025_540nr_d.page_1.field_39", type="money"),
            field(context, "ca.source_documents.2025_540nr_d.page_1.field_44", type="money"),
            field(context, "ca.source_documents.2025_540nr_d.page_1.field_49", type="money"),
            field(context, "ca.source_documents.2025_540nr_d.page_1.field_54", type="money"),
            field(context, "ca.source_documents.2025_540nr_d.page_1.field_59", type="money"),
            field(context, "ca.source_documents.2025_540nr_d.page_1.field_64", type="money"),
            field(context, "ca.source_documents.2025_540nr_d.page_1.field_69", type="money"),
            field(context, "ca.source_documents.2025_540nr_d.page_1.field_74", type="money"),
            field(context, "ca.source_documents.2025_540nr_d.page_1.field_79", type="money"),
            field(context, "ca.source_documents.2025_540nr_d.page_1.field_84", type="money"),
            field(context, "ca.source_documents.2025_540nr_d.page_1.field_89", type="money"),
            field(context, "ca.source_documents.2025_540nr_d.page_1.field_94", type="money"),
            field(context, "ca.source_documents.2025_540nr_d.page_1.field_99", type="money"),
            field(context, "ca.source_documents.2025_540nr_d.page_1.field_104", type="money"),
            field(context, "ca.source_documents.2025_540nr_d.page_1.field_109", type="money"),
        ):
            if proceeds is not None:
                return value(dollars(0), evidence=[form_src])
        return no_value(evidence=[form_src])
    return value(dollars(0), evidence=[form_src])


@field_rule(
    target="ca.source_documents.2025_540nr_d.page_1.field_121",
    type="money",
    mode="calculated",
    provides="allowable_capital_loss",
)
def schedule_d_540nr_line_9_allowable_loss(context):
    form_src = embedded(
        "Line 9. If line 8 is a loss, enter the smaller of: a the loss on line 8. b $3,000 ($1,500 if married/R D P filing separate). See instructions."
    )
    inst_src = instruction(
        "ca.source_documents.2025_540nr_d_instructions.section_0006",
        "If line 8 is a net capital loss, enter the smaller of the loss on line 8 or $3,000 ($1,500 if married or an RDP ﬁling\nseparately).",
    )
    line_8 = field(context, "ca.source_documents.2025_540nr_d.page_1.field_120", type="money")
    if line_8 is None or line_8 >= dollars(0):
        return no_value(evidence=[form_src, inst_src])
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
        return no_value(evidence=[form_src, inst_src])
    limit = dollars(1500) if filing_status == "married_filing_separately" else dollars(3000)
    return value(min(abs(line_8), limit), evidence=[form_src, inst_src])


@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_122", type="money", mode="user_entry")
def schedule_d_540nr_line_10_federal_gain_or_loss(context):
    federal_gain_or_loss = fact(
        context,
        "capital_gain_or_loss_federal_amount",
        type="money",
        label="Federal capital gain or (loss)",
        description="Gain or (loss) from federal Form 1040 or 1040-SR, line 7a. Enter a loss as a negative number.",
    )
    return value(
        federal_gain_or_loss,
        evidence=[embedded("Line 10. Enter the gain or (loss) from federal Form 1040 or 1040-SR, line 7a.")],
    )

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_123", type="money", mode="calculated", provides="ca_capital_gain_or_loss")
def schedule_d_540nr_line_11_ca_gain_or_loss(context):
    src = embedded("11 Enter the California gain from line 8 or (loss) from line 9")
    line_8 = field(context, "ca.source_documents.2025_540nr_d.page_1.field_120", type="money")
    if line_8 is None:
        return no_value(evidence=[src])
    if line_8 >= dollars(0):
        return value(line_8, evidence=[src])
    line_9 = field(context, "ca.source_documents.2025_540nr_d.page_1.field_121", type="money")
    if line_9 is None:
        return no_value(evidence=[src])
    return value(-line_9, evidence=[src])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_124", type="money", mode="calculated", provides="capital_gain_adjustment_subtraction")
def schedule_d_540nr_line_12a_subtraction(context):
    src = embedded("12a If line 10 is more than line 11, enter the difference here and on Sch. CA (540NR), Part II, Section A, line 7a, col. B")
    instr = instruction("ca.source_documents.2025_540nr_d_instructions.section_0006", "Compare the amounts entered on line 10 and line 11 to ﬁgure the adjustment to enter on Schedule CA (540NR), Part\nII, Section A, line 7a, column B.")
    line_10 = field(context, "ca.source_documents.2025_540nr_d.page_1.field_122", type="money", blank="zero")
    line_11 = field(context, "ca.source_documents.2025_540nr_d.page_1.field_123", type="money")
    if line_11 is None:
        return no_value(evidence=[src, instr])
    if line_10 > line_11:
        return value(line_10 - line_11, evidence=[src, instr])
    return no_value(evidence=[src, instr])

@field_rule(target="ca.source_documents.2025_540nr_d.page_1.field_125", type="money", mode="calculated", provides="capital_gain_adjustment_addition")
def schedule_d_540nr_line_12b_addition(context):
    src = embedded("b If line 10 is less than line 11, enter the difference here and on Sch. CA (540NR), Part II, Section A, line 7a, col. C")
    instr = instruction("ca.source_documents.2025_540nr_d_instructions.section_0006", "Compare the amounts entered on line 10 and line 11 to ﬁgure the adjustment to enter on Schedule CA (540NR), Part\nII, Section A, line 7a, column C.")
    line_10 = field(context, "ca.source_documents.2025_540nr_d.page_1.field_122", type="money", blank="zero")
    line_11 = field(context, "ca.source_documents.2025_540nr_d.page_1.field_123", type="money")
    if line_11 is None:
        return no_value(evidence=[src, instr])
    if line_11 > line_10:
        return value(line_11 - line_10, evidence=[src, instr])
    return no_value(evidence=[src, instr])
