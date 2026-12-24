@field_rule(target="ny.source_documents.it241_2025_fill_in.page_1.field_1", type="date", mode="user_entry")
def fiscal_year_beginning(context):
    start_date = fact(context, "fiscal_year_beginning_date", type="date", label="Fiscal-year filers enter tax period: beginning")
    return value(start_date, evidence=[embedded("Fiscal-year filers enter tax period:"), embedded("beginning")])

@field_rule(target="ny.source_documents.it241_2025_fill_in.page_1.field_2", type="date", mode="user_entry")
def fiscal_year_ending(context):
    end_date = fact(context, "fiscal_year_ending_date", type="date", label="Fiscal-year filers enter tax period: and ending")
    return value(end_date, evidence=[embedded("Fiscal-year filers enter tax period:"), embedded("and ending")])

@field_rule(target="ny.source_documents.it241_2025_fill_in.page_1.field_3", type="text", mode="copied")
def taxpayer_name_copied(context):
    name = fact(context, "taxpayer_name", type="text", label="Name(s) as shown on return")
    return value(name, evidence=[embedded("Name(s) as shown on return")])

@field_rule(target="ny.source_documents.it241_2025_fill_in.page_1.field_4", type="text", mode="copied")
def taxpayer_id_copied(context):
    identifying_number = fact(context, "taxpayer_id", type="text", label="Identifying number as shown on return")
    return value(identifying_number, evidence=[embedded("Identifying number as shown on return")])

@field_rule(target="ny.source_documents.it241_2025_fill_in.page_1.field_5", type="date", mode="user_entry")
def bioheating_purchase_1_date(context):
    purchase_date = fact(context, "clean_heating_fuel_purchase_date.bioheating_purchase_1", type="date", label="Part 1 column A Purchase date")
    return value(purchase_date, evidence=[embedded("A"), embedded("Purchase date"), instruction("ny.source_documents.it241i_2025.section_0006", "Enter the date you purchased the bioheating fuel:")])

@field_rule(target="ny.source_documents.it241_2025_fill_in.page_1.field_6", type="whole_number", mode="user_entry")
def bioheating_purchase_1_gallons(context):
    gallons = fact(context, "clean_heating_fuel_gallons.bioheating_purchase_1", type="whole_number", label="Part 1 column B Gallons of bioheating fuel eligible for credit")
    return value(gallons, evidence=[embedded("B"), embedded("Gallons of bioheating fuel"), embedded("eligible for credit")])

@field_rule(target="ny.source_documents.it241_2025_fill_in.page_1.field_7", type="rate", mode="user_entry")
def bioheating_purchase_1_percentage(context):
    percentage = fact(context, "clean_heating_fuel_biodiesel_percentage.bioheating_purchase_1", type="rate", label="Part 1 column C Percentage of biodiesel per gallon of bioheating fuel (enter as a decimal; at least .06, not to exceed .20)")
    return value(percentage, evidence=[embedded("C"), embedded("Percentage of biodiesel per gallon of bioheating fuel"), embedded("(enter as a decimal; at least .06, not to exceed .20)")])

@field_rule(target="ny.source_documents.it241_2025_fill_in.page_1.field_8", type="money", mode="calculated", provides="clean_heating_fuel_credit_amount_row_1")
def bioheating_purchase_1_credit(context):
    gallons = field(context, "ny.source_documents.it241_2025_fill_in.page_1.field_6", type="whole_number")
    percentage = field(context, "ny.source_documents.it241_2025_fill_in.page_1.field_7", type="rate")
    cite = embedded("Multiply column B by column C")
    if gallons is None or percentage is None:
        return no_value(evidence=[cite])
    if percentage < 0.06 or gallons <= 0:
        return no_value(evidence=[cite])
    return value(round_cents(dollars(gallons) * min(percentage, 0.20)), evidence=[cite, embedded("D")])

@field_rule(target="ny.source_documents.it241_2025_fill_in.page_1.field_9", type="date", mode="user_entry")
def bioheating_purchase_2_date(context):
    purchase_date = fact(context, "clean_heating_fuel_purchase_date.bioheating_purchase_2", type="date", label="Part 1 column A Purchase date")
    return value(purchase_date, evidence=[embedded("A"), embedded("Purchase date"), instruction("ny.source_documents.it241i_2025.section_0006", "Enter the date you purchased the bioheating fuel:")])

