@field_rule(target="ma.source_documents.2025_schedule_d.page_1.field_1", type="text", mode="user_entry")
def primary_taxpayer_first_name(context):
    first_name = fact(context, "taxpayer_first_name", type="text", label="Taxpayer's first name")
    return value(first_name, evidence=[embedded("FIRST NAME")])

@field_rule(target="ma.source_documents.2025_schedule_d.page_1.field_2", type="text", mode="user_entry")
def primary_taxpayer_middle_initial(context):
    middle_initial = fact(context, "taxpayer_middle_initial", type="text", label="Taxpayer's middle initial")
    return value(middle_initial, evidence=[embedded("M.I.")])

@field_rule(target="ma.source_documents.2025_schedule_d.page_1.field_3", type="text", mode="user_entry")
def primary_taxpayer_last_name(context):
    last_name = fact(context, "taxpayer_last_name", type="text", label="Taxpayer's last name")
    return value(last_name, evidence=[embedded("LAST NAME")])

@field_rule(target="ma.source_documents.2025_schedule_d.page_1.field_4", type="text", mode="user_entry")
def primary_taxpayer_social_security_number(context):
    ssn = fact(context, "taxpayer_ssn", type="text", label="Taxpayer's Social Security number")
    return value(ssn, evidence=[embedded("SOCIAL SECURITY NUMBER")])

@field_rule(
    target="ma.source_documents.2025_schedule_d.page_1.field_5",
    type="boolean",
    mode="user_entry",
)
def us_schedule_d_lines_8a_and_8b_is_loss(context):
    is_loss = fact(
        context,
        "us_schedule_d_lines_8a_and_8b_is_loss",
        type="boolean",
        label="U.S. Schedule D, lines 8a and 8b loss indicator",
    )
    return value(is_loss, evidence=[embedded("line 1. If A Loss, Mark An X In Box")])


