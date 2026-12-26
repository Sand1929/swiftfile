@field_rule(
    target="ma.source_documents.2025_schedule_b.page_1.field_1",
    type="text",
    mode="user_entry",
)
def schedule_b_taxpayer_first_name(context):
    first_name = fact(
        context,
        "taxpayer_first_name",
        type="text",
        label="First name",
    )
    return value(first_name, evidence=[embedded("FIRST NAME")])


@field_rule(
    target="ma.source_documents.2025_schedule_b.page_1.field_2",
    type="text",
    mode="user_entry",
)
def schedule_b_taxpayer_middle_initial(context):
    middle_initial = fact(
        context,
        "taxpayer_middle_initial",
        type="text",
        label="Middle initial",
    )
    return value(middle_initial, evidence=[embedded("M.I.")])


@field_rule(
    target="ma.source_documents.2025_schedule_b.page_1.field_3",
    type="text",
    mode="user_entry",
)
def schedule_b_taxpayer_last_name(context):
    last_name = fact(
        context,
        "taxpayer_last_name",
        type="text",
        label="Last name",
    )
    return value(last_name, evidence=[embedded("LAST NAME")])


@field_rule(
    target="ma.source_documents.2025_schedule_b.page_1.field_4",
    type="text",
    mode="user_entry",
)
def schedule_b_taxpayer_ssn(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Social Security number",
    )
    return value(ssn, evidence=[embedded("SOCIAL SECURITY NUMBER")])


@field_rule(
    target="ma.source_documents.2025_schedule_b.page_1.field_5",
    type="boolean",
    mode="calculated",
    provides="short_term_capital_losses_is_loss",
)
def schedule_b_line_16_is_loss(context):
    line_16 = field(
        context,
        "ma.source_documents.2025_schedule_b.page_1.field_26",
        type="money",
        blank="zero",
    )
    box_label = embedded("IF A LOSS, MARK AN X IN BOX")
    line_label = embedded(
        "16 Massachusetts short-term capital losses (included in U.S. Schedule D, lines 1 through 5, col. h). See instructions."
    )
    line_instruction = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0006",
        "Line 16. Short-Term Capital Losses\nEnter the gross short-term capital losses included\nin U.S. Schedule D, lines 1 through 5, column h.",
    )
    if line_16 > dollars(0):
        return value(
            boolean(True),
            evidence=[box_label, line_label, line_instruction],
        )
    return value(
        boolean(False),
        evidence=[box_label, line_label, line_instruction],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_b.page_1.field_6",
    type="boolean",
    mode="calculated",
    provides="short_term_business_property_loss_is_loss",
)
def schedule_b_line_17_is_loss(context):
    line_17 = field(
        context,
        "ma.source_documents.2025_schedule_b.page_1.field_27",
        type="money",
        blank="zero",
    )
    box_label = embedded("IF A LOSS, MARK AN X IN BOX")
    line_label_part_1 = embedded(
        "17 Massachusetts loss on the sale, exchange or involuntary conversion of property used in a trade or business and"
    )
    line_label_part_2 = embedded(
        "held for one year or less (from U.S. Form 4797). See instructions."
    )
    line_instruction = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0006",
        "Line 17. Loss on Sale of Business\nProperty\nEnter from U.S. Form 4797 the amount of loss\nfrom the sale, exchange or involuntary conversion\nof property used in a trade or business and held\nfor one year or less.",
    )
    if line_17 > dollars(0):
        return value(
            boolean(True),
            evidence=[box_label, line_label_part_1, line_label_part_2, line_instruction],
        )
    return value(
        boolean(False),
        evidence=[box_label, line_label_part_1, line_label_part_2, line_instruction],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_b.page_1.field_7",
    type="boolean",
    mode="calculated",
    provides="prior_short_term_unused_losses_is_loss",
)
def schedule_b_line_18_is_loss(context):
    line_18 = field(
        context,
        "ma.source_documents.2025_schedule_b.page_1.field_28",
        type="money",
        blank="zero",
    )
    box_label = embedded("IF A LOSS, MARK AN X IN BOX")
    line_label = embedded(
        "18 Prior short-term unused losses for years beginning after 1981 (from 2024 Massachusetts Schedule B, line 40)."
    )
    line_instruction = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0006",
        "Line 18. Prior Years Short-Term Unused\nLosses\nEnter here the amount from your 2024 Massachu\u00ad\nsetts Schedule B, line 40.",
    )
    if line_18 > dollars(0):
        return value(
            boolean(True),
            evidence=[box_label, line_label, line_instruction],
        )
    return value(
        boolean(False),
        evidence=[box_label, line_label, line_instruction],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_b.page_1.field_8",
    type="money",
    mode="user_entry",
)
def schedule_b_line_1_total_interest_income(context):
    total_interest = fact(
        context,
        "total_interest_income",
        type="money",
        label="Total interest income",
        description="Total interest income from U.S. Form 1040, lines 2a and 2b.",
    )
    form_label = embedded(
        "Line 1. Total interest income (from U.S. Form 1040, lines 2a and 2b)."
    )
    line_instruction = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0005",
        "Line 1. Total Interest Income\nEnter your total interest income from your U.S.\nForm 1040, lines 2a and 2b.",
    )
    return value(total_interest, evidence=[form_label, line_instruction])


@field_rule(
    target="ma.source_documents.2025_schedule_b.page_1.field_9",
    type="money",
    mode="user_entry",
)
def schedule_b_line_2_total_ordinary_dividends(context):
    total_dividends = fact(
        context,
        "ordinary_dividends",
        type="money",
        label="Total ordinary dividends",
        description="Total ordinary dividends from U.S. Schedule B, Part II, line 6 (or U.S. Form 1040, line 3b if U.S. Schedule B was not filed).",
    )
    form_label = embedded(
        "Line 2. Total ordinary dividends (from U.S. Schedule B, Part 2, line 6. If U.S. Schedule B not filed, from U.S. 1040, line 3b)."
    )
    line_instruction = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0005",
        "Line 2. Total Ordinary Dividends\nEnter your total ordinary dividends from your U.S.\nSchedule B, Part II, line 6. If you did not file U.S.\nSchedule B, enter the amount from U.S. Form\n1040, line 3b.",
    )
    return value(total_dividends, evidence=[form_label, line_instruction])


@field_rule(
    target="ma.source_documents.2025_schedule_b.page_1.field_10",
    type="money",
    mode="user_entry",
)
def schedule_b_line_3_other_interest_and_dividends(context):
    other_amount = fact(
        context,
        "other_interest_and_dividends",
        type="money",
        label="Other interest and dividends",
        description="Other interest and dividends not included in Schedule B, lines 1 and 2 (enclose statement).",
    )
    form_label = embedded(
        "Line 3. Other interest and dividends not included above (enclose statement)."
    )
    line_instruction = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0005",
        "Line 3. Other Interest and Dividends\nEnter the following amounts and their sources\n(enclose additional statement if more space is\nnecessary):",
    )
    if other_amount is not None and other_amount > dollars(0):
        supporting(
            context,
            "other_interest_and_dividends_statement",
            type="text",
            label="Statement of other interest and dividends and their sources",
            evidence=[form_label, line_instruction],
        )
    return value(other_amount, evidence=[form_label, line_instruction])

@field_rule(
    target="ma.source_documents.2025_schedule_b.page_1.field_11",
    type="money",
    mode="calculated",
    provides="total_interest_and_dividends",
)
def schedule_b_line_4_total_interest_and_dividends(context):
    line_1 = field(
        context,
        "ma.source_documents.2025_schedule_b.page_1.field_8",
        type="money",
        blank="zero",
    )
    line_2 = field(
        context,
        "ma.source_documents.2025_schedule_b.page_1.field_9",
        type="money",
        blank="zero",
    )
    line_3 = field(
        context,
        "ma.source_documents.2025_schedule_b.page_1.field_10",
        type="money",
        blank="zero",
    )
    form_label = embedded(
        "Line 4. Total interest and dividends. Add lines 1, 2 and 3."
    )
    return value(line_1 + line_2 + line_3, evidence=[form_label])