@field_rule(target="ny.source_documents.it241_2025_fill_in.page_1.field_10", type="whole_number", mode="user_entry")
def bioheating_purchase_2_gallons(context):
    gallons = fact(context, "clean_heating_fuel_gallons.bioheating_purchase_2", type="whole_number", label="Part 1 column B Gallons of bioheating fuel eligible for credit")
    return value(gallons, evidence=[embedded("B"), embedded("Gallons of bioheating fuel"), embedded("eligible for credit")])

@field_rule(target="ny.source_documents.it241_2025_fill_in.page_1.field_11", type="rate", mode="user_entry")
def bioheating_purchase_2_percentage(context):
    percentage = fact(context, "clean_heating_fuel_biodiesel_percentage.bioheating_purchase_2", type="rate", label="Part 1 column C Percentage of biodiesel per gallon of bioheating fuel (enter as a decimal; at least .06, not to exceed .20)")
    return value(percentage, evidence=[embedded("C"), embedded("Percentage of biodiesel per gallon of bioheating fuel"), embedded("(enter as a decimal; at least .06, not to exceed .20)")])

@field_rule(target="ny.source_documents.it241_2025_fill_in.page_1.field_12", type="money", mode="calculated", provides="clean_heating_fuel_credit_amount_row_2")
def bioheating_purchase_2_credit(context):
    gallons = field(context, "ny.source_documents.it241_2025_fill_in.page_1.field_10", type="whole_number")
    percentage = field(context, "ny.source_documents.it241_2025_fill_in.page_1.field_11", type="rate")
    cite = embedded("Multiply column B by column C")
    if gallons is None or percentage is None:
        return no_value(evidence=[cite])
    if percentage < 0.06 or gallons <= 0:
        return no_value(evidence=[cite])
    return value(round_cents(dollars(gallons) * min(percentage, 0.20)), evidence=[cite, embedded("D")])

@field_rule(target="ny.source_documents.it241_2025_fill_in.page_1.field_13", type="date", mode="user_entry")
def bioheating_purchase_3_date(context):
    purchase_date = fact(context, "clean_heating_fuel_purchase_date.bioheating_purchase_3", type="date", label="Part 1 column A Purchase date")
    return value(purchase_date, evidence=[embedded("A"), embedded("Purchase date"), instruction("ny.source_documents.it241i_2025.section_0006", "Enter the date you purchased the bioheating fuel:")])

@field_rule(target="ny.source_documents.it241_2025_fill_in.page_1.field_14", type="whole_number", mode="user_entry")
def bioheating_purchase_3_gallons(context):
    gallons = fact(context, "clean_heating_fuel_gallons.bioheating_purchase_3", type="whole_number", label="Part 1 column B Gallons of bioheating fuel eligible for credit")
    return value(gallons, evidence=[embedded("B"), embedded("Gallons of bioheating fuel"), embedded("eligible for credit")])

@field_rule(target="ny.source_documents.it241_2025_fill_in.page_1.field_15", type="rate", mode="user_entry")
def bioheating_purchase_3_percentage(context):
    percentage = fact(context, "clean_heating_fuel_biodiesel_percentage.bioheating_purchase_3", type="rate", label="Part 1 column C Percentage of biodiesel per gallon of bioheating fuel (enter as a decimal; at least .06, not to exceed .20)")
    return value(percentage, evidence=[embedded("C"), embedded("Percentage of biodiesel per gallon of bioheating fuel"), embedded("(enter as a decimal; at least .06, not to exceed .20)")])

@field_rule(target="ny.source_documents.it241_2025_fill_in.page_1.field_16", type="money", mode="calculated", provides="clean_heating_fuel_credit_amount_row_3")
def bioheating_purchase_3_credit(context):
    gallons = field(context, "ny.source_documents.it241_2025_fill_in.page_1.field_14", type="whole_number")
    percentage = field(context, "ny.source_documents.it241_2025_fill_in.page_1.field_15", type="rate")
    cite = embedded("Multiply column B by column C")
    if gallons is None or percentage is None:
        return no_value(evidence=[cite])
    if percentage < 0.06 or gallons <= 0:
        return no_value(evidence=[cite])
    return value(round_cents(dollars(gallons) * min(percentage, 0.20)), evidence=[cite, embedded("D")])