@field_rule(
    target="ma.source_documents.2025_schedule_d.page_1.field_6",
    type="money",
    mode="user_entry",
)
def us_schedule_d_lines_8a_and_8b_amount(context):
    amount = fact(
        context,
        "us_schedule_d_lines_8a_and_8b_amount",
        type="money",
        label="U.S. Schedule D, lines 8a and 8b amount",
    )
    return value(
        amount,
        evidence=[
            embedded(
                "1 Enter amounts from U.S. Schedule D, lines 8a and 8b, col. h. See instructions"
            )
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_d.page_1.field_7",
    type="boolean",
    mode="user_entry",
)
def us_schedule_d_line_9_is_loss(context):
    is_loss = fact(
        context,
        "us_schedule_d_line_9_is_loss",
        type="boolean",
        label="U.S. Schedule D, line 9 loss indicator",
    )
    return value(is_loss, evidence=[embedded("line 2. If A Loss, Mark An X In Box")])


@field_rule(
    target="ma.source_documents.2025_schedule_d.page_1.field_8",
    type="money",
    mode="user_entry",
)
def us_schedule_d_line_9_amount(context):
    amount = fact(
        context,
        "us_schedule_d_line_9_amount",
        type="money",
        label="U.S. Schedule D, line 9 amount",
    )
    return value(
        amount,
        evidence=[
            embedded(
                "2 Enter amount from U.S. Schedule D, line 9, col. h. See instructions."
            )
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_d.page_1.field_9",
    type="boolean",
    mode="user_entry",
)
def us_schedule_d_line_10_is_loss(context):
    is_loss = fact(
        context,
        "us_schedule_d_line_10_is_loss",
        type="boolean",
        label="U.S. Schedule D, line 10 loss indicator",
    )
    return value(is_loss, evidence=[embedded("line 3. If A Loss, Mark An X In Box")])


@field_rule(
    target="ma.source_documents.2025_schedule_d.page_1.field_10",
    type="money",
    mode="user_entry",
)
def us_schedule_d_line_10_amount(context):
    amount = fact(
        context,
        "us_schedule_d_line_10_amount",
        type="money",
        label="U.S. Schedule D, line 10 amount",
    )
    return value(
        amount,
        evidence=[
            embedded(
                "3 Enter amount from U.S. Schedule D, line 10, col. h. See instructions."
            )
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_d.page_1.field_11",
    type="boolean",
    mode="user_entry",
)
def us_schedule_d_line_11_is_loss(context):
    is_loss = fact(
        context,
        "us_schedule_d_line_11_is_loss",
        type="boolean",
        label="U.S. Schedule D, line 11 loss indicator",
    )
    return value(is_loss, evidence=[embedded("line 4. If A Loss, Mark An X In Box")])


@field_rule(
    target="ma.source_documents.2025_schedule_d.page_1.field_12",
    type="money",
    mode="user_entry",
)
def us_schedule_d_line_11_amount(context):
    amount = fact(
        context,
        "us_schedule_d_line_11_amount",
        type="money",
        label="U.S. Schedule D, line 11 amount",
    )
    return value(
        amount,
        evidence=[
            embedded(
                "4 Enter amount from U.S. Schedule D, line 11, col. h. See instructions. . . . . . . . . . . . . . . . . . . . . . . . . . 4"
            )
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_d.page_1.field_13",
    type="boolean",
    mode="user_entry",
)
def us_schedule_d_line_12_is_loss(context):
    is_loss = fact(
        context,
        "us_schedule_d_line_12_is_loss",
        type="boolean",
        label="U.S. Schedule D, line 12 loss indicator",
    )
    return value(is_loss, evidence=[embedded("line 5. If A Loss, Mark An X In Box")])


@field_rule(
    target="ma.source_documents.2025_schedule_d.page_1.field_14",
    type="money",
    mode="user_entry",
)
def us_schedule_d_line_12_amount(context):
    amount = fact(
        context,
        "us_schedule_d_line_12_amount",
        type="money",
        label="U.S. Schedule D, line 12 amount",
    )
    return value(
        amount,
        evidence=[
            embedded(
                "5 Enter amount from U.S. Schedule D, line 12, col. h. See instructions. . . . . . . . . . . . . . . . . . . . . . . . . . 5"
            )
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_d.page_1.field_15",
    type="money",
    mode="user_entry",
)
def us_schedule_d_line_13_or_1040_line_7a_amount(context):
    amount = fact(
        context,
        "us_schedule_d_line_13_or_1040_line_7a_amount",
        type="money",
        label="U.S. Schedule D, line 13 or Form 1040, line 7a amount",
    )
    return value(
        amount,
        evidence=[
            embedded(
                "6 Enter amount from U.S. Schedule D, line 13, col. h. If U.S. Schedule D not filed, enter"
            )
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_d.page_1.field_16",
    type="boolean",
    mode="user_entry",
)
def ma_long_term_capital_gains_losses_form_4797_is_loss(context):
    is_loss = fact(
        context,
        "ma_long_term_capital_gains_losses_form_4797_is_loss",
        type="boolean",
        label="Massachusetts Form 4797 Part II long-term capital loss indicator",
    )
    return value(is_loss, evidence=[embedded("line 7. If A Loss, Mark An X In Box")])


@field_rule(
    target="ma.source_documents.2025_schedule_d.page_1.field_17",
    type="money",
    mode="user_entry",
)
def ma_long_term_capital_gains_losses_form_4797_amount(context):
    amount = fact(
        context,
        "ma_long_term_capital_gains_losses_form_4797",
        type="money",
        label="Massachusetts Form 4797 Part II long-term capital gains and losses amount",
    )
    return value(
        amount,
        evidence=[
            embedded(
                "7 Massachusetts long-term capital gains and losses from U.S. Form 4797, Part II"
            )
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_d.page_1.field_18",
    type="boolean",
    mode="calculated",
    provides="ma_prior_year_carryover_losses_is_loss",
)
def ma_prior_year_carryover_losses_is_loss(context):
    line_8 = field(
        context,
        "ma.source_documents.2025_schedule_d.page_1.field_19",
        type="money",
        blank="zero",
    )
    is_loss = boolean(line_8 > dollars(0))
    return value(
        is_loss,
        evidence=[
            embedded("If showing a loss, mark an X in box at left"),
            embedded(
                "8 Massachusetts carryover losses from prior years (from 2024 Schedule D, line 23)"
            ),
            instruction(
                "ma.source_documents.2025_form_1_instructions.section_0007",
                "Note: If showing a loss, be sure to mark over the\nX in the box to the left.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_d.page_1.field_19",
    type="money",
    mode="user_entry",
)
def ma_prior_year_carryover_losses_amount(context):
    amount = fact(
        context,
        "ma_prior_year_carryover_losses_amount",
        type="money",
        label="Massachusetts carryover losses from prior years",
        description="Total Massachusetts carryover losses from 2024 Massachusetts Schedule D, line 23 (enter as a positive amount).",
    )
    return value(
        amount,
        evidence=[
            embedded(
                "8 Massachusetts carryover losses from prior years (from 2024 Schedule D, line 23)"
            ),
            instruction(
                "ma.source_documents.2025_form_1_instructions.section_0011",
                "If you have a carryover loss from a prior year,\nenter in line 8 the total amount of Massachusetts\ncarryover losses from your 2024 Massachusetts\nSchedule D, line 23.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_d.page_1.field_20",
    type="boolean",
    mode="calculated",
    provides="long_term_capital_gains_losses_combined_is_loss",
)
def long_term_capital_gains_losses_combined_is_loss(context):
    line_1_is_loss = field(
        context, "ma.source_documents.2025_schedule_d.page_1.field_5", type="boolean"
    )
    line_1 = field(
        context,
        "ma.source_documents.2025_schedule_d.page_1.field_6",
        type="money",
        blank="zero",
    )
    line_2_is_loss = field(
        context, "ma.source_documents.2025_schedule_d.page_1.field_7", type="boolean"
    )
    line_2 = field(
        context,
        "ma.source_documents.2025_schedule_d.page_1.field_8",
        type="money",
        blank="zero",
    )
    line_3_is_loss = field(
        context, "ma.source_documents.2025_schedule_d.page_1.field_9", type="boolean"
    )
    line_3 = field(
        context,
        "ma.source_documents.2025_schedule_d.page_1.field_10",
        type="money",
        blank="zero",
    )
    line_4_is_loss = field(
        context, "ma.source_documents.2025_schedule_d.page_1.field_11", type="boolean"
    )
    line_4 = field(
        context,
        "ma.source_documents.2025_schedule_d.page_1.field_12",
        type="money",
        blank="zero",
    )
    line_5_is_loss = field(
        context, "ma.source_documents.2025_schedule_d.page_1.field_13", type="boolean"
    )
    line_5 = field(
        context,
        "ma.source_documents.2025_schedule_d.page_1.field_14",
        type="money",
        blank="zero",
    )
    line_6 = field(
        context,
        "ma.source_documents.2025_schedule_d.page_1.field_15",
        type="money",
        blank="zero",
    )
    line_7_is_loss = field(
        context, "ma.source_documents.2025_schedule_d.page_1.field_16", type="boolean"
    )
    line_7 = field(
        context,
        "ma.source_documents.2025_schedule_d.page_1.field_17",
        type="money",
        blank="zero",
    )
    line_8_is_loss = field(
        context, "ma.source_documents.2025_schedule_d.page_1.field_18", type="boolean"
    )
    line_8 = field(
        context,
        "ma.source_documents.2025_schedule_d.page_1.field_19",
        type="money",
        blank="zero",
    )

    signed_1 = -abs(line_1) if line_1_is_loss else line_1
    signed_2 = -abs(line_2) if line_2_is_loss else line_2
    signed_3 = -abs(line_3) if line_3_is_loss else line_3
    signed_4 = -abs(line_4) if line_4_is_loss else line_4
    signed_5 = -abs(line_5) if line_5_is_loss else line_5
    signed_7 = -abs(line_7) if line_7_is_loss else line_7
    signed_8 = -abs(line_8) if line_8_is_loss else line_8

    total = (
        signed_1
        + signed_2
        + signed_3
        + signed_4
        + signed_5
        + line_6
        + signed_7
        + signed_8
    )
    return value(
        boolean(total < dollars(0)),
        evidence=[
            embedded("If showing a loss, mark an X in box at left"),
            embedded("9 Combine lines 1 through 8"),
            instruction(
                "ma.source_documents.2025_form_1_instructions.section_0007",
                "Note: If showing a loss, be sure to mark over the\nX in the box to the left.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_d.page_1.field_21",
    type="money",
    mode="calculated",
    provides="long_term_capital_gains_losses_combined_amount",
)
def long_term_capital_gains_losses_combined_amount(context):
    line_1_is_loss = field(
        context, "ma.source_documents.2025_schedule_d.page_1.field_5", type="boolean"
    )
    line_1 = field(
        context,
        "ma.source_documents.2025_schedule_d.page_1.field_6",
        type="money",
        blank="zero",
    )
    line_2_is_loss = field(
        context, "ma.source_documents.2025_schedule_d.page_1.field_7", type="boolean"
    )
    line_2 = field(
        context,
        "ma.source_documents.2025_schedule_d.page_1.field_8",
        type="money",
        blank="zero",
    )
    line_3_is_loss = field(
        context, "ma.source_documents.2025_schedule_d.page_1.field_9", type="boolean"
    )
    line_3 = field(
        context,
        "ma.source_documents.2025_schedule_d.page_1.field_10",
        type="money",
        blank="zero",
    )
    line_4_is_loss = field(
        context, "ma.source_documents.2025_schedule_d.page_1.field_11", type="boolean"
    )
    line_4 = field(
        context,
        "ma.source_documents.2025_schedule_d.page_1.field_12",
        type="money",
        blank="zero",
    )
    line_5_is_loss = field(
        context, "ma.source_documents.2025_schedule_d.page_1.field_13", type="boolean"
    )
    line_5 = field(
        context,
        "ma.source_documents.2025_schedule_d.page_1.field_14",
        type="money",
        blank="zero",
    )
    line_6 = field(
        context,
        "ma.source_documents.2025_schedule_d.page_1.field_15",
        type="money",
        blank="zero",
    )
    line_7_is_loss = field(
        context, "ma.source_documents.2025_schedule_d.page_1.field_16", type="boolean"
    )
    line_7 = field(
        context,
        "ma.source_documents.2025_schedule_d.page_1.field_17",
        type="money",
        blank="zero",
    )
    line_8_is_loss = field(
        context, "ma.source_documents.2025_schedule_d.page_1.field_18", type="boolean"
    )
    line_8 = field(
        context,
        "ma.source_documents.2025_schedule_d.page_1.field_19",
        type="money",
        blank="zero",
    )

    signed_1 = -abs(line_1) if line_1_is_loss else line_1
    signed_2 = -abs(line_2) if line_2_is_loss else line_2
    signed_3 = -abs(line_3) if line_3_is_loss else line_3
    signed_4 = -abs(line_4) if line_4_is_loss else line_4
    signed_5 = -abs(line_5) if line_5_is_loss else line_5
    signed_7 = -abs(line_7) if line_7_is_loss else line_7
    signed_8 = -abs(line_8) if line_8_is_loss else line_8

    total = (
        signed_1
        + signed_2
        + signed_3
        + signed_4
        + signed_5
        + line_6
        + signed_7
        + signed_8
    )
    return value(
        abs(total),
        evidence=[
            embedded("9 Combine lines 1 through 8"),
            embedded("If showing a loss, mark an X in box at left"),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_d.page_1.field_22",
    type="boolean",
    mode="user_entry",
)
def ma_adjustments_is_loss(context):
    is_loss = fact(
        context,
        "ma_adjustments_is_loss",
        type="boolean",
        label="Massachusetts adjustments loss indicator",
        description="Mark if Massachusetts adjustments on Schedule D, line 10a show a loss.",
    )
    return value(
        is_loss,
        evidence=[
            embedded("If showing a loss, mark an X in box at left"),
            embedded("10 a. Massachusetts adjustments. See instructions"),
            instruction(
                "ma.source_documents.2025_form_1_instructions.section_0007",
                "If showing a loss, be sure to mark over the\nX in the box to the left.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_d.page_1.field_23",
    type="money",
    mode="user_entry",
)
def ma_adjustments_amount(context):
    amount = fact(
        context,
        "ma_adjustments_amount",
        type="money",
        label="Massachusetts adjustments",
        description="Differences between gains or losses reportable for Massachusetts tax purposes and U.S. gains or losses reported in Massachusetts Schedule D, lines 1 through 8 (enter as a positive amount; mark line 10a loss box if negative).",
    )
    return value(
        amount,
        evidence=[
            embedded("10 a. Massachusetts adjustments. See instructions"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0012",
                "Enter any differences between the gains or losses\nreportable for Massachusetts tax purposes and\nthe U.S. gains or losses reported in Massachusetts\nSchedule D, lines 1 through 8.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_d.page_1.field_24",
    type="boolean",
    mode="user_entry",
)
def part_year_nonresidents_adjustments_is_loss(context):
    is_full_year_resident = fact(
        context,
        "taxpayer.is_full_year_resident",
        type="boolean",
        label="Were you a full-year resident of Massachusetts?",
    )
    if is_full_year_resident:
        return no_value(
            evidence=[
                embedded("b. Part-Year/Nonresidents only. See instructions"),
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0012",
                    "Line 10b. Part-year/nonresident only.\nEnter non-Massachusetts source adjustments.",
                ),
            ]
        )
    is_loss = fact(
        context,
        "part_year_nonresidents_adjustments_is_loss",
        type="boolean",
        label="Part-year/nonresident adjustments loss indicator",
        description="Mark if non-Massachusetts source adjustments on Schedule D, line 10b show a loss.",
    )
    return value(
        is_loss,
        evidence=[
            embedded("If showing a loss, mark an X in box at left"),
            embedded("b. Part-Year/Nonresidents only. See instructions"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0007",
                "Note: If showing a loss, be sure to mark over the X\nin the box to the left.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_d.page_1.field_25",
    type="money",
    mode="user_entry",
)
def part_year_nonresidents_adjustments_amount(context):
    is_full_year_resident = fact(
        context,
        "taxpayer.is_full_year_resident",
        type="boolean",
        label="Were you a full-year resident of Massachusetts?",
    )
    if is_full_year_resident:
        return no_value(
            evidence=[
                embedded("b. Part-Year/Nonresidents only. See instructions"),
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0012",
                    "Line 10b. Part-year/nonresident only.\nEnter non-Massachusetts source adjustments.",
                ),
            ]
        )
    amount = fact(
        context,
        "part_year_nonresidents_adjustments",
        type="money",
        label="Part-year/nonresident adjustments",
        description="Non-Massachusetts source long-term capital gains and losses included on Schedule D, lines 1 through 8 (enter as a positive amount; mark line 10b loss box if negative).",
    )
    return value(
        amount,
        evidence=[
            embedded("b. Part-Year/Nonresidents only. See instructions"),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0012",
                "Line 10b. Part-year/nonresident only.\nEnter non-Massachusetts source adjustments.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_d.page_1.field_26",
    type="boolean",
    mode="calculated",
    provides="total_ma_adjustments_is_loss",
)
def total_ma_adjustments_is_loss(context):
    line_10a_is_loss = field(
        context, "ma.source_documents.2025_schedule_d.page_1.field_22", type="boolean"
    )
    line_10a = field(
        context,
        "ma.source_documents.2025_schedule_d.page_1.field_23",
        type="money",
        blank="zero",
    )
    line_10b_is_loss = field(
        context, "ma.source_documents.2025_schedule_d.page_1.field_24", type="boolean"
    )
    line_10b = field(
        context,
        "ma.source_documents.2025_schedule_d.page_1.field_25",
        type="money",
        blank="zero",
    )

    signed_10a = -abs(line_10a) if line_10a_is_loss else line_10a
    signed_10b = -abs(line_10b) if line_10b_is_loss else line_10b
    total = signed_10a + signed_10b

    return value(
        boolean(total < dollars(0)),
        evidence=[
            embedded("If showing a loss, mark an X in box at left"),
            embedded("c. Combine lines 10a and 10b."),
            instruction(
                "ma.source_documents.2025_form_1_instructions.section_0007",
                "If showing a loss, be sure to mark over the\nX in the box to the left.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_d.page_1.field_27",
    type="money",
    mode="calculated",
    provides="total_ma_adjustments_amount",
)
def total_ma_adjustments_amount(context):
    line_10a_is_loss = field(
        context, "ma.source_documents.2025_schedule_d.page_1.field_22", type="boolean"
    )
    line_10a = field(
        context,
        "ma.source_documents.2025_schedule_d.page_1.field_23",
        type="money",
        blank="zero",
    )
    line_10b_is_loss = field(
        context, "ma.source_documents.2025_schedule_d.page_1.field_24", type="boolean"
    )
    line_10b = field(
        context,
        "ma.source_documents.2025_schedule_d.page_1.field_25",
        type="money",
        blank="zero",
    )

    signed_10a = -abs(line_10a) if line_10a_is_loss else line_10a
    signed_10b = -abs(line_10b) if line_10b_is_loss else line_10b
    total = signed_10a + signed_10b

    return value(
        abs(total),
        evidence=[
            embedded("c. Combine lines 10a and 10b."),
            embedded("If showing a loss, mark an X in box at left"),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_d.page_1.field_28",
    type="boolean",
    mode="calculated",
    provides="ma_capital_gains_losses_is_loss",
)
def ma_capital_gains_losses_is_loss(context):
    line_9_loss = field(
        context,
        "ma.source_documents.2025_schedule_d.page_1.field_20",
        type="boolean",
    )
    line_9_amt = field(
        context,
        "ma.source_documents.2025_schedule_d.page_1.field_21",
        type="money",
        blank="zero",
    )
    line_10c_loss = field(
        context,
        "ma.source_documents.2025_schedule_d.page_1.field_26",
        type="boolean",
    )
    line_10c_amt = field(
        context,
        "ma.source_documents.2025_schedule_d.page_1.field_27",
        type="money",
        blank="zero",
    )

    gains = dollars(0)
    losses = dollars(0)

    if line_9_loss:
        losses = losses + line_9_amt
    else:
        gains = gains + line_9_amt

    if line_10c_loss:
        gains = gains + line_10c_amt
    else:
        losses = losses + line_10c_amt

    is_loss = losses > gains
    return value(
        is_loss,
        evidence=[
            embedded("line 11. If A Loss, Mark An X In Box"),
            embedded("11 Massachusetts capital gains and losses. Subtract line 10c from line 9. See instructions"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_d.page_1.field_29",
    type="money",
    mode="calculated",
    provides="ma_capital_gains_losses_amount",
)
def ma_capital_gains_losses_amount(context):
    line_9_loss = field(
        context,
        "ma.source_documents.2025_schedule_d.page_1.field_20",
        type="boolean",
    )
    line_9_amt = field(
        context,
        "ma.source_documents.2025_schedule_d.page_1.field_21",
        type="money",
        blank="zero",
    )
    line_10c_loss = field(
        context,
        "ma.source_documents.2025_schedule_d.page_1.field_26",
        type="boolean",
    )
    line_10c_amt = field(
        context,
        "ma.source_documents.2025_schedule_d.page_1.field_27",
        type="money",
        blank="zero",
    )

    gains = dollars(0)
    losses = dollars(0)

    if line_9_loss:
        losses = losses + line_9_amt
    else:
        gains = gains + line_9_amt

    if line_10c_loss:
        gains = gains + line_10c_amt
    else:
        losses = losses + line_10c_amt

    if losses > gains:
        result = losses - gains
    else:
        result = gains - losses

    return value(
        result,
        evidence=[
            embedded("11 Massachusetts capital gains and losses. Subtract line 10c from line 9. See instructions"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_d.page_1.field_30",
    type="money",
    mode="user_entry",
)
def long_term_gains_collectibles_pre_1996_installment_sales_amount(context):
    amount = fact(
        context,
        "long_term_gains_collectibles_pre_1996_installment_sales_amount",
        type="money",
        label="Long-term gains on collectibles and pre-1996 installment sales",
    )
    return value(
        amount,
        evidence=[
            embedded("12 Long-term gains on collectibles and pre-1996 installment sales. See instructions. Also enter"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_d.page_1.field_31",
    type="boolean",
    mode="calculated",
    provides="capital_gains_subtotal_after_collectibles_is_loss",
)
def capital_gains_subtotal_after_collectibles_is_loss(context):
    line_11_loss = field(
        context,
        "ma.source_documents.2025_schedule_d.page_1.field_28",
        type="boolean",
    )
    line_11_amt = field(
        context,
        "ma.source_documents.2025_schedule_d.page_1.field_29",
        type="money",
        blank="zero",
    )
    line_12_amt = field(
        context,
        "ma.source_documents.2025_schedule_d.page_1.field_30",
        type="money",
        blank="zero",
    )

    gains = dollars(0)
    losses = dollars(0)

    if line_11_loss:
        losses = losses + line_11_amt
    else:
        gains = gains + line_11_amt

    losses = losses + line_12_amt

    is_loss = losses > gains
    return value(
        is_loss,
        evidence=[
            embedded("line 13. If A Loss, Mark An X In Box"),
            embedded("13 Subtotal. Subtract line 12 from line 11. See instructions"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_d.page_1.field_32",
    type="money",
    mode="calculated",
    provides="capital_gains_subtotal_after_collectibles_amount",
)
def capital_gains_subtotal_after_collectibles_amount(context):
    line_11_loss = field(
        context,
        "ma.source_documents.2025_schedule_d.page_1.field_28",
        type="boolean",
    )
    line_11_amt = field(
        context,
        "ma.source_documents.2025_schedule_d.page_1.field_29",
        type="money",
        blank="zero",
    )
    line_12_amt = field(
        context,
        "ma.source_documents.2025_schedule_d.page_1.field_30",
        type="money",
        blank="zero",
    )

    gains = dollars(0)
    losses = dollars(0)

    if line_11_loss:
        losses = losses + line_11_amt
    else:
        gains = gains + line_11_amt

    losses = losses + line_12_amt

    if losses > gains:
        result = losses - gains
    else:
        result = gains - losses

    return value(
        result,
        evidence=[
            embedded("13 Subtotal. Subtract line 12 from line 11. See instructions"),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_d.page_1.field_33",
    type="money",
    mode="calculated",
    provides="capital_losses_applied_against_capital_gains_amount",
)
def capital_losses_applied_against_capital_gains_amount(context):
    line_13_is_loss = field(
        context,
        "ma.source_documents.2025_schedule_d.page_1.field_31",
        type="boolean",
    )
    line_13_amt = field(
        context,
        "ma.source_documents.2025_schedule_d.page_1.field_32",
        type="money",
        blank="zero",
    )
    sch_b_21_is_loss = semantic_value(
        context,
        "available_short_term_losses_is_loss",
        type="boolean",
    )
    sch_b_21_amt = semantic_value(
        context,
        "available_short_term_losses",
        type="money",
        blank="zero",
    )
    sch_b_24_amt = semantic_value(
        context,
        "short_term_gains_and_long_term_gains_on_collectibles",
        type="money",
    )

    form_ev = embedded(
        "14 Capital losses applied against capital gains. See instructions."
    )
    omit_loss_ev = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0011",
        "If Schedule D, line 13 is a loss and Schedule B,\nline 21 is less than 0, omit Schedule D, lines 14\nthrough 16, enter the amount from Schedule D,\nline 13 in Schedule D, line 17, omit Schedule D,\nlines 18 through 22 and enter the amount from\nSchedule D, line 17 in Schedule D, line 23, and\nenter 0 on Form 1, line 24.",
    )
    omit_gain_ev = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0011",
        "If Schedule D, line 13 is a gain, and Schedule B,\nline 24 is 0 or greater, omit Schedule D, lines 14\nthrough 16 and enter the amount from Schedule\nD, line 13 in Schedule D, line 17.",
    )
    gain_offset_ev = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0011",
        "If Schedule D, line 13 is a positive amount and\nSchedule B, line 21 is a loss, enter the smaller of\nSchedule D, line 13 or Schedule B, line 21 (con\u00ad\nsidered as a positive amount) in Schedule D, line\n14 and in Schedule B, line 22.",
    )
    loss_offset_ev = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0011",
        "If Schedule D, line 13 is a loss and Schedule B,\nline 24 is a positive amount, enter the smaller\nof Schedule D, line 13 (considered as a positive\namount) or Schedule B, line 24 in Schedule D, line\n14 and in Schedule B, line 25.",
    )

    line_13_is_net_loss = line_13_is_loss is True and line_13_amt > dollars(0)
    line_13_is_net_gain = (not line_13_is_loss) and line_13_amt > dollars(0)
    sch_b_21_is_net_loss = sch_b_21_is_loss is True and sch_b_21_amt > dollars(0)

    if line_13_is_net_loss and sch_b_21_is_net_loss:
        return no_value(evidence=[form_ev, omit_loss_ev])

    if line_13_is_net_gain and not sch_b_21_is_net_loss:
        return no_value(evidence=[form_ev, omit_gain_ev])

    if line_13_is_net_gain and sch_b_21_is_net_loss:
        return value(
            min(line_13_amt, abs(sch_b_21_amt)),
            evidence=[form_ev, gain_offset_ev],
        )

    if line_13_is_net_loss and sch_b_24_amt is not None and sch_b_24_amt > dollars(0):
        return value(
            min(abs(line_13_amt), sch_b_24_amt),
            evidence=[form_ev, loss_offset_ev],
        )

    return no_value(evidence=[form_ev, gain_offset_ev, loss_offset_ev])


@field_rule(
    target="ma.source_documents.2025_schedule_d.page_1.field_34",
    type="boolean",
    mode="calculated",
    provides="capital_gains_subtotal_after_loss_offset_is_loss",
)
def capital_gains_subtotal_after_loss_offset_is_loss(context):
    line_13_is_loss = field(
        context,
        "ma.source_documents.2025_schedule_d.page_1.field_31",
        type="boolean",
    )
    line_13_amt = field(
        context,
        "ma.source_documents.2025_schedule_d.page_1.field_32",
        type="money",
        blank="zero",
    )
    line_14_amt = field(
        context,
        "ma.source_documents.2025_schedule_d.page_1.field_33",
        type="money",
        blank="zero",
    )
    sch_b_21_is_loss = semantic_value(
        context,
        "available_short_term_losses_is_loss",
        type="boolean",
    )
    sch_b_21_amt = semantic_value(
        context,
        "available_short_term_losses",
        type="money",
        blank="zero",
    )
    sch_b_24_amt = semantic_value(
        context,
        "short_term_gains_and_long_term_gains_on_collectibles",
        type="money",
    )

    box_ev = embedded("line 15. If A Loss, Mark An X In Box")
    line_ev = embedded(
        "Subtotal. If line 13 is greater than 0, subtract line 14 from line 13. If line 13 is less than 0,"
    )
    loss_mark_ev = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0007",
        "If showing a loss, be sure to mark over the\nX in the box to the left.",
    )
    omit_loss_ev = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0011",
        "If Schedule D, line 13 is a loss and Schedule B,\nline 21 is less than 0, omit Schedule D, lines 14\nthrough 16, enter the amount from Schedule D,\nline 13 in Schedule D, line 17, omit Schedule D,\nlines 18 through 22 and enter the amount from\nSchedule D, line 17 in Schedule D, line 23, and\nenter 0 on Form 1, line 24.",
    )
    omit_gain_ev = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0011",
        "If Schedule D, line 13 is a gain, and Schedule B,\nline 24 is 0 or greater, omit Schedule D, lines 14\nthrough 16 and enter the amount from Schedule\nD, line 13 in Schedule D, line 17.",
    )
    calc_ev = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0011",
        "If line 13 is greater than 0, subtract line 14 from\nline 13. If line 13 is less than 0, combine lines\n13 and 14.",
    )

    line_13_is_net_loss = line_13_is_loss is True and line_13_amt > dollars(0)
    line_13_is_net_gain = (not line_13_is_loss) and line_13_amt > dollars(0)
    sch_b_21_is_net_loss = sch_b_21_is_loss is True and sch_b_21_amt > dollars(0)

    if line_13_is_net_loss and sch_b_21_is_net_loss:
        return no_value(evidence=[box_ev, line_ev, omit_loss_ev])

    if (
        line_13_is_net_gain
        and not sch_b_21_is_net_loss
        and (sch_b_24_amt is None or sch_b_24_amt >= dollars(0))
    ):
        return no_value(evidence=[box_ev, line_ev, omit_gain_ev])

    if line_13_is_net_gain:
        signed_15 = line_13_amt - abs(line_14_amt)
    elif line_13_is_net_loss:
        signed_15 = -abs(line_13_amt) + abs(line_14_amt)
    else:
        signed_15 = dollars(0)

    return value(
        boolean(signed_15 < dollars(0)),
        evidence=[box_ev, line_ev, loss_mark_ev, calc_ev],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_d.page_1.field_35",
    type="money",
    mode="calculated",
    provides="capital_gains_subtotal_after_loss_offset_amount",
)
def capital_gains_subtotal_after_loss_offset_amount(context):
    line_13_is_loss = field(
        context,
        "ma.source_documents.2025_schedule_d.page_1.field_31",
        type="boolean",
    )
    line_13_amt = field(
        context,
        "ma.source_documents.2025_schedule_d.page_1.field_32",
        type="money",
        blank="zero",
    )
    line_14_amt = field(
        context,
        "ma.source_documents.2025_schedule_d.page_1.field_33",
        type="money",
        blank="zero",
    )
    sch_b_21_is_loss = semantic_value(
        context,
        "available_short_term_losses_is_loss",
        type="boolean",
    )
    sch_b_21_amt = semantic_value(
        context,
        "available_short_term_losses",
        type="money",
        blank="zero",
    )
    sch_b_24_amt = semantic_value(
        context,
        "short_term_gains_and_long_term_gains_on_collectibles",
        type="money",
    )

    line_ev = embedded(
        "Line 15. Subtotal. If line 13 is greater than 0, subtract line 14 from line 13. If line 13 is less than 0, combine lines 13 and 14. If line 15 is a loss, see instructions."
    )
    omit_loss_ev = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0011",
        "If Schedule D, line 13 is a loss and Schedule B,\nline 21 is less than 0, omit Schedule D, lines 14\nthrough 16, enter the amount from Schedule D,\nline 13 in Schedule D, line 17, omit Schedule D,\nlines 18 through 22 and enter the amount from\nSchedule D, line 17 in Schedule D, line 23, and\nenter 0 on Form 1, line 24.",
    )
    omit_gain_ev = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0011",
        "If Schedule D, line 13 is a gain, and Schedule B,\nline 24 is 0 or greater, omit Schedule D, lines 14\nthrough 16 and enter the amount from Schedule\nD, line 13 in Schedule D, line 17.",
    )
    calc_ev = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0011",
        "If line 13 is greater than 0, subtract line 14 from\nline 13. If line 13 is less than 0, combine lines\n13 and 14.",
    )

    line_13_is_net_loss = line_13_is_loss is True and line_13_amt > dollars(0)
    line_13_is_net_gain = (not line_13_is_loss) and line_13_amt > dollars(0)
    sch_b_21_is_net_loss = sch_b_21_is_loss is True and sch_b_21_amt > dollars(0)

    if line_13_is_net_loss and sch_b_21_is_net_loss:
        return no_value(evidence=[line_ev, omit_loss_ev])

    if (
        line_13_is_net_gain
        and not sch_b_21_is_net_loss
        and (sch_b_24_amt is None or sch_b_24_amt >= dollars(0))
    ):
        return no_value(evidence=[line_ev, omit_gain_ev])

    if line_13_is_net_gain:
        signed_15 = line_13_amt - abs(line_14_amt)
    elif line_13_is_net_loss:
        signed_15 = -abs(line_13_amt) + abs(line_14_amt)
    else:
        signed_15 = dollars(0)

    return value(abs(signed_15), evidence=[line_ev, calc_ev])

@field_rule(
    target="ma.source_documents.2025_schedule_d.page_1.field_36",
    type="money",
    mode="calculated",
    provides="long_term_capital_losses_applied_against_interest_and_dividends_amount",
)
def long_term_capital_losses_applied_against_interest_and_dividends_amount(context):
    line_15_loss = field(
        context,
        "ma.source_documents.2025_schedule_d.page_1.field_34",
        type="boolean",
    )
    line_15_amt = field(
        context,
        "ma.source_documents.2025_schedule_d.page_1.field_35",
        type="money",
        blank="zero",
    )
    sch_b_31 = semantic_value(
        context,
        "subtotal_interest_and_dividends",
        type="money",
    )
    sch_b_32 = semantic_value(
        context,
        "long_term_losses_applied_against_interest_and_dividends",
        type="money",
    )

    ev_ws_pre = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0004",
        "Complete only if Schedule B, line 31 is a positive\namount and Schedule D, line 15 is a loss",
    )
    ev_ws_2 = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0004",
        "2. Enter the lesser of\nline 1 or $2,000",
    )
    ev_ws_4 = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0004",
        "4. Subtract line 3 from line 2 If 0 or less\nomit the remainder of worksheet\nOtherwise, complete lines 5\nand 6",
    )
    ev_ws_6 = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0004",
        "6. If line 4 is less than or equal to line 5, enter line 4\nhere and in Schedule B, line 32 and in Schedule D,\nline 16 If line 4 is larger than line 5, enter line 5\nhere and in Schedule B, line 32\nand in Schedule D, line 16",
    )
    ev_form = embedded(
        "16 Long-term capital losses applied against interest and dividends (from worksheet). Not more than $2,000. . . . . . . . . . . . .16"
    )

    if not line_15_loss or line_15_amt == dollars(0):
        return no_value(evidence=[ev_ws_pre])

    if sch_b_31 is not None and sch_b_31 > dollars(0):
        sch_b_29 = semantic_value(
            context,
            "net_interest_and_dividends_part_3",
            type="money",
        )
        if sch_b_29 is None:
            sch_b_29 = semantic_value(
                context,
                "net_interest_and_dividend_income",
                type="money",
                blank="zero",
            )
        ws_line_1 = sch_b_29
        ws_line_2 = min(ws_line_1, dollars(2000))

        sch_b_30 = semantic_value(
            context,
            "short_term_losses_applied_against_interest_and_dividends_part_3",
            type="money",
        )
        if sch_b_30 is None:
            sch_b_30 = semantic_value(
                context,
                "short_term_losses_applied_against_interest_and_dividends",
                type="money",
                blank="zero",
            )
        ws_line_3 = sch_b_30
        ws_line_4 = ws_line_2 - ws_line_3

        if ws_line_4 <= dollars(0):
            return no_value(evidence=[ev_ws_4])

        ws_line_5 = line_15_amt
        ws_line_6 = min(ws_line_4, ws_line_5)
        return value(ws_line_6, evidence=[ev_form, ev_ws_2, ev_ws_6])

    if sch_b_32 is not None and sch_b_32 > dollars(0):
        return value(sch_b_32, evidence=[ev_form, ev_ws_2, ev_ws_6])

    return no_value(evidence=[ev_ws_pre])

@field_rule(
    target="ma.source_documents.2025_schedule_d.page_1.field_37",
    type="boolean",
    mode="calculated",
    provides="capital_gains_subtotal_line_17_is_loss",
)
def capital_gains_subtotal_line_17_is_loss(context):
    line_15_amt = field(
        context,
        "ma.source_documents.2025_schedule_d.page_1.field_35",
        type="money",
    )

    box_ev = embedded("line 17. If A Loss, Mark An X In Box")
    line_ev = embedded("17 Subtotal. Combine line 15 and line 16. See instructions.")
    loss_mark_ev = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0007",
        "If showing a loss, be sure to mark over the\nX in the box to the left.",
    )

    if line_15_amt is None:
        line_13_is_loss = field(
            context,
            "ma.source_documents.2025_schedule_d.page_1.field_31",
            type="boolean",
        )
        line_13_amt = field(
            context,
            "ma.source_documents.2025_schedule_d.page_1.field_32",
            type="money",
            blank="zero",
        )
        omit_loss_ev = instruction(
            "ma.source_documents.2025_form_1_instructions.section_0011",
            "If Schedule D, line 13 is a loss and Schedule B,\nline 21 is less than 0, omit Schedule D, lines 14\nthrough 16, enter the amount from Schedule D,\nline 13 in Schedule D, line 17, omit Schedule D,\nlines 18 through 22 and enter the amount from\nSchedule D, line 17 in Schedule D, line 23, and\nenter 0 on Form 1, line 24.",
        )
        omit_gain_ev = instruction(
            "ma.source_documents.2025_form_1_instructions.section_0011",
            "If Schedule D, line 13 is a gain, and Schedule B,\nline 24 is 0 or greater, omit Schedule D, lines 14\nthrough 16 and enter the amount from Schedule\nD, line 13 in Schedule D, line 17.",
        )
        is_loss = boolean(line_13_is_loss is True and line_13_amt > dollars(0))
        return value(
            is_loss,
            evidence=[box_ev, line_ev, loss_mark_ev, omit_loss_ev, omit_gain_ev],
        )

    line_15_is_loss = field(
        context,
        "ma.source_documents.2025_schedule_d.page_1.field_34",
        type="boolean",
    )
    line_16_amt = field(
        context,
        "ma.source_documents.2025_schedule_d.page_1.field_36",
        type="money",
        blank="zero",
    )
    calc_ev = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0011",
        "Combine line 15 and line 16. If Schedule D, line 17\nis 0, enter 0 in lines 18 through 21 and omit lines\n22 and 23. If Schedule D, line 17 is a loss, omit\nlines 18 through 22 and enter the amount from\nline 17 in line 23.",
    )

    signed_15 = -abs(line_15_amt) if line_15_is_loss else line_15_amt
    signed_17 = signed_15 + abs(line_16_amt)
    return value(
        boolean(signed_17 < dollars(0)),
        evidence=[box_ev, line_ev, loss_mark_ev, calc_ev],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_d.page_1.field_38",
    type="money",
    mode="calculated",
    provides="capital_gains_subtotal_line_17_amount",
)
def capital_gains_subtotal_line_17_amount(context):
    line_15_amt = field(
        context,
        "ma.source_documents.2025_schedule_d.page_1.field_35",
        type="money",
    )

    line_ev = embedded(
        "Line 17. Subtotal. Combine line 15 and line 16. See instructions."
    )

    if line_15_amt is None:
        line_13_amt = field(
            context,
            "ma.source_documents.2025_schedule_d.page_1.field_32",
            type="money",
            blank="zero",
        )
        omit_loss_ev = instruction(
            "ma.source_documents.2025_form_1_instructions.section_0011",
            "If Schedule D, line 13 is a loss and Schedule B,\nline 21 is less than 0, omit Schedule D, lines 14\nthrough 16, enter the amount from Schedule D,\nline 13 in Schedule D, line 17, omit Schedule D,\nlines 18 through 22 and enter the amount from\nSchedule D, line 17 in Schedule D, line 23, and\nenter 0 on Form 1, line 24.",
        )
        omit_gain_ev = instruction(
            "ma.source_documents.2025_form_1_instructions.section_0011",
            "If Schedule D, line 13 is a gain, and Schedule B,\nline 24 is 0 or greater, omit Schedule D, lines 14\nthrough 16 and enter the amount from Schedule\nD, line 13 in Schedule D, line 17.",
        )
        return value(
            abs(line_13_amt),
            evidence=[line_ev, omit_loss_ev, omit_gain_ev],
        )

    line_15_is_loss = field(
        context,
        "ma.source_documents.2025_schedule_d.page_1.field_34",
        type="boolean",
    )
    line_16_amt = field(
        context,
        "ma.source_documents.2025_schedule_d.page_1.field_36",
        type="money",
        blank="zero",
    )
    calc_ev = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0011",
        "Combine line 15 and line 16. If Schedule D, line 17\nis 0, enter 0 in lines 18 through 21 and omit lines\n22 and 23. If Schedule D, line 17 is a loss, omit\nlines 18 through 22 and enter the amount from\nline 17 in line 23.",
    )

    signed_15 = -abs(line_15_amt) if line_15_is_loss else line_15_amt
    signed_17 = signed_15 + abs(line_16_amt)
    return value(abs(signed_17), evidence=[line_ev, calc_ev])


@field_rule(
    target="ma.source_documents.2025_schedule_d.page_1.field_39",
    type="money",
    mode="copied",
)
def allowable_trade_or_business_deductions_line_18(context):
    line_17_is_loss = field(
        context,
        "ma.source_documents.2025_schedule_d.page_1.field_37",
        type="boolean",
    )
    line_17_amt = field(
        context,
        "ma.source_documents.2025_schedule_d.page_1.field_38",
        type="money",
        blank="zero",
    )

    form_ev = embedded(
        "Line 18. Allowable deductions from your trade or business (from Schedule C-2). See instructions."
    )
    line_17_ev = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0011",
        "Combine line 15 and line 16. If Schedule D, line 17\nis 0, enter 0 in lines 18 through 21 and omit lines\n22 and 23. If Schedule D, line 17 is a loss, omit\nlines 18 through 22 and enter the amount from\nline 17 in line 23.",
    )
    line_18_ev = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0011",
        "Enter the appropriate amount from Massachu\u00ad\nsetts Schedule C-2 if you qualify for an excess\ntrade or business deduction.",
    )

    if line_17_is_loss:
        return no_value(evidence=[form_ev, line_17_ev])

    if line_17_amt == dollars(0):
        return value(dollars(0), evidence=[form_ev, line_17_ev])

    c2_deduction = semantic_value(
        context,
        "allowable_deduction_against_long_term_capital_gains",
        type="money",
    )
    if c2_deduction is None:
        return no_value(evidence=[form_ev, line_18_ev])

    return value(c2_deduction, evidence=[form_ev, line_18_ev])


@field_rule(
    target="ma.source_documents.2025_schedule_d.page_1.field_40",
    type="money",
    mode="calculated",
    provides="capital_gains_subtotal_line_19_amount",
)
def capital_gains_subtotal_line_19_amount(context):
    line_17_is_loss = field(
        context,
        "ma.source_documents.2025_schedule_d.page_1.field_37",
        type="boolean",
    )
    line_17_amt = field(
        context,
        "ma.source_documents.2025_schedule_d.page_1.field_38",
        type="money",
        blank="zero",
    )
    line_18_amt = field(
        context,
        "ma.source_documents.2025_schedule_d.page_1.field_39",
        type="money",
        blank="zero",
    )

    form_ev = embedded(
        "Line 19. Subtotal. Subtract line 18 from line 17. Not less than 0."
    )
    line_17_ev = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0011",
        "Combine line 15 and line 16. If Schedule D, line 17\nis 0, enter 0 in lines 18 through 21 and omit lines\n22 and 23. If Schedule D, line 17 is a loss, omit\nlines 18 through 22 and enter the amount from\nline 17 in line 23.",
    )

    if line_17_is_loss:
        return no_value(evidence=[form_ev, line_17_ev])

    if line_17_amt == dollars(0):
        return value(dollars(0), evidence=[form_ev, line_17_ev])

    result = max(line_17_amt - line_18_amt, dollars(0))
    return value(result, evidence=[form_ev])


@field_rule(
    target="ma.source_documents.2025_schedule_d.page_1.field_41",
    type="money",
    mode="calculated",
    provides="excess_exemptions_amount",
)
def excess_exemptions_amount(context):
    line_17_is_loss = field(
        context,
        "ma.source_documents.2025_schedule_d.page_1.field_37",
        type="boolean",
    )
    line_19 = field(
        context,
        "ma.source_documents.2025_schedule_d.page_1.field_40",
        type="money",
    )

    form_ev = embedded(
        "Line 20. Excess exemptions (from worksheet), only if single, head of household or married filing jointly."
    )
    line_17_ev = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0011",
        "Combine line 15 and line 16. If Schedule D, line 17\nis 0, enter 0 in lines 18 through 21 and omit lines\n22 and 23. If Schedule D, line 17 is a loss, omit\nlines 18 through 22 and enter the amount from\nline 17 in line 23.",
    )

    if line_17_is_loss or line_19 is None:
        return no_value(evidence=[form_ev, line_17_ev])

    if line_19 <= dollars(0):
        return value(dollars(0), evidence=[form_ev, line_17_ev])

    form1_exemptions = semantic_value(
        context, "return.exemptions.total", type="money"
    )
    nrpy_exemptions = semantic_value(
        context, "allowable_exemptions", type="money"
    )

    if form1_exemptions is not None and nrpy_exemptions is None:
        use_form1 = True
    elif nrpy_exemptions is not None and form1_exemptions is None:
        use_form1 = False
    else:
        is_full_year_resident = fact(
            context,
            "taxpayer.is_full_year_resident",
            type="boolean",
            label="Were you a full-year resident of Massachusetts?",
        )
        use_form1 = is_full_year_resident is True

    if use_form1:
        status = choice(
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
        exemptions = form1_exemptions
        income_after_deductions = semantic_value(
            context,
            "return.total_5_percent_income_after_deductions",
            type="money",
            blank="zero",
        )
        instr_ev = instruction(
            "ma.source_documents.2025_form_1_instructions.section_0011",
            "Enter in line 20 the amount from line 8 of the\nSchedule B, Line 36 and Schedule D, Line 20\nWorksheet on page 11 (only if single, head of\nhousehold or married filing joint return).",
        )
    else:
        status = choice(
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
        exemptions = nrpy_exemptions
        income_after_deductions = semantic_value(
            context,
            "income_after_deductions_5_percent",
            type="money",
            blank="zero",
        )
        instr_ev = instruction(
            "ma.source_documents.2025_form_1_nrpy_instructions.section_0012",
            "Enter in line 20 the amount from line 8 of the\nSchedule B, Line 36 and Schedule D, Line 20\nWorksheet on page 16 (only if single, head of\nhousehold or married filing joint return).",
        )

    if status == "married_filing_separately":
        return value(dollars(0), evidence=[form_ev, instr_ev])

    if exemptions is None:
        return no_value(evidence=[form_ev, instr_ev])

    sch_b_36 = semantic_value(
        context, "excess_exemptions", type="money", blank="zero"
    )
    excess_over_5pct = max(exemptions - income_after_deductions, dollars(0))
    line_6 = max(excess_over_5pct - sch_b_36, dollars(0))
    line_8 = min(line_6, line_19)

    return value(line_8, evidence=[form_ev, instr_ev])

@field_rule(
    target="ma.source_documents.2025_schedule_d.page_1.field_42",
    type="money",
    mode="calculated",
    provides="taxable_long_term_capital_gains_amount",
)
def taxable_long_term_capital_gains_amount(context):
    line_17_is_loss = field(
        context,
        "ma.source_documents.2025_schedule_d.page_1.field_37",
        type="boolean",
    )
    line_19 = field(
        context,
        "ma.source_documents.2025_schedule_d.page_1.field_40",
        type="money",
    )
    line_20 = field(
        context,
        "ma.source_documents.2025_schedule_d.page_1.field_41",
        type="money",
        blank="zero",
    )

    ev_line_17 = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0011",
        "If Schedule D, line 17\nis 0, enter 0 in lines 18 through 21 and omit lines\n22 and 23. If Schedule D, line 17 is a loss, omit\nlines 18 through 22 and enter the amount from\nline 17 in line 23.",
    )
    ev_line_21 = embedded(
        "Line 21. Taxable long-term capital gains. Subtract line 20 from line 19. Not less than 0."
    )

    if line_17_is_loss or line_19 is None:
        return no_value(evidence=[ev_line_17])

    result = max(line_19 - line_20, dollars(0))
    return value(result, evidence=[ev_line_21])


@field_rule(
    target="ma.source_documents.2025_schedule_d.page_1.field_43",
    type="money",
    mode="calculated",
    provides="tax_on_long_term_capital_gains_amount",
)
def tax_on_long_term_capital_gains_amount(context):
    line_17_is_loss = field(
        context,
        "ma.source_documents.2025_schedule_d.page_1.field_37",
        type="boolean",
    )
    line_17_amt = field(
        context,
        "ma.source_documents.2025_schedule_d.page_1.field_38",
        type="money",
        blank="zero",
    )
    line_21 = field(
        context,
        "ma.source_documents.2025_schedule_d.page_1.field_42",
        type="money",
    )

    ev_line_17 = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0011",
        "If Schedule D, line 17\nis 0, enter 0 in lines 18 through 21 and omit lines\n22 and 23. If Schedule D, line 17 is a loss, omit\nlines 18 through 22 and enter the amount from\nline 17 in line 23.",
    )
    ev_line_22 = embedded(
        "Line 22. Tax on long-term capital gains. Multiply line 21 by .05 and enter the result here and in Form 1, line 24 or Form 1-NR/PY, line 28. Note: If choosing the optional 5.85% tax rate, multiply line 21 by .0585."
    )

    if line_17_is_loss or line_17_amt == dollars(0) or line_21 is None:
        return no_value(evidence=[ev_line_17])

    is_full_year_resident = fact(
        context,
        "taxpayer.is_full_year_resident",
        type="boolean",
        label="Were you a full-year resident of Massachusetts?",
    )

    if is_full_year_resident:
        use_optional_rate = fact(
            context,
            "return.is_optional_5_85_tax_rate_elected",
            type="boolean",
            label="Choose the optional 5.85% tax rate",
        )
        ev_instr_std = instruction(
            "ma.source_documents.2025_form_1_instructions.section_0011",
            "Multiply line 21 by 0.05 and enter the result here\nand in Form 1, line 24.",
        )
        ev_instr_opt = instruction(
            "ma.source_documents.2025_form_1_instructions.section_0011",
            "line 21 by 0.0585 and enter the result here\nand in Form 1, line 24.",
        )
    else:
        use_optional_rate = fact(
            context,
            "opt_for_optional_5_85_tax_rate",
            type="boolean",
            label="Choose the optional 5.85% tax rate",
        )
        ev_instr_std = instruction(
            "ma.source_documents.2025_form_1_nrpy_instructions.section_0012",
            "Multiply line 21 by 0.05 and enter the result here\nand in Form 1-NR/PY, line 28.",
        )
        ev_instr_opt = instruction(
            "ma.source_documents.2025_form_1_nrpy_instructions.section_0012",
            "line 21 by 0.0585 and enter the result here\nand in Form 1-NR/PY, line 28.",
        )

    if use_optional_rate:
        return value(round_dollars(line_21 * 0.0585), evidence=[ev_line_22, ev_instr_opt])

    return value(round_dollars(line_21 * 0.05), evidence=[ev_line_22, ev_instr_std])


@field_rule(
    target="ma.source_documents.2025_schedule_d.page_1.field_44",
    type="boolean",
    mode="calculated",
    provides="ma_available_losses_carryover_is_loss",
)
def ma_available_losses_carryover_is_loss(context):
    line_17_is_loss = field(
        context,
        "ma.source_documents.2025_schedule_d.page_1.field_37",
        type="boolean",
    )
    line_17_amt = field(
        context,
        "ma.source_documents.2025_schedule_d.page_1.field_38",
        type="money",
        blank="zero",
    )

    ev_loss_box = embedded("line 23. If A Loss, Mark An X In Box")
    ev_line_23 = embedded(
        "23 Massachusetts available losses for carryover. Enter the amount from Schedule D, line 17,"
    )
    ev_instr_loss = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0007",
        "If showing a loss, be sure to mark over the\nX in the box to the left.",
    )
    ev_line_17 = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0011",
        "If Schedule D, line 17\nis 0, enter 0 in lines 18 through 21 and omit lines\n22 and 23. If Schedule D, line 17 is a loss, omit\nlines 18 through 22 and enter the amount from\nline 17 in line 23.",
    )

    if line_17_is_loss and line_17_amt > dollars(0):
        return value(
            boolean(True),
            evidence=[ev_loss_box, ev_line_23, ev_instr_loss],
        )

    return value(
        boolean(False),
        evidence=[ev_loss_box, ev_line_23, ev_line_17],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_d.page_1.field_45",
    type="money",
    mode="calculated",
    provides="ma_available_losses_carryover_amount",
)
def ma_available_losses_carryover_amount(context):
    line_17_is_loss = field(
        context,
        "ma.source_documents.2025_schedule_d.page_1.field_37",
        type="boolean",
    )
    line_17_amt = field(
        context,
        "ma.source_documents.2025_schedule_d.page_1.field_38",
        type="money",
        blank="zero",
    )

    ev_line_23 = embedded(
        "line 23. Massachusetts available losses for carryover. Enter the amount from Schedule D, line 17, only if it is a loss."
    )
    ev_instr_23 = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0011",
        "Enter the amount from Schedule D, line 17, only\nif it is a loss.",
    )
    ev_line_17 = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0011",
        "If Schedule D, line 17\nis 0, enter 0 in lines 18 through 21 and omit lines\n22 and 23. If Schedule D, line 17 is a loss, omit\nlines 18 through 22 and enter the amount from\nline 17 in line 23.",
    )

    if line_17_is_loss and line_17_amt > dollars(0):
        return value(line_17_amt, evidence=[ev_line_23, ev_instr_23])

    return no_value(evidence=[ev_line_23, ev_line_17])