@field_rule(
    target="ma.source_documents.2025_schedule_b.page_1.field_12",
    type="money",
    mode="calculated",
    provides="schedule_b_massachusetts_bank_interest",
)
def schedule_b_line_5_massachusetts_bank_interest(context):
    form_label = embedded(
        "Line 5. Total interest from Massachusetts banks (from Form 1, line 5 or Form 1-NR/PY, line 7)."
    )
    form_1_instruction = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0005",
        "Line 5. Total Interest from Massachusetts\nBanks\nEnter the total interest included in Form 1, line 5.",
    )
    nrpy_instruction = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0006",
        "Line 5. Total Interest from Massachusetts\nBanks\nEnter the total interest included in Form 1-NR/PY, line 7,\nonly if it has been included in lines 1 or 3 of this schedule.",
    )
    form_1_exemptions = semantic_value(
        context,
        "return.exemptions.total",
        type="money",
    )
    if form_1_exemptions is not None:
        bank_interest = fact(
            context,
            "return.massachusetts_bank_interest",
            type="money",
            label="Massachusetts bank interest",
            description="Total interest from Massachusetts banks reported on Form 1, line 5.",
        )
        if bank_interest is None:
            return no_value(evidence=[form_label, form_1_instruction])
        return value(
            max(dollars(0), bank_interest),
            evidence=[form_label, form_1_instruction],
        )
    form_1_nrpy_exemptions = semantic_value(
        context,
        "total_exemptions_amount",
        type="money",
    )
    if form_1_nrpy_exemptions is not None:
        nrpy_bank_interest = semantic_value(
            context,
            "massachusetts_bank_interest",
            type="money",
        )
        if nrpy_bank_interest is None:
            return no_value(evidence=[form_label, nrpy_instruction])
        return value(
            max(dollars(0), nrpy_bank_interest),
            evidence=[form_label, nrpy_instruction],
        )
    is_full_year = fact(
        context,
        "taxpayer.is_full_year_resident",
        type="boolean",
        label="Were you a full-year resident of Massachusetts?",
    )
    if is_full_year is None:
        return no_value(evidence=[form_label, form_1_instruction, nrpy_instruction])
    if is_full_year:
        bank_interest = fact(
            context,
            "return.massachusetts_bank_interest",
            type="money",
            label="Massachusetts bank interest",
            description="Total interest from Massachusetts banks reported on Form 1, line 5.",
        )
        if bank_interest is None:
            return no_value(evidence=[form_label, form_1_instruction])
        return value(
            max(dollars(0), bank_interest),
            evidence=[form_label, form_1_instruction],
        )
    nrpy_bank_interest = fact(
        context,
        "massachusetts_taxable_bank_interest",
        type="money",
        label="Massachusetts bank interest (from Forms 1099-INT)",
        description="Total interest from Massachusetts banks reported on Form 1-NR/PY, line 7.",
    )
    if nrpy_bank_interest is None:
        return no_value(evidence=[form_label, nrpy_instruction])
    return value(
        max(dollars(0), nrpy_bank_interest),
        evidence=[form_label, nrpy_instruction],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_b.page_1.field_13",
    type="money",
    mode="user_entry",
)
def schedule_b_line_6a_excluded_interest_and_dividends(context):
    excluded_amount = fact(
        context,
        "excluded_interest_and_dividends",
        type="money",
        label="Other interest and dividends to be excluded",
        description="Interest on U.S. or Massachusetts debt obligations, interest and dividends taxed directly to Massachusetts estates and trusts, and other excludable interest and dividends included in Schedule B, lines 1, 2, or 3 (enclose statement).",
    )
    form_label = embedded(
        "Line 6a. Other interest and dividends to be excluded. Include interest on U.S./ Commonwealth debt obligations and interest and dividends taxed directly to Massachusetts estates and trusts. (enclose statement)."
    )
    form_1_instruction = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0005",
        "Line 6a. Other Interest and Dividends to Be\nExcluded\nEnter the total interest and dividends from the fol\u00ad\nlowing sources (enclose an additional statement,\nif necessary) only if it has been included in lines 1\nor 3 of this schedule:",
    )
    nrpy_instruction = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0006",
        "Line 6a. Other Interest and Dividends to Be\nExcluded\nEnter the total interest and dividends from the fol\u00ad\nlowing sources (enclose an additional statement,\nif necessary) only if it has been included in lines 1\nor 3 of this schedule (not less than 0):",
    )
    if excluded_amount is not None and excluded_amount > dollars(0):
        supporting(
            context,
            "excluded_interest_and_dividends_statement",
            type="text",
            label="Statement of excluded interest and dividends and their sources",
            evidence=[form_label, form_1_instruction, nrpy_instruction],
        )
    return value(
        excluded_amount,
        evidence=[form_label, form_1_instruction, nrpy_instruction],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_b.page_1.field_14",
    type="money",
    mode="user_entry",
)
def schedule_b_line_6b_part_year_nonresident_excluded_interest_and_dividends(context):
    form_label = embedded("Line 6b. Part-Year/Nonresidents only. See instructions.")
    nrpy_instruction = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0006",
        "Part-year residents. Any amounts included in\nlines 1, 2 or 3 which you received while domiciled\nin another state or country from sources other\nthan Massachusetts, not less than 0; or\n\nNonresidents. Any amounts included in lines 1, 2\nand 3 which you received from sources other than\nMassachusetts, not less than 0.",
    )
    form_1_exemptions = semantic_value(
        context,
        "return.exemptions.total",
        type="money",
    )
    if form_1_exemptions is not None:
        return no_value(evidence=[form_label])
    form_1_nrpy_exemptions = semantic_value(
        context,
        "total_exemptions_amount",
        type="money",
    )
    if form_1_nrpy_exemptions is None:
        is_full_year = fact(
            context,
            "taxpayer.is_full_year_resident",
            type="boolean",
            label="Were you a full-year resident of Massachusetts?",
        )
        if is_full_year is None or is_full_year:
            return no_value(evidence=[form_label])
    excluded_nrpy = fact(
        context,
        "part_year_nonresident_excluded_interest_and_dividends",
        type="money",
        label="Part-year/nonresident excluded interest and dividends",
        description="Interest and dividends included in Schedule B, lines 1, 2, or 3 received from sources other than Massachusetts while a nonresident or while domiciled in another state or country (not less than 0).",
    )
    if excluded_nrpy is None:
        return no_value(evidence=[form_label, nrpy_instruction])
    return value(excluded_nrpy, evidence=[form_label, nrpy_instruction])


@field_rule(
    target="ma.source_documents.2025_schedule_b.page_1.field_15",
    type="money",
    mode="calculated",
    provides="interest_and_dividends_subtotal_before_deductions",
)
def schedule_b_line_7_interest_and_dividends_subtotal(context):
    line_4 = field(
        context,
        "ma.source_documents.2025_schedule_b.page_1.field_11",
        type="money",
        blank="zero",
    )
    line_5 = field(
        context,
        "ma.source_documents.2025_schedule_b.page_1.field_12",
        type="money",
        blank="zero",
    )
    line_6a = field(
        context,
        "ma.source_documents.2025_schedule_b.page_1.field_13",
        type="money",
        blank="zero",
    )
    line_6b = field(
        context,
        "ma.source_documents.2025_schedule_b.page_1.field_14",
        type="money",
        blank="zero",
    )
    form_label = embedded(
        "Line 7. Subtotal: Line 4 minus lines 5, 6a and 6b. Not less than 0."
    )
    subtotal = max(dollars(0), line_4 - line_5 - line_6a - line_6b)
    if subtotal == dollars(0) and line_4 == dollars(0):
        return no_value(evidence=[form_label])
    return value(subtotal, evidence=[form_label])