@field_rule(target="ny.source_documents.it241_2025_fill_in.page_1.field_17", type="date", mode="user_entry")
def bioheating_purchase_4_date(context):
    purchase_date = fact(context, "clean_heating_fuel_purchase_date.bioheating_purchase_4", type="date", label="Part 1 column A Purchase date")
    return value(purchase_date, evidence=[embedded("A"), embedded("Purchase date"), instruction("ny.source_documents.it241i_2025.section_0006", "Enter the date you purchased the bioheating fuel:")])

@field_rule(target="ny.source_documents.it241_2025_fill_in.page_1.field_18", type="whole_number", mode="user_entry")
def bioheating_purchase_4_gallons(context):
    gallons = fact(context, "clean_heating_fuel_gallons.bioheating_purchase_4", type="whole_number", label="Part 1 column B Gallons of bioheating fuel eligible for credit")
    return value(gallons, evidence=[embedded("B"), embedded("Gallons of bioheating fuel"), embedded("eligible for credit")])

@field_rule(target="ny.source_documents.it241_2025_fill_in.page_1.field_19", type="rate", mode="user_entry")
def bioheating_purchase_4_percentage(context):
    percentage = fact(context, "clean_heating_fuel_biodiesel_percentage.bioheating_purchase_4", type="rate", label="Part 1 column C Percentage of biodiesel per gallon of bioheating fuel (enter as a decimal; at least .06, not to exceed .20)")
    return value(percentage, evidence=[embedded("C"), embedded("Percentage of biodiesel per gallon of bioheating fuel"), embedded("(enter as a decimal; at least .06, not to exceed .20)")])

@field_rule(target="ny.source_documents.it241_2025_fill_in.page_1.field_20", type="money", mode="calculated", provides="clean_heating_fuel_credit_amount_row_4")
def bioheating_purchase_4_credit(context):
    gallons = field(context, "ny.source_documents.it241_2025_fill_in.page_1.field_18", type="whole_number")
    percentage = field(context, "ny.source_documents.it241_2025_fill_in.page_1.field_19", type="rate")
    cite = embedded("Multiply column B by column C")
    if gallons is None or percentage is None:
        return no_value(evidence=[cite])
    if percentage < 0.06 or gallons <= 0:
        return no_value(evidence=[cite])
    return value(round_cents(dollars(gallons) * min(percentage, 0.20)), evidence=[cite, embedded("D")])

@field_rule(target="ny.source_documents.it241_2025_fill_in.page_1.field_21", type="money", mode="user_entry")
def additional_forms_total_column_d(context):
    total = fact(
        context,
        "clean_heating_fuel_credit_additional_forms",
        type="money",
        label="Total of column D amounts from additional forms, if any",
    )
    return value(
        total,
        evidence=[
            embedded("1 Total of column D amounts from additional forms, if any.............................................................."),
            embedded("1"),
        ],
    )

@field_rule(target="ny.source_documents.it241_2025_fill_in.page_1.field_22", type="money", mode="calculated", provides="clean_heating_fuel_credit")
def clean_heating_fuel_credit_line_2(context):
    row_1 = field(context, "ny.source_documents.it241_2025_fill_in.page_1.field_8", type="money")
    row_2 = field(context, "ny.source_documents.it241_2025_fill_in.page_1.field_12", type="money")
    row_3 = field(context, "ny.source_documents.it241_2025_fill_in.page_1.field_16", type="money")
    row_4 = field(context, "ny.source_documents.it241_2025_fill_in.page_1.field_20", type="money")
    line_1 = field(context, "ny.source_documents.it241_2025_fill_in.page_1.field_21", type="money")
    cite = embedded("2 Clean heating fuel credit (add the column D amounts, including any amount on line 1; see instructions).....")
    if row_1 is None and row_2 is None and row_3 is None and row_4 is None and line_1 is None:
        return no_value(evidence=[cite])
    r1 = field(context, "ny.source_documents.it241_2025_fill_in.page_1.field_8", type="money", blank="zero")
    r2 = field(context, "ny.source_documents.it241_2025_fill_in.page_1.field_12", type="money", blank="zero")
    r3 = field(context, "ny.source_documents.it241_2025_fill_in.page_1.field_16", type="money", blank="zero")
    r4 = field(context, "ny.source_documents.it241_2025_fill_in.page_1.field_20", type="money", blank="zero")
    l1 = field(context, "ny.source_documents.it241_2025_fill_in.page_1.field_21", type="money", blank="zero")
    total = r1 + r2 + r3 + r4 + l1
    return value(total, evidence=[cite])

