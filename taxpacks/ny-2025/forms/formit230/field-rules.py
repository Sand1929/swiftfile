@field_rule(target="ny.source_documents.it230_2025_fill_in.page_1.field_1", type="text", mode="copied")
def taxpayer_name(context):
    name = fact(context, "taxpayer_name", type="text", label="Name as shown on return")
    return value(name, evidence=[embedded("Name as shown on return")])

@field_rule(target="ny.source_documents.it230_2025_fill_in.page_1.field_2", type="text", mode="copied")
def taxpayer_id(context):
    id_num = fact(context, "taxpayer_id", type="text", label="Identification number")
    return value(id_num, evidence=[embedded("Identification number")])

@field_rule(target="ny.source_documents.it230_2025_fill_in.page_1.field_3", type="choice", mode="choice")
def used_federal_form_4972_yes(context):
    selection = choice(
        context,
        "used_federal_form_4972",
        label="Did you use federal Form 4972 to figure your federal tax on lump-sum distributions?",
        options={
            "yes": "Yes",
            "no": "No"
        }
    )
    if selection == "yes":
        return value("yes", evidence=[
            embedded("Part 1 – Did you use federal Form 4972 to figure your federal tax on lump-sum distributions?"),
            embedded("Yes\u2002 (If Yes, submit this form, and a copy of federal Form 4972 with Form IT-201, IT-203, or IT-205.)")
        ])
    return no_value(evidence=[
        embedded("Part 1 – Did you use federal Form 4972 to figure your federal tax on lump-sum distributions?"),
        embedded("Yes\u2002 (If Yes, submit this form, and a copy of federal Form 4972 with Form IT-201, IT-203, or IT-205.)")
    ])

@field_rule(target="ny.source_documents.it230_2025_fill_in.page_1.field_4", type="boolean", mode="user_entry")
def lump_sum_distribution_from_nys_or_us_or_political_subdivision(context):
    is_exempt_govt = fact(
        context,
        "lump_sum_distribution_from_nys_or_us_or_political_subdivision",
        type="boolean",
        label="From New York State or the United States or political subdivision."
    )
    return value(is_exempt_govt, evidence=[
        embedded("From New York State or the United States or political subdivision.")
    ])

@field_rule(target="ny.source_documents.it230_2025_fill_in.page_1.field_5", type="choice", mode="choice")
def used_federal_form_4972_no(context):
    selection = choice(
        context,
        "used_federal_form_4972",
        label="Did you use federal Form 4972 to figure your federal tax on lump-sum distributions?",
        options={
            "yes": "Yes",
            "no": "No"
        }
    )
    if selection == "no":
        return value("no", evidence=[
            embedded("Part 1 – Did you use federal Form 4972 to figure your federal tax on lump-sum distributions?"),
            embedded("No\u2002 (If No, do not complete the rest of this form. Your lump-sum distribution does not qualify for the separate tax on lump-sum distributions.)")
        ])
    return no_value(evidence=[
        embedded("Part 1 – Did you use federal Form 4972 to figure your federal tax on lump-sum distributions?"),
        embedded("No\u2002 (If No, do not complete the rest of this form. Your lump-sum distribution does not qualify for the separate tax on lump-sum distributions.)")
    ])

@field_rule(target="ny.source_documents.it230_2025_fill_in.page_1.field_6", type="money", mode="user_entry")
def capital_gain_part_form_4972(context):
    amount = fact(
        context,
        "capital_gain_part_form_4972",
        type="money",
        label="1 Capital gain part from federal Form 4972, Part II, line 6"
    )
    if amount is None:
        return no_value(evidence=[
            embedded("1 Capital gain part from federal Form 4972, Part II, line 6")
        ])
    return value(amount, evidence=[
        embedded("1 Capital gain part from federal Form 4972, Part II, line 6")
    ])

@field_rule(
    target="ny.source_documents.it230_2025_fill_in.page_1.field_7",
    type="money",
    mode="calculated",
    provides="capital_gain_tax_nys"
)
def capital_gain_tax_nys(context):
    line_1 = field(context, "ny.source_documents.it230_2025_fill_in.page_1.field_6", type="money")
    quote = embedded("2 Multiply line 1 by 5.4% (0.054) and enter in New York State column")
    if line_1 is None:
        return no_value(evidence=[quote])
    tax = round_dollars(line_1 * 0.054)
    return value(tax, evidence=[
        quote,
        embedded("New York State")
    ])

@field_rule(
    target="ny.source_documents.it230_2025_fill_in.page_1.field_8",
    type="money",
    mode="calculated",
    provides="capital_gain_tax_nyc"
)
def capital_gain_tax_nyc(context):
    line_1 = field(context, "ny.source_documents.it230_2025_fill_in.page_1.field_6", type="money")
    quote = embedded("use both columns; multiply line 1 by 1.72% (0.0172)")
    if line_1 is None:
        return no_value(evidence=[quote])
    tax = round_dollars(line_1 * 0.0172)
    return value(tax, evidence=[
        quote,
        embedded("and enter in New York City column)"),
        embedded("New York City")
    ])

