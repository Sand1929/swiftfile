@field_rule(target="federal.source_documents.f8606.page_1.field_1", type="text", mode="user_entry")
def f8606_taxpayer_name(context):
    res = fact(context, "taxpayer_name", type="text", label="Name. If married, file a separate form for each spouse required to file 2025 Form 8606. See instructions.")
    return value(res, evidence=[embedded("Name. If married, file a separate form for each spouse required to file 2025 Form 8606. See instructions.")])

@field_rule(target="federal.source_documents.f8606.page_1.field_2", type="text", mode="user_entry")
def f8606_taxpayer_ssn(context):
    res = fact(context, "taxpayer_ssn", type="text", label="Your social security number")
    return value(res, evidence=[embedded("Your social security number")])

@field_rule(target="federal.source_documents.f8606.page_1.field_3", type="text", mode="user_entry")
def f8606_taxpayer_street_address(context):
    res = fact(context, "taxpayer_street_address", type="text", label="Home address (number and street, or P.O. box if mail is not delivered to your home)")
    return value(res, evidence=[embedded("Home address (number and street, or P.O. box if mail is not delivered to your home)")])

@field_rule(target="federal.source_documents.f8606.page_1.field_4", type="text", mode="user_entry")
def f8606_taxpayer_apt_no(context):
    res = fact(context, "taxpayer_apt_no", type="text", label="Apt. no.")
    return value(res, evidence=[embedded("Apt. no.")])

@field_rule(target="federal.source_documents.f8606.page_1.field_5", type="text", mode="user_entry")
def f8606_taxpayer_city_state_zip(context):
    res = fact(context, "taxpayer_city_state_zip", type="text", label="City, town or post office, state, and ZIP code. If you have a foreign address, also complete the spaces below. See instructions.")
    return value(res, evidence=[embedded("City, town or post office, state, and ZIP code. If you have a foreign address, also complete the spaces below. See instructions.")])

@field_rule(target="federal.source_documents.f8606.page_1.field_6", type="text", mode="user_entry")
def f8606_taxpayer_foreign_country(context):
    res = fact(context, "taxpayer_foreign_country", type="text", label="Foreign country name")
    return value(res, evidence=[embedded("Foreign country name")])

@field_rule(target="federal.source_documents.f8606.page_1.field_7", type="text", mode="user_entry")
def f8606_taxpayer_foreign_province_state_county(context):
    res = fact(context, "taxpayer_foreign_province_state_county", type="text", label="Foreign province/state/county")
    return value(res, evidence=[embedded("Foreign province/state/county")])

@field_rule(target="federal.source_documents.f8606.page_1.field_8", type="text", mode="user_entry")
def f8606_taxpayer_foreign_postal_code(context):
    res = fact(context, "taxpayer_foreign_postal_code", type="text", label="Foreign postal code")
    return value(res, evidence=[embedded("Foreign postal code")])

@field_rule(target="federal.source_documents.f8606.page_1.field_9", type="money", mode="user_entry")
def f8606_nondeductible_contributions_traditional_iras(context):
    ev = [
        embedded("Enter your nondeductible contributions to traditional IRAs for 2025, including those made for 2025"),
        embedded("from January 1, 2026, through April 15, 2026. See instructions"),
    ]
    line_2 = field(context, "federal.source_documents.f8606.page_1.field_10", type="money")
    if line_2 is None:
        return no_value(evidence=ev)
    res = fact(
        context,
        "nondeductible_contributions_traditional_iras",
        type="money",
        label="Enter your nondeductible contributions to traditional IRAs for 2025, including those made for 2025 from January 1, 2026, through April 15, 2026. See instructions",
    )
    return value(res, evidence=ev)

@field_rule(target="federal.source_documents.f8606.page_1.field_10", type="money", mode="calculated", provides="total_basis_in_traditional_iras")
def f8606_line_2_total_basis_in_traditional_iras(context):
    general = instruction("federal.source_documents.i8606.section_0028", "Generally, if this is the first year you are required to file Form 8606, enter -0-. Otherwise, use theTotal Basis Chart to find the amount to enter on line 2.")
    rollover_cite = instruction("federal.source_documents.i8606.section_0028", "Include the nontaxable portion on line 2.")
    chart_cite = instruction("federal.source_documents.i8606.section_0029", "THEN enter on line 2 . . .")
    worksheet_cite = instruction("federal.source_documents.i8606.section_0029", "the amount from line 6 of the Line 15c Worksheet, if any, you")
    before_cite = instruction("federal.source_documents.i8606.section_0030", "the last time you filed a Form 8606 with a completed Part I before 2025, you completed a Line 15c Worksheet")
    label_cite = embedded("Enter your total basis in traditional IRAs. See instructions")

    nondeductible = fact(context, "nondeductible_contributions_traditional_iras", type="money", label="Enter your nondeductible contributions to traditional IRAs for 2025, including those made for 2025 from January 1, 2026, through April 15, 2026. See instructions") or dollars(0)
    divorce_changed = fact(context, "traditional_ira_transfer_incident_to_divorce_changed_basis", type="boolean", label="Did you or your spouse transfer all or part of a traditional, SEP, or SIMPLE IRA to the other in 2025 under a divorce or separation agreement, where the transfer changed the basis of either spouse's IRA?")
    trad_dist = fact(context, "traditional_ira_distributions_in_current_year", type="money", label="Enter your distributions from traditional IRAs in 2025.") or dollars(0)
    converted = fact(context, "net_amount_converted_from_traditional_to_roth_iras", type="money", label="Enter the net amount you converted from traditional IRAs to Roth IRAs in 2025. Also, enter this amount on line 16") or dollars(0)
    has_potential_part1 = (nondeductible > dollars(0)) or (divorce_changed == True) or (trad_dist > dollars(0)) or (converted > dollars(0))
    if not has_potential_part1:
        return no_value(evidence=[label_cite, general])

    rollover = fact(
        context,
        "nontaxable_qualified_plan_rollover_to_traditional_ira",
        type="money",
        label="Nontaxable qualified plan rollover to a traditional IRA",
        description="Nontaxable portion of a qualified retirement plan you rolled over to a traditional IRA that wasn't previously reported on Form 8606, line 2.",
    ) or dollars(0)

    filed_before = fact(
        context,
        "previously_filed_form_8606",
        type="boolean",
        label="Have you filed Form 8606 for a prior year?",
    )
    base_total = rollover
    if filed_before:
        last_year = fact(
            context,
            "last_form_8606_filed_year",
            type="whole_number",
            label="Tax year of the last Form 8606 you filed",
        )
        if last_year is not None:
            entry_instruction = lookup(
                context,
                "federal.form8606.total_basis_chart",
                keys=[last_year],
                type="text",
                column="line_2_entry_instruction",
            )
            if entry_instruction is not None:
                chart_amount = fact(
                    context,
                    "prior_form_8606_total_basis_chart_amount",
                    type="money",
                    label="Amount from your last Form 8606 named by the Total Basis Chart",
                    description="From the last Form 8606 you filed, enter the amount the Total Basis Chart for line 2 directs for that year: line 14 for 1989 through 1992 and 2001 through 2024; line 12 for 1993 through 2000; lines 4 and 13 combined for 1987; lines 7 and 16 combined for 1988.",
                ) or dollars(0)
                base_total = base_total + chart_amount
                if last_year == 2025 - 1:
                    line_6 = fact(
                        context,
                        "prior_line_15c_worksheet_line_6",
                        type="money",
                        label="Line 6 of your prior Line 15c Worksheet",
                        description="Line 6 of the Line 15c Worksheet, if any, completed the last time you filed a Form 8606 (prior-year form) with Part I completed.",
                    ) or dollars(0)
                    base_total = base_total + line_6

    excess_returned = fact(
        context,
        "traditional_ira_withdrawn_excess_contributions_basis_reduction",
        type="money",
        label="Withdrawn excess traditional IRA contributions reducing basis",
    ) or dollars(0)
    divorce_adj = fact(
        context,
        "traditional_ira_divorce_basis_adjustment",
        type="money",
        label="Net traditional IRA basis received (+) or transferred (-) incident to divorce or separation",
    ) or dollars(0)
    total = max(dollars(0), base_total - abs(excess_returned) + divorce_adj)

    part1_applies = (nondeductible > dollars(0)) or (divorce_changed == True)
    if not part1_applies and trad_dist > dollars(0) and total > dollars(0):
        part1_applies = True
    if not part1_applies and converted > dollars(0) and total > dollars(0):
        ye_val = fact(
            context,
            "value_of_all_traditional_iras_at_year_end",
            type="money",
            label="Enter the value of all your traditional IRAs as of December 31, 2025, plus any outstanding rollovers. Subtract certain 2025 retirement plan distribution repayments treated as rollovers, if any. See instructions",
        ) or dollars(0)
        if ye_val > dollars(0):
            part1_applies = True
    if not part1_applies:
        return no_value(evidence=[label_cite, general])

    return value(total, evidence=[label_cite, general, chart_cite, worksheet_cite, before_cite, rollover_cite])

