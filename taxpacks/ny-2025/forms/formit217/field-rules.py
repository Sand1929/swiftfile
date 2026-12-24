@field_rule(
    target="ny.source_documents.it217_2025_fill_in.page_1.field_1",
    type="text",
    mode="copied",
)
def name_as_shown_on_return(context):
    val = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name as shown on income tax return or sales and use tax return",
    )
    if val is None:
        return no_value(evidence=[embedded("Name(s) as shown on return")])
    return value(val, evidence=[embedded("Name(s) as shown on return")])


@field_rule(
    target="ny.source_documents.it217_2025_fill_in.page_1.field_2",
    type="text",
    mode="copied",
)
def identifying_number_as_shown_on_return(context):
    val = fact(
        context,
        "taxpayer_identifying_number",
        type="text",
        label="Identifying number as shown on return",
    )
    if val is None:
        return no_value(evidence=[embedded("Identifying number as shown on return")])
    return value(val, evidence=[embedded("Identifying number as shown on return")])


@field_rule(
    target="ny.source_documents.it217_2025_fill_in.page_1.field_3",
    type="choice",
    mode="choice",
)
def had_qualified_agricultural_property_yes(context):
    ans = choice(
        context,
        "had_qualified_agricultural_property",
        label="A Did you have qualified agricultural property for the tax year?",
        options={"yes": "Yes", "no": "No"},
    )
    source = embedded("A Did you have qualified agricultural property")
    if ans == "yes":
        return value("yes", evidence=[source])
    return no_value(evidence=[source])


@field_rule(
    target="ny.source_documents.it217_2025_fill_in.page_1.field_4",
    type="choice",
    mode="choice",
)
def had_qualified_agricultural_property_no(context):
    ans = choice(
        context,
        "had_qualified_agricultural_property",
        label="A Did you have qualified agricultural property for the tax year?",
        options={"yes": "Yes", "no": "No"},
    )
    source = embedded("A Did you have qualified agricultural property")
    if ans == "no":
        return value("no", evidence=[source])
    return no_value(evidence=[source])

@field_rule(
    target="ny.source_documents.it217_2025_fill_in.page_1.field_5",
    type="choice",
    mode="choice",
)
def eligible_school_district_property_taxes_paid_yes(context):
    ans = choice(
        context,
        "eligible_school_district_property_taxes_paid",
        label="Were eligible school district property taxes paid on that property during the tax year?",
        options={"yes": "Yes", "no": "No"},
    )
    source = embedded("B Were eligible school district property")
    if ans == "yes":
        return value("yes", evidence=[source])
    return no_value(evidence=[source])


@field_rule(
    target="ny.source_documents.it217_2025_fill_in.page_1.field_6",
    type="choice",
    mode="choice",
)
def eligible_school_district_property_taxes_paid_no(context):
    ans = choice(
        context,
        "eligible_school_district_property_taxes_paid",
        label="Were eligible school district property taxes paid on that property during the tax year?",
        options={"yes": "Yes", "no": "No"},
    )
    source = embedded("B Were eligible school district property")
    if ans == "no":
        return value("no", evidence=[source])
    return no_value(evidence=[source])


@field_rule(
    target="ny.source_documents.it217_2025_fill_in.page_1.field_7",
    type="choice",
    mode="choice",
)
def item_c_worksheet_less_than_300000_yes(context):
    ans = choice(
        context,
        "item_c_worksheet_less_than_300000",
        label="Is the amount shown on line 6 of Item C worksheet less than $300,000?",
        options={"yes": "Yes", "no": "No"},
    )
    source = embedded("C Complete Item C worksheet in the")
    if ans == "yes":
        return value("yes", evidence=[source])
    return no_value(evidence=[source])


@field_rule(
    target="ny.source_documents.it217_2025_fill_in.page_1.field_8",
    type="choice",
    mode="choice",
)
def item_c_worksheet_less_than_300000_no(context):
    ans = choice(
        context,
        "item_c_worksheet_less_than_300000",
        label="Is the amount shown on line 6 of Item C worksheet less than $300,000?",
        options={"yes": "Yes", "no": "No"},
    )
    source = embedded("C Complete Item C worksheet in the")
    if ans == "no":
        return value("no", evidence=[source])
    return no_value(evidence=[source])

@field_rule(
    target="ny.source_documents.it217_2025_fill_in.page_1.field_9",
    type="choice",
    mode="choice",
)
def farming_income_two_thirds_excess_gross_yes(context):
    ans = choice(
        context,
        "farming_income_two_thirds_excess_gross",
        label="D Is your federal gross income from farming at least two-thirds of your excess federal gross income for the year?",
        options={"yes": "Yes", "no": "No"},
    )
    source = embedded("D Is your federal gross income from farming at")
    if ans == "yes":
        return value("yes", evidence=[source])
    return no_value(evidence=[source])


@field_rule(
    target="ny.source_documents.it217_2025_fill_in.page_1.field_10",
    type="choice",
    mode="choice",
)
def farming_income_two_thirds_excess_gross_no(context):
    ans = choice(
        context,
        "farming_income_two_thirds_excess_gross",
        label="D Is your federal gross income from farming at least two-thirds of your excess federal gross income for the year?",
        options={"yes": "Yes", "no": "No"},
    )
    source = embedded("D Is your federal gross income from farming at")
    if ans == "no":
        return value("no", evidence=[source])
    return no_value(evidence=[source])