@field_rule(target="ny.source_documents.it230_2025_fill_in.page_1.field_9", type="money", mode="user_entry", provides="amount_from_federal_form_4972_part_iii_line_8")
def amount_from_federal_form_4972_part_iii_line_8(context):
    amount = fact(
        context,
        "amount_from_federal_form_4972_part_iii_line_8",
        type="money",
        label="3 Amount from federal Form 4972, Part III, line 8 (see instructions)"
    )
    if amount is None:
        return no_value(evidence=[
            embedded("3 Amount from federal Form 4972, Part III, line 8 (see instructions)")
        ])
    return value(amount, evidence=[
        embedded("3 Amount from federal Form 4972, Part III, line 8 (see instructions)")
    ])

@field_rule(target="ny.source_documents.it230_2025_fill_in.page_1.field_10", type="money", mode="user_entry")
def death_benefit_exclusion(context):
    amount = fact(
        context,
        "death_benefit_exclusion",
        type="money",
        label="4 Death benefit exclusion (see instructions)"
    )
    if amount is None:
        return no_value(evidence=[
            embedded("4 Death benefit exclusion (see instructions)")
        ])
    return value(amount, evidence=[
        embedded("4 Death benefit exclusion (see instructions)")
    ])

@field_rule(
    target="ny.source_documents.it230_2025_fill_in.page_1.field_11",
    type="money",
    mode="calculated",
    provides="total_taxable_amount"
)
def total_taxable_amount(context):
    line_3 = field(context, "ny.source_documents.it230_2025_fill_in.page_1.field_9", type="money")
    line_4 = field(context, "ny.source_documents.it230_2025_fill_in.page_1.field_10", type="money", blank="zero")
    quote = embedded("5 Subtract line 4 from line 3 (total taxable amount)")
    if line_3 is None:
        return no_value(evidence=[quote])
    result = max(dollars(0), line_3 - line_4)
    return value(result, evidence=[quote])

@field_rule(target="ny.source_documents.it230_2025_fill_in.page_1.field_12", type="money", mode="user_entry")
def annuity_actuarial_value_form_4972(context):
    amount = fact(
        context,
        "annuity_actuarial_value_form_4972",
        type="money",
        label="6 Current actuarial value of annuity from federal Form 4972, Part III, line 11"
    )
    if amount is None:
        return no_value(evidence=[
            embedded("6 Current actuarial value of annuity from federal Form 4972, Part III, line 11")
        ])
    return value(amount, evidence=[
        embedded("6 Current actuarial value of annuity from federal Form 4972, Part III, line 11")
    ])

@field_rule(
    target="ny.source_documents.it230_2025_fill_in.page_1.field_13",
    type="money",
    mode="calculated",
    provides="adjusted_total_taxable_amount"
)
def adjusted_total_taxable_amount(context):
    line_5 = field(context, "ny.source_documents.it230_2025_fill_in.page_1.field_11", type="money")
    line_6 = field(context, "ny.source_documents.it230_2025_fill_in.page_1.field_12", type="money", blank="zero")
    quote = embedded("7 Add lines 5 and 6 (adjusted total taxable amount). If this amount is $70,000 or more,")
    if line_5 is None:
        return no_value(evidence=[quote])
    return value(line_5 + line_6, evidence=[
        quote,
        embedded("skip lines 8 through 11, and enter this amount on line 12")
    ])

@field_rule(
    target="ny.source_documents.it230_2025_fill_in.page_1.field_14",
    type="money",
    mode="calculated",
    provides="minimum_distribution_allowance_preliminary"
)
def minimum_distribution_allowance_preliminary(context):
    line_7 = field(context, "ny.source_documents.it230_2025_fill_in.page_1.field_13", type="money")
    quote_skip = embedded("7 Add lines 5 and 6 (adjusted total taxable amount). If this amount is $70,000 or more,")
    quote_calc = embedded("8 Multiply line 7 by 50% (0.50) but do not enter more than 10,000")
    if line_7 is None:
        return no_value(evidence=[quote_calc])
    if line_7 >= dollars(70000):
        return no_value(evidence=[quote_skip])
    result = min(dollars(10000), round_dollars(line_7 * 0.50))
    return value(result, evidence=[quote_calc])

