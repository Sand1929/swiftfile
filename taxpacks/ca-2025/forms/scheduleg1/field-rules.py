@field_rule(
    target="ca.source_documents.2025_540_g_1.page_1.field_1",
    type="text",
    mode="user_entry",
)
def taxpayer_name(context):
    name = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name(s) as shown on tax return",
    )
    return value(name, evidence=[embedded("Name(s) as shown on tax return")])


@field_rule(
    target="ca.source_documents.2025_540_g_1.page_1.field_2",
    type="text",
    mode="user_entry",
)
def taxpayer_tin(context):
    tin = fact(
        context,
        "taxpayer_tin",
        type="text",
        label="SSN, ITIN, or FEIN",
    )
    return value(tin, evidence=[embedded("SSN, ITIN, or FEIN")])


@field_rule(
    target="ca.source_documents.2025_540_g_1.page_1.field_3",
    type="choice",
    mode="choice",
)
def distribution_entire_balance_yes(context):
    selected = choice(
        context,
        "distribution_of_entire_balance",
        label="Distribution of participant's entire balance from all employer qualified plans of one kind",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "yes":
        return value("yes", evidence=[embedded("Yes")])
    return no_value(evidence=[embedded("Yes")])


@field_rule(
    target="ca.source_documents.2025_540_g_1.page_1.field_4",
    type="choice",
    mode="choice",
)
def distribution_entire_balance_no(context):
    selected = choice(
        context,
        "distribution_of_entire_balance",
        label="Distribution of participant's entire balance from all employer qualified plans of one kind",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "no":
        return value("no", evidence=[embedded("No")])
    return no_value(evidence=[embedded("No")])

@field_rule(
    target="ca.source_documents.2025_540_g_1.page_1.field_5",
    type="choice",
    mode="choice",
)
def rolled_over_distribution_yes(context):
    selected = choice(
        context,
        "rolled_over_any_distribution",
        label="Did you roll over any part of the distribution?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "yes":
        return value("yes", evidence=[embedded("Yes")])
    return no_value(evidence=[embedded("Yes")])


@field_rule(
    target="ca.source_documents.2025_540_g_1.page_1.field_6",
    type="choice",
    mode="choice",
)
def rolled_over_distribution_no(context):
    selected = choice(
        context,
        "rolled_over_any_distribution",
        label="Did you roll over any part of the distribution?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "no":
        return value("no", evidence=[embedded("No")])
    return no_value(evidence=[embedded("No")])


@field_rule(
    target="ca.source_documents.2025_540_g_1.page_1.field_7",
    type="choice",
    mode="choice",
)
def beneficiary_of_participant_born_before_1936_yes(context):
    selected = choice(
        context,
        "beneficiary_of_participant_born_before_1936",
        label="Was this distribution paid to you as a beneficiary of a plan participant who was born before January 2, 1936?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "yes":
        return value("yes", evidence=[embedded("Yes")])
    return no_value(evidence=[embedded("Yes")])


@field_rule(
    target="ca.source_documents.2025_540_g_1.page_1.field_8",
    type="choice",
    mode="choice",
)
def beneficiary_of_participant_born_before_1936_no(context):
    selected = choice(
        context,
        "beneficiary_of_participant_born_before_1936",
        label="Was this distribution paid to you as a beneficiary of a plan participant who was born before January 2, 1936?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "no":
        return value("no", evidence=[embedded("No")])
    return no_value(evidence=[embedded("No")])

@field_rule(
    target="ca.source_documents.2025_540_g_1.page_1.field_9",
    type="choice",
    mode="choice",
)
def participant_qualifying_conditions_met_yes(context):
    selected = choice(
        context,
        "participant_qualifying_conditions_met",
        label="Were you (a) a plan participant who received this distribution, (b) born before January 2, 1936, and (c) a participant in the plan for at least 5 years before the year of distribution?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "yes":
        return value("yes", evidence=[embedded("Yes")])
    return no_value(evidence=[embedded("Yes")])


@field_rule(
    target="ca.source_documents.2025_540_g_1.page_1.field_10",
    type="choice",
    mode="choice",
)
def participant_qualifying_conditions_met_no(context):
    selected = choice(
        context,
        "participant_qualifying_conditions_met",
        label="Were you (a) a plan participant who received this distribution, (b) born before January 2, 1936, and (c) a participant in the plan for at least 5 years before the year of distribution?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "no":
        return value("no", evidence=[embedded("No")])
    return no_value(evidence=[embedded("No")])


@field_rule(
    target="ca.source_documents.2025_540_g_1.page_1.field_11",
    type="choice",
    mode="choice",
)
def prior_use_schedule_g1_yes(context):
    selected = choice(
        context,
        "prior_use_schedule_g1",
        label="Did you use Schedule G-1 in a prior year for any distribution received after 1986 for the same plan participant?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "yes":
        return value("yes", evidence=[embedded("Yes")])
    return no_value(evidence=[embedded("Yes")])


@field_rule(
    target="ca.source_documents.2025_540_g_1.page_1.field_12",
    type="choice",
    mode="choice",
)
def prior_use_schedule_g1_no(context):
    selected = choice(
        context,
        "prior_use_schedule_g1",
        label="Did you use Schedule G-1 in a prior year for any distribution received after 1986 for the same plan participant?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "no":
        return value("no", evidence=[embedded("No")])
    return no_value(evidence=[embedded("No")])

@field_rule(
    target="ca.source_documents.2025_540_g_1.page_1.field_13",
    type="money",
    mode="calculated",
    provides="capital_gain_1099r",
)
def part_ii_capital_gain_line_6(context):
    line_1_yes = field(
        context,
        "ca.source_documents.2025_540_g_1.page_1.field_3",
        type="choice",
    )
    line_2_no = field(
        context,
        "ca.source_documents.2025_540_g_1.page_1.field_6",
        type="choice",
    )
    line_3_yes = field(
        context,
        "ca.source_documents.2025_540_g_1.page_1.field_7",
        type="choice",
    )
    line_4_yes = field(
        context,
        "ca.source_documents.2025_540_g_1.page_1.field_9",
        type="choice",
    )
    line_5_no = field(
        context,
        "ca.source_documents.2025_540_g_1.page_1.field_12",
        type="choice",
    )

    part_i_heading = embedded(
        "Part I\nComplete this part to see if you can use Schedule G-1."
    )
    part_i_q3_q4 = embedded(
        "If you answered “No” to both questions 3 and 4, do not use this form."
    )
    line_6_label = embedded(
        "6 Capital gain from federal Form 1099-R, box 3. If you are taking the death benefit exclusion, see instructions"
    )
    part_ii_line_6_zero = instruction(
        "ca.source_documents.2025_540_g_1_instructions.section_0013",
        "Line 6 – Enter zero (-0-) and go to Part III if your distribution does not include capital gain, or if you are not making the\n5.5% capital gain election.",
    )
    part_ii_line_6_no_exclusion = instruction(
        "ca.source_documents.2025_540_g_1_instructions.section_0013",
        "If you make the 5.5% capital gain election but do not take a death beneﬁt exclusion, enter on line 6 the entire capital\ngain amount from federal Form 1099-R, box 3.",
    )
    part_ii_line_6_with_exclusion = instruction(
        "ca.source_documents.2025_540_g_1_instructions.section_0013",
        "If you make the 5.5% capital gain election and you are taking the death beneﬁt exclusion, ﬁgure the amount to enter\nusing the Death Beneﬁt Worksheet below.",
    )
    nua_capital_gain_rule = instruction(
        "ca.source_documents.2025_540_g_1_instructions.section_0010",
        "If there is an amount in federal\nForm 1099-R, box 6 NUA, part of it may also qualify for capital gain treatment. See the NUA Worksheet in the\ninstructions for federal Form 4972, to ﬁgure the capital gain part of NUA.",
    )
    worksheet_line_1 = instruction(
        "ca.source_documents.2025_540_g_1_instructions.section_0014",
        "1. Enter the capital gain amount from federal Form 1099-R, box 3. If you elected to include NUA in taxable income,\nenter the amount from line G of the NUA Worksheet in federal Form 4972 instructions.",
    )
    worksheet_line_2 = instruction(
        "ca.source_documents.2025_540_g_1_instructions.section_0014",
        "2. Enter the taxable amount from federal Form 1099-R, box 2a. If you elected to include NUA in taxable income, add\nthe amount from federal Form 1099-R, box 6, to the amount from federal Form 1099-R, box 2a, and enter the total\nhere.",
    )
    worksheet_line_3 = instruction(
        "ca.source_documents.2025_540_g_1_instructions.section_0014",
        "3. Divide line A by line B and enter the result as a decimal.",
    )
    worksheet_line_4 = instruction(
        "ca.source_documents.2025_540_g_1_instructions.section_0014",
        "4. Enter your share of the death beneﬁt exclusion*.",
    )
    worksheet_line_5 = instruction(
        "ca.source_documents.2025_540_g_1_instructions.section_0014",
        "5. Multiply line D by line C.",
    )
    worksheet_line_6 = instruction(
        "ca.source_documents.2025_540_g_1_instructions.section_0014",
        "6. Subtract line E from line A. Enter the result here and on Schedule G-1, line 6.",
    )
    worksheet_footnote = instruction(
        "ca.source_documents.2025_540_g_1_instructions.section_0014",
        "*The $5,000 death beneﬁt exclusion for employer-provided death beneﬁts applies only for decedents who died before\nAugust 21, 1996. If there are multiple recipients of the distribution, allocate the $5,000 maximum death beneﬁt\nexclusion among the recipients in the same proportion that they share the distribution.",
    )

    if (
        line_1_yes != "yes"
        or line_2_no != "no"
        or (line_3_yes != "yes" and line_4_yes != "yes")
        or line_5_no != "no"
    ):
        return no_value(evidence=[part_i_heading, part_i_q3_q4])

    elect_part_ii = election(
        context,
        "elect_part_ii_capital_gain",
        label="Elect 5.5% capital gain method (Part II)?",
        description="Choose the 5.5% capital gain election on Schedule G-1, Part II for the capital gain portion of a lump-sum distribution.",
    )

    line_a = None
    nua_included = False
    if elect_part_ii:
        nua_included = fact(
            context,
            "nua_included_in_taxable_income",
            type="boolean",
            label="Included NUA in taxable income?",
            description="Did you elect to include net unrealized appreciation (NUA) in employer's securities (federal Form 1099-R, box 6) in taxable income?",
        )
        if nua_included:
            line_a = fact(
                context,
                "federal_form_4972_nua_worksheet_line_g",
                type="money",
                label="Capital gain part of NUA (federal Form 4972 instructions, NUA Worksheet, line G)",
                description="Amount from line G of the NUA Worksheet in the instructions for federal Form 4972.",
            )
        else:
            line_a = fact(
                context,
                "form_1099r_box_3_capital_gain",
                type="money",
                label="Capital gain (federal Form 1099-R, box 3)",
                description="Capital gain amount shown in box 3 of federal Form 1099-R.",
            )

    if not elect_part_ii or line_a is None:
        elect_part_iii = election(
            context,
            "elect_part_iii_ten_year_averaging",
            label="Elect 10-year averaging method (Part III)?",
            description="Choose the 10-year averaging method on Schedule G-1, Part III.",
        )
        if elect_part_iii:
            return value(dollars(0), evidence=[part_ii_line_6_zero])
        return no_value(evidence=[part_ii_line_6_zero])

    taking_exclusion = False
    if line_3_yes == "yes":
        taking_exclusion = fact(
            context,
            "taking_death_benefit_exclusion",
            type="boolean",
            label="Taking the death benefit exclusion?",
            description="Are you taking the death benefit exclusion as a beneficiary of a plan participant who died before August 21, 1996?",
        )

    if not taking_exclusion:
        if nua_included:
            return value(
                line_a,
                evidence=[
                    line_6_label,
                    part_ii_line_6_no_exclusion,
                    nua_capital_gain_rule,
                    worksheet_line_1,
                ],
            )
        return value(
            line_a,
            evidence=[line_6_label, part_ii_line_6_no_exclusion],
        )

    box_2a = fact(
        context,
        "form_1099r_box_2a_taxable_amount",
        type="money",
        label="Taxable amount (federal Form 1099-R, box 2a)",
        description="Taxable amount shown in box 2a of federal Form 1099-R.",
    )
    if nua_included:
        box_6 = fact(
            context,
            "form_1099r_box_6_nua",
            type="money",
            label="Net unrealized appreciation (NUA) (federal Form 1099-R, box 6)",
            description="Net unrealized appreciation (NUA) in employer's securities shown in box 6 of federal Form 1099-R.",
        )
        if box_2a is None and box_6 is None:
            return no_value(
                evidence=[part_ii_line_6_with_exclusion, worksheet_line_2]
            )
        line_b = (box_2a if box_2a is not None else dollars(0)) + (
            box_6 if box_6 is not None else dollars(0)
        )
    else:
        if box_2a is None:
            return no_value(
                evidence=[part_ii_line_6_with_exclusion, worksheet_line_2]
            )
        line_b = box_2a

    if line_b <= dollars(0):
        return value(
            dollars(0),
            evidence=[
                part_ii_line_6_with_exclusion,
                worksheet_line_1,
                worksheet_line_2,
                worksheet_line_3,
                worksheet_line_6,
            ],
        )

    exclusion_share = fact(
        context,
        "death_benefit_exclusion_share",
        type="money",
        label="Share of death benefit exclusion",
        description="Your share of the up to $5,000 employer-provided death benefit exclusion for a plan participant who died before August 21, 1996.",
    )
    if exclusion_share is None:
        return no_value(
            evidence=[part_ii_line_6_with_exclusion, worksheet_line_4]
        )

    capped_share = min(dollars(5000), max(dollars(0), exclusion_share))
    line_c = line_a / line_b
    line_e = capped_share * line_c
    result = max(dollars(0), round_dollars(line_a - line_e))
    return value(
        result,
        evidence=[
            line_6_label,
            part_ii_line_6_with_exclusion,
            worksheet_line_1,
            worksheet_line_2,
            worksheet_line_3,
            worksheet_line_4,
            worksheet_line_5,
            worksheet_line_6,
            worksheet_footnote,
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540_g_1.page_1.field_14",
    type="money",
    mode="calculated",
    provides="capital_gain_tax_elected",
)
def part_ii_capital_gain_tax_line_7(context):
    line_6 = field(
        context,
        "ca.source_documents.2025_540_g_1.page_1.field_13",
        type="money",
    )
    line_7_text = embedded(
        "7 Multiply line 6 by 5.5% (.055) and enter here. If you elect to use Part III, go to line 8. Otherwise, enter the\namount from line 7 on Form 540, line 34; Form 540NR, line 41; or Form 541, line 21b"
    )
    line_6_zero_rule = instruction(
        "ca.source_documents.2025_540_g_1_instructions.section_0013",
        "Line 6 – Enter zero (-0-) and go to Part III if your distribution does not include capital gain, or if you are not making the\n5.5% capital gain election.",
    )
    if line_6 is None:
        return no_value(evidence=[line_7_text])
    is_nr_dist = fact(
        context,
        "ca_nonresident_when_distribution_received",
        type="boolean",
        label="Were you a California nonresident when you received the lump-sum retirement distribution?",
    )
    if is_nr_dist:
        return no_value(evidence=[line_7_text])
    elect_part_ii = election(
        context,
        "elect_part_ii_capital_gain",
        label="Elect 5.5% capital gain method (Part II)?",
        description="Choose the 5.5% capital gain election on Schedule G-1, Part II for the capital gain portion of a lump-sum distribution.",
    )
    if not elect_part_ii:
        return no_value(evidence=[line_6_zero_rule, line_7_text])
    return value(round_dollars(line_6 * 0.055), evidence=[line_7_text])


@field_rule(
    target="ca.source_documents.2025_540_g_1.page_1.field_15",
    type="money",
    mode="calculated",
    provides="taxable_distribution_amount",
)
def part_iii_taxable_distribution_amount_line_8(context):
    line_1_yes = field(
        context,
        "ca.source_documents.2025_540_g_1.page_1.field_3",
        type="choice",
    )
    line_2_no = field(
        context,
        "ca.source_documents.2025_540_g_1.page_1.field_6",
        type="choice",
    )
    line_3_yes = field(
        context,
        "ca.source_documents.2025_540_g_1.page_1.field_7",
        type="choice",
    )
    line_4_yes = field(
        context,
        "ca.source_documents.2025_540_g_1.page_1.field_9",
        type="choice",
    )
    line_5_no = field(
        context,
        "ca.source_documents.2025_540_g_1.page_1.field_12",
        type="choice",
    )

    part_i_heading = embedded(
        "Part I\nComplete this part to see if you can use Schedule G-1."
    )
    part_i_q3_q4 = embedded(
        "If you answered “No” to both questions 3 and 4, do not use this form."
    )
    part_iii_heading = embedded(
        "Part III Complete this part to choose the 10-year averaging method. See instructions."
    )
    line_8_label = embedded(
        "8 If you completed Part II, enter the amount from federal Form 1099-R, box 2a minus box 3.\nIf you did not complete Part II, enter the amount from federal Form 1099-R, box 2a. See instructions"
    )
    part_iii_with_part_ii = instruction(
        "ca.source_documents.2025_540_g_1_instructions.section_0015",
        "If you made the 5.5% capital gain election (Part II), enter only the ordinary income from federal Form 1099‑R on this\nline. To ﬁgure this amount, subtract federal Form 1099-R, box 3, from federal Form 1099-R, box 2a. Enter the result\non line 8. If you included NUA capital gain in the 5.5% capital gain election, then add the amount from line F of the\nNUA Worksheet in federal Form 4972 instructions to the ordinary income amount computed in this paragraph.",
    )
    part_iii_no_part_ii_no_nua = instruction(
        "ca.source_documents.2025_540_g_1_instructions.section_0015",
        "If you did not make the 5.5% capital gain election and did not elect to include NUA in taxable income, enter the\namount from federal Form 1099-R, box 2a.",
    )
    part_iii_no_part_ii_with_nua = instruction(
        "ca.source_documents.2025_540_g_1_instructions.section_0015",
        "If you did not make the 5.5% capital gain election but did elect to include NUA in your taxable income, add the amount\nfrom federal Form 1099-R, box 2a, to the amount from federal Form 1099‑R, box 6. Enter the total on line 8.",
    )
    multi_table_intro = instruction(
        "ca.source_documents.2025_540_g_1_instructions.section_0017",
        "Use this table to determine the amount to enter on Schedule G-1, line 8.",
    )
    multi_no_part_ii_no_nua = instruction(
        "ca.source_documents.2025_540_g_1_instructions.section_0017",
        "Divide box 2a by the percentage in box 9a.",
    )
    multi_no_part_ii_with_nua = instruction(
        "ca.source_documents.2025_540_g_1_instructions.section_0017",
        "Add box 2a and box 6. Divide the result by the percentage in box\n9a.",
    )
    multi_with_part_ii_no_nua = instruction(
        "ca.source_documents.2025_540_g_1_instructions.section_0017",
        "Subtract box 3 from box 2a. Divide the result by the percentage in\nbox 9a.",
    )
    multi_with_part_ii_with_nua = instruction(
        "ca.source_documents.2025_540_g_1_instructions.section_0017",
        "Subtract box 3 from box 2a. Add to line F of the NUA Worksheet\nin federal Form 4972 instructions. Then divide the result by the\npercentage of distribution shown in box 9a.",
    )

    if (
        line_1_yes != "yes"
        or line_2_no != "no"
        or (line_3_yes != "yes" and line_4_yes != "yes")
        or line_5_no != "no"
    ):
        return no_value(evidence=[part_i_heading, part_i_q3_q4])

    elect_part_iii = election(
        context,
        "elect_part_iii_ten_year_averaging",
        label="Elect 10-year averaging method (Part III)?",
        description="Choose the 10-year averaging method on Schedule G-1, Part III.",
    )
    if not elect_part_iii:
        return no_value(evidence=[part_iii_heading])

    elect_part_ii = election(
        context,
        "elect_part_ii_capital_gain",
        label="Elect 5.5% capital gain method (Part II)?",
        description="Choose the 5.5% capital gain election on Schedule G-1, Part II for the capital gain portion of a lump-sum distribution.",
    )

    box_2a = fact(
        context,
        "form_1099r_box_2a_taxable_amount",
        type="money",
        label="Taxable amount (federal Form 1099-R, box 2a)",
        description="Taxable amount shown in box 2a of federal Form 1099-R.",
    )
    if box_2a is None:
        return no_value(evidence=[line_8_label])

    nua_included = fact(
        context,
        "nua_included_in_taxable_income",
        type="boolean",
        label="Included NUA in taxable income?",
        description="Did you elect to include net unrealized appreciation (NUA) in employer's securities (federal Form 1099-R, box 6) in taxable income?",
    )

    if elect_part_ii:
        box_3 = fact(
            context,
            "form_1099r_box_3_capital_gain",
            type="money",
            label="Capital gain (federal Form 1099-R, box 3)",
            description="Capital gain amount shown in box 3 of federal Form 1099-R.",
        )
        box_3_amount = box_3 if box_3 is not None else dollars(0)
        if nua_included:
            nua_line_f = fact(
                context,
                "federal_form_4972_nua_worksheet_line_f",
                type="money",
                label="Ordinary income part of NUA (federal Form 4972 instructions, NUA Worksheet, line F)",
                description="Amount from line F of the NUA Worksheet in the instructions for federal Form 4972.",
            )
            nua_ordinary = nua_line_f if nua_line_f is not None else dollars(0)
            base_amount = box_2a - box_3_amount + nua_ordinary
            single_cite = part_iii_with_part_ii
            multi_cite = multi_with_part_ii_with_nua
        else:
            base_amount = box_2a - box_3_amount
            single_cite = part_iii_with_part_ii
            multi_cite = multi_with_part_ii_no_nua
    else:
        if nua_included:
            box_6 = fact(
                context,
                "form_1099r_box_6_nua",
                type="money",
                label="Net unrealized appreciation (NUA) (federal Form 1099-R, box 6)",
                description="Net unrealized appreciation (NUA) in employer's securities shown in box 6 of federal Form 1099-R.",
            )
            box_6_amount = box_6 if box_6 is not None else dollars(0)
            base_amount = box_2a + box_6_amount
            single_cite = part_iii_no_part_ii_with_nua
            multi_cite = multi_no_part_ii_with_nua
        else:
            base_amount = box_2a
            single_cite = part_iii_no_part_ii_no_nua
            multi_cite = multi_no_part_ii_no_nua

    box_9a_pct = fact(
        context,
        "form_1099r_box_9a_distribution_percentage",
        type="rate",
        label="Percentage of total distribution (federal Form 1099-R, box 9a)",
        description="Your percentage of the total lump-sum distribution from federal Form 1099-R, box 9a, if the distribution was shared with multiple recipients.",
    )
    if box_9a_pct is not None and box_9a_pct > 0:
        shared_amount = round_dollars(base_amount / box_9a_pct)
        return value(
            shared_amount,
            evidence=[line_8_label, multi_table_intro, multi_cite],
        )
    return value(round_dollars(base_amount), evidence=[line_8_label, single_cite])

@field_rule(
    target="ca.source_documents.2025_540_g_1.page_1.field_16",
    type="money",
    mode="calculated",
    provides="death_benefit_exclusion",
)
def part_iii_death_benefit_exclusion_line_9(context):
    line_1_yes = field(
        context,
        "ca.source_documents.2025_540_g_1.page_1.field_3",
        type="choice",
    )
    line_2_no = field(
        context,
        "ca.source_documents.2025_540_g_1.page_1.field_6",
        type="choice",
    )
    line_3_yes = field(
        context,
        "ca.source_documents.2025_540_g_1.page_1.field_7",
        type="choice",
    )
    line_4_yes = field(
        context,
        "ca.source_documents.2025_540_g_1.page_1.field_9",
        type="choice",
    )
    line_5_no = field(
        context,
        "ca.source_documents.2025_540_g_1.page_1.field_12",
        type="choice",
    )

    part_i_heading = embedded(
        "Part I\nComplete this part to see if you can use Schedule G-1."
    )
    part_i_q3_q4 = embedded(
        "If you answered “No” to both questions 3 and 4, do not use this form."
    )
    part_iii_heading = embedded(
        "Part III Complete this part to choose the 10-year averaging method. See instructions."
    )
    line_9_label = embedded(
        "9 Death benefit exclusion for a beneficiary of a plan participant who died before August 21, 1996. See instructions"
    )
    line_9_instr = instruction(
        "ca.source_documents.2025_540_g_1_instructions.section_0015",
        "Line 9 – If you received a distribution in 2025 because of the plan participant’s death that occurred before August 21,\n1996, you may exclude up to $5,000 of the distribution from your gross income. However, if part of the death beneﬁt\nexclusion was allowed in Part II, you must reduce the allowable exclusion by the amount on line E of the Death Beneﬁt\nWorksheet in the instructions for line 6.",
    )
    worksheet_line_1 = instruction(
        "ca.source_documents.2025_540_g_1_instructions.section_0014",
        "1. Enter the capital gain amount from federal Form 1099-R, box 3. If you elected to include NUA in taxable income,\nenter the amount from line G of the NUA Worksheet in federal Form 4972 instructions.",
    )
    worksheet_line_2 = instruction(
        "ca.source_documents.2025_540_g_1_instructions.section_0014",
        "2. Enter the taxable amount from federal Form 1099-R, box 2a. If you elected to include NUA in taxable income, add\nthe amount from federal Form 1099-R, box 6, to the amount from federal Form 1099-R, box 2a, and enter the total\nhere.",
    )
    worksheet_line_3 = instruction(
        "ca.source_documents.2025_540_g_1_instructions.section_0014",
        "3. Divide line A by line B and enter the result as a decimal.",
    )
    worksheet_line_4 = instruction(
        "ca.source_documents.2025_540_g_1_instructions.section_0014",
        "4. Enter your share of the death beneﬁt exclusion*.",
    )
    worksheet_line_5 = instruction(
        "ca.source_documents.2025_540_g_1_instructions.section_0014",
        "5. Multiply line D by line C.",
    )
    worksheet_footnote = instruction(
        "ca.source_documents.2025_540_g_1_instructions.section_0014",
        "*The $5,000 death beneﬁt exclusion for employer-provided death beneﬁts applies only for decedents who died before\nAugust 21, 1996. If there are multiple recipients of the distribution, allocate the $5,000 maximum death beneﬁt\nexclusion among the recipients in the same proportion that they share the distribution.",
    )
    worksheet_remaining = instruction(
        "ca.source_documents.2025_540_g_1_instructions.section_0014",
        "Enter the remaining allowable death beneﬁt exclusion in Part III, line 9, and see the instructions for line 9.",
    )

    if (
        line_1_yes != "yes"
        or line_2_no != "no"
        or (line_3_yes != "yes" and line_4_yes != "yes")
        or line_5_no != "no"
    ):
        return no_value(evidence=[part_i_heading, part_i_q3_q4])

    elect_part_iii = election(
        context,
        "elect_part_iii_ten_year_averaging",
        label="Elect 10-year averaging method (Part III)?",
        description="Choose the 10-year averaging method on Schedule G-1, Part III.",
    )
    if not elect_part_iii:
        return no_value(evidence=[part_iii_heading])

    if line_3_yes != "yes":
        return value(dollars(0), evidence=[line_9_label, line_9_instr])

    taking_exclusion = fact(
        context,
        "taking_death_benefit_exclusion",
        type="boolean",
        label="Taking the death benefit exclusion?",
        description="Are you taking the death benefit exclusion as a beneficiary of a plan participant who died before August 21, 1996?",
    )
    if not taking_exclusion:
        return value(dollars(0), evidence=[line_9_label, line_9_instr])

    exclusion_share = fact(
        context,
        "death_benefit_exclusion_share",
        type="money",
        label="Share of death benefit exclusion",
        description="Your share of the up to $5,000 employer-provided death benefit exclusion for a plan participant who died before August 21, 1996.",
    )
    if exclusion_share is None:
        return no_value(evidence=[line_9_label, line_9_instr])

    capped_share = min(dollars(5000), max(dollars(0), exclusion_share))

    elect_part_ii = election(
        context,
        "elect_part_ii_capital_gain",
        label="Elect 5.5% capital gain method (Part II)?",
        description="Choose the 5.5% capital gain election on Schedule G-1, Part II for the capital gain portion of a lump-sum distribution.",
    )
    if not elect_part_ii:
        return value(
            capped_share,
            evidence=[line_9_label, line_9_instr, worksheet_footnote],
        )

    nua_included = fact(
        context,
        "nua_included_in_taxable_income",
        type="boolean",
        label="Included NUA in taxable income?",
        description="Did you elect to include net unrealized appreciation (NUA) in employer's securities (federal Form 1099-R, box 6) in taxable income?",
    )
    if nua_included:
        line_a = fact(
            context,
            "federal_form_4972_nua_worksheet_line_g",
            type="money",
            label="Capital gain part of NUA (federal Form 4972 instructions, NUA Worksheet, line G)",
            description="Amount from line G of the NUA Worksheet in the instructions for federal Form 4972.",
        )
    else:
        line_a = fact(
            context,
            "form_1099r_box_3_capital_gain",
            type="money",
            label="Capital gain (federal Form 1099-R, box 3)",
            description="Capital gain amount shown in box 3 of federal Form 1099-R.",
        )

    if line_a is None or line_a <= dollars(0):
        return value(
            capped_share,
            evidence=[
                line_9_label,
                line_9_instr,
                worksheet_line_1,
                worksheet_footnote,
                worksheet_remaining,
            ],
        )

    box_2a = fact(
        context,
        "form_1099r_box_2a_taxable_amount",
        type="money",
        label="Taxable amount (federal Form 1099-R, box 2a)",
        description="Taxable amount shown in box 2a of federal Form 1099-R.",
    )
    if nua_included:
        box_6 = fact(
            context,
            "form_1099r_box_6_nua",
            type="money",
            label="Net unrealized appreciation (NUA) (federal Form 1099-R, box 6)",
            description="Net unrealized appreciation (NUA) in employer's securities shown in box 6 of federal Form 1099-R.",
        )
        line_b = (box_2a if box_2a is not None else dollars(0)) + (
            box_6 if box_6 is not None else dollars(0)
        )
    else:
        line_b = box_2a if box_2a is not None else dollars(0)

    if line_b > dollars(0):
        line_c = line_a / line_b
        line_e = min(line_a, round_dollars(capped_share * line_c))
    else:
        line_e = dollars(0)

    remaining_exclusion = max(dollars(0), capped_share - line_e)
    return value(
        remaining_exclusion,
        evidence=[
            line_9_label,
            line_9_instr,
            worksheet_line_1,
            worksheet_line_2,
            worksheet_line_3,
            worksheet_line_4,
            worksheet_line_5,
            worksheet_footnote,
            worksheet_remaining,
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540_g_1.page_1.field_17",
    type="money",
    mode="calculated",
    provides="total_taxable_amount",
)
def part_iii_total_taxable_amount_line_10(context):
    line_8 = field(
        context,
        "ca.source_documents.2025_540_g_1.page_1.field_15",
        type="money",
    )
    line_9 = field(
        context,
        "ca.source_documents.2025_540_g_1.page_1.field_16",
        type="money",
        blank="zero",
    )
    line_10_form = embedded(
        "Line 10. Total taxable amount. Subtract line 9 from line 8."
    )
    if line_8 is None:
        return no_value(evidence=[line_10_form])
    return value(max(dollars(0), line_8 - line_9), evidence=[line_10_form])


@field_rule(
    target="ca.source_documents.2025_540_g_1.page_1.field_18",
    type="money",
    mode="calculated",
    provides="actuarial_value_annuity",
)
def part_iii_actuarial_value_annuity_line_11(context):
    line_1_yes = field(
        context,
        "ca.source_documents.2025_540_g_1.page_1.field_3",
        type="choice",
    )
    line_2_no = field(
        context,
        "ca.source_documents.2025_540_g_1.page_1.field_6",
        type="choice",
    )
    line_3_yes = field(
        context,
        "ca.source_documents.2025_540_g_1.page_1.field_7",
        type="choice",
    )
    line_4_yes = field(
        context,
        "ca.source_documents.2025_540_g_1.page_1.field_9",
        type="choice",
    )
    line_5_no = field(
        context,
        "ca.source_documents.2025_540_g_1.page_1.field_12",
        type="choice",
    )

    do_not_use = embedded("do not use this form")
    part_iii_form = embedded(
        "Part III Complete this part to choose the 10-year averaging method. See instructions."
    )
    line_11_form = embedded(
        "Line 11. Current actuarial value of annuity, if applicable, from federal Form 1099-R, box 8. See instructions."
    )
    part_iii_intro = instruction(
        "ca.source_documents.2025_540_g_1_instructions.section_0015",
        "To ﬁgure your tax on the lump-sum distribution with the 10-year averaging method, complete line 8 through line 28.",
    )
    line_11_instr = instruction(
        "ca.source_documents.2025_540_g_1_instructions.section_0015",
        "Line 11 – Divide the amount shown on federal Form 1099-R, box 8, by the percentage shown on federal Form 1099-\n\nR, box 8.",
    )
    multi_recip_instr = instruction(
        "ca.source_documents.2025_540_g_1_instructions.section_0017",
        "If you shared a lump-sum distribution from a qualiﬁed retirement plan when not all recipients were trusts (a percentage\nwill be shown on federal Form 1099-R, box 8 and/or box 9a), ﬁgure the tax on your distribution as follows:",
    )

    if (
        line_1_yes != "yes"
        or line_2_no != "no"
        or (line_3_yes != "yes" and line_4_yes != "yes")
        or line_5_no != "no"
    ):
        return no_value(evidence=[do_not_use])

    elect_part_iii = election(
        context,
        "elect_part_iii_ten_year_averaging",
        label="Choose the 10-year averaging method (Part III)?",
        description="Elect to complete Part III of Schedule G-1 to figure tax on the lump-sum distribution using the 10-year averaging method.",
    )
    if not elect_part_iii:
        return no_value(evidence=[part_iii_form, part_iii_intro])

    box_8_amount = fact(
        context,
        "form_1099r_box_8_annuity_amount",
        type="money",
        label="Current actuarial value of annuity from federal Form 1099-R, box 8",
        description="Current actuarial value of an annuity contract included in the lump-sum distribution shown on federal Form 1099-R, box 8 (leave blank if no annuity).",
    )
    if box_8_amount is None or box_8_amount <= dollars(0):
        return no_value(evidence=[line_11_form])

    box_8_pct = fact(
        context,
        "form_1099r_box_8_annuity_percentage",
        type="rate",
        label="Annuity percentage from federal Form 1099-R, box 8 (as a decimal)",
        description="Share of the annuity shown on federal Form 1099-R, box 8, as a decimal (e.g. 0.50 for 50%; leave blank if sole recipient / 1.0).",
    )
    if box_8_pct is None or box_8_pct <= 0:
        effective_pct = 1
        return value(
            round_dollars(box_8_amount / effective_pct),
            evidence=[line_11_form, line_11_instr],
        )

    return value(
        round_dollars(box_8_amount / box_8_pct),
        evidence=[line_11_form, line_11_instr, multi_recip_instr],
    )


@field_rule(
    target="ca.source_documents.2025_540_g_1.page_1.field_19",
    type="money",
    mode="calculated",
    provides="adjusted_total_taxable_amount",
)
def part_iii_adjusted_total_taxable_amount_line_12(context):
    line_10 = field(
        context,
        "ca.source_documents.2025_540_g_1.page_1.field_17",
        type="money",
    )
    line_11 = field(
        context,
        "ca.source_documents.2025_540_g_1.page_1.field_18",
        type="money",
        blank="zero",
    )
    line_12_form = embedded(
        "Line 12. Adjusted total taxable amount. Add line 10 and line 11. If this amount is $70,000 or more, skip line 13 through line 16, and enter this amount on line 17."
    )
    if line_10 is None:
        return no_value(evidence=[line_12_form])
    return value(line_10 + line_11, evidence=[line_12_form])


@field_rule(
    target="ca.source_documents.2025_540_g_1.page_1.field_20",
    type="money",
    mode="calculated",
    provides="minimum_distribution_allowance_limit",
)
def part_iii_minimum_distribution_allowance_limit_line_13(context):
    line_12 = field(
        context,
        "ca.source_documents.2025_540_g_1.page_1.field_19",
        type="money",
    )
    line_12_skip = embedded(
        "12 Adjusted total taxable amount. Add line 10 and line 11. If this amount is $70,000 or more, skip line 13\nthrough line 16, and enter this amount on line 17"
    )
    line_13_form = embedded(
        "Line 13. Multiply line 12 by 50% (.50), but do not enter more than $10,000."
    )
    if line_12 is None:
        return no_value(evidence=[line_13_form])
    if line_12 >= dollars(70000):
        return no_value(evidence=[line_12_skip])
    result = min(dollars(10000), max(dollars(0), round_dollars(line_12 * 0.50)))
    return value(result, evidence=[line_12_skip, line_13_form])


@field_rule(
    target="ca.source_documents.2025_540_g_1.page_1.field_21",
    type="money",
    mode="calculated",
    provides="excess_over_20000",
)
def part_iii_excess_over_20000_line_14(context):
    line_12 = field(
        context,
        "ca.source_documents.2025_540_g_1.page_1.field_19",
        type="money",
    )
    line_12_skip = embedded(
        "12 Adjusted total taxable amount. Add line 10 and line 11. If this amount is $70,000 or more, skip line 13\nthrough line 16, and enter this amount on line 17"
    )
    line_14_form = embedded(
        "Line 14. Subtract $20,000 from line 12 and enter the difference. If the result is zero or less, enter 0."
    )
    if line_12 is None:
        return no_value(evidence=[line_14_form])
    if line_12 >= dollars(70000):
        return no_value(evidence=[line_12_skip])
    result = max(dollars(0), line_12 - dollars(20000))
    return value(result, evidence=[line_12_skip, line_14_form])

@field_rule(
    target="ca.source_documents.2025_540_g_1.page_1.field_22",
    type="money",
    mode="calculated",
    provides="minimum_distribution_allowance_reduction",
)
def part_iii_minimum_distribution_allowance_reduction_line_15(context):
    line_14 = field(
        context,
        "ca.source_documents.2025_540_g_1.page_1.field_21",
        type="money",
    )
    line_15_form = embedded("Line 15. Multiply line 14 by 20% (.20).")
    if line_14 is None:
        return no_value(evidence=[line_15_form])
    result = round_dollars(line_14 * 0.20)
    return value(result, evidence=[line_15_form])


@field_rule(
    target="ca.source_documents.2025_540_g_1.page_1.field_23",
    type="money",
    mode="calculated",
    provides="minimum_distribution_allowance",
)
def part_iii_minimum_distribution_allowance_line_16(context):
    line_13 = field(
        context,
        "ca.source_documents.2025_540_g_1.page_1.field_20",
        type="money",
    )
    line_15 = field(
        context,
        "ca.source_documents.2025_540_g_1.page_1.field_22",
        type="money",
        blank="zero",
    )
    line_16_form = embedded(
        "Line 16. Minimum distribution allowance. Subtract line 15 from line 13."
    )
    if line_13 is None:
        return no_value(evidence=[line_16_form])
    result = max(dollars(0), line_13 - line_15)
    return value(result, evidence=[line_16_form])


@field_rule(
    target="ca.source_documents.2025_540_g_1.page_1.field_24",
    type="money",
    mode="calculated",
    provides="taxable_amount_less_allowance",
)
def part_iii_taxable_amount_less_allowance_line_17(context):
    line_12 = field(
        context,
        "ca.source_documents.2025_540_g_1.page_1.field_19",
        type="money",
    )
    line_16 = field(
        context,
        "ca.source_documents.2025_540_g_1.page_1.field_23",
        type="money",
        blank="zero",
    )
    line_12_skip = embedded(
        "Line 12. Adjusted total taxable amount. Add line 10 and line 11. If this amount is $70,000 or more, skip line 13 through line 16, and enter this amount on line 17."
    )
    line_17_form = embedded("Line 17. Subtract line 16 from line 12.")
    if line_12 is None:
        return no_value(evidence=[line_17_form])
    if line_12 >= dollars(70000):
        return value(line_12, evidence=[line_12_skip, line_17_form])
    result = max(dollars(0), line_12 - line_16)
    return value(result, evidence=[line_17_form])


@field_rule(
    target="ca.source_documents.2025_540_g_1.page_1.field_25",
    type="money",
    mode="calculated",
    provides="ten_percent_of_taxable_amount",
)
def part_iii_ten_percent_of_taxable_amount_line_18(context):
    line_17 = field(
        context,
        "ca.source_documents.2025_540_g_1.page_1.field_24",
        type="money",
    )
    line_18_form = embedded("Line 18. Multiply line 17 by 10% (.10).")
    if line_17 is None:
        return no_value(evidence=[line_18_form])
    result = round_dollars(line_17 * 0.10)
    return value(result, evidence=[line_18_form])

@field_rule(
    target="ca.source_documents.2025_540_g_1.page_1.field_26",
    type="money",
    mode="calculated",
    provides="tax_on_ten_percent_of_taxable_amount",
)
def part_iii_tax_on_ten_percent_of_taxable_amount_line_19(context):
    line_18 = field(
        context,
        "ca.source_documents.2025_540_g_1.page_1.field_25",
        type="money",
    )
    line_19_form = embedded(
        "Line 19. Tax on amount on line 18. Use the Tax Rate Schedule in the instructions."
    )
    line_19_instr = instruction(
        "ca.source_documents.2025_540_g_1_instructions.section_0015",
        "Line 19 and Line 25 – Use the Tax Rate Schedule below to complete Part III, line 19 or line 25.",
    )
    schedule_heading = instruction(
        "ca.source_documents.2025_540_g_1_instructions.section_0016",
        "If the amount on Part III, line\n18 or line 24 is:\nEnter on Part III, line 19 or line 25",
    )
    if line_18 is None:
        return no_value(evidence=[line_19_form])
    if line_18 <= dollars(0):
        return value(
            dollars(0),
            evidence=[line_19_form, line_19_instr, schedule_heading],
        )
    base_tax = lookup(
        context,
        "ca.scheduleg1.tax_rate_schedule",
        keys=[line_18],
        type="money",
        column="base_tax",
    )
    marginal_rate = lookup(
        context,
        "ca.scheduleg1.tax_rate_schedule",
        keys=[line_18],
        type="rate",
        column="marginal_rate",
    )
    excess_over = lookup(
        context,
        "ca.scheduleg1.tax_rate_schedule",
        keys=[line_18],
        type="money",
        column="excess_over",
    )
    if base_tax is None or marginal_rate is None or excess_over is None:
        return no_value(
            evidence=[line_19_form, line_19_instr, schedule_heading]
        )
    tax = round_dollars(base_tax + (line_18 - excess_over) * marginal_rate)
    return value(tax, evidence=[line_19_form, line_19_instr, schedule_heading])

@field_rule(
    target="ca.source_documents.2025_540_g_1.page_1.field_27",
    type="money",
    mode="calculated",
    provides="ten_year_tax_on_taxable_amount",
)
def part_iii_ten_year_tax_on_taxable_amount_line_20(context):
    line_19 = field(
        context,
        "ca.source_documents.2025_540_g_1.page_1.field_26",
        type="money",
    )
    line_20_form = embedded(
        "Line 20. Multiply line 19 by ten (10). If line 11 is blank, skip line 21 through line 26 and enter this amount on line 27. Otherwise, continue to line 21."
    )
    if line_19 is None:
        return no_value(evidence=[line_20_form])
    result = round_dollars(line_19 * 10)
    return value(result, evidence=[line_20_form])


@field_rule(
    target="ca.source_documents.2025_540_g_1.page_1.field_28",
    type="rate",
    mode="calculated",
    provides="annuity_percentage_of_total",
)
def part_iii_annuity_percentage_of_total_line_21(context):
    line_11 = field(
        context,
        "ca.source_documents.2025_540_g_1.page_1.field_18",
        type="money",
    )
    line_12 = field(
        context,
        "ca.source_documents.2025_540_g_1.page_1.field_19",
        type="money",
    )
    line_20_skip = embedded(
        "Line 20. Multiply line 19 by ten (10). If line 11 is blank, skip line 21 through line 26 and enter this amount on line 27. Otherwise, continue to line 21."
    )
    line_21_form = embedded(
        "Line 21. Divide line 11 by line 12 (rounded to at least three places). See instructions."
    )
    line_21_instr = instruction(
        "ca.source_documents.2025_540_g_1_instructions.section_0015",
        "Line 21 – Decimals should be carried to four places and rounded to three places. Drop amounts 4 and under (.4434\nbecomes .443). Round amounts 5 and over up to the next number (.4445 becomes .445).",
    )
    if line_11 is None or line_12 is None or line_12 <= dollars(0):
        return no_value(evidence=[line_20_skip, line_21_form])

    ten = 10
    scale_3 = ten * ten * ten
    scale_4 = scale_3 * ten
    four_places = ((line_11 * scale_4) / line_12) // 1
    rounded_thousandths = (four_places + 5) // ten
    result = rounded_thousandths / scale_3
    return value(result, evidence=[line_21_form, line_21_instr, line_20_skip])


@field_rule(
    target="ca.source_documents.2025_540_g_1.page_1.field_29",
    type="money",
    mode="calculated",
    provides="annuity_allowance_reduction",
)
def part_iii_annuity_allowance_reduction_line_22(context):
    line_11 = field(
        context,
        "ca.source_documents.2025_540_g_1.page_1.field_18",
        type="money",
    )
    line_16 = field(
        context,
        "ca.source_documents.2025_540_g_1.page_1.field_23",
        type="money",
        blank="zero",
    )
    line_21 = field(
        context,
        "ca.source_documents.2025_540_g_1.page_1.field_28",
        type="rate",
    )
    line_20_skip = embedded(
        "Line 20. Multiply line 19 by ten (10). If line 11 is blank, skip line 21 through line 26 and enter this amount on line 27. Otherwise, continue to line 21."
    )
    line_22_form = embedded(
        "Line 22. Multiply line 16 by the decimal amount on line 21."
    )
    if line_11 is None or line_21 is None:
        return no_value(evidence=[line_20_skip, line_22_form])
    result = round_dollars(line_16 * line_21)
    return value(result, evidence=[line_22_form, line_20_skip])


@field_rule(
    target="ca.source_documents.2025_540_g_1.page_1.field_30",
    type="money",
    mode="calculated",
    provides="annuity_value_less_allowance",
)
def part_iii_annuity_value_less_allowance_line_23(context):
    line_11 = field(
        context,
        "ca.source_documents.2025_540_g_1.page_1.field_18",
        type="money",
    )
    line_22 = field(
        context,
        "ca.source_documents.2025_540_g_1.page_1.field_29",
        type="money",
    )
    line_20_skip = embedded(
        "Line 20. Multiply line 19 by ten (10). If line 11 is blank, skip line 21 through line 26 and enter this amount on line 27. Otherwise, continue to line 21."
    )
    line_23_form = embedded("Line 23. Subtract line 22 from line 11.")
    if line_11 is None or line_22 is None:
        return no_value(evidence=[line_20_skip, line_23_form])
    result = max(dollars(0), line_11 - line_22)
    return value(result, evidence=[line_23_form, line_20_skip])


@field_rule(
    target="ca.source_documents.2025_540_g_1.page_1.field_31",
    type="money",
    mode="calculated",
    provides="ten_percent_of_annuity_value_less_allowance",
)
def part_iii_ten_percent_of_annuity_value_less_allowance_line_24(context):
    line_23 = field(
        context,
        "ca.source_documents.2025_540_g_1.page_1.field_30",
        type="money",
    )
    line_24_form = embedded("Line 24. Multiply line 23 by 10% (.10).")
    if line_23 is None:
        return no_value(evidence=[line_24_form])
    result = round_dollars(line_23 * 0.10)
    return value(result, evidence=[line_24_form])

@field_rule(
    target="ca.source_documents.2025_540_g_1.page_1.field_32",
    type="money",
    mode="calculated",
    provides="tax_on_ten_percent_of_annuity_value_less_allowance",
)
def part_iii_tax_on_ten_percent_of_annuity_value_less_allowance_line_25(context):
    line_24 = field(
        context,
        "ca.source_documents.2025_540_g_1.page_1.field_31",
        type="money",
    )
    line_25_form = embedded(
        "Line 25. Tax on amount on line 24. Use the Tax Rate Schedule in the instructions."
    )
    line_25_instr = instruction(
        "ca.source_documents.2025_540_g_1_instructions.section_0015",
        "Line 19 and Line 25 – Use the Tax Rate Schedule below to complete Part III, line 19 or line 25.",
    )
    schedule_heading = instruction(
        "ca.source_documents.2025_540_g_1_instructions.section_0016",
        "If the amount on Part III, line\n18 or line 24 is:\nEnter on Part III, line 19 or line 25",
    )
    if line_24 is None:
        return no_value(evidence=[line_25_form])
    if line_24 <= dollars(0):
        return value(
            dollars(0),
            evidence=[line_25_form, line_25_instr, schedule_heading],
        )
    base_tax = lookup(
        context,
        "ca.scheduleg1.tax_rate_schedule",
        keys=[line_24],
        type="money",
        column="base_tax",
    )
    marginal_rate = lookup(
        context,
        "ca.scheduleg1.tax_rate_schedule",
        keys=[line_24],
        type="rate",
        column="marginal_rate",
    )
    excess_over = lookup(
        context,
        "ca.scheduleg1.tax_rate_schedule",
        keys=[line_24],
        type="money",
        column="excess_over",
    )
    if base_tax is None or marginal_rate is None or excess_over is None:
        return no_value(
            evidence=[line_25_form, line_25_instr, schedule_heading]
        )
    tax = round_dollars(base_tax + (line_24 - excess_over) * marginal_rate)
    return value(tax, evidence=[line_25_form, line_25_instr, schedule_heading])

@field_rule(
    target="ca.source_documents.2025_540_g_1.page_1.field_33",
    type="money",
    mode="calculated",
    provides="ten_year_tax_on_annuity_value_less_allowance",
)
def part_iii_ten_year_tax_on_annuity_value_less_allowance_line_26(context):
    line_25 = field(
        context,
        "ca.source_documents.2025_540_g_1.page_1.field_32",
        type="money",
    )
    line_26_form = embedded("Line 26. Multiply line 25 by ten (10).")
    if line_25 is None:
        return no_value(evidence=[line_26_form])
    result = round_dollars(line_25 * 10)
    return value(result, evidence=[line_26_form])


@field_rule(
    target="ca.source_documents.2025_540_g_1.page_1.field_34",
    type="money",
    mode="calculated",
    provides="ten_year_averaging_tax",
)
def part_iii_ten_year_averaging_tax_line_27(context):
    line_20 = field(
        context,
        "ca.source_documents.2025_540_g_1.page_1.field_27",
        type="money",
    )
    line_26 = field(
        context,
        "ca.source_documents.2025_540_g_1.page_1.field_33",
        type="money",
        blank="zero",
    )
    line_20_skip = embedded(
        "Line 20. Multiply line 19 by ten (10). If line 11 is blank, skip line 21 through line 26 and enter this amount on line 27. Otherwise, continue to line 21."
    )
    line_27_form = embedded("Line 27. Subtract line 26 from line 20.")
    if line_20 is None:
        return no_value(evidence=[line_27_form])
    result = max(dollars(0), line_20 - line_26)
    return value(result, evidence=[line_27_form, line_20_skip])


@field_rule(
    target="ca.source_documents.2025_540_g_1.page_1.field_35",
    type="money",
    mode="calculated",
    provides="total_tax_on_lump_sum_distribution",
)
def part_iii_total_tax_on_lump_sum_distribution_line_28(context):
    line_7 = field(
        context,
        "ca.source_documents.2025_540_g_1.page_1.field_14",
        type="money",
        blank="zero",
    )
    line_27 = field(
        context,
        "ca.source_documents.2025_540_g_1.page_1.field_34",
        type="money",
    )
    line_7_form = embedded(
        "Line 7. Multiply line 6 by 5.5% (.055) and enter here. If you elect to use Part III, go to line 8. Otherwise, enter the amount from line 7 on Form 540, line 34; Form 540NR, line 41; or Form 541, line 21b."
    )
    line_28_form = embedded(
        "Line 28. Tax on lump-sum distribution. Add Part II, line 7 and Part III, line 27. Enter here and on Form 540, line 34; Form 540NR, line 41; or Form 541, line 21b. Multiple recipients, see instructions."
    )
    part_iii_intro = instruction(
        "ca.source_documents.2025_540_g_1_instructions.section_0015",
        "To ﬁgure your tax on the lump-sum distribution with the 10-year averaging method, complete line 8 through line 28.",
    )
    line_28_worksheet = instruction(
        "ca.source_documents.2025_540_g_1_instructions.section_0015",
        "Line 28 – Complete the following worksheet:\n\n1. Enter your percentage of distribution from federal Form 1099-R, box 9a.\n2. Enter the amount from Schedule G-1, line 27.\n3. Multiply line A by the amount on line B.\n4. Enter the amount from Part II, line 7.\n5. Add line C and line D. Enter the result here and on line 28.",
    )
    multi_recip_instr = instruction(
        "ca.source_documents.2025_540_g_1_instructions.section_0017",
        "If you shared a lump-sum distribution from a qualiﬁed retirement plan when not all recipients were trusts (a percentage\nwill be shown on federal Form 1099-R, box 8 and/or box 9a), ﬁgure the tax on your distribution as follows:",
    )

    if line_27 is None:
        return no_value(evidence=[line_7_form, part_iii_intro, line_28_form])
    is_nr_dist = fact(
        context,
        "ca_nonresident_when_distribution_received",
        type="boolean",
        label="Were you a California nonresident when you received the lump-sum retirement distribution?",
    )
    if is_nr_dist:
        return no_value(evidence=[line_7_form, part_iii_intro, line_28_form])

    box_9a_pct = fact(
        context,
        "form_1099r_box_9a_distribution_percentage",
        type="rate",
        label="Percentage of total distribution from federal Form 1099-R, box 9a",
        description="Percentage of total distribution shown on federal Form 1099-R, box 9a, if you shared a lump-sum distribution with other recipients (leave blank if not applicable).",
    )
    if box_9a_pct is None or box_9a_pct <= 0:
        return value(line_7 + line_27, evidence=[line_28_form])

    allocated_part_iii = round_dollars(line_27 * box_9a_pct)
    return value(
        allocated_part_iii + line_7,
        evidence=[line_28_form, line_28_worksheet, multi_recip_instr],
    )