@field_rule(
    target="ny.source_documents.it217_2025_fill_in.page_1.field_11",
    type="boolean",
    mode="user_entry",
)
def related_persons_owned_qualified_agricultural_property(context):
    val = fact(
        context,
        "related_persons_owned_qualified_agricultural_property",
        type="boolean",
        label="E If you and one or more related persons each owned qualified agricultural property on March 1 of the tax year, mark an X here and see the instructions for Part 2, line 5",
    )
    source = embedded("E If you and one or more related persons")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])


@field_rule(
    target="ny.source_documents.it217_2025_fill_in.page_1.field_12",
    type="boolean",
    mode="user_entry",
)
def qualified_agricultural_property_converted_to_nonqualified_use(context):
    val = fact(
        context,
        "qualified_agricultural_property_converted_to_nonqualified_use",
        type="boolean",
        label="F If all or part of your qualified agricultural property was converted to nonqualified use during the tax year, mark an X here",
    )
    source = embedded("F If all or part of your qualified agricultural property")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])


@field_rule(
    target="ny.source_documents.it217_2025_fill_in.page_1.field_13",
    type="whole_number",
    mode="user_entry",
)
def qualified_agricultural_property_acres_owned(context):
    val = fact(
        context,
        "qualified_agricultural_property_acres_owned",
        type="whole_number",
        label="1 Individuals: Enter the total acres of qualified agricultural property owned by you during the tax year",
    )
    source = embedded("1 Individuals: Enter the total acres of qualified agricultural property")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(
    target="ny.source_documents.it217_2025_fill_in.page_1.field_14",
    type="whole_number",
    mode="copied",
)
def passthrough_share_qualified_agricultural_property_acres_line_2(context):
    val = field(
        context,
        "ny.source_documents.it217_2025_fill_in.page_2.field_15",
        type="whole_number",
    )
    source = embedded("and trusts: Enter the amount from Part 4, line 7, column A")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])


@field_rule(
    target="ny.source_documents.it217_2025_fill_in.page_1.field_15",
    type="whole_number",
    mode="copied",
)
def fiduciary_share_qualified_agricultural_property_acres_line_3(context):
    val = fact(
        context,
        "fiduciary_share_qualified_agricultural_property_acres",
        type="whole_number",
        label="Fiduciary’s share of qualified agricultural property from Part 5, column C",
    )
    source = embedded("Fiduciaries: Enter fiduciary’s share of qualified agricultural property from Part 5, column C")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])


@field_rule(
    target="ny.source_documents.it217_2025_fill_in.page_1.field_16",
    type="whole_number",
    mode="calculated",
    provides="total_qualified_agricultural_acres",
)
def total_qualified_agricultural_acres_line_4(context):
    raw_1 = field(
        context,
        "ny.source_documents.it217_2025_fill_in.page_1.field_13",
        type="whole_number",
    )
    raw_2 = field(
        context,
        "ny.source_documents.it217_2025_fill_in.page_1.field_14",
        type="whole_number",
    )
    raw_3 = field(
        context,
        "ny.source_documents.it217_2025_fill_in.page_1.field_15",
        type="whole_number",
    )
    source = embedded("Add lines 1, 2, and 3")
    if raw_1 is None and raw_2 is None and raw_3 is None:
        return no_value(evidence=[source])
    line_1 = field(
        context,
        "ny.source_documents.it217_2025_fill_in.page_1.field_13",
        type="whole_number",
        blank="zero",
    )
    line_2 = field(
        context,
        "ny.source_documents.it217_2025_fill_in.page_1.field_14",
        type="whole_number",
        blank="zero",
    )
    line_3 = field(
        context,
        "ny.source_documents.it217_2025_fill_in.page_1.field_15",
        type="whole_number",
        blank="zero",
    )
    return value(line_1 + line_2 + line_3, evidence=[source])

@field_rule(
    target="ny.source_documents.it217_2025_fill_in.page_1.field_17",
    type="whole_number",
    mode="calculated",
    provides="total_base_acreage_amount",
)
def total_base_acreage_amount_line_5(context):
    box_e = field(
        context,
        "ny.source_documents.it217_2025_fill_in.page_1.field_11",
        type="boolean",
    )
    if box_e:
        source_box_e = instruction(
            "ny.source_documents.it217i_2025.section_0014",
            "If you did mark box E you must allocate the amount from line 3\nbetween yourself and the other related persons.",
        )
        allocated = fact(
            context,
            "allocated_base_acreage",
            type="whole_number",
            label="Allocated base acreage amount",
            description="Your allocated share of total base acreage from Line 5 worksheet, line 3",
        )
        if allocated is None:
            return no_value(evidence=[source_box_e])
        return value(allocated, evidence=[source_box_e])

    source_line_1 = instruction(
        "ny.source_documents.it217i_2025.section_0013",
        "1 Initial base acreage ............................................... 1\n350",
    )
    source_line_3 = instruction(
        "ny.source_documents.it217i_2025.section_0013",
        "3 Total base acreage (add lines 1 and 2)",
    )
    source_line_5 = instruction(
        "ny.source_documents.it217i_2025.section_0014",
        "If you did not mark an X in box E in Part 1, enter the amount from\nLine 5 worksheet, line 3, on line 5.",
    )
    conservation_acres = fact(
        context,
        "qualified_conservation_property_acres",
        type="whole_number",
        label="Acres of qualified conservation property owned during the tax year",
    )
    if conservation_acres is None:
        conservation_acres = 0
    total_base = whole_number(350) + conservation_acres
    return value(
        total_base,
        evidence=[source_line_1, source_line_3, source_line_5],
    )