@field_rule(
    target="ny.source_documents.it230_2025_fill_in.page_1.field_15",
    type="money",
    mode="calculated",
    provides="adjusted_taxable_amount_excess_over_20000"
)
def adjusted_taxable_amount_excess_over_20000(context):
    line_7 = field(context, "ny.source_documents.it230_2025_fill_in.page_1.field_13", type="money")
    quote_skip = embedded("7 Add lines 5 and 6 (adjusted total taxable amount). If this amount is $70,000 or more,")
    quote_calc = embedded("9 Subtract $20,000 from line 7. If line 7 is $20,000 or less, leave blank")
    if line_7 is None:
        return no_value(evidence=[quote_calc])
    if line_7 >= dollars(70000):
        return no_value(evidence=[quote_skip])
    if line_7 <= dollars(20000):
        return no_value(evidence=[quote_calc])
    result = line_7 - dollars(20000)
    return value(result, evidence=[quote_calc])

@field_rule(
    target="ny.source_documents.it230_2025_fill_in.page_1.field_16",
    type="money",
    mode="calculated",
    provides="adjusted_taxable_amount_reduction"
)
def adjusted_taxable_amount_reduction(context):
    line_7 = field(context, "ny.source_documents.it230_2025_fill_in.page_1.field_13", type="money")
    line_9 = field(context, "ny.source_documents.it230_2025_fill_in.page_1.field_15", type="money")
    quote_skip = embedded("7 Add lines 5 and 6 (adjusted total taxable amount). If this amount is $70,000 or more,")
    quote_calc = embedded("10 Multiply line 9 by 20% (0.20)")
    if line_7 is not None and line_7 >= dollars(70000):
        return no_value(evidence=[quote_skip])
    if line_9 is None:
        return no_value(evidence=[quote_calc])
    return value(round_dollars(line_9 * 0.20), evidence=[quote_calc])

@field_rule(
    target="ny.source_documents.it230_2025_fill_in.page_1.field_17",
    type="money",
    mode="calculated",
    provides="minimum_distribution_allowance"
)
def minimum_distribution_allowance(context):
    line_7 = field(context, "ny.source_documents.it230_2025_fill_in.page_1.field_13", type="money")
    quote_skip = embedded("7 Add lines 5 and 6 (adjusted total taxable amount). If this amount is $70,000 or more,")
    quote_calc = embedded("11 Subtract line 10 from line 8 (minimum distribution allowance)")
    if line_7 is not None and line_7 >= dollars(70000):
        return no_value(evidence=[quote_skip])
    line_8 = field(context, "ny.source_documents.it230_2025_fill_in.page_1.field_14", type="money")
    line_10 = field(context, "ny.source_documents.it230_2025_fill_in.page_1.field_16", type="money", blank="zero")
    if line_8 is None:
        return no_value(evidence=[quote_calc])
    result = max(dollars(0), line_8 - line_10)
    return value(result, evidence=[quote_calc])

@field_rule(
    target="ny.source_documents.it230_2025_fill_in.page_1.field_18",
    type="money",
    mode="calculated",
    provides="adjusted_total_taxable_amount_less_allowance"
)
def adjusted_total_taxable_amount_less_allowance(context):
    line_7 = field(context, "ny.source_documents.it230_2025_fill_in.page_1.field_13", type="money")
    quote_skip = embedded("skip lines 8 through 11, and enter this amount on line 12")
    quote_calc = embedded("12 Subtract line 11 from line 7")
    if line_7 is None:
        return no_value(evidence=[quote_calc])
    if line_7 >= dollars(70000):
        return value(line_7, evidence=[
            embedded("7 Add lines 5 and 6 (adjusted total taxable amount). If this amount is $70,000 or more,"),
            quote_skip
        ])
    line_11 = field(context, "ny.source_documents.it230_2025_fill_in.page_1.field_17", type="money", blank="zero")
    result = max(dollars(0), line_7 - line_11)
    return value(result, evidence=[quote_calc])

@field_rule(
    target="ny.source_documents.it230_2025_fill_in.page_1.field_19",
    type="money",
    mode="user_entry"
)
def federal_estate_tax_lump_sum_distribution(context):
    amount = fact(
        context,
        "federal_estate_tax_lump_sum_distribution",
        type="money",
        label="13 Federal estate tax attributable to lump-sum distribution"
    )
    quote = embedded("13 Federal estate tax attributable to lump-sum distribution")
    if amount is None:
        return no_value(evidence=[quote])
    return value(amount, evidence=[quote])

@field_rule(
    target="ny.source_documents.it230_2025_fill_in.page_1.field_20",
    type="money",
    mode="calculated",
    provides="taxable_lump_sum_distribution_net_of_estate_tax"
)
def taxable_lump_sum_distribution_net_of_estate_tax(context):
    line_12 = field(context, "ny.source_documents.it230_2025_fill_in.page_1.field_18", type="money")
    line_13 = field(context, "ny.source_documents.it230_2025_fill_in.page_1.field_19", type="money", blank="zero")
    quote = embedded("14 Subtract line 13 from line 12")
    if line_12 is None:
        return no_value(evidence=[quote])
    result = max(dollars(0), line_12 - line_13)
    return value(result, evidence=[quote])