@field_rule(target="ny.source_documents.it241_2025_fill_in.page_1.field_23", type="text", mode="user_entry")
def pass_through_entity_1_name(context):
    name = fact(
        context,
        "pass_through_entity_name.pass_through_entity_1",
        type="text",
        label="Part 2 Name of entity",
    )
    return value(name, evidence=[embedded("Name of entity")])

@field_rule(target="ny.source_documents.it241_2025_fill_in.page_1.field_24", type="text", mode="user_entry")
def pass_through_entity_1_type(context):
    entity_type = fact(
        context,
        "pass_through_entity_type.pass_through_entity_1",
        type="text",
        label="Part 2 Type",
    )
    return value(
        entity_type,
        evidence=[
            embedded("Type"),
            embedded("For Type, enter P for partnership, S for S corporation, or ET for estate or trust."),
        ],
    )

@field_rule(target="ny.source_documents.it241_2025_fill_in.page_1.field_25", type="text", mode="user_entry")
def pass_through_entity_1_ein(context):
    ein = fact(
        context,
        "pass_through_entity_ein.pass_through_entity_1",
        type="text",
        label="Part 2 Employer identification number",
    )
    return value(ein, evidence=[embedded("Employer identification number")])

@field_rule(target="ny.source_documents.it241_2025_fill_in.page_1.field_26", type="text", mode="user_entry")
def pass_through_entity_2_name(context):
    name = fact(
        context,
        "pass_through_entity_name.pass_through_entity_2",
        type="text",
        label="Part 2 Name of entity",
    )
    return value(name, evidence=[embedded("Name of entity")])

@field_rule(target="ny.source_documents.it241_2025_fill_in.page_1.field_27", type="text", mode="user_entry")
def pass_through_entity_2_type(context):
    entity_type = fact(
        context,
        "pass_through_entity_type.pass_through_entity_2",
        type="text",
        label="Part 2 Type",
    )
    return value(
        entity_type,
        evidence=[
            embedded("Type"),
            embedded("For Type, enter P for partnership, S for S corporation, or ET for estate or trust."),
        ],
    )

@field_rule(target="ny.source_documents.it241_2025_fill_in.page_1.field_28", type="text", mode="user_entry")
def pass_through_entity_2_ein(context):
    ein = fact(
        context,
        "pass_through_entity_ein.pass_through_entity_2",
        type="text",
        label="Part 2 Employer identification number",
    )
    return value(ein, evidence=[embedded("Employer identification number")])

@field_rule(target="ny.source_documents.it241_2025_fill_in.page_1.field_29", type="text", mode="user_entry")
def pass_through_entity_3_name(context):
    name = fact(
        context,
        "pass_through_entity_name.pass_through_entity_3",
        type="text",
        label="Part 2 Name of entity",
    )
    return value(name, evidence=[embedded("Name of entity")])

@field_rule(target="ny.source_documents.it241_2025_fill_in.page_1.field_30", type="text", mode="user_entry")
def pass_through_entity_3_type(context):
    entity_type = fact(
        context,
        "pass_through_entity_type.pass_through_entity_3",
        type="text",
        label="Part 2 Type",
    )
    return value(
        entity_type,
        evidence=[
            embedded("Type"),
            embedded("For Type, enter P for partnership, S for S corporation, or ET for estate or trust."),
        ],
    )

@field_rule(target="ny.source_documents.it241_2025_fill_in.page_1.field_31", type="text", mode="user_entry")
def pass_through_entity_3_ein(context):
    ein = fact(
        context,
        "pass_through_entity_ein.pass_through_entity_3",
        type="text",
        label="Part 2 Employer identification number",
    )
    return value(ein, evidence=[embedded("Employer identification number")])