@field_rule(
    target="ny.source_documents.it217_2025_fill_in.page_1.field_18",
    type="whole_number",
    mode="calculated",
    provides="excess_agricultural_acres_over_base",
)
def excess_agricultural_acres_over_base_line_6(context):
    line_4 = field(
        context,
        "ny.source_documents.it217_2025_fill_in.page_1.field_16",
        type="whole_number",
    )
    line_5 = field(
        context,
        "ny.source_documents.it217_2025_fill_in.page_1.field_17",
        type="whole_number",
    )
    source = embedded(
        "Subtract line 5 from line 4 (if zero or less, skip lines 7 and 8, enter 1.0000 (100%) on line 9, and continue on line 10)"
    )
    if line_4 is None or line_5 is None:
        return no_value(evidence=[source])
    diff = line_4 - line_5
    if diff <= 0:
        return value(0, evidence=[source])
    return value(diff, evidence=[source])


@field_rule(
    target="ny.source_documents.it217_2025_fill_in.page_1.field_19",
    type="whole_number",
    mode="calculated",
    provides="excess_agricultural_acres_fifty_percent",
)
def excess_agricultural_acres_fifty_percent_line_7(context):
    line_6 = field(
        context,
        "ny.source_documents.it217_2025_fill_in.page_1.field_18",
        type="whole_number",
    )
    skip_source = embedded(
        "Subtract line 5 from line 4 (if zero or less, skip lines 7 and 8, enter 1.0000 (100%) on line 9, and continue on line 10)"
    )
    if line_6 is None or line_6 <= 0:
        return no_value(evidence=[skip_source])
    source = embedded("Multiply line 6 by 50% (0.5)")
    return value(whole_number(line_6 * 0.5), evidence=[source])


@field_rule(
    target="ny.source_documents.it217_2025_fill_in.page_1.field_20",
    type="whole_number",
    mode="calculated",
    provides="adjusted_base_acreage",
)
def adjusted_base_acreage_line_8(context):
    line_6 = field(
        context,
        "ny.source_documents.it217_2025_fill_in.page_1.field_18",
        type="whole_number",
    )
    skip_source = embedded(
        "Subtract line 5 from line 4 (if zero or less, skip lines 7 and 8, enter 1.0000 (100%) on line 9, and continue on line 10)"
    )
    if line_6 is None or line_6 <= 0:
        return no_value(evidence=[skip_source])
    line_5 = field(
        context,
        "ny.source_documents.it217_2025_fill_in.page_1.field_17",
        type="whole_number",
    )
    line_7 = field(
        context,
        "ny.source_documents.it217_2025_fill_in.page_1.field_19",
        type="whole_number",
    )
    source = embedded("Add lines 5 and 7")
    if line_5 is None or line_7 is None:
        return no_value(evidence=[source])
    return value(line_5 + line_7, evidence=[source])


@field_rule(
    target="ny.source_documents.it217_2025_fill_in.page_1.field_21",
    type="rate",
    mode="calculated",
    provides="agricultural_acres_apportionment_rate",
)
def agricultural_acres_apportionment_rate_line_9(context):
    line_6 = field(
        context,
        "ny.source_documents.it217_2025_fill_in.page_1.field_18",
        type="whole_number",
    )
    line_6_source = embedded(
        "Subtract line 5 from line 4 (if zero or less, skip lines 7 and 8, enter 1.0000 (100%) on line 9, and continue on line 10)"
    )
    if line_6 is not None and line_6 <= 0:
        return value(1.0, evidence=[line_6_source])

    line_8 = field(
        context,
        "ny.source_documents.it217_2025_fill_in.page_1.field_20",
        type="whole_number",
    )
    line_4 = field(
        context,
        "ny.source_documents.it217_2025_fill_in.page_1.field_16",
        type="whole_number",
    )
    source = embedded(
        "Divide line 8 by line 4 and round the result to the fourth decimal place"
    )
    if line_8 is None or line_4 is None or line_4 == 0:
        return no_value(evidence=[source])
    return value(round_rate(line_8 / line_4, 4), evidence=[source])


@field_rule(
    target="ny.source_documents.it217_2025_fill_in.page_1.field_22",
    type="money",
    mode="user_entry",
)
def eligible_school_taxes_paid_individuals_line_10(context):
    val = fact(
        context,
        "eligible_school_taxes_paid_individuals",
        type="money",
        label="10 Individuals: Enter the eligible school taxes you paid (see instructions)",
    )
    source = embedded(
        "Individuals: Enter the eligible school taxes you paid (see instructions)"
    )
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(
    target="ny.source_documents.it217_2025_fill_in.page_1.field_23",
    type="money",
    mode="copied",
)
def passthrough_total_eligible_taxes_line_11(context):
    val = field(
        context,
        "ny.source_documents.it217_2025_fill_in.page_2.field_16",
        type="money",
    )
    source = embedded(
        "and trusts: Enter the amount from Part 4, line 7, column B.............. 11"
    )
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])