@field_rule(
    target="ny.source_documents.it230_2025_fill_in.page_2.field_1",
    type="rate",
    mode="calculated",
    provides="annuity_taxable_ratio_nys"
)
def annuity_taxable_ratio_nys(context):
    line_6 = field(context, "ny.source_documents.it230_2025_fill_in.page_1.field_12", type="money")
    quote_skip = embedded("If line 6 is blank, skip lines 15 through 17 and go to line 18.")
    quote_zero = embedded("decimal place. If line 6 is zero, leave blank")
    quote_calc = embedded("15 Divide line 6 by line 7 and round the result to the fourth")
    if line_6 is None:
        return no_value(evidence=[quote_skip])
    if line_6 == dollars(0):
        return no_value(evidence=[quote_zero])
    line_7 = field(context, "ny.source_documents.it230_2025_fill_in.page_1.field_13", type="money")
    if line_7 is None or line_7 <= dollars(0):
        return no_value(evidence=[quote_calc])
    ratio = round_rate(line_6 / line_7, 4)
    return value(ratio, evidence=[quote_calc, quote_zero])

@field_rule(
    target="ny.source_documents.it230_2025_fill_in.page_2.field_2",
    type="rate",
    mode="calculated",
    provides="annuity_taxable_ratio_nyc"
)
def annuity_taxable_ratio_nyc(context):
    line_6 = field(context, "ny.source_documents.it230_2025_fill_in.page_1.field_12", type="money")
    quote_skip = embedded("If line 6 is blank, skip lines 15 through 17 and go to line 18.")
    quote_zero = embedded("decimal place. If line 6 is zero, leave blank")
    quote_calc = embedded("15 Divide line 6 by line 7 and round the result to the fourth")
    if line_6 is None:
        return no_value(evidence=[quote_skip])
    if line_6 == dollars(0):
        return no_value(evidence=[quote_zero])
    line_7 = field(context, "ny.source_documents.it230_2025_fill_in.page_1.field_13", type="money")
    if line_7 is None or line_7 <= dollars(0):
        return no_value(evidence=[quote_calc])
    ratio = round_rate(line_6 / line_7, 4)
    return value(ratio, evidence=[quote_calc, quote_zero])

@field_rule(
    target="ny.source_documents.it230_2025_fill_in.page_2.field_3",
    type="money",
    mode="calculated",
    provides="minimum_distribution_allowance_annuity_portion_nys"
)
def minimum_distribution_allowance_annuity_portion_nys(context):
    line_15 = field(context, "ny.source_documents.it230_2025_fill_in.page_2.field_1", type="rate")
    quote_zero = embedded("If line 15 is zero, leave blank")
    quote_calc = embedded("16 Multiply line 11 by the decimal amount on line 15.")
    if line_15 is None or line_15 == 0:
        return no_value(evidence=[quote_zero])
    line_11 = field(context, "ny.source_documents.it230_2025_fill_in.page_1.field_17", type="money", blank="zero")
    result = round_dollars(line_11 * line_15)
    return value(result, evidence=[quote_calc])

@field_rule(
    target="ny.source_documents.it230_2025_fill_in.page_2.field_4",
    type="money",
    mode="calculated",
    provides="minimum_distribution_allowance_annuity_portion_nyc"
)
def minimum_distribution_allowance_annuity_portion_nyc(context):
    line_15 = field(context, "ny.source_documents.it230_2025_fill_in.page_2.field_2", type="rate")
    quote_zero = embedded("If line 15 is zero, leave blank")
    quote_calc = embedded("16 Multiply line 11 by the decimal amount on line 15.")
    if line_15 is None or line_15 == 0:
        return no_value(evidence=[quote_zero])
    line_11 = field(context, "ny.source_documents.it230_2025_fill_in.page_1.field_17", type="money", blank="zero")
    result = round_dollars(line_11 * line_15)
    return value(result, evidence=[quote_calc])

@field_rule(
    target="ny.source_documents.it230_2025_fill_in.page_2.field_5",
    type="money",
    mode="calculated",
    provides="annuity_actuarial_value_less_allowance_nys"
)
def annuity_actuarial_value_less_allowance_nys(context):
    line_6 = field(context, "ny.source_documents.it230_2025_fill_in.page_1.field_12", type="money")
    quote_skip = embedded("If line 6 is blank, skip lines 15 through 17 and go to line 18.")
    quote_calc = embedded("17 Subtract line 16 from line 6")
    if line_6 is None:
        return no_value(evidence=[quote_skip])
    line_16 = field(context, "ny.source_documents.it230_2025_fill_in.page_2.field_3", type="money", blank="zero")
    result = max(dollars(0), line_6 - line_16)
    return value(result, evidence=[quote_calc])