@field_rule(
    target="ma.source_documents.2025_schedule_b.page_1.field_16",
    type="money",
    mode="copied",
)
def schedule_b_allowable_deduction_line_8(context):
    deduction = semantic_value(
        context,
        "allowable_deduction_against_interest_and_dividends",
        type="money",
    )
    source = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0005",
        "Enter the appropriate amount from Massachu\u00ad\nsetts Schedule C-2 if you qualify for an excess\ntrade or business deduction.",
    )
    if deduction is None:
        return no_value(evidence=[source])
    return value(
        deduction,
        evidence=[
            embedded("Line 8. Allowable deductions from your trade or business (from Massachusetts Schedule C-2). See instructions."),
            source,
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_b.page_1.field_17",
    type="money",
    mode="calculated",
    provides="net_interest_and_dividend_income",
)
def schedule_b_net_interest_dividends_line_9(context):
    line_7 = field(context, "ma.source_documents.2025_schedule_b.page_1.field_15", type="money", blank="zero")
    line_8 = field(context, "ma.source_documents.2025_schedule_b.page_1.field_16", type="money", blank="zero")
    result = max(line_7 - line_8, dollars(0))
    return value(
        result,
        evidence=[embedded("Line 9. Subtotal: Subtract line 8 from line 7. Not less than 0. Enter here and go to Part 2.")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_b.page_1.field_18",
    type="money",
    mode="user_entry",
)
def schedule_b_massachusetts_short_term_capital_gains(context):
    gains = fact(
        context,
        "massachusetts_short_term_capital_gains",
        type="money",
        label="Massachusetts short-term capital gains",
        description="Gross short-term capital gains from U.S. Schedule D, lines 1 through 5, column h, adjusted for any U.S./Massachusetts differences per the Schedule B, Line 10 Worksheet.",
    )
    return value(
        gains,
        evidence=[
            embedded("Line 10. Massachusetts short-term capital gains (included in U.S. Schedule D, lines 1 through 5, column h). See worksheet in instructions."),
            instruction(
                "ma.source_documents.2025_form_1_instructions.section_0006",
                "Enter the gross short-term capital gains from U.S.\nSchedule D, lines 1 through 5, column h.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_b.page_1.field_19",
    type="money",
    mode="user_entry",
)
def schedule_b_collectibles_pre_1996_installment_gains(context):
    gains = fact(
        context,
        "long_term_gains_collectibles_pre_1996_installment_sales_amount",
        type="money",
        label="Long-term gains on collectibles and pre-1996 installment sales",
        description="Massachusetts long-term capital gains on collectibles and pre-1996 installment sales, as entered on Massachusetts Schedule D, line 12.",
    )
    return value(
        gains,
        evidence=[
            embedded("Line 11. Massachusetts long-term capital gains on collectibles and pre-1996 installment sales (from Massachusetts Schedule D, line 12)."),
            instruction(
                "ma.source_documents.2025_form_1_instructions.section_0006",
                "from Massachusetts Schedule D, line 12.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_b.page_1.field_20",
    type="money",
    mode="user_entry",
)
def schedule_b_short_term_business_property_gain(context):
    gain = fact(
        context,
        "short_term_business_property_gain",
        type="money",
        label="Gain on sale of business property held one year or less",
        description="Massachusetts gain from U.S. Form 4797 on the sale, exchange or involuntary conversion of trade or business property held for one year or less, adjusted per the Schedule B, Line 12 Worksheet.",
    )
    return value(
        gain,
        evidence=[
            embedded("Line 12. Massachusetts gain on the sale, exchange or involuntary conversion of property used in a trade or business and held for one year or less (from U.S. Form 4797). See instructions."),
            instruction(
                "ma.source_documents.2025_form_1_instructions.section_0006",
                "Enter from U.S. Form 4797 the amount of gain\nfrom the sale, exchange or involuntary conversion\nof property used in a trade or business and held\nfor one year or less.",
            ),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_b.page_1.field_21",
    type="money",
    mode="calculated",
    provides="short_term_capital_gains_subtotal",
)
def schedule_b_line_13a_short_term_capital_gains_subtotal(context):
    line_10 = field(
        context,
        "ma.source_documents.2025_schedule_b.page_1.field_18",
        type="money",
        blank="zero",
    )
    line_11 = field(
        context,
        "ma.source_documents.2025_schedule_b.page_1.field_19",
        type="money",
        blank="zero",
    )
    line_12 = field(
        context,
        "ma.source_documents.2025_schedule_b.page_1.field_20",
        type="money",
        blank="zero",
    )
    form_label = embedded("Line 13a. Add lines 10, 11 and 12.")
    line_instruction = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0006",
        "Line 13a. Add lines 10, 11 and 12\nFull-year residents enter this amount here and\non line 13c.",
    )
    return value(line_10 + line_11 + line_12, evidence=[form_label, line_instruction])


@field_rule(
    target="ma.source_documents.2025_schedule_b.page_1.field_22",
    type="money",
    mode="user_entry",
)
def schedule_b_line_13b_part_year_nonresident_excluded_short_term_gains(context):
    form_label = embedded("Line 13b. Part-Year/Nonresidents only. See instructions")
    nrpy_instruction = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0011",
        "Part-year residents, enter the amount of gain\ntransactions included in lines 10 and 12 conducted\nwhile you were domiciled in another state or coun\u00ad\ntry that were not associated with a trade or busi\u00ad\nness in Massachusetts, not less than 0;\n\nNonresidents, enter the amount of gain transac\u00ad\ntions included in lines 10 and 12 that were not as\u00ad\nsociated with a trade or business in Massachu\u00ad\nsetts, not less than 0.",
    )
    form_1_exemptions = semantic_value(
        context,
        "return.exemptions.total",
        type="money",
    )
    if form_1_exemptions is not None:
        return no_value(evidence=[form_label])
    form_1_nrpy_exemptions = semantic_value(
        context,
        "total_exemptions_amount",
        type="money",
    )
    if form_1_nrpy_exemptions is None:
        is_full_year = fact(
            context,
            "taxpayer.is_full_year_resident",
            type="boolean",
            label="Were you a full-year resident of Massachusetts?",
        )
        if is_full_year is None or is_full_year:
            return no_value(evidence=[form_label])
    excluded_gains = fact(
        context,
        "part_year_nonresident_excluded_short_term_gains",
        type="money",
        label="Part-year/nonresident excluded short-term capital gains",
        description="Gain transactions included in Schedule B, lines 10 and 12 that were not associated with a trade or business in Massachusetts (conducted while domiciled in another state or country for part-year residents, or all non-Massachusetts business gains for nonresidents; not less than 0).",
    )
    if excluded_gains is None:
        return no_value(evidence=[form_label, nrpy_instruction])
    return value(excluded_gains, evidence=[form_label, nrpy_instruction])


@field_rule(
    target="ma.source_documents.2025_schedule_b.page_1.field_23",
    type="money",
    mode="calculated",
    provides="short_term_capital_gains_after_exclusions",
)
def schedule_b_line_13c_short_term_capital_gains_after_exclusions(context):
    line_13a = field(
        context,
        "ma.source_documents.2025_schedule_b.page_1.field_21",
        type="money",
        blank="zero",
    )
    line_13b = field(
        context,
        "ma.source_documents.2025_schedule_b.page_1.field_22",
        type="money",
        blank="zero",
    )
    form_label = embedded("Line 13c. Subtract line 13b from line 13a. Not less than 0.")
    result = max(dollars(0), line_13a - line_13b)
    return value(result, evidence=[form_label])


@field_rule(
    target="ma.source_documents.2025_schedule_b.page_1.field_24",
    type="money",
    mode="copied",
)
def schedule_b_line_14_allowable_deduction(context):
    deduction = semantic_value(
        context,
        "allowable_deduction_against_schedule_b_capital_gains",
        type="money",
    )
    form_label = embedded(
        "Line 14. Allowable deductions from your trade or business (from Mass. Schedule C-2). See instructions."
    )
    form_1_instruction = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0006",
        "Line 14. Allowable Deductions from Your\nTrade or Business\nEnter the appropriate amount from Massachu\u00ad\nsetts Schedule C-2 if you qualify for an excess\ntrade or business deduction.",
    )
    nrpy_instruction = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0011",
        "Enter the appropriate amount from Massachu\u00ad\nsetts Schedule C-2 if you qualify for an excess\ntrade or business deduction.",
    )
    if deduction is None:
        return no_value(evidence=[form_label, form_1_instruction, nrpy_instruction])
    return value(deduction, evidence=[form_label, form_1_instruction, nrpy_instruction])


@field_rule(
    target="ma.source_documents.2025_schedule_b.page_1.field_25",
    type="money",
    mode="calculated",
    provides="net_short_term_capital_gains_before_losses",
)
def schedule_b_line_15_net_short_term_capital_gains_before_losses(context):
    line_13c = field(
        context,
        "ma.source_documents.2025_schedule_b.page_1.field_23",
        type="money",
        blank="zero",
    )
    line_14 = field(
        context,
        "ma.source_documents.2025_schedule_b.page_1.field_24",
        type="money",
        blank="zero",
    )
    form_label = embedded("Line 15. Subtotal: Subtract line 14 from line 13c. Not less than 0.")
    result = max(dollars(0), line_13c - line_14)
    return value(result, evidence=[form_label])

@field_rule(
    target="ma.source_documents.2025_schedule_b.page_1.field_26",
    type="money",
    mode="user_entry",
)
def schedule_b_massachusetts_short_term_capital_losses(context):
    losses = fact(
        context,
        "massachusetts_short_term_capital_losses",
        type="money",
        label="Massachusetts short-term capital losses",
    )
    return value(
        losses,
        evidence=[
            embedded(
                "16 Massachusetts short-term capital losses (included in U.S. Schedule D, lines 1 through 5, col. h). See instructions."
            )
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_b.page_1.field_27",
    type="money",
    mode="user_entry",
)
def schedule_b_short_term_business_property_loss(context):
    loss = fact(
        context,
        "short_term_business_property_loss",
        type="money",
        label="Massachusetts short-term business property loss",
    )
    return value(
        loss,
        evidence=[
            embedded(
                "Line 17. Massachusetts loss on the sale, exchange or involuntary conversion of property used in a trade or business and held for one year or less (from U.S. Form 4797). See instructions."
            )
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_b.page_1.field_28",
    type="money",
    mode="user_entry",
)
def schedule_b_prior_short_term_unused_losses(context):
    unused_losses = fact(
        context,
        "prior_short_term_unused_losses",
        type="money",
        label="Prior short-term unused losses",
    )
    return value(
        unused_losses,
        evidence=[
            embedded(
                "18 Prior short-term unused losses for years beginning after 1981 (from 2024 Massachusetts Schedule B, line 40)."
            )
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_b.page_2.field_1",
    type="text",
    mode="copied",
)
def schedule_b_page_2_taxpayer_ssn(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Taxpayer's Social Security number",
    )
    return value(
        ssn,
        evidence=[
            embedded("SOCIAL SECURITY NUMBER")
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_b.page_2.field_2",
    type="money",
    mode="calculated",
    provides="total_taxable_capital_gains",
)
def schedule_b_total_taxable_capital_gains(context):
    line_37 = field(
        context,
        "ma.source_documents.2025_schedule_b.page_2.field_30",
        type="money",
        blank="zero",
    )
    line_38 = field(
        context,
        "ma.source_documents.2025_schedule_b.page_2.field_31",
        type="money",
        blank="zero",
    )
    result = max(dollars(0), line_37 - line_38)
    ev = [
        embedded(
            "Total taxable 8.5% and 12% capital gains. Subtract line 38 from line 37. Not less than 0. If no entry on Part 2,"
        )
    ]
    if result == dollars(0) and line_37 == dollars(0):
        return no_value(evidence=ev)
    return value(
        result,
        evidence=ev,
    )

@field_rule(
    target="ma.source_documents.2025_schedule_b.page_2.field_3",
    type="money",
    mode="calculated",
    provides="short_term_losses_carryover_next_year",
)
def schedule_b_line_40_short_term_losses_carryover(context):
    line_23 = field(
        context,
        "ma.source_documents.2025_schedule_b.page_2.field_16",
        type="money",
    )
    form_label = embedded(
        "Line 40. Massachusetts available short-term losses for carryover in 2026. Enter amount from line 23. If line 23 was not completed, enter 0."
    )
    if line_23 is None:
        return value(dollars(0), evidence=[form_label])
    return value(line_23, evidence=[form_label])


@field_rule(
    target="ma.source_documents.2025_schedule_b.page_2.field_4",
    type="boolean",
    mode="calculated",
    provides="short_term_capital_gains_combined_is_loss",
)
def schedule_b_line_19a_is_loss(context):
    line_15 = field(
        context,
        "ma.source_documents.2025_schedule_b.page_1.field_25",
        type="money",
        blank="zero",
    )
    line_16 = field(
        context,
        "ma.source_documents.2025_schedule_b.page_1.field_26",
        type="money",
        blank="zero",
    )
    line_17 = field(
        context,
        "ma.source_documents.2025_schedule_b.page_1.field_27",
        type="money",
        blank="zero",
    )
    line_18 = field(
        context,
        "ma.source_documents.2025_schedule_b.page_1.field_28",
        type="money",
        blank="zero",
    )
    box_label = embedded("IF A LOSS, MARK AN X IN BOX")
    line_label_part_1 = embedded(
        "19 a. Combine lines 15, 16, 17 and 18. Full-year residents, omit line 19b and enter this amount in line 19c;"
    )
    line_label_part_2 = embedded(
        "Part-year residents and nonresidents, complete lines 19b and 19c"
    )
    line_instruction = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0006",
        "19a. Combine lines 15, 16, 17 and 18.\nEnter here and in line 19c.",
    )
    combined = line_15 - line_16 - line_17 - line_18
    if combined < dollars(0):
        return value(
            boolean(True),
            evidence=[box_label, line_label_part_1, line_label_part_2, line_instruction],
        )
    return value(
        boolean(False),
        evidence=[box_label, line_label_part_1, line_label_part_2, line_instruction],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_b.page_2.field_5",
    type="boolean",
    mode="calculated",
    provides="part_year_nonresident_short_term_capital_losses_is_loss",
)
def schedule_b_line_19b_is_loss(context):
    line_19b = field(
        context,
        "ma.source_documents.2025_schedule_b.page_2.field_11",
        type="money",
        blank="zero",
    )
    box_label = embedded("IF A LOSS, MARK AN X IN BOX")
    line_label = embedded("b. Part-Year/Nonresidents only. See instructions")
    nrpy_instruction = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0015",
        "Line 19b. Part-Year/Nonresidents only.\nPart-year residents, enter the amount of loss\ntransactions included in lines 16 and 17 conducted\nwhile you were domiciled in another state or coun\u00ad\ntry that were not associated with a trade or busi\u00ad\nness in Massachusetts. Must be less than 0;",
    )
    if line_19b > dollars(0):
        return value(
            boolean(True),
            evidence=[box_label, line_label, nrpy_instruction],
        )
    return value(
        boolean(False),
        evidence=[box_label, line_label, nrpy_instruction],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_b.page_2.field_6",
    type="boolean",
    mode="calculated",
    provides="short_term_capital_gains_after_exclusions_is_loss",
)
def schedule_b_line_19c_is_loss(context):
    line_19a_is_loss = field(
        context,
        "ma.source_documents.2025_schedule_b.page_2.field_4",
        type="boolean",
    )
    line_19a = field(
        context,
        "ma.source_documents.2025_schedule_b.page_2.field_10",
        type="money",
        blank="zero",
    )
    line_19b = field(
        context,
        "ma.source_documents.2025_schedule_b.page_2.field_11",
        type="money",
        blank="zero",
    )
    box_label = embedded("IF A LOSS, MARK AN X IN BOX")
    line_label_part_1 = embedded(
        "c. Exclude line 19b (losses) from line 19a. If 0 or greater, omit lines 20 through 23 and enter this"
    )
    line_label_part_2 = embedded("amount in line 24. If less than 0, complete line 20")
    if line_19a_is_loss is not True:
        return value(
            boolean(False),
            evidence=[box_label, line_label_part_1, line_label_part_2],
        )
    if line_19a - line_19b > dollars(0):
        return value(
            boolean(True),
            evidence=[box_label, line_label_part_1, line_label_part_2],
        )
    return value(
        boolean(False),
        evidence=[box_label, line_label_part_1, line_label_part_2],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_b.page_2.field_7",
    type="boolean",
    mode="calculated",
    provides="available_short_term_losses_is_loss",
)
def schedule_b_line_21_is_loss(context):
    line_19c_is_loss = field(
        context,
        "ma.source_documents.2025_schedule_b.page_2.field_6",
        type="boolean",
    )
    line_19c = field(
        context,
        "ma.source_documents.2025_schedule_b.page_2.field_12",
        type="money",
        blank="zero",
    )
    line_20 = field(
        context,
        "ma.source_documents.2025_schedule_b.page_2.field_13",
        type="money",
        blank="zero",
    )
    box_label = embedded("IF A LOSS, MARK AN X IN BOX")
    line_label = embedded(
        "21 Available short-term losses. Combine lines 19c and 20. See instructions"
    )
    line_instruction = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0006",
        "Line 21. Available Short-Term Losses\nCombine lines 19c and 20. This amount should\nbe 0 or less. If line 21 is less than 0, go to line\n22. If line 21 is 0, omit lines 22 through 28 and\ngo to Part 3.",
    )
    if line_19c_is_loss is not True:
        return value(
            boolean(False),
            evidence=[box_label, line_label, line_instruction],
        )
    if line_19c - line_20 > dollars(0):
        return value(
            boolean(True),
            evidence=[box_label, line_label, line_instruction],
        )
    return value(
        boolean(False),
        evidence=[box_label, line_label, line_instruction],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_b.page_2.field_8",
    type="boolean",
    mode="calculated",
    provides="short_term_losses_available_for_carryover_is_loss",
)
def schedule_b_line_23_is_loss(context):
    line_21_is_loss = field(
        context,
        "ma.source_documents.2025_schedule_b.page_2.field_7",
        type="boolean",
    )
    line_21 = field(
        context,
        "ma.source_documents.2025_schedule_b.page_2.field_14",
        type="money",
        blank="zero",
    )
    line_22 = field(
        context,
        "ma.source_documents.2025_schedule_b.page_2.field_15",
        type="money",
        blank="zero",
    )
    box_label = embedded("IF A LOSS, MARK AN X IN BOX")
    line_label_part_1 = embedded(
        "23 Short-term losses available for carryover in 2026. Combine lines 21 and 22 and enter result here"
    )
    line_label_part_2 = embedded(
        "and in line 40, omit lines 24 through 28, and complete Part 3"
    )
    if line_21_is_loss is not True:
        return value(
            boolean(False),
            evidence=[box_label, line_label_part_1, line_label_part_2],
        )
    if line_21 - line_22 > dollars(0):
        return value(
            boolean(True),
            evidence=[box_label, line_label_part_1, line_label_part_2],
        )
    return value(
        boolean(False),
        evidence=[box_label, line_label_part_1, line_label_part_2],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_b.page_2.field_9",
    type="boolean",
    mode="calculated",
    provides="short_term_losses_carryover_next_year_is_loss",
)
def schedule_b_line_40_is_loss(context):
    line_23_is_loss = field(
        context,
        "ma.source_documents.2025_schedule_b.page_2.field_8",
        type="boolean",
    )
    line_40 = field(
        context,
        "ma.source_documents.2025_schedule_b.page_2.field_3",
        type="money",
        blank="zero",
    )
    box_label = embedded("IF A LOSS, MARK AN X IN BOX")
    line_label_part_1 = embedded(
        "40 Massachusetts available short-term losses for carryover in 2026. Enter amount from line 23. If line 23 was not"
    )
    line_label_part_2 = embedded("completed, enter 0")
    if line_23_is_loss is True and line_40 > dollars(0):
        return value(
            boolean(True),
            evidence=[box_label, line_label_part_1, line_label_part_2],
        )
    return value(
        boolean(False),
        evidence=[box_label, line_label_part_1, line_label_part_2],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_b.page_2.field_10",
    type="money",
    mode="calculated",
    provides="short_term_capital_gains_combined",
)
def schedule_b_line_19a_short_term_capital_gains_combined(context):
    line_15 = field(
        context,
        "ma.source_documents.2025_schedule_b.page_1.field_25",
        type="money",
        blank="zero",
    )
    line_16 = field(
        context,
        "ma.source_documents.2025_schedule_b.page_1.field_26",
        type="money",
        blank="zero",
    )
    line_17 = field(
        context,
        "ma.source_documents.2025_schedule_b.page_1.field_27",
        type="money",
        blank="zero",
    )
    line_18 = field(
        context,
        "ma.source_documents.2025_schedule_b.page_1.field_28",
        type="money",
        blank="zero",
    )
    form_label = embedded(
        "Line 19a. Combine lines 15, 16, 17 and 18. Full-year residents, omit line 19b and enter this amount in line 19c; Part-year residents and nonresidents, complete lines 19b and 19c."
    )
    line_instruction = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0006",
        "19a. Combine lines 15, 16, 17 and 18.\nEnter here and in line 19c.",
    )
    combined = line_15 - line_16 - line_17 - line_18
    return value(abs(combined), evidence=[form_label, line_instruction])


@field_rule(
    target="ma.source_documents.2025_schedule_b.page_2.field_11",
    type="money",
    mode="user_entry",
)
def schedule_b_line_19b_part_year_nonresident_short_term_capital_losses(context):
    form_label = embedded("Line 19b. Part-Year/Nonresidents only. See instructions.")
    nrpy_instruction = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0015",
        "Part-year residents, enter the amount of loss\ntransactions included in lines 16 and 17 conducted\nwhile you were domiciled in another state or coun\u00ad\ntry that were not associated with a trade or busi\u00ad\nness in Massachusetts. Must be less than 0;\n\nNonresidents, enter the amount of loss transac\u00ad\ntions included in lines 16 and 17 that were not as\u00ad\nsociated with a trade or business in Massachu\u00ad\nsetts. Must be less than 0.",
    )
    form_1_exemptions = semantic_value(
        context,
        "return.exemptions.total",
        type="money",
    )
    if form_1_exemptions is not None:
        return no_value(evidence=[form_label])
    form_1_nrpy_exemptions = semantic_value(
        context,
        "total_exemptions_amount",
        type="money",
    )
    if form_1_nrpy_exemptions is None:
        is_full_year = fact(
            context,
            "taxpayer.is_full_year_resident",
            type="boolean",
            label="Were you a full-year resident of Massachusetts?",
        )
        if is_full_year is None or is_full_year:
            return no_value(evidence=[form_label])
    excluded_losses = fact(
        context,
        "part_year_nonresident_short_term_capital_losses",
        type="money",
        label="Part-year/nonresident excluded short-term capital losses",
        description="Loss transactions included in Schedule B, lines 16 and 17 that were not associated with a trade or business in Massachusetts (conducted while domiciled in another state or country for part-year residents, or all non-Massachusetts business losses for nonresidents; enter as a positive amount).",
    )
    if excluded_losses is None:
        return no_value(evidence=[form_label, nrpy_instruction])
    return value(excluded_losses, evidence=[form_label, nrpy_instruction])


@field_rule(
    target="ma.source_documents.2025_schedule_b.page_2.field_12",
    type="money",
    mode="calculated",
    provides="short_term_capital_gains_combined_after_exclusions",
)
def schedule_b_line_19c_short_term_capital_gains_combined_after_exclusions(context):
    line_19a_is_loss = field(
        context,
        "ma.source_documents.2025_schedule_b.page_2.field_4",
        type="boolean",
    )
    line_19a = field(
        context,
        "ma.source_documents.2025_schedule_b.page_2.field_10",
        type="money",
        blank="zero",
    )
    line_19b = field(
        context,
        "ma.source_documents.2025_schedule_b.page_2.field_11",
        type="money",
        blank="zero",
    )
    form_label = embedded(
        "Line 19c. Exclude line 19b (losses) from line 19a. If 0 or greater, omit lines 20 through 23 and enter this amount in line 24. If less than 0, complete line 20."
    )
    line_instruction = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0006",
        "19a. Combine lines 15, 16, 17 and 18.\nEnter here and in line 19c.",
    )
    if line_19a_is_loss is True:
        result = abs(line_19a - line_19b)
    else:
        result = line_19a + line_19b
    return value(result, evidence=[form_label, line_instruction])

@field_rule(
    target="ma.source_documents.2025_schedule_b.page_2.field_13",
    type="money",
    mode="calculated",
    provides="short_term_losses_applied_against_interest_and_dividends",
)
def schedule_b_line_20_short_term_losses_applied_against_interest_and_dividends(context):
    line_19c_is_loss = field(
        context,
        "ma.source_documents.2025_schedule_b.page_2.field_6",
        type="boolean",
    )
    line_19c = field(
        context,
        "ma.source_documents.2025_schedule_b.page_2.field_12",
        type="money",
        blank="zero",
    )
    line_9 = field(
        context,
        "ma.source_documents.2025_schedule_b.page_1.field_17",
        type="money",
        blank="zero",
    )
    form_label = embedded(
        "Line 20. Short-term losses applied against interest and dividends. Enter the smaller of line 9 or line 19c (considered as a positive amount). Not more than $2,000."
    )
    line_instruction = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0006",
        "If line 19c is zero or greater, go to\nline 24. If line 19 c is zero or less, enter the smaller\nof line 9 or line 19c on line 20 (considered as a\npositive amount). Not more than $2,000.",
    )
    if line_19c_is_loss is not True:
        return no_value(evidence=[form_label, line_instruction])
    applied = min(line_9, line_19c, dollars(2000))
    return value(applied, evidence=[form_label, line_instruction])