@field_rule(target="ny.source_documents.it241_2025_fill_in.page_1.field_32", type="text", mode="user_entry")
def pass_through_entity_4_name(context):
    name = fact(
        context,
        "pass_through_entity_name.pass_through_entity_4",
        type="text",
        label="Part 2 Name of entity",
    )
    return value(name, evidence=[embedded("Name of entity")])

@field_rule(target="ny.source_documents.it241_2025_fill_in.page_1.field_33", type="text", mode="user_entry")
def pass_through_entity_4_type(context):
    entity_type = fact(
        context,
        "pass_through_entity_type.pass_through_entity_4",
        type="text",
        label="Part 2 Type",
    )
    return value(
        entity_type,
        evidence=[
            embedded("Type"),
            embedded("For Type, enter P for partnership, S for S corporation, or ET for estate or trust."),
        ],
    )

@field_rule(target="ny.source_documents.it241_2025_fill_in.page_1.field_34", type="text", mode="user_entry")
def pass_through_entity_4_ein(context):
    ein = fact(
        context,
        "pass_through_entity_ein.pass_through_entity_4",
        type="text",
        label="Part 2 Employer identification number",
    )
    return value(ein, evidence=[embedded("Employer identification number")])

@field_rule(target="ny.source_documents.it241_2025_fill_in.page_1.field_35", type="money", mode="user_entry")
def partnership_share_of_credit_line_3(context):
    share = fact(
        context,
        "partnership_share_of_clean_heating_fuel_credit",
        type="money",
        label="Partner 3 Enter your share of the credit from your partnership",
    )
    return value(
        share,
        evidence=[
            embedded("Partner"),
            embedded("3 Enter your share of the credit from your partnership ......................................"),
            embedded("3"),
            instruction("ny.source_documents.it241i_2025.section_0008", "Enter your share of the credit you received from a partnership,\nNew York S corporation, or estate or trust in Part 3."),
        ],
    )

@field_rule(target="ny.source_documents.it241_2025_fill_in.page_1.field_36", type="money", mode="user_entry")
def s_corporation_shareholder_share_of_credit_line_4(context):
    share = fact(
        context,
        "s_corporation_shareholder_share_of_clean_heating_fuel_credit",
        type="money",
        label="S corporation shareholder 4 Enter your share of the credit from your S corporation",
    )
    return value(
        share,
        evidence=[
            embedded("S corporation"),
            embedded("shareholder"),
            embedded("4 Enter your share of the credit from your S corporation ..................................."),
            embedded("4"),
            instruction("ny.source_documents.it241i_2025.section_0008", "Enter your share of the credit you received from a partnership,\nNew York S corporation, or estate or trust in Part 3."),
        ],
    )

@field_rule(target="ny.source_documents.it241_2025_fill_in.page_1.field_37", type="money", mode="user_entry")
def beneficiary_share_of_credit_line_5(context):
    share = fact(
        context,
        "beneficiary_share_of_clean_heating_fuel_credit",
        type="money",
        label="Beneficiary 5 Enter your share of the credit from the fiduciary’s Form IT-241, Part 4, column C",
    )
    return value(
        share,
        evidence=[
            embedded("Beneficiary"),
            embedded("5 Enter your share of the credit from the fiduciary’s Form IT-241, Part 4,"),
            embedded("column C......................................................................................................"),
            embedded("5"),
            instruction("ny.source_documents.it241i_2025.section_0008", "Estate or trust: Include on line 5 only your share of the credit\nfrom another estate or trust."),
        ],
    )

@field_rule(target="ny.source_documents.it241_2025_fill_in.page_1.field_38", type="money", mode="calculated", provides="total_pass_through_clean_heating_fuel_credit")
def total_pass_through_credit_line_6(context):
    line_3 = field(context, "ny.source_documents.it241_2025_fill_in.page_1.field_35", type="money")
    line_4 = field(context, "ny.source_documents.it241_2025_fill_in.page_1.field_36", type="money")
    line_5 = field(context, "ny.source_documents.it241_2025_fill_in.page_1.field_37", type="money")
    cite = embedded("6 Total (add lines 3, 4, and 5) ................................................................................")
    if line_3 is None and line_4 is None and line_5 is None:
        return no_value(evidence=[cite])
    l3 = field(context, "ny.source_documents.it241_2025_fill_in.page_1.field_35", type="money", blank="zero")
    l4 = field(context, "ny.source_documents.it241_2025_fill_in.page_1.field_36", type="money", blank="zero")
    l5 = field(context, "ny.source_documents.it241_2025_fill_in.page_1.field_37", type="money", blank="zero")
    return value(l3 + l4 + l5, evidence=[cite, embedded("6")])