@field_rule(
    target="ny.source_documents.it230_2025_fill_in.page_2.field_6",
    type="money",
    mode="calculated",
    provides="annuity_actuarial_value_less_allowance_nyc"
)
def annuity_actuarial_value_less_allowance_nyc(context):
    line_6 = field(context, "ny.source_documents.it230_2025_fill_in.page_1.field_12", type="money")
    quote_skip = embedded("If line 6 is blank, skip lines 15 through 17 and go to line 18.")
    quote_calc = embedded("17 Subtract line 16 from line 6")
    if line_6 is None:
        return no_value(evidence=[quote_skip])
    line_16 = field(context, "ny.source_documents.it230_2025_fill_in.page_2.field_4", type="money", blank="zero")
    result = max(dollars(0), line_6 - line_16)
    return value(result, evidence=[quote_calc])

@field_rule(
    target="ny.source_documents.it230_2025_fill_in.page_2.field_7",
    type="money",
    mode="calculated",
    provides="taxable_lump_sum_distribution_ten_percent_nys"
)
def taxable_lump_sum_distribution_ten_percent_nys(context):
    line_14 = field(context, "ny.source_documents.it230_2025_fill_in.page_1.field_20", type="money")
    quote = embedded("18 Multiply line 14 by 10% (0.10)")
    if line_14 is None:
        return no_value(evidence=[quote])
    result = round_dollars(line_14 * 0.10)
    return value(result, evidence=[quote])

@field_rule(
    target="ny.source_documents.it230_2025_fill_in.page_2.field_8",
    type="money",
    mode="calculated",
    provides="taxable_lump_sum_distribution_ten_percent_nyc"
)
def taxable_lump_sum_distribution_ten_percent_nyc(context):
    line_14 = field(context, "ny.source_documents.it230_2025_fill_in.page_1.field_20", type="money")
    quote = embedded("18 Multiply line 14 by 10% (0.10)")
    if line_14 is None:
        return no_value(evidence=[quote])
    result = round_dollars(line_14 * 0.10)
    return value(result, evidence=[quote])

@field_rule(
    target="ny.source_documents.it230_2025_fill_in.page_2.field_9",
    type="money",
    mode="calculated",
    provides="tax_on_ten_percent_taxable_amount_nys"
)
def tax_on_ten_percent_taxable_amount_nys(context):
    line_18 = field(context, "ny.source_documents.it230_2025_fill_in.page_2.field_7", type="money")
    quote = embedded("19 Tax on line 18 amount (use the New York State tax rate schedule")
    quote_instr = instruction("ny.source_documents.it230i_2025.section_0016", "enter on Part 3, line 19 or 22 in New York State column")
    if line_18 is None:
        return no_value(evidence=[quote])
    base_tax = lookup(
        context,
        "ny.formit230.nys_tax_rate_schedule",
        keys=[line_18],
        type="money",
        column="base_tax"
    )
    tax_rate = lookup(
        context,
        "ny.formit230.nys_tax_rate_schedule",
        keys=[line_18],
        type="rate",
        column="tax_rate"
    )
    excess_over = lookup(
        context,
        "ny.formit230.nys_tax_rate_schedule",
        keys=[line_18],
        type="money",
        column="excess_over"
    )
    if base_tax is None or tax_rate is None or excess_over is None:
        return no_value(evidence=[quote, quote_instr])
    result = round_dollars(base_tax + (line_18 - excess_over) * tax_rate)
    return value(result, evidence=[quote, quote_instr])

@field_rule(
    target="ny.source_documents.it230_2025_fill_in.page_2.field_10",
    type="money",
    mode="calculated",
    provides="tax_on_ten_percent_taxable_amount_nyc"
)
def tax_on_ten_percent_taxable_amount_nyc(context):
    line_18 = field(context, "ny.source_documents.it230_2025_fill_in.page_2.field_8", type="money")
    quote = embedded("19 Tax on line 18 amount (use the New York State tax rate schedule")
    quote_instr = instruction("ny.source_documents.it230i_2025.section_0016", "enter on Part 3, line 19 or 22 in New York City column")
    if line_18 is None:
        return no_value(evidence=[quote])
    base_tax = lookup(
        context,
        "ny.formit230.nyc_tax_rate_schedule",
        keys=[line_18],
        type="money",
        column="base_tax"
    )
    rate = lookup(
        context,
        "ny.formit230.nyc_tax_rate_schedule",
        keys=[line_18],
        type="rate",
        column="rate"
    )
    excess_over = lookup(
        context,
        "ny.formit230.nyc_tax_rate_schedule",
        keys=[line_18],
        type="money",
        column="excess_over"
    )
    if base_tax is None or rate is None or excess_over is None:
        return no_value(evidence=[quote, quote_instr])
    result = round_dollars(base_tax + (line_18 - excess_over) * rate)
    return value(result, evidence=[quote, quote_instr])