@field_rule(
    target="ma.source_documents.2025_schedule_b.page_2.field_14",
    type="money",
    mode="calculated",
    provides="available_short_term_losses",
)
def schedule_b_line_21_available_short_term_losses(context):
    line_19c_is_loss = field(
        context,
        "ma.source_documents.2025_schedule_b.page_2.field_6",
        type="boolean",
    )
    line_19c = field(
        context,
        "ma.source_documents.2025_schedule_b.page_2.field_12",
        type="money",
        blank="zero",
    )
    line_20 = field(
        context,
        "ma.source_documents.2025_schedule_b.page_2.field_13",
        type="money",
        blank="zero",
    )
    form_label = embedded(
        "Line 21. Available short-term losses. Combine lines 19c and 20. See instructions."
    )
    line_20_instruction = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0006",
        "If line 19c is zero or greater, go to\nline 24.",
    )
    line_21_instruction = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0006",
        "Line 21. Available Short-Term Losses\nCombine lines 19c and 20. This amount should\nbe 0 or less. If line 21 is less than 0, go to line\n22. If line 21 is 0, omit lines 22 through 28 and\ngo to Part 3.",
    )
    if line_19c_is_loss is not True:
        return no_value(evidence=[form_label, line_20_instruction])
    available_loss = max(dollars(0), line_19c - line_20)
    return value(available_loss, evidence=[form_label, line_21_instruction])