@field_rule(
    target="ny.source_documents.it217_2025_fill_in.page_1.field_24",
    type="money",
    mode="copied",
)
def fiduciary_share_eligible_taxes_line_12(context):
    val = fact(
        context,
        "fiduciary_share_eligible_taxes",
        type="money",
        label="12 Fiduciaries: Enter fiduciary’s share of eligible taxes from Part 5, column D",
    )
    source = embedded(
        "Fiduciaries: Enter fiduciary’s share of eligible taxes from Part 5, column D"
    )
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])


@field_rule(
    target="ny.source_documents.it217_2025_fill_in.page_1.field_25",
    type="money",
    mode="calculated",
    provides="total_eligible_school_taxes",
)
def total_eligible_school_taxes_line_13(context):
    raw_10 = field(
        context,
        "ny.source_documents.it217_2025_fill_in.page_1.field_22",
        type="money",
    )
    raw_11 = field(
        context,
        "ny.source_documents.it217_2025_fill_in.page_1.field_23",
        type="money",
    )
    raw_12 = field(
        context,
        "ny.source_documents.it217_2025_fill_in.page_1.field_24",
        type="money",
    )
    source = embedded("Add lines 10, 11, and 12")
    if raw_10 is None and raw_11 is None and raw_12 is None:
        return no_value(evidence=[source])
    line_10 = field(
        context,
        "ny.source_documents.it217_2025_fill_in.page_1.field_22",
        type="money",
        blank="zero",
    )
    line_11 = field(
        context,
        "ny.source_documents.it217_2025_fill_in.page_1.field_23",
        type="money",
        blank="zero",
    )
    line_12 = field(
        context,
        "ny.source_documents.it217_2025_fill_in.page_1.field_24",
        type="money",
        blank="zero",
    )
    return value(line_10 + line_11 + line_12, evidence=[source])


@field_rule(
    target="ny.source_documents.it217_2025_fill_in.page_1.field_26",
    type="money",
    mode="calculated",
    provides="eligible_school_taxes_apportioned",
)
def eligible_school_taxes_apportioned_line_14(context):
    line_13 = field(
        context,
        "ny.source_documents.it217_2025_fill_in.page_1.field_25",
        type="money",
    )
    line_9 = field(
        context,
        "ny.source_documents.it217_2025_fill_in.page_1.field_21",
        type="rate",
    )
    source = embedded("Multiply line 13 by line 9")
    if line_13 is None or line_9 is None:
        return no_value(evidence=[source])
    return value(round_dollars(line_13 * line_9), evidence=[source])


@field_rule(
    target="ny.source_documents.it217_2025_fill_in.page_1.field_27",
    type="money",
    mode="calculated",
    provides="item_c_worksheet_income",
)
def item_c_worksheet_income_line_15(context):
    source = embedded(
        "Enter amount from Item C worksheet, line 6, in the instructions (if line 15"
    )
    nyagi = semantic_value(context, "new_york_adjusted_gross_income", type="money")
    if nyagi is None:
        nyagi = semantic_value(
            context, "new_york_adjusted_gross_income_federal", type="money"
        )
    if nyagi is None:
        nyagi = semantic_value(
            context, "new_york_adjusted_gross_income_nys", type="money"
        )
    if nyagi is None:
        return no_value(evidence=[source])
    return value(nyagi, evidence=[source])

@field_rule(
    target="ny.source_documents.it217_2025_fill_in.page_1.field_28",
    type="money",
    mode="calculated",
    provides="excess_income_over_threshold",
)
def excess_income_over_threshold_line_16(context):
    line_15 = field(
        context,
        "ny.source_documents.it217_2025_fill_in.page_1.field_27",
        type="money",
    )
    source = embedded(
        "Enter the excess of line 15 over $200,000 (cannot exceed $100,000)"
    )
    if line_15 is None or line_15 <= dollars(200000):
        return no_value(evidence=[source])
    excess = line_15 - dollars(200000)
    result = min(excess, dollars(100000))
    return value(result, evidence=[source])


@field_rule(
    target="ny.source_documents.it217_2025_fill_in.page_1.field_29",
    type="rate",
    mode="calculated",
    provides="income_phaseout_percentage",
)
def income_phaseout_percentage_line_17(context):
    line_16 = field(
        context,
        "ny.source_documents.it217_2025_fill_in.page_1.field_28",
        type="money",
    )
    source = embedded(
        "Divide line 16 by $100,000, and round the result to the fourth decimal place (cannot exceed 1.0000 (100%))"
    )
    if line_16 is None:
        return no_value(evidence=[source])
    rate_val = round_rate(line_16 / dollars(100000), 4)
    if rate_val > 1.0:
        rate_val = 1.0
    return value(rate_val, evidence=[source])