@field_rule(
    target="ny.source_documents.it230_2025_fill_in.page_2.field_11",
    type="money",
    mode="calculated",
    provides="tax_on_ten_percent_taxable_amount_ten_times_nys"
)
def tax_on_ten_percent_taxable_amount_ten_times_nys(context):
    line_19 = field(context, "ny.source_documents.it230_2025_fill_in.page_2.field_9", type="money")
    quote = embedded("20 Multiply line 19 by ten. If line 6 is blank, skip lines 21")
    quote_cont = embedded("through 23 and enter this amount on line 24")
    quote_10 = embedded("10-year tax option")
    if line_19 is None:
        return no_value(evidence=[quote, quote_cont])
    result = line_19 * 10
    return value(result, evidence=[quote, quote_cont, quote_10])

@field_rule(
    target="ny.source_documents.it230_2025_fill_in.page_2.field_12",
    type="money",
    mode="calculated",
    provides="tax_on_ten_percent_taxable_amount_ten_times_nyc"
)
def tax_on_ten_percent_taxable_amount_ten_times_nyc(context):
    line_19 = field(context, "ny.source_documents.it230_2025_fill_in.page_2.field_10", type="money")
    quote = embedded("20 Multiply line 19 by ten. If line 6 is blank, skip lines 21")
    quote_cont = embedded("through 23 and enter this amount on line 24")
    quote_10 = embedded("10-year tax option")
    if line_19 is None:
        return no_value(evidence=[quote, quote_cont])
    result = line_19 * 10
    return value(result, evidence=[quote, quote_cont, quote_10])

@field_rule(
    target="ny.source_documents.it230_2025_fill_in.page_2.field_13",
    type="money",
    mode="calculated",
    provides="annuity_actuarial_value_ten_percent_nys"
)
def annuity_actuarial_value_ten_percent_nys(context):
    line_6 = field(context, "ny.source_documents.it230_2025_fill_in.page_1.field_12", type="money")
    quote_skip_1 = embedded("20 Multiply line 19 by ten. If line 6 is blank, skip lines 21")
    quote_skip_2 = embedded("through 23 and enter this amount on line 24")
    quote_calc = embedded("21 Multiply line 17 by 10% (0.10)")
    if line_6 is None:
        return no_value(evidence=[quote_skip_1, quote_skip_2])
    line_17 = field(context, "ny.source_documents.it230_2025_fill_in.page_2.field_5", type="money")
    if line_17 is None:
        return no_value(evidence=[quote_calc])
    result = round_dollars(line_17 * 0.10)
    return value(result, evidence=[quote_calc])

@field_rule(
    target="ny.source_documents.it230_2025_fill_in.page_2.field_14",
    type="money",
    mode="calculated",
    provides="annuity_actuarial_value_ten_percent_nyc"
)
def annuity_actuarial_value_ten_percent_nyc(context):
    line_6 = field(context, "ny.source_documents.it230_2025_fill_in.page_1.field_12", type="money")
    quote_skip_1 = embedded("20 Multiply line 19 by ten. If line 6 is blank, skip lines 21")
    quote_skip_2 = embedded("through 23 and enter this amount on line 24")
    quote_calc = embedded("21 Multiply line 17 by 10% (0.10)")
    if line_6 is None:
        return no_value(evidence=[quote_skip_1, quote_skip_2])
    line_17 = field(context, "ny.source_documents.it230_2025_fill_in.page_2.field_6", type="money")
    if line_17 is None:
        return no_value(evidence=[quote_calc])
    result = round_dollars(line_17 * 0.10)
    return value(result, evidence=[quote_calc])

@field_rule(
    target="ny.source_documents.it230_2025_fill_in.page_2.field_15",
    type="money",
    mode="calculated",
    provides="tax_on_ten_percent_annuity_actuarial_value_nys"
)
def tax_on_ten_percent_annuity_actuarial_value_nys(context):
    line_6 = field(context, "ny.source_documents.it230_2025_fill_in.page_1.field_12", type="money")
    quote_skip_1 = embedded("20 Multiply line 19 by ten. If line 6 is blank, skip lines 21")
    quote_skip_2 = embedded("through 23 and enter this amount on line 24")
    if line_6 is None:
        return no_value(evidence=[quote_skip_1, quote_skip_2])
    line_21 = field(context, "ny.source_documents.it230_2025_fill_in.page_2.field_13", type="money")
    quote = embedded("22 Tax on line 21 amount (use the New York State tax rate")
    quote_instr = instruction(
        "ny.source_documents.it230i_2025.section_0016",
        "enter on Part 3, line 19 or 22 in New York State column"
    )
    if line_21 is None:
        return no_value(evidence=[quote, quote_instr])
    base_tax = lookup(
        context,
        "ny.formit230.nys_tax_rate_schedule",
        keys=[line_21],
        type="money",
        column="base_tax"
    )
    tax_rate = lookup(
        context,
        "ny.formit230.nys_tax_rate_schedule",
        keys=[line_21],
        type="rate",
        column="tax_rate"
    )
    excess_over = lookup(
        context,
        "ny.formit230.nys_tax_rate_schedule",
        keys=[line_21],
        type="money",
        column="excess_over"
    )
    if base_tax is None or tax_rate is None or excess_over is None:
        return no_value(evidence=[quote, quote_instr])
    result = round_dollars(base_tax + (line_21 - excess_over) * tax_rate)
    return value(result, evidence=[quote, quote_instr])