@field_rule(
    target="federal.source_documents.f8606.page_1.field_11",
    type="money",
    mode="calculated",
    provides="total_nondeductible_contributions_and_basis",
)
def f8606_total_nondeductible_contributions_and_basis(context):
    ev = [embedded("Add lines 1 and 2")]
    line_2 = field(context, "federal.source_documents.f8606.page_1.field_10", type="money")
    if line_2 is None:
        return no_value(evidence=ev)
    line_1 = field(context, "federal.source_documents.f8606.page_1.field_9", type="money", blank="zero")
    return value(line_1 + line_2, evidence=ev)


@field_rule(
    target="federal.source_documents.f8606.page_1.field_12",
    type="money",
    mode="user_entry",
)
def f8606_contributions_made_in_following_year_included_in_line_1(context):
    ev = [embedded("Enter those contributions included on line 1 that were made from January 1, 2026, through April 15,")]
    line_3 = field(context, "federal.source_documents.f8606.page_1.field_11", type="money")
    if line_3 is None:
        return no_value(evidence=ev)
    trad_dist = fact(context, "traditional_ira_distributions_in_current_year", type="money", label="Enter your distributions from traditional IRAs in 2025.") or dollars(0)
    converted = fact(context, "net_amount_converted_from_traditional_to_roth_iras", type="money", label="Enter the net amount you converted from traditional IRAs to Roth IRAs in 2025. Also, enter this amount on line 16") or dollars(0)
    if trad_dist <= dollars(0) and converted <= dollars(0):
        return no_value(evidence=ev)
    res = fact(
        context,
        "contributions_made_in_following_year_included_in_line_1",
        type="money",
        label="Enter those contributions included on line 1 that were made from January 1, 2026, through April 15, 2026",
    )
    return value(res, evidence=ev)


@field_rule(
    target="federal.source_documents.f8606.page_1.field_13",
    type="money",
    mode="calculated",
    provides="traditional_ira_basis_before_prior_year_contributions",
)
def f8606_traditional_ira_basis_before_prior_year_contributions(context):
    ev = [embedded("Subtract line 4 from line 3")]
    line_3 = field(context, "federal.source_documents.f8606.page_1.field_11", type="money")
    if line_3 is None:
        return no_value(evidence=ev)
    trad_dist = fact(context, "traditional_ira_distributions_in_current_year", type="money", label="Enter your distributions from traditional IRAs in 2025.") or dollars(0)
    converted = fact(context, "net_amount_converted_from_traditional_to_roth_iras", type="money", label="Enter the net amount you converted from traditional IRAs to Roth IRAs in 2025. Also, enter this amount on line 16") or dollars(0)
    if trad_dist <= dollars(0) and converted <= dollars(0):
        return no_value(evidence=ev)
    line_4 = field(context, "federal.source_documents.f8606.page_1.field_12", type="money", blank="zero")
    return value(line_3 - line_4, evidence=ev)


@field_rule(
    target="federal.source_documents.f8606.page_1.field_14",
    type="money",
    mode="user_entry",
)
def f8606_value_of_all_traditional_iras_at_year_end(context):
    ev = [embedded("Enter the value of all your traditional IRAs as of December 31, 2025, plus any outstanding rollovers.")]
    line_5 = field(context, "federal.source_documents.f8606.page_1.field_13", type="money")
    if line_5 is None:
        return no_value(evidence=ev)
    res = fact(
        context,
        "value_of_all_traditional_iras_at_year_end",
        type="money",
        label="Enter the value of all your traditional IRAs as of December 31, 2025, plus any outstanding rollovers. Subtract certain 2025 retirement plan distribution repayments treated as rollovers, if any. See instructions",
    )
    return value(res, evidence=ev)


@field_rule(
    target="federal.source_documents.f8606.page_1.field_15",
    type="money",
    mode="user_entry",
)
def f8606_traditional_ira_distributions_in_current_year(context):
    ev = [embedded("certain returned contributions; or recharacterizations of traditional IRA contributions. See instructions")]
    line_5 = field(context, "federal.source_documents.f8606.page_1.field_13", type="money")
    if line_5 is None:
        return no_value(evidence=ev)
    res = fact(
        context,
        "traditional_ira_distributions_in_current_year",
        type="money",
        label="Enter your distributions from traditional IRAs in 2025. Do not include rollovers (but do include certain 2025 retirement plan distribution repayments treated as rollovers (see instructions)). Also, do not include qualified charitable distributions; a one-time distribution to fund an HSA; conversions to a Roth IRA; certain returned contributions; or recharacterizations of traditional IRA contributions. See instructions",
    )
    return value(res, evidence=ev)