@field_rule(
    target="ny.source_documents.it217_2025_fill_in.page_1.field_30",
    type="money",
    mode="calculated",
    provides="credit_reduction_amount",
)
def credit_reduction_amount_line_18(context):
    line_14 = field(
        context,
        "ny.source_documents.it217_2025_fill_in.page_1.field_26",
        type="money",
    )
    line_17 = field(
        context,
        "ny.source_documents.it217_2025_fill_in.page_1.field_29",
        type="rate",
    )
    source = embedded("Multiply line 14 by line 17")
    if line_14 is None or line_17 is None:
        return no_value(evidence=[source])
    return value(round_dollars(line_14 * line_17), evidence=[source])


@field_rule(
    target="ny.source_documents.it217_2025_fill_in.page_1.field_31",
    type="money",
    mode="calculated",
    provides="farmers_school_tax_credit",
)
def farmers_school_tax_credit_line_19(context):
    line_14 = field(
        context,
        "ny.source_documents.it217_2025_fill_in.page_1.field_26",
        type="money",
    )
    line_15 = field(
        context,
        "ny.source_documents.it217_2025_fill_in.page_1.field_27",
        type="money",
    )
    source = embedded(
        "Farmers’ school tax credit (subtract line 18 from line 14"
    )
    source_skip = instruction(
        "ny.source_documents.it217i_2025.section_0014",
        "If this amount is more than $200,000, your credit is limited;\ncontinue to line 16. Otherwise, enter the line 14 amount on line 19\nand skip lines 16 through 18.",
    )
    if line_14 is None or line_15 is None:
        return no_value(evidence=[source])
    if line_15 <= dollars(200000):
        return value(line_14, evidence=[source_skip])
    line_18 = field(
        context,
        "ny.source_documents.it217_2025_fill_in.page_1.field_30",
        type="money",
    )
    if line_18 is None:
        return no_value(evidence=[source])
    return value(max(dollars(0), line_14 - line_18), evidence=[source])


@field_rule(
    target="ny.source_documents.it217_2025_fill_in.page_2.field_1",
    type="text",
    mode="user_entry",
)
def passthrough_entity_name_entity_1(context):
    val = fact(
        context,
        "pass_through_entity_name.entity_1",
        type="text",
        label="Name of entity",
    )
    source = embedded("Name of entity")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(
    target="ny.source_documents.it217_2025_fill_in.page_2.field_2",
    type="text",
    mode="user_entry",
)
def passthrough_entity_type_entity_1(context):
    val = fact(
        context,
        "pass_through_entity_type.entity_1",
        type="text",
        label="Type",
    )
    source = embedded("Type")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])


@field_rule(
    target="ny.source_documents.it217_2025_fill_in.page_2.field_3",
    type="text",
    mode="user_entry",
)
def passthrough_entity_ein_entity_1(context):
    val = fact(
        context,
        "pass_through_entity_ein.entity_1",
        type="text",
        label="Employer ID number",
    )
    source = embedded("Employer ID number")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])


@field_rule(
    target="ny.source_documents.it217_2025_fill_in.page_2.field_4",
    type="text",
    mode="user_entry",
)
def passthrough_entity_property_location_entity_1(context):
    val = fact(
        context,
        "passthrough_entity_property_location.entity_1",
        type="text",
        label="Location of property",
    )
    source = embedded("Location of property")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])


@field_rule(
    target="ny.source_documents.it217_2025_fill_in.page_2.field_5",
    type="text",
    mode="user_entry",
)
def passthrough_entity_name_entity_2(context):
    val = fact(
        context,
        "pass_through_entity_name.entity_2",
        type="text",
        label="Name of entity",
    )
    source = embedded("Name of entity")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])


@field_rule(
    target="ny.source_documents.it217_2025_fill_in.page_2.field_6",
    type="text",
    mode="user_entry",
)
def passthrough_entity_type_entity_2(context):
    val = fact(
        context,
        "pass_through_entity_type.entity_2",
        type="text",
        label="Type",
    )
    source = embedded("Type")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(
    target="ny.source_documents.it217_2025_fill_in.page_2.field_7",
    type="text",
    mode="user_entry",
)
def passthrough_entity_ein_entity_2(context):
    val = fact(
        context,
        "pass_through_entity_ein.entity_2",
        type="text",
        label="Employer ID number",
    )
    source = embedded("Employer ID number")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])


@field_rule(
    target="ny.source_documents.it217_2025_fill_in.page_2.field_8",
    type="text",
    mode="user_entry",
)
def passthrough_entity_property_location_entity_2(context):
    val = fact(
        context,
        "passthrough_entity_property_location.entity_2",
        type="text",
        label="Location of property",
    )
    source = embedded("Location of property")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])


@field_rule(
    target="ny.source_documents.it217_2025_fill_in.page_2.field_9",
    type="whole_number",
    mode="user_entry",
)
def partnership_share_qualified_agricultural_property_acres_line_1(context):
    val = fact(
        context,
        "partnership_share_qualified_agricultural_property_acres",
        type="whole_number",
        label="1 Enter your share of acres of qualified agricultural property from your partnership",
    )
    source = embedded("Enter your share of acres of qualified agricultural")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])