@field_rule(
    target="ny.source_documents.it230_2025_fill_in.page_2.field_16",
    type="money",
    mode="calculated",
    provides="tax_on_ten_percent_annuity_actuarial_value_nyc"
)
def tax_on_ten_percent_annuity_actuarial_value_nyc(context):
    line_6 = field(context, "ny.source_documents.it230_2025_fill_in.page_1.field_12", type="money")
    quote_skip_1 = embedded("20 Multiply line 19 by ten. If line 6 is blank, skip lines 21")
    quote_skip_2 = embedded("through 23 and enter this amount on line 24")
    if line_6 is None:
        return no_value(evidence=[quote_skip_1, quote_skip_2])
    line_21 = field(context, "ny.source_documents.it230_2025_fill_in.page_2.field_14", type="money")
    quote = embedded("22 Tax on line 21 amount (use the New York State tax rate")
    quote_instr = instruction(
        "ny.source_documents.it230i_2025.section_0016",
        "enter on Part 3, line 19 or 22 in New York City column"
    )
    if line_21 is None:
        return no_value(evidence=[quote, quote_instr])
    base_tax = lookup(
        context,
        "ny.formit230.nyc_tax_rate_schedule",
        keys=[line_21],
        type="money",
        column="base_tax"
    )
    rate = lookup(
        context,
        "ny.formit230.nyc_tax_rate_schedule",
        keys=[line_21],
        type="rate",
        column="rate"
    )
    excess_over = lookup(
        context,
        "ny.formit230.nyc_tax_rate_schedule",
        keys=[line_21],
        type="money",
        column="excess_over"
    )
    if base_tax is None or rate is None or excess_over is None:
        return no_value(evidence=[quote, quote_instr])
    result = round_dollars(base_tax + (line_21 - excess_over) * rate)
    return value(result, evidence=[quote, quote_instr])

@field_rule(
    target="ny.source_documents.it230_2025_fill_in.page_2.field_17",
    type="money",
    mode="calculated",
    provides="tax_on_ten_percent_annuity_actuarial_value_ten_times_nys"
)
def tax_on_ten_percent_annuity_actuarial_value_ten_times_nys(context):
    line_6 = field(context, "ny.source_documents.it230_2025_fill_in.page_1.field_12", type="money")
    quote_skip_1 = embedded("20 Multiply line 19 by ten. If line 6 is blank, skip lines 21")
    quote_skip_2 = embedded("through 23 and enter this amount on line 24")
    quote_calc = embedded("23 Multiply line 22 by ten")
    if line_6 is None:
        return no_value(evidence=[quote_skip_1, quote_skip_2])
    line_22 = field(context, "ny.source_documents.it230_2025_fill_in.page_2.field_15", type="money")
    if line_22 is None:
        return no_value(evidence=[quote_calc])
    result = line_22 * 10
    return value(result, evidence=[quote_calc])

@field_rule(
    target="ny.source_documents.it230_2025_fill_in.page_2.field_18",
    type="money",
    mode="calculated",
    provides="tax_on_ten_percent_annuity_actuarial_value_ten_times_nyc"
)
def tax_on_ten_percent_annuity_actuarial_value_ten_times_nyc(context):
    line_6 = field(context, "ny.source_documents.it230_2025_fill_in.page_1.field_12", type="money")
    quote_skip_1 = embedded("20 Multiply line 19 by ten. If line 6 is blank, skip lines 21")
    quote_skip_2 = embedded("through 23 and enter this amount on line 24")
    quote_calc = embedded("23 Multiply line 22 by ten")
    if line_6 is None:
        return no_value(evidence=[quote_skip_1, quote_skip_2])
    line_22 = field(context, "ny.source_documents.it230_2025_fill_in.page_2.field_16", type="money")
    if line_22 is None:
        return no_value(evidence=[quote_calc])
    result = line_22 * 10
    return value(result, evidence=[quote_calc])

@field_rule(
    target="ny.source_documents.it230_2025_fill_in.page_2.field_19",
    type="money",
    mode="calculated",
    provides="tax_on_lump_sum_distribution_ten_year_option_nys"
)
def tax_on_lump_sum_distribution_ten_year_option_nys(context):
    line_20 = field(context, "ny.source_documents.it230_2025_fill_in.page_2.field_11", type="money")
    quote_calc = embedded("24 Subtract line 23 from line 20. This is your tax on")
    quote_desc = embedded("lump-sum distribution using the 10-year option")
    quote_skip = embedded("through 23 and enter this amount on line 24")
    if line_20 is None:
        return no_value(evidence=[quote_calc, quote_desc])
    line_23 = field(context, "ny.source_documents.it230_2025_fill_in.page_2.field_17", type="money", blank="zero")
    result = max(dollars(0), line_20 - line_23)
    return value(result, evidence=[quote_calc, quote_desc, quote_skip])