@field_rule(
    target="ma.source_documents.2025_schedule_b.page_2.field_15",
    type="money",
    mode="calculated",
    provides="short_term_losses_applied_against_long_term_gains",
)
def schedule_b_line_22_short_term_losses_applied_against_long_term_gains(context):
    line_21_is_loss = field(
        context,
        "ma.source_documents.2025_schedule_b.page_2.field_7",
        type="boolean",
    )
    line_21 = field(
        context,
        "ma.source_documents.2025_schedule_b.page_2.field_14",
        type="money",
        blank="zero",
    )
    form_label = embedded(
        "Line 22. Short-term losses applied against long-term gains. See instructions."
    )
    line_21_instruction = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0006",
        "If Schedule B, line 21 is a loss and Schedule D, line\n13 is a loss, omit line 22, enter the amount from\nline 21 in line 23 and line 40, omit lines 24 through\n28 and complete Part 3.",
    )
    line_22_instruction = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0006",
        "Line 22. Short-Term Losses Applied\nAgainst Long-Term Gains\nIf Schedule B, line 21 is a loss and Schedule D, line\n13 is greater than 0, enter the smaller of Schedule\nB, line 21 (considered as a positive amount) or\nSchedule D, line 13 in Schedule B, line 22 and in\nSchedule D, line 14.",
    )
    if line_21_is_loss is not True or line_21 <= dollars(0):
        return no_value(evidence=[form_label, line_21_instruction, line_22_instruction])
    sched_d_line_13_is_loss = semantic_value(
        context,
        "capital_gains_subtotal_after_collectibles_is_loss",
        type="boolean",
    )
    sched_d_line_13 = semantic_value(
        context,
        "capital_gains_subtotal_after_collectibles_amount",
        type="money",
    )
    if (
        sched_d_line_13_is_loss is not True
        and sched_d_line_13 is not None
        and sched_d_line_13 > dollars(0)
    ):
        return value(
            min(line_21, sched_d_line_13),
            evidence=[form_label, line_22_instruction],
        )
    dis_line_16_is_loss = semantic_value(
        context,
        "subtotal_combine_line_14_and_line_15_is_loss",
        type="boolean",
    )
    dis_line_16_raw = semantic_value(
        context,
        "subtotal_combine_line_14_and_line_15",
        type="money",
    )
    if dis_line_16_is_loss is True or dis_line_16_raw is None:
        dis_line_16 = dollars(0)
    else:
        dis_line_16 = max(dollars(0), dis_line_16_raw)
    dis_col_a = semantic_value(
        context,
        "subtotal_combine_line_1_and_line_2_col_a",
        type="money",
        blank="zero",
    )
    dis_col_b = semantic_value(
        context,
        "subtotal_combine_line_1_and_line_2_col_b",
        type="money",
        blank="zero",
    )
    dis_col_c = semantic_value(
        context,
        "subtotal_combine_line_1_and_line_2_col_c",
        type="money",
        blank="zero",
    )
    dis_col_d = semantic_value(
        context,
        "subtotal_combine_line_1_and_line_2_col_d",
        type="money",
        blank="zero",
    )
    dis_col_e = semantic_value(
        context,
        "subtotal_combine_line_1_and_line_2_col_e",
        type="money",
        blank="zero",
    )
    dis_col_f = semantic_value(
        context,
        "subtotal_combine_line_1_and_line_2_col_f",
        type="money",
        blank="zero",
    )
    dis_gains_total = (
        dis_line_16
        + max(dollars(0), dis_col_a)
        + max(dollars(0), dis_col_b)
        + max(dollars(0), dis_col_c)
        + max(dollars(0), dis_col_d)
        + max(dollars(0), dis_col_e)
        + max(dollars(0), dis_col_f)
    )
    if dis_gains_total > dollars(0):
        return value(
            min(line_21, dis_gains_total),
            evidence=[form_label, line_22_instruction],
        )
    return no_value(evidence=[form_label, line_21_instruction, line_22_instruction])