@field_rule(
    target="federal.source_documents.f8606.page_1.field_16",
    type="money",
    mode="user_entry",
)
def f8606_net_amount_converted_from_traditional_to_roth_iras(context):
    ev = [
        embedded("Enter the net amount you converted from traditional IRAs to Roth IRAs in 2025. Also, enter this amount"),
        embedded("on line 16"),
    ]
    line_5 = field(context, "federal.source_documents.f8606.page_1.field_13", type="money")
    if line_5 is None:
        return no_value(evidence=ev)
    res = fact(
        context,
        "net_amount_converted_from_traditional_to_roth_iras",
        type="money",
        label="Enter the net amount you converted from traditional IRAs to Roth IRAs in 2025. Also, enter this amount on line 16",
    )
    return value(res, evidence=ev)


@field_rule(
    target="federal.source_documents.f8606.page_1.field_17",
    type="money",
    mode="calculated",
    provides="total_traditional_ira_value_distributions_and_conversions",
)
def f8606_total_traditional_ira_value_distributions_and_conversions(context):
    ev = [embedded("Add lines 6, 7, and 8")]
    line_5 = field(context, "federal.source_documents.f8606.page_1.field_13", type="money")
    if line_5 is None:
        return no_value(evidence=ev)
    line_6 = field(context, "federal.source_documents.f8606.page_1.field_14", type="money", blank="zero")
    line_7 = field(context, "federal.source_documents.f8606.page_1.field_15", type="money", blank="zero")
    line_8 = field(context, "federal.source_documents.f8606.page_1.field_16", type="money", blank="zero")
    return value(line_6 + line_7 + line_8, evidence=ev)


@field_rule(
    target="federal.source_documents.f8606.page_1.field_18",
    type="text",
    mode="calculated",
    provides="nontaxable_ratio_of_traditional_ira_distributions_integer_part",
)
def f8606_nontaxable_ratio_of_traditional_ira_distributions_integer_part(context):
    src_a = embedded("Divide line 5 by line 9. Enter the result as a decimal rounded to at least 3")
    src_b = embedded("places. If the result is 1.000 or more, enter “1.000”")
    src_two = instruction("federal.source_documents.i8606.section_0028", "Generally, if this is the first year you are required to file Form 8606, enter -0-. Otherwise, use theTotal Basis Chart to find the amount to enter on line 2.")
    line_5 = field(context, "federal.source_documents.f8606.page_1.field_13", type="money")
    if line_5 is None:
        return no_value(evidence=[src_a, src_b])
    line_9 = field(context, "federal.source_documents.f8606.page_1.field_17", type="money", blank="zero")

    if line_9 == dollars(0) or line_5 >= line_9:
        if line_5 == dollars(0):
            return value(text("0"), evidence=[src_a, src_b])
        return value(text("1"), evidence=[src_a, src_b])

    thousandths = (2 * 1000 * line_5 + line_9) // (2 * line_9)
    if thousandths >= 1000:
        return value(text("1"), evidence=[src_a, src_b, src_two])
    return value(text("0"), evidence=[src_a, src_b, src_two])


@field_rule(
    target="federal.source_documents.f8606.page_1.field_19",
    type="text",
    mode="calculated",
    provides="nontaxable_ratio_of_traditional_ira_distributions_fractional_part",
)
def f8606_nontaxable_ratio_of_traditional_ira_distributions_fractional_part(context):
    src_a = embedded("Divide line 5 by line 9. Enter the result as a decimal rounded to at least 3")
    src_b = embedded("places. If the result is 1.000 or more, enter “1.000”")
    src_two = instruction("federal.source_documents.i8606.section_0028", "Generally, if this is the first year you are required to file Form 8606, enter -0-. Otherwise, use theTotal Basis Chart to find the amount to enter on line 2.")
    line_5 = field(context, "federal.source_documents.f8606.page_1.field_13", type="money")
    if line_5 is None:
        return no_value(evidence=[src_a, src_b])
    line_9 = field(context, "federal.source_documents.f8606.page_1.field_17", type="money", blank="zero")

    if line_9 == dollars(0) or line_5 >= line_9:
        return value(text("000"), evidence=[src_a, src_b])

    thousandths = (2 * 1000 * line_5 + line_9) // (2 * line_9)
    if thousandths >= 1000:
        return value(text("000"), evidence=[src_a, src_b, src_two])

    frac_str = digit(thousandths, 1, 3) + digit(thousandths, 2, 3) + digit(thousandths, 3, 3)
    return value(text(frac_str), evidence=[src_a, src_b, src_two])


@field_rule(
    target="federal.source_documents.f8606.page_1.field_20",
    type="money",
    mode="calculated",
    provides="nontaxable_portion_converted_to_roth_iras",
)
def f8606_nontaxable_portion_converted_to_roth_iras(context):
    src_11_a = embedded("Multiply line 8 by line 10. This is the nontaxable portion of the amount you")
    src_11_b = embedded("converted to Roth IRAs. Also, enter this amount on line 17")
    src_a = embedded("Divide line 5 by line 9. Enter the result as a decimal rounded to at least 3")
    src_b = embedded("places. If the result is 1.000 or more, enter “1.000”")
    src_two = instruction("federal.source_documents.i8606.section_0028", "Generally, if this is the first year you are required to file Form 8606, enter -0-. Otherwise, use theTotal Basis Chart to find the amount to enter on line 2.")
    line_5 = field(context, "federal.source_documents.f8606.page_1.field_13", type="money")
    if line_5 is None:
        return no_value(evidence=[src_11_a, src_11_b])
    line_8 = field(context, "federal.source_documents.f8606.page_1.field_16", type="money", blank="zero")
    line_9 = field(context, "federal.source_documents.f8606.page_1.field_17", type="money", blank="zero")

    if line_8 == dollars(0):
        return value(dollars(0), evidence=[src_11_a, src_11_b])

    if line_9 == dollars(0) or line_5 >= line_9:
        if line_5 == dollars(0):
            thousandths = 0
        else:
            thousandths = 1000
    else:
        thousandths = (2 * 1000 * line_5 + line_9) // (2 * line_9)
        if thousandths > 1000:
            thousandths = 1000

    nontaxable = (line_8 * thousandths) // 1000
    return value(nontaxable, evidence=[src_11_a, src_11_b, src_a, src_b, src_two])