@field_rule(
    target="ny.source_documents.it217_2025_fill_in.page_2.field_10",
    type="money",
    mode="user_entry",
)
def partnership_share_eligible_taxes_line_2(context):
    val = fact(
        context,
        "partnership_share_eligible_taxes",
        type="money",
        label="2 Enter your share of eligible taxes from your partnership",
    )
    source = embedded("Enter your share of eligible taxes from your")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])


@field_rule(
    target="ny.source_documents.it217_2025_fill_in.page_2.field_11",
    type="whole_number",
    mode="user_entry",
)
def s_corporation_share_qualified_agricultural_property_acres_line_3(context):
    val = fact(
        context,
        "s_corporation_share_qualified_agricultural_property_acres",
        type="whole_number",
        label="3 Enter your share of acres of qualified agricultural property from your S corporation",
    )
    source = embedded("Enter your share of acres of qualified agricultural")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(
    target="ny.source_documents.it217_2025_fill_in.page_2.field_12",
    type="money",
    mode="user_entry",
)
def s_corporation_share_eligible_taxes_line_4(context):
    val = fact(
        context,
        "s_corporation_share_eligible_taxes",
        type="money",
        label="4 Enter your share of eligible taxes from your S corporation",
    )
    source = embedded("Enter your share of eligible taxes from your")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])


@field_rule(
    target="ny.source_documents.it217_2025_fill_in.page_2.field_13",
    type="whole_number",
    mode="user_entry",
)
def estate_trust_share_qualified_agricultural_property_acres_line_5(context):
    val = fact(
        context,
        "estate_trust_share_qualified_agricultural_property_acres",
        type="whole_number",
        label="5 Enter your share of acres of qualified agricultural property from the estate or trust",
    )
    source = embedded("Enter your share of acres of qualified agricultural property")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])


@field_rule(
    target="ny.source_documents.it217_2025_fill_in.page_2.field_14",
    type="money",
    mode="user_entry",
)
def estate_trust_share_eligible_taxes_line_6(context):
    val = fact(
        context,
        "estate_trust_share_eligible_taxes",
        type="money",
        label="6 Enter your share of eligible taxes from the estate or trust",
    )
    source = embedded("Enter your share of eligible taxes from the estate or")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])


@field_rule(
    target="ny.source_documents.it217_2025_fill_in.page_2.field_15",
    type="whole_number",
    mode="calculated",
    provides="passthrough_total_qualified_agricultural_property_acres",
)
def passthrough_total_qualified_agricultural_property_acres_line_7_col_a(context):
    raw_1 = field(
        context,
        "ny.source_documents.it217_2025_fill_in.page_2.field_9",
        type="whole_number",
    )
    raw_3 = field(
        context,
        "ny.source_documents.it217_2025_fill_in.page_2.field_11",
        type="whole_number",
    )
    raw_5 = field(
        context,
        "ny.source_documents.it217_2025_fill_in.page_2.field_13",
        type="whole_number",
    )
    source = embedded("Totals ..................................................................................")
    if raw_1 is None and raw_3 is None and raw_5 is None:
        return no_value(evidence=[source])
    line_1 = field(
        context,
        "ny.source_documents.it217_2025_fill_in.page_2.field_9",
        type="whole_number",
        blank="zero",
    )
    line_3 = field(
        context,
        "ny.source_documents.it217_2025_fill_in.page_2.field_11",
        type="whole_number",
        blank="zero",
    )
    line_5 = field(
        context,
        "ny.source_documents.it217_2025_fill_in.page_2.field_13",
        type="whole_number",
        blank="zero",
    )
    return value(line_1 + line_3 + line_5, evidence=[source])


@field_rule(
    target="ny.source_documents.it217_2025_fill_in.page_2.field_16",
    type="money",
    mode="calculated",
    provides="passthrough_total_eligible_taxes",
)
def passthrough_total_eligible_taxes_line_7_col_b(context):
    raw_2 = field(
        context,
        "ny.source_documents.it217_2025_fill_in.page_2.field_10",
        type="money",
    )
    raw_4 = field(
        context,
        "ny.source_documents.it217_2025_fill_in.page_2.field_12",
        type="money",
    )
    raw_6 = field(
        context,
        "ny.source_documents.it217_2025_fill_in.page_2.field_14",
        type="money",
    )
    source = embedded("Totals ..................................................................................")
    if raw_2 is None and raw_4 is None and raw_6 is None:
        return no_value(evidence=[source])
    line_2 = field(
        context,
        "ny.source_documents.it217_2025_fill_in.page_2.field_10",
        type="money",
        blank="zero",
    )
    line_4 = field(
        context,
        "ny.source_documents.it217_2025_fill_in.page_2.field_12",
        type="money",
        blank="zero",
    )
    line_6 = field(
        context,
        "ny.source_documents.it217_2025_fill_in.page_2.field_14",
        type="money",
        blank="zero",
    )
    return value(line_2 + line_4 + line_6, evidence=[source])

@field_rule(
    target="ny.source_documents.it217_2025_fill_in.page_2.field_17",
    type="whole_number",
    mode="user_entry",
)
def estate_trust_total_qualified_agricultural_property_acres(context):
    val = fact(
        context,
        "estate_trust_total_qualified_agricultural_property_acres",
        type="whole_number",
        label="Part 5 Totals Column C: Acres of qualified agricultural property",
    )
    source = embedded("C: Acres of qualified")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])