@field_rule(
    target="ma.source_documents.2025_schedule_b.page_2.field_16",
    type="money",
    mode="calculated",
    provides="short_term_losses_available_for_carryover",
)
def schedule_b_line_23_short_term_losses_available_for_carryover(context):
    line_21_is_loss = field(
        context,
        "ma.source_documents.2025_schedule_b.page_2.field_7",
        type="boolean",
    )
    line_21 = field(
        context,
        "ma.source_documents.2025_schedule_b.page_2.field_14",
        type="money",
        blank="zero",
    )
    line_22 = field(
        context,
        "ma.source_documents.2025_schedule_b.page_2.field_15",
        type="money",
        blank="zero",
    )
    form_label = embedded(
        "Line 23. Short-term losses available for carryover in 2026. Combine lines 21 and 22 and enter result here and in line 40, omit lines 24 through 28, and complete Part 3."
    )
    line_21_instruction = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0006",
        "Line 21. Available Short-Term Losses\nCombine lines 19c and 20. This amount should\nbe 0 or less. If line 21 is less than 0, go to line\n22. If line 21 is 0, omit lines 22 through 28 and\ngo to Part 3.",
    )
    if line_21_is_loss is not True:
        return no_value(evidence=[form_label, line_21_instruction])
    carryover_loss = max(dollars(0), line_21 - line_22)
    return value(carryover_loss, evidence=[form_label, line_21_instruction])


@field_rule(
    target="ma.source_documents.2025_schedule_b.page_2.field_17",
    type="money",
    mode="calculated",
    provides="short_term_gains_and_long_term_gains_on_collectibles",
)
def schedule_b_line_24_short_term_gains_and_long_term_gains_on_collectibles(context):
    line_19c_is_loss = field(
        context,
        "ma.source_documents.2025_schedule_b.page_2.field_6",
        type="boolean",
    )
    line_19c = field(
        context,
        "ma.source_documents.2025_schedule_b.page_2.field_12",
        type="money",
        blank="zero",
    )
    form_label = embedded(
        "Line 24. Short-term gains and long-term gains on collectibles. Enter amount from line 19c. See instructions."
    )
    line_23_label = embedded(
        "Line 23. Short-term losses available for carryover in 2026. Combine lines 21 and 22 and enter result here and in line 40, omit lines 24 through 28, and complete Part 3."
    )
    form_1_instruction = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0006",
        "Line 24. Short-Term Gains and Long-Term\nGains on Collectibles\nEnter the amount from Schedule B, line 19c.",
    )
    nrpy_instruction = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0015",
        "Enter the amount from Schedule B, line 19c. Not\nless than 0. If Schedule D, line 13 is 0 or greater,\nomit line 25 and enter the amount from line 24\nin line 26. If Schedule D, line 13 is a loss, go to\nSchedule B, line 25.",
    )
    if line_19c_is_loss is True:
        return no_value(evidence=[form_label, line_23_label])
    return value(
        max(dollars(0), line_19c),
        evidence=[form_label, form_1_instruction, nrpy_instruction],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_b.page_2.field_18",
    type="money",
    mode="calculated",
    provides="long_term_losses_applied_against_short_term_gain",
)
def schedule_b_line_25_long_term_losses_applied_against_short_term_gain(context):
    line_24 = field(
        context,
        "ma.source_documents.2025_schedule_b.page_2.field_17",
        type="money",
    )
    form_label = embedded(
        "Line 25. Long-term losses applied against short-term gain. See instructions."
    )
    line_24_instruction = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0006",
        "Line 24. Short-Term Gains and Long-Term\nGains on Collectibles\nEnter the amount from Schedule B, line 19c. If\nSchedule D, line 13 is 0 or greater, omit line 25 and\nenter the amount from line 24 in line 26. If Sched\u00ad\nule D, line 13 is a loss, go to Schedule B, line 25.",
    )
    form_1_instruction = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0006",
        "Line 25. Long-Term Losses Applied\nAgainst Short-Term Gains\nIf Schedule B, line 24 is greater than 0, and Sched\u00ad\nule D, line 13 is a loss, enter the smaller of Sched\u00ad\nule B, line 24 or Schedule D, line 13 (considered\nas a positive amount) in Schedule B, line 25 and in\nSchedule D, line 14.",
    )
    nrpy_instruction = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0015",
        "If Schedule B, line 24 is greater than 0, and Sched\u00ad\nule D, line 13 is a loss, enter the smaller of Sched\u00ad\nule B, line 24 or Schedule D, line 13 (considered\nas a positive amount) in Schedule B, line 25 and in\nSchedule D, line 14.",
    )
    if line_24 is None or line_24 <= dollars(0):
        return no_value(
            evidence=[form_label, line_24_instruction, form_1_instruction, nrpy_instruction]
        )
    sched_d_line_13_is_loss = semantic_value(
        context,
        "capital_gains_subtotal_after_collectibles_is_loss",
        type="boolean",
    )
    sched_d_line_13 = semantic_value(
        context,
        "capital_gains_subtotal_after_collectibles_amount",
        type="money",
    )
    if (
        sched_d_line_13_is_loss is True
        and sched_d_line_13 is not None
        and sched_d_line_13 > dollars(0)
    ):
        return value(
            min(line_24, sched_d_line_13),
            evidence=[form_label, form_1_instruction, nrpy_instruction],
        )
    dis_line_16_is_loss = semantic_value(
        context,
        "subtotal_combine_line_14_and_line_15_is_loss",
        type="boolean",
    )
    dis_line_16 = semantic_value(
        context,
        "subtotal_combine_line_14_and_line_15",
        type="money",
    )
    if (
        dis_line_16_is_loss is True
        and dis_line_16 is not None
        and dis_line_16 > dollars(0)
    ):
        return value(
            min(line_24, dis_line_16),
            evidence=[form_label, form_1_instruction, nrpy_instruction],
        )
    return no_value(
        evidence=[form_label, line_24_instruction, form_1_instruction, nrpy_instruction]
    )


@field_rule(
    target="ma.source_documents.2025_schedule_b.page_2.field_19",
    type="money",
    mode="calculated",
    provides="short_term_gains_after_long_term_losses",
)
def schedule_b_line_26_short_term_gains_after_long_term_losses(context):
    line_24 = field(
        context,
        "ma.source_documents.2025_schedule_b.page_2.field_17",
        type="money",
    )
    line_25 = field(
        context,
        "ma.source_documents.2025_schedule_b.page_2.field_18",
        type="money",
        blank="zero",
    )
    form_label = embedded("Line 26. Subtotal. Subtract line 25 from line 24.")
    omit_instruction = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0006",
        "Line 21. Available Short-Term Losses\nCombine lines 19c and 20. This amount should\nbe 0 or less. If line 21 is less than 0, go to line\n22. If line 21 is 0, omit lines 22 through 28 and\ngo to Part 3.",
    )
    line_24_instruction = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0006",
        "Enter the amount from Schedule B, line 19c. If\nSchedule D, line 13 is 0 or greater, omit line 25 and\nenter the amount from line 24 in line 26.",
    )
    if line_24 is None:
        return no_value(evidence=[form_label, omit_instruction])
    result = max(dollars(0), line_24 - line_25)
    return value(result, evidence=[form_label, line_24_instruction])