@field_rule(
    target="federal.source_documents.f8606.page_1.field_21",
    type="money",
    mode="calculated",
    provides="nontaxable_portion_of_distributions_not_converted_to_roth",
)
def f8606_nontaxable_portion_of_distributions_not_converted_to_roth(context):
    src_12_a = embedded("Multiply line 7 by line 10. This is the nontaxable portion of your distributions")
    src_12_b = embedded("that you did not convert to a Roth IRA")
    src_a = embedded("Divide line 5 by line 9. Enter the result as a decimal rounded to at least 3")
    src_b = embedded("places. If the result is 1.000 or more, enter “1.000”")
    line_5 = field(context, "federal.source_documents.f8606.page_1.field_13", type="money")
    if line_5 is None:
        return no_value(evidence=[src_12_a, src_12_b])
    line_7 = field(context, "federal.source_documents.f8606.page_1.field_15", type="money", blank="zero")
    line_9 = field(context, "federal.source_documents.f8606.page_1.field_17", type="money", blank="zero")

    if line_7 == dollars(0):
        return value(dollars(0), evidence=[src_12_a, src_12_b])

    if line_9 == dollars(0) or line_5 >= line_9:
        if line_5 == dollars(0):
            thousandths = 0
        else:
            thousandths = 1000
    else:
        thousandths = (1000 * line_5 + line_9 // (1 + 1)) // line_9
        if thousandths > 1000:
            thousandths = 1000

    nontaxable = (line_7 * thousandths) // 1000
    return value(nontaxable, evidence=[src_12_a, src_12_b, src_a, src_b])


@field_rule(
    target="federal.source_documents.f8606.page_1.field_22",
    type="money",
    mode="calculated",
    provides="nontaxable_portion_of_all_distributions",
)
def f8606_nontaxable_portion_of_all_distributions(context):
    src = embedded("Add lines 11 and 12. This is the nontaxable portion of all your distributions")
    line_5 = field(context, "federal.source_documents.f8606.page_1.field_13", type="money")
    if line_5 is None:
        return no_value(evidence=[src])
    line_11 = field(context, "federal.source_documents.f8606.page_1.field_20", type="money", blank="zero")
    line_12 = field(context, "federal.source_documents.f8606.page_1.field_21", type="money", blank="zero")
    return value(line_11 + line_12, evidence=[src])


@field_rule(
    target="federal.source_documents.f8606.page_1.field_23",
    type="money",
    mode="calculated",
    provides="total_basis_in_traditional_iras_remaining",
)
def f8606_total_basis_in_traditional_iras_remaining(context):
    src_emb = embedded("Subtract line 13 from line 3. This is your total basis in traditional IRAs for 2025 and earlier years")
    src_inst = instruction("federal.source_documents.i8606.section_0030", "Enter the amount on line 3 reduced by the amount on line 13.")
    line_3 = field(context, "federal.source_documents.f8606.page_1.field_11", type="money")
    if line_3 is None:
        return no_value(evidence=[src_emb, src_inst])
    line_13 = field(context, "federal.source_documents.f8606.page_1.field_22", type="money", blank="zero")
    return value(line_3 - line_13, evidence=[src_emb, src_inst])

@field_rule(
    target="federal.source_documents.f8606.page_2.field_1",
    type="money",
    mode="calculated",
    provides="traditional_ira_total_distributions_minus_nontaxable",
)
def f8606_traditional_ira_total_distributions_minus_nontaxable(context):
    ev = [embedded("15 a"), embedded("Subtract line 12 from line 7")]
    line_5 = field(context, "federal.source_documents.f8606.page_1.field_13", type="money")
    if line_5 is None:
        return no_value(evidence=ev)
    line_7 = field(context, "federal.source_documents.f8606.page_1.field_15", type="money", blank="zero")
    line_12 = field(context, "federal.source_documents.f8606.page_1.field_21", type="money", blank="zero")
    return value(line_7 - line_12, evidence=ev)


@field_rule(
    target="federal.source_documents.f8606.page_2.field_2",
    type="money",
    mode="user_entry",
)
def f8606_traditional_ira_disaster_distributions(context):
    ev = [
        embedded("b"),
        embedded("Enter the amount on line 15a attributable to qualified disaster distributions, if any, from 2025 Form(s)"),
    ]
    line_15a = field(context, "federal.source_documents.f8606.page_2.field_1", type="money")
    if line_15a is None or line_15a <= dollars(0):
        return no_value(evidence=ev)
    res = fact(
        context,
        "traditional_ira_disaster_distributions",
        type="money",
        label="Enter the amount on line 15a attributable to qualified disaster distributions, if any, from 2025 Form(s) 8915-F. See instructions. Also, enter this amount on 2025 Form(s) 8915-F, line 18, as applicable. See instructions",
    )
    return value(res, evidence=ev)


@field_rule(
    target="federal.source_documents.f8606.page_2.field_3",
    type="money",
    mode="calculated",
    provides="taxable_amount_traditional_ira_distributions",
)
def f8606_taxable_amount_traditional_ira_distributions(context):
    src_form_a = embedded("Taxable amount. Subtract line 15b from line 15a. Reduce that amount by certain 2025 retirement")
    src_form_b = embedded("plan distribution repayments (other than those reported on Form 8915-F) that are treated as rollovers.")
    line_15a = field(context, "federal.source_documents.f8606.page_2.field_1", type="money")
    if line_15a is None:
        return no_value(evidence=[src_form_a, src_form_b])
    line_15b = field(context, "federal.source_documents.f8606.page_2.field_2", type="money", blank="zero")
    line_7 = field(context, "federal.source_documents.f8606.page_1.field_15", type="money", blank="zero")
    src_ws_no = instruction(
        "federal.source_documents.i8606.section_0031",
        "No. Don’t complete this worksheet. Enter on 2025 Form 8606, line 15c, the amount on 2025 Form 8606, line 15a, reduced by the amount on 2025 Form 8606, line 15b.",
    )

    net_15a_15b = max(dollars(0), line_15a - line_15b)

    if line_15a == dollars(0):
        return value(dollars(0), evidence=[src_form_a, src_form_b, src_ws_no])

    has_repaid = fact(
        context,
        "taxpayer.repaid_special_distributions_within_3_years",
        type="boolean",
        label="Did you repay, within the 3-year repayment period, qualified birth, adoption, emergency, domestic abuse, or terminal illness distributions reported on line 7?",
    )

    if not has_repaid:
        return value(net_15a_15b, evidence=[src_form_a, src_form_b, src_ws_no])

    ws_1 = instruction(
        "federal.source_documents.i8606.section_0031",
        "1. Enter the amount from 2025 Form 8606, line 15a",
    )
    ws_2 = instruction(
        "federal.source_documents.i8606.section_0031",
        "2. Enter the amount from 2025 Form 8606, line 7",
    )
    ws_3a = instruction(
        "federal.source_documents.i8606.section_0031",
        "a. Enter the total qualified birth or adoption distributions, emergency personal expense distributions, domestic abuse distributions, and terminal illness distributions reported on 2025 Form 8606, line 7",
    )
    ws_3b = instruction(
        "federal.source_documents.i8606.section_0031",
        "b. Enter line 3a divided by line 2",
    )
    ws_3c = instruction(
        "federal.source_documents.i8606.section_0031",
        "c. Enter line 1 multiplied by line 3b",
    )
    ws_3d = instruction(
        "federal.source_documents.i8606.section_0031",
        "d. Enter the total qualified birth or adoption distribution, emergency personal expense distribution, domestic abuse distribution, and terminal illness distribution repayments you made, within the 3-year repayment period, for the distributions on line 3a",
    )
    ws_3e = instruction(
        "federal.source_documents.i8606.section_0031",
        "e. Enter the smaller of the amount on line 3c and the amount on line 3d",
    )
    ws_4 = instruction(
        "federal.source_documents.i8606.section_0031",
        "4. Enter the amount on 2025 Form 8606, line 15a, reduced by the amount on 2025 Form 8606, line 15b",
    )
    ws_5 = instruction(
        "federal.source_documents.i8606.section_0031",
        "5. Line 15c: Taxable amount. Subtract line 3e from line 4. If the result is zero or less than zero, enter -0-.",
    )

    spec_dist = record(
        context,
        "taxpayer.qualified_special_distributions_reported_on_line_7",
        type="money",
        label="Total qualified birth, adoption, emergency, domestic abuse, and terminal illness distributions reported on line 7",
    )
    spec_repay = record(
        context,
        "taxpayer.qualified_special_distribution_repayments_made",
        type="money",
        label="Total qualified birth, adoption, emergency, domestic abuse, and terminal illness distribution repayments made within the 3-year repayment period",
    )

    line_3a = dollars(0) if spec_dist is None else spec_dist
    line_3d = dollars(0) if spec_repay is None else spec_repay

    if line_7 > dollars(0):
        line_3c = round_dollars(line_15a * (line_3a / line_7))
    else:
        line_3c = dollars(0)

    line_3e = min(line_3c, line_3d)
    line_4 = net_15a_15b
    line_5 = max(dollars(0), line_4 - line_3e)

    return value(
        line_5,
        evidence=[
            src_form_a,
            src_form_b,
            ws_1,
            ws_2,
            ws_3a,
            ws_3b,
            ws_3c,
            ws_3d,
            ws_3e,
            ws_4,
            ws_5,
        ],
    )

@field_rule(
    target="federal.source_documents.f8606.page_2.field_4",
    type="money",
    mode="calculated",
    provides="roth_ira_conversions_amount",
)
def f8606_roth_ira_conversions_amount(context):
    src_emb_1 = embedded("If you completed Part I, enter the amount from line 8. Otherwise, enter the net amount you converted")
    src_emb_2 = embedded("from traditional IRAs to Roth IRAs in 2025")
    src_inst = instruction("federal.source_documents.i8606.section_0033", "Then, enter on line 16 the amount you would have entered on line 8 had you completed it.")
    line_8 = field(context, "federal.source_documents.f8606.page_1.field_16", type="money")
    if line_8 is not None:
        if line_8 <= dollars(0):
            return no_value(evidence=[src_emb_1, src_emb_2, src_inst])
        return value(line_8, evidence=[src_emb_1, src_emb_2, src_inst])
    converted = fact(context, "net_amount_converted_from_traditional_to_roth_iras", type="money", label="Enter the net amount you converted from traditional IRAs to Roth IRAs in 2025. Also, enter this amount on line 16") or dollars(0)
    if converted <= dollars(0):
        return no_value(evidence=[src_emb_1, src_emb_2, src_inst])
    return value(converted, evidence=[src_emb_1, src_emb_2, src_inst])


@field_rule(
    target="federal.source_documents.f8606.page_2.field_5",
    type="money",
    mode="calculated",
    provides="nontaxable_basis_in_roth_conversions",
)
def f8606_nontaxable_basis_in_roth_conversions(context):
    src_emb_1 = embedded("If you completed Part I, enter the amount from line 11. Otherwise, enter your basis in the amount on")
    src_emb_2 = embedded("line 16. See instructions")
    src_inst = instruction("federal.source_documents.i8606.section_0033", "If you didn’t complete line 11, enter on line 17 the amount from line 2 (or the amount you would have entered on line 2 if you had completed that line) plus any contributions included on line 1 that you made before the conversion.")
    line_16 = field(context, "federal.source_documents.f8606.page_2.field_4", type="money")
    if line_16 is None or line_16 <= dollars(0):
        return no_value(evidence=[src_emb_1, src_emb_2, src_inst])
    line_11 = field(context, "federal.source_documents.f8606.page_1.field_20", type="money")
    if line_11 is not None:
        return value(line_11, evidence=[src_emb_1, src_emb_2, src_inst])
    rollover = fact(context, "nontaxable_qualified_plan_rollover_to_traditional_ira", type="money", label="Nontaxable qualified plan rollover to a traditional IRA") or dollars(0)
    filed_before = fact(context, "previously_filed_form_8606", type="boolean", label="Have you filed Form 8606 for a prior year?")
    base_basis = rollover
    if filed_before:
        last_year = fact(context, "last_form_8606_filed_year", type="whole_number", label="Tax year of the last Form 8606 you filed")
        if last_year is not None:
            chart_amount = fact(context, "prior_form_8606_total_basis_chart_amount", type="money", label="Amount from your last Form 8606 named by the Total Basis Chart") or dollars(0)
            base_basis = base_basis + chart_amount
            if last_year == 2024:
                line_6 = fact(context, "prior_line_15c_worksheet_line_6", type="money", label="Line 6 of your prior Line 15c Worksheet") or dollars(0)
                base_basis = base_basis + line_6
    excess_ret = fact(context, "traditional_ira_withdrawn_excess_contributions_basis_reduction", type="money", label="Withdrawn excess traditional IRA contributions reducing basis") or dollars(0)
    divorce_adj = fact(context, "traditional_ira_divorce_basis_adjustment", type="money", label="Net traditional IRA basis received (+) or transferred (-) incident to divorce or separation") or dollars(0)
    l2_equiv = max(dollars(0), base_basis - abs(excess_ret) + divorce_adj)
    pre_conv = fact(context, "nondeductible_contributions_made_before_conversion", type="money", label="Nondeductible traditional IRA contributions for 2025 made before the Roth conversion") or dollars(0)
    return value(l2_equiv + pre_conv, evidence=[src_emb_1, src_emb_2, src_inst])


@field_rule(
    target="federal.source_documents.f8606.page_2.field_6",
    type="money",
    mode="calculated",
    provides="taxable_amount_roth_conversions",
)
def f8606_taxable_amount_roth_conversions(context):
    src_emb_1 = embedded("Taxable amount. Subtract line 17 from line 16. If more than zero, also include this amount on 2025")
    src_emb_2 = embedded("Form 1040, 1040-SR, or 1040-NR, line 4b")
    src_inst = instruction("federal.source_documents.i8606.section_0033", "If your entry on line 18 is zero or less, don’t include the\nresult on 2025 Form 1040, 1040-SR, or 1040-NR, line 4b.")
    line_16 = field(context, "federal.source_documents.f8606.page_2.field_4", type="money")
    if line_16 is None or line_16 <= dollars(0):
        return no_value(evidence=[src_emb_1, src_emb_2, src_inst])
    line_17 = field(context, "federal.source_documents.f8606.page_2.field_5", type="money", blank="zero")
    return value(max(dollars(0), line_16 - line_17), evidence=[src_emb_1, src_emb_2, src_inst])


@field_rule(
    target="federal.source_documents.f8606.page_2.field_7",
    type="money",
    mode="user_entry",
)
def f8606_total_nonqualified_distributions_roth_iras(context):
    res = fact(
        context,
        "total_nonqualified_distributions_roth_iras",
        type="money",
        label=(
            "Enter your total nonqualified distributions from Roth IRAs in 2025,"
            " including any qualified first-time homebuyer distributions, and"
            " any 2025 retirement plan distributions whose repayments are"
            " treated as rollovers. See instructions"
        ),
    )
    return value(
        res,
        evidence=[
            embedded(
                "Enter your total nonqualified distributions from Roth IRAs in"
                " 2025, including any qualified first-time"
            ),
            embedded(
                "homebuyer distributions, and any 2025 retirement plan"
                " distributions whose repayments are treated as"
            ),
            embedded("rollovers. See instructions"),
        ],
    )


@field_rule(
    target="federal.source_documents.f8606.page_2.field_8",
    type="money",
    mode="calculated",
    provides="qualified_first_time_homebuyer_expenses",
)
def f8606_qualified_first_time_homebuyer_expenses(context):
    ev = [
        embedded("Qualified first-time homebuyer expenses (see instructions). Do not enter more than $10,000 reduced"),
        embedded("by the total of all your prior qualified first-time homebuyer distributions"),
    ]
    line_19 = field(context, "federal.source_documents.f8606.page_2.field_7", type="money")
    if line_19 is None or line_19 <= dollars(0):
        return no_value(evidence=ev)
    eligible = fact(
        context,
        "roth_ira_qualified_first_time_homebuyer_5_year_rule_met",
        type="boolean",
        label="Did you have a qualified first-time homebuyer distribution from a Roth IRA AND make a contribution, conversion, or qualified plan rollover to a Roth IRA for any year from 1998 through 2020?",
    )
    if not eligible:
        return value(dollars(0), evidence=ev)
    expenses = fact(
        context,
        "roth_ira_first_time_homebuyer_expenses_paid",
        type="money",
        label="Qualified first-time homebuyer expenses paid in 2025",
    ) or dollars(0)
    prior_dist = fact(
        context,
        "prior_qualified_first_time_homebuyer_distributions",
        type="money",
        label="Total of all prior qualified first-time homebuyer distributions from Roth IRAs",
    ) or dollars(0)
    return value(min(expenses, max(dollars(0), dollars(10000) - prior_dist)), evidence=ev)

@field_rule(
    target="federal.source_documents.f8606.page_2.field_9",
    type="money",
    mode="calculated",
    provides="roth_ira_distributions_after_homebuyer_expenses",
)
def f8606_roth_ira_distributions_after_homebuyer_expenses(context):
    src = embedded("Subtract line 20 from line 19. If zero or less, enter -0-")
    line_19 = field(context, "federal.source_documents.f8606.page_2.field_7", type="money")
    if line_19 is None or line_19 <= dollars(0):
        return no_value(evidence=[src])
    line_20 = field(context, "federal.source_documents.f8606.page_2.field_8", type="money", blank="zero")
    return value(max(dollars(0), line_19 - line_20), evidence=[src])

@field_rule(
    target="federal.source_documents.f8606.page_2.field_10",
    type="money",
    mode="calculated",
    provides="basis_in_roth_ira_contributions",
)
def f8606_basis_in_roth_ira_contributions(context):
    line_21 = field(
        context,
        "federal.source_documents.f8606.page_2.field_9",
        type="money",
        blank="zero",
    )
    stop_ev = embedded(
        "Enter your basis in Roth IRA contributions. See instructions. If line 21 is zero, stop here"
    )
    if line_21 == dollars(0):
        return no_value(evidence=[stop_ev])

    line_22_inst = instruction(
        "federal.source_documents.i8606.section_0034",
        "Figure the amount to enter on line 22 as follows.",
    )
    ws_inst = instruction(
        "federal.source_documents.i8606.section_0039",
        "Basis in Regular Roth IRA Contributions Worksheet—Line 22",
    )

    took_prior_dist = fact(
        context,
        "taxpayer.took_roth_ira_distribution_before_2025",
        type="boolean",
        label="Did you take a Roth IRA distribution before 2025?",
    )

    if took_prior_dist:
        prior_dist_year = fact(
            context,
            "taxpayer.most_recent_prior_roth_ira_distribution_year",
            type="whole_number",
            label="Most recent year prior to 2025 you reported distributions on Form 8606",
        )
        t1_ref = lookup(
            context,
            "federal.form8606.table_1_line_2_above",
            keys=[prior_dist_year],
            type="text",
            column="source_line",
        )
        t2_ref = lookup(
            context,
            "federal.form8606.table_2_line_3_above",
            keys=[prior_dist_year],
            type="text",
            column="source_line",
        )

        if t1_ref is None or t2_ref is None:
            return no_value(evidence=[line_22_inst, ws_inst])

        ws_line_2 = record(
            context,
            "taxpayer.roth_ira_basis_in_prior_year",
            type="money",
            label="Basis in Roth IRA contributions reported on Form 8606 for the prior year",
        )
        ws_line_3 = record(
            context,
            "taxpayer.roth_ira_distributions_in_prior_year",
            type="money",
            label="Roth IRA distributions reported on Form 8606 for the prior year",
        )
        ws_line_2_val = dollars(0) if ws_line_2 is None else ws_line_2
        ws_line_3_val = dollars(0) if ws_line_3 is None else ws_line_3
        ws_line_4 = max(dollars(0), ws_line_2_val - ws_line_3_val)

        ws_line_5 = record(
            context,
            "taxpayer.regular_roth_ira_contributions_after_prior_dist_year",
            type="money",
            label="Total of all regular contributions to Roth IRAs after the prior distribution year",
        )
        ws_line_5_val = dollars(0) if ws_line_5 is None else ws_line_5
        base_basis = ws_line_4 + ws_line_5_val
    else:
        reg_contribs = record(
            context,
            "taxpayer.total_roth_ira_contributions_1998_to_2025",
            type="money",
            label="Total regular contributions to Roth IRAs for 1998 through 2025",
        )
        base_basis = dollars(0) if reg_contribs is None else reg_contribs

    desig_roth = record(
        context,
        "taxpayer.designated_roth_account_rollover_basis",
        type="money",
        label="Investment in contract rolled in from a designated Roth account",
    )
    mil_sgli = record(
        context,
        "taxpayer.military_gratuity_sgli_rollover_to_roth_ira",
        type="money",
        label="Military gratuity or SGLI payment rolled over to a Roth IRA",
    )
    prior_ws_25c = record(
        context,
        "taxpayer.prior_line_25c_worksheet_line_5_amount",
        type="money",
        label="Amount from line 5 of prior Line 25c Worksheet",
    )

    desig_val = dollars(0) if desig_roth is None else desig_roth
    mil_val = dollars(0) if mil_sgli is None else mil_sgli
    prior_ws_val = dollars(0) if prior_ws_25c is None else prior_ws_25c

    roth_divorce_adj = fact(
        context,
        "roth_ira_regular_contributions_divorce_basis_adjustment",
        type="money",
        label="Net basis in regular Roth IRA contributions received (+) or transferred (-) incident to divorce",
    ) or dollars(0)

    total_line_22 = max(dollars(0), base_basis + desig_val + mil_val + prior_ws_val + roth_divorce_adj)
    return value(total_line_22, evidence=[stop_ev, line_22_inst, ws_inst])

@field_rule(
    target="federal.source_documents.f8606.page_2.field_11",
    type="money",
    mode="calculated",
    provides="roth_ira_distributions_in_excess_of_contribution_basis",
)
def f8606_roth_ira_distributions_in_excess_of_contribution_basis(context):
    src1 = embedded(
        "Subtract line 22 from line 21. If zero or less, enter -0- and skip lines 24 and 25. If more than zero, you"
    )
    src2 = embedded("may be subject to an additional tax. See instructions")
    line_21 = field(context, "federal.source_documents.f8606.page_2.field_9", type="money")
    if line_21 is None or line_21 <= dollars(0):
        return no_value(evidence=[src1, src2])
    line_22 = field(context, "federal.source_documents.f8606.page_2.field_10", type="money", blank="zero")
    res = max(dollars(0), line_21 - line_22)
    return value(res, evidence=[src1, src2])

@field_rule(
    target="federal.source_documents.f8606.page_2.field_12",
    type="money",
    mode="calculated",
    provides="basis_in_roth_ira_conversions",
)
def f8606_basis_in_roth_ira_conversions(context):
    line_23 = field(
        context,
        "federal.source_documents.f8606.page_2.field_11",
        type="money",
        blank="zero",
    )
    skip_ev = embedded(
        "Subtract line 22 from line 21. If zero or less, enter -0- and skip lines 24 and 25. If more than zero, you"
    )
    label_a = embedded(
        "Enter your basis in conversions from traditional IRAs and rollovers from qualified retirement plans to a"
    )
    label_b = embedded("Roth IRA. See instructions")
    if line_23 <= dollars(0):
        return no_value(evidence=[skip_ev, label_a, label_b])

    figure_ev = instruction(
        "federal.source_documents.i8606.section_0034",
        "Figure the amount to enter on line 24 as follows.",
    )
    chart_ev = instruction(
        "federal.source_documents.i8606.section_0034",
        "see the Basis in Roth IRA Conversions and Rollovers From Qualified Retirement Plans to Roth IRAs chart to figure the amount to enter on line 24.",
    )
    no_dist_ev = instruction(
        "federal.source_documents.i8606.section_0034",
        "If you didn’t take such a distribution before 2025, enter on line 24 the total of all your conversions to Roth IRAs.",
    )
    then_ev = instruction(
        "federal.source_documents.i8606.section_0041",
        "THEN enter on Form 8606, line 24 . . .",
    )
    plus_ev = instruction(
        "federal.source_documents.i8606.section_0041",
        "PLUS the sum of the amounts on . . .",
    )

    year_choice = choice(
        context,
        "most_recent_roth_excess_distribution_year",
        label="Most recent year before 2025 with a Roth IRA distribution in excess of your basis in contributions",
        description="The most recent year prior to 2025 in which you took a Roth IRA distribution (excluding rollovers, recharacterizations, and returned contributions) in excess of your basis in regular Roth IRA contributions. Choose 'None' if you never had such a distribution.",
        options={
            "1998": "1998",
            "1999": "1999",
            "2000": "2000",
            "2001": "2001",
            "2002": "2002",
            "2003": "2003",
            "2004": "2004",
            "2005": "2005",
            "2006": "2006",
            "2007": "2007",
            "2008": "2008",
            "2009": "2009",
            "2010": "2010",
            "2011": "2011",
            "2012": "2012",
            "2013": "2013",
            "2014": "2014",
            "2015": "2015",
            "2016": "2016",
            "2017": "2017",
            "2018": "2018",
            "2019": "2019",
            "2020": "2020",
            "2021": "2021",
            "2022": "2022",
            "2023": "2023",
            "2024": "2024",
            "none": "None",
        },
    )
    if year_choice is None:
        return no_value(evidence=[label_a, label_b, figure_ev, chart_ev])

    entry_instruction = lookup(
        context,
        "federal.form8606.basis_in_roth_conversions_chart",
        keys=[year_choice],
        type="text",
        column="enter_amount_instruction",
    )
    plus_instruction = lookup(
        context,
        "federal.form8606.basis_in_roth_conversions_chart",
        keys=[year_choice],
        type="text",
        column="plus_sum_instruction",
    )
    if entry_instruction is None and plus_instruction is None:
        return no_value(evidence=[label_a, label_b, figure_ev, chart_ev, then_ev, plus_ev])

    line_16 = field(
        context,
        "federal.source_documents.f8606.page_2.field_4",
        type="money",
        blank="zero",
    )

    prior_amounts = fact(
        context,
        "prior_roth_conversion_and_rollover_basis_amounts",
        type="money",
        label="Prior-year Roth conversion and rollover amounts named by the line 24 chart",
        description="From your prior-year Forms 8606 and tax returns, the sum of the amounts the Form 8606 line 24 chart lists after the year you selected (for example line 14c of 1998-2000 Forms 8606, line 16 of 2001-2024 Forms 8606, line 21 of your 2010 Form 8606 excluding in-plan Roth rollovers, and qualified plan rollovers to Roth IRAs reported on your returns), adjusted for any basis transferred incident to divorce. Do not include 2025 Form 8606 line 16.",
    )
    if prior_amounts is None:
        prior_amounts = dollars(0)

    rollover_2025_qp = fact(
        context,
        "qualified_retirement_plan_rollover_to_roth_ira_2025",
        type="money",
        label="2025 rollovers from qualified retirement plans to a Roth IRA (Form 1040/1040-SR line 5a, excluding designated Roth account rollovers included on line 22)",
    ) or dollars(0)

    if year_choice == "none":
        total = prior_amounts + line_16 + rollover_2025_qp
        return value(
            total,
            evidence=[label_a, label_b, figure_ev, no_dist_ev, chart_ev, then_ev, plus_ev],
        )

    excess = fact(
        context,
        "prior_year_roth_conversion_basis_excess_from_chart",
        type="money",
        label="Excess amount from your prior Form 8606 named by the line 24 chart",
        description="For the year you selected, the excess, if any, the Form 8606 line 24 chart directs (for example, your Form 8606 line 24 over line 23 of that form for 2004-2024), from that prior-year Form 8606.",
    )
    if excess is None:
        excess = dollars(0)

    total = excess + prior_amounts + line_16 + rollover_2025_qp
    return value(
        total,
        evidence=[label_a, label_b, figure_ev, chart_ev, then_ev, plus_ev],
    )

@field_rule(
    target="federal.source_documents.f8606.page_2.field_13",
    type="money",
    mode="calculated",
    provides="roth_ira_distributions_in_excess_of_conversion_and_contribution_basis",
)
def f8606_line_25a_roth_excess_over_conversion_basis(context):
    line_23 = field(
        context,
        "federal.source_documents.f8606.page_2.field_11",
        type="money",
        blank="zero",
    )
    line_24 = field(
        context,
        "federal.source_documents.f8606.page_2.field_12",
        type="money",
        blank="zero",
    )
    skip_ev = embedded(
        "Subtract line 22 from line 21. If zero or less, enter -0- and skip lines 24 and 25. If more than zero, you"
    )
    src = embedded(
        "Subtract line 24 from line 23. If zero or less, enter -0- and skip lines 25b and 25c"
    )
    if line_23 <= dollars(0):
        return no_value(evidence=[skip_ev, src])
    return value(max(dollars(0), line_23 - line_24), evidence=[src])


@field_rule(
    target="federal.source_documents.f8606.page_2.field_14",
    type="money",
    mode="user_entry",
)
def f8606_line_25b_roth_ira_disaster_distributions(context):
    line_25a = field(
        context,
        "federal.source_documents.f8606.page_2.field_13",
        type="money",
        blank="zero",
    )
    skip_ev = embedded(
        "Subtract line 24 from line 23. If zero or less, enter -0- and skip lines 25b and 25c"
    )
    label_ev = embedded(
        "Enter the amount on line 25a attributable to qualified disaster distributions, if any, from 2025 Form(s)"
    )
    if line_25a <= dollars(0):
        return no_value(evidence=[skip_ev, label_ev])
    res = fact(
        context,
        "roth_ira_disaster_distributions",
        type="money",
        label="Roth IRA amount on line 25a attributable to qualified disaster distributions",
        description="Enter the amount on line 25a attributable to qualified disaster distributions, if any, from 2025 Form(s) 8915-F. Enter 0 if you had no qualified disaster distributions from a Roth IRA in 2025.",
    )
    return value(
        res,
        evidence=[
            label_ev,
            instruction(
                "federal.source_documents.i8606.section_0034",
                "If you have no qualified disaster distributions in 2025 from a Roth IRA, enter -0- on line 25b.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f8606.page_2.field_15",
    type="money",
    mode="calculated",
    provides="taxable_amount_roth_ira_distributions",
)
def f8606_line_25c_taxable_amount_roth_ira_distributions(context):
    line_25a = field(
        context,
        "federal.source_documents.f8606.page_2.field_13",
        type="money",
        blank="zero",
    )
    line_25b = field(
        context,
        "federal.source_documents.f8606.page_2.field_14",
        type="money",
        blank="zero",
    )
    skip_ev = embedded(
        "Subtract line 24 from line 23. If zero or less, enter -0- and skip lines 25b and 25c"
    )
    form_a = embedded(
        "Taxable amount. Subtract line 25b from line 25a. Reduce that amount by certain 2025 retirement"
    )
    form_b = embedded(
        "plan distribution repayments (other than those reported on Form 8915-F) that are treated as rollovers."
    )
    if line_25a <= dollars(0):
        return no_value(evidence=[skip_ev, form_a])

    net = max(dollars(0), line_25a - line_25b)

    repaid = fact(
        context,
        "taxpayer.roth_repaid_special_distributions_within_3_years",
        type="boolean",
        label="Did you repay Roth IRA birth/adoption, emergency, domestic abuse, or terminal illness distributions within 3 years?",
        description="Did you repay, within the 3-year repayment period, qualified birth or adoption distributions, emergency personal expense distributions, domestic abuse distributions, or terminal illness distributions that you reported on 2025 Form 8606, line 19 (Roth IRA distributions)?",
    )
    no_ev = instruction(
        "federal.source_documents.i8606.section_0035",
        "Enter on 2025 Form 8606, line 25c, the amount on 2025",
    )
    if not repaid:
        return value(net, evidence=[form_a, form_b, no_ev])

    ws_1 = instruction(
        "federal.source_documents.i8606.section_0035",
        "1. Enter the amount from 2025 Form 8606, line 19",
    )
    ws_2 = instruction(
        "federal.source_documents.i8606.section_0035",
        "2. Subtract the amount on 2025 Form 8606, line 25b, from the amount on 2025 Form 8606,",
    )
    ws_3 = instruction(
        "federal.source_documents.i8606.section_0035",
        "3. Enter the total qualified birth or adoption distribution, emergency personal expense",
    )
    ws_4 = instruction(
        "federal.source_documents.i8606.section_0035",
        "4. Subtract line 3 from line 2. If the result is zero or less than zero, enter -0-.",
    )
    repayments = record(
        context,
        "taxpayer.roth_qualified_special_distribution_repayments_made",
        type="money",
        label="Roth IRA birth/adoption, emergency, domestic abuse, and terminal illness distribution repayments",
        description="Total repayments you made, within the 3-year repayment period, of qualified birth or adoption, emergency personal expense, domestic abuse, and terminal illness distributions from Roth IRAs reported on 2025 Form 8606, line 19.",
    )
    line_3 = dollars(0) if repayments is None else repayments
    line_2 = line_25a - line_25b
    line_4 = max(dollars(0), line_2 - line_3)
    return value(line_4, evidence=[form_a, form_b, ws_1, ws_2, ws_3, ws_4])

@field_rule(
    target="federal.source_documents.f8606.page_2.field_16",
    type="text",
    mode="user_entry",
)
def f8606_preparer_name(context):
    res = fact(
        context,
        "preparer_name",
        type="text",
        label="Print/Type preparer’s name",
    )
    return value(res, evidence=[embedded("Print/Type preparer’s name")])


@field_rule(
    target="federal.source_documents.f8606.page_2.field_17",
    type="boolean",
    mode="user_entry",
)
def f8606_preparer_is_self_employed(context):
    res = fact(
        context,
        "preparer_is_self_employed",
        type="boolean",
        label="Check if self-employed",
    )
    return value(
        res,
        evidence=[
            embedded("Check if"),
            embedded("self-employed"),
        ],
    )


@field_rule(
    target="federal.source_documents.f8606.page_2.field_18",
    type="text",
    mode="user_entry",
)
def f8606_preparer_ptin(context):
    res = fact(
        context,
        "preparer_ptin",
        type="text",
        label="PTIN",
    )
    return value(res, evidence=[embedded("PTIN")])


@field_rule(
    target="federal.source_documents.f8606.page_2.field_19",
    type="text",
    mode="user_entry",
)
def f8606_preparer_firm_name(context):
    res = fact(
        context,
        "preparer_firm_name",
        type="text",
        label="Firm’s name",
    )
    return value(res, evidence=[embedded("Firm’s name")])


@field_rule(
    target="federal.source_documents.f8606.page_2.field_20",
    type="text",
    mode="user_entry",
)
def f8606_preparer_firm_ein(context):
    res = fact(
        context,
        "preparer_firm_ein",
        type="text",
        label="Firm’s EIN",
    )
    return value(res, evidence=[embedded("Firm’s EIN")])

@field_rule(
    target="federal.source_documents.f8606.page_2.field_21",
    type="text",
    mode="user_entry",
)
def f8606_preparer_firm_address(context):
    res = fact(
        context,
        "preparer_firm_address",
        type="text",
        label="Firm’s address",
    )
    return value(res, evidence=[embedded("Firm’s address")])


@field_rule(
    target="federal.source_documents.f8606.page_2.field_22",
    type="text",
    mode="user_entry",
)
def f8606_preparer_phone(context):
    res = fact(
        context,
        "preparer_phone",
        type="text",
        label="Phone no.",
    )
    return value(res, evidence=[embedded("Phone no.")])