@field_rule(
    target="ny.source_documents.it217_2025_fill_in.page_2.field_18",
    type="money",
    mode="user_entry",
)
def estate_trust_total_eligible_taxes(context):
    val = fact(
        context,
        "estate_trust_total_eligible_taxes",
        type="money",
        label="Part 5 Totals Column D: Eligible taxes",
    )
    source = embedded("D: Eligible taxes")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])


@field_rule(
    target="ny.source_documents.it217_2025_fill_in.page_2.field_19",
    type="whole_number",
    mode="user_entry",
)
def estate_trust_total_qualified_agricultural_property_acres_converted_nonqualified_use(context):
    val = fact(
        context,
        "estate_trust_total_qualified_agricultural_property_acres_converted_nonqualified_use",
        type="whole_number",
        label="Part 5 Totals Column E: Acres of qualified agricultural property converted to nonqualified use",
    )
    source = embedded("E: Acres of qualified")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])


@field_rule(
    target="ny.source_documents.it217_2025_fill_in.page_2.field_20",
    type="text",
    mode="user_entry",
)
def beneficiary_name_beneficiary_1(context):
    val = fact(
        context,
        "beneficiary_name.beneficiary_1",
        type="text",
        label="Part 5 Column A: Beneficiary’s name",
    )
    source = embedded("A: Beneficiary’s name")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])


@field_rule(
    target="ny.source_documents.it217_2025_fill_in.page_2.field_21",
    type="text",
    mode="user_entry",
)
def beneficiary_identifying_number_beneficiary_1(context):
    val = fact(
        context,
        "beneficiary_identifying_number.beneficiary_1",
        type="text",
        label="Part 5 Column B: Identifying number",
    )
    source = embedded("B: Identifying number")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(
    target="ny.source_documents.it217_2025_fill_in.page_2.field_22",
    type="whole_number",
    mode="user_entry",
)
def beneficiary_qualified_agricultural_property_acres_beneficiary_1(context):
    val = fact(
        context,
        "beneficiary_qualified_agricultural_property_acres.beneficiary_1",
        type="whole_number",
        label="Part 5 Column C: Acres of qualified agricultural property",
    )
    source = embedded("C: Acres of qualified")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])


@field_rule(
    target="ny.source_documents.it217_2025_fill_in.page_2.field_23",
    type="money",
    mode="user_entry",
)
def beneficiary_eligible_taxes_beneficiary_1(context):
    val = fact(
        context,
        "beneficiary_eligible_taxes.beneficiary_1",
        type="money",
        label="Part 5 Column D: Eligible taxes",
    )
    source = embedded("D: Eligible taxes")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])


@field_rule(
    target="ny.source_documents.it217_2025_fill_in.page_2.field_24",
    type="whole_number",
    mode="user_entry",
)
def beneficiary_qualified_agricultural_property_acres_converted_nonqualified_use_beneficiary_1(context):
    val = fact(
        context,
        "beneficiary_qualified_agricultural_property_acres_converted_nonqualified_use.beneficiary_1",
        type="whole_number",
        label="Part 5 Column E: Acres of qualified agricultural property converted to nonqualified use",
    )
    source = embedded("E: Acres of qualified")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])


@field_rule(
    target="ny.source_documents.it217_2025_fill_in.page_2.field_25",
    type="text",
    mode="user_entry",
)
def beneficiary_name_beneficiary_2(context):
    val = fact(
        context,
        "beneficiary_name.beneficiary_2",
        type="text",
        label="Part 5 Column A: Beneficiary’s name",
    )
    source = embedded("A: Beneficiary’s name")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])


@field_rule(
    target="ny.source_documents.it217_2025_fill_in.page_2.field_26",
    type="text",
    mode="user_entry",
)
def beneficiary_identifying_number_beneficiary_2(context):
    val = fact(
        context,
        "beneficiary_identifying_number.beneficiary_2",
        type="text",
        label="Part 5 Column B: Identifying number",
    )
    source = embedded("B: Identifying number")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(
    target="ny.source_documents.it217_2025_fill_in.page_2.field_27",
    type="whole_number",
    mode="user_entry",
)
def beneficiary_qualified_agricultural_property_acres_beneficiary_2(context):
    val = fact(
        context,
        "beneficiary_qualified_agricultural_property_acres.beneficiary_2",
        type="whole_number",
        label="Part 5 Column C: Acres of qualified agricultural property",
    )
    source = embedded("C: Acres of qualified")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])


@field_rule(
    target="ny.source_documents.it217_2025_fill_in.page_2.field_28",
    type="money",
    mode="user_entry",
)
def beneficiary_eligible_taxes_beneficiary_2(context):
    val = fact(
        context,
        "beneficiary_eligible_taxes.beneficiary_2",
        type="money",
        label="Part 5 Column D: Eligible taxes",
    )
    source = embedded("D: Eligible taxes")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])


@field_rule(
    target="ny.source_documents.it217_2025_fill_in.page_2.field_29",
    type="whole_number",
    mode="user_entry",
)
def beneficiary_qualified_agricultural_property_acres_converted_nonqualified_use_beneficiary_2(context):
    val = fact(
        context,
        "beneficiary_qualified_agricultural_property_acres_converted_nonqualified_use.beneficiary_2",
        type="whole_number",
        label="Part 5 Column E: Acres of qualified agricultural property converted to nonqualified use",
    )
    source = embedded("E: Acres of qualified")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])