@field_rule(
    target="ma.source_documents.2025_schedule_b.page_2.field_20",
    type="money",
    mode="calculated",
    provides="long_term_gains_deduction",
)
def schedule_b_long_term_gains_deduction(context):
    line_11 = field(
        context,
        "ma.source_documents.2025_schedule_b.page_1.field_19",
        type="money",
    )
    line_26 = field(
        context,
        "ma.source_documents.2025_schedule_b.page_2.field_19",
        type="money",
    )
    source_embedded = embedded(
        "27 Long-term gains deduction. Complete only if lines 11 and 26 are greater than 0. From worksheet in instructions. . . . 27"
    )
    source_heading = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0006",
        "Schedule B, Line 27 Worksheet. Long-Term\nGains Deduction\nComplete only if line 26 is greater than 0 and there\nis an entry in line 11",
    )
    if (
        line_11 is None
        or line_11 <= dollars(0)
        or line_26 is None
        or line_26 <= dollars(0)
    ):
        return no_value(evidence=[source_embedded, source_heading])

    line_10 = field(
        context,
        "ma.source_documents.2025_schedule_b.page_1.field_18",
        type="money",
        blank="zero",
    )
    line_12 = field(
        context,
        "ma.source_documents.2025_schedule_b.page_1.field_20",
        type="money",
        blank="zero",
    )
    line_13b = field(
        context,
        "ma.source_documents.2025_schedule_b.page_1.field_22",
        type="money",
        blank="zero",
    )
    line_16 = field(
        context,
        "ma.source_documents.2025_schedule_b.page_1.field_26",
        type="money",
        blank="zero",
    )
    line_17 = field(
        context,
        "ma.source_documents.2025_schedule_b.page_1.field_27",
        type="money",
        blank="zero",
    )
    line_18 = field(
        context,
        "ma.source_documents.2025_schedule_b.page_1.field_28",
        type="money",
        blank="zero",
    )
    line_19b = field(
        context,
        "ma.source_documents.2025_schedule_b.page_2.field_11",
        type="money",
        blank="zero",
    )
    line_25 = field(
        context,
        "ma.source_documents.2025_schedule_b.page_2.field_18",
        type="money",
        blank="zero",
    )

    ws_line_1 = line_11
    ws_line_2 = max(dollars(0), line_10 + line_12 - line_13b)
    ws_line_3 = max(dollars(0), line_16 + line_17 + line_18 + line_25 - line_19b)
    if ws_line_3 <= ws_line_2:
        ws_line_4 = dollars(0)
    else:
        ws_line_4 = ws_line_2 - ws_line_3

    ws_line_5 = max(dollars(0), ws_line_1 + ws_line_4)
    ws_line_6 = round_dollars(ws_line_5 * 0.5)
    ws_line_7 = line_26
    ws_line_8 = max(dollars(0), min(ws_line_6, ws_line_7))

    return value(
        ws_line_8,
        evidence=[
            source_embedded,
            source_heading,
            instruction(
                "ma.source_documents.2025_form_1_instructions.section_0006",
                "1. Enter amount from\nSchedule B, line 11 . . . . . .",
            ),
            instruction(
                "ma.source_documents.2025_form_1_instructions.section_0006",
                "2. Enter the total of Schedule B,\nlines 10 and 12 . . . . . . .",
            ),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0016",
                "2. Enter the total of Schedule\nB, lines 10 and 12, minus\nline 13b . . . . . . . .",
            ),
            instruction(
                "ma.source_documents.2025_form_1_instructions.section_0006",
                "3. Enter the total of Schedule\nB, lines 16, 17, 18, and 25 . .",
            ),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0016",
                "3. Enter the total of Schedule\nB, lines 16, 17, 18, and 25,\nthen exclude line 19b . . .",
            ),
            instruction(
                "ma.source_documents.2025_form_1_instructions.section_0006",
                "4. If line 3, considered as a positive amount,\nis less than line 2, enter 0 If line 3, considered\nas a positive amount, is greater\nthan line 2, combine lines\n2 and 3 . . . . . . . . . .",
            ),
            instruction(
                "ma.source_documents.2025_form_1_instructions.section_0006",
                "5. Combine lines 1 and 4 . . .",
            ),
            instruction(
                "ma.source_documents.2025_form_1_instructions.section_0006",
                "6. Multiply line 5 by .5 (50%) .",
            ),
            instruction(
                "ma.source_documents.2025_form_1_instructions.section_0006",
                "7. Enter the amount from\nSchedule B, line 26 . . . . .",
            ),
            instruction(
                "ma.source_documents.2025_form_1_instructions.section_0006",
                "8. Enter the smaller of line 6 or\nline 7 here and on Schedule B,\nline 27 Not less than 0 . . . .",
            ),
        ],
    )

@field_rule(target='ma.source_documents.2025_schedule_b.page_2.field_21', type='money', mode='calculated', provides='short_term_gains_after_long_term_gains_deduction')
def schedule_b_short_term_gains_after_long_term_gains_deduction(context):
    line_26 = field(context, 'ma.source_documents.2025_schedule_b.page_2.field_19', type='money')
    evidence = [embedded('28 Short-term gains after long-term gains deduction. Subtract line 27 from line 26 . . . . . . . . . . . . . . . .')]
    if line_26 is None:
        return no_value(evidence=[embedded('28 Short-term gains after long-term gains deduction. Subtract line 27 from line 26 . . . . . . . . . . . . . . . .')])
    line_27 = field(context, 'ma.source_documents.2025_schedule_b.page_2.field_20', type='money', blank='zero')
    result = max(dollars(0), line_26 - line_27)
    return value(result, evidence=[embedded('28 Short-term gains after long-term gains deduction. Subtract line 27 from line 26 . . . . . . . . . . . . . . . .')])

@field_rule(target='ma.source_documents.2025_schedule_b.page_2.field_22', type='money', mode='calculated', provides='net_interest_and_dividends_part_3')
def schedule_b_net_interest_and_dividends_part_3(context):
    line_9 = field(context, 'ma.source_documents.2025_schedule_b.page_1.field_17', type='money', blank='zero')
    evidence = [embedded('29 Enter the amount from line 9 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .')]
    return value(line_9, evidence=[embedded('29 Enter the amount from line 9 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .')])

@field_rule(target='ma.source_documents.2025_schedule_b.page_2.field_23', type='money', mode='calculated', provides='short_term_losses_applied_against_interest_and_dividends_part_3')
def schedule_b_short_term_losses_applied_against_interest_and_dividends_part_3(context):
    line_20 = field(context, 'ma.source_documents.2025_schedule_b.page_2.field_13', type='money')
    evidence = [embedded('30 Short-term losses applied against interest and dividends. Enter the amount from line 20 . . . . . . . . . . . . . . . . . . .')]
    if line_20 is None:
        return no_value(evidence=[embedded('30 Short-term losses applied against interest and dividends. Enter the amount from line 20 . . . . . . . . . . . . . . . . . . .')])
    return value(line_20, evidence=[embedded('30 Short-term losses applied against interest and dividends. Enter the amount from line 20 . . . . . . . . . . . . . . . . . . .')])

@field_rule(target='ma.source_documents.2025_schedule_b.page_2.field_24', type='money', mode='calculated', provides='subtotal_interest_and_dividends')
def schedule_b_subtotal_interest_and_dividends(context):
    line_29 = field(context, 'ma.source_documents.2025_schedule_b.page_2.field_22', type='money', blank='zero')
    line_30 = field(context, 'ma.source_documents.2025_schedule_b.page_2.field_23', type='money', blank='zero')
    evidence = [embedded('31 Subtotal interest and dividends. Subtract line 30 from line 29. See instructions . . . . . . . . . . . . . . . .')]
    subtotal = line_29 - line_30
    return value(max(dollars(0), subtotal), evidence=[embedded('31 Subtotal interest and dividends. Subtract line 30 from line 29. See instructions . . . . . . . . . . . . . . . .')])