@field_rule(
    target="ny.source_documents.it230_2025_fill_in.page_2.field_20",
    type="money",
    mode="calculated",
    provides="tax_on_lump_sum_distribution_ten_year_option_nyc"
)
def tax_on_lump_sum_distribution_ten_year_option_nyc(context):
    line_20 = field(context, "ny.source_documents.it230_2025_fill_in.page_2.field_12", type="money")
    quote_calc = embedded("24 Subtract line 23 from line 20. This is your tax on")
    quote_desc = embedded("lump-sum distribution using the 10-year option")
    quote_skip = embedded("through 23 and enter this amount on line 24")
    if line_20 is None:
        return no_value(evidence=[quote_calc, quote_desc])
    line_23 = field(context, "ny.source_documents.it230_2025_fill_in.page_2.field_18", type="money", blank="zero")
    result = max(dollars(0), line_20 - line_23)
    return value(result, evidence=[quote_calc, quote_desc, quote_skip])

@field_rule(
    target="ny.source_documents.it230_2025_fill_in.page_2.field_21",
    type="money",
    mode="copied"
)
def multiple_recipients_worksheet_line_a_nys(context):
    amount = field(context, "ny.source_documents.it230_2025_fill_in.page_2.field_19", type="money")
    quote_1 = embedded("a Enter the amount from line 24 (New York City and part‑year")
    quote_2 = embedded("New York City residents: use both columns)")
    if amount is None:
        return no_value(evidence=[quote_1, quote_2])
    return value(amount, evidence=[quote_1, quote_2])

@field_rule(
    target="ny.source_documents.it230_2025_fill_in.page_2.field_22",
    type="money",
    mode="copied"
)
def multiple_recipients_worksheet_line_a_nyc(context):
    amount = field(context, "ny.source_documents.it230_2025_fill_in.page_2.field_20", type="money")
    quote_1 = embedded("a Enter the amount from line 24 (New York City and part‑year")
    quote_2 = embedded("New York City residents: use both columns)")
    if amount is None:
        return no_value(evidence=[quote_1, quote_2])
    return value(amount, evidence=[quote_1, quote_2])

@field_rule(
    target="ny.source_documents.it230_2025_fill_in.page_2.field_23",
    type="rate",
    mode="user_entry"
)
def multiple_recipients_percentage_nys(context):
    rate_val = fact(
        context,
        "multiple_recipients_percentage_of_total_distribution_nys",
        type="rate",
        label="b Enter your percentage of the total distribution"
    )
    quote = embedded("b Enter your percentage of the total distribution")
    if rate_val is None:
        return no_value(evidence=[quote])
    return value(rate_val, evidence=[quote])

@field_rule(
    target="ny.source_documents.it230_2025_fill_in.page_2.field_24",
    type="rate",
    mode="user_entry"
)
def multiple_recipients_percentage_nyc(context):
    rate_val = fact(
        context,
        "multiple_recipients_percentage_of_total_distribution_nyc",
        type="rate",
        label="b Enter your percentage of the total distribution"
    )
    quote = embedded("b Enter your percentage of the total distribution")
    if rate_val is None:
        return no_value(evidence=[quote])
    return value(rate_val, evidence=[quote])

@field_rule(
    target="ny.source_documents.it230_2025_fill_in.page_2.field_25",
    type="money",
    mode="calculated",
    provides="multiple_recipients_tax_share_nys"
)
def multiple_recipients_tax_share_nys(context):
    quote = embedded("c Multiply line a by line b. Enter the result here and as follows:")
    line_a = field(context, "ny.source_documents.it230_2025_fill_in.page_2.field_21", type="money")
    line_b = field(context, "ny.source_documents.it230_2025_fill_in.page_2.field_23", type="rate")
    if line_a is None or line_b is None:
        return no_value(evidence=[quote])
    result = round_dollars(line_a * line_b)
    return value(result, evidence=[quote])

@field_rule(
    target="ny.source_documents.it230_2025_fill_in.page_2.field_26",
    type="money",
    mode="calculated",
    provides="multiple_recipients_tax_share_nyc"
)
def multiple_recipients_tax_share_nyc(context):
    quote = embedded("c Multiply line a by line b. Enter the result here and as follows:")
    line_a = field(context, "ny.source_documents.it230_2025_fill_in.page_2.field_22", type="money")
    line_b = field(context, "ny.source_documents.it230_2025_fill_in.page_2.field_24", type="rate")
    if line_a is None or line_b is None:
        return no_value(evidence=[quote])
    result = round_dollars(line_a * line_b)
    return value(result, evidence=[quote])