@field_rule(target="ny.source_documents.it241_2025_fill_in.page_2.field_1", type="money", mode="calculated", provides="fiduciary_total_clean_heating_fuel_credit")
def fiduciary_total_credit_part_4(context):
    line_2 = field(context, "ny.source_documents.it241_2025_fill_in.page_1.field_22", type="money")
    line_6 = field(context, "ny.source_documents.it241_2025_fill_in.page_1.field_38", type="money")
    cite = embedded("Total (fiduciaries, enter the amount from line 2 plus the amount from line 6)")
    if line_2 is None and line_6 is None:
        return no_value(evidence=[cite])
    l2 = field(context, "ny.source_documents.it241_2025_fill_in.page_1.field_22", type="money", blank="zero")
    l6 = field(context, "ny.source_documents.it241_2025_fill_in.page_1.field_38", type="money", blank="zero")
    return value(l2 + l6, evidence=[cite])

@field_rule(target="ny.source_documents.it241_2025_fill_in.page_2.field_2", type="text", mode="user_entry")
def beneficiary_1_name_part_4(context):
    name = fact(
        context,
        "beneficiary_name.beneficiary_1",
        type="text",
        label="Part 4 column A Beneficiary’s name (same as on Form IT-205, Schedule C)",
    )
    return value(name, evidence=[embedded("Beneficiary’s name (same as on Form IT-205, Schedule C)")])

@field_rule(target="ny.source_documents.it241_2025_fill_in.page_2.field_3", type="text", mode="user_entry")
def beneficiary_1_id_part_4(context):
    id_num = fact(
        context,
        "beneficiary_id.beneficiary_1",
        type="text",
        label="Part 4 column B Identifying number",
    )
    return value(id_num, evidence=[embedded("Identifying number")])

@field_rule(target="ny.source_documents.it241_2025_fill_in.page_2.field_4", type="money", mode="user_entry")
def beneficiary_1_share_of_credit_part_4(context):
    share = fact(
        context,
        "beneficiary_allocated_share_of_clean_heating_fuel_credit.beneficiary_1",
        type="money",
        label="Part 4 column C Share of clean heating fuel credit",
    )
    return value(
        share,
        evidence=[
            embedded("Share of clean heating fuel credit"),
            instruction("ny.source_documents.it241i_2025.section_0009", "If an estate or trust\nallocates or assigns the credits to its beneficiaries, it must base\nthe division on each beneficiary’s proportionate share of the\nincome of the estate or trust."),
        ],
    )

@field_rule(target="ny.source_documents.it241_2025_fill_in.page_2.field_5", type="text", mode="user_entry")
def beneficiary_2_name_part_4(context):
    name = fact(
        context,
        "beneficiary_name.beneficiary_2",
        type="text",
        label="Part 4 column A Beneficiary’s name (same as on Form IT-205, Schedule C)",
    )
    return value(name, evidence=[embedded("Beneficiary’s name (same as on Form IT-205, Schedule C)")])

@field_rule(target="ny.source_documents.it241_2025_fill_in.page_2.field_6", type="text", mode="user_entry")
def beneficiary_2_id_part_4(context):
    id_num = fact(
        context,
        "beneficiary_id.beneficiary_2",
        type="text",
        label="Part 4 column B Identifying number",
    )
    return value(id_num, evidence=[embedded("Identifying number")])

@field_rule(target="ny.source_documents.it241_2025_fill_in.page_2.field_7", type="money", mode="user_entry")
def beneficiary_2_share_of_credit_part_4(context):
    share = fact(
        context,
        "beneficiary_allocated_share_of_clean_heating_fuel_credit.beneficiary_2",
        type="money",
        label="Part 4 column C Share of clean heating fuel credit",
    )
    return value(
        share,
        evidence=[
            embedded("Share of clean heating fuel credit"),
            instruction("ny.source_documents.it241i_2025.section_0009", "If an estate or trust\nallocates or assigns the credits to its beneficiaries, it must base\nthe division on each beneficiary’s proportionate share of the\nincome of the estate or trust."),
        ],
    )