@field_rule(
    target="ny.source_documents.it217_2025_fill_in.page_2.field_30",
    type="text",
    mode="user_entry",
)
def fiduciary_identifying_number(context):
    val = fact(
        context,
        "fiduciary_identifying_number",
        type="text",
        label="Part 5 Fiduciary Column B: Identifying number",
    )
    source = embedded("B: Identifying number")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])


@field_rule(
    target="ny.source_documents.it217_2025_fill_in.page_2.field_31",
    type="whole_number",
    mode="user_entry",
)
def fiduciary_qualified_agricultural_property_acres(context):
    val = fact(
        context,
        "fiduciary_qualified_agricultural_property_acres",
        type="whole_number",
        label="Part 5 Fiduciary Column C: Acres of qualified agricultural property",
    )
    source = embedded("C: Acres of qualified")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(
    target="ny.source_documents.it217_2025_fill_in.page_2.field_32",
    type="money",
    mode="user_entry",
)
def fiduciary_eligible_taxes(context):
    val = fact(
        context,
        "fiduciary_eligible_taxes",
        type="money",
        label="Part 5 Fiduciary Column D: Eligible taxes",
    )
    source = embedded("D: Eligible taxes")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])


@field_rule(
    target="ny.source_documents.it217_2025_fill_in.page_2.field_33",
    type="whole_number",
    mode="user_entry",
)
def fiduciary_qualified_agricultural_property_acres_converted_nonqualified_use(context):
    val = fact(
        context,
        "fiduciary_qualified_agricultural_property_acres_converted_nonqualified_use",
        type="whole_number",
        label="Part 5 Fiduciary Column E: Acres of qualified agricultural property converted to nonqualified use",
    )
    source = embedded("E: Acres of qualified")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])


@field_rule(
    target="ny.source_documents.it217_2025_fill_in.page_2.field_34",
    type="whole_number",
    mode="user_entry",
)
def recapture_qualified_agricultural_property_acres_converted_nonqualified_use(context):
    val = fact(
        context,
        "recapture_qualified_agricultural_property_acres_converted_nonqualified_use",
        type="whole_number",
        label="Part 6 Column A: Total acres of qualified agricultural property converted to nonqualified use",
    )
    source = embedded(
        "A: Total acres of\nqualified agricultural\nproperty converted to\nnonqualified use\n(see instructions)"
    )
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])


@field_rule(
    target="ny.source_documents.it217_2025_fill_in.page_2.field_35",
    type="whole_number",
    mode="user_entry",
)
def recapture_qualified_agricultural_property_acres_before_conversion(context):
    val = fact(
        context,
        "recapture_qualified_agricultural_property_acres_before_conversion",
        type="whole_number",
        label="Part 6 Column B: Total acres of qualified agricultural property before conversion",
    )
    source = embedded(
        "B: Total acres of\nqualified agricultural\nproperty before\nconversion\n(see instructions)"
    )
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])


@field_rule(
    target="ny.source_documents.it217_2025_fill_in.page_2.field_36",
    type="rate",
    mode="calculated",
    provides="recapture_acres_conversion_ratio",
)
def recapture_acres_conversion_ratio_col_c(context):
    col_a = field(
        context,
        "ny.source_documents.it217_2025_fill_in.page_2.field_34",
        type="whole_number",
    )
    col_b = field(
        context,
        "ny.source_documents.it217_2025_fill_in.page_2.field_35",
        type="whole_number",
    )
    source = embedded("C: Column A\n÷\ncolumn B")
    if col_a is None or col_b is None or col_b <= 0:
        return no_value(evidence=[source])
    return value(min(1.0, max(0.0, round_rate(col_a / col_b, 4))), evidence=[source])

@field_rule(
    target="ny.source_documents.it217_2025_fill_in.page_2.field_37",
    type="money",
    mode="user_entry",
)
def recapture_credit_claimed_previous_two_years_col_d(context):
    val = fact(
        context,
        "recapture_credit_claimed_previous_two_years",
        type="money",
        label="Part 6 Column D: Total credit claimed for the two previous tax years",
    )
    source = embedded(
        "D: Total credit claimed\nfor the two previous\ntax years\n(see instructions)"
    )
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])


@field_rule(
    target="ny.source_documents.it217_2025_fill_in.page_2.field_38",
    type="money",
    mode="calculated",
    provides="farmers_school_tax_credit_recapture",
)
def farmers_school_tax_credit_recapture_col_e(context):
    col_c = field(
        context,
        "ny.source_documents.it217_2025_fill_in.page_2.field_36",
        type="rate",
    )
    col_d = field(
        context,
        "ny.source_documents.it217_2025_fill_in.page_2.field_37",
        type="money",
    )
    source = embedded(
        "E: Total amount of credit\nto be recaptured\n(column C × column D; see instr.)"
    )
    if col_c is None or col_d is None:
        return no_value(evidence=[source])
    return value(round_dollars(col_d * col_c), evidence=[source])