@field_rule(
    target="ma.source_documents.2025_schedule_b.page_2.field_25",
    type="money",
    mode="calculated",
    provides="long_term_losses_applied_against_interest_and_dividends",
)
def schedule_b_line_32_long_term_losses_applied_against_interest_and_dividends(context):
    line_31 = field(
        context,
        "ma.source_documents.2025_schedule_b.page_2.field_24",
        type="money",
        blank="zero",
    )
    form_label = embedded(
        "Line 32. Long-term losses applied against interest and dividends (from worksheet) Not more than $2,000."
    )
    line_32_instruction = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0007",
        "Line 32. Long-Term Losses Applied\nAgainst Interest and Dividends\nIf Schedule B, line 31 is a positive amount and\nSchedule D, line 15 is a loss, complete the Long-\nTerm Capital Losses Applied Against Interest and\nDividends Worksheet for Schedule B, Line 32\nand Schedule D, Line 16.",
    )
    ws_heading = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0007",
        "Schedule B, Line 32 and Schedule D, Line 16\nWorksheet. Long-Term Capital Losses Applied\nAgainst Interest and Dividends\n\nComplete only if Schedule B, line 31 is a positive\namount and Schedule D, line 15 is a loss Enter all\nlosses as positive amounts",
    )
    if line_31 <= dollars(0):
        return no_value(evidence=[form_label, line_32_instruction, ws_heading])

    sched_d_line_15_is_loss = semantic_value(
        context,
        "capital_gains_subtotal_after_loss_offset_is_loss",
        type="boolean",
    )
    sched_d_line_15 = semantic_value(
        context,
        "capital_gains_subtotal_after_loss_offset_amount",
        type="money",
    )
    dis_line_18_is_loss = semantic_value(
        context,
        "subtotal_after_capital_losses_applied_is_loss",
        type="boolean",
    )
    dis_line_18 = semantic_value(
        context,
        "subtotal_after_capital_losses_applied",
        type="money",
    )

    if (
        sched_d_line_15_is_loss is True
        and sched_d_line_15 is not None
        and sched_d_line_15 > dollars(0)
    ):
        ws_line_5 = sched_d_line_15
    elif (
        dis_line_18_is_loss is True
        and dis_line_18 is not None
        and dis_line_18 > dollars(0)
    ):
        ws_line_5 = dis_line_18
    else:
        return no_value(evidence=[form_label, line_32_instruction, ws_heading])

    line_29 = field(
        context,
        "ma.source_documents.2025_schedule_b.page_2.field_22",
        type="money",
        blank="zero",
    )
    line_30 = field(
        context,
        "ma.source_documents.2025_schedule_b.page_2.field_23",
        type="money",
        blank="zero",
    )

    ws_line_1_cite = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0007",
        "1. Enter amount from\nSchedule B, line 29",
    )
    ws_line_2_cite = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0007",
        "2. Enter the lesser of\nline 1 or $2,000",
    )
    ws_line_3_cite = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0007",
        "3. Enter the amount from\nSchedule B, line 30",
    )
    ws_line_4_cite = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0007",
        "4. Subtract line 3 from line 2 If 0 or less\nomit the remainder of worksheet\nOtherwise, complete lines 5\nand 6",
    )
    ws_line_5_cite = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0007",
        "5. Enter any loss from Schedule D, line 15\nas a positive amount\nOtherwise, enter 0",
    )
    ws_line_6_cite = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0007",
        "6. If line 4 is less than or equal to line 5, enter line 4\nhere and in Schedule B, line 32 and in Schedule D,\nline 16 If line 4 is larger than line 5, enter line 5\nhere and in Schedule B, line 32\nand in Schedule D, line 16",
    )

    ws_line_1 = line_29
    ws_line_2 = min(ws_line_1, dollars(2000))
    ws_line_3 = line_30
    ws_line_4 = ws_line_2 - ws_line_3
    if ws_line_4 <= dollars(0):
        return no_value(
            evidence=[
                form_label,
                line_32_instruction,
                ws_heading,
                ws_line_1_cite,
                ws_line_2_cite,
                ws_line_3_cite,
                ws_line_4_cite,
            ]
        )

    ws_line_6 = min(ws_line_4, ws_line_5)
    return value(
        ws_line_6,
        evidence=[
            form_label,
            line_32_instruction,
            ws_heading,
            ws_line_1_cite,
            ws_line_2_cite,
            ws_line_3_cite,
            ws_line_4_cite,
            ws_line_5_cite,
            ws_line_6_cite,
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_b.page_2.field_26",
    type="money",
    mode="calculated",
    provides="adjusted_interest_and_dividends",
)
def schedule_b_adjusted_interest_and_dividends(context):
    line_31 = field(
        context,
        "ma.source_documents.2025_schedule_b.page_2.field_24",
        type="money",
        blank="zero",
    )
    line_32 = field(
        context,
        "ma.source_documents.2025_schedule_b.page_2.field_25",
        type="money",
        blank="zero",
    )
    source = embedded(
        "33 Adjusted interest and dividends. Subtract line 32 from line 31 . . . . . . . . . . . . . . . . ."
    )
    result = max(dollars(0), line_31 - line_32)
    return value(result, evidence=[source])


@field_rule(
    target="ma.source_documents.2025_schedule_b.page_2.field_27",
    type="money",
    mode="calculated",
    provides="short_term_gains_after_long_term_gains_deduction_part_3",
)
def schedule_b_short_term_gains_after_long_term_gains_deduction_part_3(context):
    line_28 = field(
        context,
        "ma.source_documents.2025_schedule_b.page_2.field_21",
        type="money",
    )
    source = embedded(
        "34 Enter the amount from line 28 . . . . . . . . . . . . . . . . . . . . . . . . . . . . ."
    )
    if line_28 is None:
        return no_value(evidence=[source])
    return value(line_28, evidence=[source])


@field_rule(
    target="ma.source_documents.2025_schedule_b.page_2.field_28",
    type="money",
    mode="calculated",
    provides="adjusted_gross_interest_dividends_and_certain_capital_gains",
)
def schedule_b_adjusted_gross_interest_dividends_and_certain_capital_gains(
    context,
):
    line_33 = field(
        context,
        "ma.source_documents.2025_schedule_b.page_2.field_26",
        type="money",
        blank="zero",
    )
    line_34 = field(
        context,
        "ma.source_documents.2025_schedule_b.page_2.field_27",
        type="money",
        blank="zero",
    )
    source = embedded(
        "35 Adjusted gross interest, dividends and certain capital gains. Add lines 33 and 34 . . . . . . . . . . . . . . . ."
    )
    total = line_33 + line_34
    if total == dollars(0) and line_33 == dollars(0) and line_34 == dollars(0):
        return no_value(evidence=[source])
    return value(total, evidence=[source])


@field_rule(
    target="ma.source_documents.2025_schedule_b.page_2.field_29",
    type="money",
    mode="calculated",
    provides="excess_exemptions",
)
def schedule_b_excess_exemptions(context):
    line_35 = field(
        context,
        "ma.source_documents.2025_schedule_b.page_2.field_28",
        type="money",
        blank="zero",
    )
    form_label_1 = embedded(
        "Excess exemptions (from worksheet), only if Form 1, line 18 is greater than Form 1, line 17 or"
    )
    form_label_2 = embedded(
        "Form 1-NR/PY, line 22 is greater than Form 1-NR/PY, line 21 and not married filing separately . . . . . . . . . . . . . . . 36"
    )
    form_1_instruction = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0007",
        "Line 36. Excess Exemptions\nEnter the amount from line 5 of the Schedule B,\nLine 36 and Schedule D, Line 20 Worksheet on\npage 11 (only if single, head of household or mar\u00ad\nried filing a joint return and Form 1, line 18 is\ngreater than Form 1, line 17).",
    )
    nrpy_instruction = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0020",
        "Line 36. Excess Exemptions\nEnter the amount from line 5 of the Schedule B, Line\n36 and Schedule D, Line 20 Worksheet on page 16\n(only if single, head of household or married filing\na joint return and Form 1-NR/PY, line 22 is greater\nthan Form 1-NR/PY, line 21).",
    )

    form_1_exemptions = semantic_value(
        context, "return.exemptions.total", type="money"
    )
    if form_1_exemptions is not None:
        form_1_status = choice(
            context,
            "filing_status",
            label="Filing status",
            options={
                "single": "Single",
                "married_filing_jointly": "Married filing jointly",
                "married_filing_separately": "Married filing separately",
                "head_of_household": "Head of household",
            },
        )
        form_1_income = semantic_value(
            context,
            "return.total_5_percent_income_after_deductions",
            type="money",
            blank="zero",
        )
        if (
            form_1_status == "married_filing_separately"
            or form_1_exemptions <= form_1_income
        ):
            return no_value(
                evidence=[form_label_1, form_label_2, form_1_instruction]
            )
        excess = form_1_exemptions - form_1_income
        return value(
            min(excess, line_35),
            evidence=[form_label_1, form_label_2, form_1_instruction],
        )

    nrpy_exemptions = semantic_value(
        context, "allowable_exemptions", type="money"
    )
    if nrpy_exemptions is not None:
        nrpy_status = choice(
            context,
            "filing_status",
            label="Filing status",
            options={
                "single": "Single",
                "married_filing_jointly": "Married filing jointly",
                "married_filing_separately": "Married filing separately",
                "head_of_household": "Head of household",
            },
        )
        nrpy_income = semantic_value(
            context,
            "income_after_deductions_5_percent",
            type="money",
            blank="zero",
        )
        if (
            nrpy_status == "married_filing_separately"
            or nrpy_exemptions <= nrpy_income
        ):
            return no_value(
                evidence=[form_label_1, form_label_2, nrpy_instruction]
            )
        excess = nrpy_exemptions - nrpy_income
        return value(
            min(excess, line_35),
            evidence=[form_label_1, form_label_2, nrpy_instruction],
        )

    return no_value(
        evidence=[
            form_label_1,
            form_label_2,
            form_1_instruction,
            nrpy_instruction,
        ]
    )


@field_rule(
    target="ma.source_documents.2025_schedule_b.page_2.field_30",
    type="money",
    mode="calculated",
    provides="adjusted_gross_interest_dividends_and_capital_gains_after_exemptions",
)
def schedule_b_adjusted_gross_interest_dividends_and_capital_gains_after_exemptions(
    context,
):
    line_35 = field(
        context,
        "ma.source_documents.2025_schedule_b.page_2.field_28",
        type="money",
        blank="zero",
    )
    line_36 = field(
        context,
        "ma.source_documents.2025_schedule_b.page_2.field_29",
        type="money",
        blank="zero",
    )
    source = embedded(
        "37 Subtract line 36 from line 35. Not less than 0 . . . . . . . . . . . . . . . . . 37"
    )
    result = max(dollars(0), line_35 - line_36)
    return value(result, evidence=[source])

@field_rule(target='ma.source_documents.2025_schedule_b.page_2.field_31', type='money', mode='calculated', provides='taxable_interest_and_dividends')
def schedule_b_taxable_interest_and_dividends(context):
    line_1 = field(context, 'ma.source_documents.2025_schedule_b.page_1.field_8', type='money')
    line_2 = field(context, 'ma.source_documents.2025_schedule_b.page_1.field_9', type='money')
    line_3 = field(context, 'ma.source_documents.2025_schedule_b.page_1.field_10', type='money')
    line_9 = field(context, 'ma.source_documents.2025_schedule_b.page_1.field_17', type='money', blank='zero')
    line_37 = field(context, 'ma.source_documents.2025_schedule_b.page_2.field_30', type='money', blank='zero')
    evidence = [embedded('If line 37 is greater than or equal to line 9, enter the amount from line 9 here and on Form 1, line 20'), embedded('or Form 1-NR/PY, line 24. If line 37 is less than line 9, enter the amount from line 37 here and on'), embedded('Form 1, line 20 or Form 1-NR/PY, line 24 . . . . . . . . . . . . . . . . . . . . . . . . . 38')]
    if line_1 is None and line_2 is None and line_3 is None and line_9 <= dollars(0) and line_37 <= dollars(0):
        return no_value(evidence=evidence)
    if line_37 >= line_9:
        return value(line_9, evidence=evidence)
    return value(line_37, evidence=evidence)