@field_rule(target="ny.source_documents.it241_2025_fill_in.page_2.field_8", type="text", mode="user_entry")
def fiduciary_identifying_number_part_4(context):
    fid_id = fact(
        context,
        "fiduciary_id",
        type="text",
        label="Part 4 Fiduciary column B Identifying number",
    )
    return value(fid_id, evidence=[embedded("Fiduciary"), embedded("Identifying number")])

@field_rule(target="ny.source_documents.it241_2025_fill_in.page_2.field_9", type="money", mode="user_entry")
def fiduciary_share_of_clean_heating_fuel_credit_part_4(context):
    share = fact(
        context,
        "fiduciary_share_of_clean_heating_fuel_credit",
        type="money",
        label="Part 4 Fiduciary column C Share of clean heating fuel credit",
    )
    return value(
        share,
        evidence=[
            embedded("Fiduciary"),
            embedded("Share of clean heating fuel credit"),
        ],
    )

@field_rule(
    target="ny.source_documents.it241_2025_fill_in.page_2.field_10",
    type="money",
    mode="calculated",
    provides="individual_and_partnership_clean_heating_fuel_credit",
)
def individual_and_partnership_credit_line_7(context):
    line_2 = field(context, "ny.source_documents.it241_2025_fill_in.page_1.field_22", type="money")
    cite = embedded("7 Enter the amount, or your share of the amount, from line 2 ....")
    if line_2 is None:
        return no_value(evidence=[cite])
    return value(
        line_2,
        evidence=[
            cite,
            embedded("Individual and partnership"),
            embedded("7"),
        ],
    )

@field_rule(target="ny.source_documents.it241_2025_fill_in.page_2.field_11", type="money", mode="copied")
def total_pass_through_credit_line_8(context):
    line_6 = field(context, "ny.source_documents.it241_2025_fill_in.page_1.field_38", type="money")
    cite = embedded("8 Enter the amount from line 6.....................................................")
    if line_6 is None:
        return no_value(evidence=[cite])
    return value(
        line_6,
        evidence=[
            cite,
            embedded("Partner, S corporation"),
            embedded("shareholder, beneficiary"),
            embedded("8"),
        ],
    )

@field_rule(target="ny.source_documents.it241_2025_fill_in.page_2.field_12", type="money", mode="copied")
def fiduciary_credit_line_9(context):
    credit = fact(
        context,
        "fiduciary_clean_heating_fuel_credit",
        type="money",
        label="Fiduciary 9 Enter the amount from Part 4, Fiduciary line, column C",
    )
    cite = embedded("9 Enter the amount from Part 4, Fiduciary line, column C ..........")
    if credit is None:
        return no_value(evidence=[cite])
    return value(
        credit,
        evidence=[
            cite,
            embedded("Fiduciary"),
            embedded("9"),
        ],
    )

@field_rule(
    target="ny.source_documents.it241_2025_fill_in.page_2.field_13",
    type="money",
    mode="calculated",
    provides="total_clean_heating_fuel_credit",
)
def total_clean_heating_fuel_credit_line_10(context):
    line_7 = field(context, "ny.source_documents.it241_2025_fill_in.page_2.field_10", type="money")
    line_8 = field(context, "ny.source_documents.it241_2025_fill_in.page_2.field_11", type="money")
    line_9 = field(context, "ny.source_documents.it241_2025_fill_in.page_2.field_12", type="money")
    cite = embedded("(add lines 7, 8, and 9; see instructions) ......................................")
    if line_7 is None and line_8 is None and line_9 is None:
        return no_value(evidence=[cite])
    l7 = field(context, "ny.source_documents.it241_2025_fill_in.page_2.field_10", type="money", blank="zero")
    l8 = field(context, "ny.source_documents.it241_2025_fill_in.page_2.field_11", type="money", blank="zero")
    l9 = field(context, "ny.source_documents.it241_2025_fill_in.page_2.field_12", type="money", blank="zero")
    total = l7 + l8 + l9
    return value(
        total,
        evidence=[
            embedded("10 Total clean heating fuel credit"),
            cite,
            embedded("10"),
        ],
    )
